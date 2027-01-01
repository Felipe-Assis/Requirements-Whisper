# chat_screen.rpy
# -------------------------------
# UI/FLUXO DO CHAT (apenas screen + label)
# -------------------------------
# Dados: AMIGOS_DATA e CHAT_ROTEIROS. Histórico e escolhas ficam no save.
# Estilos:  cel_* -> scripts/mechanics/celular_home.rpy

init python:
    # Sinal no canto da foto, só para a última mensagem recebida e só quando há marca.
    # O valor é o nome de um desenho da pasta de VN_EMOTE_ARTE, sem rosto.
    # Respostas do roteiro: (contato, assunto, escolha ou None).
    CHAT_EMOTES_ROTEIRO = {
        ("developer_requirements", "apresentacao", None): "exclamacao",
        ("st_mentora", "apresentacao", None): "gota",
        ("st_mobile", "apresentacao", None): "exclamacao",
    }
    # Mensagens que chegam pela história: (conversa, entrega de conversa_entregar).
    CHAT_SINAIS = {}

    def chat_sinal(cid, tamanho=56):
        mensagens = conversa_mensagens(cid)
        if not persistent.vn_emotes or not mensagens or mensagens[-1]["autor"] == "user":
            return None
        entrega = mensagens[-1]["id"]
        nome = CHAT_SINAIS.get((cid, entrega)) or next((n for (c, assunto, escolha), n in CHAT_EMOTES_ROTEIRO.items()
            if c == cid and _chat_roteiro_id({"assunto": assunto, "escolha": escolha}, "assistant") == entrega), None)
        arquivo = VN_EMOTE_ARTE.format(nome)
        return Transform(arquivo, xysize=(tamanho, tamanho)) if nome and renpy.loadable(arquivo) else None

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

    def chat_valor_junto(texto):
        # Espaço que não quebra: "R$" e o número ficam na mesma linha.
        return texto.replace("R$ ", "R$\u00a0")

    def chat_audio_parar():
        # Ao sair, o áudio do balão para mesmo com a sustentação da voz ligada. Outra voz continua.
        tocando = renpy.music.get_playing("voice")
        if tocando and any(tocando == m["audio"] for m in conversa_mensagens(chat_contato_ativo)):
            renpy.music.stop(channel="voice", fadeout=0)

    def chat_status():
        cid = store.chat_contato_ativo
        if cid in CEL_GRUPOS:
            return ", ".join(im_nome(p) for p in CEL_GRUPOS[cid][1]) + " " + __("e você")
        if not chat_roteiro_acessivel(cid):
            return __("Indisponível agora")
        return contato_recado(cid) or __("Disponível agora")

    def chat_fundo_respostas():
        # Reta em cima e com os cantos do aparelho embaixo, em qualquer altura.
        return Fixed(Window(Null(), style="empty", background=Solid("#ffffff"), bottom_margin=58, xfill=True, yfill=True),
                     Transform("gui/celular/rodape.png", crop=(0, 270, 612, 60), yalign=1.0))

    # O balão de quem joga usa um tom claro da empresa; o texto continua escuro nos três.
    def chat_balao_meu():
        return {"startup": "#e6dcfb", "saude": "#d9e6fd", "corporativo": "#eedfe9"}.get(cel_rota(), "#dfe6ee")

transform chat_curtida_entrada:
    on show:
        alpha 0.0
        yoffset 5
        easeout 0.14 alpha 1.0 yoffset 0

