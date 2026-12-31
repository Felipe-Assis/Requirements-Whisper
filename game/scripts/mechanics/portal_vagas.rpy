# portal_vagas.rpy
# -------------------------------
# CURRÍCULO E PORTAL DE VAGAS (abertura, scene_1_quarto)
# -------------------------------
# Só apresentação: as telas devolvem dados e a cena decide o que muda.
# - curriculo_inicial devolve {"nome", "genero"} já sanitizados.
# - portal_vagas devolve "saude" | "startup" | "corporativo" somente depois de
#   "Candidatar-me" + confirmação. Comparar, abrir detalhes e voltar não mexem
#   em chosen_job, relógio, contatos nem itens.
# O conteúdo das vagas vem das bíblias das rotas (docs/rotas) e dos dados de
# ROUTES/AMIGOS_DATA. Marcas são imagens; todo o texto é renderizado pelo motor.

init 2 python:
    import re as _portal_re

    CURRICULO_NOME_MAX = 24
    CURRICULO_NOME_PADRAO = "Alex"
    CURRICULO_GENEROS = ("Feminino", "Masculino", "Outro")
    # Mesmos caracteres que o input antigo recusava: viram tag ou interpolação.
    CURRICULO_NOME_PROIBIDOS = "{}[]\\"

    def curriculo_sanitizar(nome, genero):
        nome = "".join(c for c in (nome or "") if c not in CURRICULO_NOME_PROIBIDOS and c.isprintable())
        nome = nome.strip()[:CURRICULO_NOME_MAX].strip() or CURRICULO_NOME_PADRAO
        # Nome e tratamento são opcionais: a narração não depende do tratamento.
        return {"nome": nome, "genero": genero if genero in CURRICULO_GENEROS else ""}

    # O convite promete o horário que a primeira cena da rota usa de fato.
    PORTAL_VAGAS = [
        {
            "id": "saude",
            "marca": "images/brands/byebyefumo_icon.png",
            "nome_curto": _("ByeByeFumo · ISR-UG"),
            "titulo": _("Estágio em desenvolvimento de um sistema web para a saúde"),
            "produto": _("ByeByeFumo, sistema web para acompanhar o tratamento do tabagismo em atendimentos clínicos."),
            "proposito": _("Apoiar pessoas que querem parar de fumar. O projeto aproxima engenharia de software e cuidado: entender o atendimento vem antes de programar."),
            "ambiente": _("Parceria entre a universidade e o instituto. Equipe de oito pessoas de desenvolvimento e duas médicas que conversam com o projeto."),
            "atividades": [
                _("Entrevistar profissionais de saúde e registrar o que elas precisam."),
                _("Especificar o cadastro de pacientes com casos de uso e critérios de aceitação."),
                _("Testar com dados fictícios e preparar a implantação."),
            ],
            "aprendizagem": [
                _("Entrevista e levantamento de requisitos"),
                _("Casos de uso e inspeção de requisitos"),
                _("Arquitetura, testes, segurança e implantação"),
            ],
            "convite": _("no prédio da equipe"),
            "convite_local": MAPA_LUGARES["predio_projeto"]["nome"],
            "convite_hora": (13, 30),
            "equipe": ["developer_requirements", "developer_test", "developer_coding", "developer_ai"],
        },
        {
            "id": "startup",
            "marca": "images/brands/granago_icon.png",
            "nome_curto": _("GranaGo"),
            "titulo": _("Estágio em desenvolvimento mobile para educação financeira"),
            "produto": _("GranaGo, aplicativo para universitários acompanharem os gastos do mês."),
            "proposito": _("Ajudar estudantes a confiar no controle dos próprios gastos. O app está em beta com estudantes e ainda tem o que aprender."),
            "ambiente": _("Startup pequena e dinâmica: quatro pessoas no time, o CEO e uma estudante que usa o app. Decisões rápidas e pouco processo formal."),
            "atividades": [
                _("Ouvir estudantes e transformar problemas em histórias de usuário."),
                _("Combinar o que entra na primeira versão (MVP) e o que fica de fora."),
                _("Testar o app no celular e lançar uma versão antes do semestre."),
            ],
            "aprendizagem": [
                _("Histórias de usuário e MVP"),
                _("Escopo e prioridades"),
                _("Testes de aplicativo e entrega"),
            ],
            "convite": _("no casarão da GranaGo"),
            "convite_local": _("Casarão da GranaGo"),
            "convite_hora": (9, 0),
            "equipe": ["st_mentora", "st_techlead", "st_mobile", "st_qualidade"],
        },
        {
            "id": "corporativo",
            "marca": "images/brands/compasso_icon.png",
            "nome_curto": _("Grupo Vértice · SGC"),
            "titulo": _("Estágio em manutenção de sistemas legados em uma grande empresa"),
            "produto": _("SGC, sistema de chamados internos do Grupo Vértice em uso desde 2008, e o módulo novo Compasso, construído ao lado dele."),
            "proposito": _("Evoluir o sistema sem apagar o conhecimento de quem já trabalha com ele. Os chamados continuam chegando durante a mudança."),
            "ambiente": _("Distribuidora de energia de grande porte, com processos definidos, permissões e gestão de mudanças. Quatro pessoas na equipe, uma supervisora e uma pessoa solicitante."),
            "atividades": [
                _("Investigar chamados e regras do sistema legado com quem o usa."),
                _("Revisar permissões e histórico antes de mudar qualquer coisa."),
                _("Preparar uma entrega que passe pela gestão de mudanças."),
            ],
            "aprendizagem": [
                _("Levantamento em um sistema legado"),
                _("Regras de negócio, permissões e dados"),
                _("Implantação controlada"),
            ],
            "convite": _("na torre do Grupo Vértice"),
            "convite_local": _("Torre do Grupo Vértice, equipe do SGC"),
            "convite_hora": (8, 50),
            "equipe": ["co_mentora", "co_legado", "co_dev", "co_qualidade"],
        },
    ]

    def portal_vaga(rota):
        return next(v for v in PORTAL_VAGAS if v["id"] == rota)

    def portal_hora_texto(hora):
        h, m = hora
        return "%dh%02d" % (h, m) if m else "%dh" % h

    def portal_convite_texto(rota):
        vaga = portal_vaga(rota)
        return __("Resposta ainda hoje: convite para as {hora}, {lugar}.").format(
            hora=portal_hora_texto(vaga["convite_hora"]), lugar=__(vaga["convite"]))

    PORTAL_CONVITE_DIA = _("Segunda-feira · Semana 1")

    def portal_empresa(rota):
        return __(ROUTES[rota]["empresa"])

    def portal_convite_confere(rota, arquivo):
        # Confere o convite contra a cena de chegada, sem executá-la.
        fonte = renpy.file(arquivo).read().decode("utf-8")
        # A cena pode definir outros horários (partida, trajeto): basta que o
        # horário de chegada prometido seja um deles.
        horarios = {(int(h), int(m)) for h, m in _portal_re.findall(r"set_time\((\d+),\s*(\d+)\)", fonte)}
        # A viagem inicial (Terra) recebe o destino e a hora de chegada.
        horarios |= {(int(h), int(m)) for h, m in _portal_re.findall(r'im_viagem_inicial\(\s*"[^"]+",\s*(\d+),\s*(\d+)', fonte)}
        h = _portal_re.search(r"game_hour = (\d+)", fonte)
        m = _portal_re.search(r"game_minute = (\d+)", fonte)
        if h and m:
            horarios.add((int(h.group(1)), int(m.group(1))))
        return portal_vaga(rota)["convite_hora"] in horarios


