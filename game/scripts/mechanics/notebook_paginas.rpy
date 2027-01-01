# Páginas do notebook: a mesa, o caderno de registros, o Papo, os favores e as conquistas.
# A janela e a navegação ficam em notebook_screen.rpy.

define NOTEBOOK_CADERNO = (
    ("registros", _("Registros")),
    ("semanas", _("Semanas")),
    ("frases", _("Minhas frases")),
    ("palavras", _("Palavras")),
)

# Bilhete da Mesa e o que já precisa ter acontecido para a pessoa escrever isso.
define NOTEBOOK_BILHETES = {
    "startup": (lambda: "st_reg_mvp" in registros, _("gasto estranho? anotar a hora e o lugar")),
    "saude": (lambda: agenda_semana_atual > 1, _("perguntar ao colega onde tem comida barata")),
    "corporativo": (lambda: "co_reg_manutencao" in registros, _("casaco! a sala dos servidores é gelada")),
}

define NOTEBOOK_PASTAS = {
    "startup": _("GranaGo, versões"),
    "saude": _("Fichas de exemplo"),
    "corporativo": _("Mudanças e RFC"),
}

# Ícone e nome dos aplicativos são os do celular (CEL_APPS). Na Mesa cabe o nome por extenso.
define NOTEBOOK_NOMES = {
    "wiki": _("Wiki da equipe"),
    "copa": _("Copa do Aterro"),
    "joice": _("Página da Joice"),
    "portal": _("Portal do aluno"),
}

init python:
    def notebook_app_cara(app):
        if app == "sgc":
            # Só existe no computador.
            return "SGC", "pasta"
        nome, icone, _cor = CEL_APPS[app]
        return __(NOTEBOOK_NOMES.get(app, nome)), icone

    def notebook_folha(cores, faixa, foco=False):
        """Folha com a faixa de cor no alto."""
        return Fixed(pal_caixa("#fffdf5", cores["cor"] if foco else "#e2dcc6", 5 if foco else 2), Solid(faixa, ysize=12))

    def notebook_retrato(cid, tam, fundo="#dfe9ea"):
        circulo = Transform("gui/icones/circulo.svg", xysize=(tam, tam))
        return Fixed(Transform(circulo, matrixcolor=TintMatrix(fundo)),
                     AlphaMask(Transform(AMIGOS_DATA[cid]["portrait"], xysize=(tam, tam), fit="cover"), circulo),
                     xysize=(tam, tam))

    def notebook_apps_prontos():
        """(aplicativo, screen) do que já chegou à partida e já tem tela. O Papo tem página própria."""
        rota = current_route() if notebook_projeto_escolhido() else None
        prontos = []
        for app in rw_apps("notebook", rota, agenda_semana_visivel()):
            nome = _rw_app_id(app)
            if app != "papo" and renpy.has_screen("app_" + nome):
                prontos.append((app, "app_" + nome))
        return prontos

    def notebook_app_abrir(app, tela):
        # O aplicativo termina com Return(). Em contexto próprio, ele fecha e o notebook continua aberto.
        volta = renpy.call_in_new_context("notebook_app", app, tela)
        if historia_pedido.label:
            # O print começa na história: o notebook fecha, e o menu em volta dele também.
            if renpy.context_nesting_level() > 0:
                return True
            renpy.hide_screen("notebook_registros")
            return
        if isinstance(volta, tuple) and volta[0] == "conversa":
            notebook_ir(aba="papo", documento_id=None, mensagem_id=None)
            notebook_papo_abrir(volta[1])
        renpy.retain_after_load()

    def notebook_primeiro_dia():
        cid = {"startup": "u1", "saude": "s1", "corporativo": "c1"}[current_route()]
        return "cg_" + cid if cid in store.cg_vistas and cg_disponivel(cid) else None

    def notebook_conversas():
        """Contatos com quem dá para falar ou que já escreveram, e os grupos."""
        contatos = [cid for cid in chat_contatos_ordem() if getattr(store, "contato_" + cid, False)
                    and (conversa_mensagens(cid) or store.chat_historicos.get(cid) or chat_roteiro_acessivel(cid))]
        return [cid for cid in store.rw_conversas if cid not in AMIGOS_DATA] + contatos

    def notebook_agenda_ver(semana):
        store.rw_notebook_lugar["agenda"] = (semana, agenda_semana_visivel())

    def notebook_agenda_semana():
        """A semana consultada, enquanto a história estiver na mesma semana; depois, a de agora."""
        consultada, quando = store.rw_notebook_lugar.get("agenda", (None, None))
        agora = agenda_semana_visivel()
        return consultada if quando == agora else agora

    def notebook_papo_abrir(cid):
        # O mesmo caminho do celular: importa o histórico antigo e marca como lida.
        joice_pontos_acertar()
        chat_abrir(cid)
        renpy.retain_after_load()
        notebook_ir(contato_id=cid)


