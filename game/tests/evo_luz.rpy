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
        assert eval not isinstance(evo_foco("st_ceo").child, renpy.display.motion.Transform)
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

# RW_INSPECAO_DIR recebe as fotos. RW_LUZ_FRAMES opcional recebe os quadros do vídeo.
init python:
    def evo_grupo():
        return renpy.game.context().scene_lists.get_displayable_by_tag("master", "planos_sombra")

    def evo_foto_piso(destino, nome):
        os.makedirs(destino, exist_ok=True)
        with open(os.path.join(destino, nome + ".png"), "wb") as f:
            f.write(renpy.screenshot_to_bytes(None))

    def evo_comparar(nome, quem, texto, foco=None):
        pasta = os.path.join(os.environ["RW_INSPECAO_DIR"], "P02", nome)
        quadros = os.environ.get("RW_LUZ_FRAMES")
        for versao, forca in (("A", .36), ("B", .60)):
            plano = plano_nome()
            original = SOMBRA_PLANOS[plano]
            SOMBRA_PLANOS[plano] = original[:2] + (forca,)
            for caixa in (False, True):
                if caixa:
                    renpy.show_screen("say", who=quem, what=texto)
                renpy.pause(.15, hard=True)
                assert evo_grupo().piso_chave[0][2] == forca
                assert all(item[3] for item in evo_grupo().piso_chave[1])
                evo_foto_piso(pasta, versao + ("-fala" if caixa else "-limpa"))
                if quadros and foco:
                    for i in range(48):
                        t = (47 - i if caixa else i) / 47.
                        cam25_foco(foco, .72, 1. + .10 * t * t * (3. - 2. * t), t=0, desfoque=0.)
                        renpy.pause(.01, hard=True)
                        evo_foto_piso(os.path.join(quadros, nome), "%03d" % (i + 48 * caixa + 96 * (versao == "B")))
                    cam25_corta()
                renpy.hide_screen("say")
            SOMBRA_PLANOS[plano] = original

label evo_sombra_trocas:
    scene bg startup_coworking_aberto
    show st_mentora chegada at planos_posicao(center_zoom)
    "Chegada."
    show st_mentora neutral
    $ cam25_foco(.32, .72, 1.10, t=0, desfoque=0.)
    "Outra pose."
    $ cam25_corta()
    hide st_mentora
    $ config.skipping = None
    "Saída."
    return

testsuite evo_sombra_fluxo:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    testcase acompanha_a_pose:
        $ persistent.vida_movimento = True
        run Jump("evo_sombra_trocas")
        pause until "Chegada."
        assert eval evo_grupo().piso_chave[1][0][1].endswith("/chegada.png")
        assert eval len(evo_grupo().piso_chave[1][0][3]) == 2
        python hide:
            antes = evo_grupo()
            planos_sincroniza()
            assert evo_grupo() is antes
        run FileSave("evo_piso", confirm=False)
        advance until "Outra pose."
        assert eval cam25_camera and evo_grupo().piso_chave[1][0][1].endswith("/neutral.png")
        run Rollback()
        pause until "Chegada."
        assert eval evo_grupo().piso_chave[1][0][1].endswith("/chegada.png")
        advance until "Saída."
        assert eval evo_grupo() is None
        run FileLoad("evo_piso", confirm=False)
        pause until "Chegada."
        assert eval evo_grupo().piso_chave[1][0][1].endswith("/chegada.png")
        $ renpy.unlink_save("evo_piso")

    testcase sem_movimento_e_sem_projecao:
        $ persistent.vida_movimento = False
        run Jump("evo_sombra_trocas")
        pause until "Chegada."
        assert eval evo_grupo().piso_chave[0][2] == .60
        assert eval sombra_solas("images/characters/st_mentora/sentada.png") is None
        python hide:
            original = store.luz_com_shader
            try:
                store.luz_com_shader = lambda info: False
                planos_sincroniza()
                assert evo_grupo().piso_chave[0] is None and not evo_grupo().piso_chave[1][0][3]
                sombra_sincroniza("sem_piso", False)
                assert evo_grupo() is None
            finally:
                store.luz_com_shader = original
        $ config.skipping = "fast"
        advance until "Saída."
        assert eval evo_grupo() is None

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
    "Fim das sombras."
    return
