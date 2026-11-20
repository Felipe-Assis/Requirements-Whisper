label rw_teste_autosave:
    $ chosen_job = "saude"
    "Início do teste de autosave."
    $ inventario.append("medalha_estudioso")
    "Conquista obtida no teste."
    call im_ponto_parada(1) from _rw_teste_autosave_semana
    return

testsuite autosave_marcos:
    before testcase:
        $ renpy._rw_autosave_test_prefs = (config.autosave_prefix_callback, persistent.autosave_marcos)
        $ config.autosave_prefix_callback = lambda: "rw-autosave-marcos-"

    after testcase:
        $ config.autosave_prefix_callback, persistent.autosave_marcos = renpy._rw_autosave_test_prefs
        $ renpy.unlink_save("rw-autosave-marcos-1")
        $ renpy.unlink_save("rw-autosave-marcos-2")

    testcase preferencia_e_retomada:
        parameter ligado = [True, False]
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ persistent.autosave_marcos = not ligado
        run ShowMenu("preferences")
        pause until screen "preferences"
        click id "pref_autosave_marcos"
        assert eval persistent.autosave_marcos == ligado
        click id "menu_voltar"
        pause until screen "main_menu"
        $ renpy.unlink_save("rw-autosave-marcos-1")
        $ renpy.unlink_save("rw-autosave-marcos-2")
        run Start("rw_teste_autosave")
        pause until "Início do teste de autosave."
        assert eval not renpy.can_load("rw-autosave-marcos-1")
        advance until "Conquista obtida no teste."
        assert eval renpy.can_load("rw-autosave-marcos-1") == ligado
        if eval ligado:
            assert eval renpy.slot_json("rw-autosave-marcos-1")["_save_name"].startswith("Conquista")
        advance until screen "choice"
        pause 0.3
        click "Continuar com a agenda atual."
        pause until screen "im_parada"
        assert eval renpy.can_load("rw-autosave-marcos-2") == ligado
        if eval ligado:
            assert eval renpy.slot_json("rw-autosave-marcos-1")["_save_name"] == "Semana 1 concluída"
            $ inventario.remove("medalha_estudioso")
            run FileLoad("rw-autosave-marcos-2", slot=True, confirm=False)
            pause until eval "medalha_estudioso" in inventario
            assert eval renpy.get_screen("say") is not None or renpy.get_screen("choice") is not None
            assert eval "medalha_estudioso" in inventario
            assert eval renpy.slot_json("rw-autosave-marcos-1")["_save_name"] == "Semana 1 concluída"

    testcase conclusao_da_ultima_semana:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ persistent.autosave_marcos = True
        $ renpy.unlink_save("rw-autosave-marcos-1")
        run Start("scene_epilogo_conquistas_final")
        advance until screen "projeto_painel"
        assert eval renpy.slot_json("rw-autosave-marcos-1")["_save_name"] == "Semana 8 concluída"
