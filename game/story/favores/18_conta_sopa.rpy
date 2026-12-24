# "A conta que não fecha": Guto, a planilha da sopa de quinta e Lia, que divide o fogão com ele e não é um
# dos oito. Joice é opcional: em cada visita, vem se quem joga acerta o convite. Onde ela esteve fica nas
# escolhas do favor (joice_<etapa>); sem ela, nada se perde.
# O corpo está em favor_historia_conta_sopa_cena; este envelope limpa a cena em qualquer
# saída. As decisões ficam nas escolhas do favor e nunca entram na avaliação do estágio.

# Guto e Joice se conhecem por quem joga, aqui ou em "O cartaz da sopa"; Lia e Joice também.
default lia_joice_apresentadas = False
# True enquanto Joice está na cozinha, na visita em andamento.
default sopa_joice_aqui = False

init python:
    # estado: valores (mercado, feira, pão, gás), total, por pessoa, até que linha a soma vai e recado.
    SOPA_PLANILHA = {
        "erro": (("260", "80", "60", "80"), "400", "50", None, ""),
        "por_cima": (("260", "80", "60", "80"), "400", "60", None, _("O 60 foi digitado por cima da fórmula.")),
        "nova": (("260", "80", "60", "80"), "400", "50", None, _("Planilha nova, fórmula copiada da antiga.")),
        "papel": (("260", "80", "60", "80"), "400", "50", None, _("No papel: 480 ÷ 8 = 60")),
        "formula": (("260", "80", "60", "80"), "400", "50", 3, _("A soma vai da 1ª à 3ª linha.")),
        "certa": (("260", "80", "60", "80"), "480", "60", 5, _("A soma pega a coluna inteira.")),
        "texto": (("260", "80", _("60 reais"), "80"), "420", "52,50", 5, _("No papel: 480 ÷ 8 = 60")),
        "celular": (("260", "80", _("60,00 (já paguei)"), "80"), "420", "52,50", 5, _("Lançado pelo celular.")),
        "trava": (("260", "80", "60", "80"), "480", "60", 5, _("4 contas esperadas, 4 somadas.")),
        "falta": (("260", "80", "60", ""), "400", "50", 5, _("4 contas esperadas, 3 somadas. Falta: gás.")),
    }
    SOPA_CONTAS = (_("Mercado"), _("Feira"), _("Pão"), _("Gás"))
    SOPA_REGRAS = {
        "exemplo": _("Avisou até terça, não paga aquele mês.\n\nExemplo: total de 480 com seis pessoas, 80 cada."),
        "formula_regra": _("=SOMA(B2:B6) dá o total. =CONT.NÚM(B2:B6) diz quantas contas entraram. =B7/B9 divide o total pelo número de pessoas da célula B9…"),
        "perguntar": _("Em caso de dúvida, falar com o Guto."),
    }

    # Peças do gesto: (id, o que está escrito, o que a célula responde, quem comenta, comentário, critério).
    # "ajuda" é quem acompanha o teste: Lia ou, se veio, Joice. O comentário tem as duas falas, nesta ordem.
    SOPA_PECAS = (
        ("sessenta", _("sessenta"), _("Recusado: aqui só entra número."), "ajuda",
         (_("Por extenso, não. Essa não conversa."), _("Por extenso, nada. Ela é exigente.")), "palavra"),
        ("reais", _("60 reais"), _("Recusado: só o número, sem a palavra."), "guto", _("Essa é a do Rafa. Agora ela não engole."), "misturado"),
        ("caro", _("caro"), _("Recusado: aqui só entra número."), "guto", _("É verdade. Só não é um valor."), "palavra"),
        ("gas", _("nota do gás: 80"), _("Aceito: 80 é número. Mas a contagem avisou: 4 contas esperadas, 3 somadas. Falta: gás."), "ajuda",
         (_("A célula aceitou. A contagem perguntou quem faltou."), _("A célula você enganou. A contagem, não.")), "contagem"),
    )
    SOPA_CRITERIOS = (
        ("palavra", _("Recusa uma palavra no lugar do valor")),
        ("misturado", _("Recusa número com palavra junto")),
        ("contagem", _("Avisa quando uma conta fica de fora")),
    )

    def sopa_peca(pid):
        return next((p for p in SOPA_PECAS if p[0] == pid), None)

    def sopa_comentario(peca):
        """(nome, fala) de quem comenta a peça testada."""
        if peca[3] == "guto":
            return NOME_FAVOR_GUTO, peca[4]
        return (NOME_JOICE, peca[4][1]) if store.sopa_joice_aqui else (NOME_FAVOR_LIA, peca[4][0])

    def sopa_com_joice(etapa=None):
        """Se Joice esteve nessa visita. Sem etapa, se esteve em alguma."""
        etapas = (etapa,) if etapa else ("preparar", "retorno", "continuidade")
        return any(favor_historia_valor("conta_sopa", "joice_" + e, False) for e in etapas)

    def sopa_chega_joice(etapa):
        store.sopa_joice_aqui = True
        favor_escolher("conta_sopa", "joice_" + etapa, True)

    def sopa_foco(alvo):
        """Pelo teclado, o foco segue o gesto: do papel para a célula e da célula para o próximo papel."""
        import pygame
        evento = renpy.display.interface.last_event
        if evento is not None and evento.type == pygame.KEYDOWN:
            renpy.set_focus("sopa_quebrar", alvo)

    def sopa_pega(pid):
        escopo = renpy.get_screen("sopa_quebrar").scope
        escopo["na_mao"], escopo["arrastando"] = pid, False
        sopa_foco("sopa_celula")
        renpy.restart_interaction()

    def sopa_solta():
        """Solta na célula do pão a peça que está na mão."""
        escopo = renpy.get_screen("sopa_quebrar").scope
        if escopo["na_mao"]:
            escopo["ultima"] = escopo["na_mao"]
            escopo["testadas"] = escopo["testadas"] | {escopo["na_mao"]}
        escopo["na_mao"], escopo["arrastando"] = None, False
        acabou = len(sopa_cumpridos(escopo["testadas"])) == len(SOPA_CRITERIOS)
        sopa_foco("sopa_continuar" if acabou else "sopa_peca_" + next(p[0] for p in SOPA_PECAS if p[0] not in escopo["testadas"]))
        renpy.restart_interaction()

    def sopa_pega_arrastando():
        """Botão do mouse apertado sobre um papel: ele já vai junto, sem precisar soltar antes."""
        escopo = renpy.get_screen("sopa_quebrar").scope
        if escopo["sobre"] and escopo["sobre"] not in escopo["testadas"]:
            escopo["na_mao"], escopo["arrastando"] = escopo["sobre"], True
            renpy.restart_interaction()

    def sopa_cumpridos(testadas):
        return {sopa_peca(p)[5] for p in testadas}

    def sopa_segue_mouse(st, at, texto, tam):
        x, y = renpy.get_mouse_pos()
        etiqueta = Fixed(Solid("#fff6cf"), Text(texto, size=tam, color="#26343c", align=(0.5, 0.5)), xysize=(290, 64))
        return Transform(etiqueta, pos=(x + 14, y + 10)), 0

    # Lugares à mesa: sem Joice e com ela. Guto apoia os braços no tampo; os outros ficam atrás do móvel.
    SOPA_LUGARES = (
        {"guto": (912, 1646, 1.0), "rafa": (1150, 1120, 0.62), "lia": (1490, 1060, 0.63)},
        {"guto": (860, 1646, 1.0), "rafa": (1090, 1110, 0.60), "lia": (1318, 1052, 0.61), "joice": (1600, 1250, 0.76)},
    )

    def sopa_lugar(quem):
        return planos_pessoa(*SOPA_LUGARES[bool(store.sopa_joice_aqui)][quem])

    def sopa_mesa(guto, lia=None, joice=None, rafa=False):
        """Corta para a mesa. A transição é corte_g1: as mesmas pessoas mudam de pose."""
        trio_tela()
        g2_some()
        g3_plano("favor_cozinha_mesa_g3")
        if rafa:
            renpy.show("npc_roommate neutral", at_list=[sopa_lugar("rafa")])
        sopa_mesa_pose(guto, lia, joice)

    def sopa_mesa_pose(guto=None, lia=None, joice=None):
        """Troca só as poses pedidas. A de Joice é ignorada quando ela não veio."""
        if lia:
            renpy.show("favor_lia " + lia, at_list=[sopa_lugar("lia")], zorder=1)
        if joice and store.sopa_joice_aqui:
            renpy.show("joice " + joice, at_list=[sopa_lugar("joice")], zorder=2)
        if guto:
            renpy.show("favor_guto " + guto, at_list=[sopa_lugar("guto")], zorder=NO_MEIO_ZORDER)

    def sopa_fundo(nome):
        """Troca só o fundo: o da cozinha volta como o chamador deixou."""
        renpy.hide("bg")
        renpy.show(nome, behind=list(renpy.get_showing_tags("master")))

