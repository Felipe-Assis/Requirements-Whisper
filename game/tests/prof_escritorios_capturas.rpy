# Fotos da chegada nos escritórios das rotas startup e corporativo (fora do build).
#   python tools/evolucao25d/capturar_escritorios.py <pasta> [startup] [corporativo] [--anima]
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
        if eval bool(_ev_os.environ.get("RW_EV_ANIMA")):
            advance until "Agora me dão licença"
            pause 1.2
            $ renpy._cam25_gravador.inicia(_ev_os.environ["RW_EV_DIR"], "startup")
            $ renpy._cam25_gravador.fala(90)
            # O clique do teste corta as transições; o avanço automático, não.
            $ _preferences.afm_time = 1
            $ _preferences.afm_enable = True
            pause until eval not renpy._cam25_gravador.restante
            $ _preferences.afm_enable = False
            $ renpy._cam25_gravador.termina()
        else:
            advance until eval renpy.showing("st_mentora chegada")
            pause 0.9
            $ ev_foto("st-01-aberto-corpo-inteiro")
            advance until "Eu sou a Tainá"
            pause 2.0
            $ ev_foto("st-02-aberto-taina")
            advance until "Prazer. Eu cuido da API"
            pause 1.2
            $ ev_foto("st-03-aberto-otavio")
            advance until "Agora me dão licença"
            pause 1.2
            $ ev_foto("st-04-aberto-antes-do-corte")
            advance until "três celulares de teste"
            pause 3.0
            $ ev_foto("st-05-proximo-depois-do-corte")
            advance until "Chegou na hora certa"
            pause 1.2
            $ ev_foto("st-06-proximo-davi")
            advance until "Desculpa a cara"
            pause 1.2
            $ ev_foto("st-07-proximo-lorena")
            advance until "Agora vem a parte menos"
            pause 1.2
            $ ev_foto("st-08-proximo-trio")
            advance until "E agora o desafio"
            pause 1.2
            $ ev_foto("st-09-proximo-metricas")
            advance until screen "choice"
            click "As avaliações dos estudantes. Quero entender o que está dando errado."
            advance until "E dá uma volta"
            pause 1.2
            $ ev_foto("st-10-proximo-antes-do-corte")
            advance until screen "cena_olhar"
            pause 1.2
            $ ev_foto("st-11-aberto-olhar")
            click id "cena_olhar_lista_celulares"
            click id "cena_olhar_gesto_tocar"
            pause 0.5
            $ ev_foto("st-12-aberto-celulares")
            keysym "K_ESCAPE"
            click id "cena_olhar_lista_parede"
            pause 0.5
            keysym "K_ESCAPE"
            click id "cena_olhar_seguir"
            advance until "Sentiu como o"
            pause 1.2
            $ ev_foto("st-13-aberto-davi")
            advance until "Onze e meia"
            pause 1.2
            $ ev_foto("st-14-aberto-fim")

    testcase corporativo:
        enabled "corporativo" in __import__("os").environ.get("RW_PF_CENAS", "")
        $ chosen_job = "corporativo"
        run Jump("co_01_chegada")
        if eval bool(_ev_os.environ.get("RW_EV_ANIMA")):
            advance until "Se não está registrado, não aconteceu"
            pause 1.2
            $ renpy._cam25_gravador.inicia(_ev_os.environ["RW_EV_DIR"], "corporativo")
            $ renpy._cam25_gravador.fala(90)
            # O clique do teste corta as transições; o avanço automático, não.
            $ _preferences.afm_time = 1
            $ _preferences.afm_enable = True
            pause until eval not renpy._cam25_gravador.restante
            $ _preferences.afm_enable = False
            $ renpy._cam25_gravador.termina()
        else:
            advance until "O andar é amplo"
            pause 2.0
            $ ev_foto("co-01-aberto-andar")
            advance until eval renpy.showing("co_legado chegada")
            pause 0.9
            $ ev_foto("co-02-aberto-corpo-inteiro")
            advance until "Ele cuida do SGC"
            pause 1.2
            $ ev_foto("co-03-aberto-valeria-jorge")
            advance until "cuido do módulo novo"
            pause 1.2
            $ ev_foto("co-04-aberto-kaua")
            advance until "Cuido de qualidade, testes e gestão"
            pause 1.2
            $ ev_foto("co-05-aberto-ingrid")
            advance until "Se não está registrado, não aconteceu"
            pause 1.2
            $ ev_foto("co-06-aberto-antes-do-corte")
            advance until "puxa uma cadeira"
            pause 3.0
            $ ev_foto("co-07-proximo-depois-do-corte")
            advance until "Olha o chamado"
            pause 1.2
            $ ev_foto("co-08-cg")
            advance until "Só um detalhe: o SGC"
            pause 1.2
            $ ev_foto("co-09-proximo-dupla")
            advance until "É por isso que um dia vai ter"
            pause 1.2
            $ ev_foto("co-10-proximo-trio")
            advance until "Só aponta com a caneta"
            pause 1.2
            $ ev_foto("co-11-proximo-calendario")
            advance until screen "cena_olhar"
            pause 1.2
            $ ev_foto("co-12-proximo-olhar")
            click id "cena_olhar_lista_mesa"
            click id "cena_olhar_gesto_endireitar"
            pause 0.5
            $ ev_foto("co-13-proximo-mesa")
            keysym "K_ESCAPE"
            click id "cena_olhar_seguir"
            advance until "Ah, você arrumou a plaquinha"
            pause 1.2
            $ ev_foto("co-14-proximo-plaquinha")
            advance until "O resto da manhã"
            pause 1.2
            $ ev_foto("co-15-aberto-manha")
            advance until screen "choice"
            click "\"Ingrid, o que é esse calendário na parede?\""
            advance until "São as janelas de mudança"
            pause 1.2
            $ ev_foto("co-16-aberto-ingrid")
