# joice_tintas.rpy
# -------------------------------
# AS TINTAS DE JOICE: misturar com ela e dizer qual é a sua cor
# -------------------------------
# A cena está em story/joice_tintas.rpy e acontece antes do convite. A cor respondida decide o look dela no
# encontro (ENCONTRO_LOOKS, em data/namoro.rpy); quem não responde encontra o casual preto.
# "Deixar com Joice" (ou Esc) sai do jogo sem perda, e a conversa segue igual.

default tintas_cor = None  # "amarelo", "vermelho", "azul", "rosa" ou "marrom"
default tintas_feita = False
default tintas_convites = 0

init 1 python:
    # Mesmo ponto em que o notebook começa a mostrar quanto falta para o convite.
    TINTAS_AFINIDADE = 4
    TINTAS_TUBOS = ("amarelo", "vermelho", "azul", "branco", "marrom")
    TINTAS_NOMES = {
        "amarelo": _("amarelo"), "vermelho": _("vermelho"), "azul": _("azul"), "rosa": _("rosa"), "branco": _("branco"), "marrom": _("marrom"),
        "verde": _("verde"), "laranja": _("laranja"), "roxo": _("roxo"), "azul_claro": _("azul-claro"), "amarelo_claro": _("amarelo-claro"),
        "mostarda": _("mostarda"), "tijolo": _("tijolo"), "cinza": _("cinza"), "bege": _("bege"),
    }
    TINTAS_PEDIDAS = ("verde", "laranja", "rosa")
    # Os dois tubos: (o que sai, o que ela diz).
    TINTAS_MISTURAS = {
        frozenset(("amarelo", "azul")): ("verde", _("“Verde de folha nova. Na loja, um desse custa um almoço.”")),
        frozenset(("amarelo", "vermelho")): ("laranja", _("“Laranja! Olha isso. Dá vontade de comer, mas não pode.”")),
        frozenset(("vermelho", "branco")): ("rosa", _("“Rosa! Olha como o vermelho clareou quando a gente pôs o branco.”")),
        frozenset(("vermelho", "azul")): ("roxo", _("“Roxo! Ninguém pediu, e eu já amei.”")),
        frozenset(("azul", "branco")): ("azul_claro", _("“Esse é o céu de dez da manhã.”")),
        frozenset(("amarelo", "branco")): ("amarelo_claro", _("“Parece manteiga. Agora fiquei com fome.”")),
        frozenset(("amarelo", "marrom")): ("mostarda", _("“Mostarda. Todo sofá de vó já foi dessa cor.”")),
        frozenset(("vermelho", "marrom")): ("tijolo", _("“Tijolo. Dá pra pintar um muro inteiro com isso.”")),
        frozenset(("azul", "marrom")): ("cinza", _("“Cinza! Da cor da minha jaqueta. Nem eu sabia que saía daí.”")),
        frozenset(("branco", "marrom")): ("bege", _("“Café com leite. Mais leite que café.”")),
    }

    def tintas_pode():
        """A tarde das tintas só cabe antes do convite. Quem recusa recebe mais um chamado, noutra semana."""
        if any(entrega.startswith("chega:joice_tintas") for _cid, entrega in recados_da_semana()):
            return False
        return (store.joice_conhecida and not store.tintas_feita and store.tintas_convites < 2 and not store.encontros_feitos
                and encontro_situacao() in ("fechado", "pode") and get_friendship_point("joice") >= TINTAS_AFINIDADE)

    # Na sexta à noite, em casa, estas conversas chegam sem reservar lugar (recados_reservas).
    TINTAS_ANTES_DE = {("saude", 2): 1, ("saude", 3): 1, ("startup", 3): 1, ("startup", 4): 1,
                       ("corporativo", 2): 1, ("corporativo", 3): 1, ("corporativo", 8): 1}

    def tintas_na_sexta(semana):
        """Se as tintas cabem no tempo livre desta sexta. Quando ele acaba antes das cinco e dez, o dia segue com a
        equipe, e elas esperam a sexta seguinte."""
        if RW_TEMPO_DIA_LIVRE[current_route()][semana - 1] != "sexta" or store.im_fim < (17, 10):
            return False
        joice_pontos_acertar()
        depois = TINTAS_ANTES_DE.get((current_route(), semana), 0)
        return tintas_pode() and recados_cabe() and len(recados_da_semana()) + len(recados_reservas()) + depois < RECADOS_POR_SEMANA

    def tintas_nova():
        return {"gotas": [], "feitas": [], "repetiu": False}

    def tintas_resultado(m):
        """(cor, fala) do que está na tigela; None com menos de dois tubos."""
        return TINTAS_MISTURAS[frozenset(m["gotas"])] if len(m["gotas"]) == 2 else None

    def tintas_gota(m, tubo):
        if len(m["gotas"]) == 2:
            m["gotas"] = []
        m["repetiu"] = tubo in m["gotas"]
        if m["repetiu"]:
            return
        m["gotas"] = m["gotas"] + [tubo]
        saiu = tintas_resultado(m)
        if saiu and saiu[0] not in m["feitas"]:
            m["feitas"] = m["feitas"] + [saiu[0]]

    def tintas_tom(cor):
        """A cor de um tubo ou de uma mistura. O branco entra em dobro para clarear de verdade."""
        tubos = next((sorted(t) for t, (nome, _fala) in TINTAS_MISTURAS.items() if nome == cor and cor != "rosa"), [cor])
        if len(tubos) == 2 and "branco" in tubos:
            tubos = tubos + ["branco"]
        # O ateliê não tem marrom: aqui ele é ocre com um pouco de preto, e cada tubo vale quatro gotas.
        return atelie_mistura([g for t in tubos for g in (["ocre"] * 3 + ["preto"] if t == "marrom" else [t] * 4)])

    def tintas_peca(nome, cor, tamanho):
        return Transform("images/evolucao/portfolio/tinta_%s.webp" % nome, matrixcolor=TintMatrix(cor), xysize=tamanho, fit="contain")

