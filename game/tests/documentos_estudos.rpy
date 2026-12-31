testsuite documentos_estudos:
    enabled False
    before testcase:
        $ renpy._rw_estudos_prefs = (persistent.texto_maior, _preferences.transitions, _preferences.text_cps, _preferences.language)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        $ _preferences.transitions = 0
        $ _preferences.text_cps = 0
        $ registros = set()
        $ sa_cadastro_aberta = False
    after testcase:
        $ persistent.texto_maior, _preferences.transitions, _preferences.text_cps, renpy._rw_estudos_idioma_anterior = renpy._rw_estudos_prefs
        $ renpy.change_language(renpy._rw_estudos_idioma_anterior)

    testcase cena_consulta_sem_credito:
        parameter caso = [("scene_17_tarde_estudos_tecnicos", "sa_doc_topicos_tecnicos", 5), ("scene_19_testes_seguranca", "sa_doc_checklist_testes", 8)]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ renpy._rw_estudos_antes = (dict(aprendizagem), set(registros), list(inventario))
        run Jump(caso[0])
        # Antes do checklist, a manhã mostra o teste animado.
        if eval caso[0] == "scene_19_testes_seguranca":
            advance until screen "teste_animado_tela"
            click id "ta_sem_palpite"
            $ ta_pular()
            click id "ta_fazer"
            click id "ta_decisao_0"
            click id "ta_seguir"
        advance until screen "av_documento_tela" timeout 10
        assert eval renpy.get_screen("av_documento_tela").scope["documento"]["id"] == caso[1]
        assert eval len(renpy.get_screen("av_documento_tela").scope["documento"]["linhas"]) == caso[2]
        assert eval (dict(aprendizagem), set(registros), list(inventario)) == renpy._rw_estudos_antes
        screenshot rw_insp.cap(caso[1], maior)
        run FileSave("rw_estudos_documento", confirm=False)
        pause 0.3
        run FileLoad("rw_estudos_documento", confirm=False)
        pause until screen "av_documento_tela"
        if eval caso[2] == 8 and maior:
            keysym "K_PAGEDOWN"
            assert eval renpy.get_screen("av_documento_tela").scope["rolagem"].value > 0
            screenshot rw_insp.cap("sa_doc_checklist_rolado", maior)
        keysym "K_ESCAPE"
        advance until screen "choice"
        assert eval (dict(aprendizagem), set(registros), list(inventario)) == renpy._rw_estudos_antes
        if eval caso[2] == 5:
            assert eval acertos_quiz == 0 and acertos_extra is None
        else:
            assert eval testes_realizados == [] and bugs_encontrados == 0 and vulnerabilidades == 0
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        click id ("notebook_documento_" + caso[1])
        assert eval renpy.get_screen("notebook_registros").scope["documento_id"] == caso[1]
        keysym "K_ESCAPE"
        assert screen "choice"
        assert eval (dict(aprendizagem), set(registros), list(inventario)) == renpy._rw_estudos_antes

    testcase rollback_consulta_sem_credito:
        parameter cena = ["scene_17_tarde_estudos_tecnicos", "scene_19_testes_seguranca"]
        $ renpy._rw_estudos_antes = (dict(aprendizagem), set(registros), list(inventario))
        run Jump(cena)
        # Antes do checklist, a manhã mostra o teste animado.
        if eval cena == "scene_19_testes_seguranca":
            advance until screen "teste_animado_tela"
            click id "ta_sem_palpite"
            $ ta_pular()
            click id "ta_fazer"
            click id "ta_decisao_0"
            click id "ta_seguir"
        advance until screen "av_documento_tela" timeout 10
        keysym "K_ESCAPE"
        advance until screen "choice"
        run Rollback()
        if eval cena == "scene_17_tarde_estudos_tecnicos":
            pause until screen "say"
            run Rollback()
        pause until screen "av_documento_tela" timeout 5
        assert eval (dict(aprendizagem), set(registros), list(inventario)) == renpy._rw_estudos_antes

    testcase material_em_ingles:
        $ renpy._rw_estudos_idioma = _preferences.language
        $ renpy.change_language("english")
        $ renpy._rw_estudos_doc = sa_material_estudos("sa_doc_checklist_testes")
        assert eval __(renpy._rw_estudos_doc["linhas"][-1][1]) == "Incident response plan"
        $ renpy.change_language(renpy._rw_estudos_idioma)

    testcase ids_traducao_cenas:
        python hide:
            prefixes = ("scene_17_tarde_estudos_tecnicos_", "scene_19_testes_seguranca_", "scene_21_avaliacao_final_")
            renpy._rw_estudos_orfaos = [ident for ident, lang in renpy.game.script.translator.language_translates if lang == "english" and ident.startswith(prefixes) and ident not in renpy.game.script.translator.default_translates]
        assert eval not renpy._rw_estudos_orfaos

    testcase marcos_legados_de_disponibilidade:
        $ anotacoes_disponiveis = set()
        $ inventario = []
        assert eval not any(d["id"] in ("sa_doc_topicos_tecnicos", "sa_doc_checklist_testes") for d in notebook_documentos("saude"))
        $ inventario.append("anotacoes_tecnicas")
        assert eval any(d["id"] == "sa_doc_topicos_tecnicos" for d in notebook_documentos("saude"))
        assert eval not any(d["id"] == "sa_doc_checklist_testes" for d in notebook_documentos("saude"))
        $ registros.add("saude_reg_testes")
        assert eval all(any(d["id"] == doc for d in notebook_documentos("saude")) for doc in ("sa_doc_topicos_tecnicos", "sa_doc_checklist_testes"))

    testcase documento_em_dois_idiomas:
        parameter idioma = [None, "english"]
        parameter maior = [False, True]
        parameter caso = [("scene_17_tarde_estudos_tecnicos", "topicos"), ("scene_19_testes_seguranca", "checklist")]
        $ persistent.texto_maior = maior
        $ renpy.change_language(idioma)
        run Jump(caso[0])
        # Antes do checklist, a manhã mostra o teste animado.
        if eval caso[0] == "scene_19_testes_seguranca":
            advance until screen "teste_animado_tela"
            click id "ta_sem_palpite"
            $ ta_pular()
            click id "ta_fazer"
            click id "ta_decisao_0"
            click id "ta_seguir"
        advance until screen "av_documento_tela" timeout 10
        $ renpy._rw_estudos_antes = (dict(aprendizagem), set(registros), list(inventario), game_hour, game_minute, energia_diaria)
        screenshot rw_insp.cap("idioma_" + (idioma or "pt") + "_" + caso[1], maior)
        if eval idioma == "english":
            if eval caso[1] == "topicos":
                pause until "Study topics" timeout 2
                pause until "Automated tests" timeout 2
            else:
                pause until "Testing checklist" timeout 2
                pause until "Unit tests" timeout 2
            pause until "Project notes · Reference material" timeout 2
        else:
            if eval caso[1] == "topicos":
                pause until "Tópicos de estudo" timeout 2
                pause until "Testes automatizados" timeout 2
            else:
                pause until "Checklist de testes" timeout 2
                pause until "Testes de unidade" timeout 2
            pause until "Anotações do projeto · Material de consulta" timeout 2
        keysym "K_ESCAPE"
        advance until screen "choice"
        assert eval (dict(aprendizagem), set(registros), list(inventario), game_hour, game_minute, energia_diaria) == renpy._rw_estudos_antes
