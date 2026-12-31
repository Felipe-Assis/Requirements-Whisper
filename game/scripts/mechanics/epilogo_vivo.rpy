# Epílogo vivo: o quarto à noite depois da entrega (notebook, celular, mural,
# tocador opcional) e o convite de outra vaga depois de apagar a luz.
# Nada aqui é obrigatório nem muda nota, amizade, registro ou conquista: os
# objetos só leem o que a partida já salvou. O fluxo fica em
# story/epilogue/scene_epilogo_conquistas_final.rpy.

# Foto presa no mural nesta partida (id de CG ou "quarto").
default epi_mural_cg = None
# A vaga do convite final, guardada para voltar dos créditos ao mesmo convite.
default epi_vaga = None
default epi_relogio = True
default epi_vaga_fala = ""
# A vaga que a pessoa explorou com Rafa na cozinha da semana 7 (id da rota). Vale só nesta partida.
default epi_vaga_explorada = None
# Lembrança opcional entre partidas: {"rota": id, "cg": id}, "curtiu" com o contato que recebeu
# aquela imagem e "outras" com as fotos mais antigas, no mesmo formato. Nada de nome ou texto livre;
# a validação descarta qualquer outra coisa.
default persistent.rw_mural_foto = None

init python:
    # CGs próprias de cada rota. "t1" é o quarto da abertura, comum às rotas.
    EPI_CGS_ROTA = {"saude": ("s1", "s4", "s6"), "startup": ("u1", "u2", "u5"),
                    "corporativo": ("c1", "c2", "c3")}
    EPI_QUARTO = "images/bg/planos/quarto_manha.webp"
    EPI_LEGENDAS = {
        "t1": _("A manhã em que tudo começou"),
        "quarto": _("O quarto, na manhã do primeiro dia"),
        "s1": _("O primeiro dia no prédio da equipe"),
        "s4": _("O aniversário surpresa"),
        "s6": _("A avaliação final"),
        "u1": _("A chegada ao casarão"),
        "u2": _("A entrevista com estudantes"),
        "u5": _("O lançamento"),
        "c1": _("O SGC na primeira manhã"),
        "c2": _("A comemoração da equipe"),
        "c3": _("A implantação"),
    }
    # Mensagens fixas e offline de quem chegou a 10. Não citam fato nem foto:
    # o jogo não guarda o que cada pessoa viveu com você para ser citado.
    EPI_MENSAGENS_10 = (
        _("Foi bom dividir estas oito semanas com você. Quando quiser conversar, este número continua aqui."),
        _("Me conta depois o que você resolveu fazer. Quero saber."),
        _("Sem pressa para responder. Só queria dizer que fez diferença ter você por perto."),
    )
    EPI_MENSAGEM_PERTO = _("Oito semanas passaram rápido. Quando quiser contar como foram para você, eu leio com calma.")
    # A vaga que não foi escolhida, com a pergunta que o próprio portal já
    # anunciava na abertura (campo "proposito"), sem revelar a história.
    EPI_OUTRA_VAGA = {"saude": "startup", "startup": "corporativo", "corporativo": "saude"}
    EPI_PERGUNTA_VAGA = {
        "saude": _("O que uma equipe precisa entender do atendimento antes de programar?"),
        "startup": _("O que faz um estudante confiar no controle dos próprios gastos?"),
        "corporativo": _("Como mudar um sistema de 2008 sem apagar o que quem o usa já sabe?"),
    }
    # O que ficou da demonstração vista com Rafa, para reconhecer a vaga.
    EPI_VISTO_NA_COZINHA = {
        "saude": _("Você e o Rafa viram a ficha de exemplo que parou no meio."),
        "startup": _("Você e o Rafa viram os dois almoços na lista de exemplo."),
        "corporativo": _("Você e o Rafa leram a manchete de 2008."),
    }

    def epi_tam(base):
        return base + (6 if texto_maior_ativo() else 0) + (6 if renpy.variant("small") else 0)

    def epi_transicao():
        # Versão estática com transições desligadas ou movimento reduzido.
        if _preferences.transitions == 0 or not persistent.vida_movimento:
            return None
        return Dissolve(0.8)

    # ---------- notebook ----------
    def epi_nota(rota=None):
        rota = rota or current_route()
        av = projeto_avaliar(rota)
        casos = list(av["casos"].values())
        status = av["status"]
        if status == "nao_avaliado":
            evidencia = __("Nenhuma revisão registrada na bancada.")
        else:
            evidencia = __("{a} de {t} casos aprovados no ensaio, revisão {r}.").format(
                a=sum(c["resultado"] == "aprovado" for c in casos), t=len(casos), r=av["revisao"])
        if status == "consistente":
            frase = __("Os casos demonstrados passaram no ensaio. O que ficou fora do escopo não foi avaliado.")
        elif status == "pendente":
            primeira = av["pendencias"][0] if av["pendencias"] else ""
            frase = __("Ainda há casos sem comprovação. O primeiro da lista: {p}.").format(p=__(primeira))
        elif status == "revisao":
            caso = next((c["titulo"] for c in casos if c["critica"]), "")
            frase = __("Uma falha crítica ficou registrada em {caso}. É o primeiro assunto da próxima conversa com a equipe.").format(caso=__(caso))
        else:
            frase = __("Nenhuma demonstração entrou nesta partida. As oito semanas aconteceram, mas a bancada ficou sem registro.")
        return {"status": status, "rotulo": __(projeto_status_texto(status)), "frase": frase,
                "evidencia": evidencia, "escopo": __(projeto_escopo(rota))}

    # ---------- celular ----------
    def epi_contatos_conhecidos():
        # Mesma ordem e mesmo critério da grade do celular (inclui Joice e a cidade).
        return [c for c in chat_contatos_ordem()
                if c in AMIGOS_DATA and getattr(store, "contato_" + c, False)]

    def epi_mensagens():
        # Quem você conheceu de fato e chegou a 10 de verdade (sem arredondar)
        # escreve. Sem ninguém em 10, escreve a pessoa conhecida mais próxima,
        # com um recado igualmente caloroso e sem citar fato que o jogo não guarda.
        conhecidos = epi_contatos_conhecidos()
        laco = [c for c in conhecidos if amizade_no_maximo(get_friendship_point(c))]
        if laco:
            return [(__(AMIGOS_DATA[c]["name"]), __(EPI_MENSAGENS_10[i % len(EPI_MENSAGENS_10)]))
                    for i, c in enumerate(laco)]
        if not conhecidos:
            return []
        perto = max(conhecidos, key=lambda c: (get_friendship_point(c), -conhecidos.index(c)))
        return [(__(AMIGOS_DATA[perto]["name"]), __(EPI_MENSAGEM_PERTO))]

    def epi_celular_sem_mensagem():
        return __("O celular fica quieto na mesa de cabeceira. A lista de contatos ainda está vazia, e a próxima semana pode começar por ela.")

    def epi_abrir_notebook():
        # Sem valor de retorno: um retorno encerraria a tela chamada do quarto.
        rw_audio_ui("notebook_open")
        renpy.show_screen("epilogo_painel", tipo="notebook")
        renpy.restart_interaction()

    def epi_abrir_celular():
        if epi_mensagens() or empresas_pode():
            rw_audio_sfx("cell_vibration")
        renpy.show_screen("epilogo_painel", tipo="celular")
        renpy.restart_interaction()

    # ---------- mural ----------
    def epi_fotos_permitidas(rota):
        return tuple(EPI_CGS_ROTA.get(rota, ())) + ("t1", "quarto") + tuple(jc_foto_id(rota, i) for i in range(FOTO_N))

    def epi_fotos_vistas(rota=None):
        # Só CG da rota que apareceu nesta partida; sem nenhuma, o quarto.
        rota = rota or current_route()
        vistas = getattr(store, "cg_vistas", None) or ()
        fotos = [c for c in tuple(EPI_CGS_ROTA.get(rota, ())) + ("t1",) if c in vistas and cg_disponivel(c)]
        if jc_feitos.get("foto") is not None and jc_foto and jc_foto["rota"] == rota:
            fotos.insert(0, jc_foto_id(rota, jc_feitos["foto"]))
        return fotos or ["quarto"]

    def epi_foto(cid, largura, altura):
        # Imagem inteira (contain), nunca recortada para caber.
        if jc_foto_de(cid):
            return foto_montada(*(jc_foto_de(cid) + (largura,)))
        if cid == "quarto":
            base = EPI_QUARTO
        elif CGS[cid].get("monitor"):
            base = cg_composta(cid)
        else:
            base = CGS[cid]["arquivo"]
        return Transform(base, fit="contain", xysize=(largura, altura))

    def epi_legenda(cid):
        if cid == "s4" and jl_legenda_festa():
            return __(jl_legenda_festa())
        if jc_foto_de(cid):
            return __("Foto da equipe: {titulo}").format(titulo=__(foto_titulo(*jc_foto_de(cid))))
        return __(EPI_LEGENDAS.get(cid, EPI_LEGENDAS["quarto"]))

    def epi_prender(cid):
        if cid in epi_fotos_vistas() and store.epi_mural_cg != cid:
            store.epi_mural_cg = cid
            rw_audio_sfx("paper_clip")
            renpy.restart_interaction()

    def epi_lembranca():
        dado = persistent.rw_mural_foto
        # No store, "dict" é o revertível; o persistent pode voltar como dict comum.
        if not hasattr(dado, "get"):
            return None
        rota, cid = dado.get("rota"), dado.get("cg")
        if rota not in ROUTES or cid not in epi_fotos_permitidas(rota):
            return None
        if cid != "quarto" and not jc_foto_de(cid) and not cg_disponivel(cid):
            return None
        return {"rota": rota, "cg": cid}

    def epi_guardar_lembranca():
        cid = store.epi_mural_cg
        if cid not in epi_fotos_vistas():
            return
        persistent.rw_mural_foto = {"rota": current_route(), "cg": cid}
        renpy.save_persistent()
        rw_audio_sfx("paper_clip")
        renpy.restart_interaction()

    def epi_tirar_lembranca():
        persistent.rw_mural_foto = None
        renpy.save_persistent()
        renpy.restart_interaction()

    # ---------- tocador ----------
    def epi_tocador_acao():
        # Contrato com o tocador: origem="epilogo" (validado na integração).
        return Show("music_player", origem="epilogo")

    # ---------- convite ----------
    def epi_outra_vaga(rota=None):
        rota = rota or current_route()
        visto = store.epi_vaga_explorada
        if visto not in EPI_PERGUNTA_VAGA or visto == rota:
            visto = None
        alvo = visto or EPI_OUTRA_VAGA.get(rota, "startup")
        vaga = portal_vaga(alvo)
        return {"rota": alvo, "visto": __(EPI_VISTO_NA_COZINHA[visto]) if visto else "", "nome": __(vaga["nome_curto"]), "titulo": __(vaga["titulo"]),
                "pergunta": __(EPI_PERGUNTA_VAGA[alvo])}

    def epi_fechar_painel(tipo):
        if tipo == "notebook":
            rw_audio_ui("notebook_close")
        renpy.hide_screen("epilogo_painel")
        renpy.restart_interaction()


