label rw_teste_evo_apps:
    $ amizade_st_mentora = 3
    $ rw_apps_repor()
    $ rw_app_apresentar("chegada_startup", "startup", 1)
    "Antes de apps."
    $ rw_app_apresentar("combinar_copa", "startup", 3)
    $ rw_app_mover("copa", "guardados", "startup", 3)
    $ rw_app_papel("cerejas", {"cerejas"})
    "Depois de apps."
    return

testsuite evo_apps:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    testcase salvar_carregar_voltar:
        run Jump("rw_teste_evo_apps")
        pause until "Antes de apps."
        advance until "Depois de apps."
        assert eval rw_apps_lugares("startup", 3)["copa"] == "guardados" and rw_papel_parede == "cerejas"
        run FileSave("evo_apps", confirm=False)
        run Rollback()
        pause until "Antes de apps."
        assert eval "copa" not in rw_apps_lugares("startup", 3) and rw_papel_parede is None
        assert eval amizade_st_mentora == 3
        run FileLoad("evo_apps", confirm=False)
        pause until "Depois de apps."
        assert eval rw_apps_lugares("startup", 3)["copa"] == "guardados" and rw_papel_parede == "cerejas"
        assert eval amizade_st_mentora == 3
        run FileDelete("evo_apps", confirm=False)
        assert eval rw_app_abrir("copa", "celular", "startup", 3) == "ler"
        assert eval not rw_apps_avisos("startup", 3)["guardados"]
        run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        assert eval rw_papel_parede is None and "copa" not in rw_apps_lugares("saude", 3)
        $ rw_app_apresentar("combinar_copa", "saude", 4)
        assert eval rw_apps_lugares("saude", 4)["copa"] == "guardados"
        $ rw_apps_repor()

    testcase aparelho_e_evento:
        python:
            assert "vagas" in rw_apps_lugares(None, 1)
            assert not rw_app_papel("cerejas", set()) and rw_papel_parede is None
            assert "granago" not in rw_apps_lugares("startup", 1)
            assert not rw_app_apresentar("wiki_central", "saude", 2)
            assert not rw_app_apresentar("wiki_central", "corporativo", 1)
            assert rw_app_apresentar("chegada_corporativo", "corporativo", 1)
            assert rw_app_apresentar("wiki_central", "corporativo", 2)
            assert not rw_app_apresentar("wiki_central", "corporativo", 3)
            assert "wiki" not in rw_apps_lugares("corporativo", 1)
            assert rw_app_apresentar("conta_sopa", "corporativo", 5)
            assert not rw_app_abrir("contas", "celular", "corporativo", 4)
            assert "copa" not in rw_apps_lugares("corporativo", 8)
            assert rw_app_apresentar("primeiro_favor", "corporativo", 2)
            assert rw_app_apresentar("portal_aluno", "corporativo", 7)
            assert rw_app_apresentar("primeiro_jogo", "corporativo", 3)
            celular = rw_apps("celular", "corporativo", 8)
            notebook = rw_apps("notebook", "corporativo", 8)
            assert celular["wiki"] == "ler" and celular["contas"] == "lancar"
            assert {"portal", "joguinhos", "tocador", "vagas"} <= set(celular)
            assert "sgc" not in celular and "sgc" in notebook
            assert notebook["wiki"] == "editar" and notebook["contas"] == "formula"
            assert "ligacoes" in celular and "contatos" not in celular and "mapa" not in notebook
            assert rw_app_apresentar("chegada_saude", "saude", 1)
            assert rw_apps("celular", "saude", 1)["byebyefumo"] == "pagina"
            assert rw_apps("celular", "saude", 6)["byebyefumo"] == "ler"

    testcase lugares_e_novidades:
        python:
            rw_apps_repor()
            rw_app_apresentar("chegada_startup", "startup", 1)
            rw_app_apresentar("combinar_copa", "startup", 3)
            rw_app_apresentar("pagina_joice", "startup", 3)
            assert rw_app_mover("granago", "g15", "startup", 3)
            assert rw_app_mover("copa", "b0", "startup", 3)
            assert rw_app_mover("contatos", "guardados", "startup", 3)
            assert rw_app_mover("joice", "guardados", "startup", 3)
            assert rw_apps_avisos("startup", 3)["guardados"] == 1
            assert rw_app_abrir("joice", "celular", "startup", 3)
            assert rw_app_avisar("joice", "cor", "startup", 5)
            assert rw_apps_avisos("startup", 5)["guardados"] == 1
            assert rw_app_abrir("joice", "celular", "startup", 5)
            assert not rw_app_avisar("joice", "cor", "startup", 5)
            assert not rw_apps_avisos("startup", 5)["guardados"]
            store.rw_apps_eventos = {}
            rw_app_apresentar("chegada_corporativo", "corporativo", 1)
            lugares = rw_apps_lugares("corporativo", 1)
            assert lugares["compasso"] == "g15" and lugares["ligacoes"] == "guardados"
            rw_app_apresentar("combinar_copa", "corporativo", 3)
            assert rw_apps_lugares("corporativo", 3)["copa"] == "b0"
            store.rw_apps_eventos = {}
            assert rw_app_mover("mapa", "b0", "saude", 1)
            rw_app_apresentar("combinar_copa", "saude", 3)
            lugares = rw_apps_lugares("saude", 3)
            assert lugares["mapa"] == "b0" and lugares["copa"].startswith("g")
            antigo = rw_apps_repor()
            assert rw_apps_lugares("saude", 3)["papo"] == "b0"
            rw_apps_repor(antigo)
            assert rw_apps_lugares("saude", 3) == lugares
            rw_apps_repor()

    testcase disputa_por_vaga_de_app_ausente:
        python:
            rw_apps_repor()
            rw_app_apresentar("portal_aluno", "saude", 4)
            assert rw_app_mover("portal", "g9", "saude", 4)
            for destino in ("g9", "g3"):
                store.rw_apps_eventos = {}
                rw_app_apresentar("combinar_copa", "saude", 3)
                assert rw_app_mover("copa", destino, "saude", 3)
                store.rw_apps_eventos = {}
                rw_app_apresentar("portal_aluno", "saude", 4)
                rw_app_apresentar("combinar_copa", "saude", 4)
                lugares = rw_apps_lugares("saude", 4)
                assert lugares["copa"] == destino and lugares["portal"] != destino
                assert "portal" not in persistent.rw_apps_lugares
            rw_apps_repor()

    testcase tocador_fica_no_lugar_quando_portal_volta:
        python:
            rw_apps_repor()
            rw_app_apresentar("chegada_startup", "startup", 1)
            rw_app_apresentar("portal_aluno", "startup", 4)
            assert rw_app_mover("mapa", "g8", "startup", 4)
            assert persistent.rw_apps_lugares["portal"] == "g4"
            store.rw_apps_eventos = {}
            rw_app_apresentar("chegada_startup", "startup", 1)
            rw_app_apresentar("primeiro_favor", "startup", 2)
            antes = rw_apps_lugares("startup", 2)
            rw_app_apresentar("portal_aluno", "startup", 4)
            depois = rw_apps_lugares("startup", 4)
            assert antes["tocador"] == depois["tocador"] == "g5"
            assert depois["portal"] == "g4" and depois["mapa"] == "g8"
            assert _rw_app_vaga({"mapa": "g0"}, RW_APPS_GRADE) == "g1"
            rw_apps_repor()

    testcase copia_so_quando_rafa_entrega:
        python:
            rw_app_apresentar("chegada_startup", "startup", 1)
            assert rw_apps("celular", "startup", 6)["granago"] == "beta"
            assert not rw_app_apresentar("copia_rafa", "startup", 5)
            assert rw_app_apresentar("copia_rafa", "startup", 6)
            assert rw_apps("celular", "startup", 5)["granago"] == "beta"
            assert rw_apps("celular", "startup", 6)["granago"] == "teste"
            st_enviar_revisao()
            st_liberar_granago()
            assert rw_apps("celular", "startup", 8)["granago"] == "publicado"

    testcase aviso_com_id_errado:
        python:
            anterior = config.developer
            try:
                config.developer = True
                for app in ("contatos", "inexistente"):
                    try:
                        rw_app_avisar(app, "chamada", "corporativo", 1)
                    except ValueError as erro:
                        assert app in str(erro) and "corporativo" in str(erro)
                    else:
                        assert False, app
                assert not rw_app_avisar("wiki", "chamada", "corporativo", 1)
                assert rw_app_avisar("ligacoes", "chamada", "corporativo", 1)
            finally:
                config.developer = anterior
