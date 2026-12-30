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
# tema="prova" troca só a superfície (papel, grafite, caneta verde) e a ordem
# visual das ações: voltar à esquerda, confirmar à direita. Ids, retornos e
# regras são os mesmos nos dois temas.
screen favor_folha(titulo, cartoes, opcoes=(), origem="", imagem=None, interface=None, solucao="", orientacao="", tema=None):
    modal True
    zorder 145
    default selecionada = None
    default orientada = False
    $ tam = 34 if texto_maior_ativo() else 28
    $ prova = tema == "prova"
    $ p = "prova" if prova else "nb"
    $ cartao = "prova_documento" if prova else "nb_documento"
    # Largura útil dentro das colunas: no tema da Prova o papel tem margem.
    $ larg_doc = 960 - 82 - 30 if prova else 910
    $ larg_opc = 700 - 40 - 30 if prova else 650
    key "game_menu" action Return(False)
    add Solid("#000000c0")
    frame:
        style (p + "_painel")
        align (0.5, 0.5)
        xysize (1760, 1000)
        if not prova:
            padding (32, 26)
        vbox:
            spacing 18
            text titulo style (p + "_titulo") substitute False
            text origem style (p + "_dica") substitute False
            hbox:
                spacing 28
                frame:
                    style ("prova_coluna_doc" if prova else "folha_coluna_nb")
                    xysize (960, 730)
                    viewport:
                        id "favor_folha_documento"
                        style_prefix p
                        mousewheel True
                        draggable True
                        arrowkeys True
                        pagekeys True
                        scrollbars "vertical"
                        vscrollbar_keyboard_focus True
                        vbox:
                            xsize larg_doc
                            spacing 18
                            if orientada:
                                frame:
                                    style ("prova_anotacao" if prova else "nb_documento")
                                    if not prova:
                                        padding (26, 22)
                                    vbox:
                                        spacing 12
                                        if prova:
                                            text _("Orientação de Helena · compare antes de escolher") style "prova_documento_titulo" size tam color PAL["caneta_verde"]
                                        else:
                                            text _("Orientação · compare antes de escolher") style "nb_documento_titulo" size tam
                                        text orientacao style (cartao + "_texto") size tam substitute False
                                        text _("A solução possível está destacada. Escolha uma proposta e confirme; você pode seguir outro caminho.") style (cartao + "_meta") size (tam - 2)
                            if selecionada is not None:
                                frame:
                                    style ("prova_rascunho" if prova else "nb_documento")
                                    xfill True
                                    if not prova:
                                        padding (26, 22)
                                    vbox:
                                        spacing 12
                                        text _("Sua proposta · ainda não confirmada") style (cartao + "_titulo") size tam
                                        for valor, titulo_opcao, previa in opcoes:
                                            if valor == selecionada:
                                                text previa id "favor_previa" style (cartao + "_texto") size tam substitute False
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
                                    style cartao
                                    xfill True
                                    if not prova:
                                        padding (26, 22)
                                    vbox:
                                        spacing 12
                                        text cabecalho style (cartao + "_titulo") size (tam + 2) substitute False
                                        text corpo style (cartao + "_texto") size tam substitute False
                frame:
                    style ("prova_coluna_opcoes" if prova else "folha_coluna_nb")
                    xysize (700, 730)
                    viewport:
                        id "favor_folha_opcoes"
                        style_prefix p
                        mousewheel True
                        draggable True
                        arrowkeys True
                        pagekeys True
                        scrollbars "vertical"
                        vscrollbar_keyboard_focus True
                        vbox:
                            xsize larg_opc
                            spacing 18
                            if solucao:
                                textbutton _("Ver uma orientação"):
                                    id "prova_resolver"
                                    style ("prova_ajuda" if prova else "nb_botao")
                                    xfill True
                                    text_size tam
                                    alt _("Revela uma solução possível e explica o motivo, sem escolher por você.")
                                    # O foco permanece aqui: repetir Enter só revela a orientação.
                                    action SetLocalVariable("orientada", True)
                            for indice, (valor, titulo_opcao, previa) in enumerate(opcoes):
                                $ recomendada = orientada and valor == solucao
                                $ rotulo = (_("Solução possível · %s") % titulo_opcao) if recomendada else titulo_opcao
                                $ marcada = selecionada == valor
                                textbutton rotulo:
                                    id ("favor_opcao_" + str(indice))
                                    style ("prova_opcao" if prova else "nb_botao")
                                    xfill True
                                    text_size tam
                                    # Na Prova a marcada também ganha peso; o leitor de tela ouve o estado.
                                    text_bold (recomendada or (prova and marcada))
                                    text_idle_color ((PAL["caneta_verde"] if prova else gui.accent_color) if recomendada else (PAL["tinta"] if prova else "#ffffff"))
                                    selected marcada
                                    alt ((rotulo + __(" · marcada, ainda não confirmada")) if (prova and marcada) else rotulo)
                                    # A folha também é usada dentro de prova_questao.
                                    action SetLocalVariable("selecionada", valor)
                            if opcoes:
                                text _("Escolha uma proposta para ler a prévia. Você pode trocar antes de confirmar. Ao carregar um save, selecione novamente.") style ("prova_opcoes_dica" if prova else "nb_dica") size (tam - 2)
                            else:
                                text _("Olhar esta folha não altera o combinado.") style ("prova_opcoes_dica" if prova else "nb_dica") size (tam - 2)
            if prova:
                # Voltar fica à esquerda; a ação que entrega a escolha, à direita.
                hbox:
                    xfill True
                    textbutton _("Voltar à conversa"):
                        id "favor_voltar"
                        style "pal_acao_voltar"
                        text_size tam
                        action Return(False)
                    if opcoes:
                        hbox:
                            xalign 1.0
                            spacing 22
                            textbutton _("Desfazer seleção"):
                                id "favor_desfazer"
                                style "pal_acao_secundaria"
                                text_size tam
                                sensitive selecionada is not None
                                action SetLocalVariable("selecionada", None)
                            textbutton _("Confirmar escolha"):
                                id "favor_confirmar"
                                style "pal_acao_primaria"
                                text_size tam
                                sensitive selecionada is not None
                                action Return(selecionada)
            else:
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
        $ rw_audio_direct("atividade")
        return True
    $ renpy.dynamic(fh_convite=FAVORES[favor_id]["titulo"])
    menu (tipo="conversa"):
        "Aceitar este favor: [fh_convite!t]":
            $ favor_iniciar(favor_id)
            $ favor_escolher(favor_id, "convite", "aceito")
            $ rw_audio_direct("atividade")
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
            "{i}Você agradece e deixa a lembrança com quem ofereceu.{/i}"
    return

label favor_historia_acesso(favor_id, descricao):
    "[descricao!t]"
    menu (tipo="conversa"):
        "Quero ver se dá pra marcar a visita":
            $ favor_escolher(favor_id, "acesso", True)
            "{i}Vocês anotam o pedido. Falta confirmar o horário e se a pessoa vai estar lá.{/i}"
        "Prefiro ficar com o encontro de hoje":
            $ favor_escolher(favor_id, "acesso", False)
    return