# ---------------- estilos ----------------
# Etiquetas de papel, como as notas do mural; foco e hover na cor da luminária.
style epi_etiqueta is button:
    background Solid("#efe6d2")
    hover_background Solid("#e8b765")
    selected_background Solid("#c9d8c2")
    padding (22, 12)

style epi_etiqueta_text is text:
    color "#1d2a30"
    size 28

style epi_luz is button:
    background Solid("#0f1a22e6")
    hover_background Solid("#e8b765")
    padding (30, 18)

style epi_luz_text is text:
    color "#f4eee3"
    hover_color "#1d2a30"
    size 30

# Tela pequena e toque: alvos maiores.
style epi_etiqueta:
    variant "small"
    padding (28, 18)

style epi_etiqueta_text:
    variant "small"
    size 36

style epi_luz:
    variant "small"
    padding (36, 22)

style epi_luz_text:
    variant "small"
    size 38


# ---------------- o quarto ----------------
label epilogo_quarto:
    $ jogos_epilogo = True
    $ set_time(21, 30)
    scene bg quarto_noite
    with fade
    "Oito semanas. Já é noite, e você ainda não guardou a mochila nem apagou a luz do quarto." id epilogo_quarto_954b343c
    window hide
label epilogo_quarto_ficar:
    call screen epilogo_quarto
    if _return == "empresas":
        call empresas_caso from _epilogo_empresas_caso
        window hide
        jump epilogo_quarto_ficar
    # Qualquer outro retorno apaga a luz, inclusive um valor padrão de ferramenta.
    $ rw_audio_ui("epilogo_interruptor")
    # A escolha do tocador volta para a trilha do roteiro, sem esperar nada.
    if rw_player_owned:
        $ rw_player_devolver_roteiro()
    show epi_escuro
    $ renpy.with_statement(epi_transicao())
    window auto
    return

