# C07, semana 6: a mesma ficha recusada nas duas ordens. O palpite é o da comparação de fichas, feito
# antes; a prática é a bancada de cadastro, oferecida depois (sa_recusa_animada).
# "passo": quantas etapas já rodaram. "entrou": a ficha recusada está no cadastro. "aviso": a recusa apareceu.
init 1 python:
    TESTES_ANIMADOS["sa_recusa"] = {
        "rota": "saude", "titulo": _("A ficha recusada"), "lugar": _("Mesa da equipe"),
        "sala": ("developer_test", "developer_coding"), "app": "cadastro",
        "lados": (("grava", _("Grava e depois confere")), ("confere", _("Confere e depois grava"))),
        "quadros": [
            {"t": _("Abrir as duas cópias"), "a": {"passo": 0}, "b": {"passo": 0},
                "fala": ("developer_test", _("Duas fichas em cada cópia. Vou salvar mais uma, com o nome em branco."))},
            {"t": _("Salvar a ficha sem nome"), "dedo": "salvar", "a": {"passo": 1, "entrou": True}, "b": {"passo": 1},
                "ea": (None, _("Já gravou")), "eb": (None, _("Ainda está conferindo"))},
            {"t": _("O aviso aparece"), "a": {"passo": 2, "aviso": True}, "b": {"aviso": True},
                "ea": (None, _("Avisou depois de gravar")), "eb": (None, _("Avisou e parou")),
                "fala": ("developer_test", _("O aviso é igualzinho nos dois. Se eu olhasse só ele, os dois passavam."))},
            {"t": _("Contar as fichas"), "a": {"contou": True}, "b": {"contou": True},
                "ea": (False, _("Três fichas, uma sem nome")), "eb": (True, _("Duas fichas, como antes")),
                "fala": ("developer_coding", _("Aviso não desfaz gravação. Primeiro confere, depois grava."))}],
    }

init python:
    def sa_recusa_palpite(lado):
        """O palpite que a pessoa já deu, na cópia que tem a ordem da bancada dela. Vazio na outra."""
        dado = store.sa_evo_comparacao
        if not dado or lado != ("grava" if dado["observado"] == "gravada" else "confere"):
            return ""
        palpite = {"intacto": __("ficam as duas de antes"), "gravada": __("a ficha em branco entra"),
                   "mensagem": __("depende do aviso")}[dado["previsao"]]
        return __("Era a sua ordem. Seu palpite: {palpite}.").format(palpite=palpite)

screen sa_ta_cadastro(app, lado, tam):
    $ dedo, etiqueta = ta_dedo(lado), ta_etiqueta(lado)
    $ passo, entrou = app.get("passo", 0), app.get("entrou", False)
    $ etapas = (_("Gravar"), _("Conferir")) if app["lado"] == "grava" else (_("Conferir"), _("Gravar"))
    vbox:
        use produto_assinatura("saude", _("Cópia de teste"), tam - 2)
        frame:
            background None
            padding (14, 12)
            vbox:
                spacing 10
                frame:
                    background pal_caixa("#ffffff", "#8a9bb0", 2)
                    padding (14, 8)
                    xfill True
                    vbox:
                        text _("Nome") style "byebyefumo_meta" size (tam - 8)
                        text _("em branco") style "byebyefumo_texto" size (tam - 2)
                fixed:
                    fit_first True
                    frame:
                        background Solid("#8e9aa8" if passo else "#10254b")
                        padding (20, 12)
                        xfill True
                        text _("Salvar") style "byebyefumo_texto" size (tam - 2) color "#ffffff" bold True
                    if dedo == "salvar":
                        use ta_dedo_marca
                hbox:
                    spacing 18
                    for i, etapa in enumerate(etapas):
                        text ("%s %s" % ("✓" if i < passo else "%d." % (i + 1), __(etapa))) style "byebyefumo_texto" size (tam - 2) bold (i < passo)
                if app.get("aviso"):
                    frame:
                        background pal_caixa("#fde4de", "#8f1d0c", 3)
                        padding (14, 6)
                        xfill True
                        text SA_CADASTRO_SITUACOES["nome_ausente"] style "byebyefumo_texto" size (tam - 2) color "#8f1d0c" bold True
                $ total = 3 if entrou else 2
                text _("No cadastro: [total] fichas") style "byebyefumo_texto" size (tam - 2) bold True
                for nome in ("Pessoa Alfa", "Pessoa Beta"):
                    frame:
                        background pal_caixa("#ffffff", "#8a9bb0", 2)
                        padding (14, 6)
                        xfill True
                        text nome style "byebyefumo_texto" size (tam - 2)
                if entrou:
                    frame:
                        background pal_caixa("#fde4de", "#8f1d0c", 3)
                        padding (14, 6)
                        xfill True
                        text _("✕ Ficha sem nome") style "byebyefumo_texto" size (tam - 2) color "#8f1d0c" bold True
                elif app.get("contou"):
                    text _("A ficha sem nome não entrou.") style "byebyefumo_meta" size (tam - 4)
                if app.get("contou") and sa_recusa_palpite(app["lado"]):
                    text sa_recusa_palpite(app["lado"]) id "sa_recusa_palpite" style "byebyefumo_texto" size (tam - 4)
                use ta_resultado(etiqueta, tam)
