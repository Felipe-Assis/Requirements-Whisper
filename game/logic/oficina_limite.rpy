# Régua da RN-07 e desafio do Kauã. Tudo roda em cópias do chamado 48215; nada muda no SGC.
default co_limite_parada = 5
default co_limite_palpite = None
default co_limite_testes = []
default co_limite_ultimo = {}
default co_limite_desafio = {}
default co_limite_rodada = 0
default co_limite_nota = False
default co_limite_fala = ""

init python:
    # Longe do limite o passo é de uma hora; perto dele, de um minuto. co_limite_parada é a posição aqui.
    CO_LIMITE_PARADAS = [h * 60 for h in range(68, 72)] + [4319, 4320, 4321] + [h * 60 for h in range(73, 77)]
    CO_LIMITE_PERTO = (4319, 4320, 4321)
    # Instantes em minutos UTC, contados do domingo às 0h. O aviso ao Edson saiu na segunda,
    # às 11h do Rio, que são 10h em Manaus.
    CO_LIMITE_AVISO = 1440 + 14 * 60
    CO_LIMITE_FUSOS = (("Rio", -180), ("Manaus", -240))
    CO_LIMITE_DIAS = (_("domingo"), _("segunda"), _("terça"), _("quarta"), _("quinta"), _("sexta"), _("sábado"))
    CO_LIMITE_COPIAS = (("tarde", 4321, _("Ela só fechava depois das 72 horas. O teste de 72h00 já mostra: continuava aberto.")),
        ("certa", 4320, _("Essa estava certa. Provar que está certo também é resultado.")),
        ("cedo", 4319, _("Ela fechava um minuto antes. Só o teste de 71h59 mostra.")))
    CO_LIMITE_VEREDITOS = (("cedo", _("Fecha cedo demais")), ("certa", _("Fecha na hora certa")), ("tarde", _("Fecha tarde demais")))

    def co_limite_horas(minutos):
        return "%dh%02d" % divmod(minutos, 60)

    def co_limite_relogio(instante, fuso):
        """Dia e hora locais do mesmo instante."""
        local = instante + fuso
        return CO_LIMITE_DIAS[local // 1440 % 7], "%02d:%02d" % divmod(local % 1440, 60)

    def co_limite_fechamento(chamado):
        """Instante que a rotina gravou no histórico. None se o chamado continua aberto."""
        minutos = chamado["historico"][-1].get("fechou_aos")
        return None if minutos is None else CO_LIMITE_AVISO + minutos

    def co_limite_hora_gravada(evento):
        rio, manaus = [co_limite_relogio(CO_LIMITE_AVISO + evento["fechou_aos"], fuso) for cidade, fuso in CO_LIMITE_FUSOS]
        return __("Fechamento gravado: {dia}, {rio} no Rio e {manaus} em Manaus.").format(dia=__(rio[0]), rio=rio[1], manaus=manaus[1])

    def co_limite_em_teste():
        """Qual mudança a régua roda e se o resultado vale para a que está escolhida na bancada: (vale, texto)."""
        nomes = {codigo: __(titulo) for codigo, titulo in CO_FAROL_PATCHES}
        if store.co_farol_patch != "atomico":
            return False, __("Cópia em teste: “{certa}”. Não vale como evidência: sua mudança é “{sua}”.").format(
                certa=nomes["atomico"], sua=nomes[store.co_farol_patch])
        if store.co_farol_testes.get("rotina72") == "passou":
            return True, __("Cópia em teste: “{certa}”, a sua mudança. O teste de 72h00 já vale como evidência.").format(certa=nomes["atomico"])
        return True, __("Cópia em teste: “{certa}”, a sua mudança. O teste de 72h00 com palpite vale como evidência.").format(certa=nomes["atomico"])

    def co_limite_executar(minutos, limite=CO_FAROL_LIMITE):
        """Roda a RN-07 numa cópia do 48215. Devolve (fechou, chamado)."""
        copia = co_farol_dados_iniciais()
        copia["48215"]["minutos_sem_retorno"] = minutos
        depois, resposta = co_farol_executar(copia, "48215", "", "atomico", rotina=True, limite=limite)
        return resposta == "publicado", depois["48215"]

    def _co_limite_guardar(testes, minutos, fechou):
        return testes if any(t[0] == minutos for t in testes) else testes + [(minutos, fechou)]

    def co_limite_minutos():
        return CO_LIMITE_PARADAS[store.co_limite_parada]

    def co_limite_mudou():
        """Outro tempo pede palpite novo."""
        store.co_limite_palpite = None
        store.co_limite_ultimo = {}

    def co_limite_passo(passo):
        if not 0 <= store.co_limite_parada + passo < len(CO_LIMITE_PARADAS):
            return False
        store.co_limite_parada += passo
        co_limite_mudou()
        return True

    def co_limite_palpitar(fecha):
        store.co_limite_palpite = fecha

    def co_limite_testar():
        if store.co_limite_palpite is None:
            return False
        minutos = co_limite_minutos()
        fechou, chamado = co_limite_executar(minutos)
        store.co_limite_ultimo = {"minutos": minutos, "fechou": fechou,
            "previu": store.co_limite_palpite == fechou, "chamado": chamado}
        store.co_limite_testes = _co_limite_guardar(store.co_limite_testes, minutos, fechou)
        store.co_limite_palpite = None
        # 72h00 é o quarto caso da bancada, e só vale para a mudança que a régua roda.
        if minutos == CO_FAROL_LIMITE and store.co_farol_patch == "atomico":
            co_farol_ensaiar("rotina72")
        return True

    def co_limite_perto_testado(testes=None):
        feitos = [t[0] for t in (store.co_limite_testes if testes is None else testes)]
        return all(m in feitos for m in CO_LIMITE_PERTO)

    def co_limite_copia():
        """A cópia escondida da vez. Cada rodada nova começa por outra."""
        return CO_LIMITE_COPIAS[(store.co_limite_desafio["copia"] + 2 * store.co_limite_rodada) % 3]

    def _co_limite_abrir_copia(copia):
        store.co_limite_desafio = {"copia": copia, "testes": [], "veredito": None}
        store.co_limite_parada = 5
        co_limite_mudou()

    def co_limite_desafiar():
        if not co_limite_perto_testado():
            return False
        _co_limite_abrir_copia(0)
        return True

    def co_limite_desafio_testar():
        d = store.co_limite_desafio
        if not d or d["veredito"]:
            return False
        fechou, chamado = co_limite_executar(co_limite_minutos(), co_limite_copia()[1])
        store.co_limite_desafio = dict(d, testes=_co_limite_guardar(d["testes"], co_limite_minutos(), fechou))
        return True

    def co_limite_julgar(veredito):
        d = store.co_limite_desafio
        if not d or not d["testes"] or d["veredito"] or veredito not in dict(CO_LIMITE_VEREDITOS):
            return False
        store.co_limite_desafio = dict(d, veredito=veredito)
        return True

    def co_limite_explicacao():
        """O que o Kauã conta depois do veredito. Sem pontos."""
        d = store.co_limite_desafio
        certo, limite, motivo = co_limite_copia()
        texto = (__("Achou!") if d["veredito"] == certo else __("Quase.")) + " " + __(motivo)
        feitos = [t[0] for t in d["testes"]]
        faltou = [co_limite_horas(m) for m in (4319, 4320) if m not in feitos]
        if certo == "certa" and faltou:
            texto += " " + __("Para ter certeza, faltou testar {horas}.").format(horas=__(" e ").join(faltou))
        return texto

    def co_limite_proxima():
        d = store.co_limite_desafio
        if not d or not d["veredito"] or d["copia"] >= 2:
            return False
        _co_limite_abrir_copia(d["copia"] + 1)
        return True

    def co_limite_encerrar(guardar=False):
        """Fecha o desafio. Só quem viu as três cópias guarda a nota."""
        d = store.co_limite_desafio
        if d and d["copia"] == 2 and d["veredito"]:
            store.co_limite_rodada += 1
            if guardar and not store.co_limite_nota:
                store.co_limite_nota = True
                renpy.notify(__("Anotado no notebook: {titulo}").format(titulo=__(CO_LIMITE_NOTA[0])))
        store.co_limite_desafio = {}
        store.co_limite_parada = 5

    def co_limite_linhas():
        """Trecho do documento da bancada no notebook."""
        if not store.co_limite_testes:
            return []
        linhas = [__("Testes perto das 72 h: ") + ", ".join(
            co_limite_horas(m) + " " + (__("fechou") if fechou else __("continuou aberto"))
            for m, fechou in sorted(store.co_limite_testes)) + "."]
        if store.co_limite_nota:
            linhas += [__(l) for l in CO_LIMITE_NOTA]
        return linhas

    CO_LIMITE_NOTA = (_("Testar perto do limite"),
        _("A regra muda em 72 horas. Então os testes que mais contam são 71h59, 72h00 e 72h01."),
        _("71h59 mostra se fecha cedo demais. 72h00 mostra se o próprio limite conta. 72h01 confirma que continua valendo depois."),
        _("Quem trabalha com teste chama isso de análise de valor limite."))

    def co_limite_em_cena():
        """A régua está sobre a bancada chamada pela história, e não sobre a do notebook."""
        bancada = renpy.get_screen("co_oficina_farol")
        return bool(bancada and bancada.scope.get("em_cena") and bancada.scope.get("etapa") == "resolucao")
