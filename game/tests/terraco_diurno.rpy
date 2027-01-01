# Opt-in: usa o seletor e a apresentação reais, sem mudar o relógio do motor.
label rw_terraco_inspecao:
    $ im_mostrar_local({"poi": "terraco"}, "startup")
    "Terraço pronto para inspeção."
    return

testsuite terraco_diurno:
    enabled False

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"
        run Hide("quarto_ambiente")

    testcase luz_por_horario:
        parameter caso = [(1, 15, "dia"), (1, 17, "dia"), (1, 18, "poente"), (1, 19, "noite"), (1, 5, "noite"), (1, 6, "dia"), (6, 18, "poente"), (6, 19, "noite"), (6, 15, "dia")]
        $ semana, hora, luz = caso
        $ im_iniciar(semana)
        $ set_time(hora, 0)
        $ im_local = "terraco"
        assert eval im_poi_bg("terraco", semana, "startup") == "startup_terraco_" + luz
        run Jump("rw_terraco_inspecao")
        advance until "Terraço pronto para inspeção."
        assert eval renpy.showing("bg startup_terraco_" + luz)
        pause 0.3
        screenshot rw_insp.cap("terraco_s%d_%02dh_%s" % (semana, hora, luz))

    testcase festa_preserva_fundo_noturno:
        $ set_time(15, 0)
        # Sem a ligação de Lorena, que toca na chegada.
        $ ligacoes["lorena_s4"] = "atendida"
        run Jump("st_14_comemoracao")
        advance until "Mil! Mil estudantes, gente! Três meses atrás eram oitenta, e metade era primo de alguém aqui!"
        assert eval renpy.showing("bg startup_terraco_noite")
        screenshot rw_insp.cap("terraco_festa_original")