# Uma linha da planilha. "dentro" diz se a soma a alcança, com palavra e com cor.
screen sopa_linha(nome, valor, t, fundo="#fffdf6", alerta=False, dentro=None):
    frame:
        background Solid("#f6d9d3" if alerta else fundo)
        padding (12, 5)
        xfill True
        hbox:
            text nome style "trio_texto" size t min_width 230
            text (valor or "—") style "trio_texto" size t bold alerta
            if dentro is not None:
                text (_("  na soma") if dentro else _("  fora da soma")) style "trio_nota" size (t - 5) yalign 0.5

screen planilha_sopa(estado, lado="esquerda"):
    zorder -1
    $ t = 31 if texto_maior_ativo() else 25
    use trio_folha(_("Leia antes") if estado in SOPA_REGRAS else _("Sopa de quinta"), lado, 540, "#8a4b1f" if estado != "nova" else "#3f6f62"):
        if estado in SOPA_REGRAS:
            text SOPA_REGRAS[estado] style "trio_texto" size (t + 2) xmaximum 490
        else:
            $ _valores, _total, _cada, _ate, _recado = SOPA_PLANILHA[estado]
            vbox:
                spacing 4
                for _i, _nome in enumerate(SOPA_CONTAS):
                    use sopa_linha(_nome, _valores[_i], t, alerta=(not _valores[_i] or len(_valores[_i]) > 3 or (_ate == 3 and _i == 3)),
                                   dentro=(_i < 3 if _ate == 3 else None))
                if _ate == 5:
                    use sopa_linha(_("(linha vazia)"), "", t - 3, "#efe7d3")
                use sopa_linha(_("Total"), _total, t, "#e6dcc8")
                use sopa_linha(_("Cada um (8)"), _cada, t, "#e6dcc8", alerta=(estado == "por_cima"))
                if _recado:
                    null height 4
                    text _recado style "trio_nota" size t xmaximum 490

# Quem joga tenta quebrar a planilha. Tem a tag e os parâmetros de favor_folha para os pilotos dos
# testes responderem por ela. Devolve True quando a planilha reclamou dos três jeitos; sair antes
# devolve False e a conversa conta o resto.
screen sopa_quebrar(titulo, cartoes=(), opcoes=(), origem=""):
    tag favor_folha
    modal True
    zorder 145
    default na_mao = None
    default arrastando = False
    default sobre = None
    default ultima = None
    default testadas = frozenset()
    default ajuda = False
    $ t = 32 if texto_maior_ativo() else 26
    $ cumpridos = sopa_cumpridos(testadas)
    $ acabou = len(cumpridos) == len(SOPA_CRITERIOS)
    $ gas_mudou = "gas" in testadas
    key "game_menu" action (SetScreenVariable("na_mao", None) if na_mao else Return(False))
    key "mousedown_1" action Function(sopa_pega_arrastando)
    add Solid("#000000c0")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xysize (1760, 1000)
        padding (36, 26)
        vbox:
            spacing 14
            text titulo style "nb_titulo" size 40
            text _("Descubra se a planilha reclama quando alguém erra. Pegue um papel e solte na célula do pão.") style "nb_texto" size t
            hbox:
                spacing 32
                # A planilha, com a célula do pão no meio.
                frame:
                    style "trio_papel"
                    xysize (820, 600)
                    vbox:
                        spacing 7
                        use sopa_linha(_("Mercado"), "260", t + 2)
                        use sopa_linha(_("Feira"), "80", t + 2)
                        hbox:
                            spacing 10
                            text _("Pão") style "trio_texto" size (t + 2) min_width 230 yalign 0.5 xoffset 12
                            button:
                                id "sopa_celula"
                                background Solid("#ffe9a8" if na_mao else "#ffffff")
                                hover_background Solid("#d9a441")
                                insensitive_background Solid("#ffffff")
                                padding (14, 10)
                                xysize (520, 74)
                                sensitive na_mao is not None
                                default_focus na_mao is not None
                                alt (__("Célula do pão. Soltar aqui: ") + __(sopa_peca(na_mao)[1]) if na_mao else _("Célula do pão"))
                                action Function(sopa_solta)
                                text ((__("Soltar aqui: ") + __(sopa_peca(na_mao)[1])) if na_mao else ("80" if gas_mudou else "60")):
                                    style "trio_texto"
                                    size (t + 2)
                                    yalign 0.5
                        use sopa_linha(_("Gás"), "" if gas_mudou else "80", t + 2, alerta=gas_mudou)
                        use sopa_linha(_("Total"), "420" if gas_mudou else "480", t + 2, "#e6dcc8")
                        use sopa_linha(_("Somadas"), _("3 de 4 · falta: gás") if gas_mudou else _("4 de 4"), t + 2, "#e6dcc8", alerta=gas_mudou)
                        if ultima:
                            $ _peca = sopa_peca(ultima)
                            frame:
                                background Solid("#b8322a" if ultima != "gas" else "#8a4b1f")
                                padding (16, 8)
                                xfill True
                                text _peca[2] style "trio_titulo" size t
                            $ _nome_comenta, _fala = sopa_comentario(_peca)
                            text ("{b}" + __(_nome_comenta) + ":{/b} " + __(_fala)) style "trio_texto" size t
                vbox:
                    spacing 14
                    xsize 820
                    text _("Os papéis de Lia") style "nb_secao" size t
                    grid 2 2:
                        spacing 14
                        for _pid, _escrito, _r, _q, _c, _k in SOPA_PECAS:
                            button:
                                id ("sopa_peca_" + _pid)
                                background Solid("#fff6cf")
                                hover_background Solid("#d9a441")
                                selected_background Solid("#ffe08a")
                                insensitive_background Solid("#6c6a5e")
                                padding (16, 14)
                                xysize (400, 78)
                                sensitive _pid not in testadas
                                selected na_mao == _pid
                                default_focus (not na_mao and not acabou)
                                hovered SetScreenVariable("sobre", _pid)
                                unhovered SetScreenVariable("sobre", None)
                                alt (__(_escrito) + (__(". Na sua mão.") if na_mao == _pid else __(". Já testado.") if _pid in testadas else __(". Pegar.")))
                                action Function(sopa_pega, _pid)
                                text ((__("na mão: ") if na_mao == _pid else __("testado: ") if _pid in testadas else "") + __(_escrito)):
                                    style "trio_texto"
                                    size t
                                    align (0.5, 0.5)
                                    color ("#e8e2cf" if _pid in testadas else "#26343c")
                    null height 4
                    text _("A planilha está pronta quando:") style "nb_secao" size t
                    for _cid, _texto in SOPA_CRITERIOS:
                        text ((__("[[feito] ") if _cid in cumpridos else __("[[falta] ")) + __(_texto)):
                            style "nb_texto"
                            size t
                            color ("#9fd8a6" if _cid in cumpridos else "#ffffff")
                    if ajuda and not acabou:
                        $ _falta = next(c for c in SOPA_CRITERIOS if c[0] not in cumpridos)
                        $ _dica = next(p for p in SOPA_PECAS if p[5] == _falta[0])
                        text (__("Dica: experimente ") + "‘" + __(_dica[1]) + "’.") style "nb_dica" size t
            if acabou:
                hbox:
                    spacing 24
                    text _("Ela reclamou dos três jeitos!") style "nb_titulo" size 40 yalign 0.5
                    textbutton _("Continuar a conversa"):
                        id "sopa_continuar"
                        style "pal_acao_primaria"
                        text_size t
                        default_focus True
                        action Return(True)
            else:
                hbox:
                    spacing 24
                    textbutton _("Deixar que Guto termine · Esc"):
                        id "sopa_sair"
                        style "nb_botao"
                        text_size t
                        action Return(False)
                    textbutton _("Pedir uma dica"):
                        id "sopa_ajuda"
                        style "nb_botao"
                        text_size t
                        action SetScreenVariable("ajuda", True)
    if na_mao and arrastando:
        add DynamicDisplayable(sopa_segue_mouse, sopa_peca(na_mao)[1], t)


