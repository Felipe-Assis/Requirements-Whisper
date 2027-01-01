# A tarde das tintas e os looks do encontro: quem recebe o chamado, o jogo por mouse e teclado, a cor que
# vale para o resto da história e a roupa dela, da chegada ao beijo.
init 31 python in rw_tintas:
    from store import *
    import store

    CAPTURA = bool(__import__("os").environ.get("RW_NAMORO_CAPTURA"))

    def base(cor=None, pontos=6.0):
        store.rw_namoro.base("saude", semana=4, pontos=pontos)
        store.tintas_feita, store.tintas_convites, store.tintas_cor = False, 0, cor

    def opcao(cor):
        return next(i for i, c in enumerate(store.rw_namoro_menu()) if c.endswith(cor))

    def tela():
        return renpy.get_screen("joice_tintas_tela").scope["m"]

    def teste_quando_cabe():
        base()
        assert tintas_pode()
        for nome, valor in (("tintas_feita", True), ("tintas_convites", 2), ("amizade_joice", 3.5), ("joice_conhecida", False)):
            antes = getattr(store, nome)
            setattr(store, nome, valor)
            assert not tintas_pode(), nome
            setattr(store, nome, antes)
        # Com 10 de afinidade e sem convite ainda cabe; com o encontro marcado, não.
        store.amizade_joice = 10.0
        assert tintas_pode() and encontro_marcar("praca", "sabado_tarde") and not tintas_pode()

    def teste_misturas():
        assert set(TINTAS_PEDIDAS) <= set(c for c, _f in TINTAS_MISTURAS.values())
        m = tintas_nova()
        for a in TINTAS_TUBOS:
            for b in TINTAS_TUBOS:
                m["gotas"] = []
                tintas_gota(m, a)
                tintas_gota(m, b)
                saiu = tintas_resultado(m)
                assert (saiu is None) == (a == b) == m["repetiu"], (a, b)
                assert saiu is None or (saiu[0] in TINTAS_NOMES and tintas_tom(saiu[0])), (a, b)
        # O terceiro tubo começa outra mistura.
        m = tintas_nova()
        for t in ("azul", "amarelo", "vermelho"):
            tintas_gota(m, t)
        assert m["gotas"] == ["vermelho"] and m["feitas"] == ["verde"]

    def teste_cor_e_look():
        base()
        assert joice_cor() is None and encontro_look() == "preto"
        for cor in ("amarelo", "vermelho", "azul", "rosa", "marrom"):
            store.tintas_cor = cor
            assert joice_cor() == encontro_look() == cor and "lapis" in encontro_objetos()
            assert ENCONTRO_CORES[cor] and atelie_rgb(tintas_tom(cor))
        # A tarde das tintas vale mais; sem resposta nela, fica a do ateliê.
        store.rw_namoro.concluir("pagina_joice", 4, {"cor_sua": "azul"})
        assert joice_cor() == "marrom"
        store.tintas_cor = None
        assert joice_cor() == "azul"
        # Quem disse marrom começa o ateliê com marrom na tigela, mesmo sem esse tubo lá.
        for cor, tom in [(k, c) for k, _n, c in ATELIE_TINTAS if k in ENCONTRO_CORES] + [("marrom", tintas_tom("marrom"))]:
            store.rw_namoro.concluir("pagina_joice", 4, {"cor_sua": cor})
            assert atelie_mesa_nova("bruxa_lua")["cor"] == tom, cor

    def teste_arte_completa():
        """Todo look tem as três poses e uma ilustração própria em cada programa e no "sim"."""
        usadas = []
        for look, dados in ENCONTRO_LOOKS.items():
            for estado in ("neutral", "positive", "thinking"):
                assert renpy.has_image("joice %s_%s" % (dados["roupa"], estado), exact=True), (look, estado)
            for base_cg in [p["cg"] for p in ENCONTRO_PROGRAMAS.values()] + ["encontro_sim"]:
                assert encontro_cg(base_cg, look), (look, base_cg)
                usadas.append(encontro_cg(base_cg, look))
        assert len(usadas) == len(set(usadas)) == 42, usadas
        assert set(usadas) == set(c for c in CGS if CGS[c]["momento"] in ("encontro_joice", "encontro_sim"))
        assert encontro_cg("encontro_inexistente", "azul") is None

label rw_tintas_cena:
    call joice_tintas from _rw_tintas_cena
    "Fim do teste das tintas."
    return

label rw_tintas_semana:
    call encontro_do_fim_de_semana(4) from _rw_tintas_semana
    "Fim do teste da semana 4."
    return

