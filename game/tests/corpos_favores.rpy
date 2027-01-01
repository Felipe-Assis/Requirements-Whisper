# Percorre consumidores reais; estados de entrada controlados, não campanha inteira.
testsuite corpos_favores:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
            renpy._corpos_prefs = (_preferences.text_cps, _preferences.transitions, persistent.texto_maior)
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
        $ im_semana_atual = 7
        $ set_time(16, 0)
        $ hud_avisos_limpar()

    after testcase:
        python hide:
            _preferences.text_cps, _preferences.transitions, persistent.texto_maior = renpy._corpos_prefs
            del renpy._corpos_prefs

    testcase gestos_no_encontro:
        parameter cid = ["dora", "iara", "lia", "guto", "nair", "ademar", "nina"]
        parameter alternativa = [False, True]
        parameter maior = [False, True]
        parameter hora = [11, 19]
        $ persistent.texto_maior = maior
        $ set_time(hora, 0)
        python:
            dados = {
                "dora": ("varal_chuva", "favor_aterro"), "iara": ("varal_chuva", "favor_aterro"),
                "lia": ("jantar", "favor_republica_cozinha"), "guto": ("jantar", "favor_republica_cozinha"),
                "nair": ("feira", "favor_praca"), "ademar": ("cineclube", "favor_cine_foyer"),
                "nina": ("concurso_joice", "favor_mercado_atelie"),
            }
            historia, rw_pv_poi = dados[cid]
            rw_pv_label = "favor_historia_" + historia
            rw_pv_etapa = ("evento" if cid == "ademar" else "continuidade" if cid == "nina" else "retorno") if alternativa else "preparar"
            if alternativa and cid == "ademar":
                rw_pv_poi = "favor_cine_sala"
            corpo_tag = "favor_" + cid
            corpo_prefixo = "alternativo_" if alternativa else ""
            # Na volta ao ateliê, o concurso de Nina já terminou.
            if alternativa and cid == "nina":
                corpo_prefixo = "passeio_"
            # Na roda do cineclube Ademar conta a história sentado na primeira fileira.
            corpo_relato = "poltrona" if alternativa and cid == "ademar" else corpo_prefixo + "explicando"
            # No abrigo as duas abrem a cena com um objeto na mão, em poses próprias.
            corpo_abertura = "neutral" if alternativa else {"dora": "agachada", "iara": "envelope"}.get(cid, "neutral")
            favor_escolher("varal_chuva", "composicao", "rodizio")
            favor_escolher("cineclube", "formato", "roda")
            favor_escolher("feira", "escolha", "desenho")
            favor_escolher("jantar", "cardapio", "prato")
        run Jump("rw_pv_chamar")
        if eval not alternativa and cid in ("ademar", "nina"):
            advance until screen "choice"
            click "Aceitar este favor"
            if eval cid == "ademar":
                advance until screen "favor_folha"
                click id "favor_voltar"
        advance until eval renpy.get_say_image_tag() == corpo_tag and renpy.get_attributes(corpo_tag) == (corpo_prefixo + corpo_abertura,)
        assert eval renpy.showing(corpo_tag) and retrato_remoto_na_fala() is None
        assert eval renpy.get_screen("say").scope["inicio_texto"] == 180
        if eval not alternativa and cid in ("iara", "lia", "guto"):
            advance until screen "choice"
            click "Aceitar este favor"
        advance until eval renpy.get_say_image_tag() == corpo_tag and renpy.get_attributes(corpo_tag) == (corpo_relato,)
        assert eval retrato_remoto_na_fala() is None and cg_ativa is None
        if eval not alternativa and cid in ("dora", "nair"):
            advance until screen "choice"
            click "Aceitar este favor"
        if eval not alternativa and cid in ("nair", "guto", "nina"):
            advance until screen "favor_folha"
            if eval cid == "nina":
                click id "favor_opcao_1"
                click id "favor_confirmar"
            else:
                click id "favor_voltar"
        if eval not alternativa and cid == "guto":
            advance until eval renpy.get_screen("favor_folha") and renpy.get_screen("favor_folha").scope["titulo"] == "Uma refeição possível"
            click id "favor_opcao_0"
            click id "favor_confirmar"
        if eval not alternativa and cid == "nair":
            advance until screen "choice"
            click "Desenhar a curva da luminária"
        if eval alternativa and cid == "ademar":
            # Antes da lembrança, Celina oferece o filme de sombras.
            advance until screen "choice"
            click "Encerrar a sessão por aqui."
            pause until not screen "choice"
            advance until screen "choice"
            click "Preferir a lembrança das cadeiras vazias"
        # A conversa pode ter uma escolha do jogador antes da reação.
        advance until eval renpy.get_screen("choice") or (renpy.get_say_image_tag() == corpo_tag and renpy.get_attributes(corpo_tag) == (corpo_prefixo + "reacao",))
        if screen "choice":
            click expression renpy.get_screen("choice").scope["items"][0].caption
            pause until not screen "choice"
        advance until eval renpy.get_say_image_tag() == corpo_tag and renpy.get_attributes(corpo_tag) == (corpo_prefixo + "reacao",)
        assert eval renpy.showing(corpo_tag) and retrato_remoto_na_fala() is None
        assert eval cg_ativa is None and not renpy.get_showing_tags("cg")
        run Function(hud_avisos_limpar)
        run Hide("favor_aceito_aviso")
        screenshot rw_insp.cap("corpo_" + cid + ("_alternativo" if alternativa else "_base") + "_h" + str(hora), maior)

    testcase recusa_limpa_presenca:
        parameter caso = [("varal_chuva", "favor_aterro"), ("jantar", "favor_republica_cozinha"), ("feira", "favor_praca"), ("cineclube", "favor_cine_foyer"), ("concurso_joice", "favor_mercado_atelie")]
        $ historia, rw_pv_poi = caso
        $ rw_pv_label, rw_pv_etapa = "favor_historia_" + historia, "preparar"
        $ corpo_custos = (game_hour, game_minute, energia_diaria)
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Recusar este favor"
        advance until "Fim da cena de teste."
        assert eval rw_pv_retorno is False
        assert eval not any(renpy.showing("favor_" + c) for c in ("dora", "iara", "lia", "guto", "nair", "ademar", "nina"))
        assert eval corpo_custos == (game_hour, game_minute, energia_diaria)
        assert eval retrato_remoto_na_fala() is None
        run Show("im_mapa", semana=7)
        pause until screen "im_mapa"
        assert eval not any(renpy.showing("favor_" + c) for c in ("dora", "iara", "lia", "guto", "nair", "ademar", "nina"))
        run Hide("im_mapa")

    testcase save_load_rollback_gesto:
        $ rw_pv_label, rw_pv_etapa, rw_pv_poi = "favor_historia_varal_chuva", "preparar", "favor_aterro"
        run Jump("rw_pv_chamar")
        advance until "Veio ver a mostra?"
        run FileSave("corpo", page="corpos", confirm=False)
        advance until "Quer ajudar? São quarenta e cinco minutos"
        assert eval renpy.get_attributes("favor_dora") == ("explicando",)
        run FileLoad("corpo", page="corpos", confirm=False)
        pause until screen "say"
        assert eval renpy.get_attributes("favor_dora") == ("agachada",) and retrato_remoto_na_fala() is None
        advance until "Quer ajudar? São quarenta e cinco minutos"
        run Rollback()
        pause until screen "say"
        assert eval renpy.get_attributes("favor_dora") == ("agachada",)