style pv_texto is nb_texto:
    size 26

style pv_rotulo is nb_secao:
    size 22

style pv_card is button:
    background Solid("#1f2730")
    hover_background Solid("#2a3a48")
    selected_background Solid("#2a3a48")
    padding (26, 24)
    xsize 470

style pv_card_text is nb_texto:
    hover_color "#ffffff"


# Moldura de notebook para as janelas da abertura (e, depois, o notebook do
# jogo): barra com título e hora ficcional, faixa na cor do contexto.
screen janela_notebook(titulo, cor="#99ccff", largura=1500, altura=900):
    frame:
        align (0.5, 0.5)
        background Solid("#05080b")
        padding (14, 14)
        vbox:
            frame:
                background Solid("#1c2833")
                xsize largura
                padding (22, 10)
                text titulo size 24 color "#d9e3ea" yalign 0.5 id "janela_titulo"
            add Solid(cor) ysize 4 xsize largura
            frame:
                style "nb_painel"
                xsize largura
                ysize altura
                padding (44, 30)
                transclude


screen portal_equipe(vaga, tam):
    hbox:
        spacing 22
        for cid in vaga["equipe"]:
            vbox:
                spacing 4
                xsize 150
                add Transform(AMIGOS_DATA[cid]["portrait"], xysize=(84, 84), fit="contain") xalign 0.5
                text __(AMIGOS_DATA[cid]["name"]) size (tam - 4) xalign 0.5 text_align 0.5 style "nb_texto"


