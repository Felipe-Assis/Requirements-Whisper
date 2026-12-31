# Quadros da triagem (st_06) e da arquitetura (scene_14): o desenho segue o que
# a cena já gravou e a leitura é opcional, sem mexer em decisões ou registros.
init python:
    def rw_qc_cap(nome):
        import os
        pasta = os.environ.get("RW_INSPECAO_DIR", "X:/dev-tmp/requirements-whisper/run_ea8dd1f78626-demais-levas/qua/capturas")
        return "%s/%s%s.png" % (pasta, nome, "_maior" if persistent.texto_maior else "")

    def rw_qc_estado():
        return (set(store.registros), dict(store.aprendizagem), set(store.st_decisoes))

testsuite quadros_cena:
    before testcase:
        python hide:
            renpy._rw_qc_prefs = (persistent.texto_maior, _preferences.text_cps)
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps = renpy._rw_qc_prefs
            del renpy._rw_qc_prefs

    testcase quadro_st06_cartoes_por_etapa:
        # Nenhum cartão antes da revisão; a exclusão ganha o alfinete só na foto.
        assert eval quadro_st06_cartoes(0) == [[], [], [], []]
        assert eval [len(c) for c in quadro_st06_cartoes(1)] == [1, 0, 0, 0]
        assert eval [len(c) for c in quadro_st06_cartoes(3)] == [1, 1, 3, 1]
        assert eval [len(c) for c in quadro_st06_cartoes(4)] == [2, 1, 4, 2]
        assert eval not quadro_st06_cartoes(4)[0][0]["fixado"]
        assert eval quadro_st06_cartoes(QUADRO_ST06_FOTO)[0][0]["fixado"]

    testcase quadro_s14_le_arquitetura_e_acordo:
        $ flag_arquitetura = "hibrido"
        $ s14_acordo_escopo = ""
        assert eval quadro_s14_resumo("caixas")["nome"] is None
        assert eval quadro_s14_resumo("escolha")["nome"] == "Híbrido"
        assert eval len(quadro_s14_resumo("escolha")["passos"]) == 2
        assert eval "plano de migração" in quadro_s14_resumo("acordo")["depois"]
        $ s14_acordo_escopo = "base_primeiro"
        assert eval "Adeus Cigarro" in quadro_s14_resumo("acordo")["depois"]
        $ s14_acordo_escopo = "investigar_agora"
        assert eval "primeira entrega" in quadro_s14_resumo("acordo")["depois"]

    testcase st06_parede_muda_e_leitura_e_opcional:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        run Jump("st_06_classificacao")
        advance until screen "choice"
        assert eval renpy.showing("quadro_cena") and quadro_cena_etapa == 0
        # O menu cobre a leitura; a escolha segue como antes.
        assert eval renpy.get_widget("quadro_cena_overlay", "quadro_cena_ler") is None
        click "Funcional: é um comportamento que o app executa."
        advance until eval quadro_cena_etapa == 1
        advance
        assert eval renpy.get_widget("quadro_cena_overlay", "quadro_cena_ler") is not None
        $ rw_qc_antes = rw_qc_estado()
        click id "quadro_cena_ler"
        assert eval renpy.get_widget("quadro_cena_overlay", "quadro_cena_painel") is not None
        screenshot rw_qc_cap("st06_parede_aberta")
        assert eval rw_qc_estado() == rw_qc_antes
        keysym "K_ESCAPE"
        assert eval renpy.get_widget("quadro_cena_overlay", "quadro_cena_painel") is None
        assert not screen "save"
        screenshot rw_qc_cap("st06_cena")
        # Etapa mais cheia: a altura do painel precisa caber acima da fala.
        $ quadro_cena_mostrar("st06", QUADRO_ST06_FOTO)
        pause 0.2
        click id "quadro_cena_ler"
        assert eval renpy.get_widget("quadro_cena_overlay", "quadro_cena_painel") is not None
        screenshot rw_qc_cap("st06_foto_aberta")
        assert eval rw_qc_estado() == rw_qc_antes

    testcase s14_quadro_segue_a_escolha:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "saude"
        run Jump("scene_14_discussao_arquitetura")
        advance until screen "choice"
        assert eval renpy.showing("quadro_cena") and quadro_cena_etapa == "caixas"
        click "Eu iria de microsserviços, pensando em como o sistema vai crescer depois."
        advance until eval quadro_cena_etapa == "escolha"
        advance
        click id "quadro_cena_ler"
        assert eval renpy.get_widget("quadro_cena_overlay", "quadro_cena_painel") is not None
        screenshot rw_qc_cap("s14_quadro_aberto")
        click id "quadro_cena_ler"
        screenshot rw_qc_cap("s14_cena")
