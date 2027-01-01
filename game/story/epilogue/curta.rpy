# curta.rpy
# -------------------------------
# O CURTA DO ESTÁGIO: até três ilustrações vistas, quatro segundos cada, no quarto da última noite
# -------------------------------
# Tudo é opcional. Uma imagem vai para a cortiça; uma pode ir para uma pessoa que você conheceu, e ela
# responde no Papo sobre aquela imagem. Não muda amizade, nota nem final.
# O que atravessa partidas é só persistent.rw_mural_foto (epilogo_vivo.rpy): imagem, empresa e quem curtiu.

# {"cg": id, "para": contato}: o que foi mandado nesta partida.
default curta_envio = None
# O quarto já voltou a aparecer depois do envio? Só então o coração está no papel.
default curta_voltou = False
default curta_vista = False
# O que está escolhido nas telas do curta. Mora aqui, e não na tela, para carregar de onde parou:
# a imagem do filme, a da parede, a que vai para alguém, quem recebe e a frase.
default curta_n = 0
default curta_cg = None
default curta_cg_mandar = None
default curta_para = None
default curta_frase = ""

init -1 python:
    class CurtaMarca(NoRollback):
        """O que voltar a fala não desfaz: as fotos de antes desta partida, as da última gravação e a imagem mandada."""
        def __init__(self):
            self.antes = None
            self.gravadas = []
            self.enviada = None
            self.enviada_saiu = False

    class CurtaFrase(VariableInputValue):
        def set_text(self, texto):
            super().set_text(texto)
            renpy.retain_after_load()

default curta_marca = CurtaMarca()

