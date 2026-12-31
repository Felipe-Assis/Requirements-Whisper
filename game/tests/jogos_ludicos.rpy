# Jogos "Shiu!", "A lâmpada que apagou" e "Sombra na tela": regras, arraste, clique, teclado, desfazer,
# rollback, save, texto maior, sem movimento e recusa. As capturas saem com RW_JOGOS_CAPTURAS=1.

init 999 python in rw_jogos:
    import os
    import store
    renpy = store.renpy

    CAPTURA = bool(os.environ.get("RW_JOGOS_CAPTURAS"))

    def foto(nome):
        return "%s/%s.png" % (os.environ.get("RW_JOGOS_DIR", "X:/dev-tmp/requirements-whisper/jogos-ludicos/capturas"), nome)

    def centro_sala(c, l):
        return store.SHIU_SALA[0] + c * 100 + 50, store.SHIU_SALA[1] + l * 100 + 50

    def centro_peca(k):
        x, y = store.shiu_peca_pos(store.jl_shiu, k)
        return x + 50, y + 56

    def centro_ferramenta(nome):
        x, y = store.LAMP_FERRAMENTAS[nome]
        return x + 90, y + 95

    def no_varal(nome, i):
        x = store.lamp_alvo_x(nome, i, store.jl_lampada["n"])
        return int(x), int(store.lamp_y(x)) + 60

    def centro_mesa(objeto):
        x, y = store.sombra_mesa_pos(objeto)
        return x + 100, y + 110

    def centro_parte(i):
        x, y = store.sombra_centro(store.sombra_alvos(store.jl_sombra)[i])
        return int(x), int(y)

    def centro_trilho(nivel):
        x, y = store.sombra_trilho_pos(nivel)
        return x + 65, y + 60

    def piloto():
        """Próxima jogada para quem percorre a história: (tela, valor), pelos mesmos retornos dos botões da equipe."""
        for tela in ("jl_shiu_escuro", "jl_shiu_fim", "jl_lampada_fim", "jl_sombra_fim"):
            if renpy.get_screen(tela):
                return tela, "continuar"
        if renpy.get_screen("jl_shiu_tela"):
            e = store.jl_shiu
            return "jl_shiu_tela", (("equipe",) if not store.shiu_todos(e) else ("olha", "porta") if e["viu"]["porta"] is None
                else ("olha", "agua") if e["viu"]["agua"] is None else ("chama",))
        if renpy.get_screen("jl_lampada_tela"):
            return "jl_lampada_tela", ("segue",) if store.jl_lampada["passou"] else ("equipe",)
        if renpy.get_screen("jl_sombra_tela"):
            return "jl_sombra_tela", ("segue",) if store.jl_sombra["feito"] else ("equipe",)
        return None

    def resolve(jogo):
        """Todas as sequências de dica da equipe terminam o jogo, sem travar. Devolve o número de jogadas."""
        n = 0
        if jogo == "shiu":
            e = store.shiu_novo()
            for j in (("equipe",), ("olha", "porta"), ("olha", "agua")):
                store.shiu_jogada(e, j)
            assert store.shiu_pronto(e) and store.shiu_jogada(e, ("chama",))
            return 4
        if jogo == "lampada":
            for q in range(1, 17):
                e = store.lamp_novo(1)
                e["q"] = q
                while not e["passou"]:
                    store.lamp_jogada(e, ("dica",))
                    tipo, i = e["sugere"]
                    store.lamp_jogada(e, ("troca" if tipo == "nova" else "garra", i))
                    n += 1
                assert e["testes"] == 4, (q, e["testes"])
            return n
        e = store.sombra_novo()
        while True:
            if e["feito"]:
                if store.sombra_jogada(e, ("segue",)):
                    return n
            else:
                store.sombra_jogada(e, ("equipe",))
            n += 1
            assert n < 40

    def duas_solucoes():
        """Rolo ou chapéu no canto do balcão: os dois terminam a banca, cada um com a sua fala no encaixe e no fim."""
        falas = []
        for objeto, nivel in (("rolo_b", 1), ("chapeu", 2)):
            for por_ultimo in (False, True):
                e = store.sombra_fase(1)
                poe = lambda: [store.sombra_jogada(e, ("poe", objeto, 3)), store.sombra_jogada(e, ("nivel", nivel))]
                if not por_ultimo:
                    poe()
                    assert store.sombra_estado(e, 3) == "certa", objeto
                    falas.append(e["fala"])
                for _i in range(3):
                    store.sombra_jogada(e, ("equipe",))
                if por_ultimo:
                    poe()
                assert e["feito"] and store.sombra_tipo(e["vagas"][3][0]) == store.sombra_tipo(objeto), (objeto, e["vagas"])
                falas.append(e["fala"])
        # No fim da imagem, a fala depende da escolha, e não da ordem.
        assert falas[1] == falas[2] and falas[4] == falas[5]
        assert len(set(falas)) == 4, falas
        # O chapéu longe demais só precisa mudar de lugar no trilho; a equipe respeita a escolha.
        e = store.sombra_fase(1)
        store.sombra_jogada(e, ("poe", "chapeu", 3))
        store.sombra_jogada(e, ("nivel", 1))
        assert store.sombra_estado(e, 3) == "crescer"
        for _i in range(4):
            store.sombra_jogada(e, ("equipe",))
        assert e["feito"] and e["vagas"][3][0] == "chapeu"
        return True

    def dica_shiu():
        """Seguir a dica peça a peça esconde os seis."""
        e = store.shiu_novo()
        for _i in range(6):
            store.shiu_jogada(e, ("dica",))
            k, celula = e["sugere"]
            assert celula, k
            store.shiu_jogada(e, ("poe", k) + tuple(celula))
        store.shiu_jogada(e, ("olha", "porta"))
        store.shiu_jogada(e, ("olha", "agua"))
        return store.shiu_pronto(e)