screen joice_tintas_tela():
    modal True
    zorder 130
    default m = tintas_nova()
    default ajuda = False
    $ tam = 32 if texto_maior_ativo() else 27
    $ saiu = tintas_resultado(m)
    $ fim = all(c in m["feitas"] for c in TINTAS_PEDIDAS)
    key "game_menu" action Return(fim)
    add "images/evolucao/portfolio/mesa_cima.webp"
    # Os pires com o que já saiu.
    hbox:
        pos (70, 40)
        spacing 20
        for cor in TINTAS_PEDIDAS:
            $ pronta = cor in m["feitas"]
            frame:
                background Solid("#fffdf6")
                padding (14, 10)
                xysize (390, 124)
                hbox:
                    spacing 16
                    yalign 0.5
                    if pronta:
                        add tintas_peca("poca", tintas_tom(cor), (96, 96))
                    else:
                        add tintas_peca("tigela", "#ffffff", (96, 96))
                    vbox:
                        yalign 0.5
                        text __(TINTAS_NOMES[cor]).capitalize() color "#3b1f2a" size (tam + 2) bold True
                        text (__("Pronta") if pronta else __("Falta")) color "#3b1f2a" size (tam - 3)
    # A tigela, com o que está dentro.
    fixed:
        pos (440, 200)
        xysize (480, 480)
        add tintas_peca("tigela", "#ffffff", (480, 480))
        if saiu:
            add tintas_peca("poca", tintas_tom(saiu[0]), (330, 330)) align (0.5, 0.5)
        elif m["gotas"]:
            add tintas_peca("poca", tintas_tom(m["gotas"][0]), (200, 200)) align (0.5, 0.5)
    frame:
        background Solid("#fffdf6")
        padding (26, 10)
        pos (680, 690)
        xanchor 0.5
        text ((__(TINTAS_NOMES[m["gotas"][0]]) + " + " + __(TINTAS_NOMES[m["gotas"][1]]) + " = {b}" + __(TINTAS_NOMES[saiu[0]]) + "{/b}") if saiu
              else (__(TINTAS_NOMES[m["gotas"][0]]) + " + ?") if m["gotas"] else __("Tigela limpa")):
            id "tintas_mistura"
            color "#3b1f2a"
            size (tam + 4)
    hbox:
        pos (70, 800)
        spacing 15
        for tubo in TINTAS_TUBOS:
            $ dentro = tubo in m["gotas"] and not saiu
            button:
                id ("tintas_tubo_" + tubo)
                background Solid("#ffe2a0" if dentro else "#fffdf6")
                hover_background Solid("#f7b4cb")
                padding (10, 10)
                xysize (232, 230)
                sensitive not fim
                alt __("Pôr {cor} na tigela").format(cor=__(TINTAS_NOMES[tubo]))
                action Function(tintas_gota, m, tubo)
                add tintas_peca("tubo", tintas_tom(tubo), (212, 150)) align (0.5, 0.35)
                text __(TINTAS_NOMES[tubo]).capitalize() color "#3b1f2a" size (tam + 2) bold True align (0.5, 1.0)
    $ fala = saiu[1] if saiu else _("“Esse já tá aí. Escolhe outro.”") if m["repetiu"] else _("“Isso. Agora mais um.”") if m["gotas"] else _("“São dois tubos por vez, que a tigela é pequena.”")
    use pagina_lado(_("O que ainda não secou"), _("Joice quer salvar as tintas antes que sequem. Misture dois tubos por vez até achar as três cores que ela precisa."),
                    [(c in m["feitas"], __("Fazer {cor}").format(cor=__(TINTAS_NOMES[c]))) for c in TINTAS_PEDIDAS],
                    "mesa_positive" if saiu else "mesa_neutral", fala,
                    ajuda=(_("Amarelo com azul dá verde. Amarelo com vermelho dá laranja. Vermelho com branco dá rosa.") if ajuda and not fim else None),
                    fim=(_("Verde, laranja e rosa! Deu para salvar a caixa.") if fim else None), pronto=fim):
        if fim:
            use pagina_continuar(_("Limpar os pincéis"), tam)
        else:
            use pagina_saidas(tam)
