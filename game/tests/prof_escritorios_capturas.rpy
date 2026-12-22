# Fotos da chegada nos escritórios das rotas startup e corporativo (fora do build).
#   python tools/evolucao25d/capturar_escritorios.py <pasta> [startup] [corporativo] [--antes] [--anima]
init 902 python:
    if _ev_os.environ.get("RW_EV_ANTES"):
        # A arte original, antes da primeira rodada de profundidade.
        for _ev_nome in ("startup_coworking_manha", "compasso_escritorio_manha_ocupado"):
            renpy.image("bg " + _ev_nome, bg_cobrir("images/bg/%s.png" % _ev_nome))
            if renpy.has_image("bg " + _ev_nome.replace("_manha", "_chegada").replace("_ocupado", ""), exact=True):
                renpy.image("bg " + _ev_nome.replace("_manha", "_chegada").replace("_ocupado", ""), bg_cobrir("images/bg/%s.png" % _ev_nome))

testsuite prof_escritorios_capturas:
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
        $ player_name = "Alex"

    after testcase:
        python hide:
            renpy._cam25_gravador.termina()
            persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._ev_prefs

    testcase startup:
        enabled "startup" in __import__("os").environ.get("RW_PF_CENAS", "")
        $ chosen_job = "startup"
        run Jump("st_01_chegada")
        advance until "Eu sou a Tainá"
        if eval bool(_ev_os.environ.get("RW_EV_ANIMA")):
            $ renpy.show_screen("ev_trava")
            $ renpy._cam25_gravador.inicia(_ev_os.environ["RW_EV_DIR"], "startup")
            $ renpy._cam25_gravador.fala(90)
            pause until eval not renpy._cam25_gravador.restante
            $ renpy._cam25_gravador.termina()
            $ renpy.hide_screen("ev_trava")
        else:
            pause 2.0
            $ ev_foto("st-1-taina")
            advance until "Prazer, Alex"
            pause 1.2
            $ ev_foto("st-2-otavio")
            advance until "Chegou na hora certa"
            pause 1.2
            $ ev_foto("st-3-davi")
            advance until "Desculpa a cara"
            pause 1.2
            $ ev_foto("st-4-lorena")
            advance until "Agora a parte menos bonita"
            pause 1.2
            $ ev_foto("st-5-trio")
            advance until "Agora o desafio"
            pause 1.2
            $ ev_foto("st-6-metricas")
            if eval not _ev_os.environ.get("RW_EV_ANTES"):
                advance until screen "choice"
                click "As avaliações dos estudantes. Quero entender o que está dando errado."
                advance until screen "cena_olhar"
                pause 0.8
                $ ev_foto("st-7-olhar")
                click id "cena_olhar_lista_parede"
                pause 0.5
                $ ev_foto("st-8-parede")
                keysym "K_ESCAPE"
                click id "cena_olhar_lista_celulares"
                click id "cena_olhar_gesto_tocar"
                pause 0.5
                $ ev_foto("st-9-celulares")
                keysym "K_ESCAPE"
                click id "cena_olhar_lista_caneca"
                pause 0.5
                $ ev_foto("st-10-caneca")

    testcase corporativo:
        enabled "corporativo" in __import__("os").environ.get("RW_PF_CENAS", "")
        $ chosen_job = "corporativo"
        run Jump("co_01_chegada")
        advance until "O andar é amplo"
        pause 1.2
        $ ev_foto("co-0-andar")
        advance until "Ele está no SGC"
        if eval bool(_ev_os.environ.get("RW_EV_ANIMA")):
            $ renpy.show_screen("ev_trava")
            $ renpy._cam25_gravador.inicia(_ev_os.environ["RW_EV_DIR"], "corporativo")
            $ renpy._cam25_gravador.fala(90)
            pause until eval not renpy._cam25_gravador.restante
            $ renpy._cam25_gravador.termina()
            $ renpy.hide_screen("ev_trava")
        else:
            pause 1.2
            $ ev_foto("co-1-valeria")
            advance until "Desde 2008"
            pause 2.0
            $ ev_foto("co-2-sergio")
            advance until "Cuido do módulo novo"
            pause 1.2
            $ ev_foto("co-3-dev")
            advance until "Qualidade, testes e gestão"
            pause 1.2
            $ ev_foto("co-4-ingrid")
            advance until "Detalhe importante"
            pause 1.2
            $ ev_foto("co-5-dupla")
            advance until "Um dia isso vai ter"
            pause 1.2
            $ ev_foto("co-6-trio")
            if eval not _ev_os.environ.get("RW_EV_ANTES"):
                advance until screen "cena_olhar"
                pause 0.8
                $ ev_foto("co-7-olhar")
                click id "cena_olhar_lista_calendario"
                pause 0.5
                $ ev_foto("co-8-calendario")
                keysym "K_ESCAPE"
                click id "cena_olhar_lista_mesa"
                click id "cena_olhar_gesto_endireitar"
                pause 0.5
                $ ev_foto("co-9-mesa")
                keysym "K_ESCAPE"
                click id "cena_olhar_lista_manual"
                pause 0.5
                $ ev_foto("co-10-manual")
