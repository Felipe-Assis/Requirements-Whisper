# chat_screen.rpy
# -------------------------------
# UI/FLUXO DO CHAT (apenas screen + label)
# -------------------------------
# Dados: AMIGOS_DATA e CHAT_ROTEIROS. Histórico e escolhas ficam no save.
# Estilos:  cel_* -> scripts/mechanics/celular_home.rpy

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
        if not icone:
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

init python:
    def chat_linhas():
        """As mensagens da conversa aberta. O par antigo, sem hora, vale para saves de antes do Papo."""
        mensagens = conversa_mensagens(store.chat_contato_ativo)
        if len(mensagens) == len(store.chat_history) or store.chat_contato_ativo in CEL_GRUPOS:
            return mensagens
        return [{"id": str(i), "autor": "user" if autor == "user" else store.chat_contato_ativo, "texto": texto,
                 "citacao": None, "foto": None, "audio": None, "semana": None, "hora": None}
                for i, (autor, texto) in enumerate(store.chat_history)]

    def chat_quando(mensagem):
        if not mensagem["hora"]:
            return ""
        if mensagem["semana"] and mensagem["semana"] != cel_semana():
            return __("semana {n}, {hora}").format(n=mensagem["semana"], hora=mensagem["hora"])
        return mensagem["hora"]

    def chat_status():
        cid = store.chat_contato_ativo
        if cid in CEL_GRUPOS:
            return ", ".join(im_nome(p) for p in CEL_GRUPOS[cid][1]) + " " + __("e você")
        if not chat_roteiro_acessivel(cid):
            return __("Indisponível agora")
        return contato_recado(cid) or __("Disponível agora")

    # O balão de quem joga usa um tom claro da empresa; o texto continua escuro nos três.
    def chat_balao_meu():
        return {"startup": "#e6dcfb", "saude": "#d9e6fd", "corporativo": "#eedfe9"}.get(cel_rota(), "#dfe6ee")

# Foto: caminho da imagem. Áudio: caminho do arquivo; o texto da mensagem é a transcrição.
screen chat_balao(mensagem, indice, mensagens, tam):
    $ meu = mensagem["autor"] == "user"
    $ grupo = chat_contato_ativo in CEL_GRUPOS
    $ quem = _("Você") if meu else im_nome(mensagem["autor"])
    $ fundo = chat_balao_meu() if meu else "#ffffff"
    $ citada = next((m for m in mensagens if m["id"] == mensagem["citacao"]), None) if mensagem["citacao"] else None
    # Numa sequência da mesma pessoa, nome e retrato aparecem uma vez.
    $ primeira = indice == 0 or mensagens[indice - 1]["autor"] != mensagem["autor"]
    hbox:
        xalign (1.0 if meu else 0.0)
        spacing 8
        if grupo and not meu:
            if primeira:
                add contato_redondo(mensagem["autor"], 52)
            else:
                null width 52
        frame:
            style "empty"
            background rw_placa(fundo)
            padding (18, 10)
            xmaximum (460 if grupo else 510)
            vbox:
                spacing 4
                if primeira or not grupo:
                    text quem style "cel_escuro" size tam - 4 bold True color ("#4b5160" if meu else cel_cor()) substitute False
                if citada:
                    frame:
                        style "empty"
                        background Fixed(Solid("#0000000f"), Solid(cel_cor(), xsize=4))
                        padding (14, 6, 10, 6)
                        text ("%s: %s" % (__("Você") if citada["autor"] == "user" else im_nome(citada["autor"]), citada["texto"])) style "cel_escuro" size tam - 3 color "#3c4452" substitute False
                if mensagem["foto"] and renpy.loadable(mensagem["foto"]):
                    add Transform(mensagem["foto"], xysize=(420, 260), fit="cover") alt mensagem["texto"]
                if mensagem["audio"] and renpy.loadable(mensagem["audio"]):
                    textbutton _("Ouvir"):
                        style "cel_folha_botao"
                        id ("chat_audio_" + str(indice))
                        action Play("sound", mensagem["audio"])
                texto_destaque chat_texto_literal(mensagem["texto"]) fundo fundo style "cel_escuro" size tam substitute False id ("chat_mensagem_" + str(indice))
                if chat_quando(mensagem):
                    text chat_quando(mensagem) style "cel_escuro" size (22 if texto_maior_ativo() else 18) color "#4b5160" xalign 1.0 substitute False

