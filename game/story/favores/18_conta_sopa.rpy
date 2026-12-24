# "A conta que não fecha": Guto, a planilha da sopa de quinta e, no meio, Joice, que quem joga chama.
# O corpo está em favor_historia_conta_sopa_cena; este envelope limpa a cena em qualquer
# saída. As decisões ficam nas escolhas do favor e nunca entram na avaliação do estágio.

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
    SOPA_PECAS = (
        ("sessenta", _("sessenta"), _("Recusado: aqui só entra número."), "joice", _("Por extenso, nada. Ela é exigente."), "palavra"),
        ("reais", _("60 reais"), _("Recusado: só o número, sem a palavra."), "guto", _("Essa é a do Rafa. Agora ela não engole."), "misturado"),
        ("caro", _("caro"), _("Recusado: aqui só entra número."), "guto", _("É verdade. Só não é um valor."), "palavra"),
        ("gas", _("nota do gás: 80"), _("Aceito: 80 é número. Mas a contagem avisou: 4 contas esperadas, 3 somadas. Falta: gás."), "joice",
         _("A célula você enganou. A contagem, não."), "contagem"),
    )
    SOPA_CRITERIOS = (
        ("palavra", _("Recusa uma palavra no lugar do valor")),
        ("misturado", _("Recusa número com palavra junto")),
        ("contagem", _("Avisa quando uma conta fica de fora")),
    )

    def sopa_peca(pid):
        return next((p for p in SOPA_PECAS if p[0] == pid), None)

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

    SOPA_GUTO, SOPA_JOICE = (912, 1646, 1.0), (1540, 1240, 0.80)

    def sopa_mesa(guto, joice=None, rafa=False):
        """Corta para a mesa. A transição é corte_g1: as mesmas pessoas mudam de pose."""
        trio_tela()
        g2_some()
        g3_plano("favor_cozinha_mesa_g3")
        if rafa:
            renpy.show("npc_roommate neutral", at_list=[planos_pessoa(1150, 1120, 0.62)])
        sopa_mesa_pose(guto, joice)

    def sopa_mesa_pose(guto=None, joice=None):
        # Quem está sentado apoia os braços no tampo: fica na frente do móvel.
        if joice:
            renpy.show("joice " + joice, at_list=[planos_pessoa(*SOPA_JOICE)])
        if guto:
            renpy.show("favor_guto " + guto, at_list=[planos_pessoa(*SOPA_GUTO)], zorder=NO_MEIO_ZORDER)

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
                            text ("{b}" + __(NOME_JOICE if _peca[3] == "joice" else NOME_FAVOR_GUTO) + ":{/b} " + __(_peca[4])) style "trio_texto" size t
                vbox:
                    spacing 14
                    xsize 820
                    text _("Os papéis de Joice") style "nb_secao" size t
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
    $ sopa_mesa_pose("mesa", None)
    favor_guto "Fui eu que fiz. Tem até uma panelinha no cabeçalho. Achei que quem faz panelinha não erra conta."
    menu (tipo="conversa"):
        favor_guto "Quem entende disso aqui é você. Por onde a gente começa?"
        "Escolher um mês e fazer a conta no papel, para comparar":
            $ favor_escolher("conta_sopa", "comeco", "papel")
            $ sopa_mesa_pose("mesa_positive", None)
            favor_guto "No papel. Com o computador ligado do lado. Ela vai ficar ofendida."
        "Escrever o valor certo por cima do resultado":
            $ favor_escolher("conta_sopa", "comeco", "por_cima")
            $ trio_tela("planilha_sopa", "por_cima")
            "{i}Pelo extrato, ele acha que o certo seria 60. Você digita o número no lugar da fórmula, e a tela fica bonita. Guto abre a aba do mês que vem: 50 de novo.{/i}"
            $ sopa_mesa_pose("mesa_thinking", None)
            favor_guto "Consertei um mês. Se a cenoura subir amanhã, o 60 continua ali, com a maior cara de certo."
            $ trio_tela("planilha_sopa", "erro")
            "{i}Vocês desfazem. Antes de mudar a conta, falta saber onde ela erra. Dá para descobrir fazendo um mês no papel.{/i}"
        "Apagar tudo e montar uma planilha nova":
            $ favor_escolher("conta_sopa", "comeco", "nova")
            $ trio_tela("planilha_sopa", "nova")
            "{i}Vinte minutos depois, a planilha nova tem cores melhores. No fim da coluna, o resultado: 50.{/i}"
            $ sopa_mesa_pose("mesa", None)
            favor_guto "Ficou mais bonita e erra igual. Eu copiei a fórmula da antiga. Ninguém tinha me dito que ela era suspeita."
            $ trio_tela("planilha_sopa", "erro")
            "{i}Vocês fecham a nova sem salvar. Para saber onde a conta erra, é preciso um resultado em que dê para confiar. Papel serve.{/i}"

    $ sopa_mesa_pose("mesa_thinking", None)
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

    $ trio_cg("favor_conta_sopa")
    favor_guto "A planilha cobrava 50, e era 60. Eu completei. Setenta a mais por mês. São 210."
    joice "E quem come a sua sopa não sabe."
    favor_guto "Não. Eu que convido todo mundo. Achei que era o preço de convidar."
    favor_guto "Lá em casa era assim. Minha avó punha mais um prato e dizia que dava. Descobri depois que, quando dava, era ela que comia menos."
    menu (tipo="conversa"):
        joice "E você, [player_name]? Já pagou alguma coisa por todo mundo e ficou sem falar nada?"
        "Já. E ainda disse que não tinha sido nada.":
            $ favor_escolher("conta_sopa", "pagou", "sim")
            joice "Somos três, então. Está fundado o clube do ‘não foi nada’."
            favor_guto "Eu levo a sopa. Dividida por três. No papel."
        "Não. Eu cobro no mesmo dia, com figurinha.":
            $ favor_escolher("conta_sopa", "pagou", "cobro")
            favor_guto "Com figurinha! Você é um exemplo para esta cozinha. Me manda a figurinha."
        "Prefiro responder longe da panela.":
            $ favor_escolher("conta_sopa", "pagou", "depois")
            joice "Resposta aceita. A panela também não precisa saber de tudo."
    favor_guto "Minha avó fazia essa conta, e eu copiei a fórmula dela também. Outra que ninguém tinha conferido."
    $ cg_retirar(animar=False)
    $ sopa_mesa("mesa", "mesa_conta_neutral")
    with corte_g1
    $ cam25_foco(0.50, 0.32, z=1.14, t=2.4)

    menu (tipo="conversa"):
        favor_guto "E agora? Se fosse você, contava para eles?"
        "Contava. Os sete precisam saber, com o número.":
            $ favor_escolher("conta_sopa", "acerto", "grupo")
            favor_guto "Trinta reais de cada um. Escrito assim parece pequeno. Sozinho comigo parecia enorme."
        "Contava. Se quiser, eu escrevo a mensagem com você.":
            $ favor_escolher("conta_sopa", "acerto", "mensagem")
            favor_guto "Escreve comigo. Se eu escrever sozinho, sai um pedido de desculpas e no fim eu ofereço sobremesa."
    $ trio_tela("planilha_sopa", "certa")
    $ cam25_foco(0.55, 0.34, z=1.06, t=2.0)
    "{i}Você mostra onde a soma termina, e ele puxa a fórmula até pegar a coluna inteira. O total muda para 60 e bate com o papel.{/i}"
    $ sopa_mesa_pose("mesa_positive", "mesa_conta_positive")
    favor_guto "Vou deixar uma linha vazia dentro da soma. É a linha do que eu ainda vou esquecer."
    joice "Eu não estou nos oito, então não devo nada. Mas o pão de quinta eu trago, e vem fresco."
    $ cam25_sai(1.6)
    favor_guto "Vou guardar o papel. É a primeira conta desta casa que alguém conferiu comigo. Obrigado, de verdade."
    $ favor_retornar("conta_sopa", "preparar")
    return True