screen portal_vagas():
    modal True
    zorder 60
    # Quem salvou com a confirmação aberta volta a ela, por cima dos detalhes da mesma vaga.
    default vista = ("detalhe" if portal_rascunho else "lista")
    default escolhida = (portal_rascunho or None)
    on "show" action If(portal_rascunho, Show("portal_confirmacao", rota=portal_rascunho))
    $ tam = 32 if texto_maior_ativo() else 26
    $ vaga = portal_vaga(escolhida) if escolhida else None

    if vista != "lista":
        key "game_menu" action SetScreenVariable("vista", "lista")

    add Solid("#000000b0")

    use janela_notebook(_("Portal de estágios"), cor=(HUD_ROTA_MARCA[escolhida][1] if escolhida and vista == "detalhe" else "#99ccff")):
        vbox:
            spacing 18
            if vista == "lista":
                text _("Três vagas de estágio estão abertas hoje. Abra os detalhes e compare antes de se candidatar.") style "nb_texto" size tam
                hbox:
                    spacing 28
                    for v in PORTAL_VAGAS:
                        button:
                            style "pv_card"
                            ysize (480 if tam > 26 else 410)
                            id ("portal_detalhes_" + v["id"])
                            default_focus (v["id"] == "saude")
                            alt (__(v["titulo"]) + ". " + portal_empresa(v["id"]))
                            action [SetScreenVariable("escolhida", v["id"]), SetScreenVariable("vista", "detalhe")]
                            vbox:
                                spacing 12
                                add Transform(Image(v["marca"], optimize_bounds=False), xysize=(120, 120), fit="contain")
                                text __(v["nome_curto"]) style "nb_secao" size (tam - 2)
                                text __(v["titulo"]) style "pv_card_text" size tam
                                text _("Ver detalhes") style "nb_dica" size (tam - 4) underline True
                hbox:
                    spacing 24
                    textbutton _("Comparar as três vagas"):
                        style "nb_botao"
                        text_size tam
                        id "portal_comparar"
                        action SetScreenVariable("vista", "comparar")
                    text _("Estágio de aprendizagem: nenhuma vaga promete efetivação, e nenhuma é a resposta certa.") style "nb_dica" size (tam - 6) yalign 0.5 xmaximum 900

            elif vista == "comparar":
                text _("Comparação das três vagas") style "nb_titulo" size (tam + 8)
                viewport:
                    id "portal_comparar_rolagem"
                    style_prefix "nb"
                    ysize 600
                    mousewheel True
                    draggable True
                    pagekeys True
                    arrowkeys True
                    scrollbars "vertical"
                    vscrollbar_unscrollable "hide"
                    vbox:
                        spacing 22
                        xsize 1400
                        hbox:
                            spacing 24
                            for v in PORTAL_VAGAS:
                                vbox:
                                    xsize 440
                                    spacing 8
                                    add Transform(Image(v["marca"], optimize_bounds=False), xysize=(72, 72), fit="contain")
                                    text __(v["nome_curto"]) style "nb_secao" size tam xmaximum 440
                                    textbutton _("Ver detalhes"):
                                        style "nb_botao"
                                        text_size (tam - 2)
                                        id ("portal_comparar_detalhes_" + v["id"])
                                        action [SetScreenVariable("escolhida", v["id"]), SetScreenVariable("vista", "detalhe")]
                        for chave, rotulo in (("produto", _("O produto")), ("proposito", _("Propósito")), ("ambiente", _("Equipe e ambiente"))):
                            vbox:
                                spacing 6
                                text rotulo style "nb_secao" size (tam - 2)
                                hbox:
                                    spacing 24
                                    for v in PORTAL_VAGAS:
                                        vbox:
                                            xsize 440
                                            text __(v[chave]) style "nb_texto" size (tam - 2) xmaximum 430
                        vbox:
                            spacing 6
                            text _("Atividades") style "nb_secao" size (tam - 2)
                            hbox:
                                spacing 24
                                for v in PORTAL_VAGAS:
                                    vbox:
                                        xsize 440
                                        spacing 6
                                        for a in v["atividades"]:
                                            text ("• " + __(a)) style "nb_texto" size (tam - 2) xmaximum 430
                        vbox:
                            spacing 6
                            text _("Temas de aprendizagem") style "nb_secao" size (tam - 2)
                            hbox:
                                spacing 24
                                for v in PORTAL_VAGAS:
                                    vbox:
                                        xsize 440
                                        spacing 6
                                        for a in v["aprendizagem"]:
                                            text ("• " + __(a)) style "nb_texto" size (tam - 2) xmaximum 430
                textbutton _("Voltar às vagas"):
                    style "nb_botao"
                    text_size tam
                    id "portal_comparar_voltar"
                    action SetScreenVariable("vista", "lista")

            else:
                hbox:
                    spacing 28
                    add Transform(Image(vaga["marca"], optimize_bounds=False), xysize=(120, 120), fit="contain") yalign 0.5
                    vbox:
                        yalign 0.5
                        spacing 4
                        text portal_empresa(vaga["id"]) style "nb_secao" size tam
                        text __(vaga["titulo"]) style "nb_texto" size (tam + 2) bold True xmaximum 1200
                viewport:
                    id "portal_detalhe_rolagem"
                    style_prefix "nb"
                    ysize 540
                    mousewheel True
                    draggable True
                    pagekeys True
                    arrowkeys True
                    scrollbars "vertical"
                    vscrollbar_unscrollable "hide"
                    vbox:
                        spacing 16
                        xsize 1400
                        for chave, rotulo in (("produto", _("O produto")), ("proposito", _("Propósito")), ("ambiente", _("Equipe e ambiente"))):
                            vbox:
                                spacing 4
                                text rotulo style "nb_secao" size (tam - 2)
                                text __(vaga[chave]) style "nb_texto" size tam xmaximum 1300
                        vbox:
                            spacing 4
                            text _("Quem você pode conhecer") style "nb_secao" size (tam - 2)
                            use portal_equipe(vaga, tam)
                        vbox:
                            spacing 4
                            text _("O que você vai fazer") style "nb_secao" size (tam - 2)
                            for a in vaga["atividades"]:
                                text ("• " + __(a)) style "nb_texto" size tam xmaximum 1300
                        vbox:
                            spacing 4
                            text _("O que você vai aprender") style "nb_secao" size (tam - 2)
                            for a in vaga["aprendizagem"]:
                                text ("• " + __(a)) style "nb_texto" size tam xmaximum 1300
                        text portal_convite_texto(vaga["id"]) style "nb_dica" size (tam - 2)
                hbox:
                    spacing 22
                    textbutton _("Voltar às vagas"):
                        style "nb_botao"
                        text_size tam
                        id "portal_detalhe_voltar"
                        action SetScreenVariable("vista", "lista")
                    textbutton _("Comparar as três"):
                        style "nb_botao"
                        text_size tam
                        id "portal_comparar"
                        action SetScreenVariable("vista", "comparar")
                    textbutton _("Candidatar-me"):
                        style "nb_botao"
                        text_size tam
                        id "portal_candidatar"
                        action Show("portal_confirmacao", rota=vaga["id"])


