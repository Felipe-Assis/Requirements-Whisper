# Régua das 72 horas (J07) e desafio do Kauã (J08). Regras em logic/oficina_limite.rpy.
# A bancada mostra a régua por cima (Show); na história, o desafio vem por call screen (chamada=True).

# Cada teste fica na régua: em cima quem continuou aberto, embaixo quem fechou.
screen co_limite_regua(testes, passo=82, tam=28):
    $ rotulo = 23 if tam > 30 else 20
    fixed:
        xysize (130 + passo * 10 + 30, 196)
        text _("Aberto") style "compasso_titulo" size (rotulo + 2) ypos 18
        text _("Fechado") style "compasso_titulo" size (rotulo + 2) ypos 84
        add Solid("#b9aeb7") pos (130, 66) xysize (passo * 10, 2)
        add Solid("#29232c") pos (130, 136) xysize (passo * 10, 4)
        for i, minutos in enumerate(CO_LIMITE_PARADAS):
            if i in (0, 2, 5, 8, 10):
                text ("72h00" if minutos == 4320 else "%d h" % (minutos // 60)) style "compasso_texto" size rotulo pos (130 + passo * i, 146) xanchor 0.5
        for minutos, fechou in testes:
            frame:
                pos (130 + passo * CO_LIMITE_PARADAS.index(minutos), 78 if fechou else 12)
                xanchor 0.5
                xysize (passo - 2, 46)
                padding (0, 0)
                background pal_caixa("#42283f" if fechou else "#ffffff", "#42283f", 3)
                text co_limite_horas(minutos):
                    style "compasso_texto"
                    size (22 if passo > 75 else 19)
                    align (0.5, 0.5)
                    color ("#ffffff" if fechou else "#29232c")
                    alt (co_limite_horas(minutos) + ": " + (__("fechou") if fechou else __("continuou aberto")))

screen co_limite_controle(tam):
    vbox:
        spacing 14
        hbox:
            spacing 16
            textbutton "−":
                id "co_limite_menos"
                style "painel_botao"
                text_size (tam + 6)
                alt _("Tempo menor")
                sensitive co_limite_parada > 0
                action Function(ui_manter_tela, co_limite_passo, -1)
            text co_limite_horas(co_limite_minutos()) style "nb_texto" size 56 bold True min_width 230 textalign 0.5 yalign 0.5
            textbutton "+":
                id "co_limite_mais"
                style "painel_botao"
                text_size (tam + 6)
                alt _("Tempo maior")
                sensitive co_limite_parada < len(CO_LIMITE_PARADAS) - 1
                action Function(ui_manter_tela, co_limite_passo, 1)
        bar:
            id "co_limite_barra"
            value VariableValue("co_limite_parada", range=len(CO_LIMITE_PARADAS) - 1, step=1, action=Function(co_limite_mudou))
            xsize 660
            ysize 36
            left_bar Frame(pal_caixa("#1f2730", "#c8743a", 14), 16, 16)
            right_bar Frame(pal_caixa("#1f2730", "#8d97a1", 14), 16, 16)
            thumb Solid("#c8743a", xysize=(18, 36))
            hover_thumb pal_caixa("#c8743a", "#ffffff", 4)
            alt (__("Tempo sem resposta: ") + co_limite_horas(co_limite_minutos()))
        text _("Perto de 72 horas, cada passo vale 1 minuto.") style "nb_dica" size (tam - 4)

# Os mesmos instantes nos dois relógios. A hora da consulta é a do teste; a do fechamento é a que a rotina gravou.
screen co_limite_relogios(minutos, fechamento, tam):
    $ linhas = [(_("Aviso ao [NOME_CO_SOLICITANTE]"), CO_LIMITE_AVISO)]
    if fechamento is not None:
        $ linhas.append((_("Fechamento"), fechamento))
    $ linhas.append((_("Sua consulta"), CO_LIMITE_AVISO + minutos))
    $ letra = 29 if tam > 30 else 26
    vbox:
        spacing 4
        for rotulo, instante in linhas:
            hbox:
                text rotulo style "compasso_meta" size letra min_width 250
                for cidade, fuso in CO_LIMITE_FUSOS:
                    $ dia, hora = co_limite_relogio(instante, fuso)
                    text "[cidade]: [dia!t], [hora]" style "compasso_texto" size letra min_width 350
        $ passou = co_limite_horas(minutos)
        text _("Do aviso à consulta: [passou], no Rio e em Manaus.") style "compasso_texto" size (tam - 2) bold True

screen co_limite_tela(chamada=False):
    modal True
    zorder 130
    $ tam = 34 if texto_maior_ativo() else 28
    $ d = co_limite_desafio
    $ fechar = Return() if chamada else Hide("co_limite_tela")
    $ largar = [Function(co_limite_encerrar), fechar] if chamada else Function(ui_manter_tela, co_limite_encerrar)
    $ copia = d["copia"] + 1 if d else 0
    $ altura = 780 if d else 700 if tam > 30 else 740
    add Solid("#000000cc")
    key "game_menu" action (largar if d else fechar)
    key "K_n" action (largar if d else fechar)
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xysize (1840, 1040)
        padding (32, 26)
        vbox:
            spacing 12
            text (_("Desafio do [NOME_CO_DEV] · cópia [copia] de 3") if d else _("Testar perto das 72 horas")) style "nb_titulo"
            text (_("O certo é fechar com 72 horas ou mais. Esta cópia faz isso?") if d else _("Regra RN-07: chamado de senha sem resposta de quem pediu fecha sozinho com 72 horas.")) style "nb_texto" size (tam - 2)
            if not d:
                $ vale, em_teste = co_limite_em_teste()
                text em_teste id "co_limite_em_teste" style "nb_texto" size (28 if tam > 30 else 24) color ("#ffffff" if vale else "#ffd45e")
            hbox:
                spacing 24
                frame:
                    style "nb_cartao"
                    xsize 720
                    ysize altura
                    vbox:
                        spacing (12 if tam > 30 else 22)
                        text (_("Testar com") if d else _("Há quanto tempo o [NOME_CO_SOLICITANTE] não responde?")) style "nb_secao" size tam
                        use co_limite_controle(tam)
                        if d:
                            textbutton _("Executar"):
                                id "co_limite_executar"
                                style "painel_principal"
                                text_insensitive_color "#9aa3ab"
                                text_size tam
                                sensitive not d["veredito"]
                                action Function(ui_manter_tela, co_limite_desafio_testar)
                            if d["veredito"]:
                                $ conclusao = co_limite_explicacao()
                                hbox:
                                    spacing 16
                                    add Transform("images/characters/co_dev/portrait.png", crop=(60, 0, 400, 400), xysize=(110, 110))
                                    vbox:
                                        text NOME_CO_DEV style "nb_secao" size tam
                                        text conclusao style "nb_texto" size (tam - 2) xmaximum 530
                            else:
                                text _("Seu veredito") style "nb_secao" size tam
                                vbox:
                                    spacing 10
                                    for vid, rotulo in CO_LIMITE_VEREDITOS:
                                        textbutton rotulo:
                                            id ("co_limite_veredito_" + vid)
                                            style "painel_botao"
                                            text_size tam
                                            xsize 520
                                            sensitive bool(d["testes"])
                                            action ([Function(co_limite_julgar, vid), Return("veredito")] if chamada else Function(ui_manter_tela, co_limite_julgar, vid))
                        else:
                            text _("O que você acha que acontece?") style "nb_secao" size tam
                            hbox:
                                spacing 14
                                for fecha, rotulo in ((False, _("Continua aberto")), (True, _("Fecha sozinho"))):
                                    textbutton rotulo:
                                        id ("co_limite_palpite_" + ("fecha" if fecha else "aberto"))
                                        style "painel_botao"
                                        text_size (tam - 1)
                                        selected co_limite_palpite is fecha
                                        action Function(ui_manter_tela, co_limite_palpitar, fecha)
                            textbutton _("Executar em uma cópia"):
                                id "co_limite_executar"
                                style "painel_principal"
                                text_insensitive_color "#9aa3ab"
                                text_size tam
                                sensitive co_limite_palpite is not None
                                action Function(ui_manter_tela, co_limite_testar)
                            if co_limite_ultimo:
                                $ testado = co_limite_horas(co_limite_ultimo["minutos"])
                                frame:
                                    background pal_caixa("#1f2730", barra=("#8dd694" if co_limite_ultimo["previu"] else "#ffd45e"))
                                    padding (24, 4, 4, 4)
                                    vbox:
                                        text (_("Você previu certo.") if co_limite_ultimo["previu"] else _("Aconteceu diferente.")) style "nb_texto" size tam bold True
                                        text (_("Com [testado], o chamado fechou.") if co_limite_ultimo["fechou"] else _("Com [testado], o chamado continuou aberto.")) style "nb_texto" size tam
                                        if co_limite_ultimo["minutos"] == CO_FAROL_LIMITE:
                                            text _("O limite já conta.") style "nb_texto" size tam
                frame:
                    style "compasso_documento"
                    padding (0, 0)
                    xsize 1032
                    ysize altura
                    vbox:
                        use produto_assinatura("corporativo", _("Gestão interna"), tam)
                        viewport:
                            id "co_limite_ficha"
                            style_prefix "nb"
                            xfill True
                            mousewheel True
                            draggable True
                            pagekeys True
                            scrollbars "vertical"
                            vscrollbar_unscrollable "hide"
                            frame:
                                background None
                                padding (22, 16, 0, 16)
                                xsize 1002
                                vbox:
                                    spacing (8 if tam > 30 else 10)
                                    if d:
                                        $ feitos = len(d["testes"])
                                        text _("Chamado de treino") style "compasso_titulo" size (tam + 2)
                                        text _("Tempos testados: [feitos]") style "compasso_texto" size tam
                                        text _("Seus testes nesta cópia") style "compasso_titulo" size tam
                                        if d["testes"]:
                                            use co_limite_regua(d["testes"], tam=tam)
                                        else:
                                            text _("Comece por um número perto do limite.") style "compasso_texto" size tam
                                    else:
                                        $ fechamento = co_limite_fechamento(co_limite_ultimo["chamado"]) if co_limite_ultimo else None
                                        text _("#48215 Troca de senha") style "compasso_titulo" size (tam + 2)
                                        hbox:
                                            spacing 40
                                            text _("Pediu: [NOME_CO_SOLICITANTE]") style "compasso_texto" size tam
                                            if fechamento is None:
                                                text _("Estado: {b}Em atendimento{/b}") style "compasso_texto" size tam
                                            else:
                                                text _("Estado: {b}Resolvido pelo sistema{/b}") style "compasso_texto" size tam
                                        use co_limite_relogios(co_limite_minutos(), fechamento, tam)
                                        add Solid("#cfc4cd") xysize (970, 2)
                                        text _("Seus testes") style "compasso_titulo" size tam
                                        if co_limite_testes:
                                            use co_limite_regua(co_limite_testes, tam=tam)
                                        else:
                                            text _("Nenhum ainda.") style "compasso_texto" size tam
                                        if fechamento is not None:
                                            text _("A rotina roda de hora em hora e grava quando as 72 horas se completaram.") style "compasso_texto" size (28 if tam > 30 else 24)
                                        text _("O relatório antigo do Norte mostra uma hora a mais porque mistura os dois relógios. Isso está em outro registro.") style "compasso_meta" size (28 if tam > 30 else 24)
            hbox:
                xfill True
                if d and d["veredito"]:
                    textbutton _("Parar por aqui"):
                        id "co_limite_parar"
                        style "painel_botao"
                        text_size tam
                        action largar
                    if d["copia"] < 2:
                        textbutton _("Próxima cópia"):
                            id "co_limite_proxima"
                            style "painel_principal"
                            text_insensitive_color "#9aa3ab"
                            text_size tam
                            xalign 1.0
                            action Function(ui_manter_tela, co_limite_proxima)
                    else:
                        textbutton _("Guardar no notebook"):
                            id "co_limite_guardar"
                            style "painel_principal"
                            text_insensitive_color "#9aa3ab"
                            text_size tam
                            xalign 1.0
                            action Function(ui_manter_tela, co_limite_encerrar, guardar=True)
                elif d:
                    textbutton _("Desistir e voltar"):
                        id "co_limite_parar"
                        style "painel_botao"
                        text_size tam
                        action largar
                else:
                    textbutton _("Voltar à bancada"):
                        id "co_limite_voltar"
                        style "painel_botao"
                        text_size tam
                        action fechar
                    if co_limite_perto_testado():
                        textbutton _("Mostrar ao [NOME_CO_DEV]"):
                            id "co_limite_kaua"
                            style "painel_principal"
                            text_insensitive_color "#9aa3ab"
                            text_size tam
                            xalign 1.0
                            # Na história a bancada fecha para o convite e reabre depois dele.
                            action ([Hide("co_limite_tela"), Return("kaua")] if co_limite_em_cena() else Function(ui_manter_tela, co_limite_desafiar))
                    else:
                        text _("Teste logo antes, em cima e logo depois do limite.") style "nb_dica" size (tam - 2) align (1.0, 0.5)

# O papel fica ao lado enquanto o Kauã comenta.
screen co_limite_quadro():
    zorder 40
    $ tam = 34 if texto_maior_ativo() else 28
    frame:
        style "compasso_documento"
        xfill False
        pos (40, 130)
        vbox:
            spacing 14
            text _("Seus testes nesta cópia") style "compasso_titulo" size tam
            use co_limite_regua(co_limite_desafio.get("testes", []), passo=72, tam=tam)

label co_limite_convite:
    co_dev "Eu mexi na regra em três cópias. Descobre se cada uma fecha cedo, tarde ou na hora certa?"
    menu (tipo="conversa"):
        "Manda. Vou achar com poucos testes.":
            $ co_limite_desafiar()
        "Depois. Tenho a revisão para terminar.":
            return
    while co_limite_desafio:
        window hide
        call screen co_limite_tela(chamada=True)
        window auto
        # Quem desistiu já encerrou o desafio na própria tela.
        if co_limite_desafio.get("veredito"):
            $ co_limite_fala = co_limite_explicacao()
            show screen co_limite_quadro
            co_dev "[co_limite_fala]"
            menu (tipo="conversa"):
                "Próxima cópia." if co_limite_desafio["copia"] < 2:
                    $ co_limite_proxima()
                "Vou guardar isso no notebook." if co_limite_desafio["copia"] == 2:
                    $ co_limite_encerrar(guardar=True)
                "Parar por aqui.":
                    $ co_limite_encerrar()
            hide screen co_limite_quadro
    return
