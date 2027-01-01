# Se o efeito é transparente fora dos vãos antes da composição, a câmera
# também não pode mover uma veneziana que esteja entre eles.
init python:
    def rw_vidro_fora(fundo):
        import pygame_sdl2 as pygame
        vivo = rw_movimento_ativo()
        vaos = VIDA_LUGARES[fundo]["vaos"]
        for efeito, modelo in zip(RW_VIVOS[vivo.arquivo], vivo.modelos):
            if efeito[0] != "vista":
                continue
            x, y, w, h = efeito[1]
            m, _, _, largura, altura, _ = modelo
            for t in (0., 4., 9., 13., 19., 26.):
                m.uniform("u_rw_tempo", t)
                renpy.display.render.invalidate(m)
                tela = renpy.render_to_surface(m, st=t, resize=True)

                iw, ih = tela.get_size()
                a = bytearray(tela.get_at((i,j))[3] for j in range(ih) for i in range(iw))
                for l, topo, r, teto, base, pe in vaos:
                    for i in range(iw):
                        u = (x + (i + .5) * w / iw - l) / (r - l)
                        if not 0 <= u <= 1:
                            continue
                        j0 = max(0, int(math.ceil((topo + u*(teto-topo) - y) * ih / h - .5)))
                        j1 = min(ih, int(math.floor((pe + u*(base-pe) - y) * ih / h - .5)) + 1)
                        if j1 > j0:
                            a[i+j0*iw:i+j1*iw:iw] = bytes(j1 - j0)
                if any(a):
                    print("VAZAMENTO", fundo, t, max(a))
                    return False
            return True
        return False

testsuite vidros:
    setup:
        $ _test.timeout = 30
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ hud_avisos_limpar()
    before testcase:
        $ _preferences.text_cps = 0
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ set_time(14, 0)
    teardown:
        $ _test.timeout = 5

    testcase madeira:
        parameter fundo = ["startup_coworking_chegada", "startup_coworking_parede", "casarao_reuniao_dia",
            "casarao_reuniao_mesa", "cafe_esquina_manha", "cafe_esquina_tarde"]
        $ rw_cena_nome = fundo
        run Jump("rw_cena_camera")
        pause until "Sem câmera."
        pause 0.3
        $ rw_antes = rw_vidro_fora(fundo)
        advance
        pause until "Uma cena."
        pause 0.3
        $ rw_depois = rw_vidro_fora(fundo)
        $ cam25_sai(t=0)
        assert eval rw_antes and rw_depois

    testcase parede:
        parameter fundo = ["escritorio_medica_mesa", "escritorio_medica", "torre_reuniao_mesa", "casarao_reuniao_mesa"]
        assert eval not any(e[0] == "projecao" for e in RW_VIVOS[RW_VIVOS_FUNDOS[fundo]])
