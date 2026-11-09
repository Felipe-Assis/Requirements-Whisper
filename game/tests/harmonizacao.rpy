# Capturas opt-in da composição atual; nomes e caminhos vêm das declarações do jogo.
label rw_harmonizacao_trio:
    scene expression rw_harm_bg
    show expression ("st_qualidade " + rw_harm_lorena) as st_qualidade at left_zoom
    show expression (rw_harm_npc + " " + rw_harm_npc_attr) as rw_harm_convidada at center_zoom
    show expression ("st_estudante " + rw_harm_bia) as st_estudante at right_zoom
    "Lorena, Bia e a participante do encontro."
    return

label rw_harmonizacao_contatos:
    call screen contacts_screen
    "A lista de contatos foi fechada."
    return

testsuite harmonizacao:
    enabled False

    before testcase:
        python hide:
            renpy._rw_harm_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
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
        $ chosen_job = "startup"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_harm_prefs
            del renpy._rw_harm_prefs

    testcase trio_duas_roupas:
        parameter alternativa = [False, True]
        parameter estado = ["neutral", "thinking", "positive"]
        parameter escuro = [False, True]
        $ set_time(19 if escuro else 15, 0)
        $ rw_harm_bg = "bg quarto_noite" if escuro else "bg startup_coworking_tarde"
        $ rw_harm_lorena = ("pesquisa_" + estado) if alternativa else estado
        $ rw_harm_bia = ("retorno" if estado == "neutral" else "retorno_" + estado) if alternativa else estado
        $ rw_harm_npc = "st_npc_rayane" if alternativa else "st_npc_joana"
        $ rw_harm_npc_attr = "retorno_" + estado if alternativa else estado
        run Jump("rw_harmonizacao_trio")
        pause until eval rw_figurino_visivel({"id": "st_qualidade", "attr": rw_harm_lorena, "dynamic": True}) and rw_figurino_visivel({"id": "st_estudante", "attr": rw_harm_bia, "dynamic": True})
        assert eval renpy.showing("rw_harm_convidada")
        assert eval renpy.get_say_image_tag() is None
        pause 0.3
        screenshot rw_insp.cap("harmonizacao_trio_" + ("alternativa_" if alternativa else "original_") + estado + ("_escuro" if escuro else "_claro"))

    testcase retratos_nos_contatos:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ contato_st_qualidade = True
        $ contato_st_estudante = True
        $ disponivel_st_qualidade = True
        $ disponivel_st_estudante = True
        assert eval AMIGOS_DATA["st_qualidade"]["portrait"] == "images/evolucao/harmonizacao/lorena_portrait.png"
        assert eval AMIGOS_DATA["st_estudante"]["portrait"] == "images/evolucao/harmonizacao/bia_portrait.png"
        assert eval im_retrato("st_qualidade", 56) is not None and im_retrato("st_estudante", 56) is not None
        run Jump("rw_harmonizacao_contatos")
        pause until screen "contacts_screen"
        pause 0.3
        screenshot rw_insp.cap("harmonizacao_contatos", maior)
        click id "contatos_fechar"
        advance until "A lista de contatos foi fechada."
        assert not screen "contacts_screen"
