# Recebimento, leitura e retorno de anexos dentro do notebook original.
label rw_teste_correspondencia_save:
    $ chosen_job = "startup"
    $ item_notebook = True
    $ contato_st_mentora = True
    $ registros.add("st_reg_mvp")
    show screen inventory_button
    "A orientação da equipe chegou ao notebook."
    "Leitura registrada para o teste de save."
    return

testsuite correspondencia:
    before testcase:
        python hide:
            renpy._rw_correspondencia_texto = persistent.texto_maior
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"

    after testcase:
        python hide:
            persistent.texto_maior = renpy._rw_correspondencia_texto
            del renpy._rw_correspondencia_texto

    testcase exige_contato_e_marco:
        assert eval notebook_documentos() == [] and notebook_mensagens() == []
        $ contato_st_mentora = True
        assert eval notebook_mensagens() == []
        $ registros.add("st_reg_mvp")
        assert eval [m["id"] for m in notebook_mensagens()] == ["st_msg_beta"]
        assert eval [d["id"] for d in notebook_documentos()] == ["st_doc_beta", "startup_doc_entrega"]
        assert eval notebook_documento("startup_doc_entrega")["estado"] == projeto_status_texto("nao_avaliado")
        assert eval notebook_mensagens("corporativo") == []

    testcase ler_so_recebida_sem_recompensa:
        $ contato_st_mentora = True
        $ registros.add("st_reg_mvp")
        $ notebook_antes = (dict(aprendizagem), set(registros), amizade_st_mentora, energia_semana)
        assert eval not notebook_ler_mensagem("co_msg_acesso")
        assert eval notebook_ler_mensagem("st_msg_beta")
        assert eval notebook_ler_mensagem("st_msg_beta")
        assert eval notebook_mensagens_lidas == {"st_msg_beta"}
        assert eval notebook_antes == (dict(aprendizagem), set(registros), amizade_st_mentora, energia_semana)

    testcase agenda_mensagem_e_documento_leem_o_mesmo_acordo:
        $ agenda_preparar_semana(3)
        $ agenda_reservar(3, "quinta", "aula")
        $ agenda_confirmar(3)
        $ agenda_liberar(3, "quinta")
        $ notebook_agenda_doc = notebook_documento("agenda_startup_3")
        $ notebook_agenda_msgs = [m for m in notebook_mensagens() if m.get("anexo_id") == "agenda_startup_3"]
        assert eval len(notebook_agenda_msgs) == 1
        assert eval notebook_agenda_doc["corpo"] in notebook_agenda_msgs[0]["corpo"]
        assert eval agenda_pendente(3) and agenda_estado(3)["acordo"] == {"quinta": "aula"}
        $ chosen_job = "corporativo"
        assert eval notebook_documento("agenda_startup_3") is None
        assert eval not any(m.get("anexo_id") == "agenda_startup_3" for m in notebook_mensagens())

    testcase save_antigo_nao_inventa_oficina:
        $ contato_st_mentora = True
        $ registros.update(rec["id"] for rec in route_records())
        assert eval [m["id"] for m in notebook_mensagens()] == ["st_msg_beta"]
        assert eval all("ensaio" not in d["id"] for d in notebook_documentos())

    testcase rascunho_literal:
        $ escritas["st_escrita_valor"] = {"req": escapar_texto("{b}[x] ação\nsegunda linha"), "crit": escapar_texto("{i}[y]"), "status": "pendente"}
        assert eval "{{b}[[x] ação\nsegunda linha" in notebook_documento("st_doc_rascunho")["corpo"]
        assert eval "{{i}[[y]" in notebook_documento("st_doc_rascunho")["corpo"]
        assert eval notebook_documento("co_doc_rascunho") is None

    testcase anexo_volta_para_mensagem:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ contato_st_mentora = True
        $ registros.add("st_reg_mvp")
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_mensagens"
        click id "notebook_mensagem_st_msg_beta"
        assert eval "st_msg_beta" in notebook_mensagens_lidas
        scroll amount 3 pos (1400, 500)
        click id "notebook_anexo"
        assert eval renpy.get_screen("notebook_registros").scope["documento_id"] == "st_doc_beta"
        assert eval renpy.get_widget("notebook_registros", "notebook_documento_corpo") is not None
        click id "notebook_documento_voltar"
        assert eval renpy.get_widget("notebook_registros", "notebook_mensagem_corpo") is not None
        keysym "K_ESCAPE"
        assert not screen "notebook_registros"
        assert screen "say"

    testcase documento_volta_para_lista:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ contato_co_mentora = True
        $ registros.add("co_reg_manutencao")
        $ chosen_job = "corporativo"
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        scroll amount 3 pos (1400, 500)
        click id "notebook_documento_co_doc_acesso"
        assert eval renpy.get_screen("notebook_registros").scope["documento_id"] == "co_doc_acesso"
        assert eval renpy.get_widget("notebook_registros", "notebook_documento_corpo") is not None
        click id "notebook_documento_voltar"
        assert eval renpy.get_widget("notebook_registros", "notebook_documento_co_doc_acesso") is not None
        keysym "K_n"
        assert not screen "notebook_registros"

    testcase leitura_sobrevive_ao_save:
        run Jump("rw_teste_correspondencia_save")
        advance until "A orientação da equipe chegou ao notebook."
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_mensagens"
        click id "notebook_mensagem_st_msg_beta"
        click id "notebook_fechar"
        advance until "Leitura registrada para o teste de save."
        run FileSave("rw_correspondencia", confirm=False)
        pause 0.3
        $ notebook_mensagens_lidas.clear()
        run FileLoad("rw_correspondencia", confirm=False)
        pause until eval notebook_mensagens_lidas == {"st_msg_beta"}
        assert eval notebook_mensagens_lidas == {"st_msg_beta"}
        $ chosen_job = "corporativo"
        assert eval notebook_mensagens() == []

    testcase leitura_salva_no_mesmo_statement:
        run Jump("rw_teste_correspondencia_save")
        advance until "Leitura registrada para o teste de save."
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_mensagens"
        click id "notebook_mensagem_st_msg_beta"
        assert eval notebook_mensagens_lidas == {"st_msg_beta"}
        assert eval renpy.get_widget("notebook_registros", "notebook_mensagem_corpo") is not None
        run FileSave("notebook_mesmo_statement", page="rwqa", confirm=False)
        pause 0.3
        $ notebook_mensagens_lidas.clear()
        assert eval notebook_mensagens_lidas == set()
        run FileLoad("notebook_mesmo_statement", page="rwqa", confirm=False)
        assert eval notebook_mensagens_lidas == {"st_msg_beta"}
        pause until "Leitura registrada para o teste de save."
        click "Mochila"
        pause until screen "inventory_screen"
        click id "inv_notebook"
        pause until screen "notebook_registros"
        click id "notebook_aba_mensagens"
        click id "notebook_mensagem_st_msg_beta"
        assert eval notebook_mensagens_lidas == {"st_msg_beta"}
        assert eval renpy.get_widget("notebook_registros", "notebook_mensagem_corpo") is not None
        click id "notebook_fechar"
        assert not screen "notebook_registros"
        pause until "Leitura registrada para o teste de save."
        assert screen "say"

    testcase oficinas_so_com_estado_real_e_rota:
        $ contato_st_qualidade = True
        $ st_gastos_iniciar()
        assert eval notebook_documento("st_doc_oficina_gastos") is not None
        assert eval notebook_mensagens() == []
        $ st_gastos_ensaiar()
        assert eval any(m["anexo_id"] == "st_doc_oficina_gastos" for m in notebook_mensagens())
        $ chosen_job = "saude"
        assert eval notebook_documento("st_doc_oficina_gastos") is None
        assert eval notebook_documento("sa_doc_oficina_cadastro") is None
        $ sa_cadastro_aberta = True
        assert eval notebook_documento("sa_doc_oficina_cadastro")["estado"] == "Pendente"
        assert eval notebook_mensagens() == []
        $ contato_developer_test = True
        $ sa_cadastro_ensaiar("duplicata")
        assert eval any(m["anexo_id"] == "sa_doc_oficina_cadastro" for m in notebook_mensagens())
        $ chosen_job = "corporativo"
        assert eval notebook_documento("co_doc_oficina_farol") is None
        $ co_farol_iniciar()
        assert eval notebook_documento("co_doc_oficina_farol") is not None
        assert eval notebook_mensagens() == []
        $ contato_co_qualidade = True
        $ co_farol_ensaiar("vazio")
        assert eval any(m["anexo_id"] == "co_doc_oficina_farol" for m in notebook_mensagens())

    testcase evidencia_nova_nao_nasce_lida:
        $ contato_st_qualidade = True
        $ st_gastos_iniciar()
        $ st_gastos_ensaiar()
        $ st_gastos_patch("confirmar")
        $ notebook_id_pendente = notebook_mensagens()[0]["id"]
        $ notebook_ler_mensagem(notebook_id_pendente)
        $ st_gastos_ensaiar()
        assert eval st_gastos_pronto()
        assert eval notebook_mensagens()[0]["id"] not in notebook_mensagens_lidas
        assert eval notebook_id_pendente in notebook_mensagens_lidas

    testcase mensagem_farol_nova_apos_comparar_legado:
        $ chosen_job = "corporativo"
        $ persistent.texto_maior = False
        $ contato_co_qualidade = True
        $ co_farol_iniciar()
        $ co_farol_escolher_patch("atomico")
        python:
            for caso, titulo in CO_FAROL_CASOS:
                co_farol_ensaiar(caso)
        assert eval not co_farol_testes_prontos()
        $ notebook_id_sem_legado = notebook_mensagens()[0]["id"]
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_mensagens"
        click id ("notebook_mensagem_" + notebook_id_sem_legado)
        assert eval notebook_id_sem_legado in notebook_mensagens_lidas
        click id "notebook_anexo"
        click id "notebook_revisitar_bancada"
        pause until screen "co_oficina_farol"
        click id "co_farol_legado"
        assert screen "co_oficina_farol"
        assert eval co_farol_testes_prontos()
        keysym "K_ESCAPE"
        assert screen "notebook_registros"
        assert eval notebook_mensagens()[0]["id"] != notebook_id_sem_legado
        assert eval notebook_mensagens()[0]["id"] not in notebook_mensagens_lidas
        assert eval notebook_id_sem_legado in notebook_mensagens_lidas
        keysym "K_n"
        assert not screen "notebook_registros"

    testcase farol_escapa_motivo_sem_reproduzir_dados_clinicos:
        $ chosen_job = "corporativo"
        $ co_farol_iniciar()
        $ co_farol_escolher_patch("atomico")
        $ co_farol_preparar_reabertura()
        $ co_farol_operar("reabrir", "48213", "solicitante", "Campo", "Edson", "{b}[x] ação")
        assert eval "{{b}[[x] ação" in notebook_documento("co_doc_oficina_farol")["corpo"]
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        click id "notebook_documento_co_doc_oficina_farol"
        assert eval "ação" in renpy.get_widget("notebook_registros", "notebook_documento_corpo").text[0]
        keysym "K_n"
        assert not screen "notebook_registros"
        $ chosen_job = "saude"
        $ sa_cadastro_aberta = True
        $ sa_cadastro_ensaiar("valido")
        assert eval "Pessoa Gama" not in notebook_documento("sa_doc_oficina_cadastro")["corpo"]

    testcase folha_com_texto_maior_e_tags_literais:
        $ persistent.texto_maior = True
        $ escritas["st_escrita_valor"] = {"req": escapar_texto("{b}[x] ação\nsegunda linha"), "crit": escapar_texto("{i}[y]"), "status": "pendente"}
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        click id "notebook_documento_st_doc_rascunho"
        assert eval renpy.get_widget("notebook_registros", "notebook_documento_corpo").style.size == 34
        assert eval "{{b}[x] ação" in renpy.get_widget("notebook_registros", "notebook_documento_corpo").text[0]
        keysym "K_PAGEDOWN"
        keysym "K_n"
        assert not screen "notebook_registros"

    testcase revisitar_bancada_preserva_documento_e_estado:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        python:
            if rota == "saude":
                sa_cadastro_aberta = True
                sa_cadastro_ensaiar("duplicata")
                notebook_doc_teste = "sa_doc_oficina_cadastro"
                notebook_tela_teste = "sa_oficina_cadastro_tela"
                notebook_estado_teste = repr(sa_cadastro_resultados)
            elif rota == "startup":
                st_gastos_iniciar()
                st_gastos_ensaiar()
                notebook_doc_teste = "st_doc_oficina_gastos"
                notebook_tela_teste = "st_gastos_tela"
                notebook_estado_teste = repr(st_oficina_gastos)
            else:
                co_farol_iniciar()
                co_farol_ensaiar("vazio")
                notebook_doc_teste = "co_doc_oficina_farol"
                notebook_tela_teste = "co_oficina_farol"
                notebook_estado_teste = repr(co_farol_testes)
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        click id ("notebook_documento_" + notebook_doc_teste)
        click id "notebook_revisitar_bancada"
        pause until screen notebook_tela_teste
        keysym "K_ESCAPE"
        assert not screen notebook_tela_teste
        assert screen "notebook_registros"
        assert eval renpy.get_widget("notebook_registros", "notebook_documento_corpo") is not None
        assert eval notebook_estado_teste == repr(sa_cadastro_resultados if rota == "saude" else (st_oficina_gastos if rota == "startup" else co_farol_testes))
        keysym "K_n"
        assert not screen "notebook_registros"
        assert screen "say"

    testcase perfis_abertos_sem_casos_podem_ser_revisitados:
        $ chosen_job = "corporativo"
        run Jump("co_oficina_perfis")
        advance until screen "co_oficina_farol"
        assert eval co_farol_testes == {} and co_farol_auditoria == []
        keysym "K_ESCAPE"
        pause until screen "say"
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        click id "notebook_documento_co_doc_oficina_farol"
        click id "notebook_revisitar_perfis"
        pause until screen "co_oficina_farol"
        assert eval renpy.get_widget("co_oficina_farol", "co_farol_caso_atendente_trilha") is not None
        assert eval co_farol_testes == {} and co_farol_auditoria == []
        keysym "K_ESCAPE"
        assert not screen "co_oficina_farol"
        assert screen "notebook_registros"
        keysym "K_n"
        assert not screen "notebook_registros"
