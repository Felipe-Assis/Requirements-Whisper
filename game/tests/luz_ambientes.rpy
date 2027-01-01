# O arquivo troca de arte sem trocar o nome do fundo.
testsuite luz_ambientes:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ hud_avisos_limpar()
        $ _preferences.text_cps = 0

    testcase luz_da_hora:
        parameter hora = [14, 20]
        $ set_time(hora, 0)
        $ rw_vivo_fundo = "sala_arquivo_mesa"
        run Jump("rw_vivo_cena")
        pause until "Um café."
        pause 0.3
        if eval hora == 14:
            assert eval rw_movimento_ativo().modelos and not rw_movimento_ativo().falhou
        else:
            assert eval rw_movimento_ativo() is None

    testcase luz_presa_ao_fundo:
        parameter fundo = ["escritorio_medica_mesa", "startup_coworking_parede", "laboratorio_noite_ativo"]
        $ rw_vivo_fundo = fundo
        run Jump("rw_vivo_cena")
        pause until "Um café."
        pause 0.3
        assert eval rw_movimento_ativo().modelos and not rw_movimento_ativo().falhou
        $ rw_vivo_a = rw_vivo_pontos()
        pause 1.5
        $ rw_vivo_b = rw_vivo_pontos()
        $ rw_vivo_mexeu = rw_vivo_fora(rw_vivo_a, rw_vivo_b)
        assert eval rw_vivo_mexeu[0] > 0 and rw_vivo_mexeu[1] == 0
        $ renpy.scene()
        assert eval rw_movimento_ativo() is None
