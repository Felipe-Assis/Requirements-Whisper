init python:
    def mar_visivel():
        fundo = renpy.game.context().scene_lists.get_displayable_by_tag("master", "bg")
        mares = []
        fundo.visit_all(lambda d: mares.append(d) if isinstance(d, MarVivo) else None)
        return mares[0]

    def mar_quadros():
        import os, time, statistics
        pasta = os.environ.get("RW_MAR_PROVAS")
        planos = [mar_vivo(), MarVivo("aterro_parque_tarde", "images/bg/aterro_parque_tarde.png"),
            MarVivo("orla", CGS["encontro_orla"]["arquivo"]),
            MarVivo("orla_noite", CGS["encontro_orla_noite"]["arquivo"])]
        for plano in planos:
            for t in (4.5, 7., 9.) if plano.luz == "manha" else (2.,):
                plano.ultimo = None
                plano.tempo = t
                if pasta:
                    renpy.render_to_file(plano, os.path.join(pasta, "%s-%s.png" % (plano.luz, t)), st=t)
                else:
                    renpy.render_to_surface(plano, st=t)
                assert plano.animado == luz_com_shader(renpy.get_renderer_info()), plano.luz
        if pasta:
            for d in (planos[0].original, planos[0]):
                medidas = []
                for i in range(25):
                    inicio = time.perf_counter()
                    renpy.render_to_surface(d, st=10+i/30.)
                    medidas.append((time.perf_counter()-inicio)*1000.)
                renpy.display.log.write("MAR ms/quadro com leitura GPU: %s %.3f" % (type(d).__name__, statistics.median(medidas[5:])))

    def mar_prova(nome):
        import os
        pasta = os.environ.get("RW_MAR_PROVAS")
        if pasta:
            renpy.screenshot(os.path.join(pasta, nome + ".png"))

label mar_teste_praia:
    $ persistent.vida_movimento = True
    $ _preferences.transitions = 2
    $ set_time(mar_hora, 0)
    $ cenario_exibir("praia_areia")
    call cenario_praia_curta from _mar_teste_praia
    menu:
        "Voltar da areia":
            pass
    "Fim do passeio."
    return

testsuite evo_mar:
    before testcase:
        $ _test.timeout = 90
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    teardown:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ _test.timeout = 5

    testcase quadros:
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ mar_quadros()
        $ _preferences.transitions = 0

    testcase areia:
        parameter luz = [(8, "manha"), (15, "tarde"), (19, "noite")]
        $ mar_hora = luz[0]
        run Jump("mar_teste_praia")
        pause until "Você desce pelo acesso"
        assert eval renpy.showing("bg praia_areia_" + luz[1])
        assert eval mar_visivel().luz == luz[1]
        pause 0.3
        assert eval mar_visivel().animado == luz_com_shader(renpy.get_renderer_info())
        $ mar_prova(luz[1])
        advance until screen "choice"
        pause 0.4
        $ mar_parada = mar_visivel().tempo
        pause 0.3
        assert eval mar_visivel().tempo == mar_parada
        run FileSave("evo_mar", confirm=False)
        run Rollback()
        pause until "Antes de voltar"
        run FileLoad("evo_mar", confirm=False)
        pause until screen "choice"
        assert eval mar_visivel().luz == luz[1] and renpy.showing("bg praia_areia_" + luz[1])
        pause 0.35
        $ mar_parada = mar_visivel().tempo
        pause 0.25
        assert eval mar_visivel().tempo == mar_parada
        click "Voltar da areia"
        pause until "Fim do passeio."
        pause 0.35
        assert eval not mar_visivel().animado or mar_visivel().tempo > mar_parada
        run FileDelete("evo_mar", confirm=False)
        $ persistent.vida_movimento = False
        $ renpy.restart_interaction()
        pause 0.2
        assert eval not mar_visivel().animado
        $ _preferences.transitions = 0

    testcase virada:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ persistent.mar_janeiro_visto = False
        $ persistent.vida_movimento = rota != "startup"
        $ _preferences.transitions = 2
        run Jump("mar_teste_virada")
        advance until screen "mar_passagem" timeout 12
        assert eval "fevereiro" in renpy.get_screen("mar_passagem")._tts(False)
        assert eval renpy.get_screen("mar_passagem").scope["texto"] == "JANEIRO"
        pause until eval renpy.music.get_playing(channel="rw_ambience") == "audio/local/ambience/orla_parque.ogg"
        assert eval not renpy.music.get_playing()
        pause 0.35
        $ mar_prova("virada-" + rota)
        if eval rota == "saude":
            run FileSave("evo_virada", confirm=False)
            run Rollback()
            pause until "Antes da virada."
            run FileLoad("evo_virada", confirm=False)
            pause until screen "mar_passagem"
            run FileDelete("evo_virada", confirm=False)
        if eval rota == "startup":
            pause 3.3
            $ mar_prova("virada-parada-lisa")
        keysym "K_RETURN"
        pause until "Domingo à noite." timeout 10
        assert eval persistent.mar_janeiro_visto and not momento_falta("formula")
        assert eval not rw_audio_in_transit and current_route() == rota
        $ _preferences.transitions = 0

label mar_teste_virada:
    scene black
    "Antes da virada."
    call momentos_da_semana(4) from _mar_teste_virada
    return