screen epilogo_quarto():
    zorder 40
    $ dica = epi_tam(22)

    # Foto presa nesta partida, no canto livre do mural de cortiça.
    if epi_mural_cg:
        frame:
            pos (308, 252)
            background Solid("#efe6d2")
            padding (6, 6)
            add epi_foto(epi_mural_cg, 164, 92)

    # Notebook e celular nos mesmos lugares da manhã da abertura. A tela do celular está acesa.
    add Transform(quarto_objeto_imagem("notebook"), matrixcolor=TintMatrix("#aab8ff") * BrightnessMatrix(-0.12)):
        pos QUARTO_OBJETOS["notebook"]["pos"]
    add Transform(quarto_objeto_imagem("celular"), matrixcolor=BrightnessMatrix(-0.04)):
        pos QUARTO_OBJETOS["celular"]["pos"]

    # A lâmpada queimada do varal da festa (st_14), com o número dela, no canto livre da escrivaninha.
    if jl_feitos.get("lampada"):
        add Transform(jl_img("lampada_queimada"), matrixcolor=TintMatrix("#aab8ff") * BrightnessMatrix(-0.12), rotate=78, ysize=46, fit="contain") pos (1362, 584) anchor (0.5, 0.5)
        # O número fica numa etiqueta de papel, encostada no bocal.
        frame:
            background Solid("#c7b695")
            padding (7, 1)
            anchor (0.0, 0.5)
            pos (1380, 586)
            text str(jl_feitos["lampada"]["numero"]) size 18 color "#253e43"

    textbutton _("Notebook"):
        style "epi_etiqueta"
        id "epi_notebook"
        anchor (0.5, 1.0)
        pos (1679, 548)
        default_focus True
        action Function(epi_abrir_notebook)
        alt _("Notebook: a nota da entrega")
    textbutton _("Celular"):
        style "epi_etiqueta"
        id "epi_celular"
        anchor (0.5, 1.0)
        pos (262, 588)
        action Function(epi_abrir_celular)
        alt _("Celular: mensagens")
    # A mensagem da Bia já aparece na tela do aparelho; abrir é escolha de quem joga.
    if empresas_pode() and not empresas_feitos:
        button:
            style "epi_etiqueta"
            id "epi_bia"
            pos (330, 596)
            xsize 560
            padding (14, 12)
            action Function(epi_abrir_celular)
            alt (__("Celular: mensagem da Bia.") + " " + empresas_mensagens()[0])
            hbox:
                spacing 14
                add Transform(AMIGOS_DATA["st_estudante"]["portrait"], xysize=(78, 66), fit="cover") yalign 0.5
                vbox:
                    text empresas_nome("st_estudante") style "epi_etiqueta_text" size epi_tam(22) bold True substitute False
                    text __("O GranaGo me mostrou um lembrete de consulta médica.") style "epi_etiqueta_text" size epi_tam(20) xmaximum 430 substitute False
    textbutton _("Mural"):
        style "epi_etiqueta"
        id "epi_mural"
        anchor (0.5, 0.0)
        pos (307, 392)
        action Show("epilogo_painel", tipo="mural")
        alt _("Mural: prender uma lembrança")
    if rw_player_owned:
        textbutton _("Tocador"):
            style "epi_etiqueta"
            id "epi_tocador"
            anchor (0.5, 1.0)
            pos (640, 610)
            action epi_tocador_acao()
            alt _("Tocador: ouvir uma música do caminho")

    text _("Toque num objeto, ou use as setas e Enter. Nada aqui é obrigatório."):
        size dica
        color "#f4eee3"
        outlines [(2, "#0f1a22", 0, 0)]
        anchor (0.0, 1.0)
        pos (40, 1040)
        xmaximum 1200
    textbutton _("Apagar a luz"):
        style "epi_luz"
        id "epi_luz"
        anchor (1.0, 1.0)
        # O canto de baixo recebe o aviso do autosave da semana 8.
        pos (1880, 945)
        action Return("luz")

