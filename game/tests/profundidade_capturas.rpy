# Fotos e animações das cenas recompostas em planos (fora do build).
#   python tools/evolucao25d/capturar_profundidade.py <pasta> [campus|escritorio ...]
label pf_campus:
    $ im_semana_atual = 1
    $ im_local = "joice_campus"
    $ joice_entrada_semana = 1
    $ set_time(15, 0)
    scene bg campus_sala_dia
    call joice_encontro
    return

testsuite profundidade_capturas:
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
        $ chosen_job = "saude"

    after testcase:
        python hide:
            renpy._cam25_gravador.termina()
            persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._ev_prefs

    testcase campus:
        enabled "campus" in __import__("os").environ.get("RW_PF_CENAS", "")
        run Jump("pf_campus")
        advance until "Oi. Eu sou a"
        $ renpy.show_screen("ev_trava")
        if eval bool(_ev_os.environ.get("RW_EV_ANIMA")):
            $ renpy._cam25_gravador.inicia(_ev_os.environ["RW_EV_DIR"], "campus")
            $ renpy._cam25_gravador.fala(90)
            pause until eval not renpy._cam25_gravador.restante
            $ renpy._cam25_gravador.termina()
        else:
            pause 0.6
            $ ev_foto("campus-1")
            pause 5.0
            $ ev_foto("campus-2")
        $ renpy.hide_screen("ev_trava")

    testcase escritorio:
        enabled "escritorio" in __import__("os").environ.get("RW_PF_CENAS", "")
        run Jump("scene_2_escritorio")
        advance until "Na recepção, uma jovem"
        if eval bool(_ev_os.environ.get("RW_EV_ANIMA")):
            # Três trechos: chegada (aberto), conversa no balcão (próximo) e volta ao aberto.
            advance until "Olá! Você deve ser"
            $ renpy.show_screen("ev_trava")
            $ renpy._cam25_gravador.inicia(_ev_os.environ["RW_EV_DIR"], "escritorio-1")
            $ renpy._cam25_gravador.fala(60)
            pause until eval not renpy._cam25_gravador.restante
            $ renpy._cam25_gravador.termina()
            $ renpy.hide_screen("ev_trava")
            advance until "O time todo está animado"
            $ renpy.show_screen("ev_trava")
            $ renpy._cam25_gravador.inicia(_ev_os.environ["RW_EV_DIR"], "escritorio-2")
            $ renpy._cam25_gravador.fala(90)
            pause until eval not renpy._cam25_gravador.restante
            $ renpy._cam25_gravador.termina()
            $ renpy.hide_screen("ev_trava")
            advance until "Fica à vontade para olhar"
            $ renpy.show_screen("ev_trava")
            $ renpy._cam25_gravador.inicia(_ev_os.environ["RW_EV_DIR"], "escritorio-3")
            $ renpy._cam25_gravador.fala(30)
            pause until eval not renpy._cam25_gravador.restante
            $ renpy._cam25_gravador.termina()
            $ renpy.hide_screen("ev_trava")
        else:
            pause 1.5
            $ ev_foto("escritorio-01-chegada")
            advance until "Olá! Você deve ser"
            pause 5.0
            $ ev_foto("escritorio-02-emily")
            advance until "Oi! Que bom ter você aqui!"
            pause 1.2
            $ ev_foto("escritorio-03-cesar")
            advance until "Prazer! Eu sou meio chato"
            pause 1.2
            $ ev_foto("escritorio-04-joseph")
            advance until "Olá! Pode contar comigo"
            pause 1.2
            $ ev_foto("escritorio-05-gerente")
            advance until "Oi! Testes, documentação"
            pause 1.2
            $ ev_foto("escritorio-06-daiana")
            advance until "E aí! Eu trabalho com IA"
            pause 2.0
            $ ev_foto("escritorio-07-lucas")
            advance until "O time todo está animado"
            pause 0.8
            $ ev_foto("escritorio-08-corte-perto")
            pause 6.0
            $ ev_foto("escritorio-09-perto-fim")
            advance until "Fica à vontade para olhar"
            pause 1.0
            $ ev_foto("escritorio-10-volta-aberto")
            advance until screen "cena_olhar"
            pause 0.8
            $ ev_foto("escritorio-11-olhar")
            click id "cena_olhar_postit"
            pause 0.5
            click id "cena_olhar_gesto_colar"
            pause 0.4
            keysym "K_ESCAPE"
            pause 0.4
            click id "cena_olhar_lista_pastas"
            pause 0.5
            $ ev_foto("escritorio-12-pastas")