screen chat_opcao(rotulo, acao, wid, tam):
    button:
        style "cel_folha_botao"
        background rw_placa("#ffffff", cel_cor())
        padding (18, 11)
        xsize 560
        id wid
        action acao
        text rotulo style "cel_folha_botao_text" size tam xalign 0.0 text_align 0.0 substitute False

# --- TELA DE CHAT ---
screen chat_with_backend(char_name=NOME_DEVELOPER_REQUIREMENTS, char_image="images/characters/developer_requirements/portrait.png"):
    modal True
    zorder 120

    default chat_adj = ui.adjustment(ranged=chat_rolar_para_o_fim)
    $ maior = texto_maior_ativo()
    $ tam = 28 if maior else 23
    $ grupo = chat_contato_ativo in CEL_GRUPOS
    # Saves com o chat aberto podem conservar o caminho antigo no argumento.
    $ retrato_atual = AMIGOS_DATA.get(chat_contato_ativo, {}).get("portrait", char_image)
    $ contato_disponivel = chat_roteiro_acessivel(chat_contato_ativo)
    $ assuntos = chat_roteiro_assuntos(chat_contato_ativo)
    $ opcoes = chat_roteiro_opcoes(chat_contato_ativo)
    $ pendente_local = chat_roteiro_pendente(chat_contato_ativo)
    $ mensagens = chat_linhas()
    $ resumo = "" if grupo else chat_contexto_resumo()
    $ faixa = chat_contato_ativo == "joice" and encontro_situacao() not in (None, "fechado")

    if pendente_local:
        timer 1.0 action Function(ui_manter_tela, chat_roteiro_entregar, chat_contato_ativo, pendente_local)

    key "game_menu" action Return()
    use celular_corpo(papel=AlphaMask(Fixed(Solid("#e8ecef"), Solid(cel_cor(), ysize=150), xysize=(612, 1008)), "gui/celular/mascara.png")):
        text ("%02d:%02d" % (game_hour, game_minute)) style "cel_texto" size 21 bold True pos (34, 14) id "chat_hora"
        hbox:
            pos (12, 46)
            spacing 12
            button:
                style "cel_botao"
                background None
                padding (8, 24)
                yalign 0.5
                id "chat_fechar"
                alt _("Fechar a conversa")
                action Return()
                add rw_icone("volta", "#ffffff", 40)
            if not grupo:
                fixed:
                    xysize (88, 88)
                    yalign 0.5
                    add rw_placa_redonda("#ffb7ce" if faixa and namorando() else "#ffffff", 92) offset (-2, -2)
                    add AlphaMask(Transform(rosto_vivo(retrato_atual), xysize=(88, 88), fit="cover"), Transform("gui/celular/redondo.png", xysize=(88, 88))) id "chat_retrato"
                    $ emote_celular = chat_emote(chat_contato_ativo)
                    if emote_celular is not None:
                        add emote_celular pos (50, -16) id "chat_emote"
                    if chat_contato_ativo == "joice" and namorando():
                        add "gui/finais/coracao.png" xysize (40, 40) pos (60, 58) id "chat_coracao"
            vbox:
                yalign 0.5
                xmaximum 420
                text "[char_name]" style "cel_texto" size (34 if maior else 30) bold True
                text chat_status() style "cel_texto" size (24 if maior else 20) id "chat_status_contato" substitute False

        vbox:
            ypos 150
            if faixa:
                use encontro_faixa(contato_disponivel)
            if resumo:
                frame:
                    style "empty"
                    background Solid("#fff3cf")
                    padding (22, 8)
                    xsize 612
                    text resumo style "cel_escuro" size (24 if maior else 20) id "chat_resumo" substitute False

            fixed:
                # O que sobra da tela depois do cabeçalho, das faixas e das respostas.
                ysize (858 - (330 if maior else 290) - (64 if faixa else 0) - (76 if resumo else 0))
                viewport:
                    id "chat_log"
                    xpos 12
                    xsize 594
                    yadjustment chat_adj
                    draggable True
                    mousewheel True
                    pagekeys True
                    scrollbars "vertical"
                    vscrollbar_keyboard_focus True
                    vscrollbar_unscrollable "hide"
                    vscrollbar_base_bar Solid("#cfd5da")
                    vscrollbar_thumb Solid("#5d6472")
                    vscrollbar_hover_thumb Solid("#17141f")
                    vscrollbar_xsize 12
                    vbox:
                        spacing 10
                        xsize 572
                        null height 4
                        if not mensagens and contato_disponivel:
                            text _("Escolha um assunto abaixo para começar a conversa.") style "cel_escuro" size tam
                        for indice, mensagem in enumerate(mensagens):
                            use chat_balao(mensagem, indice, mensagens, tam)
                        if pendente_local:
                            text _("[char_name] está digitando...") style "cel_escuro" size tam - 2 italic True color "#3c4452" id "chat_digitando_local"
                        null height 6

        # Assuntos e respostas ficam embaixo, sempre à vista.
        frame:
            style "empty"
            background Transform("gui/celular/rodape.png", crop=(0, 0 if maior else 40, 612, 330 if maior else 290))
            yalign 1.0
            xysize (612, 330 if maior else 290)
            padding (22, 14, 14, 24)
            vbox:
                spacing 10
                if grupo:
                    text _("Ler sem responder é normal.") style "cel_escuro" size tam - 2 color "#3c4452"
                elif not contato_disponivel:
                    text _("Esta pessoa está indisponível agora. Você pode ler o histórico e conversar depois.") style "cel_escuro" size tam
                elif not pendente_local:
                    if opcoes or assuntos:
                        text (_("Como responder?") if opcoes else _("Sobre o que conversar?")) style "cel_escuro" size tam - 2 color "#3c4452"
                        viewport:
                            id "chat_escolhas_rolagem"
                            yinitial 0.0
                            mousewheel True
                            draggable True
                            scrollbars "vertical"
                            vscrollbar_keyboard_focus True
                            vscrollbar_unscrollable "hide"
                            vscrollbar_base_bar Solid("#dcdfe5")
                            vscrollbar_thumb Solid("#5d6472")
                            vscrollbar_hover_thumb Solid("#17141f")
                            vscrollbar_xsize 12
                            vbox:
                                spacing 10
                                xsize 562
                                if opcoes:
                                    for opcao in opcoes:
                                        use chat_opcao(__(opcao["texto"]), Function(ui_manter_tela, chat_roteiro_escolher, chat_contato_ativo, opcao["assunto_id"], opcao["id"]), "chat_escolha_" + opcao["id"], tam)
                                else:
                                    for assunto in assuntos:
                                        use chat_opcao(__(assunto["titulo"]), Function(ui_manter_tela, chat_roteiro_escolher, chat_contato_ativo, assunto["id"]), "chat_assunto_" + assunto["id"], tam)
                    elif chat_despediu:
                        text _("Vocês já se despediram. Para falar de outra coisa, abra a conversa de novo.") style "cel_escuro" size tam id "chat_despedida"
                    else:
                        text _("Por enquanto, vocês colocaram a conversa em dia. Novos assuntos aparecem ao longo da história.") style "cel_escuro" size tam

# --- LABEL GENÉRICO DE CHAT ---
label chat_amigo:
    $ joice_pontos_acertar()
    $ chat_abrir(amigo_selecionado)
    python:
        # Busca os dados do amigo selecionado
        amigo_info = AMIGOS_DATA.get(amigo_selecionado, None)
        if amigo_info:
            char_name = amigo_info["name"]
            char_image = amigo_info["portrait"]

        else:
            char_name = _("Contato")
            char_image = "images/characters/doutora_1/portrait.png"
    if chat_roteiro_acessivel(amigo_selecionado):
        "Você decide conversar com [char_name]."
    else:
        "Você abre a conversa com [char_name] para reler. Não dá para mandar mensagem agora."
    call screen chat_with_backend(char_name=char_name, char_image=char_image)
    $ chat_fechar()
    "Você fecha o app de conversas."
    return
