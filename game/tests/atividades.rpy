# exercicio_escrita (guarda, escapa e retoma) e atividade_planejamento
# (cobertura e revisão).
testsuite atividades:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    testcase associa_trecho_sem_marcar_checklist:
        $ escrita_atual = {"req": "A estudante confirma antes de excluir.", "crit": "Cancelar preserva o total."}
        $ escrita_marcas = [False, False, False, False]
        run Show("escrita_evidencias_tela")
        pause until screen "escrita_evidencias_tela"
        assert eval "evidencias" not in escrita_atual
        type "A estudante"
        click id "evidencia_conferir"
        pause until eval escrita_atual.get("evidencias", {}).get(0) == "A estudante"
        assert eval escrita_marcas == [False, False, False, False]
        screenshot rw_insp.cap("criterio_evidencia")
        click id "evidencia_voltar"
        pause until not screen "escrita_evidencias_tela"
        $ escrita_guardar("rw_evidencia", "pendente")
        assert eval escritas["rw_evidencia"]["evidencias"] == {0: "A estudante"}

    testcase escrita_guarda_e_retoma:
        run Jump("rw_teste_escrita")
        advance until screen "escrita_input"
        type "Quem cancela a reserva"
        click id "escrita_avancar"
        pause until eval escrita_atual.get("req") == "Quem cancela a reserva"
        pause 0.2
        pause until eval renpy.get_screen("escrita_input").scope.get("etapa") == 2
        type "Dado X, quando Y, entao Z."
        click id "escrita_avancar"
        pause until screen "escrita_revisao"
        click id "escrita_marca_0"
        click id "escrita_marca_1"
        click id "escrita_marca_2"
        assert eval escrita_marcas == [True, True, True, False]
        click id "escrita_marca_3"
        click id "escrita_confirmar"
        advance until "Fim do teste de escrita"
        assert eval escritas["rw_teste"] == {"req": "Quem cancela a reserva", "crit": "Dado X, quando Y, entao Z.", "checks": 4, "status": "confirmado", "marcas": [True, True, True, True]}
        assert eval resumo_escritas() == (1, 0)
        # Retoma: cada campo começa com o texto anterior.
        run Jump("rw_teste_escrita")
        advance until screen "escrita_input"
        assert eval renpy.get_widget("escrita_input", "input").content == "Quem cancela a reserva"
        click id "escrita_avancar"
        pause until eval renpy.get_widget("escrita_input", "input") is not None and renpy.get_widget("escrita_input", "input").content.startswith("Dado X")
        click id "escrita_avancar"
        pause until screen "escrita_revisao"
        # As marcas da autoavaliação voltam com o rascunho.
        assert eval escrita_marcas == [True, True, True, True]
        click id "escrita_marca_1"
        click id "escrita_pendente"
        advance until "Fim do teste de escrita"
        assert eval escritas["rw_teste"]["status"] == "pendente" and escritas["rw_teste"]["marcas"] == [True, False, True, True]
        # Retoma de novo: a marca desfeita continua desfeita.
        run Jump("rw_teste_escrita")
        advance until screen "escrita_input"
        click id "escrita_avancar"
        pause until eval renpy.get_widget("escrita_input", "input") is not None and renpy.get_widget("escrita_input", "input").content.startswith("Dado X")
        click id "escrita_avancar"
        pause until screen "escrita_revisao"
        assert eval escrita_marcas == [True, False, True, True]
        click id "escrita_marca_1"
        click id "escrita_confirmar"
        advance until "Fim do teste de escrita"
        assert eval escritas["rw_teste"]["status"] == "confirmado" and escritas["rw_teste"]["checks"] == 4
        assert eval escritas["rw_teste"]["req"] == "Quem cancela a reserva"

    # Saves anteriores à correção não têm "marcas": 4 checks valem as quatro.
    testcase escrita_marcas_de_save_antigo:
        $ escritas["rw_antigo"] = {"req": "r", "crit": "c", "checks": 4, "status": "confirmado"}
        $ escritas["rw_antigo2"] = {"req": "r", "crit": "c", "checks": 2, "status": "pendente"}
        assert eval escrita_marcas_salvas("rw_antigo") == [True, True, True, True]
        assert eval escrita_marcas_salvas("rw_antigo2") == [False, False, False, False]
        assert eval escrita_marcas_salvas("rw_nao_existe") == [False, False, False, False]

    testcase escrita_escapa_tags:
        # O teste não digita "{", então o rascunho começa salvo com tags.
        $ escritas["rw_teste"] = {"req": escapar_texto("Quem {b}cancela{/b} [x]"), "crit": "", "checks": 0, "status": "pendente"}
        assert eval escritas["rw_teste"]["req"] == "Quem {{b}cancela{{/b} [[x]"
        run Jump("rw_teste_escrita")
        advance until screen "escrita_input"
        assert eval renpy.get_widget("escrita_input", "input").content == "Quem {b}cancela{/b} [x]"
        click id "escrita_avancar"
        pause 0.2
        pause until eval renpy.get_screen("escrita_input").scope.get("etapa") == 2
        type "Resultado [y]"
        click id "escrita_avancar"
        pause until screen "escrita_revisao"
        click id "escrita_pendente"
        advance until "Fim do teste de escrita"
        assert eval escritas["rw_teste"]["req"] == "Quem {{b}cancela{{/b} [[x]"
        assert eval escritas["rw_teste"]["crit"] == "Resultado [[y]"

    testcase confirmar_exige_quatro_pontos:
        run Jump("rw_teste_escrita")
        advance until screen "escrita_input"
        type "Requisito curto."
        click id "escrita_avancar"
        pause until eval escrita_atual.get("req") == "Requisito curto."
        pause 0.2
        click id "escrita_avancar"
        pause until screen "escrita_revisao"
        click id "escrita_confirmar"
        pause 0.2
        assert screen "escrita_revisao"
        click id "escrita_reescrever"
        pause until screen "escrita_input"
        assert eval renpy.get_widget("escrita_input", "input").content == "Requisito curto."

    testcase planejamento_calcula_cobertura:
        run Jump("rw_teste_planejamento")
        advance until screen "planejamento_quadro"
        assert eval planejamento_sel == []
        click id "planejamento_conferir"
        assert eval not planejamentos.get("rw_plano")
        keysym "K_PAGEDOWN"
        click id "planejamento_item_2"
        pause until eval planejamento_sel == [2]
        keysym "K_PAGEDOWN"
        click id "planejamento_item_3"
        pause until eval planejamento_sel == [2, 3]
        click id "planejamento_item_0"
        assert eval planejamento_sel == [2, 3]
        click id "planejamento_conferir"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        assert eval planejamento_resultado["cobertura"] == 0 and planejamentos["rw_plano"]["primeira_cobertura"] == 0
        click id "planejamento_revisar"
        pause until eval not renpy.get_screen("planejamento_quadro").scope.get("conferido")
        click id "planejamento_item_2"
        pause until eval planejamento_sel == [3]
        click id "planejamento_item_0"
        pause until eval planejamento_sel == [3, 0]
        click id "planejamento_conferir"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        assert eval planejamento_resultado["cobertura"] == 1 and planejamento_resultado["faltando"] == "Item B necessário"
        click id "planejamento_revisar"
        pause until eval not renpy.get_screen("planejamento_quadro").scope.get("conferido")
        click id "planejamento_item_3"
        pause until eval planejamento_sel == [0]
        click id "planejamento_item_1"
        pause until eval planejamento_sel == [0, 1]
        click id "planejamento_conferir"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        assert eval planejamento_resultado["cobertura"] == 2
        click id "planejamento_concluir"
        advance until "Fim do teste de planejamento"
        assert eval _return == 2
        assert eval planejamentos["rw_plano"] == {"selecionados": [0, 1], "cobertura": 2, "total": 2, "primeira_cobertura": 0, "primeira_com_apoio": False}
