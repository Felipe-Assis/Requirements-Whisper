label rw_cidade_executar_oficina:
    call im_executar(2, ("acao", "cidade_oficina", "oficina", "cidade_oficina")) from _rw_cidade_oficina
    "Retorno da oficina."
    return

testsuite cidade_aberta:
    before testcase:
        python hide:
            renpy._rw_cidade_prefs = (_preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ renpy.hide_screen("quarto_ambiente")

    after testcase:
        python hide:
            _preferences.text_cps, _preferences.transitions = renpy._rw_cidade_prefs
            del renpy._rw_cidade_prefs

    testcase entradas_publicas_nao_abrem_conteudo_privado:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ im_iniciar(1)
        assert eval all(im_mapa_estado(1)["lugares"][l]["estado_lugar"] == "aberto" for l in ("instituto", "casarao", "torre_vertice"))
        assert eval not im_visita_disponivel("cidade_oficina", 1)
        assert eval "servidores" not in [s["id"] for s in im_pois(1) if s["estado"] == "aberto"]
        assert eval all(not im_quem_esta(p, 1) for p in ("cidade_instituto", "cidade_casarao", "cidade_torre"))
        assert eval not any(o["acao"] in ("mentoria", "observar", "ajudar", "estudar", "conversar") for o in im_opcoes(1) if o["poi"].startswith("cidade_"))
        $ im_local = "cidade_torre"
        $ rw_cidade_antes = (chosen_job, set(registros), set(pistas), set(contacts), energia_semana)
        $ rw_cidade_hora = game_hour * 60 + game_minute
        $ rw_cidade_min = im_minutos
        $ rw_cidade_op = im_preparar(1, ("acao", "cidade_torre", "visita_publica", "cidade_torre"))
        $ im_pagar_acao(rw_cidade_op)
        $ im_aplicar_recompensa(rw_cidade_op)
        assert eval rw_cidade_antes == (chosen_job, set(registros), set(pistas), set(contacts), energia_semana)
        assert eval (game_hour * 60 + game_minute, im_minutos) == (rw_cidade_hora + 15, rw_cidade_min - 15)
        assert eval im_preparar(1, rw_cidade_op["valor"]) is None
        assert eval any(o["poi"] == "cidade_casarao" for o in im_opcoes(1))

    testcase oficina_escolha_custo_e_save:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ energia_semana = 8
        $ im_iniciar(2)
        $ im_local = "cidade_oficina"
        $ set_time(16, 0)
        $ im_minutos = 120
        $ im_fim = (18, 0)
        $ rw_cidade_antes = (chosen_job, set(registros), set(pistas), set(contacts))
        run Jump("rw_cidade_executar_oficina")
        advance until screen "choice"
        click "Ouvir uma dúvida de quem visita a mostra"
        advance until "Retorno da oficina."
        assert eval (game_hour, game_minute, im_minutos, energia_semana) == (16, 45, 75, 7)
        assert eval cidade_oficinas[rota][2] == "escuta"
        assert eval rw_cidade_antes == (chosen_job, set(registros), set(pistas), set(contacts))
        assert eval im_preparar(2, ("acao", "cidade_oficina", "oficina", "cidade_oficina")) is None
        run FileSave("rw_cidade_oficina", confirm=False)
        pause 0.3
        $ cidade_oficinas.clear()
        $ im_local = "mesa"
        run FileLoad("rw_cidade_oficina", confirm=False)
        pause until eval im_local == "cidade_oficina"
        assert eval cidade_oficinas[rota][2] == "escuta"
        assert eval cidade_oficina_anterior(3) == "escuta"
        assert eval (game_hour, game_minute, im_minutos, energia_semana) == (16, 45, 75, 7)
        assert eval im_preparar(2, ("acao", "cidade_oficina", "oficina", "cidade_oficina")) is None

testsuite capturas_cidade_aberta:
    enabled False
    before testcase:
        python hide:
            renpy._rw_cidade_captura_prefs = (_preferences.text_cps, _preferences.transitions, persistent.texto_maior)
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ renpy.hide_screen("quarto_ambiente")
        $ chosen_job = "startup"
        $ im_iniciar(2)

    after testcase:
        python hide:
            _preferences.text_cps, _preferences.transitions, persistent.texto_maior = renpy._rw_cidade_captura_prefs
            del renpy._rw_cidade_captura_prefs

    testcase recepcoes:
        parameter sala = ["cidade_instituto", "cidade_casarao", "cidade_torre"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ im_local = sala
        run Jump("rw_teste_mundo_interior")
        pause until screen "im_interior"
        pause 0.3
        screenshot rw_insp.cap("recepcao_" + sala, maior)

    testcase facilitadora_oficina:
        $ im_local = "cidade_oficina"
        run Jump("rw_cidade_executar_oficina")
        advance until screen "choice"
        pause 0.3
        screenshot rw_insp.cap("cidade_oficina_daiana")