label favor_historia_conta_sopa(etapa="preparar"):
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    call favor_historia_conta_sopa_cena(etapa) from _favor_historia_conta_sopa_cena
    $ fh_cena_ok = _return
    $ trio_fecha(fh_cena_antes)
    return fh_cena_ok

label favor_historia_conta_sopa_cena(etapa="preparar"):
    $ set_available("all")
    $ renpy.dynamic(sopa_joice_aqui=False)
    if etapa == "preparar":
        call favor_conta_sopa_procurar from _favor_conta_sopa_procurar
    elif etapa == "retorno":
        call favor_conta_sopa_conferir from _favor_conta_sopa_conferir
    else:
        call favor_conta_sopa_regras from _favor_conta_sopa_regras
    return _return


label favor_conta_sopa_procurar:
    $ trio_objeto("panela_secando.webp", 216, 630, 96)
    show favor_guto neutral at g1_pe(1330, 0.80)
    with corte_de_plano
    $ cam25_foco(0.22, 0.46, z=1.12, t=0, desfoque=0.0)
    "{i}[NOME_NPC_ROOMMATE], seu colega de república, contou a [NOME_FAVOR_GUTO] que você entende de sistema. Foi o bastante: veio o recado para você passar na cozinha.{/i}"
    "{i}Uma panela enorme seca de cabeça para baixo. [NOME_FAVOR_GUTO] encara o notebook como quem espera um pedido de desculpas.{/i}"
    $ cam25_foco(0.68, 0.26, z=1.10, t=2.4)
    menu (tipo="conversa"):
        favor_guto "[player_name]! Que bom que você veio. Me responde uma coisa. Uma planilha pode não gostar de uma pessoa?"
        "Não. Mas ela pode obedecer a uma conta errada sem reclamar.":
            $ favor_escolher("conta_sopa", "planilha", "obedece")
            favor_guto "Sem reclamar. É bem o estilo dela. Fica me olhando com aquela cara de quadradinho."
        "Depende. O que você fez para ela?":
            $ favor_escolher("conta_sopa", "planilha", "culpa")
            show favor_guto reacao at g1_pe(1330, 0.80)
            favor_guto "Nada! Eu até escolhi uma cor bonita para o cabeçalho. É ingratidão."
        "A do meu estágio com certeza não gosta de mim.":
            $ favor_escolher("conta_sopa", "planilha", "estagio")
            favor_guto "Então a gente já se entende. Senta, que a minha é pior."
    call convivencia_trocar_contato("favor_guto") from _favor_conta_sopa_contato
    show favor_guto explicando at g1_pe(1330, 0.80)
    favor_guto "Toda quinta tem sopa aqui. Oito pessoas. Eu compro, cozinho e no fim do mês divido. Todo mundo paga certinho."
    show favor_guto neutral at g1_pe(1330, 0.80)
    favor_guto "E todo mês falta dinheiro. Na minha conta. Só na minha."
    "{i}Você pergunta há quanto tempo.{/i}"
    show favor_guto reacao at g1_pe(1330, 0.80)
    favor_guto "Três meses. No primeiro, achei que eu tinha exagerado no queijo. No segundo, cortei o queijo. No terceiro, comecei a desconfiar dela."
    show favor_guto neutral at g1_pe(1330, 0.80)
    favor_guto "Você tem uns quarenta e cinco minutos para olhar isso comigo? Se não der, eu completo de novo. Já peguei prática."
    call favor_historia_convite("conta_sopa") from _favor_conta_sopa_convite
    if not _return:
        favor_guto "Tranquilo. A planilha não vai a lugar nenhum. O meu dinheiro é que vai."
        return False

    # Corta para a mesa. A cadeira da esquerda fica vazia: é o lugar da planilha.
    $ sopa_mesa("mesa_thinking")
    with corte_g1
    $ trio_tela("planilha_sopa", "erro")
    $ cam25_foco(0.62, 0.34, z=1.06, t=2.6)
    favor_guto "Olha. Mercado, feira, pão e gás. Ela soma tudo, divide por oito e manda cobrar 50."
    $ sopa_mesa_pose("mesa")
    favor_guto "Fui eu que fiz. Tem até uma panelinha no cabeçalho. Achei que quem faz panelinha não erra conta."
    menu (tipo="conversa"):
        favor_guto "Quem entende disso aqui é você. Por onde a gente começa?"
        "Escolher um mês e fazer a conta no papel, para comparar":
            $ favor_escolher("conta_sopa", "comeco", "papel")
            $ sopa_mesa_pose("mesa_positive")
            favor_guto "No papel. Com o computador ligado do lado. Ela vai ficar ofendida."
        "Escrever o valor certo por cima do resultado":
            $ favor_escolher("conta_sopa", "comeco", "por_cima")
            $ trio_tela("planilha_sopa", "por_cima")
            "{i}Pelo extrato, ele acha que o certo seria 60. Você digita o número no lugar da fórmula, e a tela fica bonita. Guto abre a aba do mês que vem: 50 de novo.{/i}"
            $ sopa_mesa_pose("mesa_thinking")
            favor_guto "Consertei um mês. Se a cenoura subir amanhã, o 60 continua ali, com a maior cara de certo."
            $ trio_tela("planilha_sopa", "erro")
            "{i}Vocês desfazem. Antes de mudar a conta, falta saber onde ela erra. Dá para descobrir fazendo um mês no papel.{/i}"
        "Apagar tudo e montar uma planilha nova":
            $ favor_escolher("conta_sopa", "comeco", "nova")
            $ trio_tela("planilha_sopa", "nova")
            "{i}Vinte minutos depois, a planilha nova tem cores melhores. No fim da coluna, o resultado: 50.{/i}"
            $ sopa_mesa_pose("mesa")
            favor_guto "Ficou mais bonita e erra igual. Eu copiei a fórmula da antiga. Ninguém tinha me dito que ela era suspeita."
            $ trio_tela("planilha_sopa", "erro")
            "{i}Vocês fecham a nova sem salvar. Para saber onde a conta erra, é preciso um resultado em que dê para confiar. Papel serve.{/i}"

    $ sopa_mesa_pose("mesa_thinking")
    favor_guto "Então eu dito. Mercado, 260. Feira, 80. Pão, 60. Gás, 80. Dá 480."
    $ trio_tela("planilha_sopa", "papel")
    "{i}Você divide por oito no canto do papel: 60. A planilha continua dizendo 50.{/i}"
    $ trio_tela("planilha_sopa", "formula")
    $ cam25_foco(0.40, 0.36, z=1.10, t=2.0)
    "{i}Dez reais por pessoa. Você clica no total e lê a fórmula em voz alta: ela soma da primeira à terceira linha. O gás está na quarta.{/i}"
    $ sopa_mesa_pose("mesa_positive")
    $ cam25_foco(0.55, 0.34, z=1.10, t=1.6)
    favor_guto "O gás! Eu criei essa linha depois, quando o botijão acabou no meio da sopa de ervilha. Pus embaixo, para não bagunçar."
    $ sopa_mesa_pose("mesa")
    favor_guto "Então ela nunca somou. Você achou em dez minutos, e eu levei três meses. Ela não piscou, não ficou vermelha. Só me deixou pagar."
    "{i}Você conta que esse é o tipo de erro mais difícil de achar: a conta termina e parece certa. Ele só aparece quando alguém compara com um resultado que já conhece.{/i}"
    $ sopa_mesa_pose("mesa_thinking")
    $ cam25_foco(0.50, 0.32, z=1.12, t=2.0)
    menu (tipo="conversa"):
        favor_guto "Pode perguntar, [player_name]. Eu sei que vem pergunta."
        "Então quem completava a diferença?":
            $ favor_escolher("conta_sopa", "pergunta", "quem")
            favor_guto "Uma pessoa. De camiseta listrada, geralmente."
        "Por que você não contou para ninguém?":
            $ favor_escolher("conta_sopa", "pergunta", "motivo")
            favor_guto "Porque aí virava assunto. E o assunto ia ser eu."
    call favor_conta_sopa_chamar from _favor_conta_sopa_chamar

    $ trio_cg("favor_conta_sopa_joice" if sopa_joice_aqui else "favor_conta_sopa")
    favor_guto "A planilha cobrava 50, e era 60. Eu completei. Setenta a mais por mês. São 210."
    if sopa_joice_aqui:
        joice "E quem come a sua sopa não sabe."
    else:
        favor_lia "E alguém que come essa sopa foi avisado?"
    favor_guto "Não. Eu que convido todo mundo. Achei que era o preço de convidar."
    favor_guto "Lá em casa era assim. Minha avó punha mais um prato e dizia que dava. Descobri depois que, quando dava, era ela que comia menos."
    if sopa_joice_aqui:
        menu (tipo="conversa"):
            joice "E você, [player_name]? Já pagou alguma coisa por todo mundo e ficou sem falar nada?"
            "Já. E ainda disse que não tinha sido nada.":
                $ favor_escolher("conta_sopa", "pagou", "sim")
                joice "Somos três, então. Está fundado o clube do ‘não foi nada’."
                favor_lia "Me deixem fora. Hoje eu aviso."
                favor_guto "Eu levo a sopa. Dividida por três. No papel."
            "Não. Eu cobro no mesmo dia, com figurinha.":
                $ favor_escolher("conta_sopa", "pagou", "cobro")
                favor_guto "Com figurinha! Você é um exemplo para esta cozinha. Me manda a figurinha."
            "Prefiro responder longe da panela.":
                $ favor_escolher("conta_sopa", "pagou", "depois")
                joice "Resposta aceita. A panela também não precisa saber de tudo."
    else:
        menu (tipo="conversa"):
            favor_lia "E você, [player_name]? Já pagou por todo mundo e não contou pra ninguém?"
            "Já. E ainda disse que não tinha sido nada.":
                $ favor_escolher("conta_sopa", "pagou", "sim")
                favor_lia "Três no clube do ‘deixa que eu faço’, então. Eu estou tentando sair."
                favor_guto "Eu levo a sopa. Dividida por três. No papel."
            "Não. Eu cobro no mesmo dia, com figurinha.":
                $ favor_escolher("conta_sopa", "pagou", "cobro")
                favor_guto "Com figurinha! Você é um exemplo para esta cozinha. Me manda a figurinha."
            "Prefiro responder longe da panela.":
                $ favor_escolher("conta_sopa", "pagou", "depois")
                favor_lia "Justo. Pergunta na cozinha não é intimação."
    favor_guto "Minha avó fazia essa conta, e eu copiei a fórmula dela também. Outra que ninguém tinha conferido."
    $ cg_retirar(animar=False)
    $ sopa_mesa("mesa", "mesa_conta_neutral", "mesa_conta_neutral")
    with corte_g1
    $ cam25_foco(0.50, 0.32, z=1.14, t=2.4)
    if sopa_joice_aqui:
        "{i}[NOME_FAVOR_LIA] passa a folha para [NOME_JOICE] conferir a soma e deixa o lápis do seu lado.{/i}"

    menu (tipo="conversa"):
        favor_guto "Contei tudo e não pedi desculpa nenhuma vez. E para os sete, [player_name], como é que eu conto?"
        "Do mesmo jeito. Eles precisam saber, com o número.":
            $ favor_escolher("conta_sopa", "acerto", "grupo")
            favor_guto "Trinta reais de cada um. Escrito assim parece pequeno. Sozinho comigo parecia enorme."
        "Por mensagem. Se quiser, eu escrevo com você.":
            $ favor_escolher("conta_sopa", "acerto", "mensagem")
            favor_guto "Escreve comigo. Se eu escrever sozinho, sai um pedido de desculpas e no fim eu ofereço sobremesa."
    $ trio_tela("planilha_sopa", "certa")
    $ cam25_foco(0.55, 0.34, z=1.06, t=2.0)
    "{i}Você mostra onde a soma termina, e ele puxa a fórmula até pegar a coluna inteira. O total muda para 60 e bate com o papel.{/i}"
    $ sopa_mesa_pose("mesa_positive", "mesa_conta_positive", "mesa_conta_positive")
    favor_guto "Vou deixar uma linha vazia dentro da soma. É a linha do que eu ainda vou esquecer."
    if sopa_joice_aqui:
        joice "Eu não estou nos oito, então não devo nada. Mas o pão de quinta eu trago, e vem fresco."
        favor_lia "Eu também fico fora. Quinta é meu dia sem panela."
    else:
        favor_lia "Eu fico fora dos oito. Quinta é meu dia sem panela. O pão eu trago, e quem corta é você, Guto."
    $ cam25_sai(1.6)
    favor_guto "Vou guardar o papel. É a primeira conta desta casa que alguém conferiu comigo. Obrigado, de verdade."
    call convivencia_trocar_contato("favor_lia") from _favor_conta_sopa_contato_lia
    $ favor_retornar("conta_sopa", "preparar")
    return True


