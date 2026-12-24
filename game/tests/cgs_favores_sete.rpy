# Consumidores reais com estados de entrada controlados; não simula campanha inteira.
testsuite cgs_favores_sete:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
            renpy._rw_sete_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ rw_contatos_trocados()
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ favores_aceitos, favores_dados, favores_itens = {}, {}, {}
        $ chosen_job = "saude"
        $ im_bloco_atual = "principal"
        $ im_semana_atual = 5
        $ cg_vistas = []
        $ rw_pv_etapa = "preparar"
        $ hud_avisos_limpar()

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_sete_prefs
            del renpy._rw_sete_prefs

    testcase preparo_contextos_e_cancelamento:
        parameter caso = [("cineclube", "favor_cine_foyer"), ("portfolio", "favor_galeria_corredor"), ("academia", "favor_academia_recepcao"), ("voluntariado", "favor_pontes_sala"), ("animais", "favor_pontes_sala")]
        parameter hora = [11, 16, 19]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ set_time(hora, 0)
        $ rw_sete_id, rw_pv_poi = caso
        $ rw_pv_label = "favor_historia_" + rw_sete_id
        $ rw_sete_antes = (game_hour, game_minute, energia_diaria)
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        assert eval cg_ativa is None and not cg_vistas
        click "Aceitar este favor"
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until eval cg_ativa == "favor_" + rw_sete_id
        assert eval renpy.showing("cg_" + cg_ativa, layer="cg")
        assert eval not cenario_informacao_visivel() and not localidades_conteudo_visivel("pontes")
        assert eval rw_sete_antes == (game_hour, game_minute, energia_diaria)
        run Function(hud_avisos_limpar)
        run Hide("favor_aceito_aviso")
        run Function(renpy.restart_interaction)
        pause 0.2
        screenshot rw_insp.cap(rw_sete_id + "_h" + str(hora), maior)
        advance until screen "favor_folha"
        assert eval cg_ativa is None and not renpy.get_showing_tags("cg")
        run Function(hud_avisos_limpar)
        run Hide("favor_aceito_aviso")
        run Function(renpy.restart_interaction)
        pause 0.2
        screenshot rw_insp.cap(rw_sete_id + "_retorno_h" + str(hora), maior)
        keysym "K_ESCAPE"
        advance until "Fim da cena de teste."
        assert eval rw_pv_retorno is False and cg_ativa is None
        assert eval not favor_estado(rw_sete_id)["concluido"]

    testcase recusa_sem_cg:
        parameter caso = [("cineclube", "favor_cine_foyer"), ("portfolio", "favor_galeria_corredor"), ("academia", "favor_academia_recepcao"), ("voluntariado", "favor_pontes_sala"), ("animais", "favor_pontes_sala"), ("feira", "favor_praca"), ("jantar", "favor_republica_cozinha"), ("varal_chuva", "favor_aterro")]
        $ rw_sete_id, rw_pv_poi = caso
        $ rw_pv_label = "favor_historia_" + rw_sete_id
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Recusar este favor"
        advance until "Fim da cena de teste."
        assert eval rw_pv_retorno is False and not cg_vistas and cg_ativa is None

    testcase lote2_preparos:
        parameter caso = [("feira", "favor_praca", 7), ("jantar", "favor_republica_cozinha", 3), ("varal_chuva", "favor_aterro", 5), ("campus_avesso", "campus_sala", 6)]
        parameter hora = [11, 16, 19]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ set_time(hora, 0)
        $ rw_sete_id, rw_pv_poi, im_semana_atual = caso
        $ rw_pv_label = "favor_historia_" + rw_sete_id
        $ rw_sete_antes = (game_hour, game_minute, energia_diaria)
        $ rw_lote2_cg = "favor_" + rw_sete_id + ("_noite" if hora == 19 and rw_sete_id in ("feira", "varal_chuva") else "")
        if eval rw_sete_id == "campus_avesso":
            $ rw_pv_etapa = "selecionar"
            $ favor_iniciar("campus_avesso")
            $ favor_escolher("campus_avesso", "quadros", ("banco", "corrimao", "sala"))
        run Jump("rw_pv_chamar")
        if eval rw_sete_id != "campus_avesso":
            advance until screen "choice"
            assert eval cg_ativa is None and not cg_vistas
            run Function(hud_avisos_limpar)
            screenshot rw_insp.cap(rw_sete_id + "_entrada_h" + str(hora), maior)
            click "Aceitar este favor"
            if eval rw_sete_id != "varal_chuva":
                advance until screen "favor_folha"
                click id "favor_voltar"
        advance until eval cg_ativa == rw_lote2_cg
        assert eval renpy.showing("cg_" + rw_lote2_cg, layer="cg")
        assert eval rw_sete_antes == (game_hour, game_minute, energia_diaria)
        assert eval not favor_estado(rw_sete_id)["concluido"]
        assert eval not favor_historia_valor(rw_sete_id, "composicao") and not favor_historia_valor(rw_sete_id, "destino")
        # O salto controlado pode chegar à CG antes do crossfade do local terminar.
        $ renpy._rw_lote2_musica = rw_audio_resolve(*rw_audio_context)[0]
        pause until eval renpy.music.get_playing() == renpy._rw_lote2_musica timeout 5
        run Function(hud_avisos_limpar)
        run Hide("favor_aceito_aviso")
        run Function(renpy.restart_interaction)
        pause .2
        screenshot rw_insp.cap(rw_sete_id + "_h" + str(hora), maior)
        if eval rw_sete_id == "feira":
            advance until screen "choice"
        elif eval rw_sete_id == "campus_avesso":
            # A mesa de montagem fica sobre a CG; desistir dela retira a CG.
            advance until screen "campus_mesa_montagem"
            assert eval cg_ativa == rw_lote2_cg
            keysym "K_ESCAPE"
            advance until "Fim da cena de teste."
            assert eval rw_pv_retorno is False and not favor_historia_valor("campus_avesso", "ordem")
        else:
            advance until screen "favor_folha"
        assert eval cg_ativa is None and not renpy.get_showing_tags("cg")
        assert eval renpy.music.get_playing() == renpy._rw_lote2_musica
        screenshot rw_insp.cap(rw_sete_id + "_saida_h" + str(hora), maior)
        if eval rw_sete_id == "feira":
            assert eval not favor_historia_valor("feira", "escolha") and not favor_estado("feira")["concluido"]
        elif eval rw_sete_id == "campus_avesso":
            assert eval not favor_estado("campus_avesso")["concluido"]
        else:
            if eval rw_sete_id == "varal_chuva":
                click id "favor_voltar"
                advance until screen "favor_folha"
            keysym "K_ESCAPE"
            advance until "Fim da cena de teste."
            assert eval rw_pv_retorno is False and cg_ativa is None
            assert eval not favor_estado(rw_sete_id)["concluido"]

    testcase campus_sem_fotos_sem_cg:
        $ rw_pv_label, rw_pv_poi, rw_pv_etapa = "favor_historia_campus_avesso", "campus_sala", "selecionar"
        run Jump("rw_pv_chamar")
        advance until "Fim da cena de teste."
        assert eval rw_pv_retorno is False and not cg_vistas and not favor_estado("campus_avesso")["concluido"]

    testcase varal_retorno_exposicao:
        parameter hora = [11, 19]
        parameter maior = [False, True]
        parameter composicao = ["rodizio", "historia", "segunda_etapa"]
        $ persistent.texto_maior = maior
        $ set_time(hora, 0)
        $ favor_iniciar("varal_chuva")
        $ favor_escolher("varal_chuva", "composicao", composicao)
        $ favor_retornar("varal_chuva", "preparar")
        $ favor_concluir("varal_chuva", "montagem_confirmada")
        $ rw_pv_label, rw_pv_poi, rw_pv_etapa = "favor_historia_varal_chuva", "favor_aterro", "retorno"
        run Jump("rw_pv_chamar")
        if eval composicao == "rodizio":
            advance until "Minha mãe achou"
        elif eval composicao == "historia":
            advance until "Deixei a história"
        else:
            advance until "Ainda não liberaram"
        assert eval cg_ativa is None and renpy.showing("varal_exposicao")
        assert eval favor_sala_bg("favor_aterro", 5) == ("favor_aterro_abrigo_noite" if hora == 19 else "favor_aterro_abrigo_exposicao")
        run Function(hud_avisos_limpar)
        pause .2
        screenshot rw_insp.cap("varal_exposicao_" + composicao + "_h" + str(hora), maior)

    testcase varal_noite_save_load_rollback:
        $ persistent.texto_maior = True
        $ set_time(19, 0)
        $ rw_pv_label, rw_pv_poi = "favor_historia_varal_chuva", "favor_aterro"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until eval cg_ativa == "favor_varal_chuva_noite"
        $ renpy._rw_lote2_musica = rw_audio_resolve(*rw_audio_context)[0]
        pause until eval renpy.music.get_playing() == renpy._rw_lote2_musica timeout 5
        run FileSave("varal", page="cgs_lote2", confirm=False)
        advance until screen "favor_folha"
        assert eval cg_ativa is None
        run FileLoad("varal", page="cgs_lote2", confirm=False)
        pause until eval cg_ativa == "favor_varal_chuva_noite"
        assert eval renpy.showing("cg_favor_varal_chuva_noite", layer="cg")
        # O roteiro expandido tem falas de Dora e Iara depois da CG: voltar a partir da folha cai numa fala
        # sem CG. O rollback que interessa é o de dentro da CG; o de fora tem o estado verdadeiro, sem CG.
        advance until "Mas dá para ver o dia mudando."
        run Rollback()
        pause until screen "say"
        assert eval cg_ativa == "favor_varal_chuva_noite"
        advance until screen "favor_folha"
        run Rollback()
        pause until screen "say"
        assert eval cg_ativa is None and renpy.get_say_image_tag() == "favor_iara"
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until screen "favor_folha"
        keysym "K_ESCAPE"
        advance until "Fim da cena de teste."
        assert eval cg_ativa is None and not renpy.showing("varal_exposicao")
        assert eval renpy.music.get_playing() == renpy._rw_lote2_musica
        assert eval not favor_estado("varal_chuva")["concluido"]

    testcase mostra_somente_dupla:
        parameter formato = ["mesa", "seta", "dupla"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ im_semana_atual = 4
        $ rw_pv_label, rw_pv_etapa, rw_pv_poi = "favor_historia_mostra", "evento", "cidade_oficina"
        run Jump("rw_pv_chamar")
        advance until screen "favor_folha"
        if eval formato == "mesa":
            click id "favor_opcao_0"
        elif eval formato == "seta":
            click id "favor_opcao_1"
        else:
            click id "favor_opcao_2"
        click id "favor_confirmar"
        if eval formato == "dupla":
            advance until eval cg_ativa == "favor_mostra"
            assert eval not cenario_informacao_visivel()
            run Function(hud_avisos_limpar)
            run Hide("favor_aceito_aviso")
            run Function(renpy.restart_interaction)
            pause 0.2
            screenshot rw_insp.cap("mostra_dupla", maior)
        advance until screen "choice" timeout 45
        click "Por enquanto, só nesta"
        pause until not screen "choice"
        advance until "Tenho um guarda-chuva em casa"
        assert eval cg_ativa is None and (("favor_mostra" in cg_vistas) == (formato == "dupla"))
        run Function(hud_avisos_limpar)
        run Hide("favor_aceito_aviso")
        run Function(renpy.restart_interaction)
        pause 0.2
        screenshot rw_insp.cap("mostra_retorno_" + formato, maior)

    testcase catalogo_retorno_sem_antecipar_aprovacao:
        parameter hora = [11, 16, 19]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ set_time(hora, 0)
        $ favor_iniciar("catalogo")
        $ rw_pv_label, rw_pv_etapa, rw_pv_poi = "favor_historia_catalogo", "retorno", "favor_galeria_balcao"
        run Jump("rw_pv_chamar")
        advance until eval cg_ativa == "favor_catalogo"
        assert eval not favor_historia_valor("catalogo", "risco")
        run Function(hud_avisos_limpar)
        run Hide("favor_aceito_aviso")
        run Function(renpy.restart_interaction)
        pause 0.2
        screenshot rw_insp.cap("catalogo_h" + str(hora), maior)
        advance until screen "choice"
        assert eval cg_ativa is None
        run Function(hud_avisos_limpar)
        run Hide("favor_aceito_aviso")
        run Function(renpy.restart_interaction)
        pause 0.2
        screenshot rw_insp.cap("catalogo_retorno_h" + str(hora), maior)
        click "Pedir foto mais próxima antes de mudar"
        advance until screen "choice"
        assert eval favor_historia_valor("catalogo", "risco") == "detalhe_pendente"

    testcase bento_plantao_save_load_rollback:
        parameter hora = [11, 19]
        $ persistent.texto_maior = True
        $ set_time(hora, 0)
        $ favor_escolher("voluntariado", "convite", "recusado")
        $ rw_pv_label, rw_pv_poi = "favor_historia_animais", "favor_pontes_sala"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        assert eval "plantao" in favor_sala_bg("favor_pontes_sala", 5)
        click "Aceitar este favor"
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until eval cg_ativa == "favor_animais"
        run Function(hud_avisos_limpar)
        run Hide("favor_aceito_aviso")
        run Function(renpy.restart_interaction)
        pause 0.2
        screenshot rw_insp.cap("bento_plantao_h" + str(hora), True)
        run FileSave("rw_sete", page="cgs_sete", confirm=False)
        advance until screen "favor_folha"
        assert eval cg_ativa is None
        run FileLoad("rw_sete", page="cgs_sete", confirm=False)
        pause until eval cg_ativa == "favor_animais"
        assert eval renpy.showing("cg_favor_animais", layer="cg")
        advance until screen "favor_folha"
        run Rollback()
        pause until screen "say"
        assert eval cg_ativa == "favor_animais"
        advance until screen "favor_folha"
        keysym "K_ESCAPE"
        advance until "Fim da cena de teste."
        assert eval cg_ativa is None and not renpy.showing("favor_animal")

    testcase prova_devolutiva_sem_antecipar_revisao:
        parameter hora = [11, 16, 19]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ set_time(hora, 0)
        $ rw_pv_label, rw_pv_poi, rw_pv_etapa = "favor_historia_prova", "campus_sala", "retorno"
        $ favor_iniciar("prova")
        $ favor_escolher("prova", "resposta_1", "registro")
        $ favor_escolher("prova", "resposta_2", "regra")
        $ favor_escolher("prova", "nota_original", 4)
        run Jump("rw_pv_chamar")
        advance until eval cg_ativa == "favor_prova"
        run Function(hud_avisos_limpar)
        run Hide("favor_aceito_aviso")
        run Function(renpy.restart_interaction)
        pause .2
        assert eval favor_historia_valor("prova", "nota_original") == 4 and not favor_historia_valor("prova", "nota_revisada")
        screenshot rw_insp.cap("prova_h" + str(hora), maior)
        advance until screen "favor_folha"
        assert eval cg_ativa is None and not renpy.get_showing_tags("cg")
        click id "favor_voltar"
        advance until screen "choice"
        click "Guardar a primeira versão para pensar depois"
        advance until screen "choice"
        assert eval not favor_historia_valor("prova", "nota_revisada")