init python:
    CURTA_FILME = {
        "startup": ("u1", "j8_chuva", "u5"),
        "saude": ("s1", "s4", "favor_jantar"),
        "corporativo": ("c1", "c4", "c3"),
    }
    # Quem recebe responde sobre a imagem que recebeu. Texto aprovado em achados/rodada-6/ligacao-e-curta.md.
    CURTA_RESPOSTAS = {
        "u1": {
            "joice": _("Tem um sofá verde no seu trabalho?? E eu te imaginando num cubículo"),
            "npc_roommate": _("Foi na semana que eu te mostrei a planilha. Vc fingiu bem 😂"),
            "st_mentora": _("Eu tinha subido a escada repetindo seu nome pra não errar 🙂"),
            "st_mobile": _("caraca, essa mesa arrumada. tira print que não se repete kkk"),
            "st_qualidade": _("Oxe, nessa hora eu tava era lendo a avaliação de uma estrela"),
            "st_techlead": _("Dez minutos depois eu já estava em outra reunião."),
        },
        "j8_chuva": {
            "joice": _("Vc guardou a da nuvem feia!! Eu não vendia essa bolsa nem com desconto 😅"),
            "npc_roommate": _("Olha essa chuva. E a nossa roupa no varal kkk"),
            "st_mentora": _("Olha o Cristo sumindo na chuva!"),
            "st_mobile": _("que toró. e ela de boa no sofá"),
            "st_qualidade": _("Oxe, e ela calma assim com esse temporal?"),
            "st_techlead": _("Com essa chuva eu fico olhando se o servidor caiu. Ela está mais tranquila."),
        },
        "u5": {
            "joice": _("Quem é a de amarelo? Ficou ótima com esse fundo azul"),
            "npc_roommate": _("Essa é a Bia que vc tanto falava? Mandou bem"),
            "st_mentora": _("Da coxia eu só via as costas dela. Que bom ter essa de frente!"),
            "st_mobile": _("dá pra me ouvir batendo palma até na foto kkk"),
            "st_qualidade": _("Fui contar as cadeiras e perdi a conta quando a Bia começou"),
            "st_techlead": _("O telão não caiu. Eu fiquei olhando só para isso."),
        },
        "s1": {
            "joice": _("Que rabo de cavalo impecável o dessa moça. Pergunta como ela prende"),
            "npc_roommate": _("Seu primeiro dia! E eu em casa querendo saber como foi"),
            "developer_requirements": _("Eu apresentei a equipe inteira de uma vez, né? Nem respirei 😅"),
            "developer_coding": _("E ninguém te avisou do tanto de reunião."),
            "developer_ai": _("tô procurando quem é de costas lá no fundo. será que sou eu?"),
            "developer_security": _("A porta tá aberta na foto. Depois a gente conversa sobre isso"),
            "developer_management": _("Primeiro dia, e já pegou a reunião de abertura."),
            "developer_quality": _("Olha a luz entrando! De tarde essa sala fica linda"),
            "developer_project": _("Dá pra ver o quadro ali no canto. Tava quase vazio perto do que ficou."),
            "developer_test": _("nem mostra a cafeteira! kkk"),
        },
        "s4": {
            "joice": _("O da camisa florida tem bom gosto. Quem é?"),
            "npc_roommate": _("Tinha bolo de chocolate e vc não trouxe um pedaço?"),
            "developer_requirements": _("A cara do Mateus na porta... Ele não desconfiou de nada"),
            "developer_coding": _("Olha essa festa. Eu só pedi duas coisas naquele dia, um brigadeiro e um descanso dos bugs."),
            "developer_ai": _("minha camisa saiu bem demais nessa"),
            "developer_security": _("Eu só perguntei por que tava tão quieto. Vocês me pegaram"),
            "developer_management": _("Cadê eu? Devo ter ido buscar copo."),
            "developer_quality": _("Olha eu ali batendo palma! O checklist de felicidade foi ideia minha"),
            "developer_project": _("Bolo em cima de rodinha. Eu teria posto na mesa."),
            "developer_test": _("meu boné aparece mais que o bolo"),
        },
        "favor_jantar": {
            "joice": _("Esse avental é bom, viu. E a listra do moço também"),
            "npc_roommate": _("Eu tava nesse jantar! Fiquei fora do quadro"),
            "developer_requirements": _("Que cozinha linda! Quem cozinhou?"),
            "developer_coding": _("Boa cozinha. Dá um risoto."),
            "developer_ai": _("a listra dele é da cor da luz, que massa"),
            "developer_security": _("Sobrou alguma coisa? Pergunto por curiosidade"),
            "developer_management": _("Mesa pra quantos? Já comecei a fazer conta."),
            "developer_quality": _("Que avental bonito! E tá limpo, hein"),
            "developer_project": _("Cozinha organizada. Cada coisa no lugar."),
            "developer_test": _("se faltar cadeira eu como em pé, sem problema"),
        },
        "c1": {
            "joice": _("Esse blazer amarelo é tudo. A tela, coitada"),
            "npc_roommate": _("Essa tela parece a da secretaria da faculdade kkk"),
            "co_mentora": _("Repara no campo de baixo. Continua vazio."),
            "co_legado": _("Esse campo eu pulava. Pode contar para a Valéria."),
            "co_dev": _("eu via essa tela todo dia e nem reparava no campo vazio"),
            "co_qualidade": _("48213. Decorei o número."),
        },
        "c4": {
            "joice": _("Quem é esse com o dedo no botão?? Ele apertou?"),
            "npc_roommate": _("Se fosse eu já tinha apertado kkk"),
            "co_mentora": _("Ainda bem que o Jorge atendeu o telefone."),
            "co_legado": _("Ele tirou o dedo. Fui eu que mandei."),
            "co_dev": _("eu tava suando frio nessa hora, tá?"),
            "co_qualidade": _("Eu pediria duas confirmações nesse botão."),
        },
        "c3": {
            "joice": _("Quem larga pizza pela metade?? Que horas eram?"),
            "npc_roommate": _("Foi a noite que vc não voltou! A casa ficou quieta demais"),
            "co_mentora": _("Eu com o papel na mão e a pizza esfriando. Foi isso mesmo."),
            "co_legado": _("Eu estava com a Tia Neide. Pizza, ninguém levou."),
            "co_dev": _("eu tava fora do quadro, vendo a barra andar"),
            "co_qualidade": _("Os seis passos. Eu ainda sei de cor."),
        },
    }
    # Com a pausa da rotina no roteiro (co_ensaio), a virada teve sete passos.
    CURTA_SETE_PASSOS = _("Sete passos. O último era religar a rotina das 72 h. Ainda sei de cor.")
    # O que se mexe em cada imagem: um brilho (centro, tamanho e cor), a chuva no vidro, o confete ou o cursor.
    CURTA_BRILHO = {
        "u1": (1640, 300, 900, 900, "#ffdf9c"), "u5": (975, 520, 760, 980, "#fff3d0"),
        "s1": (1780, 330, 900, 800, "#ffe7ae"), "favor_jantar": (215, 300, 560, 520, "#ffd08a"),
        "c4": (1790, 260, 900, 700, "#ffb066"), "c3": (1650, 670, 760, 640, "#7fb4ff"),
    }

    def curta_cenas():
        """As imagens do filme que esta partida mostrou, na ordem da história. Com menos, o filme encurta."""
        vistas = getattr(store, "cg_vistas", None) or ()
        return [c for c in CURTA_FILME[current_route()] if c in vistas and cg_disponivel(c)]

    def curta_rever():
        """[(rota, cenas)] das rotas concluídas, quando já são duas: o filme que cada conclusão mostrou."""
        if not empresas_pode():
            return []
        filmes = [(r, [c for c in finais_concluidas()[r] if cg_disponivel(c)]) for r in empresas_rotas()]
        return [(r, cenas) for r, cenas in filmes if cenas]

    def curta_passar(n):
        store.curta_n = n

    def curta_abrir(cenas):
        """Rever, por cima do quarto. Sem valor de retorno: ele encerraria a tela do quarto."""
        curta_passar(0)
        renpy.show_screen("curta_filme", cenas=cenas, fim=Hide("curta_filme"))
        renpy.restart_interaction()

    def curta_marcar(nome, valor):
        """Uma escolha das telas do curta, guardada também para quem salva no meio."""
        setattr(store, nome, valor)
        renpy.restart_interaction()

    def curta_resposta(cid, cg):
        if (cid, cg) == ("co_qualidade", "c3") and store.co_ensaio_reversao == "pausa":
            return __(CURTA_SETE_PASSOS)
        return __(CURTA_RESPOSTAS[cg][cid])

    def curta_parado():
        # Quem lê com a voz também passa as imagens no próprio ritmo.
        return not persistent.vida_movimento or _preferences.transitions == 0 or bool(_preferences.self_voicing)

    def curta_arquivo(cid):
        # A C1 só tem o SGC no monitor depois de composta.
        return "images/evolucao/curta/c1_tela.webp" if cid == "c1" else CGS[cid]["arquivo"]

    def curta_imagem(cid, largura, altura):
        return Transform(curta_arquivo(cid), fit="cover", xysize=(largura, altura))

    def curta_vida(cid):
        """O detalhe que se mexe por cima da ilustração. Nenhum rosto é redesenhado."""
        partes = []
        if cid in CURTA_BRILHO:
            x, y, larg, alt, cor = CURTA_BRILHO[cid]
            partes.append(At(Transform("images/evolucao/curta/brilho.webp", matrixcolor=TintMatrix(cor), xysize=(larg, alt),
                                       anchor=(0.5, 0.5), pos=(x, y)), curta_pulsa))
        elif cid == "s4":
            for i, cor in enumerate(("#ffd54a", "#ff7a7a", "#6fd3ff", "#9be36b")):
                partes.append(SnowBlossom(Solid(cor, xysize=(9 + 2 * i, 14)), count=9, xspeed=(-30, 40), yspeed=(110, 190), start=0.6, fast=True))
        elif cid == "j8_chuva":
            # Só no vidro, à direita da mão dela.
            partes.append(Transform(SnowBlossom(Solid("#e4efffa0", xysize=(2, 26)), count=70, xspeed=(-24, -12), yspeed=(720, 940), fast=True),
                                    crop=(1345, 30, 250, 390), pos=(1345, 30)))
        elif cid == "c1":
            partes.append(At(Solid("#14202b", xysize=(4, 28), pos=(1142, 536)), curta_cursor))
        return Fixed(*partes, xysize=(1920, 1080))

    def curta_segundos(cenas):
        return 4 * len(cenas)

    # ---------- mandar ----------
    def curta_pessoas():
        """Joice, Rafa e a equipe da rota: só quem você conheceu nesta partida."""
        return [c for c in ["joice", "npc_roommate"] + route_team() if c in AMIGOS_DATA and getattr(store, "contato_" + c, False)]

    def curta_mandar(cid, cg, frase):
        n = curta_segundos(curta_cenas())
        texto = __("olha, meu estágio em {n} segundos kkk").format(n=n)
        frase = " ".join((frase or "").split())[:80]
        conversa_entregar(cid, "curta:" + cg, "user", texto + ("\n" + frase if frase else ""), foto=curta_arquivo(cg), lida=True)
        advance_minutes(3)
        conversa_entregar(cid, "curta:" + cg + ":resposta", cid, curta_resposta(cid, cg), lida=True)
        store.curta_envio = {"cg": cg, "para": cid}
        curta_marca.enviada = {"rota": current_route(), "cg": cg, "curtiu": cid}
        curta_marca.enviada_saiu = False
        store.curta_voltou = False

    # ---------- salvar no computador ----------
    def curta_pasta():
        import os
        casa = os.path.expanduser("~")
        imagens = os.path.join(casa, "Pictures")
        return os.path.join(imagens if os.path.isdir(imagens) else casa, "The Requirements Whisperer")

    def curta_pode_salvar():
        return bool((renpy.windows or renpy.macintosh or renpy.linux) and not renpy.emscripten)

    def curta_salvar(cg):
        """Copia a ilustração para a pasta de imagens. Devolve o que dizer na tela."""
        import os
        try:
            pasta = curta_pasta()
            os.makedirs(pasta, exist_ok=True)
            arquivo = curta_arquivo(cg)
            destino = os.path.join(pasta, "%s-%s%s" % (current_route(), cg, os.path.splitext(arquivo)[1]))
            with renpy.open_file(arquivo) as origem, open(destino, "wb") as saida:
                saida.write(origem.read())
        except Exception as erro:
            renpy.display.log.write("Curta, salvar imagem: %r", erro)
            return __("Não deu para salvar a imagem neste computador.")
        return __("Imagem salva em {pasta}").format(pasta=pasta)