# Guto pede alguém de fora dos oito: Lia está ali do lado, e quem joga ajuda a pedir.
label favor_conta_sopa_chamar:
    $ trio_tela()
    $ sopa_mesa_pose("mesa")
    favor_guto "Agora eu preciso contar isso para os sete. E eu começo a pedir desculpa antes de chegar no número."
    menu (tipo="conversa"):
        favor_guto "Queria treinar com alguém que não me deve nada e não tenha dó. A Lia divide o fogão comigo e foge da quinta. [player_name], como eu peço?"
        "Promete que ela não vai precisar cozinhar.":
            $ favor_escolher("conta_sopa", "chamou", "sem_panela")
            favor_guto "Sem panela. É a melhor notícia que ela pode receber."
        "Pede a verdade, sem enrolar.":
            $ favor_escolher("conta_sopa", "chamou", "verdade")
            favor_guto "Sem enrolar. Se eu enrolo, ela pergunta quem foi avisado."
        "Chama. Mas quem conta é você.":
            $ favor_escolher("conta_sopa", "chamou", "voce_conta")
            favor_guto "Combinado. Se eu começar a falar de queijo, me cutuca."
    show favor_lia neutral at sopa_lugar("rafa")
    with g2_entra
    $ cam25_foco(0.60, 0.32, z=1.08, t=2.0)
    favor_lia "Se for pra cozinhar, não fui avisada. Se for pra ouvir, tem pão no armário."
    "{i}[NOME_FAVOR_LIA] fecha o armário, põe o pão na mesa, pega a folha da conta e puxa a cadeira do seu lado.{/i}"
    hide favor_lia
    with g2_entra
    $ sopa_mesa("mesa", "mesa_conta_neutral")
    with corte_g1
    $ cam25_foco(0.62, 0.32, z=1.06, t=2.2)
    if chat_pessoa_conhecida("favor_lia"):
        # O que quem joga fez no jantar dela.
        if favor_historia_valor("jantar", "tarefa") == "lavar":
            favor_lia "Oi, [player_name]. Pode ficar aí, hoje não tem louça para você. Guto, quem foi que não avisaram desta vez?"
        elif favor_historia_valor("jantar", "tarefa") == "mesa":
            favor_lia "Oi, [player_name]. Hoje você não precisa pôr a mesa. Guto, quem foi que não avisaram desta vez?"
        else:
            favor_lia "Oi, [player_name]. Guto, quem foi que não avisaram desta vez?"
        favor_guto "Já chego nessa parte. É ela que eu quero ensaiar."
    else:
        menu (tipo="conversa"):
            favor_lia "Oi. Lia, divido o fogão com ele. [player_name], é coisa de ouvir ou de fazer?"
            "De ouvir. O Guto tem uma conta para contar.":
                $ favor_escolher("conta_sopa", "apresentou", "ouvir")
                favor_guto "Ouvir e não me deixar pedir desculpa. É só isso."
            "De fazer conta. A faca fica na gaveta.":
                $ favor_escolher("conta_sopa", "apresentou", "conta")
                favor_guto "A conta já está feita. Falta eu conseguir contar."
    if joice_conhece():
        call favor_conta_sopa_chamar_joice from _favor_conta_sopa_chamar_joice
    if sopa_joice_aqui:
        $ sopa_mesa_pose(None, None, "mesa_conta_positive")
        joice "Eu já cortei doze mangas por um molde errado. Ficaram lindas. Nenhuma entrava em braço."
    $ sopa_mesa_pose(None, "mesa_conta_positive")
    favor_lia "Eu já briguei com a cozinha inteira por um pote sem nome. Era meu. Pode falar."
    if sopa_joice_aqui:
        "{i}[NOME_JOICE] lê a conta até o fim e devolve a folha para [NOME_FAVOR_LIA].{/i}"
    return