# Guto pede alguém de fora, e quem joga chama Joice. Se os dois já se conhecem do cartaz, não há
# apresentação.
label favor_conta_sopa_chamar:
    $ trio_tela()
    $ sopa_mesa_pose("mesa")
    favor_guto "Agora eu preciso contar isso para os sete. E eu começo a pedir desculpa antes de chegar no número."
    menu (tipo="conversa"):
        favor_guto "Queria treinar com alguém que não me deve nada e não tenha dó. Quem você chamaria?"
        "Joice. Ela já cortou doze mangas por um molde errado.":
            $ favor_escolher("conta_sopa", "chamou", "mangas")
            favor_guto "Doze? Então ela não vai rir de mim. Chama."
        "Joice. Ela fala a verdade e não faz cena.":
            $ favor_escolher("conta_sopa", "chamou", "verdade")
            favor_guto "Sem cena. Eu já faço a minha parte."
        "Joice. Mas quem conta é você.":
            $ favor_escolher("conta_sopa", "chamou", "voce_conta")
            favor_guto "Combinado. Se eu começar a falar de queijo, me cutuca."
    call mensagem_recebida_entrada("joice") from _favor_conta_sopa_mensagem
    show joice portrait at retrato_remoto
    joice "(mensagem) Tô na padaria aqui da rua. Levo pão?"
    hide joice
    favor_guto "Diz que sim. Pão é sempre sim."
    $ sopa_mesa("mesa", "mesa_conta_neutral")
    with corte_g1
    $ cam25_foco(0.62, 0.32, z=1.06, t=2.2)
    "{i}Dez minutos depois, [NOME_JOICE] deixa um saco de pão na pia, pega a folha da conta e puxa a cadeira do seu lado.{/i}"
    if guto_conhece_joice():
        joice "Oi, [player_name]. Oi, Guto. Quem é que eu tenho que não poupar?"
        favor_guto "Eu. Senta. É uma história curta e cara."
    else:
        menu (tipo="conversa"):
            joice "Oi, [player_name]. Vim direto. Quem é que eu tenho que não poupar?"
            "Joice, este é o Guto. Ele faz a sopa de quinta.":
                $ favor_escolher("conta_sopa", "apresentou", "guto")
                favor_guto "Prazer. Eu faço a sopa e, pelo visto, também pago."
            "Guto, esta é a Joice. Pode contar.":
                $ favor_escolher("conta_sopa", "apresentou", "joice")
                favor_guto "Prazer, Joice. Senta. É uma história curta e cara."
    $ guto_joice_apresentados = True
    $ sopa_mesa_pose(None, "mesa_conta_positive")
    joice "Eu já cortei doze mangas por um molde errado. Ficaram lindas. Nenhuma entrava em braço. Pode falar."
    return


