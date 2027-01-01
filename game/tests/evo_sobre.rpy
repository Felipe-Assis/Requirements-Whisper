# Tela Sobre (E02): cabe sem rolagem, funciona no teclado e em voz alta, e mostra o crédito da Boson AI.
#   $env:RW_INSPECAO_DIR = "X:/dev-tmp/requirements-whisper/<tarefa>/capturas"
testsuite evo_sobre:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ persistent.texto_maior = False

    after testcase:
        $ persistent.texto_maior = False
        $ _preferences.self_voicing = False

    testcase paginas_cabem:
        parameter maior = [False, True]
        parameter pagina = ["jogo", "vozes", "sons", "programas"]
        $ persistent.texto_maior = maior
        run ShowMenu("about")
        pause until screen "about"
        click id ("sobre_" + pagina)
        pause 0.4
        $ rw_telas_captura("sobre_" + pagina + ("_maior" if maior else ""))
        assert eval renpy.get_screen("about").scope["pagina"] == pagina
        assert eval renpy.render(renpy.get_widget("about", "sobre_conteudo"), 1664, 3000, 0, 0).height <= 740
        assert eval renpy.render(renpy.get_widget("about", "sobre_conteudo"), 1664, 3000, 0, 0).width <= 1664
        keysym "K_ESCAPE"
        pause until not screen "about"

    testcase credito_da_boson_na_primeira_pagina:
        run ShowMenu("about")
        pause until screen "about"
        assert "Built with Higgs Audio v3 licensed from Boson AI USA, Inc."
        assert eval renpy.loadable("licencas/higgs-audio-v3.txt") and renpy.loadable("licencas/NOTICE.txt")
        assert eval CREDITOS_BOSON[2] in renpy.file("licencas/higgs-audio-v3.txt").read().decode("utf-8")
        assert eval all("Powered by Stability AI" in t for t in (creditos_alt("sons"), renpy.file("licencas/NOTICE.txt").read().decode("utf-8")))
        assert eval CREDITOS_BOSON[0] in renpy.file("licencas/higgs-audio-v3.txt").read().decode("utf-8")
        keysym "K_ESCAPE"
        pause until not screen "about"

    # A linha da Claire espera a gravação dela.
    testcase claire_so_com_a_gravacao:
        assert eval any("Maya1" in l[1] for l in creditos_linhas("vozes")) == renpy.loadable("audio/voz/st_claire/st_15_audio_claire_72158326.ogg")

    testcase teclado_e_voz_alta:
        run ShowMenu("about")
        pause until screen "about"
        $ renpy.set_focus("about", "sobre_vozes")
        pause 0.2
        keysym "K_RETURN"
        pause until eval renpy.get_screen("about").scope["pagina"] == "vozes"
        pause until eval "Chatterbox" in renpy.display.focus.get_focused()._tts_all(False)
        assert eval "Boson AI USA" in renpy.display.focus.get_focused()._tts_all(False)
        assert eval "{" not in creditos_alt("programas") and "[" not in creditos_alt("programas")
        keysym "K_ESCAPE"
        pause until screen "main_menu"