# Confirmação separada: modal por cima do portal, de modo que nada atrás dela
# receba foco. Esc ou "Voltar aos detalhes" fecham sem candidatar.
screen portal_confirmacao(rota):
    modal True
    zorder 70
    on "show" action Function(portal_rascunho_guarda, rota)
    key "game_menu" action [Function(portal_rascunho_guarda, ""), Hide("portal_confirmacao")]
    $ tam = 32 if texto_maior_ativo() else 26
    $ vaga = portal_vaga(rota)
    $ motivo = motivo_dados()
    add Solid("#000000a0")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1760
        vbox:
            spacing 22
            text _("Confirmar candidatura") style "nb_titulo"
            hbox:
                spacing 48
                vbox:
                    xsize 520
                    spacing 16
                    text __(vaga["titulo"]) style "nb_texto" size (tam + 2) bold True
                    text portal_empresa(rota) style "nb_secao" size tam
                    text __(vaga["produto"]) style "nb_texto" size tam id "portal_confirm_produto"
                    text _("Não existe vaga certa, e você não volta a escolher depois de enviar.") style "nb_texto" size tam
                    text portal_convite_texto(rota) style "nb_dica" size tam
                vbox:
                    xsize 1096
                    spacing 14
                    text _("Por que você quer este estágio?") style "nb_secao" size (tam + 4)
                    frame:
                        style "nb_documento"
                        padding (24, 18)
                        ysize (112 if texto_maior_ativo() else 92)
                        if motivo:
                            text __(motivo[2]) style "nb_documento_texto" size tam yalign 0.5 id "portal_motivo_frase"
                        else:
                            text _("{s}Busco crescimento em uma empresa inovadora{/s}") style "nb_documento_meta" size tam yalign 0.5 id "portal_motivo_frase" alt _("Busco crescimento em uma empresa inovadora. Riscado.")
                    text (__(motivo[3]) if motivo else _("Você começa a escrever. Serve para qualquer vaga do Brasil, e você apaga.")) style "nb_dica" size tam id "portal_motivo_nota" min_width 1096
                    vpgrid:
                        cols 2
                        spacing 12
                        for m in MOTIVOS_ESTAGIO:
                            textbutton __(m[1]):
                                style "painel_botao"
                                xsize 542
                                ysize (100 if texto_maior_ativo() else 66)
                                text_size tam
                                text_yalign 0.5
                                id ("portal_motivo_" + m[0])
                                default_focus (m[0] == (motivo or MOTIVOS_ESTAGIO[0])[0])
                                selected (motivo_estagio == m[0])
                                action SetVariable("motivo_estagio", m[0])
            hbox:
                spacing 24
                xalign 1.0
                textbutton _("Voltar aos detalhes"):
                    style "painel_botao"
                    text_size tam
                    id "portal_confirm_voltar"
                    # Alcança a coluna da esquerda: sem isto, a seta para baixo pulava para o menu rápido.
                    keyboard_focus_insets (-630, 0, 0, 0)
                    action [Function(portal_rascunho_guarda, ""), Hide("portal_confirmacao")]
                textbutton _("Enviar"):
                    style "painel_principal"
                    text_size tam
                    text_insensitive_color "#a4adb7"
                    id "portal_confirmar"
                    # O som da candidatura sai uma vez, no label; sem o clique genérico por cima.
                    activate_sound None
                    sensitive bool(motivo_estagio)
                    action [Hide("portal_confirmacao"), Return(rota)]


