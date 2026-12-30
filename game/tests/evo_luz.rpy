init python:
    def evo_foco(tag):
        d = renpy.game.context().scene_lists.get_displayable_by_tag("master", tag)
        while isinstance(d, renpy.display.motion.Transform):
            if d.shader == "rw.luz":
                return d
            d = d.child
        return None

label evo_luz_saida:
    scene bg startup_terraco_noite
    show st_ceo neutral at st_lugar("perto")
    show st_mobile neutral at st_lugar("caixa")
    $ renpy.pause(.15, hard=True)
    $ evo_saindo = evo_foco("st_ceo")
    $ evo_anterior = evo_foco("st_mobile")
    scene bg startup_coworking_noite
    show st_mobile neutral at st_lugar("meio")
    with Dissolve(.35)
    "No casarão."
    return

label evo_luz_trocas:
    scene bg startup_terraco_noite
    show st_ceo neutral at st_lugar("perto")
    show st_mobile neutral at st_lugar("caixa")
    st_mobile "No terraço."
    show st_ceo thinking
    st_ceo "Outra pose."
    show bg startup_coworking_noite
    st_ceo "No casarão."
    show bg startup_coworking_aberto
    $ config.skipping = None
    st_ceo "De manhã."
    return

testsuite evo_luz:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    testcase acompanha_o_plano:
        $ persistent.vida_movimento = True
        $ persistent.fala_destaque = True
        run Jump("evo_luz_trocas")
        pause until "No terraço."
        pause 0.25
        assert eval evo_foco("st_ceo").matrixcolor is not None and evo_foco("st_mobile").matrixcolor is None
        assert eval evo_foco("st_ceo").u_luz_rosto == luz_rosto("images/characters/st_ceo/neutral.png")
        run FileSave("evo_luz", confirm=False)
        advance until "Outra pose."
        pause 0.25
        assert eval evo_foco("st_ceo").matrixcolor is None
        assert eval evo_foco("st_ceo").u_luz_rosto == luz_rosto("images/characters/st_ceo/thinking.png")
        advance until "No casarão."
        pause until eval evo_foco("st_ceo").u_luz_plano[0] == 1
        run Rollback()
        pause until "Outra pose."
        pause until eval evo_foco("st_ceo").u_luz_plano[0] == -1
        run FileLoad("evo_luz", confirm=False)
        pause until "No terraço."
        assert eval evo_foco("st_ceo").u_luz_plano[0] == -1
        $ renpy.unlink_save("evo_luz")
        advance until "De manhã."
        pause until eval evo_foco("st_ceo") is None

    testcase saida_conserva_luz_do_terraco:
        $ _preferences.transitions = 2
        run Jump("evo_luz_saida")
        pause until "No casarão."
        assert eval evo_saindo.shader == "rw.luz" and evo_saindo.u_luz_plano[0] == -1
        assert eval evo_anterior.u_luz_plano[0] == -1 and evo_foco("st_mobile").u_luz_plano[0] == 1

    testcase sem_movimento:
        $ persistent.vida_movimento = False
        $ persistent.fala_destaque = False
        run Jump("evo_luz_trocas")
        pause until "No terraço."
        assert eval evo_foco("st_ceo").matrixcolor is None
        assert eval not luz_com_shader({"models": True, "gpu_name": "llvmpipe"})
        assert eval not luz_com_shader({})
        $ config.skipping = "fast"
        advance until "De manhã."
        pause until eval evo_foco("st_ceo") is None

