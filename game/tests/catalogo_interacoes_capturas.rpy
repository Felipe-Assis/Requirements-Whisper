# Opt-in: capturas das três oficinas, sem mutar resultados da campanha.
# Saída PNG: RW_INSPECAO_DIR/RW_INSPECAO_FASE. Use Ren'Py test
# catalogo_interacoes_capturas e savedir isolado em X:.
label rw_catalogo_farol_captura:
    call screen co_oficina_farol("resolucao", em_cena=False)
    return

label rw_catalogo_agenda:
    $ chosen_job = "startup"
    $ agenda_semana_atual = 2
    $ agenda_preparar_semana(2)
    call screen agenda_semanal(semana=2, fechar_com_return=True)
    "Fim da tela de agenda."
    return

label rw_catalogo_mapa:
    call screen im_mapa(im_semana_atual)
    return

label rw_catalogo_agenda_presenca:
    call screen agenda_semanal(semana=3, fechar_com_return=True)
    "Fim da tela de agenda com presenca."
    return

label rw_catalogo_ambiguidade:
    $ rw_cat_amb_id = "saude_amb_historico"
    $ amb_resultados.pop(rw_cat_amb_id, None)
    $ amb_iniciar(rw_cat_amb_id)
    call screen amb_marcar(rw_cat_amb_id, "marcar")
    $ rw_cat_amb_fase = amb_conferir(rw_cat_amb_id, _return)
    call screen amb_marcar(rw_cat_amb_id, "conferido")
    "Fim da tela de orientacao de ambiguidade."
    return

label rw_catalogo_ambiguidade_resultado:
    $ rw_cat_amb_id = "saude_amb_historico"
    $ amb_resultados.pop(rw_cat_amb_id, None)
    $ amb_iniciar(rw_cat_amb_id)
    call screen amb_marcar(rw_cat_amb_id, "marcar")
    if _return == "resolver":
        $ amb_resolver(rw_cat_amb_id)
        call screen amb_marcar(rw_cat_amb_id, "resultado")
    "Fim da tela de resultado de ambiguidade."
    return