# Resposta recebida depois da candidatura confirmada. Dia, horário e local
# vêm dos dados da rota; só o botão continua a cena (não mexe no relógio).
screen convite_resposta(rota):
    modal True
    zorder 60
    $ tam = 32 if texto_maior_ativo() else 26
    $ vaga = portal_vaga(rota)
    $ cor = HUD_ROTA_MARCA[rota][1]
    add Solid("#000000b0")
    use janela_notebook(_("Caixa de entrada"), cor=cor, largura=1320, altura=(760 if texto_maior_ativo() else 680)):
        vbox:
            spacing 18
            hbox:
                spacing 24
                add Transform(Image(vaga["marca"], optimize_bounds=False), xysize=(84, 84), fit="contain") yalign 0.5
                vbox:
                    yalign 0.5
                    text portal_empresa(rota) style "nb_secao" size tam
                    text _("Resposta à sua candidatura") style "nb_texto" size (tam + 2) bold True
            text _("Recebemos a sua candidatura e queremos começar o estágio com você. Venha ainda hoje conhecer a equipe e o projeto.") style "nb_texto" size tam xmaximum 1180
            frame:
                style "nb_cartao"
                vbox:
                    spacing 6
                    text (_("Dia: ") + __(PORTAL_CONVITE_DIA)) style "nb_texto" size tam id "convite_dia"
                    text (_("Horário: ") + portal_hora_texto(vaga["convite_hora"])) style "nb_texto" size tam id "convite_hora"
                    text (_("Local: ") + __(vaga["convite_local"])) style "nb_texto" size tam id "convite_local"
            textbutton _("Preparar a saída"):
                style "nb_botao"
                text_size tam
                id "convite_continuar"
                default_focus True
                action Return(True)