# Joice vem quando o recado diz o que é. Sem saber, ela segue o dia dela, e ninguém perde nada.
label favor_conta_sopa_chamar_joice:
    menu (tipo="conversa"):
        favor_guto "Cabe mais uma pessoa de fora, se você confiar em alguém."
        "Escrever para Joice: ‘Corre aqui na cozinha, é urgente’":
            $ favor_escolher("conta_sopa", "convite_joice", "vago")
            call mensagem_recebida_entrada("joice") from _favor_conta_sopa_mensagem_vago
            show joice portrait at retrato_remoto
            joice "(mensagem) O que houve?? Alguém se machucou?"
            "{i}Você responde que não, que é a conta da sopa.{/i}"
            joice "(mensagem) Que susto! Tô entrando na aula agora. Depois vc me conta"
            hide joice
            favor_lia "Urgente é incêndio. Seguimos nós três."
            return
        "Escrever para Joice que Guto quer ensaiar uma conversa difícil e precisa de alguém sincero":
            $ favor_escolher("conta_sopa", "convite_joice", "claro")
        "Ficar só vocês três":
            $ favor_escolher("conta_sopa", "convite_joice", "nenhum")
            favor_guto "Três está bom. Menos gente para me ver gaguejar."
            return
    call mensagem_recebida_entrada("joice") from _favor_conta_sopa_mensagem
    show joice portrait at retrato_remoto
    joice "(mensagem) Sincera eu sei ser. Tô na padaria aqui da rua. Levo pão?"
    hide joice
    favor_guto "Diz que sim. Pão é sempre sim."
    favor_lia "O do armário é de ontem. Eu aceito a troca."
    $ sopa_chega_joice("preparar")
    $ sopa_mesa("mesa", "mesa_conta_neutral", "mesa_conta_neutral")
    with corte_g1
    $ cam25_foco(0.62, 0.32, z=1.06, t=2.2)
    "{i}Dez minutos depois, [NOME_JOICE] deixa um saco de pão na pia. [NOME_FAVOR_LIA] passa a folha da conta para ela e abre espaço na mesa.{/i}"
    if guto_conhece_joice():
        joice "Oi, [player_name]. Oi, Guto. Quem é que eu tenho que não poupar?"
        favor_guto "Eu. Senta. É uma história curta e cara."
    else:
        menu (tipo="conversa"):
            joice "Oi, [player_name]. Vim direto. Quem é que eu tenho que não poupar?"
            "Joice, este é o Guto. Ele faz a sopa de quinta.":
                favor_guto "Prazer. Eu faço a sopa e, pelo visto, também pago."
            "Guto, esta é a Joice. Pode contar.":
                favor_guto "Prazer, Joice. Senta. É uma história curta e cara."
    $ guto_joice_apresentados = True
    call sopa_apresenta_lia from _favor_conta_sopa_apresenta_lia
    return

