# A pose sentada tem escala própria; o assento acompanha o quadril, não a cabeça.
transform favor_malu_sentado:
    xpos 1500
    xanchor 0.5
    ypos 380
    zoom 0.432

transform favor_banco_pose:
    xpos 1500
    xanchor 0.5
    ypos 560
    zoom 0.5

# Folha local: selecionar mostra a proposta; confirmar é a única saída que a aplica.
screen favor_folha(titulo, cartoes, opcoes=(), origem="", imagem=None, interface=None, solucao="", orientacao=""):
    modal True
    zorder 145
    default selecionada = None
    default orientada = False
    $ tam = 34 if texto_maior_ativo() else 28
    key "game_menu" action Return(False)
    add Solid("#000000c0")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xysize (1760, 1000)
        padding (32, 26)
        vbox:
            spacing 18
            text titulo style "nb_titulo" substitute False
            text origem style "nb_dica" substitute False
            hbox:
                spacing 28
                viewport:
                    id "favor_folha_documento"
                    style_prefix "nb"
                    xsize 960
                    ysize 730
                    mousewheel True
                    draggable True
                    arrowkeys True
                    pagekeys True
                    scrollbars "vertical"
                    vscrollbar_keyboard_focus True
                    vbox:
                        xsize 910
                        spacing 18
                        if orientada:
                            frame:
                                style "nb_documento"
                                padding (26, 22)
                                vbox:
                                    spacing 12
                                    text _("Orientação · compare antes de escolher") style "nb_documento_titulo" size tam
                                    text orientacao style "nb_documento_texto" size tam substitute False
                                    text _("A solução possível está destacada. Escolha uma proposta e confirme; você pode seguir outro caminho.") style "nb_documento_meta" size (tam - 2)
                        if selecionada is not None:
                            frame:
                                style "nb_documento"
                                xfill True
                                padding (26, 22)
                                vbox:
                                    spacing 12
                                    text _("Sua proposta · ainda não confirmada") style "nb_documento_titulo" size tam
                                    for valor, titulo_opcao, previa in opcoes:
                                        if valor == selecionada:
                                            text previa id "favor_previa" style "nb_documento_texto" size tam substitute False
                        if isinstance(imagem, (tuple, list)):
                            hbox:
                                spacing 15
                                for caminho in imagem:
                                    if renpy.loadable(caminho):
                                        add Transform(caminho, xysize=(max(120, min(280, 880 // len(imagem) - 15)), 240), fit="contain")
                        elif imagem and renpy.loadable(imagem):
                            add Transform(imagem, xysize=(880, 270), fit="contain")
                        if interface and _joice_previa_valida(interface):
                            if interface["rota"] == "saude":
                                use joice_previa_cadastro(interface["dados"], tam)
                            elif interface["rota"] == "corporativo":
                                use joice_previa_farol(interface["dados"], tam)
                            else:
                                use st_interface_previa(tam, copia={"configuracao": interface["dados"]})
                        for cabecalho, corpo in cartoes:
                            frame:
                                style "nb_documento"
                                xfill True
                                padding (26, 22)
                                vbox:
                                    spacing 12
                                    text cabecalho style "nb_documento_titulo" size (tam + 2) substitute False
                                    text corpo style "nb_documento_texto" size tam substitute False
                viewport:
                    id "favor_folha_opcoes"
                    style_prefix "nb"
                    xsize 700
                    ysize 730
                    mousewheel True
                    draggable True
                    arrowkeys True
                    pagekeys True
                    scrollbars "vertical"
                    vscrollbar_keyboard_focus True
                    vbox:
                        xsize 650
                        spacing 18
                        if solucao:
                            textbutton _("Ver uma orientação"):
                                id "prova_resolver"
                                style "nb_botao"
                                xfill True
                                text_size tam
                                alt _("Revela uma solução possível e explica o motivo, sem escolher por você.")
                                # O foco permanece aqui: repetir Enter só revela a orientação.
                                action SetLocalVariable("orientada", True)
                        for indice, (valor, titulo_opcao, previa) in enumerate(opcoes):
                            $ recomendada = orientada and valor == solucao
                            textbutton (_("Solução possível · %s") % titulo_opcao if recomendada else titulo_opcao):
                                id ("favor_opcao_" + str(indice))
                                style "nb_botao"
                                xfill True
                                text_size tam
                                text_bold recomendada
                                text_idle_color (gui.accent_color if recomendada else "#ffffff")
                                selected selecionada == valor
                                # A folha também é usada dentro de prova_questao.
                                action SetLocalVariable("selecionada", valor)
                        if opcoes:
                            text _("Escolha uma proposta para ler a prévia. Você pode trocar antes de confirmar. Ao carregar um save, selecione novamente.") style "nb_dica" size (tam - 2)
                        else:
                            text _("Olhar esta folha não altera o combinado.") style "nb_dica" size (tam - 2)
            hbox:
                spacing 22
                if opcoes:
                    textbutton _("Confirmar escolha"):
                        id "favor_confirmar"
                        style "nb_botao"
                        text_size tam
                        sensitive selecionada is not None
                        action Return(selecionada)
                    textbutton _("Desfazer seleção"):
                        id "favor_desfazer"
                        style "nb_botao"
                        text_size tam
                        sensitive selecionada is not None
                        action SetLocalVariable("selecionada", None)
                textbutton _("Voltar à conversa"):
                    id "favor_voltar"
                    style "nb_botao"
                    text_size tam
                    action Return(False)

label favor_historia_convite(favor_id):
    if favor_id in favores_aceitos:
        return True
    menu (tipo="conversa"):
        "Aceitar este favor":
            $ favor_iniciar(favor_id)
            $ favor_escolher(favor_id, "convite", "aceito")
            return True
        "Conferir a agenda e decidir depois":
            $ favor_escolher(favor_id, "convite", "adiado")
            "{i}O convite fica pendente. Nenhuma participação foi combinada para agora.{/i}"
            return False
        "Recusar este favor":
            $ favor_escolher(favor_id, "convite", "recusado")
            "{i}Você explica que não vai assumir esse favor. A conversa se encerra sem uma promessa para depois.{/i}"
            return False

label favor_historia_presente(favor_id, item_id, descricao):
    "[descricao!t]"
    menu (tipo="conversa"):
        "Aceitar a lembrança":
            $ favor_entregar(favor_id, item_id)
            $ favor_escolher(favor_id, "presente_" + item_id, True)
        "Agradecer e deixar com quem ofereceu":
            $ favor_escolher(favor_id, "presente_" + item_id, False)
            "{i}A lembrança fica com quem a ofereceu. O encontro continua sendo de vocês.{/i}"
    return

label favor_historia_acesso(favor_id, descricao):
    "[descricao!t]"
    menu (tipo="conversa"):
        "Quero conferir uma janela para essa visita":
            $ favor_escolher(favor_id, "acesso", True)
            "{i}Vocês deixam o pedido anotado. A visita só acontece depois de confirmar horário e presença na agenda.{/i}"
        "Prefiro ficar com o encontro de hoje":
            $ favor_escolher(favor_id, "acesso", False)
    return
