# Comparações opt-in no palco e nos transforms usados pelo jogo.
label rw_arte_nov10_joice_emily:
    scene bg campus_sala_dia
    show joice campus_neutral at left_zoom
    show developer_requirements neutral at right_zoom
    "Comparação visual · [NOME_JOICE] à esquerda e [NOME_DEVELOPER_REQUIREMENTS] à direita, com o enquadramento usado nas conversas."
    return

label rw_arte_nov10_rayane:
    scene bg startup_coworking_tarde
    show expression "st_npc_rayane neutral" as rw_arte_rayane_base at left_zoom
    show expression "st_npc_rayane retorno_neutral" as rw_arte_rayane_retorno at right_zoom
    "Comparação visual · [NOME_ST_NPC_RAYANE] na roupa inicial à esquerda e na roupa de retorno à direita."
    return

label rw_arte_nov10_italo_lucas:
    scene bg campus_sala_dia
    show st_npc_italo neutral at left_zoom
    show developer_ai concentrated at right_zoom
    "Comparação visual · [NOME_ST_NPC_ITALO] à esquerda e [NOME_DEVELOPER_AI] à direita, com o enquadramento usado nas conversas."
    return

testsuite revisao_arte_nov10:
    enabled False

    before testcase:
        python hide:
            renpy._rw_arte_nov10_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            persistent.texto_maior = True
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_arte_nov10_prefs
            del renpy._rw_arte_nov10_prefs

    testcase comparacoes_no_enquadramento_real:
        parameter comparacao = ["joice_emily", "rayane", "italo_lucas"]
        run Jump("rw_arte_nov10_" + comparacao)
        pause until screen "say"
        pause 0.5
        assert eval texto_maior_ativo()
        screenshot rw_insp.cap("comparacao_" + comparacao, True)
