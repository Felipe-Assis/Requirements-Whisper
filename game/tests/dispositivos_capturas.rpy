# Opt-in. Capturas de portal, currículo, guia e dispositivos (E3/E4) no motor,
# em texto normal e maior. Saída fora do repositório (RW_INSPECAO_DIR).
#   $env:RW_INSPECAO_DIR = "X:/dev-tmp/Requirements-Whisper/<pasta>"
label rw_notebook_mesa_captura:
    scene black
    if time_period() == "noite":
        scene bg quarto_noite
    else:
        scene bg quarto_manha
    show item notebook_aberto as notebook at notebook_na_mesa
    "Notebook sobre a mesa."
    return

label rw_notebook_outro_cenario_captura:
    $ renpy.scene()
    $ renpy.show(rw_cenario)
    show item notebook_aberto as notebook at notebook_na_mesa
    "Notebook em outro cenário."
    return

testsuite dispositivos_capturas:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            renpy._rw_disp_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            ts._test.timeout = 60
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ player_name = "Ana"
        $ player_gender = "Feminino"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_disp_prefs
            del renpy._rw_disp_prefs

    testcase abertura:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_curriculo_teste")
        pause until screen "curriculo_inicial"
        pause 0.3
        screenshot rw_insp.cap("curriculo_vazio", maior)
        type "Ana Beatriz"
        click id "curriculo_genero_Feminino"
        pause 0.2
        screenshot rw_insp.cap("curriculo_preenchido", maior)
        run Jump("rw_portal_teste")
        pause until screen "portal_vagas"
        pause 0.3
        screenshot rw_insp.cap("portal_lista", maior)
        click id "portal_detalhes_saude"
        pause 0.3
        screenshot rw_insp.cap("portal_detalhe_saude", maior)
        click id "portal_detalhe_voltar"
        click id "portal_detalhes_startup"
        pause 0.3
        screenshot rw_insp.cap("portal_detalhe_startup", maior)
        click id "portal_detalhe_voltar"
        click id "portal_detalhes_corporativo"
        pause 0.3
        screenshot rw_insp.cap("portal_detalhe_corporativo", maior)
        click id "portal_candidatar"
        pause 0.3
        screenshot rw_insp.cap("portal_confirmacao", maior)
        click id "portal_confirm_voltar"
        click id "portal_comparar"
        pause 0.3
        screenshot rw_insp.cap("portal_comparar", maior)

    testcase guia:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ add_to_inventory("mochila")
        $ add_to_inventory("notebook")
        $ add_to_inventory("celular")
        $ add_to_inventory("caneta")
        $ add_to_inventory("bloco_de_notas")
        $ renpy.show_screen("inventory_button")
        run Jump("rw_tutorial_teste")
        pause until screen "tutorial_passo"
        pause 0.4
        screenshot rw_insp.cap("guia_1_mochila", maior)
        click id "tutorial_proximo"
        pause 0.4
        screenshot rw_insp.cap("guia_2_kit", maior)
        click id "tutorial_proximo"
        pause 0.4
        screenshot rw_insp.cap("guia_3_celular", maior)
        click id "tutorial_proximo"
        pause 0.4
        screenshot rw_insp.cap("guia_4_disponibilidade", maior)
        click id "tutorial_proximo"
        pause 0.4
        screenshot rw_insp.cap("guia_5_notebook", maior)
        click id "tutorial_proximo"
        pause 0.4
        screenshot rw_insp.cap("guia_6_retorno", maior)

    testcase notebook_na_mesa:
        parameter hora = [8, 20]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ set_time(hora, 0)
        run Jump("rw_notebook_mesa_captura")
        pause until "Notebook sobre a mesa."
        pause 0.4
        screenshot rw_insp.cap("notebook_mesa_" + str(hora), maior)

    testcase celular:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "saude"
        $ contato_developer_requirements = True
        $ disponivel_developer_requirements = True
        $ contato_doutora_1 = True
        $ disponivel_doutora_1 = False
        $ amigo_selecionado = "developer_requirements"
        run Jump("chat_amigo")
        advance until screen "chat_with_backend"
        pause 0.4
        screenshot rw_insp.cap("celular_vazio", maior)
        click id "chat_assunto_apresentacao"
        pause until eval not chat_roteiro_pendente(chat_contato_ativo)
        pause 0.4
        screenshot rw_insp.cap("celular_conversa", maior)
        python:
            for _n in range(6):
                chat_history.append(("user", "Mensagem de teste número %d para conferir a rolagem do histórico longo." % _n))
                chat_history.append(("assistant", "Resposta de teste número %d, com texto suficiente para quebrar a linha dentro do balão do aparelho." % _n))
        $ renpy.restart_interaction()
        pause 0.4
        screenshot rw_insp.cap("celular_historico_longo", maior)
        click id "chat_fechar"
        advance until "Você fecha o app de conversas."

    testcase notebook:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        $ contato_st_mentora = True
        $ registrar("st_reg_mvp")
        $ registrar("st_reg_metricas")
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        pause 0.4
        screenshot rw_insp.cap("notebook_registros", maior)
        click id "notebook_aba_documentos"
        pause 0.3
        screenshot rw_insp.cap("notebook_documentos", maior)
        click id "notebook_aba_mensagens"
        pause 0.3
        screenshot rw_insp.cap("notebook_mensagens", maior)
        click id "notebook_aba_conquistas"
        pause 0.3
        screenshot rw_insp.cap("notebook_conquistas", maior)

    testcase mochila_hover:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ add_to_inventory("mochila")
        $ renpy.show_screen("inventory_button")
        pause 0.5
        move pos (56, 50)
        pause 0.4
        screenshot rw_insp.cap("mochila_hover_vazia", maior)
        $ add_to_inventory("notebook")
        $ add_to_inventory("celular")
        move pos (900, 600)
        pause 0.2
        move pos (56, 50)
        pause 0.4
        screenshot rw_insp.cap("mochila_hover_parcial", maior)
        $ add_to_inventory("bloco_de_notas")
        $ add_to_inventory("caneta")
        $ add_to_inventory("garrafinha")
        move pos (900, 600)
        pause 0.2
        move pos (56, 50)
        pause 0.4
        screenshot rw_insp.cap("mochila_hover_completa", maior)
        run ShowMenu("inventory_screen")
        pause until screen "inventory_screen"
        pause 0.4
        screenshot rw_insp.cap("mochila_aberta", maior)
        keysym "K_ESCAPE"

    testcase caneta_devolvida:
        $ add_to_inventory("mochila")
        $ renpy.show_screen("inventory_button")
        $ item_caneta = False
        $ caneta_emprestada_para = "developer_requirements"
        $ caneta_gestos = set()
        pause 3.0
        $ devolver_caneta("developer_requirements")
        pause 0.9
        screenshot rw_insp.cap("caneta_devolvida_voo")
        pause 1.2
        screenshot rw_insp.cap("caneta_devolvida_aviso")

    testcase convite:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        run Jump("rw_convite_teste")
        pause until screen "convite_resposta"
        pause 0.4
        screenshot rw_insp.cap("convite_resposta", maior)

    testcase notebook_leitura:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        $ contato_st_mentora = True
        $ contato_st_qualidade = True
        $ registrar("st_reg_mvp")
        $ st_gastos_iniciar()
        $ st_gastos_ensaiar()
        $ escritas["st_escrita_valor"] = {"req": " ".join("Parágrafo %d do requisito, escrito para ocupar espaço e exigir rolagem da leitura." % n for n in range(1, 60)), "crit": "Critério de aceitação curto.", "checks": 0, "status": "confirmado"}
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_mensagens"
        click id "notebook_mensagem_st_msg_beta"
        pause 0.4
        screenshot rw_insp.cap("notebook_leitura_mensagem", maior)
        click id "notebook_aba_documentos"
        pause 0.3
        screenshot rw_insp.cap("notebook_documentos_lista", maior)
        $ renpy.get_screen("notebook_registros").scope["documento_id"] = "st_doc_rascunho"
        $ renpy.restart_interaction()
        pause 0.4
        screenshot rw_insp.cap("notebook_leitura_documento", maior)
        $ renpy.get_screen("notebook_registros").scope["rolagem"].change(500)
        pause 0.4
        screenshot rw_insp.cap("notebook_leitura_rolada", maior)

    testcase celular_emote:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        $ contato_st_mentora = True
        $ disponivel_st_mentora = True
        $ amigo_selecionado = "st_mentora"
        run Jump("chat_amigo")
        advance until screen "chat_with_backend"
        click id "chat_assunto_apresentacao"
        pause until eval not chat_roteiro_pendente(chat_contato_ativo)
        pause 0.5
        screenshot rw_insp.cap("celular_emote", maior)

    testcase notebook_em_outros_cenarios:
        parameter cenario = ["escritorio_interior_tarde_ocupado", "cozinha_noite"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ set_time(15 if cenario.startswith("escritorio") else 20, 0)
        $ rw_cenario = "bg " + cenario
        run Jump("rw_notebook_outro_cenario_captura")
        pause until "Notebook em outro cenário."
        pause 0.4
        screenshot rw_insp.cap("notebook_" + cenario, maior)

    testcase sonia_oferta:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ contato_saude_npc_recepcao = False
        run Jump("rw_sonia_cena")
        advance until screen "choice"
        pause 0.5
        screenshot rw_insp.cap("sonia_oferta_presente", maior)
