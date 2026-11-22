# co_ensaio_monitor.rpy
# Monitor da janela (co_18): o registro do ensaio de quarta, só leitura, com uma ação de
# comparar as reversões e outra de seguir. Também o cartão nativo da consulta do 48213.
# Dados e regras em logic/co_ensaio_monitor.rpy.

style co_monitor_moldura is frame:
    background Solid("#2b2730")
    padding (22, 22)

style co_monitor_coluna is frame:
    background Solid("#ffffff")
    padding (22, 18)

style co_monitor_selo is frame:
    background Solid("#42283f")
    padding (12, 6)

style co_monitor_selo_text is text:
    font gui.interface_text_font
    color "#ffffff"
    bold True

# Texto sobre a hachura sempre num fundo liso, para não perder contraste nas listras.
style co_monitor_aviso is frame:
    background Solid("#f4f1f4")
    padding (14, 10)

# Uma linha da rotina das 72 h: cheia quando continua na tabela, vazada quando sumiu.
screen co_monitor_traco(ficou):
    fixed:
        xysize (12, 36)
        add Solid("#42283f")
        if not ficou:
            add Solid("#ffffff") pos (3, 3) xysize (6, 30)

screen co_monitor_coluna(col, tam, largura):
    $ titulos = {"restauracao": _("Reversão A"), "marca": _("Reversão B"), "pausa": _("Pausa e restauração")}
    $ acoes = {"restauracao": _("Restaurar a tabela das 23h30"),
               "marca": _("Apagar as linhas com a marca E-0618"),
               "pausa": _("Pausar a rotina das 72 h e restaurar")}
    $ estados = {"observado": _("Observado no registro"), "relatado": _("Relatado por mensagem"), "pendente": _("Pendente")}
    # A escolhida ganha borda grossa, além do selo escrito.
    frame:
        background Solid(CO_MONITOR_CORES["ameixa"] if col["escolhida"] else CO_MONITOR_CORES["borda"])
        padding ((6, 6) if col["escolhida"] else (2, 2))
        xsize largura
        frame:
            style "co_monitor_coluna"
            xfill True
            vbox:
                spacing 10
                if col["escolhida"]:
                    frame:
                        style "co_monitor_selo"
                        text _("No roteiro da janela") style "co_monitor_selo_text" size (tam - 4)
                text titulos[col["id"]] style "compasso_titulo" size (tam + 4)
                text acoes[col["id"]] style "compasso_texto" size tam
                text estados[col["estado"]] style "compasso_meta" size (tam - 2) bold True
                if col["estado"] == "pendente":
                    frame:
                        background CoHachura()
                        xfill True
                        padding (16, 16)
                        frame:
                            style "co_monitor_aviso"
                            if col["motivo"] == "nao_ensaiada":
                                text _("Não ensaiada nesta cópia. O registro não traz tempo nem linhas.") style "compasso_texto" size tam
                            else:
                                text _("Você não abriu esta linha do registro. Sem leitura, não há resultado para comparar.") style "compasso_texto" size tam
                else:
                    if col["minutos"] is not None:
                        text _("Tempo: [col['minutos']] min") style "compasso_texto" size tam
                    else:
                        frame:
                            background CoHachura()
                            padding (10, 8)
                            frame:
                                style "co_monitor_aviso"
                                padding (10, 4)
                                text _("Tempo: não veio na mensagem") style "compasso_texto" size (tam - 2)
                    text _("Linhas da rotina 72 h") style "compasso_texto" size tam
                    text "[col['antes']] → [col['depois']]" style "compasso_titulo" size (tam + 8)
                    hbox:
                        spacing 6
                        for i in range(col["antes"]):
                            use co_monitor_traco(i < col["depois"])
                    text (_("Ficaram todas, com autor \"sistema\".") if col["depois"] == col["antes"]
                          else _("Sumiram junto com a carga.") if col["depois"] == 0
                          else _("Parte sumiu com a carga.")) style "compasso_meta" size (tam - 2)

