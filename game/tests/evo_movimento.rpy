label rw_teste_evo_movimento:
    $ amizade_st_mentora = 3
    $ persistent.vida_movimento = True
    $ _preferences.transitions = 2
    $ rw_movimento_iniciar()
    "Antes de movimento."
    $ rw_movimento_pausar("escolha", 1.0)
    "Depois de movimento."
    return

testsuite evo_movimento:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    testcase versao_leve_acha_as_particulas:
        # A versão do navegador troca estes trechos por texto. Se sumirem do shader, ela volta a soltar tudo sem avisar.
        assert eval (renpy.variant("web") or all(t in RW_VIVO_EFEITOS[e] for e, t in (("chuva", " + rw_gota(n + vec2(0.11, 0.6), 24.0, 0.034, t) * 0.7"), ("confete", "i < 9"), ("poeira", "142.0"))))

    testcase salvar_carregar_voltar:
        run Jump("rw_teste_evo_movimento")
        pause until "Antes de movimento."
        advance until "Depois de movimento."
        assert eval abs(rw_movimento_tempo(4.0) - 1.075) < 0.0001
        run FileSave("evo_movimento", confirm=False)
        run Rollback()
        pause until "Antes de movimento."
        assert eval rw_movimento_tempo(4.0) == 4.0
        assert eval amizade_st_mentora == 3
        run FileLoad("evo_movimento", confirm=False)
        pause until "Depois de movimento."
        assert eval abs(rw_movimento_tempo(4.0) - 1.075) < 0.0001
        assert eval amizade_st_mentora == 3
        run FileDelete("evo_movimento", confirm=False)
        assert eval not rw_movimento_pausar("escolha", 4.0)
        $ _preferences.transitions = 0

    testcase pausa_sobreposta_e_retomada:
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        python:
            for motivo in ("escolha", "bancada", "leitura", "mensagem", "atividade", "comparacao"):
                rw_movimento_iniciar()
                assert rw_movimento_pausar(motivo, 1)
                assert 1 < rw_movimento_tempo(1.05) < 1.05
                assert rw_movimento_pausar("dramatica", 1.5)
                parado = rw_movimento_tempo(2)
                assert rw_movimento_retomar(motivo, 2)
                assert rw_movimento_tempo(10) == parado
                assert rw_movimento_retomar("dramatica", 10)
                assert not rw_movimento_retomar("dramatica", 10)
                assert parado < rw_movimento_tempo(10.05) < parado + 0.05
                assert abs(rw_movimento_tempo(11) - 2) < 0.0001
            rw_movimento_iniciar()
            rw_movimento_pausar("escolha", 0)
            meio = rw_movimento_tempo(0.07)
            rw_movimento_retomar("escolha", 0.07)
            assert rw_movimento_tempo(0.07) == meio
            rw_movimento_iniciar()
            assert rw_movimento_tempo(0) == 0

    testcase arte_original:
        $ _preferences.transitions = 2
        $ persistent.vida_movimento = False
        assert eval rw_movimento_tempo(1) is None and rw_movimento_tempo(20) is None
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 0
        assert eval rw_movimento_tempo(2) is None
