init python:
    def evo_foco(tag):
        d = renpy.game.context().scene_lists.get_displayable_by_tag("master", tag)
        while isinstance(d, renpy.display.motion.Transform):
            if d.shader == "rw.luz":
                return d
            d = d.child
        return None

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
