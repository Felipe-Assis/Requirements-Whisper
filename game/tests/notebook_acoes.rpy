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
        $ persistent.texto_maior = False
        run Hide("notebook_registros")

    testcase registro_liga_a_evidencia_sem_efeitos:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_nb_antes = rw_nb_estado()
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_registros"
        assert eval renpy.get_widget("notebook_registros", "notebook_evidencia_st_reg_mvp") is not None
        # Registro ainda pendente não oferece evidência.
        assert eval renpy.get_widget("notebook_registros", "notebook_evidencia_st_reg_criterio") is None
        click id "notebook_evidencia_st_reg_mvp"
        assert eval renpy.get_screen("notebook_registros").scope["aba"] == "documentos"
        assert eval renpy.get_screen("notebook_registros").scope["documento_id"] == "st_doc_beta"
        assert eval renpy.get_widget("notebook_registros", "notebook_documento_corpo") is not None
        assert eval rw_nb_estado() == rw_nb_antes

    testcase mensagem_com_anexo_oferece_a_proxima_acao:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ st_gastos_iniciar()
        $ st_gastos_ensaiar()
        $ rw_nb_antes = rw_nb_estado()
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_mensagens"
        click id "notebook_mensagem_st_msg_beta"
        pause 0.2
        assert eval renpy.get_widget("notebook_registros", "notebook_anexo") is not None
        # Sem ação de retorno no anexo do beta; a do ensaio de gastos aparece na mensagem dela.
        assert eval not any(renpy.get_widget("notebook_registros", "notebook_msg_notebook_revisitar_bancada") for _x in [0])
        click id "notebook_mensagem_voltar"
        pause 0.2
        $ rw_nb_msg = next(m["id"] for m in notebook_mensagens() if m["anexo_id"] == "st_doc_oficina_gastos")
        click id ("notebook_mensagem_" + rw_nb_msg)
        pause 0.2
        assert eval renpy.get_widget("notebook_registros", "notebook_msg_notebook_revisitar_bancada") is not None
        assert eval rw_nb_estado()[:6] == rw_nb_antes[:6]

    testcase documento_com_acao_avisa_o_destino:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ st_gastos_iniciar()
        $ rw_nb_antes = rw_nb_estado()
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        assert eval renpy.get_widget("notebook_registros", "notebook_documento_st_doc_oficina_gastos") is not None
        click id "notebook_documento_st_doc_oficina_gastos"
        pause 0.2
        assert eval renpy.get_widget("notebook_registros", "notebook_revisitar_bancada") is not None
        assert eval [a["id"] for a in notebook_documento_acoes("st_doc_oficina_gastos")] == ["notebook_revisitar_bancada"]
        assert eval notebook_documento_acoes("st_doc_beta") == []
        assert eval rw_nb_estado()[:6] == rw_nb_antes[:6]

    testcase ementa_abre_sem_entrar_na_aula:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_nb_antes = (rw_nb_estado(), energia_semana, im_minutos)
        $ rw_nb_curso = (dict(universidade_caderno), dict(universidade_apoios), dict(universidade_atividade))
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        click id "notebook_ementa_curso"
        pause until screen "universidade_ementa_tela"
        $ rw_nb_ementa = renpy.get_screen("universidade_ementa_tela").scope["doc"]
        assert eval rw_nb_ementa["id"] == "universidade_ementa_startup"
        assert eval "Quem é o próximo da fila?" in rw_nb_ementa["corpo"]
        assert not screen "universidade_aula"
        click id "uni_ementa_fechar"
        assert not screen "universidade_ementa_tela"
        assert screen "notebook_registros"
        assert eval renpy.get_screen("notebook_registros").scope["aba"] == "documentos"
        assert eval rw_nb_antes == (rw_nb_estado(), energia_semana, im_minutos)
        assert eval rw_nb_curso == (universidade_caderno, universidade_apoios, universidade_atividade)

# Documento ou mensagem aberta: lista e leitura rolam separadas.
init python:
    def rw_nb_texto_longo():
        return " ".join("Parágrafo %d do requisito, escrito para ocupar bastante espaço e obrigar a rolagem da leitura." % n for n in range(1, 90))

