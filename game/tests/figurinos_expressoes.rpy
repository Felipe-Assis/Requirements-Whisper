# Percorre as cenas reais; roda separadamente para inspecionar cada ramo e save.
testsuite figurinos_expressoes:
    enabled False

    before testcase:
        python hide:
            renpy._rw_atuacao_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            persistent.texto_maior = True
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_atuacao_prefs
            del renpy._rw_atuacao_prefs

    testcase encontro_menu_e_save_preservam_roupa:
        parameter indice = list(range(23))
        parameter escolha = [0, 1]
        $ rw_figurino_caso = RW_FIGURINOS_CASOS[indice]
        $ chosen_job = rw_figurino_caso["route"]
        $ im_semana_atual = 4
        $ im_local = "cafe"
        # Com a roupa do dia, a semana 4 só tem a pose pensativa; no st_ceo (12), ela vem da segunda opção.
        $ rw_atuacao_attr = "thinking" if rw_figurino_caso["attr"] == "neutral" else rw_figurino_caso["attr"].split("_")[0] + "_positive"
        run Jump("rw_teste_figurino_encontro")
        if eval indice == 19:
            advance until screen "av_documento_tela"
            click id "av_documento_voltar"
            pause until screen "say"
            advance until screen "contacts_screen"
            click id "contatos_fechar"
        advance until eval renpy.showing((rw_figurino_caso["id"], rw_figurino_caso["attr"])) timeout 30
        # Cada cena tem de zero a três escolhas antes da reação; a primeira é a que o caso varia.
        advance until eval renpy.get_screen("choice") or renpy.showing((rw_figurino_caso["id"], rw_atuacao_attr)) timeout 30
        if eval renpy.get_screen("choice") and not renpy.showing((rw_figurino_caso["id"], rw_atuacao_attr)):
            click expression renpy.get_screen("choice").scope["items"][1 if indice == 12 else escolha].caption
            pause until not screen "choice" timeout 30
        advance until eval renpy.get_screen("choice") or renpy.showing((rw_figurino_caso["id"], rw_atuacao_attr)) timeout 30
        if eval renpy.get_screen("choice") and not renpy.showing((rw_figurino_caso["id"], rw_atuacao_attr)):
            click expression renpy.get_screen("choice").scope["items"][0].caption
            pause until not screen "choice" timeout 30
        advance until eval renpy.get_screen("choice") or renpy.showing((rw_figurino_caso["id"], rw_atuacao_attr)) timeout 30
        if eval renpy.get_screen("choice") and not renpy.showing((rw_figurino_caso["id"], rw_atuacao_attr)):
            click expression renpy.get_screen("choice").scope["items"][0].caption
            pause until not screen "choice" timeout 30
        advance until eval renpy.showing((rw_figurino_caso["id"], rw_atuacao_attr)) timeout 30
        assert eval renpy.showing((rw_figurino_caso["id"], rw_atuacao_attr))
        run FileSave("rw_figurino_atuacao", confirm=False)
        pause 0.3
        $ renpy.show(rw_figurino_caso["id"] + " " + rw_figurino_caso["attr"])
        assert eval not renpy.showing((rw_figurino_caso["id"], rw_atuacao_attr))
        run FileLoad("rw_figurino_atuacao", confirm=False)
        pause until eval renpy.showing((rw_figurino_caso["id"], rw_atuacao_attr))
        assert eval renpy.showing((rw_figurino_caso["id"], rw_atuacao_attr))
        assert eval texto_maior_ativo()

testsuite inspecao_expressoes_figurinos:
    enabled False

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")

    testcase variacao_em_fundo_claro_e_escuro:
        parameter indice = list(range(23))
        parameter estado = ["thinking", "positive"]
        parameter escuro = [False, True]
        $ rw_atuacao_caso = RW_FIGURINOS_CASOS[indice]
        $ rw_atuacao_attr = rw_atuacao_caso["attr"].split("_")[0] + "_" + estado
        $ renpy.scene()
        $ renpy.show("bg quarto_noite" if escuro else "bg startup_coworking_tarde")
        $ renpy.show(rw_atuacao_caso["id"] + " " + rw_atuacao_attr, at_list=[center_zoom])
        pause 0.3
        assert eval renpy.showing((rw_atuacao_caso["id"], rw_atuacao_attr))
        screenshot rw_insp.cap("atuacao_" + rw_atuacao_caso["id"] + "_" + rw_atuacao_attr + ("_escuro" if escuro else "_claro"))

    testcase oito_estados_originais:
        parameter caso = [("developer_management", "base_positive"), ("developer_security", "base_positive"), ("st_ceo", "base_positive"), ("st_estudante", "base_positive"), ("co_supervisora", "base_positive"), ("co_solicitante", "base_positive"), ("npc_roommate", "base_thinking"), ("npc_roommate", "base_positive")]
        parameter escuro = [False, True]
        $ renpy.scene()
        $ renpy.show("bg quarto_noite" if escuro else "bg startup_coworking_tarde")
        $ renpy.show(caso[0] + " " + caso[1], at_list=[center_zoom])
        pause 0.3
        assert eval renpy.showing(caso)
        screenshot rw_insp.cap("atuacao_" + caso[0] + "_" + caso[1] + ("_escuro" if escuro else "_claro"))
