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
        # Mexer em outro gasto não conta. Na A, a lista já mudou, e cancelar o almoço certo depois também não prova nada.
        click id "app_excluir_LI-04"
        click id "app_cancelar"
        assert eval "Não foi isso que a Bia fez" in rw_startup.texto("st_plantao_repetir", "st_plantao_titulo")
        if eval versao == "A":
            click id "app_excluir_AL-18"
            click id "app_cancelar"
            assert eval not st_plantao_uso.get("viu") and not rw_startup.da_para_tocar("st_plantao_repetir", "st_plantao_decidir")
        click id "st_plantao_repor"
        click id "app_excluir_AL-18"
        click id "app_cancelar"
        assert eval sum(l["valor"] for l in st_plantao_uso["linhas"]) == (8000 if versao == "A" else 10000)
        assert eval "Você viu o problema" in rw_startup.texto("st_plantao_repetir", "st_plantao_titulo")
        # A prova fica na tela até repor.
        click id "app_excluir_TR-09"
        assert eval not st_plantao_uso["pendente"] and sum(l["valor"] for l in st_plantao_uso["linhas"]) == (8000 if versao == "A" else 10000)
        click id "st_plantao_decidir"
        advance until screen "choice"
        click expression ({"desligar": "Desligar o botão Excluir hoje e avisar a Bia.", "corrigir": "Corrigir hoje e repetir os mesmos testes.", "esperar": "Esperar mais relatos antes de mexer."}[decisao])
        assert eval st_granago_percentual == (0 if decisao == "desligar" else 10)
        advance until screen "st_plantao_bia"
        python:
            vista = st_plantao_vista(True)
            ids = [l["id"] for l in vista["uso"]["linhas"]]
            # O almoço que ela perdeu não volta com a decisão.
            assert ids == (["AL-17", "LI-04", "TR-09"] if versao == "A" else ["AL-17", "AL-18", "LI-04", "TR-09"]), ids
            if decisao == "desligar":
                assert not vista["fase"]["acoes"]
            else:
                uso = deepcopy(vista["uso"])
                app_st_operar(uso, vista["fase"], "abrir", "AL-17")
                app_st_operar(uso, vista["fase"], "cancelar")
                assert len(uso["linhas"]) == len(ids) - (versao == "A" and decisao == "esperar")
        click id "st_plantao_devolver"
        advance until "fim do plantão"
        # Só a correção cresce, e só depois de a Lorena repetir os passos.
        run Jump("rw_startup_quinta")
        if eval decisao == "corrigir":
            advance until "Repeti os passos da Bia"
            assert eval st_granago_percentual == 10
            advance until "vai pra todo mundo"
        advance until "fim da quinta"
        assert eval st_granago_percentual == {"desligar": 0, "corrigir": 100, "esperar": 10}[decisao]
        assert eval st_versao_bia() == versao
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
        run Jump("rw_startup_quinta")
        pause until "fim da quinta"
        assert eval st_granago_percentual == 0

    # O ícone abre a mesma versão que a decisão deixou no ar, também em quem já tinha o aplicativo aberto antes.
    testcase aplicativo_pelo_icone:
        parameter versao = ["A", "B"]
        parameter decisao = ["desligar", "corrigir", "esperar"]
        parameter quinta = [False, True]
        $ rw_app_apresentar("chegada_startup", "startup", 1)
        $ st_escolher_candidata(versao)
        $ st_enviar_revisao()
        $ st_liberar_granago()
        $ im_semana_atual = 8
        $ set_time(12, 0)
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        click id "celular_app_granago"
        pause until screen "app_empresa"
        # Antes da ligação, mexe na versão publicada e deixa a lista alterada.
        click id "app_excluir_LI-04"
        click id "app_cancelar"
        $ rw_antes = sorted(rw_app_uso)
        assert eval rw_antes and len(rw_app_uso[rw_antes[0]]["linhas"]) == (3 if versao == "A" else 4)
        click id "celular_voltar"
        pause until screen "celular_inicio"
        keysym "K_ESCAPE"
        pause until "Celular guardado."
        $ rw_startup_decisao = decisao
        run Jump("rw_startup_decidido")
        pause until "Decisão tomada."
        run FileSave("rw_j01_icone", confirm=False)
        run FileLoad("rw_j01_icone", confirm=False)
        pause until "Decisão tomada."
        assert eval st_plantao["decisao"] == decisao
        $ renpy.unlink_save("rw_j01_icone")
        if eval quinta and decisao == "corrigir":
            $ st_granago_percentual = 100
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        click id "celular_app_granago"
        pause until screen "app_empresa"
        python:
            v = app_vista("startup", "celular", app_st_lados)
            assert v["momento"] == 8 and v["fase"]["selo"] == "Publicado"
            assert "excluir_conta" in v["fase"]["acoes"] and "lancar" in v["fase"]["acoes"]
            botao = renpy.get_widget("app_empresa", "app_excluir_AL-18")
            assert (botao is None) == (decisao == "desligar")
            assert len(v["lados"]) == (2 if st_granago_percentual == 10 else 1)
            if decisao == "corrigir":
                assert app_st_nome(v["uso"]["linhas"][1])[0] == "Almoço das 12h41"
        if eval decisao != "desligar":
            click id "app_excluir_AL-18"
            click id "app_cancelar"
            python:
                linhas = app_vista("startup", "celular", app_st_lados)["uso"]["linhas"]
                perdeu = versao == "A" and decisao == "esperar"
                assert ("AL-18" in [l["id"] for l in linhas]) == (not perdeu), linhas
            click id "app_recomecar"

    # A Bia responde ao gasto que foi mesmo apagado.
    testcase noite_reage_ao_gasto_certo:
        $ st_escolher_candidata("B")
        $ st_enviar_revisao()
        $ st_liberar_granago()
        $ st_plantao_iniciar()
        $ st_plantao_decidir("corrigir")
        run Jump("rw_startup_noite")
        advance until screen "st_plantao_bia"
        click id "app_excluir_LI-04"
        assert eval "não é almoço" in rw_startup.texto("st_plantao_bia", "st_fala_ao_lado")
        click id "app_confirmar"
        assert eval "não era pra sair" in rw_startup.texto("st_plantao_bia", "st_fala_ao_lado")
        click id "app_desfazer"
        assert eval "Voltou" in rw_startup.texto("st_plantao_bia", "st_fala_ao_lado")
        click id "app_excluir_AL-17"
        click id "app_confirmar"
        assert eval "o primeiro" in rw_startup.texto("st_plantao_bia", "st_fala_ao_lado")
        click id "app_desfazer"
        click id "app_excluir_AL-18"
        click id "app_confirmar"
        assert eval "era o repetido" in rw_startup.texto("st_plantao_bia", "st_fala_ao_lado")

    # Os dois fatos da ficha saem da boca da Bia também para quem olha o alcance primeiro.
    testcase alcance_antes_dos_passos:
        parameter versao = ["A", "B"]
        $ st_escolher_candidata(versao)
        $ st_enviar_revisao()
        $ st_liberar_granago()
        run Jump("rw_startup_plantao")
        advance until screen "choice"
        click "Você fez certo em ligar."
        advance until screen "st_plantao_alcance"
        click id "st_alcance_repetir"
        pause until "Toquei na lixeira do segundo almoço"
        advance until screen "st_plantao_repetir"
        # Para quem ouve a tela, os dois almoços têm posição.
        assert eval app_st_posicao(st_plantao_vista()["uso"], st_plantao_vista()["uso"]["linhas"][1]) == ", 2 de 2 iguais"
        assert eval app_st_posicao(st_plantao_vista()["uso"], st_plantao_vista()["uso"]["linhas"][2]) == ""
