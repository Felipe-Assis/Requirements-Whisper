# app_portal.rpy
# -------------------------------
# PORTAL DO ALUNO: o sistema antigo da secretaria
# -------------------------------
# Os avisos seguem a história: a prova de Helena, o cartaz falso do mural (momentos_curtos.rpy) e o
# roubo de senhas (rede.rpy). Só a senha e a chave de acesso ficam guardadas; nada disso muda cena.

default portal_senha = None
default portal_chave = False

init python:
    PORTAL_ENDERECO = "portal.universidade"
    PORTAL_FALSO = "portal.universiidade"
    PORTAL_PAGINAS = (("aulas", _("Minhas aulas")), ("avisos", _("Avisos da secretaria")), ("cadastro", _("Meu cadastro")), ("senha", _("Senha e acessos")))
    # (id, nome, com quem, quando, onde, o que é)
    PORTAL_AULAS = (
        ("ps", _("Projeto e Sociedade"), NOME_FAVOR_HELENA, _("quinta, 10h"), _("Sala de estudo"),
         _("Optativa. Prova com dois casos curtos, com consulta: pode levar os próprios resumos.")),
        ("aberta", _("Aula aberta"), _("Convidadas"), _("quarta, 18h"), _("Sala de estudo"),
         _("Uma folha por encontro. Conta presença e não dá nota.")),
    )
    # (id, senha, serve?, o que o portal responde)
    PORTAL_SENHAS = (
        ("igual", _("A de sempre, com um número no fim"), False, _("Recusada. Quem copiou a antiga testa essa primeiro.")),
        ("nome", _("Meu nome e o ano em que nasci"), False, _("Recusada. Isso dá para descobrir pela ficha de matrícula.")),
        ("frase", _("Quatro palavras que não têm nada a ver"), True, _("Aceita. É longa, é nova e você não usa em outro lugar.")),
    )

    def portal_ver_senha(cel):
        if cel and renpy.variant("touch"):
            # O viewport interpreta inteiros como pixels e números de ponto flutuante como proporções.
            topo = renpy.get_widget("app_portal", "portal_navegacao")
            renpy.get_widget("app_portal", "portal_rolagem").set_yoffset(int(renpy.render(topo, 612, 858, 0, 0).height))

    def portal_roubo():
        """O aviso sai no dia seguinte à noite em que o Rafa pediu ajuda, a última da semana 7 (rede.rpy)."""
        return store.rede_convite is not None and app_semana() >= 8

    def portal_avisos():
        """(id, data, título, texto), o mais novo primeiro."""
        avisos = []
        if portal_roubo():
            avisos.append(("roubo", __("fim da semana 7"), __("Senhas roubadas: troque a sua"),
                __("42 pessoas digitaram a senha numa página falsa. Ela abria por um código colado no bandejão. Com essas senhas, alguém copiou nome, telefone, CPF e foto de fichas de matrícula. Encerramos todas as sessões. O que foi copiado não tem como voltar.")))
        if "aviso" in store.momentos_vistos:
            avisos.append(("cartaz", __("semana 5, sábado"), __("A secretaria não cancela matrícula por cartaz"),
                __("Dúvidas no balcão, das 9h às 18h. Já tiramos do mural um cartaz que não é nosso.")))
        avisos.append(("prova", __("semana 4, segunda"), __("Projeto e Sociedade: prova com consulta"),
            __("Aviso da professora {nome}. Tragam poucos papéis, porque a mesa é pequena.").format(nome=__(NOME_FAVOR_HELENA))))
        return avisos

    def portal_conhece_falso():
        return portal_roubo() or "aviso" in store.momentos_vistos

    def portal_trocar(sid):
        if next(s for s in PORTAL_SENHAS if s[0] == sid)[2]:
            store.portal_senha = sid

    def portal_criar_chave():
        store.portal_chave = True

screen portal_titulo(texto):
    vbox:
        spacing 8
        text texto style "app_t" size app_tam(29) bold True color "#274b73"
        add Solid("#274b73") ysize 3

