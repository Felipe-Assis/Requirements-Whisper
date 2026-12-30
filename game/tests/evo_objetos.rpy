init python:
    def evo_ramo_visivel():
        ramo = renpy.game.context().scene_lists.get_displayable_by_tag("frente", "objeto_perto")
        return ramo is not None and renpy.is_pixel_opaque(ramo, 1920, 1080, 0, 0, 74, 312)

testsuite evo_objetos:
    enabled False

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ cg_retirar(animar=False, restaurar=False)
        $ renpy._obj_prefs = persistent.vida_movimento, _preferences.transitions, _preferences.text_cps
        $ persistent.vida_movimento, _preferences.transitions, _preferences.text_cps = False, 0, 0

    after testcase:
        $ persistent.vida_movimento, _preferences.transitions, _preferences.text_cps = renpy._obj_prefs

    testcase recortes:
        assert eval all("images/perto/%s.png" % nome in renpy.list_files(common=False) for nome in OBJETOS_PROXIMOS)

    testcase feira:
        parameter movimento = [True, False]
        $ persistent.vida_movimento = movimento
        $ set_time(15, 0)
        $ pg2_op = ("feira", "preparar", 7)
        run Jump("pg2_favor")
        pause until eval renpy.showing("favor_nair")
        assert eval renpy.showing("objeto_perto flores", layer="frente") and renpy.showing("servico_local")
        assert eval cam25_camera == movimento
        if eval movimento:
            pause 0.3
            assert eval renpy.game.context().scene_lists.camera_transform["frente"].state.xoffset < -cam25_estado()[1] * 1.14
        else:
            assert eval evo_ramo_visivel()
            run Show("inventory_screen")
            pause until screen "inventory_screen"
            assert not eval evo_ramo_visivel()
            run Hide("inventory_screen")
            pause until eval evo_ramo_visivel()
            run FileSave("evo_ramo", confirm=False)
        advance until eval plano_nome() == "feira_mesa"
        assert not eval renpy.showing("objeto_perto", layer="frente")
        if not eval movimento:
            run Rollback()
            pause until eval evo_ramo_visivel()
            advance until eval plano_nome() == "feira_mesa"
            run FileLoad("evo_ramo", confirm=False)
            pause until eval evo_ramo_visivel()
            $ renpy.unlink_save("evo_ramo")

    testcase antes_de_esconder_a_equipe:
        # O chamador já trocou o fundo e a frente do quarto pela sala da festa.
        $ renpy.scene()
        $ renpy.show("bg escritorio_interior_festa")
        $ frente_sincroniza()
        run Jump("scene_15_shiu")
        pause until eval renpy.showing("developer_quality")
        assert eval renpy.showing("objeto_perto bandeirinhas", layer="frente")
        advance until screen "choice"
        assert not eval renpy.showing("objeto_perto", layer="frente")