label notebook_app(app, tela):
    $ rw_app_abrir(app, "notebook", current_route() if notebook_projeto_escolhido() else None, agenda_semana_visivel())
    $ historia_marcar()
    $ renpy.dynamic(volta=renpy.call_screen(tela, aparelho="notebook"))
    return volta

transform notebook_inclinado(graus):
    rotate graus
    rotate_pad True
    subpixel True

screen notebook_mesa(cores, estilo, tam):
    $ projeto = notebook_projeto_escolhido()
    $ rota = current_route()
    $ tinta = cores["tinta"]
    $ toque = renpy.variant("touch")
    fixed:
        pos (200, 12)
        xysize (1408, 942)

        # As pastas são atalhos para as mesmas páginas do menu ao lado.
        for i, (rotulo, icone, destino) in enumerate((
                (_("Entrevistas"), "nota", "documentos"),
                (NOTEBOOK_PASTAS[rota] if projeto else _("Trabalho"), "prancheta", "documentos"),
                (_("Joice e favores"), "prendedor", "favores"),
                (_("Coisas minhas"), "coracao", "conquistas"))):
            button:
                style "empty"
                pos (40 + (288 if toque else 230) * (i % 2), 20 + (232 if toque else 220) * (i // 2))
                xysize ((268, 222) if toque else (210, 206))
                padding (10, 10)
                background Transform(Flatten(rw_placa("#0b1115")), alpha=0.4)
                hover_background rw_placa(cores["barra"], "#ffffff")
                id ("notebook_pasta_%d" % i)
                alt (__(rotulo) + ", " + __("pasta"))
                action Function(notebook_ir, aba=destino, documento_id=None, mensagem_id=None)
                vbox:
                    xalign 0.5
                    spacing 8
                    fixed:
                        xysize (128, 108)
                        xalign 0.5
                        add rw_placa(cores["clara"]) xysize (58, 40)
                        add rw_placa(cores["clara"]) pos (0, 14) xysize (128, 94)
                        add rw_icone(icone, tinta, 46, xalign=0.5, ypos=38)
                    text __(rotulo) font gui.notebook_font size (31 if toque else tam - 4) color "#ffffff" xalign 0.5 text_align 0.5 xmaximum (248 if toque else 200) alt ""

        frame:
            pos (690, 24)
            xsize 700
            background pal_caixa("#fffdf5", "#e2dcc6", 2)
            padding (34, 26)
            vbox:
                spacing 12
                text _("Para continuar") style "caderno_texto" size (tam + 6) bold True
                if projeto:
                    $ contexto = retomada_contexto()
                    $ falta = None if contexto["pendencia"] else caderno_continuar()
                    text __("Semana {n}, {assunto}").format(n=contexto["semana"], assunto=contexto["assunto"]) style "caderno_dica" size (tam - 2) substitute False
                    if contexto["pendencia"]:
                        text contexto["pendencia"] style "caderno_texto" size tam substitute False
                    if falta:
                        text __(falta["texto"]) style "caderno_texto" size tam id "notebook_falta"
                    elif contexto["proximo"]:
                        text contexto["proximo"] style "caderno_texto" size tam substitute False id "notebook_falta"
                    if falta and falta["registro"]:
                        $ ligado = next(rec for rec in route_records(rota) if rec["id"] == falta["registro"])
                        textbutton _("Abrir o registro"):
                            style (estilo + "_principal")
                            text_size tam
                            if toque:
                                yminimum 112
                                text_yalign 0.5
                            id "notebook_continuar"
                            alt (__("Abrir o registro") + ": " + __(ligado["title"]))
                            action Function(notebook_ir, aba="registros", pagina="registros", registro_id=ligado["id"], documento_id=None, mensagem_id=None)
                else:
                    text _("Escolha uma vaga na história para abrir a agenda e os registros do projeto."):
                        style "caderno_texto"
                        size tam
                        id "notebook_sem_projeto"

        if projeto:
            $ foto = notebook_primeiro_dia()
            if foto:
                frame at notebook_inclinado(-3):
                    pos (640, 460)
                    background Solid("#fffdf8")
                    padding (14, 14, 14, 12)
                    vbox:
                        spacing 10
                        add Transform(foto, xysize=(400, 225)) alt _("Foto do primeiro dia")
                        text _("Primeiro dia") style "caderno_texto" size (31 if toque else tam - 4)
            $ vivido, bilhete = NOTEBOOK_BILHETES[rota]
            if vivido():
                frame at notebook_inclinado(2):
                    pos (1106, 540)
                    background Solid("#ffe98a")
                    padding (28, 24)
                    xsize 270
                    yminimum 150
                    text __(bilhete) style "caderno_texto" size tam id "notebook_bilhete"

        $ apps = notebook_apps_prontos()
        # O registro é o do celular: abrir num aparelho tira a marca dos dois.
        $ novidades = {app for app, _aviso in rw_apps_avisos(rota if projeto else None, agenda_semana_visivel())["avisos"]}
        if apps:
            hbox:
                pos (40, 500)
                xmaximum 580
                box_wrap True
                spacing 16
                # Três fileiras cabem na janela: o Corporativo chega a oito aplicativos.
                box_wrap_spacing 8
                for app, tela in apps:
                    $ nome_app, icone_app = notebook_app_cara(app)
                    button:
                        style "empty"
                        xysize (180, 148)
                        padding (8, 6)
                        background Transform(Flatten(rw_placa("#0b1115")), alpha=0.4)
                        hover_background rw_placa(cores["barra"], "#ffffff")
                        id ("notebook_app_" + app)
                        alt (nome_app + ", " + __("aplicativo") + ((", " + __("tem novidade")) if app in novidades else ""))
                        action Function(notebook_app_abrir, app, tela)
                        vbox:
                            xalign 0.5
                            spacing 4
                            fixed:
                                xysize (68, 68)
                                xalign 0.5
                                add rw_placa("#ffffff")
                                if _rw_app_id(app) == "empresa":
                                    add Transform(HUD_ROTA_MARCA[rota][0], xysize=(54, 54), fit="contain") align (0.5, 0.5)
                                else:
                                    add rw_icone(icone_app, cores["cor"], 42, align=(0.5, 0.5))
                                if app in novidades:
                                    frame:
                                        background rw_placa("#c62f3d")
                                        padding (10, 2)
                                        pos (46, -12)
                                        text _("Novo") font gui.notebook_font size 20 color "#ffffff" bold True alt "" id ("notebook_app_novo_" + app)
                            text nome_app font gui.notebook_font size (31 if toque else tam - 6) color "#ffffff" xalign 0.5 text_align 0.5 alt "":
                                if toque and len(nome_app) >= 10:
                                    layout "nobreak"
                                    at app_aperta(.76)


screen notebook_caderno(pagina, registro_id, rolagem, cores, estilo, tam):
    $ projeto = notebook_projeto_escolhido()
    $ dados = registros_rota() if projeto else []
    $ achados = [rec for rec, ok in dados if ok]
    $ aberto = next((rec for rec in achados if rec["id"] == registro_id), achados[-1] if achados else None)

    use notebook_titulo(_("Registros"), (__("{n} de {total} encontrados").format(n=len(achados), total=len(dados)) if projeto else None), cores, tam)
    # Antes da vaga só existem as frases: elas são da pessoa, não do projeto.
    if not projeto and pagina != "frases":
        text _("Escolha uma vaga na história para abrir a agenda e os registros do projeto."):
            style "caderno_texto"
            size tam
            id "notebook_sem_projeto"
    hbox:
        spacing 12
        for pagina_id, rotulo in NOTEBOOK_CADERNO:
            if projeto or pagina_id == "frases":
                textbutton __(rotulo):
                    style (estilo + "_botao")
                    text_size (tam - 2)
                    id ("notebook_pagina_" + pagina_id)
                    selected pagina == pagina_id
                    alt __(rotulo)
                    selected_alt (__(rotulo) + ", " + __("página aberta"))
                    action Function(notebook_ir, pagina=pagina_id)
    if pagina == "frases" or (projeto and pagina != "registros"):
        viewport:
            style_prefix "caderno"
            id "notebook_lista"
            yadjustment rolagem
            mousewheel True
            draggable True
            pagekeys True
            scrollbars "vertical"
            vscrollbar_unscrollable "hide"
            vbox:
                spacing 16
                xsize 1326
                if pagina == "semanas":
                    use notebook_semanas(cores, tam)
                elif pagina == "frases":
                    use livro_frases(cores, estilo, tam)
                else:
                    frame:
                        style "nb_painel"
                        padding (30, 24)
                        xfill True
                        use glossario_palavras(tam)
    elif projeto:
        hbox:
            spacing 24
            viewport:
                style_prefix "caderno"
                xsize 430
                mousewheel True
                draggable True
                scrollbars "vertical"
                vscrollbar_unscrollable "hide"
                vbox:
                    spacing 10
                    xsize 410
                    for rec, ok in dados:
                        if ok:
                            $ atual = rec is aberto
                            button:
                                style "empty"
                                background notebook_cartao(cores, atual)
                                hover_background notebook_cartao_foco(cores, atual)
                                xsize 410
                                padding (22, 14, 12, 14)
                                id ("notebook_registro_" + rec["id"])
                                selected atual
                                alt __(rec["title"])
                                selected_alt (__(rec["title"]) + ", " + __("aberto"))
                                action Function(notebook_ir, registro_id=rec["id"])
                                hbox:
                                    spacing 14
                                    add rw_icone("livro", cores["tinta"], 30, yalign=0.5)
                                    text __(rec["title"]) style "caderno_texto" size (tam - 3) yalign 0.5
                        else:
                            frame:
                                background pal_caixa("#fafbfb", barra="#dde2e5")
                                xsize 410
                                padding (22, 14, 12, 14)
                                hbox:
                                    spacing 14
                                    add rw_icone("nota", "#59676c", 30, yalign=0.5)
                                    text _("Ainda não encontrado") style "caderno_texto" size (tam - 3) color "#59676c" yalign 0.5
            viewport:
                style_prefix "caderno"
                id "notebook_lista"
                yadjustment rolagem
                mousewheel True
                draggable True
                pagekeys True
                scrollbars "vertical"
                vscrollbar_unscrollable "hide"
                frame:
                    background pal_caixa("#fffdf5", "#e2dcc6", 2)
                    padding (34, 30)
                    xsize 872
                    yminimum 560
                    vbox:
                        spacing 18
                        if aberto is None:
                            text _("O primeiro registro aparece quando a equipe explicar algo do trabalho.") style "caderno_texto" size tam
                        else:
                            use notebook_registro(aberto, cores, estilo, tam)


screen notebook_semanas(cores, tam):
    $ semanas = caderno_semanas()
    if not semanas:
        text _("Quando a semana terminar, o que ela ensinou fica guardado aqui.") style "caderno_texto" size tam id "notebook_semanas_vazio"
    for semana in semanas:
        $ licao = caderno_licao(semana)
        frame:
            background pal_caixa("#fffdf5", "#e2dcc6", 2)
            padding (34, 24)
            xfill True
            vbox:
                spacing 12
                text caderno_semana_titulo(semana) style "caderno_texto" size (tam + 4) bold True id ("notebook_semana_%d" % semana) substitute False
                for rotulo, texto in ((_("O que aconteceu"), licao["aconteceu"]), (_("A regra"), licao["regra"]), (_("Ficou em aberto"), licao["aberto"])):
                    vbox:
                        spacing 2
                        text __(rotulo) style "caderno_dica" size (tam - 4) bold True color cores["cor"]
                        text __(texto) style "caderno_texto" size tam
                if licao["registros"]:
                    text __("Registros da semana: {nomes}").format(nomes=", ".join(__(nome) for nome in licao["registros"])) style "caderno_dica" size (tam - 4) substitute False


screen notebook_registro(rec, cores, estilo, tam):
    $ ficha = caderno_registro(rec)
    $ marcada = ficha["marcada"]
    $ antes = " ".join(ficha["frases"][:marcada])
    $ depois = " ".join(ficha["frases"][marcada + 1:])
    text __(rec["title"]) style "caderno_texto" size (tam + 8) bold True
    # Logo abaixo do título: com letra maior, no fim da folha ficaria fora da tela.
    $ evidencia = notebook_evidencia_doc(rec["id"])
    if evidencia:
        textbutton _("Ver evidência no projeto"):
            style (estilo + "_botao")
            text_size (tam - 2)
            id ("notebook_evidencia_" + rec["id"])
            action Function(notebook_ir, aba="documentos", documento_id=evidencia, mensagem_id=None)
    if antes:
        text antes style "caderno_texto" size tam
    frame:
        background Solid(cores["clara"])
        padding (12, 6)
        text ficha["frases"][marcada] style "caderno_texto" size tam color cores["tinta"]
    if depois:
        text depois style "caderno_texto" size tam
    add Solid("#d9d2ba") ysize 2
    hbox:
        spacing 22
        add notebook_retrato(ficha["contato"], 104, cores["suave"]) yalign 0.0
        vbox:
            spacing 6
            xsize 670
            text __("{nome}: “{fala}”").format(nome=__(AMIGOS_DATA[ficha["contato"]]["name"]), fala=__(ficha["fala"])) style "caderno_texto" size tam substitute False id "notebook_quem_ensinou"
            text __("De onde veio, na semana {n}").format(n=ficha["semana"]) style "caderno_dica" size (tam - 4)
    $ excecao = caderno_excecao(rec["id"])
    if excecao is not None:
        add Solid("#d9d2ba") ysize 2
        text _("Tem exceção?") style "caderno_texto" size tam bold True
        if excecao:
            text __(excecao["texto"]) style "caderno_texto" size tam substitute False id "notebook_excecao"
            $ quem_contou = __("{nome} contou").format(nome=__(AMIGOS_DATA[excecao["contato"]]["name"]))
            text (quem_contou + ((", " + __("semana {n}").format(n=excecao["semana"])) if excecao["semana"] else "")) style "caderno_dica" size (tam - 4) substitute False
        else:
            text _("Ainda não sei.") style "caderno_dica" size tam id "notebook_excecao"


screen notebook_papo(contato_id, papo_rolagem, cores, estilo, tam):
    $ conversas = notebook_conversas()
    $ aberta = contato_id if contato_id in conversas else None
    use notebook_titulo(_("Papo"), _("As mesmas conversas do celular."), cores, tam)
    if not conversas:
        text _("Nenhuma conversa ainda. Elas aparecem quando você conhecer alguém e trocar contato.") style "caderno_texto" size tam
    hbox:
        spacing 24
        viewport:
            style_prefix "caderno"
            id "notebook_papo_lista"
            xsize 430
            mousewheel True
            draggable True
            scrollbars "vertical"
            vscrollbar_unscrollable "hide"
            vbox:
                spacing 10
                xsize 410
                for cid in conversas:
                    $ atual = cid == aberta
                    $ novas = conversa_nao_lidas(cid)
                    $ nome_conversa = papo_nome(cid)
                    button:
                        style "empty"
                        background notebook_cartao(cores, atual)
                        hover_background notebook_cartao_foco(cores, atual)
                        xsize 410
                        padding (22, 8, 12, 8)
                        id ("notebook_papo_" + cid)
                        selected atual
                        alt (nome_conversa + ((", " + str(novas) + " " + __("não lidas")) if novas else ""))
                        selected_alt (nome_conversa + ", " + __("aberta"))
                        action Function(notebook_papo_abrir, cid)
                        hbox:
                            spacing 14
                            if cid in AMIGOS_DATA:
                                add notebook_retrato(cid, 64, "#ffffff" if atual else cores["suave"])
                            else:
                                add rw_icone("balao", cores["cor"], 56, yalign=0.5)
                            vbox:
                                yalign 0.5
                                text nome_conversa style "caderno_texto" size (tam - 2) bold bool(novas) substitute False
                                if novas:
                                    text __("{n} sem ler").format(n=novas) style "caderno_dica" size (tam - 8)
        if aberta:
            use notebook_conversa(aberta, papo_rolagem, cores, estilo, tam)


screen notebook_conversa(cid, papo_rolagem, cores, estilo, tam):
    $ mensagens = conversa_mensagens(cid)
    $ contato = cid in AMIGOS_DATA
    $ em_dia = contato and chat_contato_ativo == cid
    $ pendente = chat_roteiro_pendente(cid) if em_dia else None
    if pendente:
        timer 1.0 action Function(ui_manter_tela, chat_roteiro_entregar, cid, pendente)
    # O que está à vista conta como lido. O timer só corre com a página na tela, nunca na previsão.
    if conversa_nao_lidas(cid):
        timer 0.1 action Function(ui_manter_tela, conversa_ler, cid)
    # As respostas têm a altura do que mostram; a conversa fica com o resto da página.
    side "c b":
        spacing 12
        frame:
            background Solid("#e8edec")
            padding (22, 0, 6, 0)
            yfill True
            viewport:
                style_prefix "caderno"
                id "notebook_papo_conversa"
                yadjustment papo_rolagem
                mousewheel True
                draggable True
                pagekeys True
                scrollbars "vertical"
                vscrollbar_unscrollable "hide"
                vbox:
                    spacing 10
                    xsize 836
                    null height 10
                    if not mensagens:
                        text _("Vocês ainda não trocaram mensagens.") style "caderno_texto" size tam
                    $ semana_anterior = None
                    for i, m in enumerate(mensagens):
                        if m["semana"] and m["semana"] != semana_anterior:
                            text __("Semana {n}").format(n=m["semana"]) style "caderno_dica" size (tam - 8) xalign 0.5
                        $ semana_anterior = m["semana"]
                        use chat_balao(m, i, mensagens, tam, largura=720, cid=cid)
                    null height 10
        vbox:
            spacing 12
            if contato:
                $ opcoes = chat_roteiro_opcoes(cid) if em_dia else []
                $ assuntos = chat_roteiro_assuntos(cid) if em_dia else []
                if not chat_roteiro_acessivel(cid):
                    text _("Esta pessoa está indisponível agora. Você pode ler o histórico e conversar depois.") style "caderno_dica" size (tam - 2)
                elif not em_dia or chat_despediu:
                    if chat_despediu and em_dia:
                        text _("Vocês já se despediram.") style "caderno_dica" size (tam - 2)
                    textbutton (_("Puxar outro assunto") if chat_despediu and em_dia else _("Responder")):
                        style (estilo + "_principal")
                        text_size tam
                        id "notebook_papo_responder"
                        action Function(notebook_papo_abrir, cid)
                elif pendente:
                    text __("{nome} está digitando...").format(nome=papo_nome(cid)) style "caderno_dica" size tam substitute False
                elif opcoes or assuntos:
                    text (_("Como responder?") if opcoes else _("Sobre o que conversar?")) style "caderno_dica" size (tam - 2)
                    viewport:
                        style_prefix "caderno"
                        ymaximum 330
                        viewport_yfill False
                        mousewheel True
                        draggable True
                        scrollbars "vertical"
                        vscrollbar_unscrollable "hide"
                        vscrollbar_keyboard_focus True
                        vbox:
                            spacing 8
                            xsize 860
                            for opcao in opcoes:
                                textbutton __(opcao["texto"]):
                                    style (estilo + "_botao")
                                    xfill True
                                    text_size (tam - 2)
                                    id ("notebook_papo_resposta_" + opcao["id"])
                                    action Function(ui_manter_tela, chat_roteiro_escolher, cid, opcao["assunto_id"], opcao["id"])
                            if opcoes and assuntos:
                                text _("Ou fale de outra coisa") style "caderno_dica" size (tam - 2)
                            for assunto in assuntos:
                                textbutton __(assunto["titulo"]):
                                    style (estilo + "_botao")
                                    xfill True
                                    text_size (tam - 2)
                                    id ("notebook_papo_resposta_" + assunto["id"])
                                    action Function(ui_manter_tela, chat_roteiro_escolher, cid, assunto["id"])
                else:
                    text _("Por enquanto, vocês colocaram a conversa em dia. Novos assuntos aparecem ao longo da história.") style "caderno_dica" size (tam - 2)


screen notebook_favores(cores, tam):
    $ aberto = rw_notebook_lugar.get("favor")
    $ cartoes = favores_painel_dados()
    $ jardim = favor_jardim_dados()
    use notebook_titulo(_("Favores"), _("Só o que alguém já contou para você."), cores, tam)
    if encontro_situacao() == "pode":
        use encontro_cartao(tam)
    if not cartoes and not jardim:
        text _("Você ainda não combinou nenhum favor.") style "caderno_texto" size tam
        text _("Quando aceitar ajudar alguém, o combinado fica guardado aqui.") style "caderno_dica" size (tam - 4)
    hbox:
        spacing 18
        for coluna in (0, 1):
            vbox:
                spacing 18
                xsize 654
                for favor in cartoes[coluna::2]:
                    use notebook_favor(favor, favor["id"] == aberto, SetDict(rw_notebook_lugar, "favor", None if favor["id"] == aberto else favor["id"]), cores, tam)
                if jardim and coluna == len(cartoes) % 2:
                    frame:
                        background rw_placa("#ffffff", "#d3dade")
                        padding (22, 20)
                        xfill True
                        vbox:
                            spacing 8
                            text _("Jardim do prédio da Joice") style "caderno_texto" size tam bold True
                            text _("Uma visita ao gato do jardim, independente de qualquer favor aceito.") style "caderno_texto" size (tam - 2)
                            if jardim["nome"]:
                                text __("Apelido combinado entre vocês: {nome}").format(nome=jardim["nome"]) style "caderno_dica" size (tam - 5) substitute False
                            if jardim["tigela"]:
                                text _("A tigela foi entregue à pessoa responsável.") style "caderno_dica" size (tam - 5)


# Fechado: quem, em que pé está e o próximo passo. Aberto: tudo o que já aconteceu.
screen notebook_favor(favor, aberto, abrir, cores, tam):
    $ linha = (favor["quem"] + ", " if favor["quem"] else "") + favor["situacao"]
    $ onde = favor_aonde(favor["id"])
    $ devolver = favor_a_devolver(favor["id"])
    # Depois de concluído e sem nada a devolver, a continuação é só um convite.
    $ convite = bool(favor["concluido"] and not devolver and onde and onde["id"] == "continuidade")
    frame:
        background rw_placa("#ffffff", "#d3dade")
        padding (6, 6)
        xfill True
        vbox:
            button:
                style "empty"
                hover_background rw_placa("#ffffff", cores["cor"], foco=True)
                padding (16, 14)
                xfill True
                id ("notebook_favor_" + favor["id"])
                selected aberto
                alt (__(favor["titulo"]) + ". " + linha + ". " + __("Ver as etapas"))
                selected_alt (__(favor["titulo"]) + ". " + linha + ". " + __("Fechar as etapas"))
                action abrir
                hbox:
                    spacing 18
                    fixed:
                        xysize (84, 84)
                        yalign 0.5
                        add rw_placa("#22303a")
                        add Transform(favor["icone"], xysize=(64, 64), fit="contain") align (0.5, 0.5)
                    vbox:
                        yalign 0.5
                        xsize 440
                        spacing 2
                        text __(favor["titulo"]) style "caderno_texto" size tam bold True
                        text linha style "caderno_texto" size (tam - 4) substitute False id ("favor_situacao_" + favor["id"])
                    add rw_icone("volta", cores["cor"], 36, yalign=0.5, rotate_pad=False, rotate=(90 if aberto else -90))
            if aberto or devolver or (onde and not convite):
                frame:
                    style "empty"
                    padding (16, 0, 16, 12)
                    vbox:
                        spacing 8
                        if onde or devolver:
                            use notebook_favor_aonde(favor, onde, devolver, convite, aberto, cores, tam)
                        if aberto:
                            text __(favor["resumo"]) style "caderno_texto" size (tam - 2)
                            # O convite de Joice pode ser aceito fora do tempo livre, sem número de semana.
                            text (__("Aceito · semana {semana}").format(semana=favor["semana"]) if favor["semana"] else __("Aceito")) style "caderno_dica" size (tam - 4)
                            for titulo, situacao in favor["etapas"] + favor["objetos"]:
                                text (titulo + " · " + situacao) style "caderno_dica" size (tam - 4) substitute False


# O que falta, onde, com quem e até quando.
screen notebook_favor_aonde(favor, onde, devolver, convite, aberto, cores, tam):
    frame:
        background Solid(cores["suave"])
        padding (16, 12)
        xfill True
        vbox:
            spacing 6
            if onde:
                text ((__("Se der vontade: ") if convite else __("Agora: ")) + onde["etapa"]) style "caderno_texto" size (tam - 2) bold True substitute False id ("favor_agora_" + favor["id"])
                hbox:
                    spacing 14
                    if aberto and onde["gente"]:
                        vbox:
                            spacing 6
                            for cid in onde["gente"][:3]:
                                add im_retrato(cid, 64)
                    vbox:
                        spacing 6
                        text onde["sala"] style "caderno_texto" size (tam - 4) bold True substitute False
                        text onde["quando"] style "caderno_texto" size (tam - 4) substitute False
                        if aberto:
                            text onde["custo"] style "caderno_dica" size (tam - 5) substitute False
                        # Antes da primeira semana, a linha de cima já diz quando começa.
                        if onde["motivo"] and (aberto or onde["aberta"]):
                            text onde["motivo"] style "caderno_texto" size (tam - 4) bold True substitute False id ("favor_motivo_" + favor["id"])
            for nome, dono in devolver:
                # "Luminária de Nair" já diz de quem é.
                text (__("O que ficou comigo: {nome}.") if dono in nome else __("O que ficou comigo: {nome}, de {dono}.")).format(nome=nome, dono=dono) style "caderno_texto" size (tam - 4) substitute False
            if onde:
                textbutton _("Ver no mapa"):
                    style "caderno_botao"
                    text_size (tam - 2)
                    id ("favor_mapa_" + favor["id"])
                    action Show("mapa_aonde", favor_id=favor["id"])


# As mesmas noites da tela agenda_semanal, na página do notebook.
screen notebook_agenda(cores, estilo, tam):
    default historico = False
    $ semana = notebook_agenda_semana()
    $ estado = agenda_estado_tela(semana)
    $ estilos = {"titulo": "caderno_titulo", "texto": "caderno_texto", "meta": "caderno_dica", "botao": estilo + "_botao"}
    hbox:
        xfill True
        use notebook_titulo(__("Agenda · semana {n}").format(n=semana), None, cores, tam)
        hbox:
            xalign 1.0
            spacing 12
            textbutton _("Anterior"):
                style (estilo + "_botao")
                text_size (tam - 2)
                id "notebook_agenda_anterior"
                sensitive semana > 1
                selected False
                action [Function(notebook_agenda_ver, semana - 1), SetLocalVariable("historico", False)]
            textbutton _("Próxima"):
                style (estilo + "_botao")
                text_size (tam - 2)
                id "notebook_agenda_proxima"
                sensitive semana < 8
                selected False
                action [Function(notebook_agenda_ver, semana + 1), SetLocalVariable("historico", False)]
    text agenda_motivo_semana(semana) style "caderno_dica" size (tam - 4)
    viewport:
        style_prefix "caderno"
        id "notebook_agenda_noites"
        mousewheel True
        draggable True
        pagekeys True
        scrollbars "vertical"
        vscrollbar_unscrollable "hide"
        vbox:
            spacing 16
            xsize 1326
            if not any(agenda_noite_disponivel(semana, noite) for noite in AGENDA_NOITES):
                text agenda_proxima_oportunidade(semana) style "caderno_texto" size (tam - 2)
            hbox:
                spacing 18
                for noite in AGENDA_NOITES:
                    frame:
                        background rw_placa("#ffffff", "#d3dade")
                        padding (24, 20)
                        xsize 654
                        vbox:
                            spacing 12
                            text agenda_noite_nome(noite) style "caderno_titulo" size (tam + 4) color cores["cor"]
                            text agenda_cabecalho_noite(semana, noite, estado) style "caderno_dica" size (tam - 4)
                            use agenda_noite_conteudo(semana, noite, estado, estilos, tam - 2, tam - 2, 606, min(tam - 4, 28))
            if agenda_pendente(semana):
                text (__("Mudança a combinar. O acordo anterior continua valendo até você falar com {nome}.").format(nome=agenda_mentora_nome())) style "caderno_texto" size (tam - 2)
            text _("Reservar organiza a noite. Comparecer registra a atividade e cobra seu custo.") style "caderno_dica" size (tam - 4)
            textbutton (_("Ocultar notas históricas") if historico else _("Ver notas históricas")):
                style (estilo + "_botao")
                text_size (tam - 2)
                id "notebook_agenda_notas"
                action ToggleLocalVariable("historico")
            if historico:
                text _("Reservar não custa minutos nem energia e não marca presença. Mudar uma combinação exige nova conversa. Participar usa o custo da atividade; acordos antigos sem noite jogável são apenas consulta.") style "caderno_texto" size (tam - 2)


screen notebook_conquistas_pagina(cores, tam):
    $ secoes = conquistas_biblioteca()
    use notebook_titulo(_("Conquistas desta partida"), _("Contam o que você fez, com a cena de onde veio."), cores, tam)
    if not secoes:
        text _("Nenhuma conquista obtida por enquanto. Elas aparecem aqui conforme você vive a história."):
            style "caderno_texto"
            id "notebook_conquistas_vazio"
            size tam
    for titulo, lista in secoes:
        text titulo style "caderno_texto" size tam bold True
        for linha in [lista[i:i + 2] for i in range(0, len(lista), 2)]:
            hbox:
                spacing 18
                for c in linha:
                    frame:
                        background rw_placa("#ffffff", "#d3dade")
                        padding (22, 18)
                        xsize 654
                        hbox:
                            spacing 20
                            fixed:
                                xysize (84, 84)
                                add rw_placa(c["cor"])
                                if c.get("icone"):
                                    add Transform(c["icone"], xysize=(60, 60), fit="contain") align (0.5, 0.5)
                            vbox:
                                spacing 4
                                xsize 504
                                text c["title"] style "caderno_texto" size tam bold True
                                text c["desc"] style "caderno_texto" size (tam - 4)
                                text c["origem"] style "caderno_dica" size (tam - 6)
    text _("Lembranças desta partida, não um certificado. As que faltam ficam ocultas para não estragar a surpresa.") style "caderno_dica" size (tam - 4)
