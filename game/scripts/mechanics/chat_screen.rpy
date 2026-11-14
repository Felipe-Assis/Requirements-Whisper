# chat_screen.rpy
# -------------------------------
# UI/FLUXO DO CHAT (apenas screen + label)
# -------------------------------
# Dados:    AMIGOS_DATA + bootstrap de current_assistant_id -> data/friends_data.rpy
# Backend:  is_web / normalize_resposta / send_* / send_and_update_chat -> python/chat_backend.rpy
#           (contatos com assistant_id None respondem local: send_offline_reply)
# user_id:  generate_user_id + default user_id -> python/user_id.rpy
# Estilos:  chat_log_viewport / chat_send_button / *_msg_frame -> ui/styles/chat_styles.rpy

init python:
    def chat_rolar_para_o_fim(adj):
        # Chamado pelo viewport a cada layout. Só desce quando o conteúdo
        # cresce (mensagem nova), para não impedir a pessoa de rolar para cima.
        if adj.range != getattr(adj, "_rw_range", None):
            adj._rw_range = adj.range
            adj.change(adj.range)

# --- TELA DE CHAT ---
screen chat_with_backend(char_name=NOME_DEVELOPER_REQUIREMENTS, char_image="images/characters/developer_requirements/portrait.png"):
    modal True
    zorder 120

    default chat_adj = ui.adjustment(ranged=chat_rolar_para_o_fim)
    $ maior = texto_maior_ativo()
    $ tam = 28 if maior else 22
    # Saves com o chat aberto podem conservar o caminho antigo no argumento.
    $ retrato_atual = AMIGOS_DATA.get(chat_contato_ativo, {}).get("portrait", char_image)
    $ remoto = chat_remoto_ativado and not chat_is_offline(chat_contato_ativo)
    $ pode_enviar = (remoto and not is_waiting and user_input.strip() != "")
    $ assuntos = chat_roteiro_assuntos(chat_contato_ativo)
    $ opcoes = chat_roteiro_opcoes(chat_contato_ativo)

    # O resultado da thread só entra no histórico na interação principal,
    # depois de conferir o contato e a requisição que abriram a conversa.
    timer 0.1 repeat True action Function(drain_pending_response)

    add Solid("#000000b0")

    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 960
        padding (36, 30)

        vbox:
            spacing 14

            hbox:
                xfill True
                spacing 18
                add Transform(retrato_atual, xysize=(96, 96), fit="contain") id "chat_retrato" yalign 0.5
                vbox:
                    yalign 0.5
                    spacing 2
                    text "[char_name]" style "nb_titulo" size 36
                    text chat_mode_status style "nb_dica" size 20 xmaximum 620
                    text chat_contexto_resumo() style "nb_dica" size 20 xmaximum 620
                textbutton _("Fechar"):
                    style "nb_botao"
                    xalign 1.0
                    yalign 0.5
                    id "chat_fechar"
                    action Return()

            viewport:
                style "chat_log_viewport"
                style_prefix "nb"
                id "chat_log"
                ysize (340 if maior else 380)
                yadjustment chat_adj
                draggable True
                mousewheel True
                scrollbars "vertical"
                vscrollbar_unscrollable "hide"

                vbox:
                    spacing 10
                    xsize 860
                    if not chat_history:
                        text _("Escolha um assunto abaixo para começar a conversa.") style "nb_texto" size tam color "#c0c8d0"
                    # Autor escrito acima de cada balão; lado e cor só reforçam.
                    for indice, (autor, msg) in enumerate(chat_history):
                        if autor == "user":
                            vbox:
                                xalign 1.0
                                spacing 2
                                text _("Você") style "chat_autor_text" xalign 1.0
                                frame:
                                    style "user_msg_frame"
                                    text chat_texto_literal(msg) style "nb_texto" size tam substitute False id ("chat_mensagem_" + str(indice))
                        else:
                            vbox:
                                xalign 0.0
                                spacing 2
                                text "[char_name]" style "chat_autor_text"
                                frame:
                                    style "assistant_msg_frame"
                                    text chat_texto_literal(msg) style "nb_texto" size tam substitute False id ("chat_mensagem_" + str(indice))

            if is_waiting:
                hbox:
                    spacing 18
                    text _("[char_name] está digitando...") style "nb_dica" size tam yalign 0.5
                    textbutton _("Usar resposta local"):
                        style "nb_botao"
                        text_size 22
                        id "chat_usar_local"
                        action Function(chat_usar_resposta_local)
            if not remoto:
                if not chat_roteiro_acessivel(chat_contato_ativo):
                    text _("Esta pessoa está indisponível agora. Você pode ler o histórico e conversar depois.") style "nb_dica"
                elif opcoes or assuntos:
                    text (_("Como responder?") if opcoes else _("Sobre o que conversar?")) style "nb_texto" size tam
                    viewport:
                        id "chat_escolhas_rolagem"
                        style_prefix "nb"
                        ysize (235 if maior else 205)
                        mousewheel True
                        draggable True
                        pagekeys True
                        scrollbars "vertical"
                        vscrollbar_keyboard_focus True
                        vbox:
                            spacing 8
                            xsize 850
                            if opcoes:
                                for opcao in opcoes:
                                    textbutton __(opcao["texto"]):
                                        style "chat_assunto_button"
                                        text_size tam
                                        id ("chat_escolha_" + opcao["id"])
                                        action Function(ui_manter_tela, chat_roteiro_escolher, chat_contato_ativo, opcao["assunto_id"], opcao["id"])
                            else:
                                for assunto in assuntos:
                                    textbutton __(assunto["titulo"]):
                                        style "chat_assunto_button"
                                        text_size tam
                                        id ("chat_assunto_" + assunto["id"])
                                        action Function(ui_manter_tela, chat_roteiro_escolher, chat_contato_ativo, assunto["id"])
                else:
                    text _("Por enquanto, vocês colocaram a conversa em dia. Novos assuntos aparecem ao longo da história.") style "nb_texto" size tam

            if remoto:
              hbox:
                xfill True
                spacing 12
                # Borda na cor de destaque: mostra onde o texto entra.
                frame:
                    background Solid(gui.accent_color)
                    padding (3, 3)
                    xsize 720
                    frame:
                        background Solid("#1f2730")
                        padding (14, 10)
                        xfill True
                        input:
                            id "chat_input"
                            value VariableInputValue("user_input")
                            length 200
                            size tam
                            color "#ffffff"
                            xmaximum 680
                textbutton _("Enviar"):
                    style "chat_send_button"
                    xalign 1.0
                    yalign 0.5
                    sensitive pode_enviar
                    action Function(send_and_update_chat, user_input)

            text _("Histórico salvo por contato · Setas escolhem · Enter confirma · Esc volta."):
                style "nb_dica"

    if remoto:
        key "K_RETURN" action If(pode_enviar, Function(send_and_update_chat, user_input))
    key "game_menu" action Return()

# --- LABEL EXEMPLO DE USO ---
# --- LABEL GENÉRICO DE CHAT ---
label chat_amigo:
    $ chat_abrir(amigo_selecionado)
    python:
        # Busca os dados do amigo selecionado
        amigo_info = AMIGOS_DATA.get(amigo_selecionado, None)
        if amigo_info:
            char_name = amigo_info["name"]
            char_image = amigo_info["portrait"]
            renpy.store.current_assistant_id = amigo_info["assistant_id"]

        else:
            char_name = _("Contato")
            char_image = "images/characters/doutora_1/portrait.png"
            renpy.store.current_assistant_id = "asst_default"
    "Você decide conversar com [char_name]."
    call screen chat_with_backend(char_name=char_name, char_image=char_image)
    $ chat_fechar()
    "Você fecha o app de conversas."
    return
