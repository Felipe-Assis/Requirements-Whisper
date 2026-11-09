# Inspeção opt-in. As capturas usam o destino externo de rw_insp.cap.
label rw_continuidade_retrato:
    scene expression rw_cont_bg
    show expression (rw_cont_cid + " " + rw_cont_attr) as rw_cont_pessoa at center_zoom
    $ renpy.say(getattr(store, rw_cont_cid), _("A mesma pessoa, em outra ocasião. Uma escolha que fizemos antes ainda faz parte desta conversa."))
    return

testsuite inspecao_continuidade:
    enabled False
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
            renpy._rw_cont_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            persistent.texto_maior = False
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ player_name = "Ana"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_cont_prefs
            del renpy._rw_cont_prefs

    testcase elenco_duas_roupas_tres_estados:
        parameter cid = ["saude_npc_recepcao", "saude_npc_ivo", "saude_npc_celia", "st_npc_joana", "st_npc_rayane", "st_npc_italo"]
        parameter attr = ["neutral", "thinking", "positive", "retorno_neutral", "retorno_thinking", "retorno_positive"]
        parameter escuro = [False, True]
        $ rw_cont_cid = cid
        $ rw_cont_attr = attr
        $ rw_cont_bg = "bg quarto_noite" if escuro else "bg startup_sala_vidro_dia"
        $ set_time(19 if escuro else 14, 30)
        run Jump("rw_continuidade_retrato")
        pause until eval renpy.showing("rw_cont_pessoa")
        pause 0.2
        screenshot rw_insp.cap("npc_" + cid + "_" + attr + ("_escuro" if escuro else "_claro"))

    testcase seis_encontros_reais:
        parameter indice = [23, 24, 25, 26, 27, 28]
        $ rw_figurino_caso = RW_FIGURINOS_CASOS[indice]
        $ chosen_job = rw_figurino_caso["route"]
        $ set_time(15, 0)
        $ renpy.scene()
        $ renpy.show("bg escritorio_medica" if chosen_job == "saude" else "bg startup_coworking_tarde")
        $ persistent.texto_maior = True
        run Jump("rw_teste_figurino_encontro")
        advance until eval rw_figurino_visivel(rw_figurino_caso) and renpy.get_say_image_tag() == rw_figurino_caso["id"]
        assert eval renpy.get_widget("say", "who") is not None
        pause 0.2
        screenshot rw_insp.cap("encontro_" + rw_figurino_caso["id"], True)

    testcase calendario_planejamento_e_mudanca:
        parameter maior = [False, True]
        $ chosen_job = "startup"
        $ persistent.texto_maior = maior
        $ agenda_preparar_semana(2)
        $ agenda_reservar(2, "terca", "grupo")
        $ agenda_reservar(2, "quinta", "aula")
        $ agenda_confirmar(2)
        run Show("agenda_semanal", semana=2)
        pause until screen "agenda_semanal"
        screenshot rw_insp.cap("agenda_planejada", maior)
        $ agenda_liberar(2, "quinta")
        $ renpy.restart_interaction()
        pause 0.2
        screenshot rw_insp.cap("agenda_renegociacao", maior)
        keysym "K_ESCAPE"

    testcase painel_da_entrega:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ chosen_job = rota
        $ persistent.texto_maior = maior
        if eval rota == "saude":
            $ sa_cadastro_aberta = True
            $ sa_cadastro_ensaiar("nome_ausente")
        elif eval rota == "startup":
            $ st_gastos_iniciar()
            $ st_gastos_patch("confirmar")
            $ st_gastos_ensaiar()
        else:
            $ co_farol_iniciar()
        $ projeto_publicar(rota)
        run Show("projeto_painel", rota=rota, publicar=True)
        pause until screen "projeto_painel"
        screenshot rw_insp.cap("entrega_" + rota, maior)
        keysym "K_ESCAPE"
