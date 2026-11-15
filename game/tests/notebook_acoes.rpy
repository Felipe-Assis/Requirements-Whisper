# Ações do notebook com consequência e retorno claros (E4): abrir é consulta;
# nada concede amizade, item, registro ou minutos.
init python:
    def rw_nb_estado():
        return (store.game_hour, store.game_minute, sorted(store.contacts), sorted(store.registros),
                {c: getattr(store, "amizade_" + c) for c in route_contacts_order("startup")},
                list(store.inventario), sorted(store.notebook_mensagens_lidas) if False else None)

testsuite notebook_acoes:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"
        $ contato_st_mentora = True
        $ contato_st_qualidade = True
        $ registros = set()
        $ registrar("st_reg_mvp")

    after testcase:
        run Hide("notebook_registros")

    testcase registro_liga_a_evidencia_sem_efeitos:
        $ rw_nb_antes = rw_nb_estado()
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        assert eval renpy.get_widget("notebook_registros", "notebook_evidencia_st_reg_mvp") is not None
        # Registro ainda pendente não oferece evidência.
        assert eval renpy.get_widget("notebook_registros", "notebook_evidencia_st_reg_criterio") is None
        click id "notebook_evidencia_st_reg_mvp"
        assert eval renpy.get_screen("notebook_registros").scope["aba"] == "documentos"
        assert eval renpy.get_screen("notebook_registros").scope["documento_id"] == "st_doc_beta"
        assert eval renpy.get_widget("notebook_registros", "notebook_documento_corpo") is not None
        assert eval rw_nb_estado() == rw_nb_antes

    testcase mensagem_com_anexo_oferece_a_proxima_acao:
        $ st_gastos_iniciar()
        $ st_gastos_ensaiar()
        $ rw_nb_antes = rw_nb_estado()
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_mensagens"
        click id "notebook_mensagem_st_msg_beta"
        assert eval renpy.get_widget("notebook_registros", "notebook_anexo") is not None
        # Sem ação de retorno no anexo do beta; a do ensaio de gastos aparece na mensagem dela.
        assert eval not any(renpy.get_widget("notebook_registros", "notebook_msg_notebook_revisitar_bancada") for _x in [0])
        click id "notebook_mensagem_voltar"
        $ rw_nb_msg = next(m["id"] for m in notebook_mensagens() if m["anexo_id"] == "st_doc_oficina_gastos")
        click id ("notebook_mensagem_" + rw_nb_msg)
        assert eval renpy.get_widget("notebook_registros", "notebook_msg_notebook_revisitar_bancada") is not None
        assert eval rw_nb_estado()[:6] == rw_nb_antes[:6]

    testcase documento_com_acao_avisa_o_destino:
        $ st_gastos_iniciar()
        $ rw_nb_antes = rw_nb_estado()
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        assert eval renpy.get_widget("notebook_registros", "notebook_documento_st_doc_oficina_gastos") is not None
        click id "notebook_documento_st_doc_oficina_gastos"
        assert eval renpy.get_widget("notebook_registros", "notebook_revisitar_bancada") is not None
        assert eval [a["id"] for a in notebook_documento_acoes("st_doc_oficina_gastos")] == ["notebook_revisitar_bancada"]
        assert eval notebook_documento_acoes("st_doc_beta") == []
        assert eval rw_nb_estado()[:6] == rw_nb_antes[:6]
