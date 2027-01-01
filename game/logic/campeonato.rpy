# Estado do site fica no registro do favor; nenhuma mutação durante consulta.
init python:
    def copa_estado():
        padrao = {"politica": None, "botao": "Garantir vaga", "casos": {}, "tentativas": [],
                  "segundo_horario": 840, "horario_autor": None, "publica": 0, "historico": [],
                  "revisao": False, "campo": False, "recebimentos": {}, "formato": None,
                  "ajudas": [], "esperando": False, "credito": None, "relato": False,
                  "pedidos": {}, "pedidos_historico": [], "sequencia": 0, "sorteio": [], "externa": None}
        padrao.update(_favor_ler("copa_aterro")["escolhas"].get("site", {}))
        return padrao

    def copa_gravar(site):
        return favor_escolher("copa_aterro", "site", site)

    def copa_alterar(chave, valor):
        if chave not in ("politica", "botao", "formato", "esperando", "credito", "relato"):
            return False
        site = copa_estado()
        site[chave] = valor
        return copa_gravar(site)

    def copa_ajuda(quem):
        site = copa_estado()
        if quem not in site["ajudas"]:
            site["ajudas"].append(quem)
        copa_gravar(site)

    def copa_validar_pedido(elenco, adultos, ativos):
        erros = []
        if not 5 <= len(elenco) <= 8:
            erros.append("elenco")
        if len(set(elenco)) != len(elenco) or set(elenco).intersection(ativos):
            erros.append("repetido")
        if not adultos:
            erros.append("adultos")
        return erros

    def copa_confirmar_time(confirmados, time, valido):
        copia = list(confirmados)
        if time in copia:
            return copia, "confirmado"
        if not valido:
            return copia, "pendente"
        if len(copia) >= 4:
            return copia, "espera"
        return copia + [time], "confirmado"

    def copa_validar_horarios(segundo):
        erros = []
        if segundo < 870 and segundo + 30 > 840:
            erros.append("sobreposicao")
        if segundo < 840 or segundo + 30 > 900:
            erros.append("reserva")
        return erros

    # A proposta que Tomás trouxe para a segunda rodada. Vale até alguém mexer na régua.
    COPA_PROPOSTA = [960, 990]

    def copa_segunda_rodada():
        """Os dois horários da segunda rodada na v2: o que foi publicado ou o que está na mesa."""
        site = copa_estado()
        for registro in site["historico"]:
            if registro["versao"] == 2:
                return [j["inicio"] for j in registro["jogos"] if j["rodada"] == 2]
        # Passada a semana 6, a organização publicou sozinha a proposta de Tomás.
        semana = max(store.im_semana_atual, getattr(store, "agenda_semana_atual", 0))
        return list(COPA_PROPOSTA) if site["externa"] or semana > 6 else copa_regua(2)

    def copa_jogos(versao):
        segunda = copa_segunda_rodada() if versao == 2 else [840, 870]
        jogos = []
        for rodada, pares in enumerate((("AB", "CD"), ("AC", "BD"), ("AD", "BC")), 1):
            for i, par in enumerate(pares):
                jogos.append({"rodada": rodada, "semana": rodada + 4, "times": tuple(par),
                              "inicio": segunda[i] if rodada == 2 else 840 + 30 * i})
        return jogos

    def copa_classificar(linhas):
        ordenadas = sorted(linhas, key=lambda x: (-x["pontos"], -x["saldo"], -x["gols"]))
        saida = []
        for linha in ordenadas:
            chave = tuple(linha[k] for k in ("pontos", "saldo", "gols"))
            empatadas = sum(tuple(x[k] for k in ("pontos", "saldo", "gols")) == chave for x in linhas)
            saida.append(dict(linha, pendente=empatadas > 1))
        return saida

    def copa_resultado_caso(caso):
        if caso in ("cinco", "oito", "quatro", "nove", "repetido"):
            n = {"cinco": 5, "oito": 8, "quatro": 4, "nove": 9, "repetido": 5}[caso]
            erros = copa_validar_pedido(list(range(n)), True, [0] if caso == "repetido" else [])
            if "repetido" in erros:
                return _("Pendente: uma pessoa já consta em elenco ativo. Danilo precisa conferir a correção.")
            if "elenco" in erros:
                return _("Pendente: elenco precisa ter de 5 a 8 adultos. Não ocupa vaga.")
            return _("Validado: elenco dentro do regulamento; Danilo ainda precisa confirmar a vaga.")
        if caso in ("quinto", "dupla"):
            confirmados = list("ABCD")
            depois, estado = copa_confirmar_time(confirmados, "E" if caso == "quinto" else "A", True)
            return (_("Espera: quatro vagas ocupadas; quinto pedido preservado.") if estado == "espera"
                    else _("Confirmado: continuam quatro times; repetir não criou uma quinta vaga."))
        if caso == "canais":
            return _("Presencial: comprovante P01, recebido 13h. Digital: D01, recebido 13h05. Ambos aguardam conferência; completar o pedido ou o sorteio combinado decide a vaga, não o canal.")
        linhas = [{"time": "A", "pontos": 3, "saldo": 2, "gols": 3},
                  {"time": "B", "pontos": 3, "saldo": 2 if caso == "igualdade" else 1, "gols": 3}]
        resultado = copa_classificar(linhas)
        return (_("Posição provisória: desempate pendente. A organização deve registrar o sorteio.") if resultado[0]["pendente"]
                else _("A antes de B: mesmos pontos; saldo +2 supera +1. Dados de teste, sem resultado esportivo real."))

    def copa_testar(caso, autor="jogador"):
        if caso not in COPA_CASOS:
            return False
        site = copa_estado()
        if caso not in site["casos"]:
            site["casos"][caso] = {"autor": autor, "resultado": copa_resultado_caso(caso)}
            copa_gravar(site)
        return True

    def copa_ajudar_testes():
        for caso in COPA_CASOS:
            copa_testar(caso, "Danilo")
        copa_ajuda("Danilo · casos restantes")

    def copa_horario(minutos, autor="jogador"):
        if minutos not in (840, 870, 900):
            return False
        site = copa_estado()
        site["segundo_horario"] = minutos
        site["horario_autor"] = autor
        site["tentativas"].append({"horario": minutos, "erros": copa_validar_horarios(minutos), "autor": autor})
        return copa_gravar(site)

    def copa_preparar_revisao():
        site = copa_estado()
        if store.im_semana_atual != 6 or site["publica"] != 1 or site["revisao"]:
            return False
        site.update(revisao=True, campo=True, recebimentos={"A": "Renato", "B": "Renato", "C": "Renato", "D": "pendente"},
                    ciencia={t: list(COPA_PROPOSTA) for t in "ABC"})
        return copa_gravar(site)

    def copa_recebimentos(site):
        """Quem confirmou, confirmou estes dois horários. Mudou um deles, volta a faltar."""
        tabela = site.get("regua") or COPA_PROPOSTA
        ciencia = site.get("ciencia") or {t: list(COPA_PROPOSTA) for t, r in site["recebimentos"].items() if r != "pendente"}
        site["ciencia"] = ciencia
        site["recebimentos"] = {t: "Renato" if ciencia.get(t) == tabela else "pendente" for t in "ABCD"}

    def copa_confirmar_recebimento(time, autor):
        site = copa_estado()
        if store.im_semana_atual != 6 or not site["revisao"] or time not in "ABCD" or autor != "Renato":
            return False
        copa_recebimentos(site)
        # Com a régua errada, Renato só leu ao telefone a proposta de Tomás.
        lida = list(COPA_PROPOSTA) if copa_regua_erros(2) else copa_regua(2)
        # Se a hora mudou, ele liga também para quem já tinha confirmado a outra.
        for t in "ABCD":
            if t == time or t in site["ciencia"]:
                site["ciencia"][t] = list(lida)
        copa_recebimentos(site)
        site["esperando"] = False
        return copa_gravar(site)

    def copa_impedimentos(versao):
        site = copa_estado()
        if versao == 1:
            erros = []
            if store.im_semana_atual not in (4, 5):
                erros.append(_("A janela para abrir as inscrições terminou."))
            if set(site["casos"]) != set(COPA_CASOS):
                erros.append(_("Ainda há casos sem conferência. Você pode pedir revisão a Danilo."))
            if copa_validar_horarios(site["segundo_horario"]):
                erros.append(_("Horários com conflito ou fora da reserva. Tomás pode revisar."))
            if not site["politica"] or site["botao"] != "Enviar pedido":
                erros.append(_("Falta combinar a política e corrigir a promessa do botão."))
            return erros
        if versao != 2 or store.im_semana_atual != 6:
            return [_("A remarcação só acontece antes do sábado da semana 6.")]
        erros = []
        if site["publica"] != 1 or not site["revisao"] or not site["campo"]:
            erros.append(_("Falta a versão anterior ou a reserva confirmada por Tomás."))
        horarios = copa_regua_erros(2)
        if "juntos" in horarios:
            erros.append(_("Os dois jogos estão na mesma hora, e o campo é um só."))
        if "reserva" in horarios:
            erros.append(_("Tem jogo fora da reserva do Tomás, que vai das 16h às 17h."))
        for time in "ABCD":
            if site["recebimentos"].get(time, "pendente") == "pendente":
                erros.append(__("Falta confirmação de {time}; versão pública não alterada.").format(time=__(COPA_TIMES[time])))
        if not site["formato"]:
            erros.append(_("Escolha como explicar o antigo e o novo horário."))
        return erros

    def copa_publicar(versao, autor):
        site = copa_estado()
        if site["publica"] >= versao or copa_impedimentos(versao):
            return False
        for item in site["historico"]:
            item["estado"] = "substituida"
        site["historico"].append({"versao": versao, "estado": "publica", "quando": _favor_agora(),
                                  "autor": autor, "autoridade": "organização", "jogos": copa_jogos(versao),
                                  "motivo": "manutenção do campo" if versao == 2 else "abertura após revisão",
                                  "recebimentos": dict(site["recebimentos"]), "formato": site["formato"]})
        site["publica"] = versao
        copa_gravar(site)
        return True

    def copa_documento():
        site = copa_estado()
        linhas = [__(COPA_REGULAMENTO), __("Política: {p}").format(p=__("ordem dos pedidos completos") if site["politica"] == "ordem_completos" else __("janela de recebimento e sorteio registrado") if site["politica"] == "janela_sorteio" else __("a combinar")),
                  __("Versão pública: {v}. Consulta não altera publicação.").format(v=site["publica"]),
                  __("Casos efetivamente conferidos:")]
        for caso, resultado in site["casos"].items():
            linhas.append("%s — %s: %s" % (__(COPA_CASOS[caso]), resultado["autor"], __(resultado["resultado"])))
        for registro in site["historico"]:
            linhas.append(__("v{v} · {estado} · semana {s} · {autor} · {motivo}").format(
                v=registro["versao"], estado=__(registro["estado"]), s=registro["quando"]["semana"],
                autor=registro["autor"], motivo=__(registro["motivo"])))
        for tentativa in site["tentativas"]:
            linhas.append(__("Horário de teste: {h} · {estado} · conferência: {autor}").format(
                h="%02d:%02d" % divmod(tentativa["horario"], 60),
                estado=__("pendente: conflito ou fora da reserva") if tentativa["erros"] else __("dentro da reserva"), autor=tentativa["autor"]))
        for pedido in site["pedidos_historico"]:
            linhas.append(__("Pedido de teste {time}: {n} adultos · {canal} · {estado} · {autor}").format(
                time=__(COPA_TIMES[pedido["time"]]), n=pedido["quantidade"], canal=__(pedido["canal"]), estado=__(pedido["estado"]), autor=pedido["autor"]))
        linhas.append(__("Campo da revisão: {c}.").format(c=__("confirmado por Tomás") if site["campo"] else __("não solicitado")))
        for time, recebido in site["recebimentos"].items():
            linhas.append(__(COPA_TIMES[time]) + ": " + (_("aguardando resposta") if recebido == "pendente" else _("ciência confirmada por Renato")))
        linhas.append(__("Ajuda: {a}. Crédito: {c}.").format(a=", ".join(__(ajuda) for ajuda in site["ajudas"]) or __("nenhuma solicitada"), c=__(site["credito"]) if site["credito"] else __("não autorizado")))
        if site["externa"]:
            linhas.append(_("Relato posterior: a organização publicou v2 fora do seu encontro. Isso não conclui sua etapa nem acrescenta testes ao seu nome."))
        linhas.append(_("Resultados esportivos não registrados aqui. Recebimento de aviso não comprova presença na partida."))
        return "\n\n".join(linhas)