screen portal_acao(rot, acao, nome, larg=None):
    button:
        style "app_b"
        id nome
        if larg:
            xsize larg
        if renpy.variant("touch"):
            yminimum 112
        padding (22, 12)
        background app_contorno("#274b73", 3)
        hover_background app_fundo("#274b73")
        action acao
        alt __(rot)
        text rot style "app_t" size (31 if renpy.variant("touch") else app_tam(23)) bold True color "#274b73" hover_color "#ffffff" yalign .5

screen portal_quadro(certo=False):
    frame:
        style "empty"
        background (pal_caixa("#eef8f0", "#1d6b3a", 3) if certo else pal_caixa("#fff8e3", "#a06a00", 3))
        padding (20, 13)
        xfill True
        transclude

screen portal_letras(palavra, sobra, larg):
    $ l = min(48, larg // len(palavra))
    hbox:
        alt palavra
        for i, letra in enumerate(palavra):
            vbox:
                spacing 4
                frame:
                    style "empty"
                    xysize (l, 58)
                    background (pal_caixa("#fde3df", "#b3261e", 4) if i == sobra else pal_caixa("#ffffff", "#9caab8", 1))
                    text letra style "app_t" size (28 if l > 34 else 23) bold (i == sobra) color "#1c2733" align (.5, .5)

screen portal_comparar(larg):
    use portal_titulo(_("Confira letra por letra"))
    text _("{b}Este portal{/b}") style "app_t" size app_tam(23) color "#1c2733"
    use portal_letras(PORTAL_ENDERECO, -1, larg)
    if portal_conhece_falso():
        text _("{b}O cartaz do mural{/b}") style "app_t" size app_tam(23) color "#1c2733"
        use portal_letras(PORTAL_FALSO, 14, larg)
        use portal_quadro():
            text _("Tem um {b}i{/b} a mais em “universidade”. Quem lê com pressa não vê.") style "app_t" size app_tam(23) color "#1c2733"
        text _("A secretaria não pede CPF nem senha por cartaz.") style "app_t" size app_tam(23) color "#1c2733"
    else:
        text _("Antes de digitar a senha, leia o endereço inteiro. É ele que diz de quem é a página.") style "app_t" size app_tam(23) color "#1c2733"

screen portal_aulas(aula, cel):
    use portal_titulo(_("Minhas aulas"))
    for aid, nome, quem, quando, onde, sobre in PORTAL_AULAS:
        frame:
            style "empty"
            background pal_caixa("#ffffff", "#9caab8", 1)
            padding (0, 0)
            xfill True
            vbox:
                button:
                    style "app_b"
                    id ("portal_aula_" + aid)
                    if renpy.variant("touch"):
                        yminimum 112
                    xfill True
                    padding (18, 12)
                    background Solid("#eef2f6")
                    hover_background app_fundo("#cfe0ef", "#274b73", "#274b73")
                    action SetScreenVariable("aula", None if aula == aid else aid)
                    alt (__(nome) + ". " + __(quando) + ". " + (__("Aberto") if aula == aid else __("Abrir")))
                    vbox:
                        spacing 3
                        text (("▾ " if aula == aid else "▸ ") + __(nome)) style "app_t" size app_tam(24) bold True color "#1c2733"
                        text (__(quem) + " · " + __(quando) + " · " + __(onde)) style "app_t" size app_tam(22) color "#1c2733"
                if aula == aid:
                    frame:
                        style "empty"
                        padding (18, 12)
                        vbox:
                            spacing 8
                            text sobre style "app_t" size app_tam(22) color "#1c2733"
                            if aid == "aberta":
                                for tema, dado in UNIVERSIDADE_TEMAS.items():
                                    $ estado = universidade_estado_tema(tema)
                                    text (("○ " if estado == "nova" else "✓ ") + __(dado["titulo"]) + " {size=-3}" + (__("ainda não vista") if estado == "nova" else __("no seu caderno")) + "{/size}") style "app_t" size app_tam(22) color "#1c2733"
                            text _("{b}Prédio do projeto, térreo.{/b} O caminho está no Mapa do celular.") style "app_t" size app_tam(22) color "#1c2733"
    text _("Já cursada") style "app_t" size app_tam(24) bold True color "#1c2733"
    text _("Engenharia de Software. O material continua disponível.") style "app_t" size app_tam(22) color "#1c2733"

screen portal_lista_avisos(aviso, cel):
    $ avisos = portal_avisos()
    $ aberto = aviso or avisos[0][0]
    use portal_titulo(_("Avisos da secretaria"))
    vbox:
        for aid, quando, titulo, texto in avisos:
            frame:
                style "empty"
                background pal_caixa("#ffffff", "#9caab8", 1)
                xfill True
                vbox:
                    button:
                        style "app_b"
                        id ("portal_aviso_" + aid)
                        if renpy.variant("touch"):
                            yminimum 112
                        xfill True
                        padding (18, 12)
                        background Solid("#eef2f6")
                        hover_background app_fundo("#cfe0ef", "#274b73", "#274b73")
                        action SetScreenVariable("aviso", aid)
                        alt (titulo + ". " + quando + (". " + __("Aberto") if aid == aberto else ""))
                        if cel:
                            vbox:
                                text quando style "app_t" size app_tam(22) color "#1c2733"
                                text titulo style "app_t" size app_tam(23) bold True color "#1c2733"
                        else:
                            hbox:
                                text quando style "app_t" size app_tam(22) color "#1c2733" min_width 270
                                text titulo style "app_t" size app_tam(23) bold True color "#1c2733" xmaximum 760
                    if aid == aberto:
                        frame:
                            style "empty"
                            padding (20, 12, 20, 18)
                            vbox:
                                spacing 12
                                text texto style "app_t" size app_tam(23) color "#1c2733"
                                if aid == "roubo":
                                    text (_("{b}Você já trocou a senha.{/b}") if portal_senha else _("Troque a senha mesmo que você não tenha lido o código.")) style "app_t" size app_tam(23) color "#1c2733"
                                    use portal_acao(_("Ver senha e acessos") if portal_senha else _("Trocar minha senha"), [SetScreenVariable("pag", "senha"), SetScreenVariable("compara", False)], "portal_ir_senha")
                                elif aid == "cartaz":
                                    use portal_acao(_("Comparar os dois endereços"), SetScreenVariable("compara", True), "portal_comparar")

screen portal_cadastro(cel):
    use portal_titulo(_("Meu cadastro"))
    hbox:
        spacing 24
        if not cel:
            frame:
                style "empty"
                background pal_caixa("#d5dce3", "#9caab8", 1)
                xysize (180, 216)
                text player_name[:1].upper() style "app_t" size 88 color "#274b73" align (.5, .5) substitute False alt _("Sem foto")
        vbox:
            xsize (548 if cel else 860)
            for nome, valor in ((_("Nome"), player_name), (_("Telefone"), _("termina em 27")), (_("CPF"), _("escondido. A secretaria só mostra no balcão")), (_("Foto"), _("você não enviou"))):
                frame:
                    style "empty"
                    background pal_caixa("#ffffff", "#9caab8", 1)
                    padding (16, 11)
                    xfill True
                    hbox:
                        text nome style "app_t" size app_tam(22) bold True color "#1c2733" min_width 150
                        text valor style "app_t" size app_tam(22) color "#1c2733" xmaximum (360 if cel else 660) substitute False
    if portal_roubo():
        use portal_quadro():
            text _("{b}São os quatro dados que copiaram de outras fichas.{/b} A sua não está entre elas.") style "app_t" size app_tam(23) color "#1c2733"
    else:
        text _("Para corrigir um dado, passe no balcão, das 9h às 18h.") style "app_t" size app_tam(23) color "#1c2733"

screen portal_pagina_senha(tentou, trocando, cel, larg):
    $ roubo = portal_roubo()
    $ toque = renpy.variant("touch")
    $ aqui = __("Este celular") if cel else __("Este notebook")
    $ outro = __("Seu notebook") if cel else __("Seu celular")
    use portal_titulo(_("Senha e acessos"))
    if portal_senha:
        use portal_quadro(True):
            text (__("{b}✓ Senha trocada.{/b} Só um aparelho continua conectado: [aqui].").replace("[aqui]", aqui.lower())) style "app_t" size app_tam(23) color "#1c2733"
    elif roubo:
        use portal_quadro():
            text _("{b}Sua senha é de antes do roubo.{/b} Troque agora. As outras sessões vão ser encerradas.") style "app_t" size app_tam(23) color "#1c2733"
        if not trocando:
            use portal_acao(_("Trocar minha senha"), [SetScreenVariable("trocando", True), Function(portal_ver_senha, cel)], "portal_trocar")
        else:
            text _("Que senha você põe no lugar?") style "app_t" size app_tam(23) bold True color "#1c2733"
            for sid, rotulo, serve, resposta in PORTAL_SENHAS:
                use app_botao(rotulo, [Function(ui_manter_tela, portal_trocar, sid), SetScreenVariable("tentou", sid)], "portal_senha_" + sid, fundo="#e1e7ed", letra="#1c2733", foco="#274b73", foco_letra="#ffffff", t=27 if toque else 22, negrito=False, alin=0.0, h=112 if toque else 58)
            if tentou:
                text next(s[3] for s in PORTAL_SENHAS if s[0] == tentou) id "portal_resposta" style "app_t" size app_tam(23) bold True color "#8c1d17"
    else:
        text _("A senha não mudou neste semestre.") style "app_t" size app_tam(23) color "#1c2733"
    vbox:
        for onde, quando, situacao in ((aqui, __("agora"), __("Conectado")), (outro, __("antes do aviso") if roubo else __("hoje, 12h10"), __("Encerrado pela secretaria") if roubo else __("Conectado"))):
            frame:
                style "empty"
                background pal_caixa("#ffffff", "#9caab8", 1)
                padding (16, 11)
                xfill True
                if cel:
                    vbox:
                        text ("{b}" + onde + "{/b} · " + quando) style "app_t" size app_tam(22) color "#1c2733"
                        text situacao style "app_t" size app_tam(22) color "#1c2733"
                else:
                    hbox:
                        text onde style "app_t" size app_tam(22) bold True color "#1c2733" min_width 300
                        text quando style "app_t" size app_tam(22) color "#1c2733" min_width 260
                        text situacao style "app_t" size app_tam(22) color "#1c2733"
    if roubo:
        text _("Entrar com chave de acesso") style "app_t" size app_tam(25) bold True color "#1c2733"
        text (_("O aparelho só entrega a chave ao endereço verdadeiro. A página falsa pede e não recebe nada.")) style "app_t" size app_tam(22) color "#1c2733"
        if portal_chave:
            use portal_quadro(True):
                text _("{b}✓ Chave criada.{/b} Da próxima vez, você entra sem digitar a senha.") style "app_t" size app_tam(23) color "#1c2733"
        else:
            use portal_acao(_("Criar chave de acesso"), Function(ui_manter_tela, portal_criar_chave), "portal_chave")

screen portal_corpo(pag, aula, aviso, compara, tentou, trocando, cel, larg):
    vbox:
        xsize larg
        spacing 15
        if compara:
            use portal_comparar(larg)
        elif pag == "aulas":
            use portal_aulas(aula, cel)
        elif pag == "avisos":
            use portal_lista_avisos(aviso, cel)
        elif pag == "cadastro":
            use portal_cadastro(cel)
        else:
            use portal_pagina_senha(tentou, trocando, cel, larg)

screen portal_menu(pag, compara, cel):
    $ toque = renpy.variant("touch")
    for pid, nome in PORTAL_PAGINAS:
        $ on = pag == pid and not compara
        $ alerta = pid == "senha" and portal_roubo() and not portal_senha
        button:
            style "app_b"
            id ("portal_pag_" + pid)
            xsize (304 if cel else 324)
            yminimum (112 if toque else 66 if cel else 72)
            padding (16, 10)
            background (pal_caixa("#ffffff", "#ffffff", 1, "#274b73", 9) if on else pal_caixa("#d5dce3", "#9caab8", 1))
            hover_background app_fundo("#eceff2", "#274b73", "#274b73")
            action [SetScreenVariable("pag", pid), SetScreenVariable("compara", False)]
            alt (__(nome) + (". " + __("troque a senha") if alerta else "") + (". " + __("Escolhido") if on else ""))
            vbox:
                yalign .5
                text nome style "app_t" size (31 if toque else 22 if cel else app_tam(23)) bold on color "#1c2733" at app_aperta(.9 if cel else 1)
                if alerta:
                    text _("troque a senha") style "app_t" size (29 if toque else 22) bold True color "#9a1c15" at app_aperta(.9 if cel else 1)

screen portal_endereco(compara, cel):
    $ toque = renpy.variant("touch")
    frame:
        style "empty"
        background pal_sublinhado("#274b73", "#ffffff", 3)
        padding (20, 9, 20, 11)
        xfill True
        if cel:
            if toque:
                hbox:
                    spacing 10
                    vbox:
                        xsize 267
                        yalign .5
                        text PORTAL_ENDERECO style "app_t" size 29 bold True color "#1c2733"
                        text _("endereço oficial") style "app_t" size 31 color "#1d5b2f"
                    use portal_conferir(compara)
            else:
                vbox:
                    text PORTAL_ENDERECO style "app_t" size 25 bold True color "#1c2733"
                    hbox:
                        spacing 14
                        text _("endereço oficial") style "app_t" size 22 color "#1d5b2f" yalign .5
                        use portal_conferir(compara)
        else:
            fixed:
                ysize (112 if toque else 46)
                hbox:
                    spacing 16
                    yalign .5
                    text PORTAL_ENDERECO style "app_t" size 26 bold True color "#1c2733"
                    text _("endereço oficial") style "app_t" size 23 color "#1d5b2f" yalign .5
                fixed:
                    xalign 1.0
                    xysize (330, 112 if toque else 46)
                    use portal_conferir(compara)

screen portal_conferir(compara):
    button:
        style "app_b"
        id "portal_conferir"
        if renpy.variant("touch"):
            yminimum 112
            xsize 290
        padding (16, 7)
        xalign 1.0
        background app_contorno("#274b73", 2)
        hover_background app_fundo("#274b73")
        action ToggleScreenVariable("compara")
        text (_("Fechar a comparação") if compara else _("Conferir o endereço")) style "app_t" size (31 if renpy.variant("touch") else 22) color "#1c2733" hover_color "#ffffff" yalign .5

screen app_portal(aparelho="celular"):
    modal True
    zorder 115
    default pag = "avisos" if len(portal_avisos()) > 1 else "aulas"
    default aula = None
    default aviso = None
    default compara = False
    default tentou = None
    default trocando = False
    $ entrou = __("Você entrou como {nome}").format(nome=player_name)
    if aparelho == "notebook":
        $ altura_pagina = 834 if renpy.variant("touch") else 900
        use notebook_moldura(_("Portal do Aluno"), "#274b73", entrou, "#ffffff", toque=renpy.variant("touch")):
            vbox:
                use portal_endereco(compara, False)
                hbox:
                    frame:
                        style "empty"
                        background Solid("#d5dce3")
                        xysize (324, altura_pagina)
                        vbox:
                            use portal_menu(pag, compara, False)
                        text _("Balcão da secretaria\ndas 9h às 18h") style "app_t" size 22 color "#1c2733" pos (20, altura_pagina - 24) yanchor 1.0
                    viewport:
                        id "portal_rolagem"
                        xysize (1296, altura_pagina)
                        mousewheel True
                        draggable True
                        pagekeys True
                        scrollbars "vertical"
                        style_prefix "app"
                        vscrollbar_keyboard_focus False
                        frame:
                            style "empty"
                            padding (34, 24, 20, 40)
                            use portal_corpo(pag, aula, aviso, compara, tentou, trocando, False, 1216)
    else:
        use celular_moldura(_("Portal do Aluno"), "#274b73", entrou):
            add Solid("#ffffff")
            viewport:
                id "portal_rolagem"
                xysize (612, 858)
                mousewheel True
                draggable True
                pagekeys True
                scrollbars "vertical"
                style_prefix "app"
                vscrollbar_keyboard_focus False
                vbox:
                    xsize 612
                    vbox:
                        id "portal_navegacao"
                        use portal_endereco(compara, True)
                        vpgrid:
                            cols 2
                            spacing 2
                            use portal_menu(pag, compara, True)
                    frame:
                        style "empty"
                        padding (20, 18, 20, 30)
                        use portal_corpo(pag, aula, aviso, compara, tentou, trocando, True, 570)