# P02 só no ensaio. A pasta de testes fica fora do build.
# RW_INSPECAO_DIR recebe as fotos. RW_LUZ_FRAMES opcional recebe os quadros do vídeo.
init 5 python:
    # Coordenadas na própria arte de 1024 x 1536. Cada sola tem x, y e meia largura.
    EVO_SOLAS = {
        "developer_test enthusiastic": ((458, 1461, 98), (784, 1507, 61)),
        "st_mentora chegada": ((470, 1478, 85), (811, 1506, 54)),
        "st_mentora neutral": ((374, 1507, 54), (649, 1494, 84)),
        "st_techlead neutral": ((393, 1487, 96), (675, 1506, 64)),
        "co_mentora chegada": ((360, 1507, 51), (457, 1478, 47)),
        "co_legado chegada": ((405, 1489, 98), (676, 1507, 63)),
        "joice passeio_neutral": ((381, 1502, 55), (606, 1513, 56)),
        "joice campus_neutral": ((389, 1505, 68), (611, 1517, 63)),
    }

    if renpy.game.args.command == "test":
        # Lado da fonte, comprimento e queda em pixels da
        # própria pose, cor da sombra na madeira, no carpete ou na pedra.
        EVO_PISOS = {
            "escritorio_interior_tarde": (1, (790, 130), (68, 39, 45)),
            "startup_coworking_aberto": (1, (670, 155), (59, 36, 32)),
            "compasso_escritorio_aberto": (1, (385, 116), (26, 26, 38)),
            "ponto_noite": (-1, (590, 192), (21, 18, 35)),
            "cafe_torre_terreo_noite": (1, (205, 75), (66, 47, 42)),
        }

        renpy.register_shader("rw.prova_sombra", variables="""
            uniform sampler2D tex0;
            varying vec2 v_tex_coord;
            uniform vec4 u_pe_a;
            uniform vec4 u_pe_b;
            uniform vec2 u_raio;
            uniform vec4 u_piso;
        """, fragment_functions="""
            float apoio(vec2 p, vec4 pe) {
                vec2 v = (p - pe.xy) / vec2(pe.z, 16.);
                return pe.w * exp(-dot(v, v));
            }
            float projeta(vec2 p, vec4 pe, vec4 outro, vec2 raio, sampler2D pose) {
                // Inversa da projeção. Os dois pés têm profundidades próprias.
                // As duas metades voltam ao mesmo plano na altura dos joelhos.
                float centro = (pe.x + outro.x) * .5;
                float ajuste = (outro.y - pe.y) * .5;
                float h = (p.y - pe.y) / (raio.y + ajuste * 3.);
                if (h > .333333) h = (p.y - pe.y - ajuste) / raio.y;
                float x = centro + (p.x - centro - raio.x * h) / (1. + .13 * h);
                if (h < -.04 || h > 1.06 || (x - centro) * (pe.x - centro) < 0.) return 0.;
                vec2 uv = vec2(x, mix(pe.y, pe.y + ajuste, clamp(h * 3., 0., 1.)) - h * 1500.) / vec2(1024., 1536.);
                if (uv.x < 0. || uv.x > 1. || uv.y < 0. || uv.y > 1.) return 0.;
                vec2 r = vec2(.002, .003) + max(h, 0.) * vec2(.026, .045);
                float a = 0.;
                for (int i = -2; i <= 2; ++i) {
                    for (int j = -2; j <= 2; ++j) {
                        vec2 d = vec2(float(i), float(j));
                        a += texture2D(pose, uv + r * d).a * exp(-.45 * dot(d,d));
                    }
                }
                return a * .147 * (1. - .65 * smoothstep(.0, 1.06, h));
            }
        """, fragment_300="""
            vec2 p = v_tex_coord * vec2(2048., 380.) + vec2(-512., 1380.);
            float a = max(projeta(p, u_pe_a, u_pe_b, u_raio, tex0),
                          projeta(p, u_pe_b, u_pe_a, u_raio, tex0));
            float contato = max(apoio(p, u_pe_a), apoio(p, u_pe_b));
            float peso = min(.86, u_piso.a * (a + 1.55 * contato));
            gl_FragColor = vec4(u_piso.rgb * (1. - .52 * contato) * peso, peso);
        """)

    def evo_projetar(forca):
        lado, (dx, dy), cor = EVO_PISOS[plano_nome()]
        sombras = []
        for nome, (a, b) in EVO_SOLAS.items():
            tag = nome.split()[0]
            if not renpy.showing(nome):
                continue
            lugar = renpy.get_at_list(tag, layer="master")[0].context.context
            x, z = lugar["x"], lugar["z"]
            topo = lugar["y"] - 1536 * z if "y" in lugar else int(335 - 200 * z)
            if topo + min(a[1], b[1]) * z > 1080:
                continue
            imagem = renpy.get_registered_image(nome)
            sombras.append(Transform(imagem.filename, shader="rw.prova_sombra", mesh=True,
                pos=(int(x - 1024 * z), int(topo + 1380 * z)), xysize=(round(2048 * z), round(380 * z)),
                u_pe_a=a + (1.,), u_pe_b=b + (1.,), u_raio=(-lado * dx, dy),
                u_piso=tuple(c / 255. for c in cor) + (forca,)))
        assert sombras, plano_nome()
        renpy.show("evo_silhueta", what=Fixed(*sombras, xysize=(1920, 1080)),
                   behind=[t for t in renpy.get_showing_tags("master") if t not in CAM25_NO_FUNDO])

    def evo_tira_mancha():
        if renpy.showing("evo_silhueta"):
            renpy.hide("planos_sombra")

    def evo_foto_piso(destino, nome):
        os.makedirs(destino, exist_ok=True)
        with open(os.path.join(destino, nome + ".png"), "wb") as f:
            f.write(renpy.screenshot_to_bytes(None))

    def evo_comparar(nome, quem, texto, foco=None):
        pasta = os.path.join(os.environ["RW_INSPECAO_DIR"], "P02", nome)
        quadros = os.environ.get("RW_LUZ_FRAMES")
        for versao, forca in (("A", .36), ("B", .60)):
            evo_projetar(forca)
            for caixa in (False, True):
                if caixa:
                    renpy.show_screen("say", who=quem, what=texto)
                renpy.pause(.15, hard=True)
                assert not renpy.showing("planos_sombra")
                evo_foto_piso(pasta, versao + ("-fala" if caixa else "-limpa"))
                if quadros and foco:
                    for i in range(48):
                        t = (47 - i if caixa else i) / 47.
                        cam25_foco(foco, .72, 1. + .10 * t * t * (3. - 2. * t), t=0, desfoque=0.)
                        renpy.pause(.01, hard=True)
                        evo_foto_piso(os.path.join(quadros, nome), "%03d" % (i + 48 * caixa + 96 * (versao == "B")))
                    cam25_corta()
                renpy.hide_screen("say")

