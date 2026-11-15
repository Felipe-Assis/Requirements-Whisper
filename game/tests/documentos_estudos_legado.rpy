# Saves sintéticos criados com as duas cenas de b6d2a0f e carregados no código atual.
testsuite documentos_estudos_legado:
    enabled False
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        $ _preferences.transitions = 0
        $ _preferences.text_cps = 0
        $ registros = set()
        $ anotacoes_disponiveis = set()
        $ sa_cadastro_aberta = False

    testcase gerar_saves_na_base:
        parameter caso = [("s17a", "scene_17_tarde_estudos_tecnicos", "Testes automatizados"), ("s17b", "scene_17_tarde_estudos_tecnicos", "Algoritmos de Machine Learning"), ("s17c", "scene_17_tarde_estudos_tecnicos", "Revisão de código colaborativa"), ("s19a", "scene_19_testes_seguranca", "Checklist:"), ("s19b", "scene_19_testes_seguranca", "Testes de unidade ("), ("s19c", "scene_19_testes_seguranca", "Testes de integração ("), ("s19d", "scene_19_testes_seguranca", "Validação de permissões de acesso"), ("s19e", "scene_19_testes_seguranca", "Testes de injeção ("), ("s19f", "scene_19_testes_seguranca", "Cobertura de código ("), ("s19g", "scene_19_testes_seguranca", "Testes de autenticação, redefinição"), ("s19h", "scene_19_testes_seguranca", "Verificação de logs, backups"), ("s19i", "scene_19_testes_seguranca", "Plano de resposta a incidentes")]
        run Jump(caso[1])
        advance until eval caso[2] in (_last_say_what or "") timeout 10
        $ renpy._rw_estudos_estado = [dict(aprendizagem), sorted(registros), list(inventario), game_hour, game_minute, energia_diaria, im_minutos]
        $ __import__("json").dump(renpy._rw_estudos_estado, open("X:/dev-tmp/Requirements-Whisper/terra-mapa-20261114-red/" + caso[0] + ".json", "w", encoding="utf-8"), ensure_ascii=False)
        run FileSave(caso[0], page="rwlegado", confirm=False)
        pause 0.2

    testcase gerar_saves_entre_cenas:
        parameter tem_anotacoes = [False, True]
        if eval tem_anotacoes:
            $ inventario.append("anotacoes_tecnicas")
        run Jump("scene_18_codificacao_implementacao")
        advance until "O dia começa com a equipe focada"
        $ renpy._rw_estudos_estado = [dict(aprendizagem), sorted(registros), list(inventario), game_hour, game_minute, energia_diaria, im_minutos]
        $ __import__("json").dump(renpy._rw_estudos_estado, open("X:/dev-tmp/Requirements-Whisper/terra-mapa-20261114-red/entre_" + str(tem_anotacoes) + ".json", "w", encoding="utf-8"), ensure_ascii=False)
        run FileSave("entre_" + str(tem_anotacoes), page="rwlegado", confirm=False)
        pause 0.2

    testcase carregar_listas:
        parameter slot = ["s17a", "s17b", "s17c", "s19a", "s19b", "s19c", "s19d", "s19e", "s19f", "s19g", "s19h", "s19i"]
        run FileLoad(slot, page="rwlegado", confirm=False)
        pause until eval renpy.get_screen("say") or renpy.get_screen("av_documento_tela") timeout 8
        $ __import__("json").dump([_last_say_what, bool(renpy.get_screen("av_documento_tela")), list(anotacoes_disponiveis), renpy.get_filename_line()], open("X:/dev-tmp/Requirements-Whisper/terra-mapa-20261114-red/retomada_" + slot + ".json", "w", encoding="utf-8"), ensure_ascii=False)
        $ renpy._rw_estudos_esperado = __import__("json").load(open("X:/dev-tmp/Requirements-Whisper/terra-mapa-20261114-red/" + slot + ".json", encoding="utf-8"))
        assert eval [dict(aprendizagem), sorted(registros), list(inventario), game_hour, game_minute, energia_diaria, im_minutos] == renpy._rw_estudos_esperado
        if screen "av_documento_tela":
            keysym "K_ESCAPE"
        advance until screen "choice" timeout 10
        assert eval [dict(aprendizagem), sorted(registros), list(inventario), game_hour, game_minute, energia_diaria, im_minutos] == renpy._rw_estudos_esperado
        assert eval any(d["id"] == ("sa_doc_topicos_tecnicos" if slot.startswith("s17") else "sa_doc_checklist_testes") for d in notebook_documentos("saude"))
        $ renpy._rw_estudos_doc = "sa_doc_topicos_tecnicos" if slot.startswith("s17") else "sa_doc_checklist_testes"
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        click id ("notebook_documento_" + renpy._rw_estudos_doc)
        assert eval renpy.get_screen("notebook_registros").scope["documento_id"] == renpy._rw_estudos_doc
        keysym "K_ESCAPE"
        assert screen "choice"
        assert eval [dict(aprendizagem), sorted(registros), list(inventario), game_hour, game_minute, energia_diaria, im_minutos] == renpy._rw_estudos_esperado

    testcase carregar_entre_cenas:
        parameter tem_anotacoes = [False, True]
        run FileLoad("entre_" + str(tem_anotacoes), page="rwlegado", confirm=False)
        pause until screen "say" timeout 8
        $ renpy._rw_estudos_esperado = __import__("json").load(open("X:/dev-tmp/Requirements-Whisper/terra-mapa-20261114-red/entre_" + str(tem_anotacoes) + ".json", encoding="utf-8"))
        assert eval [dict(aprendizagem), sorted(registros), list(inventario), game_hour, game_minute, energia_diaria, im_minutos] == renpy._rw_estudos_esperado
        assert eval any(d["id"] == "sa_doc_topicos_tecnicos" for d in notebook_documentos("saude")) == tem_anotacoes
        assert eval not any(d["id"] == "sa_doc_checklist_testes" for d in notebook_documentos("saude"))
