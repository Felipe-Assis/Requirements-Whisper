# app_contas.rpy
# -------------------------------
# CONTAS DA REPÚBLICA: a planilha que Guto fez para a sopa de quinta
# -------------------------------
# "Sopa de quinta" mostra a planilha como a história a deixou (story/favores/18_conta_sopa.rpy) e só
# responde ao toque. "Cópia para mexer" guarda o erro antigo e aceita mudança: o celular lança valor, e
# só o notebook mexe na fórmula. A cópia fica nas escolhas do favor e não volta para a conversa.

init python:
    import re

    # A panelinha do cabeçalho, pintada nas células: vapor, tampa e panela.
    CONTAS_POTE = ("..v...v...v..", "...v...v...v.", ".....zzz.....", ".zzzzzzzzzzz.", ".ppppppppppp.",
                   "ppppppppppppp", "p.ppppppppp.p", "..ppppppppp..", "...ppppppp...")
    CONTAS_CELULAS = ("B2", "B3", "B4", "B5", "B6", "B7", "B8", "B9", "B10")
    CONTAS_COPIA = {"v": ("260", "80", "60", "80", ""), "ate": 4, "trava": False, "cima": False}
    _contas_potes = {}

    def contas_pote(c):
        if c not in _contas_potes:
            cores = {".": "#fff3dd", "v": "#ffffff", "z": "#7a2c14", "p": "#c24a2e"}
            partes = [(0, 0), Solid("#e9bd80", xysize=(13 * c + 1, 9 * c + 1))]
            for y, linha in enumerate(CONTAS_POTE):
                for x, k in enumerate(linha):
                    partes += [(x * c + 1, y * c + 1), Solid(cores[k], xysize=(c - 1, c - 1))]
            _contas_potes[c] = Composite((13 * c + 1, 9 * c + 1), *partes)
        return _contas_potes[c]

    # Tudo em centavos inteiros: float perde centavo em valor grande.
    CONTAS_LIMITE = 9999999
    CONTAS_PAPEL = [26000, 8000, 6000, 8000]

    def contas_num(v):
        """O valor em centavos, ou None quando a célula não é um número."""
        m = re.match(r"^\s*(\d+)(?:[.,](\d{1,2}))?\s*$", v)
        return int(m.group(1)) * 100 + int((m.group(2) or "").ljust(2, "0")) if m else None

    def contas_brl(centavos):
        return "%d" % (centavos // 100) if centavos % 100 == 0 else "%d,%02d" % divmod(centavos, 100)

    def contas_folha(qual):
        """A planilha que vale, contada pela história, ou a cópia de quem joga."""
        if qual == "copia":
            f = dict(CONTAS_COPIA)
            f.update(favor_historia_valor("conta_sopa", "copia", None) or {})
            return f
        favor = favor_estado("conta_sopa")
        f = dict(CONTAS_COPIA, ate=6 if "preparar" in favor["etapas"] else 4)
        if "retorno" in favor["etapas"]:
            f["trava"] = True
        elif "preparar" in favor["etapas"] and app_semana() > (favor["semanas"].get("preparar") or 8):
            # Cada um passou a lançar a própria compra, e o Rafa escreveu por extenso.
            f["v"] = ("260", "80", __("60 reais"), "80", "")
        return f

    def contas_dentro(f, i):
        return i + 2 <= f["ate"]

    def contas_total(f):
        return sum([contas_num(v) for i, v in enumerate(f["v"]) if contas_dentro(f, i) and contas_num(v) is not None])

    def contas_quantas(f):
        return len([v for i, v in enumerate(f["v"]) if contas_dentro(f, i) and contas_num(v) is not None])

    def contas_faltam(f):
        return [__(n) for i, n in enumerate(SOPA_CONTAS) if contas_num(f["v"][i]) is None or not contas_dentro(f, i)] + \
               ([__("outra conta")] if f["v"][4] and (contas_num(f["v"][4]) is None or not contas_dentro(f, 4)) else [])

    def contas_esperadas(f):
        return 5 if f["v"][4] else 4

    def contas_cada(f):
        return "60" if f["cima"] else contas_brl((contas_total(f) + 4) // 8)

    def contas_formula(f, cel):
        if cel in ("B7", "B8"):
            return ("=SOMA(B2:B%d)" if cel == "B7" else "=CONT.NÚM(B2:B%d)") % f["ate"]
        if cel == "B9":
            return "8"
        if cel == "B10":
            return "60" if f["cima"] else "=B7/B9"
        return f["v"][int(cel[1:]) - 2]

    def contas_cabe(texto, tam, larg, forte=False, maximo=1):
        """Quanto estreitar a letra para o texto caber na coluna."""
        return min(maximo, larg / max(1.0, Text(__(texto), style="app_t", size=tam, bold=forte, substitute=False).size()[0]))

    def contas_valor(f, cel):
        if cel == "B7":
            return contas_brl(contas_total(f))
        if cel == "B8":
            return str(contas_quantas(f)) if f["trava"] else ""
        return contas_cada(f) if cel == "B10" else contas_formula(f, cel)

    def contas_nota(f, cel):
        """O que a coluna C diz de cada linha."""
        if cel == "B8":
            faltam = contas_faltam(f)
            n = contas_esperadas(f)
            return "" if not f["trava"] else __("de {n}. Falta: {nomes}").format(n=n, nomes=", ".join(faltam).lower()) if faltam else __("de {n} contas").format(n=n)
        if cel == "B9":
            return __("toda quinta")
        if cel == "B10":
            return __("digitado por cima") if f["cima"] else ""
        if cel == "B7":
            return ""
        i = int(cel[1:]) - 2
        v = f["v"][i]
        if i == 4 and not v:
            return __("próxima conta") if f["ate"] > 5 else ""
        if v and contas_num(v) is None:
            return __("não é só número")
        if not contas_dentro(f, i):
            return __("fora da soma")
        return "" if v else __("vazia")

    def contas_erro(f, cel):
        if cel[1:] in ("7", "9"):
            return False
        if cel == "B8":
            return f["trava"] and bool(contas_faltam(f))
        if cel == "B10":
            return f["cima"]
        i = int(cel[1:]) - 2
        v = f["v"][i]
        return (contas_num(v) is None and (i < 4 or bool(v))) or (bool(v) and not contas_dentro(f, i))

    def contas_soma_diz(f):
        """O que a fórmula do total pega e o que ela pula, lido das células."""
        nomes = [__(n) for n in SOPA_CONTAS] + [__("Outra conta")]
        cheias = [i for i in range(5) if contas_num(f["v"][i]) is not None]
        soma = [i for i in cheias if contas_dentro(f, i)]
        fora = [i for i in cheias if i not in soma]
        if soma == [0, 1, 2, 3]:
            frase = __("Soma as quatro contas.")
        elif len(soma) == 5:
            frase = __("Soma as cinco contas.")
        else:
            frase = __("Soma: {nomes}.").format(nomes=", ".join([nomes[i] for i in soma])) if soma else __("Não achou nenhum número para somar.")
        for i in fora:
            frase += " " + __("{conta} está na linha {n} e ficou de fora.").format(conta=nomes[i], n=i + 2)
        for i, v in enumerate(f["v"]):
            if v and i not in cheias and contas_dentro(f, i):
                frase += " " + __("Pula “{valor}”, que não é só número.").format(valor=v)
        if not f["v"][4] and soma == [0, 1, 2, 3]:
            frase += " " + (__("Uma quinta conta ficaria de fora.") if f["ate"] == 5 else __("E já deixa uma linha para a próxima."))
        return frase

    def contas_explica(f, cel):
        faltam = contas_faltam(f)
        if cel == "B7":
            return contas_soma_diz(f)
        if cel == "B8":
            return __("Conta quantas linhas têm número.") + (" " + __("Falta: {nomes}.").format(nomes=", ".join(faltam).lower()) if faltam else "") if f["trava"] else __("Célula vazia.")
        if cel == "B9":
            return __("Oito pessoas toda quinta.")
        if cel == "B10":
            return __("Tem um 60 digitado por cima da fórmula. No mês que vem vai continuar 60.") if f["cima"] else __("Divide o total pelas pessoas da célula B9.")
        i = int(cel[1:]) - 2
        v = f["v"][i]
        if v and contas_num(v) is None:
            return __("Tem outra coisa junto do número. A soma pula esta linha.") if re.search(r"\d", v) else __("Aqui não tem número. A soma pula esta linha.")
        if i == 4:
            return __("Linha livre, para a próxima coisa que alguém esquecer.") if not v else __("Uma conta a mais no mês.")
        if not v:
            return __("Ninguém lançou {conta} ainda.").format(conta=__(SOPA_CONTAS[i]).lower())
        if i == 3:
            return __("O Guto criou esta linha depois, quando o botijão acabou no meio da sopa de ervilha.")
        return __("{conta} do mês, em reais.").format(conta=__(SOPA_CONTAS[i]))

    def contas_igual(f):
        """A planilha está igual ao papel, conta por conta e no resultado?"""
        return [contas_num(v) for v in f["v"][:4]] == CONTAS_PAPEL and contas_total(f) == 48000 and not f["cima"] and not f["v"][4]

    def contas_bate(f):
        """A comparação com a conta feita à mão."""
        t = contas_total(f)
        if contas_igual(f):
            return __("✓ A planilha bate com o papel.")
        if t == 48000 and not f["cima"] and [contas_num(v) for v in f["v"][:4]] == CONTAS_PAPEL:
            return __("O total é o mesmo, mas tem uma conta a mais na folha.")
        if t == 48000 and not f["cima"]:
            return __("O total é o mesmo, mas as contas são outras.")
        if t == 48000:
            return __("Bate, mas o 60 está digitado.")
        return __("A planilha diz {total} e {cada}.").format(total=contas_brl(t), cada=contas_cada(f))

    def contas_muda(diz, **mudou):
        f = contas_folha("copia")
        f.update(mudou)
        favor_escolher("conta_sopa", "copia", f)
        contas_diz(diz)

    def contas_diz(diz):
        tela = renpy.get_screen("app_contas")
        if tela:
            tela.scope["diz"] = diz

    def contas_ate(n):
        f = dict(contas_folha("copia"), ate=n)
        gas = contas_num(f["v"][3])
        if n == 4 and contas_total(f) == 40000 and gas and not f["cima"]:
            fala = _("Voltou a dar 50. Era aqui que eu perdia.")
        elif n == 5 and gas:
            fala = _("O gás! Eu pus essa linha embaixo para não bagunçar.")
        elif n == 6 and contas_igual(f):
            fala = _("Igual ao papel. E cabe mais uma conta sem mexer em nada.")
        else:
            fala = __("Agora a soma vai até a linha {n}. O total é {total}.").format(n=n, total=contas_brl(contas_total(f)))
        contas_muda(("favor_guto", fala), ate=n)

    def contas_por_cima():
        f = contas_folha("copia")
        f["cima"] = not f["cima"]
        fala = __("Ficou 60, com o total em {total}. Mês que vem ela continua dizendo 60.") if f["cima"] else __("Tirei. Agora ela faz a conta outra vez, e deu {cada}.")
        contas_muda(("favor_guto", fala.format(total=contas_brl(contas_total(f)), cada=contas_cada(f))), cima=f["cima"])

    def contas_travar():
        f = contas_folha("copia")
        texto = [__(n).lower() for v, n in zip(f["v"], SOPA_CONTAS + (__("outra conta"),)) if v and contas_num(v) is None]
        fala = _("Sem a trava, volta a aceitar qualquer coisa.")
        if not f["trava"]:
            fala = __("Agora ela reclama do que já estava escrito. Falta arrumar: {conta}.").format(conta=", ".join(texto)) if texto else _("Agora ela não engole mais palavra.")
        contas_muda(("favor_guto", fala), trava=not f["trava"])

    def contas_lanca(cel, texto):
        f = contas_folha("copia")
        texto = texto.strip()
        if f["trava"] and texto and contas_num(texto) is None:
            contas_diz((None, __("Recusado: em {cel} só entra número.").format(cel=cel)))
            return
        if re.match(r"^\d+([.,]\d+)?$", texto) and (contas_num(texto) is None or contas_num(texto) > CONTAS_LIMITE):
            contas_diz((None, __("Não coube: o valor vai até 99999,99, com até dois números depois da vírgula.")))
            return
        i = int(cel[1:]) - 2
        v = list(f["v"])
        antes, v[i] = v[i], texto
        f["v"] = tuple(v)
        total = contas_brl(contas_total(f))
        if not texto:
            fala = __("Apagou. Conta esquecida também muda o total, que agora é {total}.") if antes else __("Já estava vazia. O total continua {total}.")
        elif contas_num(texto) is None:
            fala = __("Ela aceitou e não somou. O total agora é {total}.")
        elif not contas_dentro(f, i):
            fala = __("Entrou {valor} na linha {n}, mas a soma para na linha {ate}. O total continua {total}.")
        else:
            fala = __("Entrou {valor}. O total agora é {total}.")
        contas_muda(("favor_guto", fala.format(valor=texto, total=total, n=i + 2, ate=f["ate"])), v=f["v"])

    def contas_ver_teclado():
        if renpy.variant("touch"):
            # A altura nova só existe no próximo desenho. 1.0 usa o fim depois da troca.
            renpy.get_widget("app_contas", "contas_rolagem").set_yoffset(1.0)

    def contas_tecla(texto, k):
        """O teclado de lançar valor. Cabem 14 letras na célula."""
        if k == "apaga":
            return texto[:-1]
        return (texto + k)[:14]

screen contas_topo(grande):
    frame:
        style "empty"
        background Solid("#ffd9a3")
        padding (20, 10)
        xfill True
        ysize (118 if grande else 92)
        hbox:
            spacing 22
            add contas_pote(11 if grande else 8) yalign .5
            vbox:
                yalign .5
                spacing 2
                text _("Sopa de quinta") style "app_t" size (38 if grande else 32) bold True color "#1d2a30"
                if grande:
                    text _("Quem fez: Guto. Quem pode mexer: quem come a sopa.") style "app_t" size 23 color "#1d2a30"
    add Solid("#8a948f") ysize 2

screen contas_abas(aba, grande):
    $ nomes = [("vale", _("Sopa de quinta")), ("copia", _("Cópia para mexer"))] + ([("leia", _("Leia antes"))] if "continuidade" in favor_estado("conta_sopa")["etapas"] else [])
    frame:
        style "empty"
        background Solid("#d3dad6")
        padding (8, 6, 8, 0)
        xfill True
        hbox:
            spacing 4
            for k, nome in nomes:
                button:
                    style "app_b"
                    id ("contas_aba_" + k)
                    padding (12, 8, 12, 10)
                    background (pal_sublinhado("#c24a2e", "#ffffff", 5) if aba == k else Solid("#e8edea"))
                    hover_background app_fundo("#ffd45e")
                    alt (__(nome) + (". " + __("Escolhido") if aba == k else ""))
                    action [SetScreenVariable("aba", k), SetScreenVariable("cel", "B7"), SetScreenVariable("diz", None), SetScreenVariable("escreve", False)]
                    text nome style "app_t" size app_tam(22) bold (aba == k) color "#1d2a30" at app_aperta(1 if grande else .84)

# A folha. Só a coluna B responde ao toque, como na planilha de verdade.
screen contas_grade(f, cel, larg, grande):
    $ alt_l = 52 if jogos.grande() else 46 if grande else 41
    $ t = app_tam(23)
    $ mini = 22
    $ nr, a, b = (50, 250, 200) if grande else (40, 196, 164)
    $ faixa = [i for i in range(5) if contas_dentro(f, i)]
    frame:
        style "empty"
        background Solid("#c9d1cd")
        xsize larg
        vbox:
            spacing 1
            hbox:
                spacing 1
                for letra, l in (("", nr), ("A", a), ("B", b), ("C", larg - nr - a - b - 3)):
                    frame:
                        style "empty"
                        background Solid("#e6ebe8")
                        xysize (l, 28)
                        text letra style "app_t" size mini color "#46524c" align (.5, .5)
            for n in range(1, 11):
                $ c = "B%d" % n
                $ conta = n - 2
                $ nome = _("Conta") if n == 1 else SOPA_CONTAS[conta] if 0 <= conta < 4 else (_("Outra conta") if f["v"][4] else "") if n == 6 else {7: _("Total"), 8: _("Contas somadas") if f["trava"] else "", 9: _("Pessoas"), 10: _("Cada um paga")}[n]
                $ forte = n in (1, 7, 10)
                $ fundo = "#fff0dc" if n == 1 else "#fff6ea" if forte else "#ffffff"
                hbox:
                    spacing 1
                    frame:
                        style "empty"
                        background Solid("#e6ebe8")
                        xysize (nr, alt_l)
                        text str(n) style "app_t" size mini color "#46524c" align (.5, .5)
                    frame:
                        style "empty"
                        background Solid(fundo)
                        xysize (a, alt_l)
                        padding (10, 0)
                        text nome style "app_t" size t bold forte color "#1d2a30" yalign .5 layout "nobreak" at app_aperta(contas_cabe(nome, t, a - 20, forte, .86 if n == 8 or (n == 10 and not grande) else 1))
                    if n == 1:
                        frame:
                            style "empty"
                            background Solid(fundo)
                            xysize (b, alt_l)
                            padding (10, 0)
                            text _("Valor") style "app_t" size t bold True color "#1d2a30" align (1.0, .5)
                    else:
                        $ erro = contas_erro(f, c)
                        $ valor = contas_valor(f, c)
                        $ nota = contas_nota(f, c)
                        button:
                            style "app_b"
                            id ("contas_" + c)
                            xysize (b, alt_l)
                            padding (10, 0)
                            background (app_fundo("#fbe3e0" if erro else "#ffffff", "#1d6b3a", "#1d6b3a") if cel == c else pal_caixa("#fbe3e0", "#b3261e", 3) if erro else pal_caixa("#dcebfb", "#1c5fa8", 2) if conta in faixa else Solid(fundo))
                            hover_background app_fundo("#ffd45e")
                            action [SetScreenVariable("cel", c), SetScreenVariable("escreve", False), SetScreenVariable("texto", "")]
                            alt (__("Célula {cel}: {valor}").format(cel=c, valor=valor or __("vazia")) + (". " + nota if nota else "") + (". " + __("Escolhido") if cel == c else ""))
                            text valor style "app_t" size t bold forte color ("#8c1d17" if erro else "#1d2a30") hover_color "#1d2a30" align (1.0, .5) layout "nobreak" substitute False at app_aperta(contas_cabe(valor, t, b - 20, forte))
                    frame:
                        style "empty"
                        background Solid(fundo)
                        xysize (larg - nr - a - b - 3, alt_l)
                        padding (8, 0)
                        $ obs = _("Observação") if n == 1 else contas_nota(f, c)
                        text obs style "app_t" size app_tam(22) bold (n == 1) color ("#8c1d17" if n > 1 and contas_erro(f, c) else "#46524c") yalign .5 layout "nobreak" substitute False at app_aperta(contas_cabe(obs, app_tam(22), larg - nr - a - b - (19 if grande else 31), n == 1, 1 if grande else .86))

screen contas_leia(larg):
    frame:
        style "empty"
        background pal_caixa("#fffdf2", "#e0b56f", 3)
        padding (28, 24)
        xsize larg
        vbox:
            spacing 16
            text _("Leia antes") style "app_t" size app_tam(34) bold True color "#1d2a30"
            text _("Avisou até terça, não paga aquele mês.") style "app_t" size app_tam(27) color "#1d2a30"
            text _("Exemplo: total de 480 com seis pessoas, 80 cada.") style "app_t" size app_tam(27) color "#1d2a30"
            text "Guto" style "app_t" size app_tam(25) italic True color "#46524c" xalign 1.0
            for nome, valor in ((_("Total"), "480"), (_("Pessoas"), "6"), (_("Cada um paga"), "80")):
                fixed:
                    yfit True
                    text nome style "app_t" size app_tam(25) color "#1d2a30"
                    text valor style "app_t" size app_tam(27) bold True color "#1d2a30" xalign 1.0

# O teclado de lançar: número, vírgula e as palavras que o povo costuma pôr junto.
screen contas_teclado(cel, texto, larg):
    $ l = (larg - 32) // 5
    vbox:
        spacing 8
        frame:
            style "empty"
            background pal_caixa("#ffffff", "#1d6b3a", 3)
            padding (14, 9)
            xsize larg
            yminimum 48
            text (__("{cel} recebe:").format(cel=cel) + " " + texto + "|") id "contas_escrito" style "app_t" size app_tam(23) color "#1d2a30" substitute False
        for linha in ("12345", "67890"):
            hbox:
                spacing 8
                for k in linha:
                    use app_botao(k, SetScreenVariable("texto", contas_tecla(texto, k)), "contas_tecla_" + k, letra="#1d2a30", larg=l, h=52, t=25)
        hbox:
            spacing 8
            use app_botao(",", SetScreenVariable("texto", contas_tecla(texto, ",")), "contas_tecla_virgula", letra="#1d2a30", larg=l, h=52, t=25, voz=_("vírgula"))
            use app_botao(_("reais"), SetScreenVariable("texto", contas_tecla(texto, " " + __("reais"))), "contas_tecla_reais", letra="#1d2a30", larg=l, h=52, t=22)
            use app_botao("⌫", SetScreenVariable("texto", contas_tecla(texto, "apaga")), "contas_tecla_apaga", letra="#1d2a30", larg=l, h=52, t=25, voz=_("Apagar a última letra"))
            use app_botao(_("Lançar"), [Function(ui_manter_tela, contas_lanca, cel, texto), SetScreenVariable("escreve", False), SetScreenVariable("texto", "")], "contas_lancar", fundo="#1d6b3a", letra="#ffffff", larg=2 * l + 8, h=52, t=23)

screen contas_reacao(diz, larg):
    if diz:
        if diz[0]:
            hbox:
                spacing 14
                add app_rosto("images/characters/favor_guto/portrait.png", 64)
                text ("{b}Guto:{/b} " + __(diz[1])) id "contas_fala" style "app_t" size app_tam(22) color "#1d2a30" xmaximum (larg - 82) yalign .5
        else:
            frame:
                style "empty"
                background Solid("#b3261e")
                padding (16, 10)
                xsize larg
                text diz[1] id "contas_fala" style "app_t" size app_tam(22) bold True color "#ffffff" substitute False

screen contas_celular(aba, cel, texto, escreve, diz):
    $ f = contas_folha(aba) if aba != "leia" else None
    use celular_moldura(_("Contas da República"), "#33413a"):
        add Solid("#eef2f0")
        viewport:
            id "contas_rolagem"
            xysize (612, 858)
            mousewheel True
            draggable True
            pagekeys True
            scrollbars "vertical"
            style_prefix "app"
            vscrollbar_keyboard_focus False
            vbox:
                xsize 612
                use contas_topo(False)
                use contas_abas(aba, False)
                if aba == "leia":
                    frame:
                        style "empty"
                        padding (18, 22)
                        use contas_leia(576)
                else:
                    use contas_grade(f, cel, 612, False)
                    add Solid("#1d6b3a") ysize 3
                    frame:
                        style "empty"
                        padding (18, 10)
                        vbox:
                            xsize 576
                            spacing 9
                            if escreve:
                                use contas_teclado(cel, texto, 576)
                            else:
                                text ("{b}" + cel + "{/b}   " + contas_formula(f, cel)) id "contas_formula" style "app_t" size app_tam(23) color "#1d2a30"
                                if diz:
                                    use contas_reacao(diz, 576)
                                else:
                                    text contas_explica(f, cel) id "contas_explica" style "app_t" size app_tam(22) color "#1d2a30" substitute False
                                if aba == "copia" and int(cel[1:]) < 7:
                                    use app_botao(__("Lançar valor em {cel}").format(cel=cel), [SetScreenVariable("escreve", True), SetScreenVariable("diz", None), Function(contas_ver_teclado)], "contas_abrir_teclado", fundo="#1d6b3a", letra="#ffffff", h=56, t=23)
                                elif aba == "copia":
                                    text _("Toque numa conta para lançar um valor. A fórmula só muda no notebook.") style "app_t" size app_tam(22) color "#46524c"
                                else:
                                    text _("Esta é a conta que vale. Para testar um valor, abra a cópia.") style "app_t" size app_tam(22) color "#46524c"

screen contas_ferramentas(f, cel, texto):
    $ n = int(cel[1:])
    if n in (7, 8):
        text _("Até onde a soma vai") style "app_t" size app_tam(24) bold True color "#1d2a30"
        hbox:
            spacing 8
            for k in (4, 5, 6):
                use app_botao(__("Linha {n}").format(n=k), Function(ui_manter_tela, contas_ate, k), "contas_ate_%d" % k, fundo=("#1d6b3a" if f["ate"] == k else "#e1e8e4"), letra=("#ffffff" if f["ate"] == k else "#1d2a30"), larg=170, h=56, t=22, sel=(f["ate"] == k))
    elif n == 10:
        text _("Jeito rápido") style "app_t" size app_tam(24) bold True color "#1d2a30"
        use app_botao(_("Desfazer o 60 digitado") if f["cima"] else _("Digitar 60 por cima da fórmula"), Function(ui_manter_tela, contas_por_cima), "contas_cima", fundo="#e1e8e4", letra="#1d2a30", h=56, t=22, negrito=False)
    elif n == 9:
        if "continuidade" in favor_estado("conta_sopa")["etapas"]:
            text _("Quem avisa até terça sai da conta do mês.") id "contas_regra" style "app_t" size app_tam(22) color "#1d2a30"
    else:
        use contas_teclado(cel, texto, 526)
    use app_botao(_("✓ Coluna B só aceita número") if f["trava"] else _("○ Coluna B aceita qualquer coisa"), Function(ui_manter_tela, contas_travar), "contas_trava", fundo=("#1d6b3a" if f["trava"] else "#e1e8e4"), letra=("#ffffff" if f["trava"] else "#1d2a30"), h=56, t=22, negrito=False, alin=0.0, sel=f["trava"])

screen contas_notebook(aba, cel, texto, diz):
    $ f = contas_folha(aba) if aba != "leia" else contas_folha("vale")
    use notebook_moldura(_("Contas da República"), "#33413a", fundo="#f5f7f6"):
        vbox:
            use contas_topo(True)
            frame:
                style "empty"
                background Solid("#e6ebe8")
                padding (20, 7)
                xysize (1620, 58)
                hbox:
                    spacing 20
                    text ("" if aba == "leia" else cel) style "app_t" size 24 bold True color "#1d2a30" yalign .5 min_width 60
                    text "{i}fx{/i}" style "app_t" size 24 color "#46524c" yalign .5
                    frame:
                        style "empty"
                        background pal_caixa("#ffffff", "#8a948f", 2)
                        padding (14, 5)
                        xsize 1456
                        text ("" if aba == "leia" else contas_formula(f, cel)) id "contas_formula" style "app_t" size 24 color "#1d2a30" substitute False
            hbox:
                fixed:
                    xysize (1040, 788)
                    viewport:
                        xysize (1040, 728)
                        mousewheel True
                        draggable True
                        scrollbars "vertical"
                        style_prefix "app"
                        vscrollbar_keyboard_focus False
                        if aba == "leia":
                            frame:
                                style "empty"
                                padding (130, 40)
                                use contas_leia(740)
                        else:
                            use contas_grade(f, cel, 1030, True)
                    frame:
                        style "empty"
                        ypos 728
                        xysize (1040, 60)
                        use contas_abas(aba, True)
                add Solid("#8a948f") xysize (2, 788)
                viewport:
                    id "contas_lado"
                    xysize (578, 788)
                    mousewheel True
                    draggable True
                    pagekeys True
                    scrollbars "vertical"
                    style_prefix "app"
                    vscrollbar_keyboard_focus False
                    frame:
                        style "empty"
                        padding (24, 16, 10, 16)
                        vbox:
                            xsize 534
                            spacing 12
                            if aba == "leia":
                                text _("A regra veio depois de duas faltas no mesmo mês: uma avisada no domingo e outra na quinta, com a sopa já no prato.") style "app_t" size app_tam(23) color "#1d2a30"
                                text _("Com a frase e o exemplo, ninguém precisa ligar para o Guto no meio do jantar.") style "app_t" size app_tam(23) color "#1d2a30"
                            else:
                                text contas_explica(f, cel) id "contas_explica" style "app_t" size app_tam(23) color "#1d2a30" substitute False
                                if aba == "copia":
                                    use contas_ferramentas(f, cel, texto)
                                    use contas_reacao(diz, 526)
                                else:
                                    text _("Esta é a conta que vale. O que você quiser testar, teste na cópia: ela começa com o erro de antes.") style "app_t" size app_tam(22) color "#46524c"
                                    use app_botao(_("Abrir a cópia para mexer"), [SetScreenVariable("aba", "copia"), SetScreenVariable("cel", "B7")], "contas_ir_copia", fundo="#1d6b3a", letra="#ffffff", h=56, t=23)
                            frame:
                                style "empty"
                                background pal_caixa("#fffbe3", "#d8cfa0", 2)
                                padding (22, 14)
                                xsize 526
                                at Transform(rotate=-1, rotate_pad=False, subpixel=True)
                                vbox:
                                    spacing 6
                                    text _("No papel") style "app_t" size app_tam(24) bold True italic True color "#27337a"
                                    text "260 + 80 + 60 + 80 = 480" style "app_t" size app_tam(23) italic True color "#27337a"
                                    text "480 ÷ 8 = {u}60{/u}" style "app_t" size app_tam(23) italic True color "#27337a"
                                    if aba != "leia":
                                        text contas_bate(f) id "contas_papel" style "app_t" size app_tam(22) bold True color ("#1d6b3a" if contas_igual(f) else "#8c1d17")

screen app_contas(aparelho="celular"):
    modal True
    zorder 115
    default aba = "leia" if "continuidade" in favor_estado("conta_sopa")["etapas"] and app_semana() == favor_estado("conta_sopa")["semanas"].get("continuidade") else "vale"
    default cel = "B7"
    default texto = ""
    default escreve = False
    default diz = None
    if aparelho == "notebook":
        use contas_notebook(aba, cel, texto, diz)
    else:
        use contas_celular(aba, cel, texto, escreve, diz)