transform curta_pulsa:
    additive 1.0 alpha 0.12
    block:
        ease 1.7 alpha 0.5
        ease 1.7 alpha 0.12
        repeat

transform curta_cursor:
    alpha 1.0
    pause 0.5
    alpha 0.0
    pause 0.5
    repeat

transform curta_passa:
    subpixel True
    align (0.5, 0.5)
    on appear, show:
        alpha 0.0 zoom 1.0
        parallel:
            linear 0.7 alpha 1.0
        parallel:
            linear 4.8 zoom 1.07
    on hide:
        linear 0.7 alpha 0.0

# ---------------- a sequência ----------------

label curta_estagio:
    $ renpy.dynamic("curta_lista")
    $ curta_lista = curta_cenas()
    if not curta_lista:
        return
    $ curta_cg = curta_lista[0]
    $ curta_n = 0
    window hide
    call screen curta_filme(curta_lista)

label curta_estagio_escolha:
    window hide
    call screen curta_escolher(curta_lista)
    if not isinstance(_return, tuple):
        return
    $ curta_cg = _return[1]
    if _return[0] == "mandar":
        $ curta_cg_mandar, curta_para, curta_frase = curta_cg, None, ""
        call screen curta_mandar(curta_lista)
        if not isinstance(_return, tuple):
            jump curta_estagio_escolha
        $ rw_audio_ui("message_send")
        $ curta_mandar(*_return)
    # Quem respondeu "Agora não" ainda encontra o convite no quarto.
    $ curta_vista = True
    $ epi_mural_cg = curta_cg
    $ epi_guardar_lembranca()
    if curta_envio and _return[0] == curta_envio["para"]:
        call screen curta_conversa(curta_envio["para"])
    return

