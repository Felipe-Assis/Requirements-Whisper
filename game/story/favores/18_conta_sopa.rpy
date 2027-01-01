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
        "exemplo": _("Avisou até terça, não paga aquele mês.\n\nExemplo: total de 480. Se duas pessoas avisam, as outras seis pagam 80 cada."),
        "formula_regra": _("=SOMA(B2:B6) dá o total. =CONT.NÚM(B2:B6) diz quantas contas entraram. =B7/B9 divide o total pelo número de pessoas da célula B9…"),
        "perguntar": _("Em caso de dúvida, falar com o Guto."),
    }

    # Peças do gesto: (id, o que está escrito, o que a célula responde, quem comenta, comentário, critério).
    # "ajuda" é quem acompanha o teste: Lia ou, se veio, Joice. O comentário tem as duas falas, nesta ordem.
    SOPA_PECAS = (
        ("sessenta", _("sessenta"), _("Recusado: aqui só entra número."), "ajuda",
         (_("Por extenso ela não quer nem saber."), _("Nem por extenso? Que exigente.")), "palavra"),
        ("reais", _("60 reais"), _("Recusado: só o número, sem a palavra."), "guto", _("Essa é a do [NOME_NPC_ROOMMATE]. Agora ela não engole."), "misturado"),
        ("caro", _("caro"), _("Recusado: aqui só entra número."), "guto", _("Caro está mesmo. Mas ela quer saber quanto."), "palavra"),
        ("gas", _("nota do gás: 80"), _("Aceito: 80 é número. Mas a contagem avisou: 4 contas esperadas, 3 somadas. Falta: gás."), "ajuda",
         (_("A célula caiu nessa. Aí a contagem deu falta do gás."), _("A célula caiu direitinho! Quem te pegou foi a contagem.")), "contagem"),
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
        etiqueta = Fixed(Solid("#fff6cf"), Text(texto, font=gui.interface_text_font, size=tam, color="#26343c", align=(0.5, 0.5)), xysize=(290, 64))
        return Transform(etiqueta, pos=(x + 14, y + 10)), 0

    # Lugares à mesa: sem Joice e com ela. Todos ficam atrás do móvel, que esconde a cadeira e a borda da pose.
    SOPA_LUGARES = (
        {"guto": (912, 1636, 1.0), "rafa": (1150, 1120, 0.62), "lia": (1490, 1060, 0.63)},
        {"guto": (860, 1636, 1.0), "rafa": (1090, 1110, 0.60), "lia": (1318, 1052, 0.61), "joice": (1600, 1250, 0.76)},
    )

    def sopa_lugar(quem):
        return planos_pessoa(*SOPA_LUGARES[bool(store.sopa_joice_aqui)][quem])

    def sopa_mesa(guto, lia=None, joice=None, rafa=False):
        """Corta para a mesa. A transição é corte_de_plano: as mesmas pessoas mudam de pose."""
        trio_tela()
        g2_some()
        g3_plano("favor_cozinha_mesa_g3")
        if rafa:
            config.show("npc_roommate neutral", at_list=[sopa_lugar("rafa")])
        sopa_mesa_pose(guto, lia, joice)

    def sopa_mesa_pose(guto=None, lia=None, joice=None):
        """Troca só as poses pedidas. A de Joice é ignorada quando ela não veio."""
        if lia:
            config.show("favor_lia " + lia, at_list=[sopa_lugar("lia")], zorder=1)
        if joice and store.sopa_joice_aqui:
            config.show("joice " + joice, at_list=[sopa_lugar("joice")], zorder=2)
        if guto:
            config.show("favor_guto " + guto, at_list=[sopa_lugar("guto")], zorder=3)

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
        favor_guto "Opa, que bom que você veio! Me responde uma coisa: uma planilha pode não gostar de uma pessoa?"
        "Não. Mas ela faz conta errada sem reclamar.":
            $ favor_escolher("conta_sopa", "planilha", "obedece")
            favor_guto "Sem reclamar! É bem o estilo dela. Fica me olhando com aquela cara de quadradinho."
        "Depende. O que você fez para ela?":
            $ favor_escolher("conta_sopa", "planilha", "culpa")
            show favor_guto reacao at g1_pe(1330, 0.80)
            favor_guto "Nada! Eu até escolhi uma cor bonita pro cabeçalho. Ingrata!"
        "A do meu estágio com certeza não gosta de mim.":
            $ favor_escolher("conta_sopa", "planilha", "estagio")
            favor_guto "Então a gente já se entende! Senta aí, que a minha é pior."
    call convivencia_trocar_contato("favor_guto") from _favor_conta_sopa_contato
    show favor_guto explicando at g1_pe(1330, 0.80)
    favor_guto "Toda quinta tem sopa aqui, pra oito pessoas. Eu compro, cozinho e no fim do mês divido. Todo mundo paga certinho."
    show favor_guto neutral at g1_pe(1330, 0.80)
    favor_guto "E todo mês falta dinheiro. Na minha conta. Só na minha."
    "{i}Você pergunta há quanto tempo.{/i}"
    show favor_guto reacao at g1_pe(1330, 0.80)
    favor_guto "Três meses. No primeiro, achei que eu tinha exagerado no queijo. No segundo, cortei o queijo. No terceiro, comecei a desconfiar dela."
    show favor_guto neutral at g1_pe(1330, 0.80)
    favor_guto "Você tem uns quarenta e cinco minutos pra olhar isso comigo? Se não der, eu completo de novo. Já peguei prática."
    call favor_historia_convite("conta_sopa") from _favor_conta_sopa_convite
    if not _return:
        favor_guto "Tranquilo. A planilha não vai a lugar nenhum. O meu dinheiro é que vai."
        return False

    # Corta para a mesa. A cadeira da esquerda fica vazia: é o lugar da planilha.
    $ sopa_mesa("mesa_thinking")
    with corte_de_plano
    $ trio_tela("planilha_sopa", "erro")
    $ cam25_foco(0.62, 0.34, z=1.06, t=2.6)
    favor_guto "Olha só: mercado, feira, pão e gás. Ela soma tudo, divide por oito e manda cobrar 50."
    $ sopa_mesa_pose("mesa_conta")
    favor_guto "Fui eu que fiz. Tem até uma panelinha no cabeçalho! Achei que quem faz panelinha não erra conta."
    menu (tipo="conversa"):
        favor_guto "Quem entende disso aqui é você. Por onde a gente começa?"
        "Escolher um mês e fazer a conta no papel, para comparar":
            $ favor_escolher("conta_sopa", "comeco", "papel")
            $ sopa_mesa_pose("mesa_positive")
            favor_guto "No papel, com o computador ligado do lado? Ela vai ficar ofendida!"
        "Escrever o valor certo por cima do resultado":
            $ favor_escolher("conta_sopa", "comeco", "por_cima")
            $ trio_tela("planilha_sopa", "por_cima")
            "{i}Pelo extrato, ele acha que o certo seria 60. Você digita o número no lugar da fórmula, e a tela fica bonita. Guto abre a aba do mês que vem: 50 de novo.{/i}"
            $ sopa_mesa_pose("mesa_thinking")
            favor_guto "Consertei um mês só. Se a cenoura subir amanhã, o 60 continua ali, com a maior cara de certo."
            $ trio_tela("planilha_sopa", "erro")
            "{i}Vocês desfazem. Antes de mudar a conta, falta saber onde ela erra. Dá para descobrir fazendo um mês no papel.{/i}"
        "Apagar tudo e montar uma planilha nova":
            $ favor_escolher("conta_sopa", "comeco", "nova")
            $ trio_tela("planilha_sopa", "nova")
            "{i}Vinte minutos depois, a planilha nova tem cores melhores. No fim da coluna, o resultado: 50.{/i}"
            $ sopa_mesa_pose("mesa_conta")
            favor_guto "Ficou mais bonita e erra igualzinho! É que eu copiei a fórmula da antiga. Eu lá ia desconfiar da fórmula?"
            $ trio_tela("planilha_sopa", "erro")
            "{i}Vocês fecham a nova sem salvar. Para saber onde a conta erra, é preciso um resultado em que dê para confiar. Papel serve.{/i}"

    $ sopa_mesa_pose("mesa_thinking")
    favor_guto "Então eu dito: mercado, 260. Feira, 80. Pão, 60. Gás, 80. Dá 480."
    $ trio_tela("planilha_sopa", "papel")
    "{i}Você divide por oito no canto do papel: 60. A planilha continua dizendo 50.{/i}"
    $ trio_tela("planilha_sopa", "formula")
    $ cam25_foco(0.40, 0.36, z=1.10, t=2.0)
    "{i}Dez reais por pessoa. Você clica no total e lê a fórmula em voz alta: ela soma da primeira à terceira linha. O gás está na quarta.{/i}"
    $ sopa_mesa_pose("mesa_positive")
    $ cam25_foco(0.55, 0.34, z=1.10, t=1.6)
    favor_guto "O gás! Eu criei essa linha depois, quando o botijão acabou no meio da sopa de ervilha. Pus embaixo, pra não bagunçar."
    $ sopa_mesa_pose("mesa_conta")
    favor_guto "Então ela nunca somou o gás! Eu fiquei três meses nisso, e ela não piscou, não ficou vermelha, nada. Só me deixou pagar."
    "{i}Você conta que esse é o tipo de erro mais difícil de achar: a conta termina e parece certa. Ele só aparece quando alguém compara com um resultado que já conhece.{/i}"
    $ sopa_mesa_pose("mesa_thinking")
    $ cam25_foco(0.50, 0.32, z=1.12, t=2.0)
    menu (tipo="conversa"):
        favor_guto "Pode perguntar. Eu sei que vem pergunta."
        "Três meses completando do seu bolso?":
            $ favor_escolher("conta_sopa", "pergunta", "quem")
            favor_guto "Do meu, não. De um cara aí, de camiseta listrada."
        "Por que você não contou para ninguém?":
            $ favor_escolher("conta_sopa", "pergunta", "motivo")
            favor_guto "Porque aí virava assunto, né? E o assunto ia ser eu."
    call favor_conta_sopa_chamar from _favor_conta_sopa_chamar

    $ trio_cg("favor_conta_sopa_joice" if sopa_joice_aqui else "favor_conta_sopa")
    favor_guto "Então... Era pra cobrar 60 de cada um, e eu cobrei 50. O resto eu botei. Setenta por mês, três meses... 210."
    if sopa_joice_aqui:
        joice "E o pessoal que come a sua sopa não sabe?"
    else:
        favor_lia "E alguém que come essa sopa foi avisado?"
    favor_guto "Não. Quem convida todo mundo sou eu. Achei que era o preço de convidar."
    favor_guto "Lá em casa era assim. Minha avó punha mais um prato e dizia que dava. Depois eu descobri que, quando dava, era ela que comia menos."
    if sopa_joice_aqui:
        menu (tipo="conversa"):
            joice "E você? Já pagou alguma coisa por todo mundo e ficou sem falar nada?"
            "Já. E ainda disse que não tinha sido nada.":
                $ favor_escolher("conta_sopa", "pagou", "sim")
                joice "Somos três, então! Tá fundado o clube do ‘não foi nada’."
                favor_lia "Me deixa fora dessa. Hoje em dia eu aviso."
                favor_guto "Eu levo a sopa! Dividida por três, no papel."
            "Não. Eu cobro no mesmo dia, com figurinha.":
                $ favor_escolher("conta_sopa", "pagou", "cobro")
                favor_guto "Com figurinha! Eu preciso aprender isso. Me manda essa figurinha!"
            "Prefiro responder longe da panela.":
                $ favor_escolher("conta_sopa", "pagou", "depois")
                joice "Tá bom. A panela também não precisa saber de tudo."
    else:
        menu (tipo="conversa"):
            favor_lia "E você? Já pagou por todo mundo e não contou pra ninguém?"
            "Já. E ainda disse que não tinha sido nada.":
                $ favor_escolher("conta_sopa", "pagou", "sim")
                favor_lia "Três no clube do ‘deixa que eu faço’, então. Eu tô tentando sair."
                favor_guto "Eu levo a sopa! Dividida por três, no papel."
            "Não. Eu cobro no mesmo dia, com figurinha.":
                $ favor_escolher("conta_sopa", "pagou", "cobro")
                favor_guto "Com figurinha! Eu preciso aprender isso. Me manda essa figurinha!"
            "Prefiro responder longe da panela.":
                $ favor_escolher("conta_sopa", "pagou", "depois")
                favor_lia "Justo. Era pergunta, não era intimação."
    favor_guto "Olha aí, eu faço igualzinho à minha avó. Copiei a conta errada dela também."
    $ cg_retirar(animar=False)
    $ sopa_mesa("mesa_conta", "mesa_conta_neutral", "mesa_conta_neutral")
    with corte_de_plano
    $ cam25_foco(0.50, 0.32, z=1.14, t=2.4)
    if sopa_joice_aqui:
        "{i}[NOME_FAVOR_LIA] passa a folha para [NOME_JOICE] conferir a soma e deixa o lápis do seu lado.{/i}"

    menu (tipo="conversa"):
        favor_guto "Contei tudo e não pedi desculpa nenhuma vez! Mas e pros sete, como é que eu conto?"
        "Do jeito que você contou agora. Com o número e tudo.":
            $ favor_escolher("conta_sopa", "acerto", "grupo")
            favor_guto "Trinta reais de cada um. Falando assim, nem parece muito. Na minha cabeça era enorme!"
        "Por mensagem. Se quiser, eu escrevo com você.":
            $ favor_escolher("conta_sopa", "acerto", "mensagem")
            favor_guto "Escreve comigo! Se eu escrever sozinho, sai um pedido de desculpas e no fim eu ofereço sobremesa."
    $ trio_tela("planilha_sopa", "certa")
    $ cam25_foco(0.55, 0.34, z=1.06, t=2.0)
    "{i}Você mostra onde a soma termina. [NOME_FAVOR_GUTO] estende a seleção até a quarta linha, a do gás. O total vira 480 e dá 60 para cada um, igual ao papel.{/i}"
    $ sopa_mesa_pose("mesa_positive", "mesa_conta_positive", "mesa_conta_positive")
    favor_guto "Vou deixar uma linha vazia dentro da soma, pra próxima coisa que eu esquecer."
    if sopa_joice_aqui:
        joice "Eu não sou dos oito, então não devo nada, né? Mas o pão de quinta pode deixar comigo. Fresquinho."
        favor_lia "Eu também tô fora. Quinta é meu dia de não ver panela."
    else:
        favor_lia "Eu continuo fora dos oito, que quinta é meu dia de não ver panela. Mas o pão eu trago, e você corta, Guto."
    $ cam25_sai(1.6)
    favor_guto "Esse papel eu vou guardar. Ninguém nunca tinha sentado pra fazer conta comigo. Obrigado, de verdade."
    call convivencia_trocar_contato("favor_lia") from _favor_conta_sopa_contato_lia
    $ favor_retornar("conta_sopa", "preparar")
    $ rw_app_apresentar("conta_sopa", cel_rota(), cel_semana())
    return True


# Guto pede alguém de fora dos oito: Lia está ali do lado, e quem joga ajuda a pedir.
label favor_conta_sopa_chamar:
    $ trio_tela()
    $ sopa_mesa_pose("mesa_conta")
    favor_guto "Agora eu tenho que contar isso pros sete. E eu me conheço: vou pedir desculpa antes de chegar no número."
    menu (tipo="conversa"):
        favor_guto "Queria treinar antes, com alguém que não me deve nada e não vai ter pena. A Lia divide o fogão comigo, mas foge da quinta. Como é que eu peço?"
        "Promete que ela não vai precisar cozinhar.":
            $ favor_escolher("conta_sopa", "chamou", "sem_panela")
            favor_guto "Sem panela! Aí ela vem correndo."
        "Vai direto, sem enrolar.":
            $ favor_escolher("conta_sopa", "chamou", "verdade")
            favor_guto "Direto, tá bom. Se eu enrolar, ela já pergunta quem foi avisado."
        "Chama. Mas quem conta é você.":
            $ favor_escolher("conta_sopa", "chamou", "voce_conta")
            favor_guto "Combinado. Se eu começar a falar de queijo, me cutuca."
    show favor_lia neutral at sopa_lugar("rafa")
    with dissolve
    $ cam25_foco(0.60, 0.32, z=1.08, t=2.0)
    favor_lia "Se for pra cozinhar, ninguém me avisou. Se for pra ouvir, tem pão no armário."
    "{i}[NOME_FAVOR_LIA] fecha o armário, põe o pão na mesa, pega a folha da conta e puxa a cadeira do seu lado.{/i}"
    hide favor_lia
    with dissolve
    $ sopa_mesa("mesa_conta", "mesa_conta_neutral")
    with corte_de_plano
    $ cam25_foco(0.62, 0.32, z=1.06, t=2.2)
    if chat_pessoa_conhecida("favor_lia"):
        # O que quem joga fez no jantar dela.
        if favor_historia_valor("jantar", "tarefa") == "lavar":
            favor_lia "Oi! Pode ficar aí, hoje não tem louça pra você. Guto, quem foi que ficou sem aviso dessa vez?"
        elif favor_historia_valor("jantar", "tarefa") == "mesa":
            favor_lia "Oi! Hoje você não precisa pôr a mesa. Guto, quem foi que ficou sem aviso dessa vez?"
        else:
            favor_lia "Oi, tudo bem? Guto, quem foi que ficou sem aviso dessa vez?"
        favor_guto "Calma, já chego aí. É bem essa parte que eu quero ensaiar."
    else:
        menu (tipo="conversa"):
            favor_lia "Oi, eu sou a Lia, divido o fogão com ele. Você é [player_name], né? É pra ouvir ou pra fazer?"
            "Para ouvir. O Guto precisa te contar uma coisa.":
                $ favor_escolher("conta_sopa", "apresentou", "ouvir")
                favor_guto "Ouvir e não me deixar pedir desculpa. Só isso!"
            "Para fazer conta. A faca pode ficar na gaveta.":
                $ favor_escolher("conta_sopa", "apresentou", "conta")
                favor_guto "A conta a gente já fez. Agora falta eu criar coragem de contar."
    if joice_conhece():
        call favor_conta_sopa_chamar_joice from _favor_conta_sopa_chamar_joice
    if sopa_joice_aqui:
        $ sopa_mesa_pose(None, None, "mesa_conta_positive")
        joice "Eu já cortei doze mangas por um molde errado. Ficaram lindas! Nenhuma entrava em braço."
    $ sopa_mesa_pose(None, "mesa_conta_positive")
    favor_lia "Eu já briguei com a cozinha inteira por causa de um pote sem nome. Era meu. Pode falar."
    if sopa_joice_aqui:
        "{i}[NOME_JOICE] lê a conta até o fim e devolve a folha para [NOME_FAVOR_LIA].{/i}"
    return

# Joice vem quando o recado diz o que é. Sem saber, ela segue o dia dela, e ninguém perde nada.
label favor_conta_sopa_chamar_joice:
    menu (tipo="conversa"):
        favor_guto "Se tiver mais alguém de fora em quem você confia, pode chamar, que cabe."
        "Escrever para Joice: ‘Corre aqui na cozinha, é urgente’":
            $ favor_escolher("conta_sopa", "convite_joice", "vago")
            $ papo_responder("joice", "joice_conta_sopa:eu", _("Corre aqui na cozinha, é urgente"))
            call mensagem_recebida_entrada("joice") from _favor_conta_sopa_mensagem_vago
            show joice portrait at retrato_remoto
            joice "(mensagem) o que houve?? Alguém se machucou?"
            $ papo_guardar("joice", "joice_conta_sopa:2")
            "{i}Você responde que não, que é a conta da sopa.{/i}"
            $ papo_responder("joice", "joice_conta_sopa:eu2", _("não! É a conta da sopa"))
            joice "(mensagem) que susto! Tô entrando na aula agora. Depois vc me conta"
            $ papo_guardar("joice", "joice_conta_sopa:3")
            hide joice
            favor_lia "Urgente é incêndio. Vamos nós três mesmo."
            return
        "Escrever para Joice que Guto quer ensaiar uma conversa difícil e precisa de alguém sincero":
            $ favor_escolher("conta_sopa", "convite_joice", "claro")
            $ papo_responder("joice", "joice_conta_sopa:eu", _("o Guto quer ensaiar uma conversa difícil e precisa de alguém sincero. Vem ajudar a gente?"))
        "Ficar só vocês três":
            $ favor_escolher("conta_sopa", "convite_joice", "nenhum")
            favor_guto "Nós três, então. Menos gente pra me ver gaguejar."
            return
    call mensagem_recebida_entrada("joice") from _favor_conta_sopa_mensagem
    show joice portrait at retrato_remoto
    joice "(mensagem) sinceridade é cmg mesmo kkk tô na padaria aqui da rua. Levo pão?"
    $ papo_guardar("joice", "joice_conta_sopa:2")
    hide joice
    favor_guto "Diz que sim! Pão é sempre sim."
    favor_lia "O do armário é de ontem. Deixa ela trazer."
    $ sopa_chega_joice("preparar")
    $ sopa_mesa("mesa_conta", "mesa_conta_neutral", "mesa_conta_neutral")
    with corte_de_plano
    $ cam25_foco(0.62, 0.32, z=1.06, t=2.2)
    "{i}Dez minutos depois, [NOME_JOICE] deixa um saco de pão na pia. [NOME_FAVOR_LIA] passa a folha da conta para ela e abre espaço na mesa.{/i}"
    if guto_conhece_joice():
        joice "Oi, oi! Com quem é que eu tenho que ser sincera?"
        favor_guto "Comigo. Senta, que é uma história curta e cara."
    else:
        menu (tipo="conversa"):
            joice "Oi! Vim direto. Com quem é que eu tenho que ser sincera?"
            "Joice, esse é o Guto. Ele faz a sopa de quinta.":
                favor_guto "Prazer! Eu faço a sopa e, pelo visto, também pago."
            "Guto, essa é a Joice. Pode contar.":
                favor_guto "Prazer, Joice! Senta, que é uma história curta e cara."
    $ guto_joice_apresentados = True
    call sopa_apresenta_lia from _favor_conta_sopa_apresenta_lia
    return

# Lia e Joice se apresentam uma vez só, na sopa ou no cartaz.
label sopa_apresenta_lia:
    if not lia_joice_apresentadas:
        favor_lia "Eu sou a Lia, divido o fogão com ele."
        joice "Prazer, Lia! E ele divide?"
        favor_lia "O fogão ele divide. A tampa da panela grande a gente ainda tá negociando."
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
        joice "Ei! Aquele dia você me deu o maior susto, e era a conta da sopa! Passei a aula inteira pensando nisso."
    elif sopa_com_joice("preparar"):
        joice "Ei! Sabe que eu saí daquela conta do Guto e fui refazer as minhas?"
    else:
        joice "Oi! Pão quentinho, sente só!"
    menu (tipo="conversa"):
        joice "Que cara é essa? Você tá indo pra uma festa ou pra uma prova?"
        "Nem queira saber. É um problema enorme.":
            $ favor_escolher("conta_sopa", "encontro_joice", "vago")
            joice "Então não quero saber. Mentira, quero! Mas me conta depois, quando o problema diminuir."
        "O Guto me chamou por causa da planilha da sopa. Quer vir? Quem olha de fora ajuda.":
            $ favor_escolher("conta_sopa", "encontro_joice", "claro")
            show joice campus_laugh at planos_pessoa(1130, 1240, 0.78)
            joice "Olhar de fora e dar palpite? Vamos! O pão eu já tenho."
            $ sopa_joice_aqui = True
        "Vou ali na cozinha e já volto. Boa aula!":
            $ favor_escolher("conta_sopa", "encontro_joice", "nenhum")
            joice "Boa cozinha! Se sobrar sopa, eu passo na volta."
    $ cam25_sai(0)
    hide joice
    with dissolve
    $ sopa_fundo(" ".join(("bg",) + (fh_cena_antes["bg"] or ("favor_republica_cozinha",))))
    return


label favor_conta_sopa_conferir:
    if joice_conhece():
        call favor_conta_sopa_caminho from _favor_conta_sopa_caminho
    show favor_guto explicando at g1_pe(620, 0.80)
    show npc_roommate neutral at g1_pe(1120, 0.57)
    with corte_de_plano
    $ cam25_foco(0.38, 0.28, z=1.08, t=2.6)
    favor_guto "Entra, entra! A planilha aprontou de novo. Te chamei porque você já conhece a peça."
    favor_guto "A parte boa é que todo mundo pagou os trinta! O [NOME_NPC_ROOMMATE] pagou com uma figurinha chorando, mas pagou."
    # A resposta de quem joga sobre já ter pagado por todo mundo.
    if favor_historia_valor("conta_sopa", "pagou") == "cobro":
        favor_guto "E eu cobrei com a sua figurinha! Funcionou melhor que o meu texto."
    elif favor_historia_valor("conta_sopa", "pagou") == "sim":
        favor_guto "Lembrei de você na hora de mandar. Eu já tinha escrito ‘não foi nada’. Apaguei."
    elif favor_historia_valor("conta_sopa", "pagou") == "depois":
        favor_guto "E você ainda não me contou se já pagou por todo mundo. Sem pressa, que aqui tem panela."
    show favor_guto reacao at g1_pe(620, 0.80)
    $ cam25_foco(0.52, 0.28, z=1.06, t=2.2)
    favor_guto "Aí eu liberei a planilha pra cada um lançar o que comprou. Moderno! Durou quatro dias."

    # Rafa fica de pé, atrás das cadeiras, com cara de inocente.
    $ sopa_mesa("mesa_thinking", "mesa_conta_neutral", "mesa_conta_neutral", rafa=True)
    with corte_de_plano
    if sopa_joice_aqui:
        "{i}[NOME_JOICE] veio com você e põe o pão na mesa. [NOME_FAVOR_LIA] já está lá e entrega a ela a conta do papel.{/i}"
        if not guto_conhece_joice():
            joice "Oi! Eu sou a Joice. Me falaram que aqui até a sopa tem planilha."
            favor_guto "Prazer, Joice! Tem, e olha que a sopa dá menos trabalho."
            $ guto_joice_apresentados = True
        call sopa_apresenta_lia from _favor_conta_sopa_apresenta_lia_retorno
        # Só agora ela e o colega de casa se conhecem.
        $ sopa_chega_joice("retorno")
        if sopa_com_joice("preparar"):
            favor_lia "Igual da outra vez, então. Quem entende de planilha senta aqui na frente."
    else:
        "{i}[NOME_FAVOR_LIA] já está na cozinha. Ela põe o pão na mesa e puxa uma cadeira.{/i}"
        if sopa_com_joice("preparar"):
            favor_lia "Hoje não tem Joice, então o pão é o do armário. Senta aqui, que você corta."
    $ trio_tela("planilha_sopa", "texto")
    $ cam25_foco(0.52, 0.34, z=1.05, t=2.4)
    favor_guto "Deu 52,50 pra cada um. Só que eu fiz no papel antes, que nem você me ensinou, e é 60. Percebi sem ajuda, hein!"
    $ cam25_foco(0.34, 0.36, z=1.10, t=2.0, desfoque=0.0)
    "{i}As quatro linhas estão dentro da soma. No pão, em vez de um número, está escrito: 60 reais.{/i}"
    $ cam25_foco(0.64, 0.28, z=1.12, t=1.8)
    npc_roommate "Ué, o que é que tem de errado? Tá em português!"
    $ sopa_mesa_pose("mesa_conta")
    favor_guto "Pra você isso é um valor. Pra ela é um bilhetinho. Ela leu, achou simpático e não somou."
    npc_roommate "Pô, me defende! Ela não podia ter avisado?"
    favor_guto "Podia. Ela tem esse defeito."
    menu (tipo="conversa"):
        favor_guto "E o que você mudaria aqui, pra gente não depender de todo mundo digitar direitinho?"
        "Aceitar só número na coluna e mostrar quantas contas entraram na soma":
            $ favor_escolher("conta_sopa", "trava", "validar")
            $ trio_tela("planilha_sopa", "trava")
            $ sopa_mesa_pose("mesa_positive")
            favor_guto "Olha, agora ela recusa na hora! E ainda conta quantas somou. Ficou cheia de personalidade."
        "Pedir no grupo que todo mundo digite com cuidado":
            $ favor_escolher("conta_sopa", "trava", "aviso")
            $ trio_tela("planilha_sopa", "celular")
            "{i}O aviso vai para o grupo. [NOME_NPC_ROOMMATE] responde com um polegar e, para testar, lança o pão pelo celular: 60,00 (já paguei).{/i}"
            npc_roommate "Eu digitei com muito cuidado."
            favor_guto "O pior é que digitou mesmo."
            $ trio_tela("planilha_sopa", "trava")
            "{i}Cuidado ajuda, mas não impede. Vocês combinam que a coluna só aceita número e que a planilha mostra quantas contas somou.{/i}"
        "Deixar só o Guto mexer na planilha":
            $ favor_escolher("conta_sopa", "trava", "so_guto")
            favor_guto "Funciona. Eu não escrevo reais."
            if sopa_joice_aqui:
                joice "E quando você esquecer uma conta, quem é que vai perceber?"
            else:
                favor_lia "E quando você esquecer uma conta, quem é que vai ser avisado?"
            $ sopa_mesa_pose("mesa_thinking")
            favor_guto "Ninguém. Aí eu completo do bolso e fico quieto. Já vi essa novela."
            $ trio_tela("planilha_sopa", "trava")
            "{i}O erro sairia da coluna e voltaria para ele. Vocês reabrem a planilha, mas a coluna passa a aceitar só número e a mostrar quantas contas somou.{/i}"
    $ sopa_mesa_pose(None, "mesa_conta_positive", "mesa_conta_positive")
    $ cam25_foco(0.76, 0.32, z=1.12, t=1.8)
    favor_lia "Agora quem não fez a planilha tenta quebrar. Eu anotei aqui o que o povo digita. Topa?"
    if sopa_joice_aqui:
        menu (tipo="conversa"):
            joice "Quebrar de propósito e ninguém briga? Quero ver! Você testa com jeito ou com raiva?"
            "Com jeito. Primeiro o erro mais bobo.":
                $ favor_escolher("conta_sopa", "testa", "jeito")
                joice "Ih, esse é o pior tipo. Quando a gente vê, já ficou sem planilha."
            "Com raiva. Se é para cair, que caia agora.":
                $ favor_escolher("conta_sopa", "testa", "raiva")
                favor_guto "Vai com calma, a gente acabou de consertar! Eu me apeguei."
    else:
        menu (tipo="conversa"):
            favor_lia "Me diz antes: você testa com jeito ou com raiva?"
            "Com jeito. Primeiro o erro mais bobo.":
                $ favor_escolher("conta_sopa", "testa", "jeito")
                favor_lia "É o pior tipo. Quando a gente vê, cadê a planilha?"
            "Com raiva. Se é para cair, que caia agora.":
                $ favor_escolher("conta_sopa", "testa", "raiva")
                favor_guto "Vai com calma, a gente acabou de consertar! Eu me apeguei."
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
    favor_guto "Ela reclamou! Olha, ficou vermelha! Que orgulho!"
    $ trio_tela("planilha_sopa", "trava")
    "{i}Antes de fechar, você pede para refazer aquele primeiro mês do papel. Se a mudança estragou alguma coisa que já funcionava, é ali que aparece. Dá 60.{/i}"
    $ sopa_mesa_pose("mesa_thinking", "mesa_conta_neutral", "mesa_conta_neutral")
    favor_guto "Ah, pera, então eu guardo aquele papel? Toda vez que eu mexer na planilha eu faço de novo a conta daquele mês pra comparar?"
    $ rw_audio_direct("calma")
    $ sopa_mesa_pose("mesa_positive")
    $ cam25_foco(0.50, 0.30, z=1.14, t=2.2)
    favor_guto "Vai pra geladeira! Do lado do ímã do dentista, que a gente também só lembra quando dói."
    $ trio_tela()
    menu (tipo="conversa"):
        favor_guto "Agora o mais importante: quinta tem lugar pra você. Qual sopa eu faço?"
        "Ervilha. Com o botijão cheio, desta vez.":
            $ favor_escolher("conta_sopa", "sopa", "ervilha")
            favor_guto "Fechado! Primeiro o gás, depois a ervilha. Essa eu já aprendi."
        "Abóbora com gengibre.":
            $ favor_escolher("conta_sopa", "sopa", "abobora")
            npc_roommate "Gengibre na sopa? Eu voto contra!"
            favor_guto "Você paga com figurinha, [NOME_NPC_ROOMMATE], você não vota. Vai ser abóbora com gengibre!"
        "A do queijo que você cortou.":
            $ favor_escolher("conta_sopa", "sopa", "queijo")
            favor_guto "O queijo! Coitado, era inocente esse tempo todo. Quinta ele volta, e eu ainda peço desculpa."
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
        favor_guto "Chegou na hora! Me ajuda com aquela regra de quem falta? A sua ervilha acabou antes do gás, e o povo ficou discutindo quem paga."
    elif favor_historia_valor("conta_sopa", "sopa") == "abobora":
        favor_guto "Chegou na hora! Me ajuda com aquela regra de quem falta? A sua abóbora acabou, o [NOME_NPC_ROOMMATE] até repetiu, e o povo ficou discutindo quem paga."
    elif favor_historia_valor("conta_sopa", "sopa") == "queijo":
        favor_guto "Chegou na hora! Me ajuda com aquela regra de quem falta? A sua sopa acabou, o queijo foi primeiro, e o povo ficou discutindo quem paga."
    else:
        favor_guto "Chegou na hora! Me ajuda com aquela regra de quem falta? A sopa acabou, e o povo ficou discutindo quem paga."
    favor_guto "É que duas pessoas não vêm esse mês. Uma avisou no domingo. A outra, na quinta, com a sopa já no prato!"
    show favor_guto alternativo_explicando at g1_pe(1270, 0.62)
    favor_guto "No fim a gente combinou: quem avisa até terça não paga aquele mês. Só falta escrever, antes que cada um lembre de um jeito."
    menu (tipo="conversa"):
        favor_guto "O que a gente põe na aba ‘Leia antes’? Se eu escrever sozinho, vira carta."
        "A regra numa frase, com um exemplo de conta":
            $ favor_escolher("conta_sopa", "regra", "exemplo")
            $ trio_tela("planilha_sopa", "exemplo")
            $ cam25_foco(0.52, 0.26, z=1.06, t=1.8)
            favor_guto "Avisou até terça, não paga. Se os dois tivessem avisado, eram 480 pra seis, 80 pra cada. Pronto! Assim até a minha avó entende."
        "A fórmula explicada, célula por célula":
            $ favor_escolher("conta_sopa", "regra", "formula")
            $ trio_tela("planilha_sopa", "formula_regra")
            if sopa_joice_aqui:
                show joice campus_thinking at g1_pe(870, 0.74)
                $ cam25_foco(0.44, 0.24, z=1.08, t=1.8)
                joice "Li tudo. Agora eu sei usar o sinal de igual e continuo sem saber quem paga."
            else:
                show favor_lia alternativo_reacao at g1_pe(1640, 0.58)
                $ cam25_foco(0.74, 0.24, z=1.08, t=1.8)
                favor_lia "Li tudo. Aprendi o sinal de igual. Agora, quem paga, que é bom, nada."
            $ trio_tela("planilha_sopa", "exemplo")
            "{i}Vocês deixam a fórmula na planilha. Na primeira aba, escrevem que quem avisa até terça não paga. Se duas pessoas avisarem a tempo, as outras seis dividem os 480. Dá 80 para cada uma.{/i}"
        "‘Em caso de dúvida, falar com o Guto’":
            $ favor_escolher("conta_sopa", "regra", "perguntar")
            $ trio_tela("planilha_sopa", "perguntar")
            show favor_guto alternativo_reacao at g1_pe(1270, 0.62)
            $ cam25_foco(0.56, 0.26, z=1.08, t=1.8)
            favor_guto "Uma vez meu telefone tocou onze vezes enquanto eu fazia a janta! Eu atendi todas. Queimei o alho."
            $ trio_tela("planilha_sopa", "exemplo")
            "{i}No lugar do telefone, entra a regra. Quem avisa até terça não paga. Se os dois avisos chegarem até lá, ficam seis pessoas para dividir os 480, a 80 por pessoa.{/i}"
    show favor_lia alternativo_explicando at g1_pe(1640, 0.58)
    favor_lia "Se tá escrito, ninguém vem me perguntar. Gostei!"
    $ trio_tela()
    show favor_guto alternativo_neutral at g1_pe(1270, 0.62)
    show favor_lia alternativo_neutral at g1_pe(1640, 0.58)
    if sopa_joice_aqui:
        show joice campus_neutral at g1_pe(870, 0.74)
    $ cam25_foco(0.60, 0.26, z=1.06, t=1.8)
    menu (tipo="conversa"):
        favor_guto "E no seu estágio, isso tem nome?"
        "Tem, critério de aceitação. É a regra com um exemplo que dá para conferir.":
            $ favor_escolher("conta_sopa", "nome", "direto")
            favor_guto "Falou de uma vez, sem gaguejar! Você fala isso todo dia, né?"
        "Tem, um nome comprido. Mas é isso aí: combinar antes como a gente vai saber se deu certo.":
            $ favor_escolher("conta_sopa", "nome", "explicado")
            favor_guto "Fala o nome comprido! Eu gosto de impressionar o [NOME_NPC_ROOMMATE]."
            "{i}Você diz: critério de aceitação.{/i}"
    show favor_guto alternativo_explicando at g1_pe(1270, 0.62)
    favor_guto "Critério de aceitação... Vou usar quando alguém disser que lavou a panela."
    show favor_guto alternativo_neutral at g1_pe(1270, 0.62)
    $ cam25_foco(0.68, 0.24, z=1.16, t=2.8, desfoque=4.0)
    favor_guto "Ontem eu liguei pra minha avó. Em vez de perguntar se a comida deu, eu perguntei se ela tinha jantado."
    favor_guto "Ela riu e disse que sim. Aí eu perguntei o quê. Ela demorou pra responder..."
    $ cam25_foco(0.52 if sopa_joice_aqui else 0.72, 0.26, z=1.08, t=2.4)
    if sopa_joice_aqui:
        menu (tipo="conversa"):
            joice "E você? Tem alguém pra quem você tá devendo uma ligação dessas?"
            "Tenho. Acho que ligo hoje.":
                $ favor_escolher("conta_sopa", "ligacao", "hoje")
                favor_guto "Quando ligar, pergunta o que a pessoa comeu. De primeira, todo mundo diz que tá tudo bem."
            "Liguei ontem. Falamos uma hora sobre nada.":
                $ favor_escolher("conta_sopa", "ligacao", "ontem")
                joice "Ah, essas são as melhores! Quando tem assunto, dura cinco minutos."
            "Mandei uma figurinha. Conta?":
                $ favor_escolher("conta_sopa", "ligacao", "figurinha")
                favor_guto "Conta como entradinha. Ainda falta o prato principal."
    else:
        menu (tipo="conversa"):
            favor_lia "E você? Tem alguém esperando uma ligação dessas?"
            "Tenho. Acho que ligo hoje.":
                $ favor_escolher("conta_sopa", "ligacao", "hoje")
                favor_guto "Quando ligar, pergunta o que a pessoa comeu. De primeira, todo mundo diz que tá tudo bem."
            "Liguei ontem. Falamos uma hora sobre nada.":
                $ favor_escolher("conta_sopa", "ligacao", "ontem")
                favor_lia "Uma hora? Bom sinal. Quando tem assunto, dura cinco minutos."
            "Mandei uma figurinha. Conta?":
                $ favor_escolher("conta_sopa", "ligacao", "figurinha")
                favor_guto "Conta como entradinha. Ainda falta o prato principal."
    $ cam25_sai(2.4)
    favor_guto "Domingo eu vou lá com a sopa pronta, e dessa vez eu fico de olho no prato dela. E quinta tem o seu, hein?"
    $ favor_retornar("conta_sopa", "continuidade")
    return True
