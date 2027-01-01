# Complementa o teste de virar a noite: descansar mantém a revisão acessível.
init python:
    def rw_parar_na_bancada_trocado(nome, abnormal):
        if nome == "st_oficina_exclusao":
            autopiloto.desligar()

    def rw_parar_na_chegada_startup(nome, abnormal):
        if nome == "st_01_chegada":
            autopiloto.desligar()

testsuite preservacao_integracao:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    after testcase:
        $ autopiloto.desligar()
        if eval rw_parar_na_bancada_trocado in config.label_callbacks:
            $ config.label_callbacks.remove(rw_parar_na_bancada_trocado)
        if eval rw_parar_na_chegada_startup in config.label_callbacks:
            $ config.label_callbacks.remove(rw_parar_na_chegada_startup)

    testcase saude_descansa_e_revisa:
        $ autopiloto.ligar("saude", "primeira", forcar=["Tentar uma solução super inovadora", "Deixar para finalizar pela manhã"], mapa="pular")
        run Start()
        pause until eval autopiloto.terminou() timeout 600
        assert eval autopiloto.relatorio()["motivo"] == "ok"
        assert eval autopiloto.relatorio()["cenas_faltando"] == []
        assert eval any(c.startswith("Deixar para finalizar pela manhã") for l, c in autopiloto.relatorio()["escolhas"])
        assert eval not any("terminar de madrugada" in c for l, c in autopiloto.relatorio()["escolhas"])
        assert eval "scene_18_2_codificacao_final" in autopiloto.ap.labels
        assert eval "mindfulness_dev" in inventario
        assert eval set(revisoes_realizadas) == {"função", "validação"}
        assert eval bugs_detectados == 0 and "selo_codigo_sem_bugs" in inventario
        assert eval autopiloto.relatorio()["final_cena"] == autopiloto.relatorio()["final_rota"]
        assert eval registros_contagem() == (8, 8)
        assert eval autopiloto.relatorio()["erros"] == []
        assert eval autopiloto.relatorio()["imagens_ausentes"] == []
        assert eval autopiloto.relatorio()["imagens_nao_encontradas"] == []
        assert eval autopiloto.relatorio()["audios_ausentes"] == []

    testcase save_na_bancada_pelo_roteiro:
        $ config.label_callbacks.append(rw_parar_na_bancada_trocado)
        $ autopiloto.ligar("startup", "primeira", mapa="pular")
        run Start()
        pause until eval not autopiloto.ap.ativo timeout 600
        pause until screen "st_gastos_tela"
        assert eval chosen_job == "startup" and "_st_16_codificacao" in renpy.get_return_stack()
        assert eval "scene_1_quarto" in autopiloto.ap.labels and "st_16_codificacao" in autopiloto.ap.labels
        assert eval item_notebook and item_celular
        click id "st_gastos_patch_confirmar"
        assert screen "st_gastos_tela"
        click id "st_gastos_excluir_AL-18"
        assert screen "st_gastos_tela"
        assert eval st_oficina_gastos["pendente"] == "AL-18" and st_gastos_total() == 10000
        run FileSave("rw_trocado_percurso", page="rwqa", confirm=False)
        pause 0.3
        click id "st_gastos_cancelar"
        assert eval st_oficina_gastos["pendente"] is None
        run FileLoad("rw_trocado_percurso", page="rwqa", confirm=False)
        pause until screen "st_gastos_tela"
        assert eval st_oficina_gastos["pendente"] == "AL-18" and st_gastos_total() == 10000
        assert eval "_st_16_codificacao" in renpy.get_return_stack()
        click id "st_gastos_confirmar"
        assert screen "st_gastos_tela"
        assert eval st_gastos_total() == 8000 and st_oficina_gastos["linhas"][-1]["id"] == "TR-09"
        click id "st_gastos_guardar"
        pause until screen "say"
        assert not screen "st_gastos_tela"
        assert eval "_st_16_codificacao" in renpy.get_return_stack()

    # Exige cópia serializada do baseline no slot rwqa/original_before.
    # É opt-in para não depender de um arquivo temporário no global comum.
    testcase save_original_defaults_e_continuidade:
        enabled False
        $ notebook_mensagens_lidas = {"st_msg_beta"}
        $ interior_inspecoes = {"trocado_roteiro"}
        $ sa_cadastro_aberta = True
        $ st_gastos_iniciar()
        $ co_farol_iniciar()
        $ garrafinha_cheia = False
        $ caneta_emprestada_para = "st_mentora"
        $ caneta_gestos = {"st_mentora"}
        run FileLoad("original_before", page="rwqa", confirm=False)
        # No comando test, rw_ab_partida substitui a abertura antes do despertador.
        pause until "Partida de teste."
        assert eval "_scene_1_quarto" in renpy.get_return_stack()
        assert eval player_name == "" and chosen_job in (None, "")
        assert eval not item_notebook and not item_celular
        assert eval notebook_mensagens_lidas == set() and interior_inspecoes == set()
        assert eval not sa_cadastro_aberta and sa_cadastro_resultados == {}
        assert eval st_oficina_gastos == {} and not co_farol_iniciado and co_farol_registros == {}
        assert eval garrafinha_cheia and not caneta_emprestada_para and caneta_gestos == set()
        $ config.label_callbacks.append(rw_parar_na_chegada_startup)
        $ autopiloto.ligar("startup", "primeira", mapa="pular")
        pause until eval not autopiloto.ap.ativo timeout 60
        assert eval chosen_job == "startup" and "_st_01_chegada" in renpy.get_return_stack()
        assert eval st_oficina_gastos == {} and not co_farol_iniciado and not sa_cadastro_aberta
