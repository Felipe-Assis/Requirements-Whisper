# Caso da reserva (Startup, semana 6): "Desistir da troca" com e sem reserva original.
# Usa uma amostra fictícia; não mexe na agenda, no caderno nem na entrega.
# O runner avalia assert eval duas vezes; ações ficam em linhas com $.
label rw_teste_reserva_oferta:
    call st_reserva_transferencia
    "Retorno da reserva."
    return

label rw_teste_reserva_save:
    "A amostra da reserva está preparada."
    "Reserva pronta para salvar."
    return

init python:
    def rw_reserva_fora_do_projeto():
        """O que o exercício não pode tocar: agenda, caderno da aula, oficina do gasto e entrega."""
        return repr((store.agenda_semanas, store.agenda_semana_atual, store.universidade_caderno,
            store.universidade_apoios, sorted(store.registros), store.energia_semana, store.projeto_entregas,
            store.st_oficina_gastos, store.im_blocos, store.st_acertos, store.amizade_st_qualidade))

    def rw_reserva_prever_tudo(com="manter", sem="nada"):
        st_reserva_prever("com", com)
        st_reserva_prever("sem", sem)

testsuite transferencia_reserva:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"
        $ st_reserva_iniciar()

    testcase amostra_tem_reserva_original_e_pedido_sem_reserva:
        assert eval st_reserva_situacao("com") == {"reserva": "18h30", "troca": "19h"}
        assert eval st_reserva_situacao("sem") == {"reserva": None, "troca": "19h"}

    testcase versao_da_equipe_so_perde_a_reserva_quando_ela_existe:
        $ rw_reserva_prever_tudo()
        $ rw_ok = st_reserva_rodar()
        assert eval rw_ok
        assert eval st_reserva["tentativas"][0]["versao"] == "equipe"
        assert eval st_reserva["tentativas"][0]["resultado"] == {"com": None, "sem": None}
        assert eval st_reserva["tentativas"][0]["app_ok"] == {"com": False, "sem": True}
        assert eval not st_reserva_pronto()
        assert eval st_reserva_defeito_visto()

    testcase versao_corrigida_preserva_as_duas_situacoes:
        $ rw_reserva_prever_tudo()
        $ st_reserva_versao("corrigida")
        $ st_reserva_rodar()
        assert eval st_reserva["tentativas"][0]["resultado"] == {"com": "18h30", "sem": None}
        assert eval st_reserva["tentativas"][0]["app_ok"] == {"com": True, "sem": True}
        assert eval st_reserva_pronto()
        assert eval not st_reserva_defeito_visto()
        assert eval st_reserva_guardar() == "concluido"

    testcase evidencia_da_equipe_nao_conclui_mesmo_com_previsao_certa:
        $ rw_reserva_prever_tudo()
        $ st_reserva_rodar()
        assert eval st_reserva_guardar() == "pendente"
        assert eval not st_reserva["concluido"]

    testcase trocar_a_versao_depois_da_correcao_exige_novo_ensaio:
        $ rw_reserva_prever_tudo()
        $ st_reserva_versao("corrigida")
        $ st_reserva_rodar()
        assert eval st_reserva_pronto()
        $ st_reserva_versao("equipe")
        assert eval not st_reserva_pronto()

    testcase rodar_exige_as_duas_previsoes_e_codigos_validos:
        $ st_reserva_prever("com", "manter")
        $ rw_antes = repr(st_reserva)
        $ rw_ok = st_reserva_rodar()
        assert eval not rw_ok
        $ rw_ok = st_reserva_prever("sem", "manter")
        assert eval not rw_ok
        $ rw_ok = st_reserva_prever("outra", "nada")
        assert eval not rw_ok
        $ rw_ok = st_reserva_versao("inexistente")
        assert eval not rw_ok
        assert eval repr(st_reserva) == rw_antes

    testcase primeira_tentativa_fica_registrada_mesmo_com_nova_previsao:
        $ rw_reserva_prever_tudo(com="perder")
        $ st_reserva_rodar()
        assert eval aprendizagem["st_d16_reserva"] is False
        assert eval st_reserva["tentativas"][0]["previsao_ok"] == {"com": False, "sem": True}
        $ rw_reserva_prever_tudo()
        $ st_reserva_versao("corrigida")
        $ st_reserva_rodar()
        assert eval aprendizagem["st_d16_reserva"] is False
        assert eval len(st_reserva["tentativas"]) == 2
        assert eval st_reserva["tentativas"][0]["previsao"]["com"] == "perder"
        assert eval st_reserva_resumo()["previu_certo"] is False

    testcase previsao_certa_sem_dica_conta_como_autonoma:
        $ aprendizagem_apoios.discard("st_d16_reserva")
        $ rw_reserva_prever_tudo()
        $ st_reserva_rodar()
        assert eval aprendizagem["st_d16_reserva"] is True
        assert eval not st_reserva["dica"]
        assert eval st_reserva_resumo()["previu_certo"] is True

    testcase dica_fica_registrada_e_nao_muda_o_ensaio:
        $ aprendizagem_apoios.discard("st_d16_reserva")
        $ rw_reserva_prever_tudo()
        $ rw_antes = repr(st_reserva["previsoes"])
        $ rw_dica = st_reserva_dica()
        assert eval "antes" in rw_dica
        assert eval st_reserva["dica"]
        assert eval "st_d16_reserva" in aprendizagem_apoios
        assert eval repr(st_reserva["previsoes"]) == rw_antes
        assert eval st_reserva["tentativas"] == []
        $ st_reserva_rodar()
        assert eval aprendizagem["st_d16_reserva"] is False
        assert eval st_reserva_resumo()["dica"]

    testcase dica_tem_o_mesmo_apoio_para_quem_foi_ou_faltou_a_aula:
        assert eval st_reserva_acesso() == "sem_aula"
        $ rw_dica_sem = st_reserva_dica()
        $ universidade_iniciar("criterio")
        $ universidade_modo("exemplo")
        $ universidade_ideia("antes_depois")
        $ universidade_concluir(preparar=False)
        assert eval st_reserva_acesso() == "aula"
        $ rw_dica_com = st_reserva_dica()
        assert eval "antes" in rw_dica_sem and "antes" in rw_dica_com

    testcase exercicio_inteiro_nao_toca_agenda_caderno_nem_entrega:
        $ universidade_iniciar("criterio")
        $ universidade_modo("exemplo")
        $ universidade_ideia("antes_depois")
        $ universidade_concluir(preparar=True)
        $ rw_antes = rw_reserva_fora_do_projeto()
        $ rw_reserva_prever_tudo(com="trocar", sem="criar")
        $ st_reserva_dica()
        $ st_reserva_rodar()
        $ st_reserva_versao("corrigida")
        $ st_reserva_rodar()
        $ st_reserva_guardar()
        $ st_reserva_registrar_relacao(True)
        assert eval rw_reserva_fora_do_projeto() == rw_antes

    testcase relacao_guarda_so_a_primeira_resposta:
        $ rw_ok = st_reserva_registrar_relacao(False)
        assert eval rw_ok
        $ rw_ok = st_reserva_registrar_relacao(True)
        assert eval not rw_ok
        assert eval st_reserva["relacao"] is False

    testcase oferta_ignorada_nao_cobra_tempo_nem_registra:
        $ rw_antes = (game_hour, game_minute, dict(aprendizagem), rw_reserva_fora_do_projeto())
        run Jump("rw_teste_reserva_oferta")
        advance until screen "choice"
        click "Deixar com Lorena"
        advance until "Eu mesma confiro a agenda da sala antes de sexta"
        advance until "Retorno da reserva."
        assert eval (game_hour, game_minute, dict(aprendizagem), rw_reserva_fora_do_projeto()) == rw_antes
        assert eval not st_reserva["tentativas"]
        assert eval st_reserva_resumo()["estado"] == "nao_feito"

    testcase fluxo_de_quem_faltou_a_aula:
        $ set_time(18, 0)
        run Jump("rw_teste_reserva_oferta")
        advance until screen "choice"
        click "Olhar a agenda da sala"
        advance until screen "st_reserva_tela"
        click id "st_reserva_prever_com_perder"
        click id "st_reserva_prever_sem_nada"
        click id "st_reserva_rodar"
        pause until eval len(st_reserva["tentativas"]) == 1
        assert eval aprendizagem["st_d16_reserva"] is False
        click id "st_reserva_mudar_com"
        click id "st_reserva_prever_com_manter"
        click id "st_reserva_versao_corrigida"
        click id "st_reserva_rodar"
        pause until eval st_reserva_pronto()
        click id "st_reserva_guardar"
        advance until "Retorno da reserva."
        assert eval st_reserva["concluido"]
        assert eval st_reserva["relacao"] is None
        assert eval (game_hour, game_minute) == (18, 20)
        assert eval st_reserva_resumo()["estado"] == "concluido"
        assert eval st_reserva_resumo()["defeito_visto"]

    testcase fluxo_de_quem_foi_a_aula_explica_a_relacao:
        $ universidade_iniciar("criterio")
        $ universidade_modo("exemplo")
        $ universidade_ideia("antes_depois")
        $ universidade_concluir(preparar=False)
        run Jump("rw_teste_reserva_oferta")
        advance until screen "choice"
        click "Olhar a agenda da sala"
        advance until screen "st_reserva_tela"
        click id "st_reserva_prever_com_manter"
        click id "st_reserva_prever_sem_nada"
        click id "st_reserva_versao_corrigida"
        click id "st_reserva_rodar"
        pause until eval st_reserva_pronto()
        click id "st_reserva_guardar"
        advance until screen "choice"
        click "Os dois têm que deixar tudo como estava antes do pedido"
        advance until "Retorno da reserva."
        assert eval st_reserva["relacao"] is True

    testcase sair_com_ensaio_pendente_nao_finge_conclusao:
        run Jump("rw_teste_reserva_oferta")
        advance until screen "choice"
        click "Olhar a agenda da sala"
        advance until screen "st_reserva_tela"
        click id "st_reserva_prever_com_manter"
        click id "st_reserva_prever_sem_nada"
        click id "st_reserva_rodar"
        pause until eval len(st_reserva["tentativas"]) == 1
        click id "st_reserva_guardar"
        advance until "Retorno da reserva."
        assert eval not st_reserva["concluido"]
        assert eval st_reserva_resumo()["estado"] == "pendente"

    testcase voltar_ao_exercicio_nao_cobra_o_tempo_duas_vezes:
        $ set_time(18, 0)
        run Jump("rw_teste_reserva_oferta")
        advance until screen "choice"
        click "Olhar a agenda da sala"
        advance until screen "st_reserva_tela"
        click id "st_reserva_guardar"
        advance until "Retorno da reserva."
        assert eval (game_hour, game_minute) == (18, 20)
        run Jump("rw_teste_reserva_oferta")
        advance until screen "choice"
        click "Olhar a agenda da sala"
        advance until screen "st_reserva_tela"
        click id "st_reserva_guardar"
        advance until "Retorno da reserva."
        assert eval (game_hour, game_minute) == (18, 20)

    testcase save_e_load_mantem_previsao_evidencia_e_dica:
        run Jump("rw_teste_reserva_save")
        advance until "Reserva pronta para salvar."
        $ rw_reserva_prever_tudo(com="perder")
        $ st_reserva_dica()
        $ st_reserva_rodar()
        $ renpy._rw_reserva_estado = repr(st_reserva)
        run FileSave("rw_reserva", confirm=False)
        pause 0.3
        $ st_reserva_iniciar()
        $ st_reserva.clear()
        run FileLoad("rw_reserva", confirm=False)
        pause until screen "say"
        assert eval repr(st_reserva) == renpy._rw_reserva_estado
        $ del renpy._rw_reserva_estado
        assert eval aprendizagem["st_d16_reserva"] is False
        assert eval "st_d16_reserva" in aprendizagem_apoios

    testcase tela_funciona_por_teclado_e_texto_maior:
        $ persistent.texto_maior = True
        run Jump("rw_teste_reserva_oferta")
        advance until screen "choice"
        click "Olhar a agenda da sala"
        advance until screen "st_reserva_tela"
        assert eval renpy.get_widget("st_reserva_tela", "st_reserva_feedback").style.size == 34
        keysym "K_ESCAPE"
        advance until "Retorno da reserva."
        $ persistent.texto_maior = False

    testcase retomada_no_lancamento_usa_o_resultado_da_reserva:
        parameter percurso = ["concluida", "pendente"]
        $ renpy._rw_reserva_prefs = (persistent.im_pular, _preferences.transitions, _preferences.text_cps)
        $ persistent.im_pular = True
        $ _preferences.transitions = 0
        $ _preferences.text_cps = 0
        $ player_name = "Ana"
        $ chosen_job = "startup"
        $ registros.add("st_reg_metricas")
        $ rw_reserva_prever_tudo()
        $ st_reserva_rodar()
        if eval percurso == "concluida":
            $ st_reserva_versao("corrigida")
            $ st_reserva_rodar()
        $ st_reserva_guardar()
        run Jump("st_18_lancamento")
        advance until screen "choice" timeout 30
        click id "choice_opcao_2"
        pause until not screen "choice" timeout 30
        # O plantão, a frase de ajuda e o ponto de ônibus ficam antes da quinta.
        advance until screen "choice"
        click "Me conta passo a passo. Vou repetir aqui."
        advance until screen "st_plantao_repetir"
        click id "app_excluir_AL-18"
        click id "app_cancelar"
        click id "st_plantao_decidir"
        advance until screen "choice"
        click "Corrigir hoje e repetir os mesmos testes."
        advance until screen "st_letra_monta"
        click id "st_letra_mandar"
        advance until screen "st_plantao_bia"
        click id "st_plantao_devolver"
        advance until screen "st_letra_bia"
        click id "st_letra_ficar"
        advance until screen "st_tunel_cafe"
        click id "st_tunel_salvar"
        click id "st_tunel_esperar"
        advance until screen "st_tunel_cafe"
        click id "st_tunel_mostrar"
        advance until screen "choice" timeout 30
        click id "choice_opcao_0"
        pause until not screen "choice" timeout 30
        # O caderno do Vinícius, na coxia.
        advance until screen "choice" timeout 30
        click id "choice_opcao_0"
        pause until not screen "choice" timeout 30
        advance until "O que importa é quem volta" timeout 30
        click id "cenario_ler_painel"
        pause 0.2
        click id "cenario_ler_painel"
        pause 0.2
        advance until screen "av_documento_tela"
        keysym "K_ESCAPE"
        advance until screen "projeto_painel"
        keysym "K_ESCAPE"
        advance until screen "st_produto_previa"
        click id "st_produto_voltar"
        if eval percurso == "concluida":
            advance until "Com a reserva das 18h30, a versão da equipe perdia o horário"
        else:
            advance until "A agenda da sala ficou pendente"
        advance until "Uma coisa é o que você estudou"
        $ persistent.im_pular, _preferences.transitions, _preferences.text_cps = renpy._rw_reserva_prefs
        $ del renpy._rw_reserva_prefs

    testcase cartoes_mostram_o_aviso_e_o_resultado_antes_das_previsoes:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_teste_reserva_oferta")
        advance until screen "choice"
        click "Olhar a agenda da sala"
        advance until screen "st_reserva_tela"
        assert eval renpy.get_widget("st_reserva_tela", "st_reserva_aviso_com") is None
        click id "st_reserva_prever_com_manter"
        click id "st_reserva_prever_sem_nada"
        click id "st_reserva_rodar"
        pause until eval len(st_reserva["tentativas"]) == 1
        assert eval "Aviso do app · Cancelado" in "".join(renpy.get_widget("st_reserva_tela", "st_reserva_aviso_com").text)
        assert eval "Aviso do app · Cancelado" in "".join(renpy.get_widget("st_reserva_tela", "st_reserva_aviso_sem").text)
        assert eval "sem reserva" in "".join(renpy.get_widget("st_reserva_tela", "st_reserva_resultado_com").text)
        assert eval "sem reserva" in "".join(renpy.get_widget("st_reserva_tela", "st_reserva_resultado_sem").text)
        assert eval renpy.get_widget("st_reserva_tela", "st_reserva_prever_com_manter") is None
        assert eval renpy.get_widget("st_reserva_tela", "st_reserva_mudar_com") is not None
        click id "st_reserva_mudar_com"
        pause 0.3
        assert eval renpy.get_screen("st_reserva_tela").scope["editando"]["com"]
        assert eval not renpy.get_screen("st_reserva_tela").scope["editando"]["sem"]
        assert eval renpy.get_widget("st_reserva_tela", "st_reserva_prever_sem_nada") is None
        click id "st_reserva_versao_corrigida"
        click id "st_reserva_rodar"
        pause until eval st_reserva_pronto()
        pause 0.3
        assert eval not renpy.get_screen("st_reserva_tela").scope["editando"]["com"]
        assert eval "reserva às 18h30" in "".join(renpy.get_widget("st_reserva_tela", "st_reserva_resultado_com").text)
        keysym "K_ESCAPE"
        advance until "Retorno da reserva."
        $ persistent.texto_maior = False
