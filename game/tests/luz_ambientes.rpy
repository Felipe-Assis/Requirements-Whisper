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
        $ rw_cena_nome = "sala_arquivo_mesa"
        run Jump("rw_cena_viva")
        pause until "Uma cena."
        pause 0.3
        if eval hora == 14:
            assert eval rw_movimento_ativo().modelos and not rw_movimento_ativo().falhou
        else:
            assert eval rw_movimento_ativo() is None

    testcase luz_presa_ao_fundo:
        parameter fundo = ["escritorio_medica_mesa", "startup_coworking_parede", "laboratorio_noite_ativo"]
        $ rw_vivo_fundo = fundo
        $ rw_cena_nome = fundo
        run Jump("rw_cena_viva")
        pause until "Uma cena."
        pause 0.3
        assert eval rw_movimento_ativo().modelos and not rw_movimento_ativo().falhou
        $ rw_vivo_a = rw_vivo_pontos()
        pause 1.5
        $ rw_vivo_b = rw_vivo_pontos()
        $ rw_vivo_mexeu = rw_vivo_fora(rw_vivo_a, rw_vivo_b)
        assert eval rw_vivo_mexeu[0] > 0 and rw_vivo_mexeu[1] == 0
        $ renpy.scene()
        assert eval rw_movimento_ativo() is None

    testcase racks_sem_o_computador_da_frente:
        $ rw_cena_nome = "sala_servidores_neide"
        run Jump("rw_cena_viva")
        pause until "Uma cena."
        pause 0.8
        $ rw_vivo_a = rw_vivo_pontos()
        pause 1.9
        $ rw_vivo_b = rw_vivo_pontos()
        assert eval any(max(abs(a-b) for a,b in zip(cor, rw_vivo_b[x,y])) > 12 for (x,y),cor in rw_vivo_a.items() if (x < 200 or x > 1200) and 200 < y < 480)