init python:
    def copa_retrato(cid, lado):
        arquivo = FAVORES_PESSOAS[cid]["arquivo"]
        recortes = {"copa_tomas": (330, 5, 310, 320), "copa_danilo": (350, 0, 290, 315),
                    "copa_renato": (310, 0, 320, 310)}
        return Transform(arquivo, crop=recortes[cid], xysize=(lado, lado), fit="cover")

init python:
    def copa_receber_teste(time, quantidade, canal, repetido):
        if time not in COPA_TIMES or quantidade not in range(4, 10) or canal not in ("presencial", "digital"):
            return False
        site = copa_estado()
        anterior = site["pedidos"].get(time, {})
        if anterior.get("estado") == "confirmado" or site["sorteio"]:
            return False
        elenco = [time + str(i) for i in range(quantidade)]
        if repetido:
            elenco[0] = "A1" if time == "A" else "A0"
        site["sequencia"] += 1
        site["pedidos"][time] = {"elenco": elenco, "canal": canal, "estado": "recebido",
            "comprovante": anterior.get("comprovante", "TESTE-" + time), "completo": None,
            "ordem_recebida": anterior.get("ordem_recebida", site["sequencia"]), "erros": []}
        copa_anotar_pedido(site, time, "recebimento de teste")
        return copa_gravar(site)

    def copa_conferir_teste(time):
        site = copa_estado()
        pedido = site["pedidos"].get(time)
        if not pedido or pedido["estado"] == "confirmado" or site["sorteio"]:
            return False
        ativos = [p for tid, dado in site["pedidos"].items() if tid != time and dado["estado"] == "confirmado" for p in dado["elenco"]]
        pedido["erros"] = copa_validar_pedido(pedido["elenco"], True, ativos)
        pedido["estado"] = "pendente" if pedido["erros"] else "validado"
        if not pedido["erros"] and pedido["completo"] is None:
            site["sequencia"] += 1
            pedido["completo"] = site["sequencia"]
        copa_anotar_pedido(site, time, "Danilo · conferência")
        return copa_gravar(site)

    def copa_sorteio_teste():
        site = copa_estado()
        if site["politica"] != "janela_sorteio" or site["sorteio"] or set(site["pedidos"]) != set(COPA_TIMES):
            return False
        if any(p["estado"] != "validado" for p in site["pedidos"].values()):
            return False
        # Fixture declarada, não sorteio real nem preferência pela ordem alfabética.
        site["sorteio"] = ["B", "D", "A", "C", "E"]
        return copa_gravar(site)

    def copa_confirmar_teste(time):
        site = copa_estado()
        pedido = site["pedidos"].get(time)
        if not pedido or pedido["estado"] not in ("validado", "confirmado", "espera"):
            return False
        if pedido["estado"] == "confirmado":
            return True
        confirmados = [t for t, p in site["pedidos"].items() if p["estado"] == "confirmado"]
        ativos = [p for tid in confirmados for p in site["pedidos"][tid]["elenco"]]
        if copa_validar_pedido(pedido["elenco"], True, ativos):
            pedido["estado"] = "pendente"
            pedido["erros"] = ["repetido"]
        elif site["politica"] == "janela_sorteio":
            if not site["sorteio"]:
                return False
            pedido["estado"] = "confirmado" if time in site["sorteio"][:4] else "espera"
        elif site["politica"] == "ordem_completos":
            ordem = sorted((t for t, p in site["pedidos"].items() if p["completo"] is not None), key=lambda t: site["pedidos"][t]["completo"])
            pedido["estado"] = "confirmado" if time in ordem[:4] else "espera"
        else:
            return False
        copa_anotar_pedido(site, time, "Danilo · confirmação")
        return copa_gravar(site)

    def copa_relato_publico():
        registro = _favor_ref("copa_aterro")
        site = copa_estado()
        if "conferir" in registro["etapas"] and "remarcar" not in registro["etapas"] and store.im_semana_atual > 6 and site["externa"] is None:
            site["externa"] = {"versao": 2, "quando": _favor_agora(), "autor": "organização, fora do encontro"}
            copa_gravar(site)
            return True
        return False

