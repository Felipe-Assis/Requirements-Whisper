init python:
    def rw_luz_recorte(fundo):
        # Mede só a camada em exame. A iluminação da sala também muda na
        # parede, independentemente da luz das casas do outro lado do vidro.
        arte = RW_VIVOS_FUNDOS[fundo]
        vivo = rw_movimento_ativo()
        if isinstance(vivo, RwTelas):
            vivo = vivo.sala
        assert vivo.arquivo == arte, fundo
        acesos = []
        for efeito, modelo in zip(RW_VIVOS[arte], vivo.modelos):
            tipo, (x, y, w, h), imagens, dados = efeito
            if tipo != "cidade":
                continue
            assert w <= 24 and h <= 34
            m = modelo[0]
            n = 0
            for t in (0., 4., 9., 14., 19., 24., 29.):
                m.uniform("u_rw_tempo", t)
                renpy.display.render.invalidate(m)
                # Em janelas de poucos pixels a redução para 1080p mistura a
                # borda com a luz do centro. Confira o pixel físico do shader.
                tela = renpy.render_to_surface(m, st=t, resize=False)
                largura, altura = tela.get_size()
                for i in range(0, largura):
                    for j in range(0, altura):
                        r, g, b, a = tela.get_at((i, j))
                        if a < 12:
                            continue
                        n += 1
                        # Limite mais claro dentro do pixel que cobre a borda.
                        distancia = min((i+1)/largura, (largura-i)/largura,
                                        (j+1)/altura, (altura-j)/altura)
                        u = min(1., distancia / .14)
                        assert a <= round(255 * u*u*(3 - 2*u)) + 1, (fundo, t, i, j, largura, altura, a)
                        assert r >= b and r > 0
            acesos.append(n)
        print("RECORTE", fundo, acesos)
        return acesos and all(acesos)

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
        assert eval rw_movimento_ativo().modelos and not rw_movimento_ativo().falhou
        # À noite ainda se vê a luz da sala, sem projetar o sol da tarde.
        assert eval rw_movimento_ativo().automatico
        assert eval rw_movimento_ativo().luz_atual()[2] == (hora == 14)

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
        assert eval any(max(abs(a-b) for a,b in zip(cor, rw_vivo_b[x,y])) > 12 for (x,y),cor in rw_vivo_a.items() if x < 200 and 200 < y < 480)
        assert eval any(max(abs(a-b) for a,b in zip(cor, rw_vivo_b[x,y])) > 12 for (x,y),cor in rw_vivo_a.items() if x > 1200 and 200 < y < 480)

    testcase vitrine_do_cafe_com_camera:
        $ set_time(20, 0)
        $ rw_cena_nome = "cafe_esquina_noite"
        run Jump("rw_cena_camera")
        pause until "Sem câmera."
        advance
        pause until "Uma cena."
        pause 0.22
        assert eval cam25_camera
        # O piso fica atrás da fala. As janelas da rua não contam como luz da vitrine.
        $ rw_vitrine = {p: cor for p, cor in rw_vivo_pontos().items() if 190 <= p[0] <= 460 and 310 <= p[1] <= 440}
        pause 2.4
        $ rw_mexeu = rw_mede_plano("vitrine", rw_vitrine, True)
        $ cam25_sai(t=0)
        assert eval rw_mexeu

    testcase recorte:
        parameter fundo = ["campus_sala_noite", "cozinha_noite_mesa", "favor_republica_cozinha_noite",
            "cozinha_risoto_noite", "quarto_noite_mesa", "laboratorio_noite_ativo",
            "compasso_escritorio_janela_noite", "compasso_escritorio_telas_noite", "escritorio_noite_bancada",
            "cafe_esquina_noite"]
        $ rw_cena_nome = fundo
        run Jump("rw_cena_viva")
        pause until "Uma cena."
        pause 0.25
        assert eval rw_luz_recorte(fundo)