label favor_conta_sopa_conferir:
    show favor_guto explicando at g1_pe(620, 0.80)
    show npc_roommate neutral at g1_pe(1120, 0.57)
    with corte_de_plano
    $ cam25_foco(0.38, 0.28, z=1.08, t=2.6)
    favor_guto "[player_name], entra. Eu te chamei porque ela aprontou de novo, e você já conhece o histórico."
    favor_guto "A parte boa: todo mundo pagou os trinta. O Rafa pagou com uma figurinha chorando, mas pagou."
    show favor_guto reacao at g1_pe(620, 0.80)
    $ cam25_foco(0.52, 0.28, z=1.06, t=2.2)
    favor_guto "Aí eu liberei a planilha para cada um lançar o que comprou. Moderno. Durou quatro dias."

    # Rafa fica de pé, atrás das cadeiras, com cara de inocente.
    $ sopa_mesa("mesa_thinking", "mesa_conta_neutral", rafa=True)
    with corte_g1
    "{i}[NOME_JOICE] veio com você. Ela põe o pão fresco na mesa e puxa uma cadeira.{/i}"
    $ trio_tela("planilha_sopa", "texto")
    $ cam25_foco(0.52, 0.34, z=1.05, t=2.4)
    favor_guto "O total deu 52,50. Eu fiz no papel antes, como você me ensinou. É 60. Percebi sem ajuda, pode anotar."
    $ cam25_foco(0.34, 0.36, z=1.10, t=2.0, desfoque=0.0)
    "{i}As quatro linhas estão dentro da soma. No pão, em vez de um número, está escrito: 60 reais.{/i}"
    $ cam25_foco(0.64, 0.28, z=1.12, t=1.8)
    npc_roommate "O que tem de errado? Está em português."
    $ sopa_mesa_pose("mesa", None)
    favor_guto "Para você, é um valor. Para ela, é um bilhete. Ela leu, achou simpático e não somou."
    npc_roommate "[player_name], me defende. Ela não podia ter avisado?"
    favor_guto "Podia. Ela tem esse defeito."
    menu (tipo="conversa"):
        favor_guto "O que você mudaria aqui, para isso não depender do humor de quem digita?"
        "Aceitar só número na coluna e mostrar quantas contas entraram na soma":
            $ favor_escolher("conta_sopa", "trava", "validar")
            $ trio_tela("planilha_sopa", "trava")
            $ sopa_mesa_pose("mesa_positive", None)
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
            $ sopa_mesa_pose(None, "mesa_conta_neutral")
            joice "E na semana em que você esquecer uma conta, quem vai perceber?"
            $ sopa_mesa_pose("mesa_thinking", None)
            favor_guto "Ninguém. Eu completo do bolso e não conto. Já vi essa temporada."
            $ trio_tela("planilha_sopa", "trava")
            "{i}O erro sairia da coluna e voltaria para ele. Vocês reabrem a planilha, mas a coluna passa a aceitar só número e a mostrar quantas contas somou.{/i}"
    $ sopa_mesa_pose(None, "mesa_conta_positive")
    $ cam25_foco(0.76, 0.32, z=1.12, t=1.8)
    joice "Agora alguém precisa tentar quebrar, e é melhor que não seja quem fez. Eu escrevi uns papéis com o que o povo digita. A mão é a sua."
    menu (tipo="conversa"):
        joice "Antes, uma curiosidade. Quando você testa uma coisa, vai com jeito ou vai com raiva?"
        "Com jeito. Primeiro o erro mais bobo.":
            $ favor_escolher("conta_sopa", "testa", "jeito")
            joice "É o pior tipo. Quando a pessoa percebe, já está sem planilha."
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
    $ sopa_mesa_pose("mesa_positive", "mesa_conta_positive")
    $ cam25_foco(0.56, 0.32, z=1.10, t=1.6)
    favor_guto "Ela reclamou! Olha, ficou vermelha! Que orgulho."
    $ trio_tela("planilha_sopa", "trava")
    "{i}Antes de fechar, você pede para refazer aquele primeiro mês do papel. Se a mudança estragou alguma coisa que já funcionava, é ali que aparece. Dá 60.{/i}"
    $ sopa_mesa_pose("mesa_thinking", "mesa_conta_neutral")
    favor_guto "Então a conta do papel não era só para achar o erro. Serve toda vez que alguém mexer."
    $ rw_audio_direct("calma")
    $ sopa_mesa_pose("mesa_positive", None)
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
    # De pé, no meio da arrumação: a panela seca outra vez, e Guto perto da pia.
    $ trio_objeto("panela_secando.webp", 216, 630, 96)
    show favor_guto alternativo_neutral at g1_pe(1360, 0.62)
    show joice campus_neutral at g1_pe(890, 0.74)
    with corte_de_plano
    $ cam25_foco(0.62, 0.26, z=1.08, t=2.6)
    "{i}Você e [NOME_JOICE] sobem com as tigelas que faltava devolver.{/i}"
    favor_guto "[player_name], você disse que me ajudava com a regra de quem falta. Chegou na hora. A sopa acabou, e a discussão, não."
    favor_guto "Caso novo. Duas pessoas não vêm este mês. Uma avisou no domingo. A outra avisou na quinta, com a sopa no prato."
    show favor_guto alternativo_explicando at g1_pe(1360, 0.62)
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
            show joice campus_thinking at g1_pe(890, 0.74)
            $ cam25_foco(0.44, 0.24, z=1.08, t=1.8)
            joice "Li tudo. Agora sei usar o sinal de igual e continuo sem saber quem paga."
            $ trio_tela("planilha_sopa", "exemplo")
            "{i}Vocês trocam a explicação por uma frase com a regra e um exemplo: total de 480 com seis pessoas, 80 cada.{/i}"
        "‘Em caso de dúvida, falar com o Guto’":
            $ favor_escolher("conta_sopa", "regra", "perguntar")
            $ trio_tela("planilha_sopa", "perguntar")
            show favor_guto alternativo_reacao at g1_pe(1360, 0.62)
            $ cam25_foco(0.56, 0.26, z=1.08, t=1.8)
            favor_guto "Meu telefone tocou onze vezes no jantar de um prato só. Eu atendi todas. Queimei o alho."
            $ trio_tela("planilha_sopa", "exemplo")
            "{i}Vocês trocam o recado por uma frase com a regra e um exemplo: total de 480 com seis pessoas, 80 cada.{/i}"
    $ trio_tela()
    show favor_guto alternativo_neutral at g1_pe(1360, 0.62)
    show joice campus_neutral at g1_pe(890, 0.74)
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
    show favor_guto alternativo_explicando at g1_pe(1360, 0.62)
    favor_guto "Critério de aceitação. Vou usar quando alguém disser que lavou a panela."
    show favor_guto alternativo_neutral at g1_pe(1360, 0.62)
    $ cam25_foco(0.68, 0.24, z=1.16, t=2.8, desfoque=4.0)
    favor_guto "Fiz uma coisa ontem. Liguei para a minha avó e perguntei se ela jantou. Não se deu. Se ela jantou."
    favor_guto "Ela riu e disse que sim. Aí eu perguntei o quê. Ela demorou para responder."
    show joice campus_neutral at g1_pe(890, 0.74)
    $ cam25_foco(0.52, 0.26, z=1.08, t=2.4)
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
    $ cam25_sai(2.4)
    favor_guto "Domingo eu vou lá. Levo a sopa pronta e conto os pratos antes. E quinta, [player_name], eu conto o seu."
    $ favor_retornar("conta_sopa", "continuidade")
    return True
