testsuite zz_cafe:
    setup:
        $ _test.timeout = 60
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ hud_avisos_limpar()
    testcase camera_no_cafe:
        parameter vez = list(range(12))
        $ _preferences.text_cps = 0
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ set_time(20, 0)
        $ rw_cena_nome = "cafe_esquina_noite"
        run Jump("rw_cena_camera")
        pause until "Sem câmera."
        advance
        pause until "Uma cena."
        pause 0.22
        $ rw_plano_antes = rw_vivo_pontos()
        $ rw_conta = []
        pause 0.8
        $ rw_conta.append(rw_mede_plano("cafe", rw_plano_antes, True))
        pause 0.8
        $ rw_conta.append(rw_mede_plano("cafe", rw_plano_antes, True))
        pause 0.8
        $ rw_conta.append(rw_mede_plano("cafe", rw_plano_antes, True))
        $ cam25_sai(t=0)
        assert eval any(rw_conta)

    testcase movimento:
        parameter fundo = ["cafe_esquina_noite", "favor_cine_sala_escura", "favor_cine_sala_escura_noite", "favor_cine_sala_escura_publico"]
        $ _preferences.text_cps = 0
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ set_time(20 if "noite" in fundo else 14, 0)
        $ rw_cena_nome = fundo
        run Jump("rw_cena_viva")
        pause until "Uma cena."
        pause 0.18
        $ z_antes = rw_movimento_ativo()
        $ print("FUNDO", fundo, type(z_antes), z_antes.arquivo)
        screenshot rw_insp.cap(fundo + "_normal")
        assert eval im_animacoes_ligadas() and renpy.showing("bg " + fundo)
        $ rw_plano_antes = rw_vivo_pontos()
        pause 0.8
        $ rw_plano_mexeu = rw_mede_plano(fundo, rw_plano_antes, False)
        # A luz pode estar no ponto de virada: espere mais antes de dizer que a cena parou.
        if eval not rw_plano_mexeu:
            pause 1.6
            $ rw_plano_mexeu = rw_mede_plano(fundo, rw_plano_antes, False)
        assert eval rw_plano_mexeu
        run Jump("rw_cena_camera")
        pause until "Sem câmera."
        advance
        pause until "Uma cena."
        pause 0.22
        assert eval cam25_camera
        $ print("MESMO OBJETO", fundo, rw_movimento_ativo() is z_antes, type(rw_movimento_ativo()), rw_movimento_ativo().arquivo)
        screenshot rw_insp.cap(fundo + "_camera")
        $ rw_plano_antes = rw_vivo_pontos()
        pause 0.8
        $ rw_plano_mexeu = rw_mede_plano(fundo, rw_plano_antes, True)
        if eval not rw_plano_mexeu:
            pause 1.6
            $ rw_plano_mexeu = rw_mede_plano(fundo, rw_plano_antes, True)
        $ print("MEDIDA 0.8 OU 2.4", fundo, rw_plano_mexeu)
        pause 2.4
        $ rw_mede_plano(fundo, rw_plano_antes, "extra")
        $ cam25_sai(t=0)
        assert eval rw_plano_mexeu