screen chat_curtida(cid, mensagem, indice, mensagens, quem, toque=False):
    $ entrega = mensagem["id"]
    $ grupo = cid in CEL_GRUPOS
    $ polegar = grupo or cid in PAPO_POLEGAR
    $ icone = "polegar" if polegar else "coracao"
    $ cor = "#28569c" if polegar else "#bf3159"
    if mensagem["autor"] == "user":
        $ pessoa = papo_curtiu(cid, entrega, mensagens)
        if pessoa:
            frame:
                style "empty"
                id ("chat_curtiu_" + str(indice))
                at (chat_curtida_entrada if hud_movimento() else Transform())
                background rw_placa("#ffffff", "#c0c7d2")
                padding (7, 5)
                yalign 1.0
                xoffset 28
                alt __("{nome} curtiu sua mensagem").format(nome=im_nome(pessoa))
                hbox:
                    spacing 4
                    if grupo:
                        add contato_redondo(pessoa, 32)
                    add rw_icone(icone + "_cheio", cor, 30) yalign 0.5
    else:
        $ curti = (cid, entrega) in papo_curtidas
        button:
            style "cel_folha_botao"
            id ("chat_curtir_" + str(indice))
            alt (_("Você curtiu. Desfazer curtida") if curti else __("Curtir mensagem de {nome}").format(nome=quem))
            action Function(papo_curtir, cid, entrega)
            background (rw_placa("#ffffff", "#c0c7d2") if curti else None)
            hover_background rw_placa("#ffffff", "#17141f", foco=True)
            xysize ((112, 112) if toque else (44, 44))
            yalign 1.0
            xoffset (0 if toque else -18)
            padding (0, 0)
            if curti:
                add rw_icone(icone + "_cheio", cor, 46 if toque else 30) align (0.5, 0.5) at (chat_curtida_entrada if hud_movimento() else Transform())
            else:
                add rw_icone(icone, "#606978", 42 if toque else 27) align (0.5, 0.5)

# Foto: caminho da imagem, ou a foto da câmera do jogo (logic/fotos.rpy). Áudio: caminho do arquivo; o texto da mensagem é a transcrição. Voz só há em português.
# largura: o máximo do balão. Sem ela, vale a medida do celular.
# Nas cenas de conversa ao lado do celular, o remetente identifica o contato.
screen chat_balao(mensagem, indice, mensagens, tam, largura=None, cid=None):
    $ meu = mensagem["autor"] == "user"
    $ toque = cid is not None and renpy.variant("touch")
    $ grupo = cid in CEL_GRUPOS
    $ limite = largura or (460 if grupo else 510)
    if toque and not meu:
        # Reserve a curtida, o vão e, no grupo, o retrato do autor.
        $ limite = (836 if largura else 572) - 120 - (60 if grupo else 0)
    $ lado = min(420, limite - 36)
    $ quem = _("Você") if meu else im_nome(mensagem["autor"])
    $ fundo = chat_balao_meu() if meu else "#ffffff"
    $ citada = next((m for m in mensagens if m["id"] == mensagem["citacao"]), None) if mensagem["citacao"] else None
    # Numa sequência da mesma pessoa, nome e retrato aparecem uma vez.
    $ primeira = indice == 0 or mensagens[indice - 1]["autor"] != mensagem["autor"]
    hbox:
        xalign (1.0 if meu else 0.0)
        order_reverse meu
        spacing 8
        if meu:
            use chat_curtida(cid, mensagem, indice, mensagens, quem)
        if grupo and not meu:
            if primeira:
                add contato_redondo(mensagem["autor"], 52)
            else:
                null width 52
        frame:
            style "empty"
            background rw_placa(fundo)
            padding (18, 10)
            bottom_margin 12
            xmaximum limite
            vbox:
                spacing 4
                if primeira or not grupo:
                    text quem style "cel_escuro" size tam - 4 bold True color ("#4b5160" if meu else cel_cor()) substitute False
                if citada:
                    frame:
                        style "empty"
                        background Fixed(Solid("#0000000f"), Solid(cel_cor(), xsize=4))
                        padding (14, 6, 10, 6)
                        text ("%s: %s" % (__("Você") if citada["autor"] == "user" else im_nome(citada["autor"]), chat_valor_junto(citada["texto"]))) style "cel_escuro" size tam - 3 color "#3c4452" substitute False
                if mensagem["foto"] in ("print:antes", "print:depois"):
                    add print_imagem(mensagem["foto"], lado, 302 if mensagem["foto"] == "print:antes" else 160) alt mensagem["texto"]
                elif isinstance(mensagem["foto"], dict):
                    add foto_imagem(mensagem["foto"], lado, lado) alt mensagem["texto"] id ("chat_foto_" + str(indice))
                elif mensagem["foto"] and renpy.loadable(mensagem["foto"]):
                    add Transform(mensagem["foto"], xysize=(lado, lado), fit="contain") alt mensagem["texto"] id ("chat_foto_" + str(indice))
                if mensagem["audio"] and _preferences.language is None and renpy.loadable(mensagem["audio"]):
                    textbutton _("Ouvir"):
                        style "cel_folha_botao"
                        id ("chat_audio_" + str(indice))
                        if toque:
                            yminimum 112
                            xminimum 112
                            text_yalign .5
                            text_size 31
                        action Play("voice", mensagem["audio"])
                texto_destaque chat_valor_junto(chat_texto_literal(mensagem["texto"])) fundo fundo style "cel_escuro" size tam substitute False id ("chat_mensagem_" + str(indice))
                if chat_quando(mensagem):
                    hbox:
                        xalign 1.0
                        spacing 6
                        # Um tique: enviada. Dois: alguém já respondeu.
                        # A Vó vê na hora, mesmo quando não escreve de volta.
                        $ lida = meu and (chat_contato_ativo == "vo" or any(m["autor"] != "user" for m in mensagens[indice + 1:]))
                        text chat_quando(mensagem) style "cel_escuro" size (31 if toque else 22 if texto_maior_ativo() else 18) color "#4b5160" yalign 0.5 substitute False:
                            alt (chat_quando(mensagem) + ((", " + (__("lida") if lida else __("enviada"))) if meu else ""))
                        if meu:
                            fixed:
                                xysize (32, 22)
                                yalign 0.5
                                add rw_icone("visto", "#4b5160", 22) id ("chat_tique_" + str(indice))
                                if lida:
                                    add rw_icone("visto", "#4b5160", 22) xpos 9 id ("chat_tique_lida_" + str(indice))
        if not meu:
            use chat_curtida(cid or mensagem["autor"], mensagem, indice, mensagens, quem, toque)