screen epilogo_painel(tipo):
    modal True
    zorder 80
    $ tam = epi_tam(28)
    $ rota = current_route()
    key "game_menu" action Function(epi_fechar_painel, tipo)
    add Solid("#05080cb8")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1400
        ymaximum 980
        vbox:
            spacing 18
            if tipo == "notebook":
                $ nota = epi_nota(rota)
                text _("A última página do notebook") style "nb_titulo"
                frame:
                    background Solid("#efe6d2")
                    padding (32, 26)
                    xfill True
                    vbox:
                        spacing 10
                        text nota["rotulo"] size (tam + 6) color "#1d2a30" bold True id "epi_nota_status" substitute False
                        text nota["frase"] size tam color "#1d2a30" id "epi_nota_frase" substitute False
                        text nota["evidencia"] size (tam - 4) color "#3c4b51" substitute False
                text nota["escopo"] style "nb_dica" size epi_tam(22) substitute False
                hbox:
                    spacing 20
                    box_wrap True
                    textbutton _("Abrir a demonstração completa"):
                        style "nb_botao"
                        id "epi_demonstracao"
                        action Show("projeto_painel", rota=rota, em_cena=False)
                    textbutton _("Abrir o resumo da jornada"):
                        style "nb_botao"
                        id "epi_resumo"
                        action Show("resumo_rota", consulta=True)
                    textbutton _("Álbum de finais"):
                        style "nb_botao"
                        id "epi_album"
                        action Show("finais_album")
            elif tipo == "celular":
                $ mensagens = epi_mensagens()
                $ da_bia = empresas_pode()
                $ recado = empresas_recado()
                text _("Celular") style "nb_titulo"
                if mensagens or da_bia:
                    viewport:
                        id "epi_mensagens"
                        ymaximum 600
                        mousewheel True
                        draggable True
                        scrollbars "vertical"
                        vscrollbar_unscrollable "hide"
                        vbox:
                            spacing 14
                            if da_bia:
                                frame:
                                    background Solid("#1f2730")
                                    padding (26, 18)
                                    xsize 1260
                                    vbox:
                                        spacing 8
                                        text empresas_nome("st_estudante") size (tam - 2) color "#e8b765" bold True substitute False
                                        for msg in empresas_mensagens():
                                            text msg size tam color "#f4eee3" substitute False
                                        textbutton (_("Chamar outra dupla") if empresas_feitos else _("Ajudar a Bia")):
                                            style "painel_principal"
                                            id "epi_ajudar_bia"
                                            action [Hide("epilogo_painel"), Return("empresas")]
                            for nome, msg in ([recado] if recado else []) + mensagens:
                                frame:
                                    background Solid("#1f2730")
                                    padding (26, 18)
                                    xsize 1260
                                    vbox:
                                        spacing 6
                                        text nome size (tam - 2) color "#e8b765" bold True substitute False
                                        text msg size tam color "#f4eee3" substitute False
                else:
                    text epi_celular_sem_mensagem() size tam color "#f4eee3" id "epi_celular_vazio" substitute False
            else:
                $ fotos = epi_fotos_vistas(rota)
                $ lembranca = epi_lembranca()
                text _("Mural") style "nb_titulo"
                text _("Escolha uma imagem desta partida para prender no mural.") size tam color "#f4eee3"
                hbox:
                    spacing 18
                    box_wrap True
                    for cid in fotos:
                        button:
                            style "epi_etiqueta"
                            id ("epi_foto_" + cid)
                            padding (10, 10)
                            selected (epi_mural_cg == cid)
                            action Function(epi_prender, cid)
                            alt epi_legenda(cid)
                            vbox:
                                spacing 6
                                add epi_foto(cid, 296, 167)
                                text (epi_legenda(cid) + (__(" (no mural)") if epi_mural_cg == cid else "")):
                                    style "epi_etiqueta_text"
                                    size epi_tam(20)
                                    xmaximum 296
                                    substitute False
                hbox:
                    spacing 20
                    box_wrap True
                    textbutton _("Ver na moldura"):
                        style "nb_botao"
                        id "epi_moldura_abrir"
                        sensitive bool(epi_mural_cg)
                        action Show("epilogo_moldura", cid=epi_mural_cg)
                    if epi_mural_cg and not (lembranca and lembranca["cg"] == epi_mural_cg and lembranca["rota"] == rota):
                        textbutton (_("Trocar a foto que ficou no quarto") if lembranca else _("Deixar esta foto no quarto para a próxima partida")):
                            style "nb_botao"
                            id "epi_lembranca_guardar"
                            action Function(epi_guardar_lembranca)
                    if lembranca:
                        textbutton _("Tirar a foto do quarto"):
                            style "nb_botao"
                            id "epi_lembranca_tirar"
                            action Function(epi_tirar_lembranca)
                text _("A foto que fica no quarto guarda só qual imagem e qual empresa, neste aparelho. Nome, textos e favores não entram."):
                    style "nb_dica"
                    size epi_tam(22)
            textbutton (_("Fechar o notebook") if tipo == "notebook" else _("Guardar o celular") if tipo == "celular" else _("Voltar ao quarto")):
                style "nb_botao"
                id "epi_painel_fechar"
                xalign 1.0
                action Function(epi_fechar_painel, tipo)

