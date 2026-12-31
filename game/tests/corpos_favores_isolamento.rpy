testsuite corpos_favores_isolamento:
    enabled False
    before testcase:
        python hide:
            renpy._corpos_iso_prefs = (_preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ favores_aceitos, favores_dados, favores_itens = {}, {}, {}
        $ chosen_job, im_bloco_atual, im_semana_atual = "saude", "principal", 7
        $ set_time(19, 0)
        $ rw_pv_etapa = "preparar"
        $ corpo_tags = ("favor_dora", "favor_iara", "favor_lia", "favor_guto", "favor_nair", "favor_ademar", "favor_nina")
        $ hud_avisos_limpar()
    after testcase:
        python hide:
            _preferences.text_cps, _preferences.transitions = renpy._corpos_iso_prefs
            del renpy._corpos_iso_prefs

    testcase cg_sem_corpo_ou_retrato:
        parameter caso = [("varal_chuva", "favor_aterro"), ("jantar", "favor_republica_cozinha"), ("feira", "favor_praca"), ("cineclube", "favor_cine_foyer")]
        $ historia, rw_pv_poi = caso
        $ rw_pv_label = "favor_historia_" + historia
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Aceitar este favor"
        if eval historia != "varal_chuva":
            advance until screen "favor_folha"
            click id "favor_voltar"
        advance until eval cg_ativa is not None
        assert eval not any(renpy.showing(t) for t in corpo_tags)
        assert eval retrato_remoto_na_fala() is None
        advance until eval cg_ativa is None
        assert eval any(renpy.showing(t) for t in corpo_tags)

    testcase cancelamento_folha_limpa:
        parameter caso = [("varal_chuva", "favor_aterro"), ("jantar", "favor_republica_cozinha"), ("cineclube", "favor_cine_foyer"), ("concurso_joice", "favor_mercado_atelie")]
        $ historia, rw_pv_poi = caso
        $ rw_pv_label = "favor_historia_" + historia
        $ corpo_custos = (game_hour, game_minute, energia_diaria)
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Aceitar este favor"
        if eval historia != "concurso_joice":
            advance until screen "favor_folha"
            click id "favor_voltar"
        advance until eval renpy.get_screen("favor_folha") and bool(renpy.get_screen("favor_folha").scope["opcoes"])
        keysym "K_ESCAPE"
        advance until "Fim da cena de teste."
        assert eval rw_pv_retorno is False and cg_ativa is None
        assert eval not any(renpy.showing(t) for t in corpo_tags)
        assert eval corpo_custos == (game_hour, game_minute, energia_diaria)

    testcase projecao_sem_corpo:
        parameter formato = ["curta", "comentada"]
        $ rw_pv_label, rw_pv_etapa, rw_pv_poi = "favor_historia_cineclube", "evento", "favor_cine_sala"
        $ favor_escolher("cineclube", "formato", formato)
        run Jump("rw_pv_chamar")
        advance until screen "cinema_quadro"
        assert eval not renpy.showing("favor_ademar")
        assert eval retrato_remoto_na_fala() is None
        keysym "K_RETURN"
        pause until eval renpy.get_screen("cinema_quadro") and "toalha" in renpy.get_screen("cinema_quadro").scope["arquivo"]
        keysym "K_RETURN"
        pause until eval renpy.get_screen("cinema_quadro") and "frutas" in renpy.get_screen("cinema_quadro").scope["arquivo"]
        keysym "K_RETURN"
        pause until eval renpy.get_screen("cinema_quadro") and "onibus" in renpy.get_screen("cinema_quadro").scope["arquivo"]
        keysym "K_RETURN"
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until eval renpy.get_say_image_tag() == "favor_ademar"
        # Depois do curta ele fala da poltrona, ainda com o público.
        assert eval renpy.get_attributes("favor_ademar") == ("poltrona" if formato == "curta" else "alternativo_explicando",)
        assert eval retrato_remoto_na_fala() is None

    testcase save_roupa_alternativa:
        $ rw_pv_label, rw_pv_etapa, rw_pv_poi = "favor_historia_jantar", "retorno", "favor_republica_cozinha"
        $ favor_escolher("jantar", "cardapio", "partes")
        run Jump("rw_pv_chamar")
        advance until "Dessa vez eu vou perguntar antes de sair contando gente."
        run FileSave("alternativa", page="corpos", confirm=False)
        advance until "Ainda bem que a gente perguntou"
        assert eval renpy.get_attributes("favor_guto") == ("alternativo_explicando",)
        run FileLoad("alternativa", page="corpos", confirm=False)
        pause until screen "say"
        assert eval renpy.get_attributes("favor_guto") == ("alternativo_neutral",)
        assert eval favor_historia_valor("jantar", "cardapio") == "partes"
        advance until "Ainda bem que a gente perguntou"
        run Rollback()
        pause until screen "say"
        assert eval renpy.get_attributes("favor_guto")[0].startswith("alternativo_")