testsuite evo_sombra:
    enabled False
    testcase cinco_pisos:
        run Start()
        pause until screen "say"
        $ renpy.set_physical_size(tuple(round(t / renpy.display.interface.dpi_scale) for t in (1920, 1080)))
        run Jump("evo_pisos")
        pause until "Fim das sombras." timeout 240

label evo_pisos:
    $ cam25_corta()
    $ show_clock = False
    $ quick_menu = False
    $ persistent.vida_movimento = True
    $ _preferences.text_cps = 0
    $ config.start_interact_callbacks.append(evo_tira_mancha)
    window hide
    scene bg escritorio_interior_tarde
    show developer_requirements enthusiastic at chegada_a(620, 0.78)
    show developer_test enthusiastic at chegada_a(1120, 0.52)
    $ evo_comparar("saude", NOME_DEVELOPER_REQUIREMENTS, "Esse é o [NOME_DEVELOPER_TEST], dos testes. Se tiver defeito, ele acha.", .58)
    scene bg startup_coworking_aberto
    show st_mentora chegada at planos_posicao(center_zoom)
    $ evo_comparar("startup", NOME_ST_MENTORA, "A gente é sete pessoas. Aqui todo mundo faz um pouco de tudo.", .32)
    scene bg startup_coworking_aberto
    show st_mentora neutral at planos_posicao(left_zoom)
    show st_techlead neutral at planos_posicao(right_zoom)
    $ evo_comparar("dupla", NOME_ST_MENTORA, "Esse é o Otávio, nosso CTO e cofundador.")
    scene bg compasso_escritorio_aberto
    show co_mentora chegada at planos_posicao(left_zoom)
    show co_legado chegada at planos_posicao(right_zoom)
    $ evo_comparar("corporativo", NOME_CO_MENTORA, "Este é o [NOME_CO_LEGADO] Takeda. Ele está no SGC, o Sistema de Gestão de Chamados, desde o começo.", .43)
    scene bg ponto_noite
    show joice passeio_neutral at g1_pe(1500, 0.42)
    $ evo_comparar("ponto", None, "O ponto está vazio. Vocês param debaixo da cobertura, ainda de mãos dadas.")
    scene bg cafe_torre_terreo_noite
    show joice campus_neutral at g1_pe(560, 0.60)
    $ evo_comparar("cafe", None, "[NOME_JOICE] espera no café do térreo, com o bolso da jaqueta cheio de botões.")
    $ config.start_interact_callbacks.remove(evo_tira_mancha)
    "Fim das sombras."
    return