# Lia e Joice se apresentam uma vez só, na sopa ou no cartaz.
label sopa_apresenta_lia:
    if not lia_joice_apresentadas:
        favor_lia "Eu sou a Lia. Divido o fogão com ele."
        joice "Prazer, Lia. E ele divide?"
        favor_lia "O fogão, sim. A tampa da panela grande ainda está em negociação."
        $ lia_joice_apresentadas = True
    return


# Na entrada da república, antes da cozinha: outra vez, quem joga diz o que vai acontecer lá.
label favor_conta_sopa_caminho:
    $ sopa_fundo("bg favor_republica_porta" + ("_noite" if time_period() == "noite" else ""))
    show joice campus_neutral at planos_pessoa(1130, 1240, 0.78)
    with corte_de_plano
    $ cam25_foco(0.58, 0.30, z=1.06, t=2.4)
    "{i}Na entrada da república, você dá de cara com [NOME_JOICE]. Ela vem da padaria e ainda tem uma hora antes da aula.{/i}"
    # Ela lembra de como foi chamada na primeira visita.
    if favor_historia_valor("conta_sopa", "convite_joice") == "vago":
        joice "[player_name]! Da outra vez era urgente, e era a conta de uma sopa. Passei a aula pensando nisso."
    elif sopa_com_joice("preparar"):
        joice "[player_name]! Da outra vez você me chamou para ouvir uma conta, e eu saí de lá refazendo as minhas."
    else:
        joice "Oi, [player_name]! Pão quentinho, sente só."
    menu (tipo="conversa"):
        joice "Que cara é essa? Você vai para uma festa ou para uma prova?"
        "Nem queira saber. É um problema enorme.":
            $ favor_escolher("conta_sopa", "encontro_joice", "vago")
            joice "Então eu não quero saber. Mentira, quero, mas me conta depois, com o problema menor."
        "O Guto me chamou por causa da planilha da sopa. Quer vir? Quem olha de fora ajuda.":
            $ favor_escolher("conta_sopa", "encontro_joice", "claro")
            show joice campus_laugh at planos_pessoa(1130, 1240, 0.78)
            joice "Olhar de fora e dar palpite? Vamos. O pão eu já tenho."
            $ sopa_chega_joice("retorno")
        "Vou ali na cozinha e já volto. Boa aula!":
            $ favor_escolher("conta_sopa", "encontro_joice", "nenhum")
            joice "Boa cozinha! Se sobrar sopa, eu passo na volta."
    $ cam25_sai(0)
    hide joice
    with g2_entra
    $ sopa_fundo(" ".join(("bg",) + (fh_cena_antes["bg"] or ("favor_republica_cozinha",))))
    return


