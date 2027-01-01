# Continuidade técnica e cobertura da edição inglesa.
label rw_localizacao_falas:
    show developer_coding positive at left_zoom
    developer_coding "Ótima prática! Demonstração facilita feedback imediato e fortalece o trabalho em equipe."
    hide developer_coding
    show developer_test thinking at right_zoom
    developer_test "Importante avisar, mas tente sempre garantir uma revisão coletiva antes. Previne sustos!"
    hide developer_test
    "Fim do teste de localização."
    return

label rw_localizacao_estado:
    $ chosen_job = "startup"
    $ registrar("st_reg_mvp")
    $ decisao("rw_localizacao", False)
    $ inventario.append("rw_localizacao_item")
    $ advance_minutes(13)
    "O estado da partida está preparado."
    "Partida preparada para verificar a troca de idioma."
    return

testsuite localizacao:
    before testcase:
        python hide:
            renpy._rw_localizacao_prefs = (_preferences.language, persistent.texto_maior, _preferences.text_cps)
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            _rw_language, persistent.texto_maior, _preferences.text_cps = renpy._rw_localizacao_prefs
            renpy.change_language(_rw_language)
            del renpy._rw_localizacao_prefs

    testcase atributos_do_ingles_resolvem:
        run Language("english")
        python hide:
            renpy._rw_localizacao_missing = []
            for (_rw_id, _rw_lang), _rw_tl in renpy.game.script.translator.language_translates.items():
                if _rw_lang != "english":
                    continue
                _rw_nodes = [_rw_tl] if isinstance(_rw_tl, renpy.ast.TranslateSay) else _rw_tl.block
                for _rw_say in _rw_nodes:
                    if isinstance(_rw_say, renpy.ast.Say) and _rw_say.who and _rw_say.who.startswith("developer_") and _rw_say.attributes:
                        _rw_image = _rw_say.who + " " + " ".join(_rw_say.attributes)
                        if not renpy.has_image(_rw_image, exact=True):
                            renpy._rw_localizacao_missing.append((_rw_id, _rw_image))
        assert eval not renpy._rw_localizacao_missing
        assert eval renpy.has_image("developer_coding positive", exact=True)
        assert eval renpy.has_image("developer_test thinking", exact=True)
        run Jump("rw_localizacao_falas")
        pause until "Ótima prática!"
        assert eval renpy.showing("developer_coding positive")
        advance until "Importante avisar"
        assert eval renpy.showing("developer_test thinking")

    testcase troca_de_idioma_preserva_partida:
        run Jump("rw_localizacao_estado")
        advance until "Partida preparada"
        python hide:
            renpy._rw_localizacao_state = (chosen_job, set(registros), dict(aprendizagem), list(inventario), game_hour, game_minute)
        run FileSave("rw_localizacao", page="rwqa", confirm=False)
        pause 0.3
        run Language("english")
        assert eval _preferences.language == "english"
        assert eval (chosen_job, set(registros), dict(aprendizagem), list(inventario), game_hour, game_minute) == renpy._rw_localizacao_state
        run Language(None)
        assert eval _preferences.language is None
        assert eval (chosen_job, set(registros), dict(aprendizagem), list(inventario), game_hour, game_minute) == renpy._rw_localizacao_state
        $ chosen_job = "corporativo"
        $ registros.clear()
        run FileLoad("rw_localizacao", page="rwqa", confirm=False)
        pause until eval chosen_job == "startup"
        assert eval (chosen_job, set(registros), dict(aprendizagem), list(inventario), game_hour, game_minute) == renpy._rw_localizacao_state
        python hide:
            del renpy._rw_localizacao_state

    testcase ingles_sem_ids_orfaos:
        python hide:
            renpy._rw_localizacao_ingles = {_rw_id for (_rw_id, _rw_lang) in renpy.game.script.translator.language_translates if _rw_lang == "english"}
            renpy._rw_localizacao_orfaos = sorted(renpy._rw_localizacao_ingles.difference(renpy.game.script.translator.default_translates))
        assert eval renpy._rw_localizacao_ingles
        assert eval not renpy._rw_localizacao_orfaos

    testcase perguntas_de_retomada_em_ingles:
        run Language("english")
        python hide:
            # Cada contato retoma o mesmo fato com uma pergunta própria.
            titulos = {f["id"]: f["titulo"] for fatos in CHAT_FATOS.values() for f in fatos}
            conferidos = set()
            for cid, assuntos in CHAT_ROTEIROS.items():
                for assunto in assuntos:
                    if "fato" in assunto:
                        tema = titulos[assunto["fato"]]
                        assert __(tema) != tema, tema
                        pergunta = _CHAT_RETORNOS_FATOS[assunto["fato"]][cid][0]
                        assert assunto["pergunta"] == pergunta, (cid, assunto["id"])
                        assert __(pergunta) != pergunta, (cid, pergunta)
                        conferidos.add((assunto["fato"], cid))
            assert {fato for fato, cid in conferidos} == set(titulos)
            assert conferidos == {(fato, cid) for fato, contatos in _CHAT_RETORNOS_FATOS.items() for cid in contatos}

    testcase exportar_inventario:
        python hide:
            import json as _rw_json
            import os as _rw_os
            _rw_target = _rw_os.path.join(config.savedir, "localizacao-ids.json")
            _rw_ids = {}
            for _rw_id, _rw_node in renpy.game.script.translator.default_translates.items():
                if isinstance(_rw_node, renpy.ast.TranslateSay):
                    _rw_code = [_rw_node.get_code()]
                else:
                    _rw_code = [_rw_i.get_code() for _rw_i in _rw_node.block if isinstance(_rw_i, renpy.ast.Say)]
                _rw_ids[_rw_id] = {"file": _rw_node.filename, "line": _rw_node.linenumber, "source": _rw_code}
            with open(_rw_target, "w", encoding="utf-8") as _rw_file:
                _rw_json.dump(_rw_ids, _rw_file, ensure_ascii=False, indent=2)
        assert eval len(renpy.game.script.translator.default_translates) > 0

    testcase capturas_texto_maior:
        parameter idioma = [None, "english"]
        python hide:
            import renpy.test.testsettings as _rw_ts
            _rw_ts._test.timeout = 60
        run Language(idioma)
        $ persistent.texto_maior = True
        run Jump("rw_localizacao_falas")
        pause until screen "say"
        screenshot rw_insp.cap("localizacao_fala_" + (idioma or "portugues"), True)
        run Jump("rw_teste_menu_longo")
        advance until screen "choice"
        screenshot rw_insp.cap("localizacao_escolha_" + (idioma or "portugues"), True)
        keysym "K_DOWN"
        keysym "K_RETURN"
        pause until screen "say"
        $ chosen_job = "startup"
        $ contato_st_mentora = True
        $ registrar("st_reg_mvp")
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        click id "notebook_documento_st_doc_beta"
        screenshot rw_insp.cap("localizacao_documento_" + (idioma or "portugues"), True)
        keysym "K_ESCAPE"
