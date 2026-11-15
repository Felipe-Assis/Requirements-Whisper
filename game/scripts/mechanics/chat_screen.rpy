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
    # Gancho para emotes no celular: provedores fn(contato_id, historico) que
    # devolvem um displayable (cerca de 64x64) ou None. Sem provedor, nada
    # aparece. O balão do retrato é o contexto; não há emote em toda mensagem.
    CHAT_EMOTE_PROVEDORES = []

    # Respostas roteirizadas curadas que ganham um emote ao lado do retrato:
    # (contato, assunto, escolha ou None) -> tipo de VN_EMOTES. Autoral e curto:
    # só vale para a última mensagem do contato, nunca por inferência do texto e
    # nunca para resposta remota. Para ampliar, acrescente a chave e o tipo.
    CHAT_EMOTES_ROTEIRO = {
        ("developer_requirements", "apresentacao", None): "alegria",
        ("st_mentora", "apresentacao", None): "riso",
        ("st_mobile", "apresentacao", None): "alegria",
    }

    def _chat_resposta_curada(cid, assunto_id, escolha_id):
        assunto = next((a for a in CHAT_ROTEIROS.get(cid, []) if a["id"] == assunto_id), None)
        if not assunto:
            return None
        if escolha_id is None:
            return assunto["resposta"]
        opcao = next((o for o in assunto["opcoes"] if o["id"] == escolha_id), None)
        return opcao["resposta"] if opcao else None

    def chat_emote_roteiro(contato_id, historico):
        icone = globals().get("vn_emote_icone")
        if not icone or (store.chat_remoto_ativado and not chat_is_offline(contato_id)):
            return None
        if not historico or historico[-1][0] != "assistant":
            return None
        ultima = historico[-1][1]
        for (cid, assunto_id, escolha_id), tipo in CHAT_EMOTES_ROTEIRO.items():
            if cid != contato_id:
                continue
            texto = _chat_resposta_curada(cid, assunto_id, escolha_id)
            if texto is not None and __(texto) == ultima:
                return icone(tipo, 56)
        return None

    CHAT_EMOTE_PROVEDORES.append(chat_emote_roteiro)

    def chat_emote(contato_id):
        for provedor in CHAT_EMOTE_PROVEDORES:
            emote = provedor(contato_id, store.chat_history)
            if emote is not None:
                return emote
        return None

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
    # Presença real: contato conhecido e disponível agora. O modo remoto só diz
    # por onde a conversa trafega; não comprova que a pessoa possa receber mensagem.
    $ contato_disponivel = chat_roteiro_acessivel(chat_contato_ativo)
    $ pode_enviar = (remoto and contato_disponivel and not is_waiting and user_input.strip() != "")
    $ assuntos = chat_roteiro_assuntos(chat_contato_ativo)
    $ opcoes = chat_roteiro_opcoes(chat_contato_ativo)
    $ pendente_local = chat_roteiro_pendente(chat_contato_ativo)

    # O resultado da thread só entra no histórico na interação principal,
    # depois de conferir o contato e a requisição que abriram a conversa.
    timer 0.1 repeat True action Function(drain_pending_response)
    if not remoto and pendente_local:
        timer 1.0 action Function(ui_manter_tela, chat_roteiro_entregar, chat_contato_ativo, pendente_local)

    add Solid("#000000b0")

    # Aparelho: corpo escuro, barra de estado (hora ficcional, sinal e bateria
    # ilustrativos; nada disso é mecânica) e o conteúdo da conversa. O status
    # do contato e o modo da conversa são os dados reais.
    frame:
        align (0.5, 0.5)
        background Solid("#05080b")
        padding (18, 14)
        xsize 880
        vbox:
            spacing 10
            add Solid("#1c2833") xysize (120, 8) xalign 0.5
            frame:
                background Solid("#16212b")
                padding (22, 6)
                xsize 844
                hbox:
                    xfill True
                    text ("%02d:%02d" % (game_hour, game_minute)) size 20 color "#d9e3ea" yalign 0.5 id "chat_hora"
                    hbox:
                        xalign 1.0
                        yalign 0.5
                        spacing 14
                        # Sinal: quatro barras. Bateria: contorno e carga. Só ilustração.
                        hbox:
                            spacing 3
                            yalign 1.0
                            for h in (6, 10, 14, 18):
                                add Solid("#d9e3ea") xysize (5, h) yalign 1.0
                        hbox:
                            spacing 2
                            yalign 0.5
                            frame:
                                background Solid("#d9e3ea")
                                padding (2, 2)
                                frame:
                                    background Solid("#16212b")
                                    padding (2, 2)
                                    add Solid("#62cf86") xysize (22, 10)
                            add Solid("#d9e3ea") xysize (3, 8) yalign 0.5

            frame:
                style "nb_painel"
                padding (30, 22)
                xsize 844
                vbox:
                    spacing 12

                    hbox:
                        xsize 784
                        spacing 18
                        fixed:
                            xysize (88, 88)
                            yalign 0.5
                            add Transform(retrato_atual, xysize=(88, 88), fit="contain") id "chat_retrato"
                            $ emote_celular = chat_emote(chat_contato_ativo)
                            if emote_celular is not None:
                                add emote_celular pos (50, -16) id "chat_emote"
                        vbox:
                            yalign 0.5
                            spacing 2
                            text "[char_name]" style "nb_titulo" size 34
                            hbox:
                                spacing 8
                                # Disponibilidade escrita e em cor; o ponto só reforça.
                                add Solid(("#62cf86" if contato_disponivel else "#7d8894")) xysize (12, 12) yalign 0.5
                                text (_("Disponível agora") if contato_disponivel else _("Indisponível agora")) style "nb_dica" size 20 id "chat_status_contato"
                            text chat_mode_status style "nb_dica" size 20 xmaximum 560
                            text chat_contexto_resumo() style "nb_dica" size 20 xmaximum 560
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
                        ysize (390 if maior else 420)
                        yadjustment chat_adj
                        draggable True
                        mousewheel True
                        pagekeys True
                        vscrollbar_keyboard_focus True
                        scrollbars "vertical"
                        vscrollbar_unscrollable "hide"

                        vbox:
                            spacing 10
                            xsize 760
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

                    if pendente_local and not remoto:
                        text _("[char_name] está digitando...") style "nb_dica" size tam id "chat_digitando_local"
                    elif is_waiting:
                        hbox:
                            spacing 18
                            text _("[char_name] está digitando...") style "nb_dica" size tam yalign 0.5
                            textbutton _("Usar resposta local"):
                                style "nb_botao"
                                text_size 22
                                id "chat_usar_local"
                                action Function(chat_usar_resposta_local)

                    # Compositor: assuntos e respostas ficam numa área própria,
                    # visível também quando o histórico está vazio.
                    add Solid("#99ccff55") ysize 2 xsize 784
                    if not contato_disponivel:
                        text _("Esta pessoa está indisponível agora. Você pode ler o histórico e conversar depois.") style "nb_dica"
                    elif not remoto and not pendente_local:
                        if opcoes or assuntos:
                            text (_("Como responder?") if opcoes else _("Sobre o que conversar?")) style "nb_texto" size tam
                            viewport:
                                id "chat_escolhas_rolagem"
                                style_prefix "nb"
                                ymaximum (170 if maior else 150)
                                yinitial 0.0
                                mousewheel True
                                draggable True
                                pagekeys True
                                scrollbars "vertical"
                                vscrollbar_keyboard_focus True
                                vbox:
                                    spacing 8
                                    xsize 760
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

                    if remoto and contato_disponivel:
                      hbox:
                        xfill True
                        spacing 12
                        # Borda na cor de destaque: mostra onde o texto entra.
                        frame:
                            background Solid(gui.accent_color)
                            padding (3, 3)
                            xsize 620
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
                                    xmaximum 580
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