testsuite notebook_leitura:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 40
            renpy._rw_nbl_prefs = persistent.texto_maior
            persistent.texto_maior = False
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
        $ escritas["st_escrita_valor"] = {"req": rw_nb_texto_longo(), "crit": rw_nb_texto_longo(), "checks": 0, "status": "confirmado"}

    after testcase:
        run Hide("notebook_registros")
        python hide:
            persistent.texto_maior = renpy._rw_nbl_prefs
            del renpy._rw_nbl_prefs

    testcase documento_longo_rola_sem_perder_lista_nem_selecao:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_nb_antes = rw_nb_estado()
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        # O cartão do rascunho fica abaixo da dobra com texto maior: rola a lista como a pessoa faria.
        $ renpy.get_screen("notebook_registros").scope["rolagem"].change(3000)
        pause 0.2
        click id "notebook_documento_st_doc_rascunho"
        pause 0.2
        assert eval renpy.get_widget("notebook_registros", "notebook_lista_lateral") is not None
        assert eval renpy.get_screen("notebook_registros").scope["documento_id"] == "st_doc_rascunho"
        $ renpy.get_screen("notebook_registros").scope["rolagem"].change(600)
        pause 0.3
        assert eval renpy.get_screen("notebook_registros").scope["rolagem"].value > 0
        assert eval renpy.get_screen("notebook_registros").scope["rolagem_lista"].value == 0
        assert eval renpy.get_screen("notebook_registros").scope["documento_id"] == "st_doc_rascunho"
        assert eval renpy.get_widget("notebook_registros", "notebook_lateral_doc_st_doc_rascunho") is not None
        assert eval rw_nb_estado() == rw_nb_antes

    testcase mensagens_lista_ao_lado_e_troca_de_leitura:
        $ st_gastos_iniciar()
        $ st_gastos_ensaiar()
        $ rw_nb_antes = rw_nb_estado()
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_mensagens"
        click id "notebook_mensagem_st_msg_beta"
        pause 0.2
        assert eval renpy.get_widget("notebook_registros", "notebook_lista_lateral") is not None
        assert eval renpy.get_screen("notebook_registros").scope["mensagem_id"] == "st_msg_beta"
        $ rw_nb_outra = next(m["id"] for m in notebook_mensagens() if m["id"] != "st_msg_beta")
        $ renpy.get_screen("notebook_registros").scope["rolagem"].change(200)
        click id ("notebook_lateral_msg_" + rw_nb_outra)
        pause 0.2
        assert eval renpy.get_screen("notebook_registros").scope["mensagem_id"] == rw_nb_outra
        assert eval renpy.get_screen("notebook_registros").scope["rolagem"].value == 0
        assert eval renpy.get_widget("notebook_registros", "notebook_lateral_msg_st_msg_beta") is not None
        # Voltar encerra a seleção e devolve a lista inteira.
        click id "notebook_mensagem_voltar"
        pause 0.2
        assert eval renpy.get_widget("notebook_registros", "notebook_lista_lateral") is None
        assert eval renpy.get_widget("notebook_registros", "notebook_mensagem_st_msg_beta") is not None
        assert eval rw_nb_estado()[:6] == rw_nb_antes[:6]

    testcase trocar_de_aba_e_esc_nao_deixam_leitura_presa:
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        click id "notebook_documento_st_doc_beta"
        pause 0.2
        assert eval renpy.get_widget("notebook_registros", "notebook_lista_lateral") is not None
        click id "notebook_aba_registros"
        pause 0.2
        assert eval renpy.get_screen("notebook_registros").scope["documento_id"] is None
        assert eval renpy.get_widget("notebook_registros", "notebook_lista_lateral") is None
        click id "notebook_aba_documentos"
        click id "notebook_documento_st_doc_beta"
        pause 0.2
        keysym "K_ESCAPE"
        pause 0.2
        assert not screen "notebook_registros"

    testcase salvar_e_carregar_com_leitura_aberta:
        # O notebook abre num contexto de menu: o save guarda a partida, não a janela.
        # Depois de carregar, nada fica preso e a leitura em dois painéis funciona de novo.
        # O save guarda o começo da interação: avança uma fala para a preparação do teste entrar nele.
        $ renpy._rw_nb_fala = _last_say_what
        advance
        # Os testes contam como quem já viu a abertura, e ela começa com esta escolha.
        pause until screen "choice"
        click "Ir direto ao currículo"
        pause until eval _last_say_what != renpy._rw_nb_fala timeout 30
        pause until screen "say"
        $ renpy._rw_nb_antes = rw_nb_estado()
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        click id "notebook_documento_st_doc_beta"
        pause 0.2
        run FileSave("notebook-leitura-teste", confirm=False)
        keysym "K_ESCAPE"
        pause 0.2
        # A fala de antes ainda está na tela: a marca posta depois do save só some quando ele carrega.
        $ rw_nb_depois_do_save = True
        run FileLoad("notebook-leitura-teste", confirm=False)
        pause until eval not getattr(store, "rw_nb_depois_do_save", False) timeout 30
        pause until screen "say"
        assert not screen "tutorial_passo"
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        pause 0.3
        click id "notebook_aba_documentos"
        pause 0.3
        click id "notebook_documento_st_doc_beta"
        pause 0.2
        assert eval renpy.get_widget("notebook_registros", "notebook_lista_lateral") is not None
        keysym "K_ESCAPE"
        pause 0.2
        assert not screen "notebook_registros"
        assert eval rw_nb_estado() == renpy._rw_nb_antes
