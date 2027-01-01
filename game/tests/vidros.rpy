# O alfa marca deslocamento das folhas. O céu só soma luz.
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

    def rw_ceu_inteiro(fundo):
        # A textura branca força a nuvem cheia. Vermelho indica céu
        # sem luz a mais de dois pixels do limite do quadro.
        arquivo = RW_VIVOS_FUNDOS[fundo]
        _, onde, _, valores = next(e for e in RW_VIVOS[arquivo] if e[0] == "vista")
        m = Model(size=onde[2:]).shader("rw.confere_ceu")
        m.texture(Image(arquivo)).texture(Solid("#fff"))
        m.uniform("u_rw_onde", tuple(map(float, onde))).uniform("u_rw_tempo", 19.)
        for chave, valor in valores.items():
            m.uniform("u_rw_" + chave, valor)
        tela = renpy.render_to_surface(m, resize=True)
        w, h = tela.get_size()
        return not any(tela.get_at((i,j))[0] for j in range(h) for i in range(w))

init 2 python:
    renpy.register_shader("rw.confere_ceu", private_uniforms=True,
        variables=RW_VIVO_VARIAVEIS, fragment_functions=RW_VIVO_FUNCOES,
        vertex_200="""v_tex_coord = a_position.xy / u_model_size;""",
        fragment_300="""
            vec2 p = u_rw_onde.xy + v_tex_coord * u_rw_onde.zw;
        """ + RW_VIVO_EFEITOS["vista"] + """
            vec2 dist = min(v_tex_coord, 1. - v_tex_coord) * u_rw_onde.zw;
            bool azul = c.b > .83 && c.b - c.r > .15 && c.g - c.r > .05;
            bool corte = azul && min(dist.x, dist.y) > 2. && gl_FragColor.r < .5/255.;
            gl_FragColor = vec4(float(corte), 0., 0., 1.);
        """)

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
        $ _test.timeout = 45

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

    testcase ceu:
        parameter fundo = ["escritorio_medica_mesa", "escritorio_medica", "casarao_reuniao_dia",
            "casarao_reuniao_mesa", "torre_reuniao_mesa", "central_atendimento_baia",
            "startup_coworking_chegada", "startup_coworking_parede", "escritorio_manha_quadro",
            "sala_reunioes_tarde"]
        assert eval rw_ceu_inteiro(fundo)
        pause 0.01