init python:
    def copa_anotar_pedido(site, time, autor):
        pedido = site["pedidos"][time]
        site["pedidos_historico"].append({"time": time, "quantidade": len(pedido["elenco"]),
            "canal": pedido["canal"], "estado": pedido["estado"], "autor": autor})

# O aplicativo da Copa: lê o que a história já guardou. Publicar continua sendo dos três, à mesa.
init python:
    def copa_app_versao(semana):
        """A tabela que vale nesta semana. Sem você, a organização publica nas mesmas datas da história."""
        site = copa_estado()
        versao = max(site["publica"], (site["externa"] or {}).get("versao", 0))
        return max(versao, 2 if semana >= 7 else 1 if semana == 6 else 0)

    def copa_app_aberta(semana):
        """A proposta das 16h está na mesa e ainda não foi publicada."""
        return semana == 6 and copa_app_versao(semana) == 1 and copa_estado()["revisao"]

    def copa_hora(minutos):
        h, m = divmod(minutos, 60)
        return "%dh%s" % (h, "%02d" % m if m else "")

    def copa_nomes(jogo):
        return [__(COPA_TIMES[t]) for t in jogo["times"]]

    def copa_regua(rodada):
        """Os dois horários do rascunho, em minutos."""
        site = copa_estado()
        if rodada == 1:
            return [840, site["segundo_horario"]]
        return list(site.get("regua") or COPA_PROPOSTA)

    def copa_regua_poe(rodada, qual, minutos):
        if rodada == 1:
            return copa_horario(minutos)
        site = copa_estado()
        regua = copa_regua(2)
        regua[qual] = minutos
        site["regua"] = regua
        copa_recebimentos(site)
        return copa_gravar(site)

    def copa_regua_volta():
        """Volta para os horários que Tomás conseguiu."""
        site = copa_estado()
        site["regua"] = list(COPA_PROPOSTA)
        copa_recebimentos(site)
        copa_gravar(site)

    def copa_faltam():
        """Os times que ainda não confirmaram a tabela da mesa."""
        return [t for t in "ABCD" if copa_estado()["recebimentos"].get(t, "pendente") == "pendente"]

    def copa_regua_erros(rodada):
        a, b = copa_regua(rodada)
        comeco = 960 if rodada == 2 else 840
        erros = []
        if abs(a - b) < 30:
            erros.append("juntos")
        if any(h < comeco or h + 30 > comeco + 60 for h in (a, b)):
            erros.append("reserva")
        return erros

    def copa_regua_fala(rodada):
        """Quem comenta o rascunho, e o quê."""
        a, b = copa_regua(rodada)
        erros = copa_regua_erros(rodada)
        if "juntos" in erros:
            return "copa_danilo", _("Os dois jogos estão na mesma hora, e o campo é um só.")
        if rodada == 2 and a < 960 and b < 960:
            return "copa_tomas", _("A manutenção pediu a faixa das duas horas. Tenho o campo às quatro e às quatro e meia.")
        if rodada == 2 and erros:
            return "copa_tomas", _("Cabe um. Falta mudar o outro jogo também.")
        if erros:
            return "copa_tomas", _("Aí já passou da nossa reserva. Ela vai das 14h às 15h.")
        if rodada == 2 and len(copa_faltam()) == 4:
            return "copa_renato", _("Os horários cabem, mas ninguém confirmou essa ordem. Eu ligo para os quatro de novo.")
        if rodada == 2 and copa_faltam():
            return "copa_renato", _("Os horários cabem. Três times responderam. O Palmeiras continua em silêncio.")
        return "copa_tomas", _("Cabe. São vinte minutos de jogo e dez de troca.")