label favor_conta_sopa_conferir:
    if joice_conhece():
        call favor_conta_sopa_caminho from _favor_conta_sopa_caminho
    show favor_guto explicando at g1_pe(620, 0.80)
    show npc_roommate neutral at g1_pe(1120, 0.57)
    with corte_de_plano
    $ cam25_foco(0.38, 0.28, z=1.08, t=2.6)
    favor_guto "[player_name], entra. Eu te chamei porque ela aprontou de novo, e você já conhece o histórico."
    favor_guto "A parte boa: todo mundo pagou os trinta. O Rafa pagou com uma figurinha chorando, mas pagou."
    # A resposta de quem joga sobre já ter pagado por todo mundo.
    if favor_historia_valor("conta_sopa", "pagou") == "cobro":
        favor_guto "E eu cobrei com a sua figurinha, [player_name]. Funcionou melhor que o meu texto."
    elif favor_historia_valor("conta_sopa", "pagou") == "sim":
        favor_guto "Lembrei de você na hora de mandar, [player_name]. Eu já tinha escrito ‘não foi nada’. Apaguei."
    elif favor_historia_valor("conta_sopa", "pagou") == "depois":
        favor_guto "E você ficou de me responder uma coisa longe da panela, [player_name]. Sem pressa. Eu não esqueci."
    show favor_guto reacao at g1_pe(620, 0.80)
    $ cam25_foco(0.52, 0.28, z=1.06, t=2.2)
    favor_guto "Aí eu liberei a planilha para cada um lançar o que comprou. Moderno. Durou quatro dias."

    # Rafa fica de pé, atrás das cadeiras, com cara de inocente.
    $ sopa_mesa("mesa_thinking", "mesa_conta_neutral", "mesa_conta_neutral", rafa=True)
    with corte_g1
    if sopa_joice_aqui:
        "{i}[NOME_JOICE] veio com você e põe o pão na mesa. [NOME_FAVOR_LIA] já está lá e entrega a ela a conta do papel.{/i}"
        if not guto_conhece_joice():
            joice "Oi! Eu sou a Joice. Me falaram que aqui até a sopa tem planilha."
            favor_guto "Prazer, Joice. Entra. É a primeira vez que alguém vem por causa dela."
            $ guto_joice_apresentados = True
        call sopa_apresenta_lia from _favor_conta_sopa_apresenta_lia_retorno
        if sopa_com_joice("preparar"):
            favor_lia "A mesma mesa da outra vez. [player_name], o seu lugar é aqui, na frente da planilha."
    else:
        "{i}[NOME_FAVOR_LIA] já está na cozinha. Ela põe o pão na mesa e puxa uma cadeira.{/i}"
        if sopa_com_joice("preparar"):
            favor_lia "Sem a Joice, o pão é o do armário. Senta aqui, [player_name]. Você corta."
    $ trio_tela("planilha_sopa", "texto")
    $ cam25_foco(0.52, 0.34, z=1.05, t=2.4)
    favor_guto "O total deu 52,50. Eu fiz no papel antes, como você me ensinou. É 60. Percebi sem ajuda, pode anotar."
    $ cam25_foco(0.34, 0.36, z=1.10, t=2.0, desfoque=0.0)
    "{i}As quatro linhas estão dentro da soma. No pão, em vez de um número, está escrito: 60 reais.{/i}"
    $ cam25_foco(0.64, 0.28, z=1.12, t=1.8)
    npc_roommate "O que tem de errado? Está em português."
    $ sopa_mesa_pose("mesa")
    favor_guto "Para você, é um valor. Para ela, é um bilhete. Ela leu, achou simpático e não somou."
    npc_roommate "[player_name], me defende. Ela não podia ter avisado?"
    favor_guto "Podia. Ela tem esse defeito."
    menu (tipo="conversa"):
        favor_guto "O que você mudaria aqui, para isso não depender do humor de quem digita?"
        "Aceitar só número na coluna e mostrar quantas contas entraram na soma":
            $ favor_escolher("conta_sopa", "trava", "validar")
            $ trio_tela("planilha_sopa", "trava")
            $ sopa_mesa_pose("mesa_positive")
            favor_guto "Ela recusa na hora e ainda conta quantas somou. Virou uma planilha com personalidade."
        "Pedir no grupo que todo mundo digite com cuidado":
            $ favor_escolher("conta_sopa", "trava", "aviso")
            $ trio_tela("planilha_sopa", "celular")
            "{i}O aviso vai para o grupo. Rafa responde com um polegar e, para testar, lança o pão pelo celular: 60,00 (já paguei).{/i}"
            npc_roommate "Eu digitei com muito cuidado."
            favor_guto "O pior é que digitou mesmo."
            $ trio_tela("planilha_sopa", "trava")
            "{i}Cuidado ajuda, mas não impede. Vocês combinam que a coluna só aceita número e que a planilha mostra quantas contas somou.{/i}"
        "Deixar só o Guto mexer na planilha":
            $ favor_escolher("conta_sopa", "trava", "so_guto")
            favor_guto "Funciona. Eu não escrevo reais."
            if sopa_joice_aqui:
                joice "E na semana em que você esquecer uma conta, quem vai perceber?"
            else:
                favor_lia "E na semana em que você esquecer uma conta, quem fica sabendo?"
            $ sopa_mesa_pose("mesa_thinking")
            favor_guto "Ninguém. Eu completo do bolso e não conto. Já vi essa temporada."
            $ trio_tela("planilha_sopa", "trava")
            "{i}O erro sairia da coluna e voltaria para ele. Vocês reabrem a planilha, mas a coluna passa a aceitar só número e a mostrar quantas contas somou.{/i}"
    $ sopa_mesa_pose(None, "mesa_conta_positive", "mesa_conta_positive")
    $ cam25_foco(0.76, 0.32, z=1.12, t=1.8)
    favor_lia "Agora alguém que não fez precisa tentar quebrar. Anotei o que o povo digita. Topa? A mão é a sua."
    if sopa_joice_aqui:
        menu (tipo="conversa"):
            joice "Quebrar de propósito, com autorização? Quero ver. Você testa com jeito ou com raiva?"
            "Com jeito. Primeiro o erro mais bobo.":
                $ favor_escolher("conta_sopa", "testa", "jeito")
                joice "É o pior tipo. Quando a pessoa percebe, já está sem planilha."
            "Com raiva. Se é para cair, que caia agora.":
                $ favor_escolher("conta_sopa", "testa", "raiva")
                favor_guto "Vai com calma, ela acabou de ser consertada. Eu ainda estou apegado."
    else:
        menu (tipo="conversa"):
            favor_lia "Me diz antes: você testa com jeito ou com raiva?"
            "Com jeito. Primeiro o erro mais bobo.":
                $ favor_escolher("conta_sopa", "testa", "jeito")
                favor_lia "O pior tipo. Quando a pessoa vê, não sobrou planilha."
            "Com raiva. Se é para cair, que caia agora.":
                $ favor_escolher("conta_sopa", "testa", "raiva")
                favor_guto "Vai com calma, ela acabou de ser consertada. Eu ainda estou apegado."
    window hide
    $ rw_audio_direct("climax")
    call screen sopa_quebrar(_("Quebrar a planilha"), opcoes=[(True, _("Testar os três jeitos"), "")])
    window auto
    $ favor_escolher("conta_sopa", "quebrou", bool(_return))
    $ trio_tela("planilha_sopa", "falta")
    if not _return:
        "{i}Você passa o teclado para Guto. Ele digita ‘sessenta’. Recusado. ‘60 reais’. Recusado. ‘Caro’. Recusado. Então apaga a linha do gás.{/i}"
        "{i}O total aparece com um aviso: 4 contas esperadas, 3 somadas. Falta: gás.{/i}"
    $ sopa_mesa_pose("mesa_positive", "mesa_conta_positive", "mesa_conta_positive")
    $ cam25_foco(0.56, 0.32, z=1.10, t=1.6)
    favor_guto "Ela reclamou! Olha, ficou vermelha! Que orgulho."
    $ trio_tela("planilha_sopa", "trava")
    "{i}Antes de fechar, você pede para refazer aquele primeiro mês do papel. Se a mudança estragou alguma coisa que já funcionava, é ali que aparece. Dá 60.{/i}"
    $ sopa_mesa_pose("mesa_thinking", "mesa_conta_neutral", "mesa_conta_neutral")
    favor_guto "Então a conta do papel não era só para achar o erro. Serve toda vez que alguém mexer."
    $ rw_audio_direct("calma")
    $ sopa_mesa_pose("mesa_positive")
    $ cam25_foco(0.50, 0.30, z=1.14, t=2.2)
    favor_guto "Vou pôr na geladeira. Ao lado do ímã do dentista, que também só serve quando dói."
    $ trio_tela()
    menu (tipo="conversa"):
        favor_guto "Falta o mais importante. Quinta tem lugar para você. Qual sopa eu faço?"
        "Ervilha. Com o botijão cheio, desta vez.":
            $ favor_escolher("conta_sopa", "sopa", "ervilha")
            favor_guto "Ervilha. Vou comprar o gás antes da ervilha. Aprendi a ordem."
        "Abóbora com gengibre.":
            $ favor_escolher("conta_sopa", "sopa", "abobora")
            npc_roommate "Gengibre em sopa? Eu voto contra."
            favor_guto "Você paga com figurinha, Rafa. Abóbora com gengibre."
        "A do queijo que você cortou.":
            $ favor_escolher("conta_sopa", "sopa", "queijo")
            favor_guto "O queijo! Ele era inocente esse tempo todo. Quinta ele volta, com pedido de desculpas."
    $ favor_retornar("conta_sopa", "retorno")
    $ favor_concluir("conta_sopa", "conta_conferida")
    call favor_historia_presente("conta_sopa", "guto_conta_lapis", _("Guto entrega uma cópia da conta feita a lápis, com o 60 sublinhado duas vezes. No canto há uma mancha de sopa. Atrás, escreveu: prova de que não era o queijo.")) from _favor_conta_sopa_presente
    call favor_historia_acesso("conta_sopa", _("Ele quer escrever a regra de quem falta e pergunta se você passaria na cozinha outro dia. A conta já fecha sem isso.")) from _favor_conta_sopa_acesso
    $ cam25_sai(1.2)
    return True


