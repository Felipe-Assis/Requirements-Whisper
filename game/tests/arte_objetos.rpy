label rw_arte_dialogo:
    $ set_time(21, 0)
    scene bg quarto_noite
    show item notebook_aberto as notebook at notebook_na_mesa
    show screen memoria_do_dia
    developer_requirements "Você pode voltar aos documentos no notebook. O que você escreveu e as decisões da equipe continuam lá; agora podemos comparar o pedido com o que foi entregue."
    hide screen memoria_do_dia
    hide notebook
    return

testsuite inspecao_arte:
    enabled False

    before testcase:
        $ renpy._rw_arte_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
        $ renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0

    after testcase:
        $ persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_arte_prefs
        $ del renpy._rw_arte_prefs

    testcase dialogo_e_mesa:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "saude"
        $ [registrar(r["id"]) for r in route_records()[:2]]
        run Jump("rw_arte_dialogo")
        advance until "Você pode voltar aos documentos"
        pause 0.3
        assert eval renpy.get_widget("say", "who") is not None
        assert eval renpy.showing("notebook")
        screenshot rw_insp.cap("dialogo_mesa", maior)

    testcase objetos:
        parameter objeto = ["notebook_aberto", "celular", "bloco_de_notas", "caneta", "garrafinha"]
        $ persistent.texto_maior = False
        $ renpy.show("item " + objeto, at_list=[objeto_detalhe])
        pause 0.3
        screenshot rw_insp.cap("objeto_" + objeto)

    testcase mapa_por_horario:
        parameter hora = [9, 15, 20]
        $ chosen_job = "saude"
        $ im_iniciar(3)
        $ set_time(hora, 0)
        run Show("im_mapa", semana=3)
        pause until screen "im_mapa"
        pause 0.3
        screenshot rw_insp.cap("mapa_" + str(hora))

    testcase interior:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        $ im_iniciar(2)
        $ im_local = "campus_sala"
        run Show("im_interior", semana=2)
        pause until screen "im_interior"
        pause 0.3
        screenshot rw_insp.cap("campus_interior", maior)