testsuite catalogo_interacoes_capturas:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            renpy._rw_catalogo_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            ts._test.timeout = 90
            _preferences.text_cps = 0
            _preferences.transitions = 0
            persistent.texto_maior = False
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ player_name = "Ana"
        $ player_gender = "Feminino"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_catalogo_prefs
            del renpy._rw_catalogo_prefs

    testcase saude_entrada_interacao_ajuda_resultado:
        $ chosen_job = "saude"
        $ bugs_detectados = 2
        $ tempo_gasto = 4
        run Jump("rw_teste_oficina_saude_ui")
        pause until screen "sa_oficina_cadastro_tela"
        screenshot rw_insp.cap("catalogo_saude_entrada")
        click id "sa_cadastro_passo_validar"
        pause until eval sa_cadastro_selecionado == "validar"
        click id "sa_cadastro_posicao_0"
        pause until eval sa_cadastro_ordem == ["validar", "gravar", "duplicidade"]
        assert eval sa_cadastro_ordem == ["validar", "gravar", "duplicidade"]
        screenshot rw_insp.cap("catalogo_saude_ordem")

        # Retorna a ordem observada antes de ensaiar a duplicata: gravar antes de validar.
        click id "sa_cadastro_passo_gravar"
        pause until eval sa_cadastro_selecionado == "gravar"
        click id "sa_cadastro_posicao_0"
        pause until eval sa_cadastro_ordem == ["gravar", "validar", "duplicidade"]
        run Function(renpy.get_widget("sa_oficina_cadastro_tela", "sa_cadastro_rolagem").yadjustment.change, 520)
        click id "sa_cadastro_teste_duplicata"
        pause until eval sa_cadastro_caso == "duplicata" and "duplicata" in sa_cadastro_resultados
        assert eval sa_cadastro_resultados["duplicata"]["resultado"] == "duplicata"
        assert eval sa_cadastro_resultados["duplicata"]["indevida"] is True
        assert eval len(sa_cadastro_resultados["duplicata"]["depois"]) > len(sa_cadastro_resultados["duplicata"]["antes"])
        pause until eval renpy.get_widget("sa_oficina_cadastro_tela", "sa_cadastro_resultado") is not None
        screenshot rw_insp.cap("catalogo_saude_resultado")
        click id "sa_cadastro_resolver"
        pause until screen "aprendizagem_oficina_orientacao"
        screenshot rw_insp.cap("catalogo_saude_ajuda")
        click id "oficina_orientacao_voltar"
        pause until not screen "aprendizagem_oficina_orientacao"
        keysym "K_ESCAPE"

    testcase startup_entrada_interacao_ajuda_resultado:
        $ chosen_job = "startup"
        $ st_gastos_iniciar()
        run Jump("rw_teste_oficina_trocado")
        pause until screen "st_gastos_tela"
        screenshot rw_insp.cap("catalogo_startup_entrada")
        click id "st_gastos_excluir_AL-18"
        pause 0.2
        screenshot rw_insp.cap("catalogo_startup_confirmacao")
        click id "st_gastos_resolver"
        pause until screen "aprendizagem_oficina_orientacao"
        screenshot rw_insp.cap("catalogo_startup_ajuda")
        click id "oficina_orientacao_voltar"
        pause until not screen "aprendizagem_oficina_orientacao"
        click id "st_gastos_confirmar"
        pause 0.2
        screenshot rw_insp.cap("catalogo_startup_resultado")
        keysym "K_ESCAPE"

    testcase corporativo_entrada_interacao_ajuda_resultado:
        $ chosen_job = "corporativo"
        $ co_farol_iniciar()
        run Jump("rw_catalogo_farol_captura")
        pause until screen "co_oficina_farol"
        screenshot rw_insp.cap("catalogo_corporativo_entrada")
        click id "co_farol_patch_atomico"
        pause 0.2
        screenshot rw_insp.cap("catalogo_corporativo_patch")
        click id "co_farol_legado"
        pause 0.2
        screenshot rw_insp.cap("catalogo_corporativo_resultado")
        click id "co_farol_resolver"
        pause until screen "aprendizagem_oficina_orientacao"
        screenshot rw_insp.cap("catalogo_corporativo_ajuda")
        click id "oficina_orientacao_voltar"
        pause until not screen "aprendizagem_oficina_orientacao"
        keysym "K_ESCAPE"

    testcase agenda_reserva_sem_presenca:
        $ agenda_semanas.clear()
        $ chosen_job = "startup"
        $ agenda_semana_atual = 2
        $ agenda_preparar_semana(2)
        $ im_minutos = 180
        $ energia_semana = 8
        $ rw_agenda_antes = (im_minutos, energia_semana)
        run Jump("rw_catalogo_agenda")
        pause until screen "agenda_semanal"
        screenshot rw_insp.cap("catalogo_agenda_disponivel")
        click id "agenda_grupo_terca"
        pause until eval agenda_estado(2)["reservas"] == {"terca": "grupo"}
        assert eval (im_minutos, energia_semana) == rw_agenda_antes
        assert eval not agenda_estado(2)["realizadas"]
        screenshot rw_insp.cap("catalogo_agenda_reserva_grupo")
        click id "agenda_fechar"
        advance until "Fim da tela de agenda."

    testcase agenda_presenca_registrada:
        $ agenda_semanas.clear()
        $ chosen_job = "startup"
        $ agenda_semana_atual = 3
        $ im_semana_atual = 3
        $ agenda_preparar_semana(3)
        $ agenda_reservar(3, "terca", "grupo")
        $ set_time(19, 10)
        $ energia_semana = 8
        $ im_iniciar(3, bloco="terca")
        $ rw_catalogo_op = im_preparar(3, ("acao", "campus_sala", "grupo", "campus_sala"))
        $ im_pagar_acao(rw_catalogo_op)
        $ im_pagar_acao(rw_catalogo_op)
        $ im_aplicar_recompensa(rw_catalogo_op)
        $ im_aplicar_recompensa(rw_catalogo_op)
        assert eval agenda_estado(3)["realizadas"][im_bloco_atual] == "grupo"
        run Jump("rw_catalogo_agenda_presenca")
        pause until screen "agenda_semanal"
        screenshot rw_insp.cap("catalogo_agenda_presenca")
        click id "agenda_fechar"
        advance until "Fim da tela de agenda com presenca."

    testcase ambiguidade_marcar_ajuda_e_resultado:
        run Jump("rw_catalogo_ambiguidade")
        pause until screen "amb_marcar"
        screenshot rw_insp.cap("catalogo_ambiguidade_entrada")
        click id "amb_termo_rapida"
        screenshot rw_insp.cap("catalogo_ambiguidade_marcacao")
        click id "amb_conferir"
        pause until eval renpy.get_screen("amb_marcar").scope.get("fase") == "conferido"
        screenshot rw_insp.cap("catalogo_ambiguidade_ajuda")
        click id "amb_continuar"
        advance until "Fim da tela de orientacao de ambiguidade."
        run Jump("rw_catalogo_ambiguidade_resultado")
        pause until screen "amb_marcar"
        click id "amb_resolver"
        pause until eval renpy.get_screen("amb_marcar").scope.get("fase") == "resultado"
        screenshot rw_insp.cap("catalogo_ambiguidade_resultado")
        click id "amb_continuar"
        advance until "Fim da tela de resultado de ambiguidade."

    testcase preferencias_e_salvar_carregar:
        $ persistent.texto_maior = False
        run ShowMenu("preferences")
        pause until screen "preferences"
        screenshot rw_insp.cap("catalogo_preferencias")
        keysym "K_ESCAPE"
        pause until screen "say"
        run ShowMenu("save")
        pause until screen "save"
        screenshot rw_insp.cap("catalogo_save_slots_vazio")
        keysym "K_ESCAPE"
        pause until screen "say"
        run FileSave("catalogo_interacoes_slot", confirm=False)
        run ShowMenu("load")
        pause until screen "load"
        screenshot rw_insp.cap("catalogo_load_slots")
        keysym "K_ESCAPE"

    testcase mapa_visao_e_local:
        $ chosen_job = "saude"
        $ im_semana_atual = 3
        $ im_iniciar(3)
        $ im_minutos = 240
        $ set_time(14, 0)
        $ hud_avisos_limpar()
        $ persistent.im_mapa_lista = False
        run Jump("rw_catalogo_mapa")
        pause until screen "im_mapa"
        screenshot rw_insp.cap("catalogo_mapa_visao_geral")
        click id "im_lugar_cineclube"
        pause 0.2
        assert screen "im_mapa"
        screenshot rw_insp.cap("catalogo_mapa_local_cineclube")
        assert eval im_minutos == 240
        click id "im_encerrar"


    testcase resumo_rota_final_estado_simulado:
        $ chosen_job = "saude"
        $ registrar("saude_reg_ciclo")
        $ inventario.append("medalha_estudioso")
        $ decisao("rw_catalogo_d1", True)
        $ escritas["rw_catalogo"] = {"req": "Requisito de ensaio", "crit": "Criterio de ensaio", "checks": 1, "status": "confirmado"}
        run Jump("scene_epilogo_conquistas_final")
        advance until screen "choice"
        click "Agradecer e guardar o plano"
        advance until screen "epilogo_quarto"
        assert eval projeto_avaliar("saude")["status"] == "nao_avaliado"
        # O resumo é consulta do notebook no quarto final.
        click id "epi_notebook"
        pause until screen "epilogo_painel"
        click id "epi_resumo"
        pause until screen "resumo_rota"
        click id "retro_avancar"
        pause 0.1
        click id "retro_avancar"
        pause until eval renpy.get_widget("resumo_rota", "resumo_registros") is not None
        assert eval "1 de 8" in renpy.get_widget("resumo_rota", "resumo_registros").text[0]
        assert eval len([a for a in route_achievements() if achievement_unlocked(a)]) == 1
        pause 0.3
        screenshot rw_insp.cap("catalogo_resumo_rota_estado_simulado")
        keysym "K_PAGEDOWN"
        pause 0.3
        screenshot rw_insp.cap("catalogo_resumo_rota_rolado_simulado")
        click id "resumo_continuar"
        pause until not screen "resumo_rota"
