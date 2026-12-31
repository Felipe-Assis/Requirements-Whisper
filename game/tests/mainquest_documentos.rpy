# Consultas não pontuam, não avançam relógio e não publicam entregas.
label rw_mainquest_documento(documento):
    call screen av_documento_tela(documento)
    "Fim da consulta documental."
    return

testsuite mainquest_documentos:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
            renpy._rw_doc_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_doc_prefs
            del renpy._rw_doc_prefs

    testcase consumidor_saude_revisao_obrigatoria:
        $ chosen_job = "saude"
        run Jump("scene_12_especificacao_requisitos")
        advance until screen "av_documento_tela"
        click id "av_documento_voltar"
        pause until screen "say"
        advance until screen "av_documento_tela"
        click id "av_documento_voltar"
        pause until screen "say"
        advance until screen "choice"
        click "Faltou dizer o que fazer se o paciente não responder todas as perguntas."
        advance until screen "choice"
        click "Faltam a lista de substâncias e o que fazer com uma que não está na lista."
        advance until screen "av_documento_tela"
        click id "av_documento_voltar"
        pause until screen "say"
        advance until screen "choice"
        click "Tiraria a tabela do requisito. A equipe consulta a escala depois."
        advance until screen "choice"
        click "Acrescento a regra para valores fora de 0 a 10 e casos de teste nas fronteiras."
        advance until screen "av_documento_tela"
        assert eval aprendizagem["saude_d12_fagerstrom"] is False
        assert eval notebook_documento("sa_doc_fagerstrom") is None
        $ rw_doc_estado = (game_hour, game_minute, energia_diaria, deepcopy(aprendizagem))
        screenshot rw_insp.cap("consumidor_saude_revisao", False)
        keysym "K_ESCAPE"
        pause until screen "say"
        assert eval rw_doc_estado == (game_hour, game_minute, energia_diaria, aprendizagem)
        run Rollback()
        pause until screen "av_documento_tela"
        assert eval aprendizagem["saude_d12_fagerstrom"] is False
        click id "av_documento_voltar"

    testcase consumidor_startup_acordo_corrigido:
        $ chosen_job = "startup"
        run Jump("st_15_gestao")
        advance until screen "planejamento_quadro"
        click id "planejamento_item_0"
        click id "planejamento_item_1"
        click id "planejamento_conferir"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        click id "planejamento_concluir"
        # Sem o requisito da semana 3, a Bia pergunta antes dos riscos.
        advance until screen "choice"
        click "Hoje não. Guarda o caso no notebook."
        advance until screen "choice"
        click "Anotar quem cuida de cada risco, qual é o sinal de alerta e o que fazer nessa hora."
        advance until screen "av_documento_tela"
        click id "av_documento_voltar"
        pause until screen "say"
        advance until screen "choice"
        click "Quantos downloads o app já teve desde que chegou às lojas."
        advance until screen "choice"
        click "Escolho um número que mostre se o estudante voltou e confiou no total."
        advance until screen "av_documento_tela"
        assert eval aprendizagem["st_d15_metrica"] is False
        assert eval notebook_documento("st_doc_coorte") is not None
        assert eval "57%" not in str(av_documentos_didaticos())
        screenshot rw_insp.cap("consumidor_startup_acordo", False)
        click id "av_documento_voltar"
        # O áudio da Claire também pede uma resposta.
        advance until screen "choice"
        click "Estranhei, mas não falei nada."
        advance until screen "artefatos_vivos_tela"
        assert eval len(artefato_vivo()["no_ciclo"]) == 2 and len(artefato_vivo()["adiados"]) == 2
        assert eval renpy.get_widget("artefatos_vivos_tela", "av_definicao_pronto") is not None
        screenshot rw_insp.cap("consumidor_startup_kanban", False)
        keysym "K_ESCAPE"

    testcase consumidor_compasso_trilha_controlada:
        $ chosen_job = "corporativo"
        $ registros.add("co_reg_transicao")
        $ rast_quadros["co_rast_farol"] = {"concluido": True, "lacuna_achada": True, "ligacoes": rast_respostas("co_rast_farol")}
        # Retorno real da atividade, com pré-condições controladas; não é campanha completa.
        run Jump("_rast_co16")
        advance until screen "av_documento_tela"
        assert eval "C6" in str(notebook_documento("co_doc_arquitetura_visual"))
        screenshot rw_insp.cap("consumidor_compasso_trilha", False)
        keysym "K_ESCAPE"
        advance until "Ó, um critério sem teste. Bem achado!"

    testcase fichas_persistentes_sem_efeito:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = rota
        $ registros = set()
        $ rast_quadros = {}
        $ st_metricas_apresentadas = False
        assert eval not av_documentos_didaticos()
        $ registros.add({"saude":"saude_reg_inspecao", "startup":"st_reg_metricas", "corporativo":"co_reg_transicao"}[rota])
        $ aprendizagem["saude_d12_fagerstrom"] = False
        $ aprendizagem["st_d15_metrica"] = False
        $ rw_doc_antes = deepcopy((registros, aprendizagem, rast_quadros, projeto_entregas, game_hour, game_minute, energia_diaria))
        $ rw_doc = av_documentos_didaticos()[0]
        run Call("rw_mainquest_documento", documento=rw_doc)
        pause until screen "av_documento_tela"
        assert eval renpy.get_widget("av_documento_tela", "av_documento_corpo") is not None
        screenshot rw_insp.cap("documento_" + rota, maior)
        keysym "K_PAGEDOWN"
        screenshot rw_insp.cap("documento_" + rota + "_limite", maior)
        click id "av_documento_voltar"
        pause until screen "say"
        assert eval rw_doc_antes == (registros, aprendizagem, rast_quadros, projeto_entregas, game_hour, game_minute, energia_diaria)
        assert eval notebook_documento(rw_doc["id"]) is not None
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        run Function(renpy.set_screen_variable, "documento_id", rw_doc["id"], screen="notebook_registros")
        pause 0.2
        screenshot rw_insp.cap("documento_notebook_" + rota, maior)
        keysym "K_ESCAPE"

    testcase coorte_save_preserva_marco:
        $ chosen_job = "startup"
        $ registros.add("st_reg_metricas")
        $ st_metricas_apresentadas = False
        assert eval "57%" not in str(av_documentos_didaticos())
        run FileSave("rw_documento_coorte", confirm=False)
        pause 0.3
        $ st_metricas_apresentadas = True
        assert eval "57%" in str(av_documentos_didaticos())
        run FileLoad("rw_documento_coorte", confirm=False)
        pause until screen "say"
        assert eval not st_metricas_apresentadas
        assert eval "57%" not in str(av_documentos_didaticos())

    testcase trilha_preserva_lacuna:
        parameter rota = ["saude", "corporativo"]
        parameter achou = [False, True]
        $ chosen_job = rota
        $ registros.add("co_reg_transicao")
        $ rw_qid = "saude_rast_acesso" if rota == "saude" else "co_rast_farol"
        $ rast_quadros[rw_qid] = {"concluido": True, "lacuna_achada": achou, "ligacoes": rast_respostas(rw_qid, lacuna=achou)}
        $ rw_doc = next(doc for doc in av_documentos_didaticos() if doc["id"] in ("sa_doc_trilha", "co_doc_arquitetura_visual"))
        $ rw_trilha_antes = deepcopy(rast_quadros)
        run Call("rw_mainquest_documento", documento=rw_doc)
        pause until screen "av_documento_tela"
        screenshot rw_insp.cap("trilha_" + rota + ("_achou" if achou else "_pendente"), False)
        keysym "K_PAGEDOWN"
        screenshot rw_insp.cap("trilha_" + rota + "_fim_" + str(achou), False)
        keysym "K_ESCAPE"
        assert eval rast_quadros == rw_trilha_antes
