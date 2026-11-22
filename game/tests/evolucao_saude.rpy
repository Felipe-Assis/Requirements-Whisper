# Evolução da Saúde: comparar duas fichas na semana 6 e fechar a semana 8 com
# o que foi de fato observado. Tudo roda sobre cópias, sem tocar na bancada real.
label rw_teste_evo_comparar:
    call sa_evo_comparar_fichas
    "Comparação encerrada."
    return

# Pular a cena narra o resultado numa linha e não abre o notebook.
label rw_teste_evo_pular:
    $ renpy.dynamic("rw_prefs_pular")
    $ rw_prefs_pular = (_preferences.skip_unseen, _preferences.skip_after_choices)
    $ _preferences.skip_unseen = True
    $ _preferences.skip_after_choices = True
    call sa_evo_comparar_fichas
    $ config.skipping = None
    $ _preferences.skip_unseen, _preferences.skip_after_choices = rw_prefs_pular
    "Comparação pulada."
    return

testsuite evolucao_saude:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        $ aprendizagem_apoios.discard("oficina_saude_cadastro")

    testcase marcos_tem_oito_semanas_e_rotulos_reais:
        assert eval [m["semana"] for m in SA_EVO_MARCOS] == [1, 2, 3, 4, 5, 6, 7, 8]
        assert eval all(renpy.has_label(m["origem"]) and renpy.has_label(m["volta"]) for m in SA_EVO_MARCOS)
        assert eval all(m["estado"] in ("efetivo", "parcial") for m in SA_EVO_MARCOS)

    testcase comparacao_com_ordem_insegura_deixa_ficha_gravada:
        assert eval sa_cadastro_ordem == ["gravar", "validar", "duplicidade"]
        $ rw_cmp = sa_evo_comparar()
        assert eval not rw_cmp["intacto"]
        assert eval len(rw_cmp["recusada"]["depois"]) == len(rw_cmp["recusada"]["antes"]) + 1
        assert eval rw_cmp["aceita"]["resultado"] == "aceito"

    testcase comparacao_com_ordem_segura_preserva_o_cadastro:
        $ sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        $ rw_cmp = sa_evo_comparar()
        assert eval rw_cmp["intacto"]
        assert eval rw_cmp["recusada"]["depois"] == rw_cmp["recusada"]["antes"]
        assert eval len(rw_cmp["aceita"]["depois"]) == len(rw_cmp["aceita"]["antes"]) + 1

    testcase comparar_nao_mexe_na_bancada:
        $ rw_antes = (list(sa_cadastro_ordem), dict(sa_cadastro_resultados), sa_cadastro_revisao, dict(projeto_primeiros_ensaios), dict(projeto_entregas), dict(aprendizagem))
        $ sa_evo_comparar()
        assert eval rw_antes == (list(sa_cadastro_ordem), dict(sa_cadastro_resultados), sa_cadastro_revisao, dict(projeto_primeiros_ensaios), dict(projeto_entregas), dict(aprendizagem))

    testcase primeira_previsao_fica_e_save_antigo_nao_tem_registro:
        assert eval sa_evo_comparacao == {}
        $ sa_evo_registrar_comparacao("intacto")
        assert eval sa_evo_comparacao["previsao"] == "intacto" and sa_evo_comparacao["observado"] == "gravada"
        assert eval not sa_evo_comparacao["acertou"]
        $ sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        $ sa_evo_registrar_comparacao("gravada")
        assert eval sa_evo_comparacao["previsao"] == "intacto" and sa_evo_comparacao["observado"] == "gravada"

    testcase previsao_certa_sobre_a_propria_sequencia:
        $ sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        $ sa_evo_registrar_comparacao("intacto")
        assert eval sa_evo_comparacao["acertou"] and sa_evo_comparacao["observado"] == "intacto"
        $ sa_evo_registrar_comparacao("mensagem")
        assert eval sa_evo_comparacao["previsao"] == "intacto"

    testcase mensagem_na_tela_nunca_e_previsao_certa:
        $ sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        $ sa_evo_registrar_comparacao("mensagem")
        assert eval not sa_evo_comparacao["acertou"]

    testcase reconferir_registra_a_correcao:
        $ sa_evo_registrar_comparacao("gravada")
        assert eval "reconferido" not in sa_evo_comparacao
        assert eval not sa_evo_reconferir()["intacto"]
        $ sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        assert eval sa_evo_reconferir()["intacto"]
        assert eval sa_evo_comparacao["reconferido"] is True and sa_evo_comparacao["previsao"] == "gravada"

    testcase reconferir_sem_registro_nao_inventa_historico:
        $ sa_evo_reconferir()
        assert eval sa_evo_comparacao == {}

    testcase nivel_sem_demonstracao_e_revisao:
        assert eval sa_evo_nivel() == "revisao"
        $ sa_cadastro_aberta = True
        $ sa_cadastro_ensaiar("nome_ausente")
        assert eval sa_evo_nivel() == "revisao"

    testcase nivel_evidencia_propria_e_com_ajuda:
        $ sa_cadastro_aberta = True
        $ pistas_usadas.add("saude_p_cpf")
        $ sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        python:
            for caso in SA_CADASTRO_CASOS:
                sa_cadastro_ensaiar(caso)
        $ projeto_publicar("saude")
        assert eval sa_evo_nivel() == "propria"
        $ aprendizagem_orientar("oficina_saude_cadastro")
        assert eval sa_evo_nivel() == "com_ajuda"
        $ aprendizagem_apoios.discard("oficina_saude_cadastro")

    testcase fechamento_sem_entrega_diz_o_que_falta:
        $ rw_fecho = sa_evo_fechamento()
        assert eval rw_fecho["nivel"] == "revisao" and rw_fecho["aprovados"] == 0
        assert eval "demonstra" in rw_fecho["evidencia"].lower()
        assert eval rw_fecho["pendencia"] and rw_fecho["proxima"]

    testcase fechamento_consistente_tem_limite_honesto:
        $ sa_cadastro_aberta = True
        $ pistas_usadas.add("saude_p_cpf")
        $ sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        python:
            for caso in SA_CADASTRO_CASOS:
                sa_cadastro_ensaiar(caso)
        $ projeto_publicar("saude")
        $ rw_fecho = sa_evo_fechamento()
        assert eval rw_fecho["aprovados"] == 5 and rw_fecho["total"] == 5
        assert eval "5 de 5" in rw_fecho["evidencia"]
        assert eval "cadastro" in rw_fecho["pendencia"].lower()
        $ s14_acordo_escopo = "base_primeiro"
        assert eval "Adeus Cigarro" in sa_evo_fechamento()["pendencia"]
        $ s14_acordo_escopo = "investigar_agora"
        assert eval "Adeus Cigarro" not in sa_evo_fechamento()["pendencia"]

    testcase fechamento_pendente_aponta_o_caso_e_a_proxima_verificacao:
        $ sa_cadastro_aberta = True
        $ sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        $ sa_cadastro_ensaiar("nome_ausente")
        $ sa_cadastro_ensaiar("duplicata")
        $ projeto_publicar("saude")
        $ rw_fecho = sa_evo_fechamento()
        assert eval rw_fecho["aprovados"] == 2
        assert eval "2 de 5" in rw_fecho["evidencia"]
        assert eval SA_CADASTRO_CASOS["valido"] in rw_fecho["pendencia"] or SA_CADASTRO_CASOS["sem_documento"] in rw_fecho["pendencia"]
        assert eval rw_fecho["proxima"].split()[0] in ("Rodar", "Repetir")

    testcase fechamento_retoma_item_confirmado_que_ficou_fora_do_plano:
        $ sa_cadastro_aberta = True
        $ pistas_usadas.add("saude_p_cpf")
        $ sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        python:
            for caso in SA_CADASTRO_CASOS:
                sa_cadastro_ensaiar(caso)
        $ projeto_publicar("saude")
        $ planejamentos = {"saude_plano": {"selecionados": [1, 2], "cobertura": 1, "total": 2, "primeira_cobertura": 1}}
        assert eval "autosave" in sa_evo_fechamento()["pendencia"].lower()
        $ planejamentos = {"saude_plano": {"selecionados": [0, 1], "cobertura": 2, "total": 2, "primeira_cobertura": 2}}
        assert eval "autosave" not in sa_evo_fechamento()["pendencia"].lower()

    testcase fechamento_prioriza_falha_observada:
        $ sa_cadastro_aberta = True
        $ sa_cadastro_ensaiar("nome_ausente")
        $ projeto_publicar("saude")
        $ rw_fecho = sa_evo_fechamento()
        assert eval SA_CADASTRO_CASOS["nome_ausente"] in rw_fecho["pendencia"]
        assert eval "gravad" in rw_fecho["pendencia"].lower()

    testcase fechamento_cita_a_comparacao_so_se_ela_ocorreu:
        $ sa_cadastro_aberta = True
        $ sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        $ sa_cadastro_ensaiar("valido")
        $ projeto_publicar("saude")
        assert eval "duas fichas" not in sa_evo_fechamento()["evidencia"]
        $ sa_evo_registrar_comparacao("intacto")
        assert eval "duas fichas" in sa_evo_fechamento()["evidencia"]

    testcase fluxo_previsao_certa_com_ordem_segura:
        $ sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        run Jump("rw_teste_evo_comparar")
        advance until screen "choice"
        click "Só as duas fichas de antes: a recusa não deixa nada."
        advance until screen "sa_evo_notebook"
        assert eval renpy.get_screen("sa_evo_notebook").scope["dados"]["copias"][1]["delta"] == "2 → 2 fichas (sem mudança)"
        click id "sa_evo_nb_continuar"
        advance until "Comparação encerrada."
        assert eval sa_evo_comparacao["previsao"] == "intacto" and sa_evo_comparacao["acertou"]
        assert eval aprendizagem["saude_d18_recusa"] is True

    testcase fluxo_previsao_errada_mostra_o_que_ficou:
        $ sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        run Jump("rw_teste_evo_comparar")
        advance until screen "choice"
        click "Depende só do aviso que aparecer na tela."
        advance until screen "sa_evo_notebook"
        click id "sa_evo_nb_continuar"
        advance until "Comparação encerrada."
        assert eval sa_evo_comparacao["previsao"] == "mensagem" and not sa_evo_comparacao["acertou"]
        assert eval sa_evo_comparacao["observado"] == "intacto"

    testcase fluxo_ordem_insegura_pode_deixar_pendente_sem_travar:
        run Jump("rw_teste_evo_comparar")
        advance until screen "choice"
        click "As duas de antes mais a ficha em branco, porque ela chegou a ser gravada."
        advance until screen "sa_evo_notebook"
        click id "sa_evo_nb_continuar"
        advance until screen "choice"
        click "Deixar anotado como pendência."
        advance until "Comparação encerrada."
        assert eval sa_evo_comparacao["acertou"] and sa_evo_comparacao["observado"] == "gravada"
        assert eval "reconferido" not in sa_evo_comparacao
        assert eval sa_cadastro_ordem == ["gravar", "validar", "duplicidade"]

    testcase fluxo_so_acontece_uma_vez:
        $ sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        $ sa_evo_registrar_comparacao("intacto")
        run Jump("rw_teste_evo_comparar")
        advance until "Comparação encerrada."
        assert eval sa_evo_comparacao["previsao"] == "intacto"

    # Notebook da comparação (scripts/mechanics/evidencia_notebook_saude.rpy).
    testcase notebook_mostra_as_duas_copias_com_a_diferenca_real:
        $ rw_dados = sa_evo_notebook_dados(sa_evo_comparar(), "intacto")
        assert eval [c["rotulo"] for c in rw_dados["copias"]] == ["Cópia A", "Cópia B"]
        assert eval [len(c["antes"]) for c in rw_dados["copias"]] == [2, 2]
        assert eval [len(c["depois"]) for c in rw_dados["copias"]] == [3, 3]
        assert eval rw_dados["copias"][0]["depois"][2]["marca"] == "nova"
        assert eval rw_dados["copias"][1]["depois"][2]["marca"] == "indevida"
        assert eval rw_dados["copias"][1]["delta"] == "2 → 3 fichas (+1)"
        assert eval rw_dados["copias"][1]["aviso"] == SA_CADASTRO_SITUACOES["nome_ausente"]
        assert eval rw_dados["previsao"] == "Sua previsão: 2 fichas." and not rw_dados["acertou"]
        assert eval rw_dados["veredito"].startswith("Diferente")
        $ sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        $ rw_dados = sa_evo_notebook_dados(sa_evo_comparar(), "intacto")
        assert eval [len(c["depois"]) for c in rw_dados["copias"]] == [3, 2]
        assert eval all(i["marca"] is None for i in rw_dados["copias"][1]["depois"])
        assert eval rw_dados["veredito"].startswith("Igual") and rw_dados["acertou"]
        $ rw_dados = sa_evo_notebook_dados(sa_evo_comparar(), "mensagem")
        assert eval "aviso" in rw_dados["previsao"] and not rw_dados["acertou"]

    testcase notebook_nao_mostra_evidencia_registrada_se_falta_rodar:
        $ rw_banc = sa_evo_notebook_bancada()
        assert eval not rw_banc["rodado"] and rw_banc["selo"] == "Ainda falta rodar na bancada"
        assert eval "0 de 5" in rw_banc["texto"] and "não conta" in rw_banc["texto"]
        $ sa_cadastro_aberta = True
        $ sa_cadastro_ensaiar("nome_ausente")
        $ rw_banc = sa_evo_notebook_bancada()
        assert eval rw_banc["rodado"] and rw_banc["selo"] == "Registrado na bancada" and "1 de 5" in rw_banc["texto"]
        # Trocar a ordem invalida a evidência: volta a faltar rodar.
        $ sa_cadastro_selecionar("validar")
        $ sa_cadastro_posicionar(0)
        assert eval not sa_evo_notebook_bancada()["rodado"]

    testcase notebook_detalhe_por_toque_nao_regrava_nada:
        run Jump("rw_teste_evo_comparar")
        advance until screen "choice"
        click "As duas de antes mais a ficha em branco, porque ela chegou a ser gravada."
        advance until screen "sa_evo_notebook"
        $ rw_antes = (dict(sa_evo_comparacao), list(sa_cadastro_ordem), dict(sa_cadastro_resultados), sa_cadastro_revisao, dict(aprendizagem), dict(projeto_primeiros_ensaios))
        assert eval renpy.get_screen("sa_evo_notebook").scope["dados"]["copias"][1]["delta"] == "2 → 3 fichas (+1)"
        click id "sa_evo_nb_b_depois_f-demo-03"
        assert eval renpy.get_screen_variable("detalhe", screen="sa_evo_notebook") == ("b", "depois", "F-DEMO-03")
        click id "sa_evo_nb_b_depois_f-demo-03"
        assert eval renpy.get_screen_variable("detalhe", screen="sa_evo_notebook") is None
        click id "sa_evo_nb_a_antes_f-demo-02"
        assert eval renpy.get_screen_variable("detalhe", screen="sa_evo_notebook") == ("a", "antes", "F-DEMO-02")
        assert eval renpy.get_screen("sa_evo_notebook") is not None
        assert eval rw_antes == (dict(sa_evo_comparacao), list(sa_cadastro_ordem), dict(sa_cadastro_resultados), sa_cadastro_revisao, dict(aprendizagem), dict(projeto_primeiros_ensaios))
        click id "sa_evo_nb_continuar"
        advance until screen "choice"
        click "Deixar anotado como pendência."
        advance until "Comparação encerrada."

    testcase notebook_fecha_pelo_menu_do_jogo:
        $ sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        run Jump("rw_teste_evo_comparar")
        advance until screen "choice"
        click "Só as duas fichas de antes: a recusa não deixa nada."
        advance until screen "sa_evo_notebook"
        keysym "K_ESCAPE"
        advance until "Comparação encerrada."
        assert eval renpy.get_screen("sa_evo_notebook") is None

    testcase notebook_pular_nao_abre_a_tela:
        $ sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        run Jump("rw_teste_evo_pular")
        advance until screen "choice"
        # Ligado só aqui: o advance acima dispensa falas e desligaria o skip.
        $ config.skipping = "slow"
        click "Só as duas fichas de antes: a recusa não deixa nada."
        pause until "Comparação pulada." timeout 20
        assert eval renpy.get_screen("sa_evo_notebook") is None
        assert eval sa_evo_comparacao["previsao"] == "intacto" and sa_evo_comparacao["acertou"]
