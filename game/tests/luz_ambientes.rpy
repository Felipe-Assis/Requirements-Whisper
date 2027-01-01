init python:
    def rw_luz_recorte(fundo):
        # Mede só a camada em exame. A iluminação da sala também muda na
        # parede, independentemente da luz das casas do outro lado do vidro.
        arte = RW_VIVOS_FUNDOS[fundo]
        vivo = rw_movimento_ativo()
        acesos = []
        for efeito, modelo in zip(RW_VIVOS[arte], vivo.modelos):
            tipo, (x, y, w, h), imagens, dados = efeito
            if tipo not in ("cidade", "projecao"):
                continue
            if tipo == "cidade":
                assert w <= 24 and h <= 34
            else:
                assert y >= (349 if fundo.endswith("_mesa") else 396)
            m, _, _, largura, altura, _ = modelo
            n = 0
            for t in (0., 4., 9., 14., 19., 24., 29.):
                m.uniform("u_rw_tempo", t)
                renpy.display.render.invalidate(m)
                tela = renpy.render_to_surface(m, st=t, resize=True)
                for i in range(0, largura, 4 if tipo == "projecao" else 1):
                    for j in range(0, altura, 4 if tipo == "projecao" else 1):
                        r, g, b, a = tela.get_at((i, j))
                        if a < 12:
                            continue
                        n += 1
                        if tipo == "cidade":
                            assert ((i+.5)/largura-.5)**2 + ((j+.5)/altura-.5)**2 <= .26
                            assert r >= b and r > 0
                        else:
                            # A parede azul entre as faixas tem o vermelho abaixo do azul.
                            assert r + 1 >= b, (fundo, t, i, j, r, g, b, a, tela.get_size(), largura, altura)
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

    testcase recorte:
        parameter fundo = ["campus_sala_noite", "cozinha_noite_mesa", "favor_republica_cozinha_noite",
            "cozinha_risoto_noite", "quarto_noite_mesa", "laboratorio_noite_ativo",
            "compasso_escritorio_janela_noite", "compasso_escritorio_telas_noite", "escritorio_noite_bancada",
            "cafe_esquina_noite", "escritorio_medica_mesa", "escritorio_medica"]
        $ rw_cena_nome = fundo
        run Jump("rw_cena_viva")
        pause until "Uma cena."
        pause 0.25
        assert eval rw_luz_recorte(fundo)
