label rw_teste_mundo_interior:
    call screen im_interior(im_semana_atual)
    if _return == "mapa":
        "Retorno das salas."
        return
    if isinstance(_return, (tuple, list)) and _return[0] == "visitar":
        call im_visitar(im_semana_atual, _return[1])
    else:
        call im_executar(im_semana_atual, _return)
    jump rw_teste_mundo_interior

testsuite mundo_rotina:
    before testcase:
        python hide:
            renpy._rw_mundo_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            persistent.texto_maior = False
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        $ im_iniciar(1)
        $ im_mostrar_local({"poi": im_local})

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_mundo_prefs
            del renpy._rw_mundo_prefs

    testcase periodo_do_mapa_segue_hora_atual:
        parameter hora = [5, 6, 11, 12, 17, 18, 19, 23]
        $ set_time(hora, 0)
        assert eval im_mapa_estado(1)["periodo"] == ("noite" if hora < 6 or hora >= 19 else "manha" if hora < 12 else "tarde")
        assert eval im_mapa_estado(1)["noite"] == (hora < 6 or hora >= 19)

    testcase retorno_noturno_nao_atrasa_relogio:
        $ set_time(15, 52)
        $ time_at_least(18, 0)
        assert eval (game_hour, game_minute) == (18, 0)
        $ set_time(20, 15)
        $ time_at_least(18, 0)
        assert eval (game_hour, game_minute) == (20, 15)

    testcase trocar_sala_sem_mapa_nem_custo:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_mundo_antes = (game_hour, game_minute, im_minutos, energia_semana, set(registros))
        run Jump("rw_teste_mundo_interior")
        pause until screen "im_interior"
        # A fonte maior exige rolagem para revelar Café; na normal,
        # o mesmo deslocamento o recorta acima do viewport.
        if eval maior:
            keysym "alt_K_DOWN"
            keysym "K_LALT"
            pause 0.1
        click id "im_sala_cafe"
        pause until eval im_local == "cafe" and renpy.get_screen("im_interior")
        assert eval (game_hour, game_minute, im_minutos, energia_semana, set(registros)) == rw_mundo_antes
        assert not screen "im_mapa"
        assert eval "servidores" not in [s["id"] for s in im_salas_predio(1)]
        keysym "alt_K_UP"
        keysym "K_LALT"
        pause 0.1
        click id "im_sala_sala_reunioes"
        pause until eval im_local == "sala_reunioes" and renpy.get_screen("im_interior")
        assert eval (game_hour, game_minute, im_minutos, energia_semana, set(registros)) == rw_mundo_antes
        keysym "K_ESCAPE"
        advance until "Retorno das salas."
        assert not screen "im_interior"

    testcase campus_custo_repeticao_e_save_load:
        $ im_local = "campus_sala"
        $ rw_mundo_registros = set(registros)
        run Jump("rw_teste_mundo_interior")
        pause until screen "im_interior"
        click id "im_acao_campus_sala_aula_campus_sala"
        advance until screen "universidade_aula"
        click id "uni_adiar"
        advance until screen "im_interior"
        assert eval (game_hour, game_minute, im_minutos, energia_semana) == (17, 0, 60, 7)
        assert eval registros == rw_mundo_registros
        assert eval [a["feita"] for a in campus_agenda(1)] == [True, False]
        assert eval im_preparar(1, ("acao", "campus_sala", "aula", "campus_sala")) is None
        run FileSave("rw_mundo_rotina", confirm=False)
        pause 0.3
        $ im_feitas.clear()
        $ im_local = "mesa"
        $ set_time(21, 0)
        run FileLoad("rw_mundo_rotina", confirm=False)
        pause until eval im_local == "campus_sala" and game_hour == 17
        assert eval im_minutos == 60 and energia_semana == 7
        assert eval [a["feita"] for a in campus_agenda(1)] == [True, False]
        assert screen "im_interior"

    testcase agenda_existe_nas_tres_rotas_sem_relogio_paralelo:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ im_iniciar(2)
        $ im_local = "campus_sala"
        assert eval len(MAPA_LUGARES) == 18 and len(MAPA_BAIRROS) == 7
        assert eval "casa_joice" in MAPA_LUGARES
        assert eval len(route_data()["intermissoes"]) == 8
        assert eval [o["acao"] for o in im_opcoes(2) if o["poi"] == "campus_sala"] == ["aula", "grupo"]
        assert eval campus_colega() in AMIGOS_DATA
        $ im_minutos = 44
        assert eval not [o for o in im_opcoes(2) if o["poi"] == "campus_sala"]

    testcase grupo_usa_colega_e_teto_de_amizade_existentes:
        $ im_local = "campus_sala"
        $ rw_mundo_colega = campus_colega()
        $ rw_mundo_amizade = get_friendship_point(rw_mundo_colega)
        run Jump("rw_teste_mundo_interior")
        pause until screen "im_interior"
        click id "im_acao_campus_sala_grupo_campus_sala"
        advance until screen "choice"
        click "Estudar na sala de sempre"
        advance until screen "choice"
        click "Encerrar por hoje, sem marcar outro encontro"
        advance until screen "im_interior"
        assert eval (game_hour, game_minute, im_minutos, energia_semana) == (16, 45, 75, 7)
        assert eval get_friendship_point(rw_mundo_colega) == rw_mundo_amizade + 0.5
        assert eval rw_mundo_colega in contacts

    testcase novidades_mostram_folha_grupo_e_preco_sem_cobrar:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ im_iniciar(1)
        $ im_local = "campus_sala"
        $ rw_mundo_antes = (game_hour, game_minute, im_minutos, energia_semana)
        $ rw_mundo_novos = mundo_novidades(1)
        assert eval [n["id"] for n in rw_mundo_novos] == ["grupo", "aula"]
        assert eval UNIVERSIDADE_TEMAS["fila"]["titulo"] in rw_mundo_novos[1]["texto"]
        assert eval rw_mundo_novos[1]["custo"] == "60 min · −1 energia"
        assert eval im_nome(campus_colega()) in rw_mundo_novos[0]["texto"] and rw_mundo_novos[0]["custo"] == "45 min · −1 energia"
        run Jump("rw_teste_mundo_interior")
        pause until screen "im_interior"
        assert eval (game_hour, game_minute, im_minutos, energia_semana) == rw_mundo_antes
        click id "im_interior_mapa"
        advance until "Retorno das salas."

    testcase releitura_sem_folha_nova_e_gratuita:
        $ im_local = "campus_sala"
        $ universidade_caderno = {"saude": {t: {"ideia": "", "aplicacao": None} for t in UNIVERSIDADE_TEMAS}}
        $ rw_mundo_novos = mundo_novidades(1)
        assert eval rw_mundo_novos[-1]["id"] == "aula" and rw_mundo_novos[-1]["gratis"]
        assert eval "não gasta tempo nem energia" in rw_mundo_novos[-1]["custo"]
        assert eval im_rotulo("aula", "campus_sala") == "Rever as folhas do curso aberto"

    testcase grupo_lembra_a_falta_uma_vez_e_cobra_uma_vez:
        $ im_local = "campus_sala"
        run Jump("rw_teste_mundo_interior")
        pause until screen "im_interior"
        click id "im_acao_campus_sala_grupo_campus_sala"
        advance until screen "choice"
        click "Estudar na sala de sempre"
        advance until screen "choice"
        click "Encerrar por hoje, sem marcar outro encontro"
        advance until screen "im_interior"
        click id "im_interior_mapa"
        advance until "Retorno das salas."
        $ agenda_preparar_semana(3)
        $ agenda_reservar(3, "terca", "grupo")
        $ agenda_fechar_noite(3, "terca")
        $ agenda_solicitar_quinta(3)
        $ agenda_renegociar_quinta(3, True)
        $ agenda_reservar(3, "quinta", "grupo")
        $ im_iniciar(3, bloco="quinta")
        assert eval campus_falta_grupo() == 3 and campus_novidade() is None
        assert eval "só companhia" in campus_titulo_grupo()
        assert eval not interior_retornos_disponiveis(campus_colega(), campus=True)
        $ rw_mundo_antes = (im_minutos, energia_semana)
        run Jump("rw_teste_mundo_interior")
        pause until screen "im_interior"
        click id "im_acao_campus_sala_grupo_campus_sala"
        advance until screen "choice"
        click "Estudar na sala de sempre"
        advance until "Senti sua falta na terça. Que bom que hoje deu."
        advance until screen "choice"
        click "Ler na mesma mesa"
        advance until screen "choice"
        click "Encerrar por hoje, sem marcar outro encontro"
        advance until screen "im_interior"
        assert eval (im_minutos, energia_semana) == (rw_mundo_antes[0] - 45, rw_mundo_antes[1] - 1)
        assert eval campus_falta_grupo() == 0
        assert eval ("falta", 3) in campus_assuntos_conversados["saude"]
        assert eval "grupo" not in [n["id"] for n in mundo_novidades(3)]

    testcase trajeto_usa_saldo_exato_e_mantem_interior_e_saidas:
        parameter maior = [False, True]
        parameter saida = ["mapa", "encerrar"]
        $ chosen_job = "startup"
        $ persistent.im_mapa_lista = False
        run Call("im_intermissao", 2)
        pause until screen "im_abertura_cartao"
        click id "im_abrir_mapa"
        advance until screen "im_mapa"
        $ im_minutos = 30
        $ rw_mundo_energia = energia_semana
        click id "im_lugar_predio_projeto"
        click id "im_entrar_campus_sala"
        pause until screen "cenario_endereco" timeout 10
        assert eval renpy.get_screen("cenario_endereco").scope["lugar"] == "predio_projeto"
        keysym "K_RETURN"
        pause until screen "im_interior" timeout 10
        assert eval im_local == "campus_sala" and im_minutos == 0
        assert eval (game_hour, game_minute) == (15, 30)
        assert eval energia_semana == rw_mundo_energia and im_registro_semana()["acoes"] == []
        assert eval im_registro_semana()["trajeto_min"] == 30
        assert eval not im_opcoes(2)
        $ persistent.texto_maior = maior
        keysym "K_PAGEDOWN"
        pause 0.2
        assert screen "im_interior"
        if eval saida == "mapa":
            click id "im_interior_mapa"
            pause until screen "im_mapa"
            assert eval im_minutos == 0
            click id "im_encerrar"
        else:
            click id "im_interior_encerrar"
        pause until screen "cenario_endereco" timeout 10
        assert eval renpy.get_screen("cenario_endereco").scope["lugar"] == "republica"
        keysym "K_RETURN"
        pause until screen "im_resumo" timeout 10
        assert eval im_registro_semana()["acoes"] == []
        assert eval im_registro_semana()["trajeto_min"] == 30
        click id "im_resumo_continuar"
        pause until eval im_semana_atual == 0

    testcase teclado_rola_acoes_e_salas_separadamente:
        $ persistent.texto_maior = True
        $ chosen_job = "startup"
        $ im_iniciar(6)
        $ im_local = "mesa"
        run Jump("rw_teste_mundo_interior")
        pause until screen "im_interior"
        keysym "K_PAGEDOWN"
        pause 0.2
        assert eval renpy.get_screen("im_interior").scope["rolagem_acoes"].value > 0
        assert eval renpy.get_screen("im_interior").scope["rolagem_salas"].value == 0
        $ rw_mundo_scroll_acoes = renpy.get_screen("im_interior").scope["rolagem_acoes"].value
        keysym "alt_K_DOWN"
        keysym "K_LALT"
        pause 0.2
        assert eval renpy.get_screen("im_interior").scope["rolagem_salas"].value > 0
        assert eval renpy.get_screen("im_interior").scope["rolagem_acoes"].value == rw_mundo_scroll_acoes
        click id "im_interior_mapa"
        advance until "Retorno das salas."
