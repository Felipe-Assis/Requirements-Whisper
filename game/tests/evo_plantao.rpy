# J01: a corrente da semana 6 à 8. Sem bancada, A ou B; com e sem Rafa; com e sem conserto; três decisões.
testsuite evo_plantao:
    before testcase:
        $ rw_startup.limpar()
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"

    after testcase:
        $ rw_startup.limpar()

    testcase matriz:
        parameter (escolha, rafa, versao) = [(None, None, "A"), (None, "testou", "A"), (None, "conserto", "B"), ("A", None, "A"), ("A", "recusou", "A"), ("A", "testou", "A"), ("A", "conserto", "B"), ("B", None, "B"), ("B", "recusou", "B"), ("B", "testou", "B")]
        parameter decisao = ["desligar", "corrigir", "esperar"]
        python:
            if escolha:
                assert st_escolher_candidata(escolha)
            if rafa:
                assert st_resultado_rafa(rafa)
            assert st_enviar_revisao() and st_liberar_granago()
            assert st_versao_bia() == versao and st_granago_percentual == 10
        run Jump("rw_startup_plantao")
        # A fala da Bia é a do defeito que saiu.
        advance until expression ("o almoço sumiu mesmo assim" if versao == "A" else "Qual dos dois é?")
        advance until screen "choice"
        click "Me conta passo a passo. Vou repetir aqui."
        advance until screen "st_plantao_repetir"
        # Mexer em outro gasto não conta, e a tela explica.
        click id "app_excluir_LI-04"
        click id "app_cancelar"
        assert eval "Não foi isso que a Bia fez" in rw_startup.texto("st_plantao_repetir", "st_plantao_titulo")
        click id "st_plantao_repor"
        click id "app_excluir_AL-18"
        click id "app_cancelar"
        assert eval sum(l["valor"] for l in st_plantao_uso["linhas"]) == (8000 if versao == "A" else 10000)
        assert eval "Você viu o problema" in rw_startup.texto("st_plantao_repetir", "st_plantao_titulo")
        click id "st_plantao_decidir"
        advance until screen "choice"
        click expression ({"desligar": "Desligar o botão Excluir hoje e avisar a Bia.", "corrigir": "Corrigir hoje e repetir os mesmos testes.", "esperar": "Esperar mais relatos antes de mexer."}[decisao])
        assert eval st_granago_percentual == (0 if decisao == "desligar" else 10)
        advance until screen "st_plantao_bia"
        python:
            vista = st_plantao_vista(True)
            if decisao == "desligar":
                assert not vista["fase"]["acoes"]
            else:
                uso = deepcopy(vista["uso"])
                app_st_operar(uso, vista["fase"], "abrir", "AL-18")
                app_st_operar(uso, vista["fase"], "cancelar")
                some = versao == "A" and decisao == "esperar"
                assert len(uso["linhas"]) == (3 if some else 4)
                nomes = [app_st_nome(l)[0] for l in vista["uso"]["linhas"][:2]]
                assert (nomes[0] != nomes[1]) == (decisao == "corrigir")
        click id "st_plantao_devolver"
        advance until "fim do plantão"
        $ st_plantao_ampliar()
        assert eval st_granago_percentual == {"desligar": 0, "corrigir": 100, "esperar": 10}[decisao]
        assert eval ("Versão " + versao) in st_plantao_documentos()[0]["corpo"]

    testcase salvar_no_meio_e_voltar:
        $ st_escolher_candidata("A")
        $ st_enviar_revisao()
        $ st_liberar_granago()
        run Jump("rw_startup_plantao")
        advance until screen "choice"
        click "Me conta passo a passo. Vou repetir aqui."
        advance until screen "st_plantao_repetir"
        click id "app_excluir_AL-18"
        run FileSave("rw_j01", confirm=False)
        click id "app_cancelar"
        assert eval st_plantao_uso["viu"]
        run FileLoad("rw_j01", confirm=False)
        pause until screen "st_plantao_repetir"
        assert eval st_plantao_uso["pendente"] == "AL-18" and not st_plantao_uso.get("viu")
        $ renpy.unlink_save("rw_j01")
        click id "app_cancelar"
        click id "st_plantao_decidir"
        advance until screen "choice"
        click "Desligar o botão Excluir hoje e avisar a Bia."
        pause until screen "say"
        assert eval st_granago_percentual == 0
        run Rollback()
        pause until screen "choice"
        assert eval st_granago_percentual == 10 and st_plantao["decisao"] is None

    testcase sem_plantao_ninguem_comenta:
        assert eval st_plantao is None and not st_plantao_documentos()
        $ st_plantao_ampliar()
        assert eval st_granago_percentual == 0
