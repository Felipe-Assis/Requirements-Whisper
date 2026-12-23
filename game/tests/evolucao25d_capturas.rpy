# Fotos e animação da chegada ao escritório (scene_2_escritorio), antes e
# depois dos rostos vivos e do cenário com profundidade. Fora do build.
#   python tools/evolucao25d/capturar.py <pasta>
init 901 python:
    import os as _ev_os

    if _ev_os.environ.get("RW_EV_ANTES"):
        # Volta ao que o jogo mostrava, sem outra cópia do projeto.
        renpy.image("bg escritorio_interior_tarde", bg_cobrir("images/bg/escritorio_interior_tarde.png"))
        CENA_OLHAR["saude_escritorio"]["arquivo"] = "images/bg/escritorio_interior_tarde.png"
        CENARIO_FRENTE.clear()
        for _ev_nome in renpy.list_images():
            _ev_im = renpy.get_registered_image(_ev_nome)
            if isinstance(_ev_im, RostoVivo):
                renpy.image(_ev_nome, Image(_ev_im.filename))
        cam25_foco = cam25_sai = lambda *args, **kwargs: None

    def ev_foto(nome):
        with open("%s/%s.png" % (_ev_os.environ["RW_EV_DIR"], nome), "wb") as f:
            f.write(renpy.screenshot_to_bytes(None))

# A janela abre na frente: engole cliques e teclas durante a gravação.
screen ev_trava():
    zorder 500
    for tecla in ["dismiss", "rollback", "rollforward", "game_menu", "skip", "toggle_skip", "hide_windows"]:
        key tecla action NullAction()

testsuite evolucao25d_capturas:
    enabled False
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 120
            renpy._ev_prefs = (persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
            persistent.vida_movimento = True
            _preferences.text_cps = 0
            _preferences.transitions = 2
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            renpy._cam25_gravador.termina()
            persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._ev_prefs

    testcase chegada:
        $ chosen_job = "saude"
        run Jump("scene_2_escritorio")
        advance until "Na recepção"
        pause 1.0
        $ ev_foto("1-chegada")
        advance until "Olá! Você deve ser"
        if eval bool(_ev_os.environ.get("RW_EV_ANIMA")):
            $ renpy.show_screen("ev_trava")
            $ renpy._cam25_gravador.inicia(_ev_os.environ["RW_EV_DIR"], "anima")
            $ renpy._cam25_gravador.fala(75)
            pause until eval not renpy._cam25_gravador.restante
            $ renpy._cam25_gravador.termina()
            $ renpy.hide_screen("ev_trava")
        else:
            pause 2.0
            $ ev_foto("2-emily")
        advance until "Hoje vou te apresentar"
        pause 1.2
        $ ev_foto("3-cg")
        advance until "Oi! Que bom ter você aqui!"
        pause 0.6
        $ ev_foto("4-edson")
        advance until "Olá! Pode contar comigo"
        pause 0.6
        $ ev_foto("5-robert")
        advance until "E aí! Sou fissurado"
        pause 2.0
        $ ev_foto("6-lucas")
        advance until "Oi, sou o responsável por garantir"
        pause 1.2
        $ ev_foto("7-seguranca")
        advance until "Logo você vai participar"
        pause 2.0
        $ ev_foto("8-fechamento")
        advance until screen "cena_olhar"
        pause 0.6
        $ ev_foto("9-olhar")
        click id "cena_olhar_postit"
        pause 0.4
        $ ev_foto("9b-postit")
        click id "cena_olhar_gesto_colar"
        keysym "K_ESCAPE"
        click id "cena_olhar_lista_pastas"
        pause 0.4
        $ ev_foto("9c-pastas")
        keysym "K_ESCAPE"
        pause 0.4
        $ ev_foto("9d-colado")