screen curriculo_inicial():
    modal True
    zorder 60
    default nome = ""
    default genero = ""
    # No celular (variante small) a tela inteira vira poucos centímetros:
    # janela quase cheia, letra maior e botões largos.
    $ celular = renpy.variant("small")
    if celular:
        $ tam = 54 if texto_maior_ativo() else 46
        $ largura, altura, campo = 1720, 940, 1620
    else:
        $ tam = 32 if texto_maior_ativo() else 26
        $ largura, altura, campo = 1320, (700 if texto_maior_ativo() else 620), 760
    $ previa = curriculo_sanitizar(nome, genero)["nome"]
    # Com o teclado virtual, o nome só fica ativo no editor por toque; assim a
    # grade nunca cobre o tratamento nem o botão de salvar.
    $ toque = teclado_virtual_ativo()

    add Solid("#000000b0")

    use janela_notebook(_("Currículo"), largura=largura, altura=altura):
        vbox:
            spacing 22
            text _("Atualize o currículo antes de procurar vagas.") style "nb_texto" size tam
            vbox:
                spacing 8
                text _("Nome (opcional; sem nome, usamos Alex)") style "nb_secao" size (tam - 2)
                frame:
                    background Solid("#99ccff")
                    padding (3, 3)
                    xsize campo
                    if toque:
                        button:
                            id "curriculo_nome"
                            background Solid("#1f2730")
                            hover_background Solid("#2f4252")
                            padding (16, 12)
                            xfill True
                            alt (_("Editar nome: ") + previa)
                            action Show("editor_toque", alvo=ScreenVariableInputValue("nome", default=False), titulo=_("Nome no currículo"), limite=CURRICULO_NOME_MAX, excluir=CURRICULO_NOME_PROIBIDOS)
                            hbox:
                                spacing 16
                                text (nome or _("Toque para escrever")) size tam color ("#ffffff" if nome else "#9fb3c4") xsize (campo - 320)
                                text _("Editar nome") size (tam - 4) color "#99ccff" yalign 0.5
                    else:
                        frame:
                            background Solid("#1f2730")
                            padding (16, 12)
                            xfill True
                            input:
                                id "curriculo_nome"
                                value ScreenVariableInputValue("nome", default=True)
                                length CURRICULO_NOME_MAX
                                exclude CURRICULO_NOME_PROIBIDOS
                                size tam
                                color "#ffffff"
                text _("Até [CURRICULO_NOME_MAX] caracteres. Na história você será [previa!q].") style "nb_dica" size (tam - 4)
            vbox:
                spacing 8
                text _("Tratamento (opcional)") style "nb_secao" size (tam - 2)
                hbox:
                    spacing 18
                    for g, rotulo in (("Feminino", _("Feminino")), ("Masculino", _("Masculino")), ("Outro", _("Outro"))):
                        textbutton rotulo:
                            style "nb_botao"
                            text_size tam
                            if celular:
                                xsize 520
                                ysize 110
                                text_xalign 0.5
                                text_yalign 0.5
                            id ("curriculo_genero_" + g)
                            selected genero == g
                            # Tocar de novo desmarca: a escolha continua opcional.
                            action SetScreenVariable("genero", "" if genero == g else g)
            textbutton _("Salvar currículo e procurar vagas"):
                style "nb_botao"
                text_size tam
                if celular:
                    xsize campo
                    ysize 110
                    text_xalign 0.5
                    text_yalign 0.5
                id "curriculo_continuar"
                action Return(curriculo_sanitizar(nome, genero))


# Currículo: devolve nome e gênero ao store. Se a tela devolver algo inválido,
# o formulário antigo (input + menu) assume, sem travar a abertura.
label curriculo_preencher:
    call screen curriculo_inicial
    $ renpy.dynamic("curriculo_dados")
    $ curriculo_dados = _return
    if isinstance(curriculo_dados, dict) and curriculo_dados.get("genero") in CURRICULO_GENEROS + ("",):
        $ player_name = curriculo_dados["nome"]
        $ player_gender = curriculo_dados["genero"]
    else:
        call scene_1_quarto_curriculo_legado from _scene_1_curriculo_legado
    return

# Mostra a resposta da rota escolhida. Não cobra tempo.
label convite_candidatura:
    call screen convite_resposta(chosen_job if chosen_job in ROUTES else "saude")
    return

# Portal: devolve a rota candidatada e grava chosen_job. Não cobra tempo; o
# avanço narrativo continua na cena.
label portal_vagas_candidatura:
    call screen portal_vagas
    $ renpy.dynamic("portal_vaga_escolhida")
    $ portal_vaga_escolhida = _return
    $ portal_rascunho = ""
    if portal_vaga_escolhida in ("saude", "startup", "corporativo"):
        $ chosen_job = portal_vaga_escolhida
        # Abrir, comparar e voltar não chegam aqui: só a candidatura confirmada.
        $ inventario_feedback("confirmacao", "ui_confirm", 1)
        return portal_vaga_escolhida
    return None