testsuite joice_tintas:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
            renpy._rw_ti_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_ti_prefs
            del renpy._rw_ti_prefs

    testcase quando_cabe:
        $ rw_tintas.teste_quando_cabe()

    testcase edson_guarda_lugar_na_oito:
        # Na sexta da semana 8, a mensagem de Edson chega mais tarde e sem perguntar se cabe.
        $ rw_tintas.base(pontos=4)
        $ chosen_job, agenda_semana_atual, im_semana_atual, rw_conversas = "corporativo", 8, 8, {}
        $ im_fim = (18, 0)
        assert eval tintas_na_sexta(8)
        $ recados_entregar("jogos_joice")
        assert eval tintas_pode() and recados_cabe() and not tintas_na_sexta(8)

    testcase misturas:
        $ rw_tintas.teste_misturas()

    testcase cor_e_look:
        $ rw_tintas.teste_cor_e_look()

    testcase arte_completa:
        $ rw_tintas.teste_arte_completa()

    # Mouse, nos dois tamanhos de texto. A cor respondida fica, e a hora da semana não anda.
    testcase mistura_com_o_mouse_e_responde:
        parameter caso = [("Amarelo", "amarelo", False), ("Vermelho", "vermelho", True), ("Azul", "azul", False), ("Rosa", "rosa", False), ("Marrom", "marrom", True)]
        $ persistent.texto_maior = caso[2]
        $ rw_tintas.base()
        $ renpy._rw_ti_hora = (game_hour, game_minute, show_clock, disponivel_joice)
        $ renpy.pop_call()
        run Jump("rw_tintas_cena")
        advance until screen "choice" timeout 30
        if eval rw_tintas.CAPTURA:
            pause 0.8
            screenshot rw_insp.cap("ti_mensagem", caso[2])
        click "Ir para a sala de estudo"
        advance until screen "joice_tintas_tela" timeout 30
        click id "tintas_tubo_amarelo"
        pause 0.2
        click id "tintas_tubo_azul"
        pause 0.2
        assert eval rw_tintas.tela()["feitas"] == ["verde"]
        if eval rw_tintas.CAPTURA:
            pause 0.4
            screenshot rw_insp.cap("ti_tigela", caso[2])
        click id "tintas_tubo_amarelo"
        pause 0.2
        click id "tintas_tubo_vermelho"
        pause 0.2
        click id "tintas_tubo_vermelho"
        pause 0.2
        click id "tintas_tubo_branco"
        pause 0.2
        assert eval rw_tintas.tela()["feitas"] == ["verde", "laranja", "rosa"]
        if eval rw_tintas.CAPTURA:
            pause 0.4
            screenshot rw_insp.cap("ti_pronta", caso[2])
        click "Limpar os pincéis"
        advance until screen "choice" timeout 30
        if eval rw_tintas.CAPTURA:
            pause 0.8
            screenshot rw_insp.cap("ti_cor", caso[2])
        $ renpy._rw_ti_opcao = rw_tintas.opcao(caso[0])
        click id ("choice_opcao_%d" % renpy._rw_ti_opcao)
        advance until screen "choice" timeout 30
        assert eval tintas_cor == joice_cor() == caso[1]
        click "Pra que você quer saber?"
        advance until "Fim do teste das tintas." timeout 30
        assert eval (game_hour, game_minute, show_clock, disponivel_joice) == renpy._rw_ti_hora and tintas_feita and not tintas_pode()

    # Teclado: o foco anda pelos tubos e Enter usa o tubo; Esc deixa com Joice sem perder a conversa.
    testcase teclado_e_deixar_com_joice:
        $ rw_tintas.base()
        $ renpy.pop_call()
        run Jump("rw_tintas_cena")
        advance until screen "choice" timeout 30
        click "Ir para a sala de estudo"
        advance until screen "joice_tintas_tela" timeout 30
        python hide:
            alvo = renpy.get_widget("joice_tintas_tela", "tintas_tubo_azul")
            renpy.set_focus("joice_tintas_tela", "tintas_tubo_azul")
        pause 0.3
        keysym "K_RETURN"
        pause 0.3
        assert eval rw_tintas.tela()["gotas"] == ["azul"]
        keysym "K_LEFT"
        pause 0.2
        keysym "K_RETURN"
        pause 0.3
        assert eval rw_tintas.tela()["gotas"] == ["azul", "vermelho"]
        keysym "K_ESCAPE"
        advance until screen "choice" timeout 30
        click "Não sei escolher uma só"
        advance until "Fim do teste das tintas." timeout 30
        assert eval tintas_cor is None and tintas_feita and encontro_look() == "preto"

    # Quem já respondeu no ateliê não ouve a pergunta de novo.
    testcase nao_pergunta_duas_vezes:
        $ rw_tintas.base()
        $ rw_namoro.concluir("pagina_joice", 4, {"cor_sua": "rosa"})
        $ renpy.pop_call()
        run Jump("rw_tintas_cena")
        advance until screen "choice" timeout 30
        click "Ir para a sala de estudo"
        advance until screen "joice_tintas_tela" timeout 30
        keysym "K_ESCAPE"
        advance until screen "choice" timeout 30
        assert eval rw_namoro_menu() == ["Você lembrou.", "O que você vai fazer com ele?", "Mudei de ideia desde aquele dia."]
        click "Você lembrou."
        advance until "Fim do teste das tintas." timeout 30
        assert eval joice_cor() == encontro_look() == "rosa" and tintas_cor is None

    # Quem respondeu no ateliê pode trocar, inclusive pelo marrom, que lá não existe, ou ficar com a mesma.
    testcase troca_a_cor_do_atelie:
        parameter caso = [("Marrom", "marrom"), ("Pensando bem, fica a mesma", "rosa")]
        $ rw_tintas.base()
        $ rw_namoro.concluir("pagina_joice", 4, {"cor_sua": "rosa"})
        $ renpy.pop_call()
        run Jump("rw_tintas_cena")
        advance until screen "choice" timeout 30
        click "Ir para a sala de estudo"
        advance until screen "joice_tintas_tela" timeout 30
        click id "tintas_tubo_azul"
        pause 0.2
        click id "tintas_tubo_marrom"
        pause 0.2
        assert eval rw_tintas.tela()["feitas"] == ["cinza"]
        keysym "K_ESCAPE"
        advance until screen "choice" timeout 30
        click "Mudei de ideia desde aquele dia."
        advance until screen "choice" timeout 30
        assert eval len(rw_namoro_menu()) == 6 and "Não sei escolher uma só" not in rw_namoro_menu()
        if eval rw_tintas.CAPTURA:
            pause 0.8
            screenshot rw_insp.cap("ti_troca_" + caso[1])
        $ renpy._rw_ti_opcao = rw_tintas.opcao(caso[0])
        click id ("choice_opcao_%d" % renpy._rw_ti_opcao)
        advance until eval renpy.get_screen("choice") or _last_say_what == "Fim do teste das tintas." timeout 30
        assert eval joice_cor() == encontro_look() == caso[1]
        if screen "choice":
            click "Pra que você quer saber?"
        advance until "Fim do teste das tintas." timeout 30
        assert eval joice_cor() == caso[1] and favor_historia_valor("pagina_joice", "cor_sua") == "rosa"

    # Recusar uma vez deixa mais um chamado, noutra sexta; duas encerram, sem tirar nada.
    testcase recusar_nao_tranca:
        $ rw_tintas.base()
        $ renpy.pop_call()
        run Jump("rw_tintas_semana")
        advance until screen "choice" timeout 30
        click "Dizer que hoje não dá"
        advance until "Fim do teste da semana 4." timeout 30
        assert eval not tintas_pode() and tintas_convites == 1 and amizade_joice == 6.0
        $ im_semana_atual = 5
        assert eval tintas_pode()
        run Jump("rw_tintas_semana")
        advance until screen "choice" timeout 30
        click "Dizer que hoje não dá"
        advance until "Fim do teste da semana 4." timeout 30
        assert eval not tintas_pode() and encontro_look() == "preto"

    # A última semana já passou da sexta: o epílogo não volta a ela para oferecer as tintas.
    testcase epilogo_nao_volta_para_sexta:
        parameter caso = [("saude", None, (14, 0)), ("startup", "quinta", (22, 0)), ("corporativo", None, (19, 10))]
        $ rw_tintas.base()
        $ chosen_job, im_semana_atual = caso[0], 8
        $ rw_tempo_dia(caso[1])
        $ set_time(*caso[2])
        assert eval tintas_pode()
        $ renpy.pop_call()
        run Jump("rw_namoro_fim")
        advance until "Fim do teste da última ocasião." timeout 30
        assert eval tintas_convites == 0 and not papo_entregue("joice", "chega:joice_tintas1")

