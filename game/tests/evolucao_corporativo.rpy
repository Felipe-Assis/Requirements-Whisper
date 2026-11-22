# Frente G (Corporativo): ensaio de recuperação na semana 5, efeito dele na janela da
# semana 8, quadro de acompanhamento e retrospectiva opcional da fila.
# Roda sem rede, sem aula e sem backend.

testsuite evolucao_corporativo:
    before testcase:
        $ renpy._rw_evo_co_prefs = (persistent.im_pular, _preferences.transitions, _preferences.text_cps)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ persistent.im_pular = True
        $ _preferences.transitions = 0
        $ _preferences.text_cps = 0
        $ chosen_job = "corporativo"

    after testcase:
        $ persistent.im_pular, _preferences.transitions, _preferences.text_cps = renpy._rw_evo_co_prefs

    # ---- Dados: o registro do ensaio já traz a diferença entre as duas reversões ----

    testcase registro_mostra_o_custo_de_cada_reversao:
        $ r = co_ensaio_registro_dados()
        assert eval r["restauracao"]["linhas_rotina_apagadas"] > 0
        assert eval r["marca"]["linhas_rotina_apagadas"] == 0
        assert eval r["marca"]["minutos"] < r["restauracao"]["minutos"]
        assert eval r["carga"]["rejeitadas"] == 5400 and r["carga"]["total"] == 200000
        assert eval r["carga"]["sem_cobertura"] == "Belém"

    testcase efeito_na_janela_depende_da_reversao:
        assert eval co_janela_efeito("marca")["linhas_perdidas"] == 0
        assert eval co_janela_efeito("restauracao")["linhas_perdidas"] == CO_JANELA_LINHAS_ROTINA
        assert eval co_janela_efeito("pausa")["linhas_perdidas"] == 0
        assert eval co_janela_efeito("pausa")["chamados_abertos"] > 0
        assert eval co_janela_efeito("marca")["chamados_abertos"] == 0
        assert eval co_janela_efeito("")["pendencia"] is None

    testcase fila_muda_quem_passa_do_prazo:
        $ r1 = co_fila_simular("chegada")
        $ r2 = co_fila_simular("prioridade")
        $ r3 = co_fila_simular("prazo")
        assert eval [c["id"] for c in r1["ordem"]] == ["48301", "48302", "48303", "48304"]
        assert eval r1["atrasados"] == ["48303"] and r2["atrasados"] == ["48303"] and r3["atrasados"] == []
        assert eval [c["id"] for c in r3["ordem"]][0] == "48303"
        assert eval r2["atraso_max"] < r1["atraso_max"]

    testcase triagem_duas_sugestoes_acertam_o_mesmo_e_erram_diferente:
        $ t = co_triagem_comparar()
        assert eval t["a"]["acertos"] == t["b"]["acertos"] == 6 and t["total"] == 8
        assert eval t["a"]["urgentes_achados"] == 1 and t["a"]["alarmes_falsos"] == 0
        assert eval t["b"]["urgentes_achados"] == 3 and t["b"]["alarmes_falsos"] == 2

    testcase aula_aplicada_funciona_sem_curso:
        $ universidade_caderno = {}
        assert eval co_retro_aula_aplicada("fila") is False
        $ universidade_caderno = {"corporativo": {"fila": {"aplicacao": None}, "ia": {"aplicacao": {"operacao": "x"}}}}
        assert eval co_retro_aula_aplicada("fila") is False and co_retro_aula_aplicada("outro") is False
        assert eval co_retro_aula_aplicada("ia") is True
        $ universidade_caderno = {}

    testcase acompanhamento_le_evidencia_e_reversao:
        $ co_ensaio_reversao = "restauracao"
        $ itens = co_acompanhamento()
        assert eval any("nove" in t.lower() or "9" in t for dono, t in itens)
        $ co_ensaio_reversao = "marca"
        $ itens = co_acompanhamento()
        assert eval not any("reaplicar" in t.lower() for dono, t in itens)
        assert eval len(itens) <= 4 and all(dono and t for dono, t in itens)

    # ---- Semana 5: quem escolhe o que fica no ensaio ----

    testcase ensaio_presente_decide_pela_marca_depois_de_ler_as_duas_reversoes:
        $ co_ensaio_papel = "ensaio"
        $ co_ensaio_reversao = ""
        $ co_ensaio_dados_vistos = []
        run Jump("rw_teste_co_ensaio")
        advance until screen "choice"
        # A decisão só abre depois de ler as duas reversões.
        assert eval not any("escolher a reversão" in i.caption for i in renpy.get_screen("choice").scope["items"])
        click id "choice_opcao_1"
        advance until screen "choice"
        click id "choice_opcao_1"
        advance until screen "choice"
        assert eval co_ensaio_dados_vistos == ["restauracao", "marca"]
        assert eval any("escolher a reversão" in i.caption for i in renpy.get_screen("choice").scope["items"])
        click id "choice_opcao_1"
        advance until screen "choice"
        click id "choice_opcao_1"
        advance until "Fim do teste do ensaio."
        assert eval co_ensaio_reversao == "marca" and co_ensaio_decidido_por == "voce"

    testcase ensaio_descanso_nao_abre_menu_e_a_equipe_decide:
        $ co_ensaio_papel = "descanso"
        $ co_ensaio_reversao = ""
        run Jump("rw_teste_co_ensaio")
        advance until "Fim do teste do ensaio."
        assert eval co_ensaio_reversao == "marca" and co_ensaio_decidido_por == "equipe"

    testcase ensaio_nao_sobrescreve_escolha_ao_reabrir:
        $ co_ensaio_papel = "descanso"
        $ co_ensaio_reversao = "restauracao"
        $ co_ensaio_decidido_por = "voce"
        run Jump("rw_teste_co_ensaio")
        advance until "Fim do teste do ensaio."
        assert eval co_ensaio_reversao == "restauracao" and co_ensaio_decidido_por == "voce"

    # ---- Semana 5: o item que ficou de fora volta como conversa, uma vez, na cena real da co_15 ----
    # atividade_planejamento já chama universidade_conversar_plano; a cena não pode perguntar de novo.

    testcase plano_da_cena_pergunta_uma_vez_e_seguir_nao_repete:
        $ universidade_caderno = {"corporativo": {"capacidade": {"ideia": "renegociar", "modo": "experimentar", "aplicacao": None}}}
        $ universidade_apoios = {"corporativo": {"capacidade"}}
        run Jump("co_15_gestao")
        advance until screen "planejamento_quadro"
        click id "planejamento_item_0"
        pause until eval planejamento_sel == [0]
        click id "planejamento_item_1"
        pause until eval planejamento_sel == [0, 1]
        click id "planejamento_conferir"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        click id "planejamento_concluir"
        advance until screen "choice"
        click id "choice_opcao_1"
        advance until "Próximo ponto: o CAB"
        assert eval universidade_caderno["corporativo"]["capacidade"]["aplicacao"] is None
        $ universidade_caderno, universidade_apoios, planejamentos = {}, {}, {}

    testcase plano_da_cena_combinar_registra_a_conversa:
        $ universidade_caderno = {"corporativo": {"capacidade": {"ideia": "renegociar", "modo": "experimentar", "aplicacao": None}}}
        $ universidade_apoios = {"corporativo": {"capacidade"}}
        run Jump("co_15_gestao")
        advance until screen "planejamento_quadro"
        click id "planejamento_item_0"
        pause until eval planejamento_sel == [0]
        click id "planejamento_item_1"
        pause until eval planejamento_sel == [0, 1]
        click id "planejamento_conferir"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        click id "planejamento_concluir"
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until "Próximo ponto: o CAB"
        assert eval universidade_caderno["corporativo"]["capacidade"]["aplicacao"]["operacao"] == "renegociar"
        $ universidade_caderno, universidade_apoios, planejamentos = {}, {}, {}

    testcase plano_da_cena_sem_aula_segue_sem_menu:
        $ universidade_caderno = {}
        run Jump("co_15_gestao")
        advance until screen "planejamento_quadro"
        click id "planejamento_item_0"
        pause until eval planejamento_sel == [0]
        click id "planejamento_item_1"
        pause until eval planejamento_sel == [0, 1]
        click id "planejamento_conferir"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        click id "planejamento_concluir"
        advance until "Próximo ponto: o CAB"

    # ---- Semana 8: o que a equipe observa depende da reversão escolhida ----

    testcase janela_restauracao_apaga_linhas_da_rotina:
        $ co_ensaio_reversao = "restauracao"
        run Jump("rw_teste_co_janela")
        advance until "nove fechamentos"
        advance until "Fim do teste da janela."

    testcase janela_marca_preserva_a_trilha:
        $ co_ensaio_reversao = "marca"
        run Jump("rw_teste_co_janela")
        advance until "nenhuma a menos"
        advance until "Fim do teste da janela."

    testcase janela_sem_registro_mantem_texto_antigo:
        $ co_ensaio_reversao = ""
        run Jump("rw_teste_co_janela")
        advance until "volta ao estado de antes da carga"
        advance until "Fim do teste da janela."

    # ---- Retrospectiva opcional: funciona sem aula ----

    testcase retrospectiva_recusada_nao_muda_nada:
        $ co_retro_fila = ""
        run Jump("rw_teste_co_retro")
        advance until screen "choice"
        click id "choice_opcao_1"
        advance until "Fim do teste da retrospectiva."
        assert eval co_retro_fila == "" and co_retro_triagem == ""

    testcase retrospectiva_permite_rever_a_primeira_regra_com_os_chamados_a_vista:
        $ universidade_caderno = {}
        run Jump("rw_teste_co_retro")
        advance until screen "choice"
        click id "choice_opcao_0"
        # primeira regra: ordem de chegada
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "choice"
        # depois do resultado: prioridade (0), prazo (1) e fechar (2)
        assert eval len(renpy.get_screen("choice").scope["items"]) == 3
        click id "choice_opcao_1"
        advance until screen "choice"
        # chegada e prazo já vistas: prioridade (0) e fechar (1)
        assert eval len(renpy.get_screen("choice").scope["items"]) == 2
        click id "choice_opcao_1"
        advance until screen "choice"
        click id "choice_opcao_1"
        advance until "Fim do teste da retrospectiva."
        assert eval co_retro_fila_primeira == "chegada" and co_retro_fila == "prazo" and co_retro_triagem == "b"

    testcase retrospectiva_aceita_a_primeira_regra_e_a_triagem_manual:
        $ universidade_caderno = {}
        run Jump("rw_teste_co_retro")
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "choice"
        click id "choice_opcao_2"
        advance until screen "choice"
        click id "choice_opcao_2"
        advance until screen "choice"
        click id "choice_opcao_2"
        advance until "Fim do teste da retrospectiva."
        assert eval co_retro_fila_primeira == co_retro_fila == "prazo" and co_retro_triagem == "manual"

    # ---- Aplicação na aula: só com evidência, só de nota preparada, só a primeira vez ----

    testcase fila_so_vira_evidencia_depois_de_comparar_prioridade_com_prazo:
        $ co_retro_fila_regras = ["chegada", "prioridade"]
        assert eval co_fila_observacao() is None
        $ co_retro_fila_regras = ["prazo"]
        assert eval co_fila_observacao() is None
        $ co_retro_fila_regras = ["prioridade", "prazo"]
        assert eval "amostra" in co_fila_observacao() and "48303" in co_fila_observacao() and "21 min" in co_fila_observacao()

    testcase triagem_explica_tipo_de_erro_em_qualquer_escolha_e_conferencia_so_com_sugestao:
        assert eval sorted(co_triagem_observacoes("manual")) == ["tipo_erro"]
        assert eval sorted(co_triagem_observacoes("a")) == ["conferencia", "tipo_erro"]
        assert eval "amostra" in co_triagem_observacoes("b")["tipo_erro"] and "sem fechar chamado" in co_triagem_observacoes("b")["conferencia"]

    testcase retrospectiva_aplica_fila_e_ia_nas_notas_preparadas:
        $ universidade_caderno = {"corporativo": {
            "fila": {"ideia": "desempate", "modo": "experimentar", "aplicacao": None},
            "ia": {"ideia": "tipo_erro", "modo": "debater", "aplicacao": None}}}
        $ universidade_apoios = {"corporativo": {"fila", "ia"}}
        run Jump("rw_teste_co_retro")
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "choice"
        click id "choice_opcao_1"
        advance until screen "choice"
        click id "choice_opcao_1"
        advance until screen "choice"
        click id "choice_opcao_1"
        advance until screen "choice"
        click id "choice_opcao_1"
        advance until "Fim do teste da retrospectiva."
        $ fila = universidade_caderno["corporativo"]["fila"]["aplicacao"]
        $ ia = universidade_caderno["corporativo"]["ia"]["aplicacao"]
        assert eval fila["operacao"] == "ensaio" and "amostra" in fila["detalhe"]["observacao"]
        assert eval ia["operacao"] == "ensaio" and "amostra" in ia["detalhe"]["observacao"]
        assert eval any("amostra" in d["corpo"] and d["estado"] == "Aplicação acompanhada" for d in universidade_documentos("corporativo"))
        assert eval set(co_retro_notas) == {"fila", "ia"}
        $ universidade_caderno, universidade_apoios, co_retro_notas = {}, {}, {}

    testcase retrospectiva_sem_comparar_prazo_nao_aplica_fila_nem_conferencia_sem_sugestao:
        $ universidade_caderno = {"corporativo": {
            "fila": {"ideia": "desempate", "modo": "experimentar", "aplicacao": None},
            "ia": {"ideia": "conferencia", "modo": "debater", "aplicacao": None}}}
        $ universidade_apoios = {"corporativo": {"fila", "ia"}}
        run Jump("rw_teste_co_retro")
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "choice"
        # chegada vista: prioridade (0), prazo (1), fechar (2)
        click id "choice_opcao_2"
        advance until screen "choice"
        click id "choice_opcao_2"
        advance until "Fim do teste da retrospectiva."
        assert eval universidade_caderno["corporativo"]["fila"]["aplicacao"] is None
        assert eval universidade_caderno["corporativo"]["ia"]["aplicacao"] is None
        assert eval set(co_retro_notas) == {"ia"} and co_retro_triagem == "manual"
        $ universidade_caderno, universidade_apoios, co_retro_notas = {}, {}, {}

    testcase retrospectiva_conferencia_aplica_quando_a_sugestao_ordenou_a_fila:
        $ universidade_caderno = {"corporativo": {"ia": {"ideia": "conferencia", "modo": "debater", "aplicacao": None}}}
        $ universidade_apoios = {"corporativo": {"ia"}}
        run Jump("rw_teste_co_retro")
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "choice"
        click id "choice_opcao_2"
        advance until screen "choice"
        # prazo visto: chegada (0), prioridade (1), fechar (2)
        click id "choice_opcao_2"
        advance until screen "choice"
        click id "choice_opcao_1"
        advance until "Fim do teste da retrospectiva."
        assert eval "sem fechar chamado" in universidade_caderno["corporativo"]["ia"]["aplicacao"]["detalhe"]["observacao"]
        $ universidade_caderno, universidade_apoios, co_retro_notas = {}, {}, {}

    testcase retrospectiva_nao_aplica_nota_so_guardada_nem_troca_a_primeira_evidencia:
        $ universidade_caderno = {"corporativo": {
            "fila": {"ideia": "desempate", "modo": "experimentar", "aplicacao": {"operacao": "planejamento", "semana": 3, "detalhe": {}}},
            "ia": {"ideia": "tipo_erro", "modo": "debater", "aplicacao": None}}}
        $ universidade_apoios = {"corporativo": {"fila"}}
        run Jump("rw_teste_co_retro")
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "choice"
        click id "choice_opcao_1"
        advance until screen "choice"
        click id "choice_opcao_1"
        advance until screen "choice"
        click id "choice_opcao_1"
        advance until screen "choice"
        click id "choice_opcao_1"
        advance until "Fim do teste da retrospectiva."
        assert eval universidade_caderno["corporativo"]["fila"]["aplicacao"]["operacao"] == "planejamento"
        assert eval universidade_caderno["corporativo"]["ia"]["aplicacao"] is None
        assert eval set(co_retro_notas) == {"fila", "ia"}
        $ universidade_caderno, universidade_apoios, co_retro_notas = {}, {}, {}

    testcase retrospectiva_sem_aula_guarda_o_resultado_sem_criar_nota:
        $ universidade_caderno = {}
        $ universidade_apoios = {}
        run Jump("rw_teste_co_retro")
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "choice"
        click id "choice_opcao_1"
        advance until screen "choice"
        click id "choice_opcao_1"
        advance until screen "choice"
        click id "choice_opcao_1"
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until "Fim do teste da retrospectiva."
        assert eval universidade_caderno == {} and set(co_retro_notas) == {"fila", "ia"}
        assert eval co_retro_triagem == "a" and "amostra" in co_retro_notas["ia"]
        $ co_retro_notas = {}

label rw_teste_co_ensaio:
    "Início do teste do ensaio."
    call co_ensaio_registro
    "Fim do teste do ensaio."
    return

label rw_teste_co_janela:
    "Início do teste da janela."
    call co_janela_reversao
    "Fim do teste da janela."
    return

label rw_teste_co_retro:
    "Início do teste da retrospectiva."
    call co_retrospectiva_fila
    "Fim do teste da retrospectiva."
    return