screen chat_opcao(rotulo, acao, wid, tam):
    button:
        style "cel_folha_botao"
        background rw_placa("#ffffff", cel_cor())
        padding (18, 11)
        xsize 560
        if renpy.variant("touch"):
            yminimum 112
        id wid
        action acao
        text chat_valor_junto(rotulo) style "cel_folha_botao_text" size tam xalign 0.0 text_align 0.0 substitute False

# --- TELA DE CHAT ---
screen chat_with_backend(char_name=NOME_DEVELOPER_REQUIREMENTS, char_image="images/characters/developer_requirements/portrait.png"):
    modal True
    zorder 120

    default chat_adj = ui.adjustment(ranged=chat_rolar_para_o_fim)
    $ maior = texto_maior_ativo()
    $ toque = renpy.variant("touch")
    $ tam = (34 if maior else 31) if toque else (28 if maior else 23)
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
        if not papo_sem_hora:
            use celular_hora()
        hbox:
            pos ((0, 38) if toque else (12, 42))
            spacing 12
            button:
                style "cel_voltar"
                padding ((36, 36) if toque else (8, 24))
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
                    if chat_contato_ativo == "joice" and namorando():
                        add "gui/finais/coracao.png" xysize (40, 40) pos (60, 58) id "chat_coracao"
                    $ sinal = chat_sinal(chat_contato_ativo)
                    if sinal:
                        add sinal pos (60, -20) id "chat_emote"
                # O sinal passa da foto: este espaço evita que ele encoste no nome.
                null width 10
            vbox:
                yalign 0.5
                xmaximum ((516 if grupo else 398) - (44 if toque else 0))
                text "[char_name]" style "cel_texto" size (34 if maior else 30) bold True
                text chat_status() style "cel_texto" size (24 if maior else 20) id "chat_status_contato" substitute False

        # As respostas têm a altura do que mostram; a conversa fica com o resto.
        side "t c b":
            ypos 150
            xysize (612, 858)
            yfill True
            vbox:
                if faixa:
                    use encontro_faixa(contato_disponivel)
                if resumo:
                    frame:
                        style "empty"
                        background Solid("#fff3cf")
                        padding (22, 8)
                        xsize 612
                        text resumo style "cel_escuro" size (31 if toque else 24 if maior else 20) id "chat_resumo" substitute False
            frame:
                style "empty"
                xsize 612
                left_padding 12
                viewport:
                    id "chat_log"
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
                            use chat_balao(mensagem, indice, mensagens, tam, cid=chat_contato_ativo)
                        if pendente_local:
                            text _("[char_name] está digitando...") style "cel_escuro" size tam - 2 italic True color "#3c4452" id "chat_digitando_local"
                        null height 6
            frame:
                style "empty"
                id "chat_respostas"
                background chat_fundo_respostas()
                xsize 612
                ymaximum (514 if toque else 430)
                padding (22, 8 if toque else 14, 14, 28)
                vbox:
                    spacing 10
                    if grupo:
                        text _("Ler sem responder é normal.") style "cel_escuro" size tam - 2 color "#3c4452"
                    elif not contato_disponivel:
                        text _("Esta pessoa está indisponível agora. Você pode ler o histórico e conversar depois.") style "cel_escuro" size tam
                    elif not pendente_local:
                        if chat_contato_ativo == "vo" and vo_pode_ligar():
                            use chat_opcao(__("Ligar de volta"), Return(("ligar", "vo_s3")), "chat_ligar", tam)
                        elif chat_contato_ativo == "vo" and vo_espera():
                            text _("Hoje não é um bom dia para ligar. Dá para falar com ela depois.") style "cel_escuro" size tam - 2 color "#3c4452" id "chat_outro_dia"
                        if opcoes or assuntos:
                            text (_("Como responder?") if opcoes else _("Sobre o que conversar?")) style "cel_escuro" size tam - 2 color "#3c4452"
                            viewport:
                                id "chat_escolhas_rolagem"
                                viewport_yfill False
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
                                    for opcao in opcoes:
                                        use chat_opcao(__(opcao["texto"]), Function(ui_manter_tela, chat_roteiro_escolher, chat_contato_ativo, opcao["assunto_id"], opcao["id"]), "chat_escolha_" + opcao["id"], tam)
                                    if opcoes and assuntos:
                                        text _("Ou fale de outra coisa") style "cel_escuro" size tam - 2 color "#3c4452"
                                    for assunto in assuntos:
                                        use chat_opcao(__(assunto["titulo"]), Function(ui_manter_tela, chat_roteiro_escolher, chat_contato_ativo, assunto["id"]), "chat_assunto_" + assunto["id"], tam)
                        elif chat_despediu:
                            text _("Vocês já se despediram. Para falar de outra coisa, abra a conversa de novo.") style "cel_escuro" size tam id "chat_despedida"
                        else:
                            text _("Por enquanto, vocês colocaram a conversa em dia. Novos assuntos aparecem ao longo da história.") style "cel_escuro" size tam

# --- LABEL GENÉRICO DE CHAT ---
label chat_amigo:
    # Durante a fala abaixo dá para abrir a mochila e conversar com outra pessoa no Papo.
    # Por isso o contato fica guardado aqui, e a conversa só abre depois da fala.
    $ renpy.dynamic("chat_cid", "char_name", "char_image", "amigo_info")
    $ chat_cid = amigo_selecionado
    $ joice_pontos_acertar()
    python:
        # Busca os dados do amigo selecionado
        amigo_info = AMIGOS_DATA.get(chat_cid, None)
        if amigo_info:
            char_name = amigo_info["name"]
            char_image = amigo_info["portrait"]

        else:
            char_name = _("Contato")
            char_image = "images/characters/doutora_1/portrait.png"
    if chat_roteiro_acessivel(chat_cid):
        "Você decide conversar com [char_name]."
    else:
        "Você abre a conversa com [char_name] para reler. Não dá para mandar mensagem agora."
    $ amigo_selecionado = chat_cid = globals().get("chat_cid") or amigo_selecionado
    $ chat_abrir(chat_cid)
    call screen chat_with_backend(char_name=char_name, char_image=char_image)
    $ chat_audio_parar()
    $ chat_fechar()
    "Você fecha o app de conversas."
    return