# A foto inteira, sem HUD nem caixa de fala, para olhar ou capturar com o
# próprio aparelho. O jogo não grava imagem nem arquivo.
screen epilogo_moldura(cid):
    modal True
    zorder 400
    default dica = True
    key "game_menu" action Hide("epilogo_moldura")
    key "K_RETURN" action Hide("epilogo_moldura")
    key "K_KP_ENTER" action Hide("epilogo_moldura")
    add Solid("#06080b")
    button:
        id "epi_moldura_fechar"
        xfill True
        yfill True
        background None
        action Hide("epilogo_moldura")
        alt _("Fechar a moldura")
    vbox:
        xalign 0.5
        ypos 56
        spacing 18
        frame:
            xalign 0.5
            background Solid("#efe6d2")
            padding (14, 14)
            add epi_foto(cid, 1440, 810)
        text epi_legenda(cid) size epi_tam(40) color "#f4eee3" xalign 0.5 substitute False
        text __(portal_vaga(current_route())["nome_curto"]) size epi_tam(24) color "#b9c3c7" xalign 0.5 substitute False
    if dica:
        timer 3.0 action SetScreenVariable("dica", False)
        text _("Toque, Enter ou Esc para voltar."):
            size epi_tam(22)
            color "#b9c3c7"
            align (0.98, 0.98)

