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

    # O cartaz de cada vaga no mural: foto, quem assina e a frase curta.
    VAGAS_CARTAZ = {
        "saude": {"foto": "images/bg/fachada_instituto_manha.png", "nome": _("ByeByeFumo"), "quem": _("Instituto de Saúde Respiratória"),
                  "titulo": _("Desenvolver um sistema web para a saúde"),
                  "pergunta": _("O que uma equipe precisa entender do atendimento antes de programar?")},
        "startup": {"foto": "images/bg/casarao_exterior_manha.png", "nome": _("GranaGo"), "quem": _("Startup, quatro pessoas no time"),
                    "titulo": _("Desenvolver um aplicativo de gastos"),
                    "pergunta": _("O que faz um estudante confiar no controle dos próprios gastos?")},
        "corporativo": {"foto": "images/bg/torre_vertice_exterior_manha.png", "nome": _("Grupo Vértice"), "quem": _("SGC e Compasso"),
                        "titulo": _("Manter sistemas legados em uma grande empresa"),
                        "pergunta": _("Como mudar um sistema de 2008 sem apagar o que quem o usa já sabe?")},
    }

    def vagas_minha():
        """A vaga desta partida, ou None antes da candidatura."""
        return store.chosen_job if store.chosen_job in ROUTES else None

    def vagas_vivida(rota):
        """Rota que já chegou ao fim em alguma partida deste aparelho."""
        return rota in finais_album()["faixas"]

    def vagas_marca(rota):
        if rota == vagas_minha():
            return __("✓ Você está aqui")
        return __("✓ Você já viveu esta") if vagas_vivida(rota) else ""

    def vagas_epilogo():
        return bool(store.epi_vaga) or renpy.get_screen("epilogo_quarto") is not None

    def vagas_foto(rota, larg, alt):
        foto = Transform(VAGAS_CARTAZ[rota]["foto"], xysize=(1920, 1080))
        meia = min(1080, 1920 * alt // larg)
        return Transform(foto, crop=((1920 - meia * larg // alt) // 2, (1080 - meia) // 2, meia * larg // alt, meia), xysize=(larg, alt))

    def vagas_mural(l, h):
        """O feltro do mural, com os furinhos."""
        partes = [(0, 0), Solid("#66776d", xysize=(l, h))]
        for y in range(0, h, 56):
            partes += [(0, y), Solid("#5c6c63", xysize=(l, min(28, h - y)))]
        return Fixed(Composite((l, h), *partes), xysize=(l, h))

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


style pv_texto is app_nb_texto:
    size 26

style pv_rotulo is app_nb_secao:
    size 22

style pv_card is button:
    background Solid("#1f2730")
    hover_background Solid("#2a3a48")
    selected_background Solid("#2a3a48")
    padding (26, 24)
    xsize 470

style pv_card_text is app_nb_texto:
    hover_color "#ffffff"


# Moldura de notebook para as janelas da abertura (e, depois, o notebook do
# jogo): barra com título e hora ficcional, faixa na cor do contexto.
screen janela_notebook(titulo, cor="#99ccff", largura=1500, altura=900, tam_titulo=24):
    frame:
        align (0.5, 0.5)
        background Solid("#05080b")
        padding (14, 14)
        vbox:
            frame:
                background Solid("#1c2833")
                xsize largura
                padding (22, 10)
                text titulo font gui.aparelho_text_font size tam_titulo color "#d9e3ea" yalign 0.5 id "janela_titulo"
            add Solid(cor) ysize 4 xsize largura
            frame:
                style "nb_painel"
                xsize largura
                ysize altura
                padding (44, 30)
                transclude


# Um cartaz do mural. Os três têm a mesma estrutura, para nenhum puxar a escolha: só a faixa muda de cor.
# `lendo` troca a chamada pela lista do que se faz.
screen vaga_cartaz(rota, larg, alto, rot, acao, wid, lendo=False, primeiro=False, toque=False):
    $ v = VAGAS_CARTAZ[rota]
    $ dados = portal_vaga(rota)
    $ letra = "#1d2a30"
    $ forte = {"saude": "#1f56b0", "startup": "#5b3bc4", "corporativo": "#7d3350"}[rota]
    $ marca = vagas_marca(rota)
    $ mini = Transform(Image(dados["marca"], optimize_bounds=False), xysize=(54, 54), fit="contain")
    fixed:
        xysize (larg, alto)
        frame:
            style "empty"
            background Solid("#ffffff")
            xysize (larg, alto)
            vbox:
                frame:
                    style "empty"
                    background Solid(forte)
                    padding (24, 22, 20, 12)
                    xfill True
                    hbox:
                        spacing 14
                        # As marcas têm cor própria e sumiriam na faixa.
                        fixed:
                            xysize (66, 66)
                            yalign .5
                            add Solid("#ffffff")
                            add mini align (.5, .5)
                        vbox:
                            yalign .5
                            text v["nome"] style "app_t" size (32 if toque else 28) bold True color "#ffffff"
                            text v["quem"] style "app_t" size (28 if toque else 22) color "#ffffff" layout "nobreak" at app_aperta(.8)
                add vagas_foto(rota, larg, 84 if toque else 100 if lendo else 160)
                viewport:
                    id ("vaga_texto_" + wid)
                    xysize (larg - 12, alto - 382 if toque else alto - 352 + (30 if lendo else 0))
                    mousewheel True
                    draggable True
                    # Só o cartaz aberto ouve o teclado. No fim do texto, as setas voltam a mudar o foco.
                    pagekeys lendo
                    arrowkeys lendo
                    scrollbars "vertical"
                    style_prefix "app"
                    vscrollbar_keyboard_focus False
                    frame:
                        style "empty"
                        padding (28, 12, 8, 8)
                        vbox:
                            xsize (larg - 60)
                            spacing 9
                            if lendo:
                                text _("O que você vai fazer") style "app_t" size app_tam(25) bold True color forte
                                for linha in dados["atividades"]:
                                    text ("• " + __(linha)) style "app_t" size app_tam(22) color letra
                                text _("O que você vai aprender") style "app_t" size app_tam(25) bold True color forte
                                for linha in dados["aprendizagem"]:
                                    text ("• " + __(linha)) style "app_t" size app_tam(22) color letra
                            else:
                                text v["titulo"] style "app_t" size (menu_tam_toque() if toque else app_tam(26)) bold True color forte
                                text v["pergunta"] style "app_t" size (menu_tam_toque() if toque else app_tam(23)) color letra
        frame:
            style "empty"
            background Solid("#eef0e2")
            padding (12, 4)
            pos (24, alto - (178 if toque else 122))
            text _("Estágio com bolsa") style "app_t" size (31 if toque else 22) bold True color "#1d2a30"
        button:
            style "app_b"
            id wid
            pos (24, alto - (130 if toque else 78))
            xysize (larg - 48, 112 if toque else 58)
            background app_contorno(letra, 3)
            hover_background app_fundo("#ffd45e")
            default_focus (60 if primeiro else 0)
            action acao
            alt (__(rot) + ": " + __(v["nome"]) + ". " + __(v["titulo"]) + ". " + __("Estágio com bolsa") + (". " + marca if marca else ""))
            text rot style "app_t" size (menu_tam_toque() if toque else app_tam(23)) color letra hover_color "#1d2a30" align (.5, .5)
        add AtelieDisco(26, "#dfe4e6") pos (larg // 2 - 13, -13)
        add AtelieDisco(12, "#ffffff") pos (larg // 2 - 9, -10)
        if marca:
            frame:
                style "empty"
                background Solid("#ffd45e" if rota == vagas_minha() else "#ffffff")
                padding (16, 8)
                align (1.0, 0.0)
                offset (12, -22)
                text marca id ("vaga_marca_" + rota) style "app_t" size (31 if toque else 23) bold True color "#241b05"

style portal_botao is app_nb_botao
style portal_botao_text is app_nb_botao_text

style portal_botao:
    variant "touch"
    yminimum 112

style portal_botao_text:
    variant "touch"
    yalign 0.5

screen portal_equipe(vaga, tam):
    hbox:
        spacing 22
        for cid in vaga["equipe"]:
            vbox:
                spacing 4
                xsize 150
                add Transform(AMIGOS_DATA[cid]["portrait"], xysize=(84, 84), fit="contain") xalign 0.5
                text __(AMIGOS_DATA[cid]["name"]) size (31 if renpy.variant("touch") else tam - 4) xalign 0.5 text_align 0.5 style "app_nb_texto"


screen portal_vagas():
    modal True
    zorder 60
    # Quem salvou com a confirmação aberta volta a ela, por cima dos detalhes da mesma vaga.
    default vista = ("detalhe" if portal_rascunho else "lista")
    default escolhida = (portal_rascunho or None)
    on "show" action If(portal_rascunho, Show("portal_confirmacao", rota=portal_rascunho))
    $ toque = renpy.variant("touch")
    $ tam = menu_tam_toque() if toque else 32 if texto_maior_ativo() else 26
    $ vaga = portal_vaga(escolhida) if escolhida else None

    if vista != "lista":
        key "game_menu" action SetScreenVariable("vista", "lista")

    add Solid("#000000b0")

    $ mural = 1736 if toque and vista == "lista" else 1412
    use janela_notebook(_("Portal de estágios"), largura=mural + 88, cor=(HUD_ROTA_MARCA[escolhida][1] if escolhida and vista == "detalhe" else "#99ccff"), altura=(968 if toque else 900), tam_titulo=(31 if toque else 24)):
        vbox:
            spacing (8 if toque else 18)
            if vista == "lista":
                text _("Três vagas de estágio estão abertas hoje. Abra os detalhes e compare antes de se candidatar.") style "app_nb_texto" size tam
                $ alto = 688 if toque else 668
                frame:
                    style "empty"
                    background vagas_mural(mural, alto)
                    xysize (mural, alto)
                    hbox:
                        pos (24, 32)
                        spacing 28
                        for v in PORTAL_VAGAS:
                            use vaga_cartaz(v["id"], (mural - 104) // 3, alto - 56, _("Ver detalhes"), [SetScreenVariable("escolhida", v["id"]), SetScreenVariable("vista", "detalhe")], "portal_detalhes_" + v["id"], primeiro=(v["id"] == "saude"), toque=toque)
                hbox:
                    spacing 24
                    textbutton _("Comparar as três vagas"):
                        style "portal_botao"
                        text_size tam
                        id "portal_comparar"
                        action SetScreenVariable("vista", "comparar")
                    text _("Estágio de aprendizagem: nenhuma vaga promete efetivação, e nenhuma é a resposta certa.") style "app_nb_dica" size (31 if toque else tam - 6) yalign 0.5 xmaximum 900

            elif vista == "comparar":
                text _("Comparação das três vagas") style "app_nb_titulo" size (tam + 8)
                viewport:
                    id "portal_comparar_rolagem"
                    style_prefix "nb"
                    ysize (682 if toque else 600)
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
                                    text __(v["nome_curto"]) style "app_nb_secao" size tam xmaximum 440
                                    textbutton _("Ver detalhes"):
                                        style "portal_botao"
                                        text_size (tam if toque else tam - 2)
                                        id ("portal_comparar_detalhes_" + v["id"])
                                        action [SetScreenVariable("escolhida", v["id"]), SetScreenVariable("vista", "detalhe")]
                        for chave, rotulo in (("produto", _("O produto")), ("proposito", _("Propósito")), ("ambiente", _("Equipe e ambiente"))):
                            vbox:
                                spacing 6
                                text rotulo style "app_nb_secao" size (tam if toque else tam - 2)
                                hbox:
                                    spacing 24
                                    for v in PORTAL_VAGAS:
                                        vbox:
                                            xsize 440
                                            text __(v[chave]) style "app_nb_texto" size (tam if toque else tam - 2) xmaximum 430
                        vbox:
                            spacing 6
                            text _("Atividades") style "app_nb_secao" size (tam if toque else tam - 2)
                            hbox:
                                spacing 24
                                for v in PORTAL_VAGAS:
                                    vbox:
                                        xsize 440
                                        spacing 6
                                        for a in v["atividades"]:
                                            text ("• " + __(a)) style "app_nb_texto" size (tam if toque else tam - 2) xmaximum 430
                        vbox:
                            spacing 6
                            text _("Temas de aprendizagem") style "app_nb_secao" size (tam if toque else tam - 2)
                            hbox:
                                spacing 24
                                for v in PORTAL_VAGAS:
                                    vbox:
                                        xsize 440
                                        spacing 6
                                        for a in v["aprendizagem"]:
                                            text ("• " + __(a)) style "app_nb_texto" size (tam if toque else tam - 2) xmaximum 430
                textbutton _("Voltar às vagas"):
                    style "portal_botao"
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
                        text portal_empresa(vaga["id"]) style "app_nb_secao" size tam
                        text __(vaga["titulo"]) style "app_nb_texto" size (tam + 2) bold True xmaximum 1200
                        text (__("Estágio com bolsa") + (" · " + vagas_marca(vaga["id"]) if vagas_marca(vaga["id"]) else "")) style "app_nb_texto" size tam
                viewport:
                    id "portal_detalhe_rolagem"
                    style_prefix "nb"
                    ysize (586 if toque else 510)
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
                                text rotulo style "app_nb_secao" size (tam if toque else tam - 2)
                                text __(vaga[chave]) style "app_nb_texto" size tam xmaximum 1300
                        vbox:
                            spacing 4
                            text _("Quem você pode conhecer") style "app_nb_secao" size (tam if toque else tam - 2)
                            use portal_equipe(vaga, tam)
                        vbox:
                            spacing 4
                            text _("O que você vai fazer") style "app_nb_secao" size (tam if toque else tam - 2)
                            for a in vaga["atividades"]:
                                text ("• " + __(a)) style "app_nb_texto" size tam xmaximum 1300
                        vbox:
                            spacing 4
                            text _("O que você vai aprender") style "app_nb_secao" size (tam if toque else tam - 2)
                            for a in vaga["aprendizagem"]:
                                text ("• " + __(a)) style "app_nb_texto" size tam xmaximum 1300
                        text portal_convite_texto(vaga["id"]) style "app_nb_dica" size (tam if toque else tam - 2)
                hbox:
                    spacing 22
                    textbutton _("Voltar às vagas"):
                        style "portal_botao"
                        text_size tam
                        id "portal_detalhe_voltar"
                        action SetScreenVariable("vista", "lista")
                    textbutton _("Comparar as três"):
                        style "portal_botao"
                        text_size tam
                        id "portal_comparar"
                        action SetScreenVariable("vista", "comparar")
                    textbutton _("Candidatar-me"):
                        style "portal_botao"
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
    $ toque = renpy.variant("touch")
    $ tam = menu_tam_toque() if toque else 32 if texto_maior_ativo() else 26
    $ vaga = portal_vaga(rota)
    $ motivo = motivo_dados()
    add Solid("#000000a0")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1760
        vbox:
            spacing 22
            text _("Confirmar candidatura") style "app_nb_titulo"
            hbox:
                spacing 48
                vbox:
                    xsize 520
                    spacing 16
                    text __(vaga["titulo"]) style "app_nb_texto" size (tam + 2) bold True
                    text portal_empresa(rota) style "app_nb_secao" size tam
                    text __(vaga["produto"]) style "app_nb_texto" size tam id "portal_confirm_produto"
                    text _("Não existe vaga certa, e você não volta a escolher depois de enviar.") style "app_nb_texto" size tam
                    text portal_convite_texto(rota) style "app_nb_dica" size tam
                vbox:
                    xsize 1096
                    spacing 14
                    text _("Por que você quer este estágio?") style "app_nb_secao" size (tam + 4)
                    frame:
                        style "nb_documento"
                        padding (24, 18)
                        ysize (112 if toque or texto_maior_ativo() else 92)
                        if motivo:
                            text __(motivo[2]) style "app_nb_documento_texto" size tam yalign 0.5 id "portal_motivo_frase"
                        else:
                            text _("{s}Busco crescimento em uma empresa inovadora{/s}") style "app_nb_documento_meta" size tam yalign 0.5 id "portal_motivo_frase" alt _("Busco crescimento em uma empresa inovadora. Riscado.")
                    text (__(motivo[3]) if motivo else _("Você começa a escrever. Serve para qualquer vaga do Brasil, e você apaga.")) style "app_nb_dica" size tam id "portal_motivo_nota" min_width 1096
                    vpgrid:
                        cols 2
                        spacing 12
                        for m in MOTIVOS_ESTAGIO:
                            textbutton __(m[1]):
                                style "app_nb_painel_botao"
                                xsize 542
                                ysize (112 if toque else 100 if texto_maior_ativo() else 66)
                                text_size tam
                                text_yalign 0.5
                                id ("portal_motivo_" + m[0])
                                default_focus (m[0] == (motivo or MOTIVOS_ESTAGIO[0])[0])
                                selected (motivo_estagio == m[0])
                                action [SetVariable("motivo_estagio", m[0]), Function(rw_audio_sfx, "typing_application", 1.0)]
            hbox:
                spacing 24
                xalign 1.0
                textbutton _("Voltar aos detalhes"):
                    style "app_nb_painel_botao"
                    text_size tam
                    if toque:
                        yminimum 112
                        text_yalign 0.5
                    id "portal_confirm_voltar"
                    # Alcança a coluna da esquerda: sem isto, a seta para baixo pulava para o menu rápido.
                    keyboard_focus_insets (-630, 0, 0, 0)
                    action [Function(portal_rascunho_guarda, ""), Hide("portal_confirmacao")]
                textbutton _("Enviar"):
                    style "app_nb_painel_principal"
                    text_size tam
                    text_insensitive_color "#a4adb7"
                    if toque:
                        yminimum 112
                        text_yalign 0.5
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
                    text portal_empresa(rota) style "app_nb_secao" size tam
                    text _("Resposta à sua candidatura") style "app_nb_texto" size (tam + 2) bold True
            text _("Recebemos a sua candidatura e queremos começar o estágio com você. Venha ainda hoje conhecer a equipe e o projeto.") style "app_nb_texto" size tam xmaximum 1180
            frame:
                style "nb_cartao"
                vbox:
                    spacing 6
                    text (_("Dia: ") + __(PORTAL_CONVITE_DIA)) style "app_nb_texto" size tam id "convite_dia"
                    text (_("Horário: ") + portal_hora_texto(vaga["convite_hora"])) style "app_nb_texto" size tam id "convite_hora"
                    text (_("Local: ") + __(vaga["convite_local"])) style "app_nb_texto" size tam id "convite_local"
            textbutton _("Preparar a saída"):
                style "app_nb_botao"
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
            text _("Atualize o currículo antes de procurar vagas.") style "app_nb_texto" size tam
            vbox:
                spacing 8
                text _("Nome (opcional; sem nome, usamos Alex)") style "app_nb_secao" size (tam - 2)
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
                                text (nome or _("Toque para escrever")) font gui.aparelho_text_font size tam color ("#ffffff" if nome else "#9fb3c4") xsize (campo - 320)
                                text _("Editar nome") font gui.aparelho_text_font size (tam - 4) color "#99ccff" yalign 0.5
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
                text _("Até [CURRICULO_NOME_MAX] caracteres. Na história você será [previa!q].") style "app_nb_dica" size (tam - 4)
            vbox:
                spacing 8
                text _("Tratamento (opcional)") style "app_nb_secao" size (tam - 2)
                hbox:
                    spacing 18
                    for g, rotulo in (("Feminino", _("Feminino")), ("Masculino", _("Masculino")), ("Outro", _("Outro"))):
                        textbutton rotulo:
                            style "app_nb_botao"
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
                style "app_nb_botao"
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


# -------------------------------
# O APLICATIVO VAGAS: o mural depois da escolha
# -------------------------------
# Só leitura. Depois da candidatura não há botão de se candidatar nem aviso novo; as outras duas
# continuam abertas para ler. A marca "Você já viveu esta" vem do álbum de finais, entre partidas.

screen vagas_notebook(aberta, confirma):
    $ minha = vagas_minha()
    $ fim = vagas_epilogo()
    add vagas_mural(1620, 966)
    for i, v in enumerate(PORTAL_VAGAS):
        $ rota = v["id"]
        fixed:
            pos (34 + i * 528, (62, 44, 54)[i])
            xysize (496, 770)
            at Transform(rotate=(0, -1, 0)[i], rotate_pad=False, subpixel=True)
            use vaga_cartaz(rota, 496, 770, _("Fechar") if aberta == rota else _("Ler a vaga"), SetScreenVariable("aberta", None if aberta == rota else rota), "vagas_ler_" + rota, lendo=(aberta == rota))
    frame:
        style "empty"
        background Solid("#2c3932")
        padding (22, 12)
        pos (34, 860)
        xysize (1552 if not (fim and epi_vaga) else 780 if confirma else 1130, 84)
        text (_("O que você não salvou se perde. O jogo volta ao menu, e a nova partida começa na primeira manhã.") if confirma else _("Você pode reler as outras duas ou viver outra vaga desde o primeiro dia.") if fim else _("Estágio de aprendizagem: nenhuma vaga promete efetivação, e nenhuma é a resposta certa.")) id "vagas_rodape" style "app_t" size (app_tam(23) if not confirma else 23) color "#ffffff" yalign .5
    if fim and epi_vaga and confirma:
        hbox:
            pos (830, 860)
            spacing 10
            use app_botao(_("Salvar antes"), ShowMenu("save"), "vagas_salvar", larg=230, h=84, t=23, primeiro=True)
            use app_botao(_("Sair sem salvar"), Function(renpy.full_restart), "vagas_recomecar", larg=270, h=84, t=23)
            use app_botao(_("Ficar aqui"), SetScreenVariable("confirma", False), "vagas_ficar", larg=236, h=84, t=23)
    elif fim and epi_vaga:
        fixed:
            pos (1188, 860)
            xysize (398, 84)
            use app_botao(_("Começar por outra vaga"), SetScreenVariable("confirma", True), "vagas_perguntar", h=84, t=24)

screen vagas_celular(aberta):
    $ minha = vagas_minha()
    add Solid("#eef0ec")
    vbox:
        viewport:
            id "vagas_rolagem"
            xysize (612, 858)
            mousewheel True
            draggable True
            pagekeys True
            arrowkeys (aberta is not None)
            scrollbars "vertical"
            style_prefix "app"
            vscrollbar_keyboard_focus False
            vbox:
                xsize 600
                spacing 14
                null height 4
                if minha:
                    $ v = VAGAS_CARTAZ[minha]
                    frame:
                        style "empty"
                        background pal_caixa("#ffffff", "#5c6e63", 3)
                        padding (3, 3, 3, 16)
                        xpos 20
                        xsize 562
                        vbox:
                            spacing 8
                            add vagas_foto(minha, 556, 170)
                            frame:
                                style "empty"
                                padding (20, 2)
                                vbox:
                                    spacing 7
                                    text _("✓ Você está nesta") id "vagas_minha" style "app_t" size app_tam(23) bold True color "#1d5b2f"
                                    text v["nome"] style "app_t" size app_tam(32) bold True color "#1d2a30"
                                    text v["titulo"] style "app_t" size app_tam(24) color "#1d2a30"
                                    text _("Estágio com bolsa") style "app_t" size app_tam(22) bold True color "#1d2a30"
                                    add Solid("#c4ccc7") ysize 2
                                    text _("Você: candidatura enviada na primeira manhã.") style "app_t" size app_tam(22) color "#1d2a30"
                                    text (__("Resposta no mesmo dia: convite para as {hora}, {lugar}.").format(hora=portal_hora_texto(portal_vaga(minha)["convite_hora"]), lugar=__(portal_vaga(minha)["convite"]))) style "app_t" size app_tam(22) color "#1d2a30"
                    text _("As outras duas daquela manhã") style "app_t" size app_tam(25) bold True color "#1d2a30" xpos 20
                for dados in PORTAL_VAGAS:
                    $ rota = dados["id"]
                    if rota != minha:
                        $ v = VAGAS_CARTAZ[rota]
                        $ on = aberta == rota
                        frame:
                            style "empty"
                            background pal_caixa("#ffffff", "#a9b4ae", 2)
                            padding (2, 2)
                            xpos 20
                            xsize 562
                            vbox:
                                button:
                                    style "app_b"
                                    id ("vagas_ler_" + rota)
                                    xsize 558
                                    padding (6, 6)
                                    background Solid("#ffffff")
                                    hover_background app_fundo("#ffe9a3")
                                    action [SetScreenVariable("aberta", None if on else rota), If(on, None, Scroll("vagas_rolagem", "vertical increase", amount=320))]
                                    alt (__(v["nome"]) + ". " + __(v["titulo"]) + ". " + __("Estágio com bolsa") + (". " + vagas_marca(rota) if vagas_marca(rota) else "") + ". " + (__("Aberto") if on else __("Abrir")))
                                    hbox:
                                        spacing 14
                                        add vagas_foto(rota, 116, 116)
                                        vbox:
                                            xsize 410
                                            yalign .5
                                            text v["nome"] style "app_t" size app_tam(24) bold True color "#1d2a30"
                                            text v["titulo"] style "app_t" size app_tam(22) color "#1d2a30"
                                            text _("Estágio com bolsa") style "app_t" size app_tam(22) bold True color "#1d2a30"
                                            if vagas_marca(rota):
                                                text vagas_marca(rota) id ("vaga_marca_" + rota) style "app_t" size app_tam(22) bold True color "#1d5b2f"
                                if on:
                                    frame:
                                        style "empty"
                                        padding (18, 8, 14, 16)
                                        vbox:
                                            spacing 8
                                            text v["pergunta"] style "app_t" size app_tam(23) italic True color "#1d2a30"
                                            for linha in dados["atividades"]:
                                                text ("• " + __(linha)) style "app_t" size app_tam(22) color "#1d2a30"
                null height 20

screen app_vagas(aparelho="celular"):
    modal True
    zorder 115
    default aberta = None
    default confirma = False
    if aparelho == "notebook":
        use notebook_moldura(_("Portal de estágios"), "#2c3932", _("O estágio acabou. O mural ficou.") if vagas_epilogo() else _("Sua candidatura foi aceita na semana 1.") if vagas_minha() else _("Três vagas abertas hoje.")):
            use vagas_notebook(aberta, confirma)
    else:
        use celular_moldura(_("Vagas"), "#5c6e63", _("O estágio acabou. O mural ficou.") if vagas_epilogo() else _("Sua candidatura") if vagas_minha() else _("Três vagas abertas hoje."), "#eef0ec"):
            use vagas_celular(aberta)