# Cada cor em um programa, da chegada ao beijo; sem resposta, casual preto.
testsuite looks_do_encontro:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
            renpy._rw_ti_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_ti_prefs
            del renpy._rw_ti_prefs

    testcase da_chegada_ao_beijo:
        parameter caso = [(None, "praca"), ("amarelo", "cinema"), ("vermelho", "orla_noite"), ("azul", "mostra"), ("rosa", "casa"), ("marrom", "orla"), ("marrom", "cinema")]
        $ rw_tintas.base(caso[0], pontos=10.0)
        $ rw_namoro.historico("presente")
        $ favores_dados["pagina_joice"]["escolhas"].pop("cor_sua")
        $ renpy._rw_ti_look = caso[0] or "preto"
        $ encontro_marcado = {"programa": caso[1], "hora": ENCONTRO_PROGRAMAS[caso[1]]["horas"][0], "objeto": "nada", "semana": 4}
        $ renpy.pop_call()
        run Jump("rw_namoro_encontro")
        pause until eval renpy.showing("joice")
        assert eval renpy.get_attributes("joice")[0] == ENCONTRO_LOOKS[renpy._rw_ti_look]["roupa"] + "_neutral"
        pause 1.6
        if eval rw_tintas.CAPTURA:
            screenshot rw_insp.cap("lk_chegada_" + renpy._rw_ti_look)
        advance until eval getattr(store, "er_fala", None) and _last_say_what == "[er_fala]" timeout 30
        assert eval er_fala == finais_txt(ENCONTRO_LOOKS[renpy._rw_ti_look]["fala"])
        advance until screen "choice" timeout 30
        assert eval renpy.get_attributes("joice")[0] == ENCONTRO_LOOKS[renpy._rw_ti_look]["roupa"] + "_thinking"
        if eval rw_tintas.CAPTURA:
            pause 1.0
            screenshot rw_insp.cap("lk_lembranca_" + renpy._rw_ti_look)
        click id "choice_opcao_0"
        advance until screen "choice" timeout 30
        click id "choice_opcao_0"
        advance until screen "choice" timeout 30
        click id "choice_opcao_0"
        advance until screen "choice" timeout 30
        click id "choice_opcao_0"
        advance until screen "choice" timeout 30
        assert eval cg_ativa == encontro_cg(ENCONTRO_PROGRAMAS[caso[1]]["cg"], renpy._rw_ti_look)
        click "Quero namorar você."
        advance until screen "choice" timeout 30
        assert eval cg_ativa == encontro_cg("encontro_sim", renpy._rw_ti_look)
        if eval rw_tintas.CAPTURA:
            pause 0.8
            screenshot rw_insp.cap("lk_sim_" + renpy._rw_ti_look)
        click id "choice_opcao_0"
        # No ponto de ônibus, a mesma roupa na pose e nos dois quadros do beijo.
        advance until screen "choice" timeout 30
        assert eval namorando() and encontros_feitos[-1]["look"] == renpy._rw_ti_look
        assert eval renpy.get_attributes("joice")[0].startswith(ENCONTRO_LOOKS[renpy._rw_ti_look]["roupa"] + "_")
        if eval rw_tintas.CAPTURA:
            pause 0.8
            screenshot rw_insp.cap("lk_ponto_" + renpy._rw_ti_look)
        click id "choice_opcao_0"
        advance until screen "choice" timeout 30
        click "Posso te beijar?"
        advance until eval "beijo curto" in _last_say_what timeout 60
        assert eval cg_ativa == BEIJO_CGS[ENCONTRO_LOOKS[renpy._rw_ti_look]["roupa"]]
        if eval rw_tintas.CAPTURA:
            screenshot rw_insp.cap("lk_beijo_" + renpy._rw_ti_look)
        advance until eval "Errei o" in _last_say_what timeout 30
        assert eval cg_ativa == BEIJO_CGS[ENCONTRO_LOOKS[renpy._rw_ti_look]["roupa"]] + "_abertos"

    testcase mesma_roupa_no_segundo_encontro:
        $ rw_tintas.base("vermelho", pontos=10.0)
        python hide:
            store.encontro_marcado = {"programa": "praca", "hora": "sabado_tarde", "objeto": "nada", "semana": 4}
            assert encontro_encerrar("calma", []) and encontro_marcar("orla", "sabado_tarde")
        $ renpy.pop_call()
        run Jump("rw_namoro_encontro")
        advance until eval "Da outra vez deu sorte" in _last_say_what timeout 30
        assert eval renpy.get_attributes("joice")[0].startswith("vermelho_")