# ---------------- o filme ----------------

screen curta_filme(cenas, fim=Return(True)):
    modal True
    zorder 130
    $ n = min(curta_n, len(cenas) - 1)
    $ parado = curta_parado()
    $ seguir = Function(ui_manter_tela, curta_passar, n + 1) if n < len(cenas) - 1 else fim
    key "game_menu" action fim
    # Quem abriu com o mouse ainda não tem foco: Enter passa a imagem assim mesmo.
    key "K_RETURN" action seguir
    key "K_KP_ENTER" action seguir
    add Solid("#000000")
    for i, cid in enumerate(cenas):
        if parado:
            if i == n:
                add curta_imagem(cid, 1920, 1080)
        else:
            showif i == n:
                fixed at curta_passa:
                    xysize (1920, 1080)
                    add curta_imagem(cid, 1920, 1080)
                    add curta_vida(cid)
    if not parado:
        timer 4.0 repeat True action seguir
    hbox:
        align (0.98, 0.97)
        spacing 18
        if parado:
            textbutton (_("Próxima imagem") if n < len(cenas) - 1 else _("Terminar")):
                style "painel_principal"
                id "curta_proxima"
                default_focus True
                action seguir
                alt ((__("Próxima imagem") if n < len(cenas) - 1 else __("Terminar")) + ". " + __("Na tela: {legenda}").format(legenda=epi_legenda(cenas[n])))
        textbutton _("Pular"):
            style "painel_botao"
            id "curta_pular"
            action fim