label favor_conta_sopa_regras:
    # De pé, no meio da arrumação: a panela seca outra vez, Guto perto da pia e Lia no armário. Joice só
    # aparece se já esteve numa das visitas.
    if sopa_com_joice():
        $ sopa_chega_joice("continuidade")
    $ trio_objeto("panela_secando.webp", 216, 630, 96)
    show favor_guto alternativo_neutral at g1_pe(1270, 0.62)
    show favor_lia alternativo_neutral at g1_pe(1640, 0.58)
    if sopa_joice_aqui:
        show joice campus_neutral at g1_pe(870, 0.74)
    with corte_de_plano
    $ cam25_foco(0.62, 0.26, z=1.08, t=2.6)
    if sopa_joice_aqui:
        "{i}Você e [NOME_JOICE] sobem com as tigelas que faltava devolver. [NOME_FAVOR_LIA] está no armário e faz lugar para elas.{/i}"
    else:
        "{i}Você sobe com as tigelas que faltava devolver. [NOME_FAVOR_LIA] está no armário e faz lugar para elas.{/i}"
    # A sopa que quem joga pediu na segunda visita.
    if favor_historia_valor("conta_sopa", "sopa") == "ervilha":
        favor_guto "[player_name], você disse que me ajudava com a regra de quem falta. Chegou na hora. A sua ervilha acabou antes do gás. A discussão, não."
    elif favor_historia_valor("conta_sopa", "sopa") == "abobora":
        favor_guto "[player_name], você disse que me ajudava com a regra de quem falta. Chegou na hora. A sua abóbora acabou, e o Rafa repetiu. A discussão, não."
    elif favor_historia_valor("conta_sopa", "sopa") == "queijo":
        favor_guto "[player_name], você disse que me ajudava com a regra de quem falta. Chegou na hora. A sua sopa acabou, e o queijo foi primeiro. A discussão, não."
    else:
        favor_guto "[player_name], você disse que me ajudava com a regra de quem falta. Chegou na hora. A sopa acabou, e a discussão, não."
    favor_guto "Caso novo. Duas pessoas não vêm este mês. Uma avisou no domingo. A outra avisou na quinta, com a sopa no prato."
    show favor_guto alternativo_explicando at g1_pe(1270, 0.62)
    favor_guto "Combinamos entre todos: quem avisa até terça não paga aquele mês. Agora falta escrever, antes que cada um lembre de um jeito."
    menu (tipo="conversa"):
        favor_guto "O que você poria na aba ‘Leia antes’? Se eu escrever sozinho, vira carta."
        "A regra numa frase, com um exemplo de conta":
            $ favor_escolher("conta_sopa", "regra", "exemplo")
            $ trio_tela("planilha_sopa", "exemplo")
            $ cam25_foco(0.52, 0.26, z=1.06, t=1.8)
            favor_guto "Avisou até terça, não paga. Total de 480 com seis pessoas, 80 cada. Pronto. Do jeito que você falou, minha avó entenderia."
        "A fórmula explicada, célula por célula":
            $ favor_escolher("conta_sopa", "regra", "formula")
            $ trio_tela("planilha_sopa", "formula_regra")
            if sopa_joice_aqui:
                show joice campus_thinking at g1_pe(870, 0.74)
                $ cam25_foco(0.44, 0.24, z=1.08, t=1.8)
                joice "Li tudo. Agora sei usar o sinal de igual e continuo sem saber quem paga."
            else:
                show favor_lia alternativo_reacao at g1_pe(1640, 0.58)
                $ cam25_foco(0.74, 0.24, z=1.08, t=1.8)
                favor_lia "Li tudo. Aprendi o sinal de igual. Quem paga continua em segredo."
            $ trio_tela("planilha_sopa", "exemplo")
            "{i}Vocês trocam a explicação por uma frase com a regra e um exemplo: total de 480 com seis pessoas, 80 cada.{/i}"
        "‘Em caso de dúvida, falar com o Guto’":
            $ favor_escolher("conta_sopa", "regra", "perguntar")
            $ trio_tela("planilha_sopa", "perguntar")
            show favor_guto alternativo_reacao at g1_pe(1270, 0.62)
            $ cam25_foco(0.56, 0.26, z=1.08, t=1.8)
            favor_guto "Meu telefone tocou onze vezes no jantar de um prato só. Eu atendi todas. Queimei o alho."
            $ trio_tela("planilha_sopa", "exemplo")
            "{i}Vocês trocam o recado por uma frase com a regra e um exemplo: total de 480 com seis pessoas, 80 cada.{/i}"
    show favor_lia alternativo_explicando at g1_pe(1640, 0.58)
    favor_lia "Se está escrito, ninguém me pergunta. Gostei, [player_name]."
    $ trio_tela()
    show favor_guto alternativo_neutral at g1_pe(1270, 0.62)
    show favor_lia alternativo_neutral at g1_pe(1640, 0.58)
    if sopa_joice_aqui:
        show joice campus_neutral at g1_pe(870, 0.74)
    $ cam25_foco(0.60, 0.26, z=1.06, t=1.8)
    menu (tipo="conversa"):
        favor_guto "No seu estágio isso tem nome?"
        "Tem. Critério de aceitação: a regra, com um exemplo que dá para conferir.":
            $ favor_escolher("conta_sopa", "nome", "direto")
            favor_guto "Saiu inteiro, sem gaguejar. Dá para ver que você fala isso todo dia."
        "Tem um nome comprido. Mas é isso mesmo: combinar antes como saber se está certo.":
            $ favor_escolher("conta_sopa", "nome", "explicado")
            favor_guto "Fala o nome comprido. Eu gosto de impressionar o Rafa."
            "{i}Você diz: critério de aceitação.{/i}"
    show favor_guto alternativo_explicando at g1_pe(1270, 0.62)
    favor_guto "Critério de aceitação. Vou usar quando alguém disser que lavou a panela."
    show favor_guto alternativo_neutral at g1_pe(1270, 0.62)
    $ cam25_foco(0.68, 0.24, z=1.16, t=2.8, desfoque=4.0)
    favor_guto "Fiz uma coisa ontem. Liguei para a minha avó e perguntei se ela jantou. Não se deu. Se ela jantou."
    favor_guto "Ela riu e disse que sim. Aí eu perguntei o quê. Ela demorou para responder."
    $ cam25_foco(0.52 if sopa_joice_aqui else 0.72, 0.26, z=1.08, t=2.4)
    if sopa_joice_aqui:
        menu (tipo="conversa"):
            joice "E você? Tem alguém para quem está devendo uma ligação dessas?"
            "Tenho. Acho que ligo hoje.":
                $ favor_escolher("conta_sopa", "ligacao", "hoje")
                favor_guto "Pergunta o que a pessoa comeu. É na segunda pergunta que ela conta."
            "Liguei ontem. Falamos uma hora sobre nada.":
                $ favor_escolher("conta_sopa", "ligacao", "ontem")
                joice "Uma hora sobre nada é ótimo. Quando é sobre alguma coisa, dura cinco minutos."
            "Mandei uma figurinha. Conta?":
                $ favor_escolher("conta_sopa", "ligacao", "figurinha")
                favor_guto "Conta como entrada. O prato principal é a ligação."
    else:
        menu (tipo="conversa"):
            favor_lia "E você? Tem alguém esperando uma ligação dessas?"
            "Tenho. Acho que ligo hoje.":
                $ favor_escolher("conta_sopa", "ligacao", "hoje")
                favor_guto "Pergunta o que a pessoa comeu. É na segunda pergunta que ela conta."
            "Liguei ontem. Falamos uma hora sobre nada.":
                $ favor_escolher("conta_sopa", "ligacao", "ontem")
                favor_lia "Uma hora sobre nada é bom sinal. Com assunto marcado, dura cinco minutos."
            "Mandei uma figurinha. Conta?":
                $ favor_escolher("conta_sopa", "ligacao", "figurinha")
                favor_guto "Conta como entrada. O prato principal é a ligação."
    $ cam25_sai(2.4)
    favor_guto "Domingo eu vou lá. Levo a sopa pronta e conto os pratos antes. E quinta, [player_name], eu conto o seu."
    $ favor_retornar("conta_sopa", "continuidade")
    return True