label rw_jogo(qual):
    $ jl_feitos = {}
    "Antes do jogo."
    if qual == "shiu":
        call jl_shiu_jogo
    elif qual == "lampada":
        call jl_lampada_jogo
    else:
        call jl_sombra_jogo
    "Depois do jogo."
    return

testsuite jogos_ludicos:
    before testcase:
        $ renpy._rw_jl_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento, persistent.im_pular)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False, False)
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ chosen_job = "saude"
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento, persistent.im_pular = renpy._rw_jl_prefs

    testcase botao_principal_apagado_se_le:
        python:
            def rw_jl_brilho(cor):
                canais = [c / 255.0 for c in Color(cor)[:3]]
                return sum([p * (c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4) for p, c in zip((.2126, .7152, .0722), canais)])
            def rw_jl_contraste(a, b):
                a, b = sorted((rw_jl_brilho(a), rw_jl_brilho(b)))
                return (b + .05) / (a + .05)
            def rw_jl_cor(estado):
                estilo = Style("jl_principal_text")
                estilo.set_prefix(estado)
                return estilo.color
        # O fundo apagado é #132f2b; o aceso, #f3c14b.
        assert eval rw_jl_contraste(rw_jl_cor("insensitive_"), "#132f2b") >= 4.5
        assert eval rw_jl_contraste(rw_jl_cor("idle_"), "#f3c14b") >= 4.5

    testcase regras:
        assert eval rw_jogos.resolve("shiu") == 4
        assert eval rw_jogos.resolve("lampada") == 80
        assert eval rw_jogos.resolve("sombra") > 6
        assert eval rw_jogos.dica_shiu()
        # O plano da equipe some dos dois lugares; cada peça alta aparece atrás de mesa.
        assert eval not any(shiu_aparece(o, k, p) for o in ("porta", "agua") for k, p in SHIU["solucao"].items())
        assert eval any(shiu_aparece(o, "balao", (8, 0)) for o in ("porta", "agua")) and not any(shiu_aparece(o, "bolo", (8, 0)) for o in ("porta", "agua"))
        assert eval rw_jogos.duas_solucoes()
        # Toda parte de cada imagem tem um objeto que a cobre, e o tamanho inicial (2) não resolve tudo sozinho.
        assert eval all(any(a[2] != 2 for a in f["alvos"]) for f in SOMBRA["fases"])
        assert eval all(renpy.loadable(jl_img(sombra_alvo_nome(a))) for f in SOMBRA["fases"] for a in f["alvos"])
        assert eval all(r["arquivo"] in ROSTOS for r in JL["retratos"].values())
        assert eval all(not im_validar_dados(r) for r in ("saude", "startup", "corporativo"))
        assert eval {"jl_conq_lampada", "jl_conq_sombra"} <= {a["id"] for a in conquistas_extra("startup")}

    testcase shiu_arraste:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Call("rw_jogo", "shiu")
        advance until screen "jl_shiu_tela" timeout 30
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("shiu_1_abre" + ("_maior" if maior else ""))
        drag pos rw_jogos.centro_peca("cesar") to pos rw_jogos.centro_sala(4, 3) steps 8
        pause until eval jl_shiu["pos"].get("cesar") == (4, 3)
        # Em cima da mesa não entra; volta para a bandeja e alguém explica.
        drag pos rw_jogos.centro_peca("lucas") to pos rw_jogos.centro_sala(8, 1) steps 8
        pause until eval "móvel" in jl_shiu["fala"][1]
        assert eval "lucas" not in jl_shiu["pos"]
        assert eval renpy.get_widget("jl_shiu_tela", "jl_peca_lucas").x in (None, shiu_peca_pos(jl_shiu, "lucas")[0])
        drag pos rw_jogos.centro_peca("lucas") to pos rw_jogos.centro_sala(5, 3) steps 8
        pause until eval shiu_rindo(jl_shiu)
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("shiu_2_riem" + ("_maior" if maior else ""))
        # Fora da sala: volta para a bandeja.
        drag pos rw_jogos.centro_peca("lucas") to pos (1560, 900) steps 8
        pause until eval "lucas" not in jl_shiu["pos"]
        click id "jl_desfaz"
        pause until eval "lucas" in jl_shiu["pos"]
        drag pos rw_jogos.centro_peca("lucas") to pos rw_jogos.centro_sala(11, 0) steps 8
        drag pos rw_jogos.centro_peca("daiana") to pos rw_jogos.centro_sala(5, 1) steps 8
        drag pos rw_jogos.centro_peca("bolo") to pos rw_jogos.centro_sala(11, 1) steps 8
        drag pos rw_jogos.centro_peca("som") to pos rw_jogos.centro_sala(9, 4) steps 8
        drag pos rw_jogos.centro_peca("balao") to pos rw_jogos.centro_sala(10, 4) steps 8
        pause until eval shiu_todos(jl_shiu)
        click id "jl_olha_agua"
        pause until eval jl_shiu["vendo"] == "agua"
        if eval rw_jogos.CAPTURA:
            pause 0.6
            screenshot rw_jogos.foto("shiu_3_olha_agua" + ("_maior" if maior else ""))
        click id "jl_olha_porta"
        pause until eval jl_shiu["vendo"] == "porta"
        if eval rw_jogos.CAPTURA:
            pause 0.6
            screenshot rw_jogos.foto("shiu_4_olha_porta" + ("_maior" if maior else ""))
        assert eval not shiu_pronto(jl_shiu)
        click id "jl_dica"
        pause until eval jl_shiu["sugere"]
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("shiu_5_dica" + ("_maior" if maior else ""))
        drag pos rw_jogos.centro_peca("balao") to pos rw_jogos.centro_sala(9, 2) steps 8
        # Mexer em alguém desfaz o que já foi conferido.
        pause until eval jl_shiu["viu"] == {"porta": None, "agua": None}
        click id "jl_olha_porta"
        pause until eval jl_shiu["vendo"] == "porta"
        click id "jl_olha_agua"
        pause until eval shiu_pronto(jl_shiu)
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("shiu_6_pronto" + ("_maior" if maior else ""))
        click id "jl_chama"
        pause until screen "jl_shiu_escuro"
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("shiu_7_escuro" + ("_maior" if maior else ""))
        click id "jl_continuar"
        pause until screen "jl_shiu_fim"
        assert eval jl_feitos["shiu"] == "limpo" and jl_conq_shiu
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("shiu_8_fim" + ("_maior" if maior else ""))
        click id "jl_continuar"
        pause until screen "say"
        assert eval renpy.get_screen("jl_shiu_tela") is None
        assert eval epi_legenda("s4") == "Ninguém viu nada"

    testcase shiu_teclado_e_segunda_chance:
        run Call("rw_jogo", "shiu")
        advance until screen "jl_shiu_tela" timeout 30
        # Só teclado: Enter pega, setas andam, Enter solta, Esc desiste.
        keysym "K_RIGHT"
        keysym "K_RETURN"
        pause until eval renpy.get_screen("jl_shiu_tela").scope["mao"]
        keysym "K_ESCAPE"
        pause until eval renpy.get_screen("jl_shiu_tela").scope["mao"] is None
        assert eval not renpy.context()._menu
        keysym "K_RETURN"
        pause until eval renpy.get_screen("jl_shiu_tela").scope["mao"]
        keysym "K_DOWN"
        keysym "K_LEFT"
        $ rw_jl_cur = renpy.get_screen("jl_shiu_tela").scope["cur"]
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("shiu_teclado")
        keysym "K_RETURN"
        pause until eval len(jl_shiu["pos"]) == 1
        assert eval list(jl_shiu["pos"].values()) == [rw_jl_cur]
        # Clique na peça e depois no lugar.
        $ rw_jl_k = next(k for k in SHIU_ORDEM if k not in jl_shiu["pos"])
        click pos rw_jogos.centro_peca(rw_jl_k)
        pause until eval renpy.get_screen("jl_shiu_tela").scope["mao"] == rw_jl_k
        click pos rw_jogos.centro_sala(6, 2)
        pause until eval jl_shiu["pos"].get(rw_jl_k) == (6, 2)
        # Todos à vista: a festa acontece do mesmo jeito.
        $ jl_shiu["pos"] = {"cesar": (2, 4), "lucas": (3, 4), "daiana": (2, 2), "balao": (3, 2), "bolo": (2, 6), "som": (3, 6)}
        run Function(renpy.restart_interaction)
        click id "jl_chama"
        pause until screen "jl_shiu_escuro"
        click id "jl_continuar"
        pause until eval renpy.get_screen("jl_shiu_escuro").scope["passo"] == 1
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("shiu_segunda")
        click id "jl_continuar"
        pause until screen "jl_shiu_fim"
        assert eval jl_feitos["shiu"] == "segunda" and jl_conq_shiu
        click id "jl_continuar"
        pause until screen "say"

    testcase lampada_arraste:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        run Call("rw_jogo", "lampada")
        advance until screen "jl_lampada_tela" timeout 30
        $ jl_lampada["q"] = 6
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("lampada_1_abre" + ("_maior" if maior else ""))
        drag pos rw_jogos.centro_ferramenta("garra") to pos rw_jogos.no_varal("garra", 4) steps 8
        pause until eval jl_lampada["testes"] == 1
        assert eval (jl_lampada["lo"], jl_lampada["hi"], jl_lampada["acesas"]) == (4, 8, 4)
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("lampada_2_testa" + ("_maior" if maior else ""))
        # Solta embaixo: não é teste.
        drag pos rw_jogos.centro_ferramenta("garra") to pos (900, 860) steps 6
        assert eval jl_lampada["testes"] == 1
        drag pos rw_jogos.centro_ferramenta("garra") to pos rw_jogos.no_varal("garra", 6) steps 8
        pause until eval jl_lampada["hi"] == 6
        click id "jl_desfaz"
        pause until eval jl_lampada["hi"] == 8 and jl_lampada["testes"] == 1
        drag pos rw_jogos.centro_ferramenta("garra") to pos rw_jogos.no_varal("garra", 6) steps 8
        drag pos rw_jogos.centro_ferramenta("garra") to pos rw_jogos.no_varal("garra", 5) steps 8
        pause until eval lamp_achou(jl_lampada) and jl_lampada["hi"] == 6
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("lampada_3_achou" + ("_maior" if maior else ""))
        drag pos rw_jogos.centro_ferramenta("nova") to pos rw_jogos.no_varal("nova", 6) steps 8
        pause until eval jl_lampada["passou"]
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("lampada_4_pequeno" + ("_maior" if maior else ""))
        click id "jl_segue"
        pause until eval jl_lampada["rodada"] == 1
        $ jl_lampada["q"] = 11
        # Uma troca às cegas conta como teste.
        drag pos rw_jogos.centro_ferramenta("nova") to pos rw_jogos.no_varal("nova", 1) steps 8
        pause until eval jl_lampada["testes"] == 1 and jl_lampada["lo"] == 1
        click id "jl_dica"
        pause until eval jl_lampada["sugere"]
        drag pos rw_jogos.centro_ferramenta("garra") to pos rw_jogos.no_varal("garra", 8) steps 8
        pause until eval jl_lampada["lo"] == 8
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("lampada_5_grande" + ("_maior" if maior else ""))
        drag pos rw_jogos.centro_ferramenta("garra") to pos rw_jogos.no_varal("garra", 11) steps 8
        drag pos rw_jogos.centro_ferramenta("garra") to pos rw_jogos.no_varal("garra", 10) steps 8
        pause until eval lamp_achou(jl_lampada)
        drag pos rw_jogos.centro_ferramenta("nova") to pos rw_jogos.no_varal("nova", 11) steps 8
        pause until eval jl_lampada["passou"]
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("lampada_6_acende" + ("_maior" if maior else ""))
        click id "jl_segue"
        pause until screen "jl_lampada_fim"
        assert eval jl_feitos["lampada"] == {"testes": 4, "numero": 11} and jl_conq_lampada
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("lampada_7_fim" + ("_maior" if maior else ""))
        click id "jl_continuar"
        pause until screen "say"

    testcase lampada_teclado:
        $ chosen_job = "startup"
        run Call("rw_jogo", "lampada")
        advance until screen "jl_lampada_tela" timeout 30
        $ jl_lampada["q"] = 3
        keysym "K_RIGHT"
        keysym "K_LEFT"
        pause until eval renpy.get_screen("jl_lampada_tela").scope["foco"] == "garra"
        keysym "K_RETURN"
        pause until eval renpy.get_screen("jl_lampada_tela").scope["mao"] == "garra"
        keysym "K_RIGHT"
        keysym "K_RIGHT"
        keysym "K_RIGHT"
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("lampada_teclado")
        keysym "K_RETURN"
        pause until eval jl_lampada["testes"] == 1
        assert eval jl_lampada["presa"] == 4 and jl_lampada["hi"] == 4
        # Clique na ferramenta e depois no varal.
        click pos rw_jogos.centro_ferramenta("nova")
        pause until eval renpy.get_screen("jl_lampada_tela").scope["mao"] == "nova"
        click pos rw_jogos.no_varal("nova", 3)
        pause until eval jl_lampada["passou"]
        click id "jl_segue"
        pause until eval jl_lampada["rodada"] == 1
        $ jl_lampada["q"] = 9
        click id "jl_equipe"
        pause until eval jl_lampada["passou"]
        click id "jl_segue"
        pause until screen "jl_lampada_fim"
        assert eval jl_feitos["lampada"]["testes"] is None
        click id "jl_continuar"
        pause until screen "say"

    testcase sombra_arraste:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Call("rw_jogo", "sombra")
        advance until screen "jl_sombra_tela" timeout 30
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("sombra_1_abre" + ("_maior" if maior else ""))
        # No meio do arraste, a sombra já tem o tamanho daquele ponto do trilho.
        assert eval sombra_medida("caixa", 0, 1)[1] < sombra_medida("caixa", 0, 1.5)[1] < sombra_medida("caixa", 0, 2)[1] < sombra_medida("caixa", 0, 2.5)[1] < sombra_medida("caixa", 0, 3)[1]
        if eval rw_jogos.CAPTURA:
            run Function(jl_muda_tela, "jl_sombra_tela", arrasta="trilho", cur=2, previa=2.3)
            screenshot rw_jogos.foto("sombra_1b_crescendo" + ("_maior" if maior else ""))
            run Function(jl_muda_tela, "jl_sombra_tela", arrasta=None, cur=None, previa=None)
        # O primeiro gesto: levar a caixa para perto da luz.
        drag pos rw_jogos.centro_trilho(1) to pos rw_jogos.centro_trilho(3) steps 10
        pause until eval sombra_estado(jl_sombra, 0) == "certa"
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("sombra_2_cresceu" + ("_maior" if maior else ""))
        # Forma errada: alguém reage e o contorno avisa.
        drag pos rw_jogos.centro_mesa("chapeu") to pos rw_jogos.centro_parte(1) steps 8
        pause until eval sombra_estado(jl_sombra, 1) == "forma"
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("sombra_3_forma_errada" + ("_maior" if maior else ""))
        # Soltar outro no mesmo contorno troca; o primeiro volta para a mesa.
        drag pos rw_jogos.centro_mesa("rolo_a") to pos rw_jogos.centro_parte(1) steps 8
        pause until eval sombra_estado(jl_sombra, 1) == "certa" and sombra_vaga_de(jl_sombra, "chapeu") is None
        drag pos rw_jogos.centro_mesa("rolo_b") to pos rw_jogos.centro_parte(2) steps 8
        pause until eval jl_sombra["feito"]
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("sombra_4_onibus" + ("_maior" if maior else ""))
        click id "jl_segue"
        pause until eval jl_sombra["fase"] == 1
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("sombra_5_banca" + ("_maior" if maior else ""))
        drag pos rw_jogos.centro_mesa("guarda") to pos rw_jogos.centro_parte(0) steps 8
        pause until eval sombra_estado(jl_sombra, 0) == "lado"
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("sombra_6_fechado" + ("_maior" if maior else ""))
        click id "jl_vira"
        pause until eval sombra_estado(jl_sombra, 0) == "crescer"
        click id "jl_nivel_3"
        pause until eval sombra_estado(jl_sombra, 0) == "certa"
        drag pos rw_jogos.centro_mesa("caixa") to pos rw_jogos.centro_parte(1) steps 8
        pause until eval sombra_estado(jl_sombra, 1) == "lado"
        click id "jl_vira"
        pause until eval sombra_estado(jl_sombra, 1) == "certa"
        drag pos rw_jogos.centro_mesa("rolo_a") to pos rw_jogos.centro_parte(2) steps 8
        pause until eval sombra_estado(jl_sombra, 2) == "encolher"
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("sombra_7_encolher" + ("_maior" if maior else ""))
        drag pos rw_jogos.centro_trilho(2) to pos rw_jogos.centro_trilho(1) steps 8
        pause until eval sombra_estado(jl_sombra, 2) == "certa"
        # A última parte tem duas soluções: normal com o chapéu, texto maior com o segundo rolo.
        if eval maior:
            drag pos rw_jogos.centro_mesa("rolo_b") to pos rw_jogos.centro_parte(3) steps 8
            pause until eval sombra_estado(jl_sombra, 3) == "encolher"
            click id "jl_nivel_1"
        else:
            drag pos rw_jogos.centro_mesa("chapeu") to pos rw_jogos.centro_parte(3) steps 8
        pause until eval jl_sombra["feito"]
        assert eval sombra_escolhida(jl_sombra) == ("rolo" if maior else "chapeu")
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("sombra_8_banca_pronta" + ("_maior" if maior else ""))
        click id "jl_segue"
        pause until eval jl_sombra["fase"] == 2
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("sombra_9_parada" + ("_maior" if maior else ""))
        click id "jl_equipe"
        pause until eval len(jl_sombra["vagas"]) == 1
        click id "jl_equipe"
        pause until eval len(jl_sombra["vagas"]) == 2
        # Arrastar a sombra para fora da tela tira o objeto da luz; desfazer devolve.
        drag pos rw_jogos.centro_parte(1) to pos (640, 960) steps 8
        pause until eval len(jl_sombra["vagas"]) == 1
        click id "jl_desfaz"
        pause until eval len(jl_sombra["vagas"]) == 2
        click id "jl_equipe"
        pause until eval len(jl_sombra["vagas"]) == 3
        click id "jl_equipe"
        pause until eval jl_sombra["feito"]
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("sombra_10_ademar" + ("_maior" if maior else ""))
        click id "jl_segue"
        pause until screen "jl_sombra_fim"
        assert eval jl_conq_sombra and "sombra" in jl_feitos
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("sombra_11_fim" + ("_maior" if maior else ""))
        click id "jl_continuar"
        pause until screen "say"

    testcase sombra_teclado:
        run Call("rw_jogo", "sombra")
        advance until screen "jl_sombra_tela" timeout 30
        click id "jl_nivel_3"
        pause until eval sombra_estado(jl_sombra, 0) == "certa"
        # Pelo teclado: foco num objeto da mesa, Enter pega, setas trocam de contorno, Enter coloca.
        run Function(renpy.set_focus, "jl_sombra_tela", "jl_mesa_rolo_a")
        keysym "K_LEFT"
        keysym "K_RIGHT"
        run Function(renpy.set_focus, "jl_sombra_tela", "jl_mesa_rolo_a")
        pause until eval renpy.get_screen("jl_sombra_tela").scope["foco"] == "rolo_a"
        keysym "K_RETURN"
        pause until eval renpy.get_screen("jl_sombra_tela").scope["mao"] == "rolo_a"
        keysym "K_RIGHT"
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("sombra_teclado")
        keysym "K_RETURN"
        pause until eval sombra_estado(jl_sombra, 2) == "certa"
        # Clique no objeto e depois no contorno.
        click pos rw_jogos.centro_mesa("rolo_b")
        pause until eval renpy.get_screen("jl_sombra_tela").scope["mao"] == "rolo_b"
        click pos rw_jogos.centro_parte(1)
        pause until eval jl_sombra["feito"]

    testcase save_e_rollback:
        run Call("rw_jogo", "sombra")
        advance until screen "jl_sombra_tela" timeout 30
        click id "jl_nivel_3"
        pause until eval sombra_estado(jl_sombra, 0) == "certa"
        run FileSave("jl_prova", confirm=False)
        pause 0.3
        drag pos rw_jogos.centro_mesa("rolo_a") to pos rw_jogos.centro_parte(1) steps 8
        pause until eval len(jl_sombra["vagas"]) == 2
        # Uma volta desfaz uma jogada.
        run Rollback()
        pause until eval len(jl_sombra["vagas"]) == 1
        assert screen "jl_sombra_tela"
        drag pos rw_jogos.centro_mesa("rolo_b") to pos rw_jogos.centro_parte(2) steps 8
        pause until eval len(jl_sombra["vagas"]) == 2
        run FileLoad("jl_prova", confirm=False)
        pause until screen "jl_sombra_tela"
        pause until eval len(jl_sombra["vagas"]) == 1
        assert eval sombra_estado(jl_sombra, 0) == "certa"
        run FileDelete("jl_prova", confirm=False)

    testcase convite_recusado:
        parameter convite = ["scene_15_shiu", "st_14_lampada", "favor_cineclube_sombras"]
        run Call(convite)
        advance until screen "choice" timeout 30
        # A segunda opção de cada convite deixa o jogo com a equipe.
        if eval convite == "scene_15_shiu":
            click "Deixar cada um achar o seu canto."
        if eval convite == "st_14_lampada":
            click "Deixar com Otávio."
        if eval convite == "favor_cineclube_sombras":
            click "Encerrar a sessão por aqui."
        pause until not screen "choice"
        advance until eval renpy.get_screen("say") is not None timeout 30
        assert eval jl_feitos == {} and not (jl_conq_shiu or jl_conq_lampada or jl_conq_sombra)

    # As cenas em volta dos jogos, com transições e movimento ligados.
    testcase cenas_em_volta:
        $ _preferences.transitions = 2
        $ _test.timeout = 20
        # O tempo livre da semana não faz parte deste teste.
        $ persistent.im_pular = True
        run Jump("scene_15_aniversario_surpresa")
        advance until screen "choice" timeout 30
        click "Fico responsável por comprar"
        advance until screen "choice" timeout 30
        click "Baixar uma playlist divertida"
        advance until "ninguém se escondeu" timeout 30
        pause 1.8
        if eval rw_jogos.CAPTURA:
            screenshot rw_jogos.foto("shiu_0_convite")
        advance until screen "choice" timeout 30
        if eval rw_jogos.CAPTURA:
            pause 0.5
            screenshot rw_jogos.foto("shiu_0_menu")
        click "Esconder a equipe com"
        pause until screen "jl_shiu_tela"
        click id "jl_equipe"
        click id "jl_olha_porta"
        click id "jl_olha_agua"
        pause until eval shiu_pronto(jl_shiu)
        click id "jl_chama"
        pause until screen "jl_shiu_escuro"
        click id "jl_continuar"
        pause until screen "jl_shiu_fim"
        click id "jl_continuar"
        advance until "olhei pra dentro" timeout 30
        if eval rw_jogos.CAPTURA:
            pause 0.5
            screenshot rw_jogos.foto("shiu_9_festa")

    testcase cenas_em_volta_startup:
        $ _preferences.transitions = 2
        $ _test.timeout = 20
        $ chosen_job = "startup"
        # Sem a ligação de Lorena, que toca na chegada.
        $ ligacoes["lorena_s4"] = "atendida"
        run Jump("st_14_comemoracao")
        advance until screen "choice" timeout 30
        click "Monto a playlist com o"
        advance until "O varal pisca" timeout 30
        if eval rw_jogos.CAPTURA:
            pause 0.8
            screenshot rw_jogos.foto("lampada_0_apagou")
        advance until "Eu só encostei" timeout 30
        if eval rw_jogos.CAPTURA:
            pause 1.8
            screenshot rw_jogos.foto("lampada_0_convite")
        advance until screen "choice" timeout 30
        click "Achar a lâmpada queimada com o time."
        pause until screen "jl_lampada_tela"
        click id "jl_equipe"
        pause until eval jl_lampada["passou"]
        click id "jl_segue"
        pause until eval jl_lampada["rodada"] == 1
        click id "jl_equipe"
        pause until eval jl_lampada["passou"]
        click id "jl_segue"
        pause until screen "jl_lampada_fim"
        click id "jl_continuar"
        advance until "Procurar defeito em programa" timeout 30
        if eval rw_jogos.CAPTURA:
            pause 1.8
            screenshot rw_jogos.foto("lampada_8_festa")
        # A volta para casa cita o número da lâmpada: o texto precisa abrir, não só o jogo.
        advance until screen "choice" timeout 30
        click "Ao time que me recebeu"
        advance until "as notas ficavam numa lata de biscoito" timeout 30
        advance until screen "choice" timeout 30
        click "Perguntar quanto deu a pizza"
        advance until "queimada na mesa, ao lado do notebook" timeout 30
        run Jump("rw_epi_quarto")
        advance until screen "epilogo_quarto" timeout 30
        if eval rw_jogos.CAPTURA:
            pause 1.0
            screenshot rw_jogos.foto("lampada_9_quarto")