# ---------------- uma imagem para a parede ----------------

screen curta_cartoes(cenas, marcada, largura, prefixo):
    hbox:
        spacing 22
        for cid in cenas:
            button:
                style "epi_etiqueta"
                id (prefixo + cid)
                padding (12, 12)
                selected marcada == cid
                selected_background Solid("#ffe08a")
                hover_background pal_caixa("#fff5c7", "#99ccff", 5)
                action Function(ui_manter_tela, curta_marcar, "curta_cg", cid)
                alt (epi_legenda(cid) + (", " + __("escolhida") if marcada == cid else ""))
                fixed:
                    fit_first True
                    vbox:
                        spacing 6
                        add curta_imagem(cid, largura, largura * 9 // 16)
                        if largura > 300:
                            text epi_legenda(cid) style "epi_etiqueta_text" size epi_tam(23) xmaximum largura substitute False
                    if marcada == cid:
                        add rw_placa_redonda("#fffdf6", 48) align (1.0, 0.0)
                        add rw_icone("visto", "#1d2a30", 32) align (1.0, 0.0) offset (-8, 8)

screen curta_escolher(cenas):
    modal True
    zorder 90
    default aviso = ""
    key "game_menu" action Return("fechar")
    add Solid("#05080cb8")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1560
        vbox:
            spacing 20
            text _("Qual você quer pôr na parede?") style "nb_titulo"
            use curta_cartoes(cenas, curta_cg, 448, "curta_cg_")
            hbox:
                spacing 18
                box_wrap True
                box_wrap_spacing 12
                textbutton _("Só pôr na parede"):
                    style "painel_botao"
                    id "curta_so_parede"
                    action Return(("parede", curta_cg))
                if curta_pessoas():
                    textbutton _("Mandar para alguém"):
                        style "painel_principal"
                        id "curta_mandar"
                        action Return(("mandar", curta_cg))
                if curta_pode_salvar():
                    textbutton _("Salvar no computador"):
                        style "painel_botao"
                        id "curta_salvar"
                        action Function(curta_salvar_na_tela)
                textbutton _("Agora não"):
                    style "painel_botao"
                    id "curta_nao"
                    action Return("fechar")
            if aviso:
                text aviso style "nb_texto" size epi_tam(22) xmaximum 1460 id "curta_aviso" substitute False
            use epi_privacidade

init python:
    def curta_salvar_na_tela():
        renpy.set_screen_variable("aviso", curta_salvar(store.curta_cg), screen="curta_escolher")
        renpy.restart_interaction()

# ---------------- mandar para uma pessoa ----------------

screen curta_mandar(cenas):
    modal True
    zorder 110
    default campo = CurtaFrase("curta_frase", default=False)
    $ sel, para, frase = curta_cg_mandar, curta_para, curta_frase
    $ tam = 28 if texto_maior_ativo() else 24
    use celular_moldura(_("Mandar para"), cor=cel_cor(), fundo="#e8ecec", voltar=_("Voltar"), voltar_acao=Return("voltar"), voltar_id="curta_mandar_voltar"):
        vbox:
            pos (20, 18)
            xsize 572
            spacing 12
            if len(cenas) > 1:
                hbox:
                    spacing 10
                    for cid in cenas:
                        button:
                            style "empty"
                            id ("curta_manda_" + cid)
                            background rw_placa("#ffffff")
                            hover_background rw_placa("#d6e4fb", "#17141f", foco=True)
                            selected_background rw_placa("#ffd478", "#17141f")
                            selected_hover_background rw_placa("#ffe39a", "#17141f", foco=True)
                            padding (9, 9)
                            selected sel == cid
                            action Function(ui_manter_tela, curta_marcar, "curta_cg_mandar", cid)
                            alt (epi_legenda(cid) + (", " + __("escolhida") if sel == cid else ""))
                            fixed:
                                fit_first True
                                add curta_imagem(cid, 164, 92)
                                if sel == cid:
                                    add rw_placa_redonda("#fffdf6", 38) align (1.0, 0.0)
                                    add rw_icone("visto", "#1d2a30", 26) align (1.0, 0.0) offset (-6, 6)
            else:
                add curta_imagem(sel, 356, 200)
            text _("Uma frase sua, se quiser") style "cel_escuro" size tam bold True
            button:
                style "cel_folha_botao"
                id "curta_frase"
                xfill True
                action (Show("editor_toque", alvo=campo, titulo=_("Uma frase sua, se quiser"), limite=80) if teclado_virtual_ativo() else campo.Toggle())
                alt (__("Uma frase sua, se quiser") + ". " + chat_texto_literal(frase))
                if teclado_virtual_ativo():
                    text (chat_texto_literal(frase) or __("Escrever")) style "cel_escuro" size tam substitute False
                else:
                    input:
                        value campo
                        length 80
                        exclude "{}[]"
                        size tam
                        color "#17141f"
                        xmaximum 510
            viewport:
                id "curta_pessoas"
                ysize (372 if texto_maior_ativo() else 404)
                mousewheel True
                draggable True
                scrollbars "vertical"
                vscrollbar_unscrollable "hide"
                vpgrid:
                    cols 2
                    spacing 10
                    for cid in curta_pessoas():
                        button:
                            style "cel_folha_botao"
                            id ("curta_para_" + cid)
                            xysize (268, 86)
                            padding (10, 8)
                            selected para == cid
                            selected_background rw_placa("#ffd478", "#17141f")
                            selected_hover_background rw_placa("#ffe39a", "#17141f", foco=True)
                            action Function(ui_manter_tela, curta_marcar, "curta_para", cid)
                            alt (im_nome(cid) + (", " + __("vai receber") if para == cid else ""))
                            hbox:
                                spacing 10
                                yalign 0.5
                                add contato_redondo(cid, 62) yalign 0.5
                                text im_nome(cid) style "cel_escuro" size tam bold True yalign 0.5 xmaximum 140 substitute False
                                if para == cid:
                                    add rw_icone("visto", "#17141f", 26) yalign 0.5
            textbutton (__("Mandar para {nome}").format(nome=im_nome(para)) if para else __("Escolha uma pessoa")):
                style "cel_folha_principal"
                id "curta_enviar"
                xfill True
                text_size tam
                sensitive bool(para)
                action Return((para, sel, frase))

# A conversa, só para ler. Ela também fica no Papo desta partida.
screen curta_conversa(cid, fechar=Return("lida")):
    modal True
    zorder 140
    $ mensagens = conversa_mensagens(cid)
    $ tam = 30 if texto_maior_ativo() else 25
    use celular_moldura(im_nome(cid), cor=cel_cor(), fundo="#e8ecec", voltar=_("Voltar"), voltar_acao=fechar, voltar_id="curta_conversa_voltar"):
        viewport:
            id "curta_conversa_lista"
            pos (18, 14)
            xysize (580, 820)
            yinitial 1.0
            mousewheel True
            draggable True
            pagekeys True
            scrollbars "vertical"
            vscrollbar_unscrollable "hide"
            vbox:
                xsize 560
                spacing 12
                for i, m in enumerate(mensagens):
                    use chat_balao(m, i, mensagens, tam)

# ---------------- a foto de perto ----------------

screen curta_foto_parede(foto, indice, lugar, largura, altura):
    $ quem = epi_curtiu(foto)
    button:
        style "epi_etiqueta"
        id ("epi_foto_parede_%d" % indice)
        pos lugar
        padding (6, 6)
        action Show("curta_foto_grande", foto=foto, indice=indice)
        alt (__("{legenda}, foto na parede.").format(legenda=epi_legenda(foto["cg"])) + (" " + __("{nome} curtiu.").format(nome=im_nome(quem)) if quem else ""))
        fixed:
            fit_first True
            add epi_foto(foto["cg"], largura, altura)
            if quem:
                add "images/evolucao/curta/coracao.webp" xysize (max(32, altura * 2 // 5), max(32, altura * 2 // 5)) align (1.0, 1.0) offset (16, 14)

screen curta_foto_grande(foto, indice):
    modal True
    zorder 120
    $ quem = epi_curtiu(foto)
    $ fechar = Hide("curta_foto_grande")
    $ minha = curta_envio and curta_envio["cg"] == foto["cg"] and foto["rota"] == current_route() and quem
    key "game_menu" action fechar
    add Solid("#05080ccc")
    vbox:
        align (0.5, 0.5)
        spacing 24
        frame:
            xalign 0.5
            background Solid("#fffdf6")
            padding (26, 26, 26, 20)
            vbox:
                spacing 16
                add epi_foto(foto["cg"], 1184, 666)
                fixed:
                    xysize (1184, 52)
                    text epi_legenda(foto["cg"]) style "epi_etiqueta_text" size epi_tam(30) yalign 0.5 id "curta_grande_legenda" substitute False
                    if quem:
                        hbox:
                            align (1.0, 0.5)
                            spacing 10
                            add "images/evolucao/curta/coracao.webp" xysize (40, 40) yalign 0.5
                            text im_nome(quem) style "epi_etiqueta_text" size epi_tam(28) bold True color "#8f1530" yalign 0.5 id "curta_grande_quem" substitute False
        hbox:
            xalign 0.5
            spacing 18
            box_wrap True
            box_wrap_spacing 12
            if minha:
                textbutton _("Ver a conversa"):
                    style "painel_botao"
                    id "curta_ver_conversa"
                    action Show("curta_conversa", cid=quem, fechar=Hide("curta_conversa"))
            for rota, cenas in curta_rever():
                textbutton __("Rever o curta: {nome}").format(nome=__(EMPRESAS_ROTAS[rota])):
                    style "painel_botao"
                    id ("curta_rever_" + rota)
                    action Function(curta_abrir, cenas)
            textbutton _("Voltar ao quarto"):
                style "painel_principal"
                id "curta_grande_voltar"
                default_focus True
                action fechar

screen epi_privacidade():
    text _("A foto que fica no quarto guarda só qual imagem, qual empresa e quem curtiu, neste aparelho. Seu nome e seus textos não entram."):
        style "nb_dica"
        size epi_tam(22)
        xmaximum 1250