screen co_ensaio_monitor():
    modal True
    zorder 120
    default comparando = False
    $ tam = 34 if texto_maior_ativo() else 28
    $ cmp = co_ensaio_comparacao()
    $ pequeno = renpy.variant("small")
    $ colunas = [c for c in cmp["colunas"] if comparando or c["escolhida"]]
    $ largura = 1520 if pequeno else (488 if comparando else 640)
    $ fontes = {"ensaio": _("Fonte: o registro que [NOME_CO_QUALIDADE] projetou na quarta, com você na sala."),
                "rollback": _("Fonte: o registro que chegou ao notebook de [NOME_CO_LEGADO], com você na mesa.")}
    key "game_menu" action Return(True)
    add Solid("#00000099")
    frame:
        style "co_monitor_moldura"
        align (0.5, 0.45)
        xsize (1640 if not pequeno else 1700)
        ysize (930 if not pequeno else 1000)
        frame:
            style "compasso_documento"
            xfill True
            yfill True
            vbox:
                spacing 14
                use produto_assinatura("corporativo", _("Registro do ensaio · cópia de produção · quarta, 22h30"), tam)
                if cmp["estado"] == "sem_registro":
                    frame:
                        background CoHachura()
                        xfill True
                        padding (28, 28)
                        frame:
                            style "co_monitor_aviso"
                            text _("Esta partida não guardou o registro do ensaio de quarta. Não há resultado para comparar; a janela segue o roteiro aprovado.") style "compasso_texto" size tam
                else:
                    if cmp["fonte"] == "mensagem":
                        text _("Fonte: a mensagem de [NOME_CO_QUALIDADE]. Você não estava no ensaio; o que ela não escreveu fica pendente.") style "compasso_meta" size (tam - 2)
                    else:
                        text fontes[cmp["papel"]] style "compasso_meta" size (tam - 2)
                    viewport:
                        id "co_monitor_rolagem"
                        style_prefix "nb"
                        ysize (630 if tam == 28 else 610)
                        xfill True
                        mousewheel True
                        draggable True
                        arrowkeys True
                        pagekeys True
                        scrollbars "vertical"
                        vscrollbar_keyboard_focus False
                        if pequeno:
                            vbox:
                                spacing 20
                                for col in colunas:
                                    use co_monitor_coluna(col, tam, largura)
                        else:
                            hbox:
                                spacing 22
                                for col in colunas:
                                    use co_monitor_coluna(col, tam, largura)
                hbox:
                    spacing 20
                    yalign 1.0
                    if cmp["estado"] == "ok":
                        textbutton (_("Comparando as três reversões") if comparando else _("Comparar com as outras reversões")):
                            id "co_monitor_comparar"
                            style "compasso_botao"
                            text_size tam
                            selected comparando
                            action SetScreenVariable("comparando", True)
                            default_focus 1
                    textbutton _("Seguir a janela"):
                        id "co_monitor_seguir"
                        style "compasso_botao"
                        text_size tam
                        action Return(True)
                        default_focus (2 if cmp["estado"] == "ok" else 1)

# Mostrar e continuar: acima da caixa de fala, na mesma área de artefato_tela.
screen co_consulta_solicitante():
    zorder 20
    $ tam = 34 if texto_maior_ativo() else 28
    $ c = co_consulta_wellington()
    frame:
        style "compasso_documento"
        xsize 1500
        ymaximum 620
        xalign 0.5
        ypos 20
        padding (26, 20)
        vbox:
            spacing 10
            use produto_assinatura("corporativo", _("Consulta do solicitante · relato de sábado em produção"), tam)
            hbox:
                spacing 24
                text ("#" + c["id"] + " · " + __(c["titulo"])) style "compasso_titulo" size (tam + 4) yalign 0.5
                frame:
                    style "co_monitor_selo"
                    yalign 0.5
                    text (_("Estado: ") + __(c["estado"])) style "co_monitor_selo_text" size tam
            text (_("Solicitante: ") + __(c["solicitante"])) style "compasso_texto" size tam
            text _("Histórico do chamado") style "compasso_texto" size tam bold True
            for ev in c["historico"]:
                hbox:
                    spacing 14
                    add Solid("#a85532") xysize (4, tam * 2)
                    vbox:
                        spacing 4
                        text (__(ev["quando"]) + " · " + __(ev["autor"]) + ": " + __(ev["evento"])) style "compasso_meta" size (tam - 2)
                        if ev.get("solucao_anterior"):
                            text (_("Solução anterior: ") + __(ev["solucao_anterior"])) style "compasso_texto" size tam
                        if ev.get("motivo"):
                            text (_("Motivo: ") + __(ev["motivo"])) style "compasso_texto" size tam


# Semana 8 · antes do script de reversão. Quem não viu o ensaio vê o que está pendente.
label co_janela_registro_monitor:
    if renpy.is_skipping():
        return
    "{i}No segundo monitor, o registro do ensaio de quarta fica aberto ao lado do roteiro.{/i}"
    window hide
    call screen co_ensaio_monitor
    window auto
    return