# Luz apagada: só a janela continua clara. Fica na camada da cena, acima do
# fundo e abaixo das telas, para não escurecer a fala nem as opções do menu.
image epi_escuro = Fixed(
    Solid("#03060cd8", xpos=0, ypos=0, xysize=(1920, 92)),
    Solid("#03060cd8", xpos=0, ypos=490, xysize=(1920, 590)),
    Solid("#03060cd8", xpos=0, ypos=92, xysize=(960, 398)),
    Solid("#03060cd8", xpos=1418, ypos=92, xysize=(502, 398)),
    Solid("#03060c70", xpos=960, ypos=92, xysize=(458, 398)),
    xysize=(1920, 1080))

# Título de abertura: a frase e a empresa; a nota técnica em cartão separado.
screen epilogo_titulo():
    zorder 20
    $ nota = epi_nota()
    frame:
        pos (120, 150)
        background Solid("#0f1a22f5")
        padding (56, 44)
        xmaximum 1000
        vbox:
            spacing 10
            text _("Oito semanas depois") size epi_tam(84) color "#f4eee3" bold True id "epi_titulo"
            text __(portal_vaga(current_route())["nome_curto"]) size epi_tam(34) color "#e8b765" substitute False
    frame:
        pos (1220, 150)
        xsize 580
        background Solid("#efe6d2")
        padding (36, 30)
        vbox:
            spacing 8
            text _("Revisão técnica") size epi_tam(24) color "#4a5a60"
            text nota["rotulo"] size epi_tam(36) color "#1d2a30" bold True id "epi_titulo_estado" substitute False
            text nota["evidencia"] size epi_tam(24) color "#1d2a30" substitute False

# Depois da luz: a outra vaga do portal, como uma notificação no escuro.
screen epilogo_convite(vaga):
    zorder 60
    frame:
        xalign 0.5
        ypos 90
        xsize 1000
        background Solid("#0f1a22f2")
        padding (40, 30)
        vbox:
            spacing 10
            text _("Portal de vagas · a vaga continua aberta") size epi_tam(22) color "#b9c3c7"
            text vaga["nome"] size epi_tam(36) color "#e8b765" bold True substitute False id "epi_convite_nome"
            text vaga["titulo"] size epi_tam(26) color "#f4eee3" substitute False
            if vaga.get("visto"):
                text vaga["visto"] size epi_tam(24) color "#f4eee3" substitute False id "epi_convite_visto"
            text vaga["pergunta"] size epi_tam(28) color "#f4eee3" italic True substitute False
