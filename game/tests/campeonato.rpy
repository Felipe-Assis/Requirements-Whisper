# Testes dirigidos no SDK; fixtures de entrada não equivalem a campanha inteira.
# Usar --savedir e capturas em X:/dev-tmp/requirements-whisper/campeonato-13nov/integracao.
label rw_copa_encontro:
    call im_executar(im_semana_atual, ("acao", "copa_mesa", "favor", "copa_aterro:" + rw_copa_etapa))
    "Fim do encontro da copa."
    return

label rw_copa_snapshot:
    $ favor_iniciar("copa_aterro")
    menu:
        "Conferir cinco adultos":
            $ copa_testar("cinco")
        "Continuar sem conferir":
            pass
    "Rascunho guardado na copa."
    "A conversa pode continuar."
    return

testsuite campeonato:
    enabled False
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 30
            renpy.set_physical_size((1920, 1080))
            renpy._rw_copa_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ rw_contatos_trocados()
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ chosen_job = "saude"
        $ favores_dados = {}
        $ favores_aceitos = {}
        $ favores_itens = {}
        $ im_blocos, im_feitas = {}, {}
        # O trio já trocou contato. As escolhas desta suíte começam na conversa da copa.
        $ contato_copa_tomas = contato_copa_danilo = contato_copa_renato = True
        $ contacts.update(("copa_tomas", "copa_danilo", "copa_renato"))
        $ im_iniciar(3)
        $ im_local = "copa_mesa"
        $ im_minutos = 210
        $ energia_semana = 8
        $ rw_copa_etapa = "combinar"

    after testcase:
        run Hide("copa_site")
        run Hide("favor_folha")
        run Hide("notebook_registros")
        run Hide("favor_aceito_aviso")
        run Hide("favor_concluido_aviso")
        $ favor_cena_limpar()
        $ cg_retirar(animar=False)
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_copa_prefs
            del renpy._rw_copa_prefs
            if hasattr(renpy, "_rw_copa_observador"):
                config.periodic_callbacks.insert(renpy._rw_copa_observador, rw_player_observe)
                del renpy._rw_copa_observador

    testcase arte_existe_e_consumidores_reais:
        assert eval all(renpy.loadable("images/characters/%s/%s.png" % (tag, pose)) for tag, poses in COPA_POSES.items() for pose in poses)
        assert eval cg_disponivel("copa_aterro_revisao") and cg_disponivel("copa_aterro_revisao_noite")
        assert eval renpy.loadable("gui/favores/copa_aterro.svg")
        assert eval renpy.loadable("images/favores/objetos/copa_cartao.svg")

    testcase adiamento_sem_custo_ou_sprites_vazados:
        $ rw_copa_antes = (im_minutos, energia_semana, game_hour, game_minute)
        run Jump("rw_copa_encontro")
        advance until screen "choice"
        click "Hoje não cabe; quero guardar o convite."
        advance until "Fim do encontro da copa."
        assert eval (im_minutos, energia_semana, game_hour, game_minute) == rw_copa_antes
        assert eval not favor_aceito("copa_aterro")
        assert eval not any(renpy.showing(tag) for tag in COPA_POSES)
        assert eval not cg_ativa

    testcase recusa_sem_recompensa:
        run Jump("rw_copa_encontro")
        advance until screen "choice"
        click "Não consigo assumir esse trabalho."
        advance until "Fim do encontro da copa."
        assert eval not favor_aceito("copa_aterro") and not favores_itens
        assert eval favor_etapa_bloqueio(favor_alvo("copa_aterro:combinar")) == "recusado"

    testcase rascunho_save_load:
        run Jump("rw_copa_snapshot")
        advance until screen "choice"
        click "Conferir cinco adultos"
        pause until "Rascunho guardado na copa."
        run FileSave("rw_copa_rascunho", confirm=False)
        pause 0.2
        $ favores_dados = {}
        run FileLoad("rw_copa_rascunho", confirm=False)
        pause until eval "cinco" in copa_estado()["casos"]
        assert eval copa_estado()["publica"] == 0
        assert eval copa_estado()["casos"]["cinco"]["autor"] == "jogador"

    testcase rascunho_rollback:
        run Jump("rw_copa_snapshot")
        advance until screen "choice"
        click "Conferir cinco adultos"
        pause until "Rascunho guardado na copa."
        run Rollback()
        pause until screen "choice"
        assert eval not copa_estado()["casos"]
        click "Continuar sem conferir"
        pause until "Rascunho guardado na copa."
        assert eval not copa_estado()["casos"]

    testcase consulta_abas_teclado_texto_maior:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ favor_iniciar("copa_aterro")
        $ favor_entregar("copa_aterro", "copa_casos")
        $ rw_copa_antes = (im_minutos, energia_semana, copa_estado())
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        click id "notebook_documento_favor_doc_copa_casos"
        click id "notebook_consultar_copa"
        pause until screen "copa_site"
        run Function(hud_avisos_limpar)
        screenshot rw_insp.cap("consulta_documentos", maior)
        click id "copa_aba_Jogos"
        click id "copa_aba_Avisos"
        click "Regulamento"
        keysym "K_TAB"
        keysym "K_ESCAPE"
        pause until not screen "copa_site"
        assert eval (im_minutos, energia_semana, copa_estado()) == rw_copa_antes

    testcase aviso_e_publicacao_idempotentes:
        $ im_semana_atual = 4
        $ favor_iniciar("copa_aterro")
        $ copa_alterar("politica", "ordem_completos")
        $ copa_alterar("botao", "Enviar pedido")
        $ copa_ajudar_testes()
        $ copa_horario(870, "Tomás")
        $ rw_copa_publicou = copa_publicar(1, "organização")
        assert eval rw_copa_publicou
        $ im_semana_atual = 6
        $ copa_preparar_revisao()
        $ copa_alterar("formato", "comparacao_curta")
        assert eval not copa_publicar(2, "organização")
        $ copa_confirmar_recebimento("D", "Renato")
        $ rw_copa_publicou = copa_publicar(2, "organização")
        assert eval rw_copa_publicou
        assert eval not copa_publicar(2, "organização")
        assert eval len(copa_estado()["historico"]) == 2
        assert eval not favor_estado("copa_aterro")["concluido"]

    testcase quatro_encontros_com_revisao_assistida:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = rota
        $ im_blocos, im_feitas = {}, {}
        $ im_iniciar(3)
        $ rw_copa_etapa = "combinar"
        $ rw_copa_custo = (im_minutos, energia_semana, im_trajeto(im_local, "copa_mesa")["minutos"])
        run Jump("rw_copa_encontro")
        advance until eval renpy.showing("copa_tomas")
        run Function(hud_avisos_limpar)
        screenshot rw_insp.cap("trio_a_inicial_" + rota, maior)
        advance until screen "choice"
        click "Ajudo. Futebol eu acompanho melhor pela tabela."
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until screen "choice"
        run Function(hud_avisos_limpar)
        screenshot rw_insp.cap("danilo_a_escuta_" + rota, maior)
        click "Ordem dos pedidos completos, com comprovante de recebimento."
        advance until screen "choice"
        click "Trocar ‘Garantir vaga’ por ‘Enviar pedido’ e explicar a confirmação."
        advance until "Fim do encontro da copa."
        assert eval im_minutos == rw_copa_custo[0] - rw_copa_custo[2] - 30 and energia_semana == rw_copa_custo[1]
        assert eval "combinar" in favor_estado("copa_aterro")["etapas"]
        assert eval "copa_casos" in favores_itens
        $ im_iniciar(4)
        $ rw_copa_etapa = "conferir"
        $ rw_copa_custo = (im_minutos, energia_semana, im_trajeto(im_local, "copa_mesa")["minutos"])
        run Jump("rw_copa_encontro")
        advance until eval renpy.get_attributes("copa_tomas") == ("a_comparando",)
        run Function(hud_avisos_limpar)
        screenshot rw_insp.cap("trio_a_conferencia_" + rota, maior)
        advance until screen "choice"
        run Function(hud_avisos_limpar)
        screenshot rw_insp.cap("tomas_aberto_renato_narrando_" + rota, maior)
        click "A narração fica."
        advance until screen "copa_site"
        click id "copa_aba_Avisos"
        click "Entregar rascunho e pedir revisão final"
        advance until "Fim do encontro da copa."
        assert eval im_minutos == rw_copa_custo[0] - rw_copa_custo[2] - 30 and energia_semana == max(0, rw_copa_custo[1] - 1)
        assert eval copa_estado()["publica"] == 1
        assert eval all(c["autor"] == "Danilo" for c in copa_estado()["casos"].values())
        $ im_iniciar(6)
        $ rw_copa_etapa = "remarcar"
        $ rw_copa_custo = (im_minutos, energia_semana, im_trajeto(im_local, "copa_mesa")["minutos"])
        run Jump("rw_copa_encontro")
        advance until eval renpy.get_attributes("copa_tomas") == ("b_reserva",)
        run Function(hud_avisos_limpar)
        screenshot rw_insp.cap("trio_b_revisao_" + rota, maior)
        advance until screen "choice"
        click "O Renato, que cuida dos avisos"
        advance until eval renpy.get_attributes("copa_danilo") == ("b_escuta",)
        run Function(hud_avisos_limpar)
        screenshot rw_insp.cap("danilo_escuta_renato_conversa_" + rota, maior)
        advance until screen "copa_site"
        keysym "K_PAGEDOWN"
        click "Antigo e novo lado a lado; motivo depois"
        pause until eval copa_estado()["formato"] == "comparacao_curta"
        advance until screen "copa_site"
        run Function(hud_avisos_limpar)
        screenshot rw_insp.cap("revisao_antes_rolagem_" + rota, maior)
        keysym "K_PAGEDOWN"
        click "Deixar Renato concluir a confirmação"
        advance until eval copa_estado()["recebimentos"].get("D") == "Renato"
        advance until screen "copa_site"
        keysym "K_PAGEDOWN"
        click id "copa_publicar_v2"
        advance until eval bool(cg_ativa)
        assert eval cg_ativa == ("copa_aterro_revisao_noite" if rota == "startup" else "copa_aterro_revisao")
        run Function(hud_avisos_limpar)
        screenshot rw_insp.cap("revisao_cg_" + rota, maior)
        advance until "Fim do encontro da copa."
        assert eval im_minutos == rw_copa_custo[0] - rw_copa_custo[2] - 30 and energia_semana == rw_copa_custo[1]
        assert eval copa_estado()["publica"] == 2
        assert eval not cg_ativa
        assert eval not any(renpy.showing(tag) for tag in COPA_POSES)
        $ im_iniciar(7)
        $ rw_copa_etapa = "retorno"
        $ rw_copa_custo = (im_minutos, energia_semana, im_trajeto(im_local, "copa_mesa")["minutos"])
        run Jump("rw_copa_encontro")
        advance until eval renpy.get_attributes("copa_tomas") == ("b_sentado",)
        run Function(hud_avisos_limpar)
        screenshot rw_insp.cap("trio_b_retorno_" + rota, maior)
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until screen "choice"
        click "Prefiro revisão em conjunto."
        advance until screen "choice"
        run Function(hud_avisos_limpar)
        screenshot rw_insp.cap("tomas_b_cartao_" + rota, maior)
        if eval maior:
            click "Aceitar o cartão."
            advance until screen "choice"
            click "Deixar no quarto, se houver espaço."
        else:
            click "Vou consultar pelo notebook."
        advance until screen "choice"
        click "Deixar para pegar depois"
        advance until "Fim do encontro da copa."
        assert eval im_minutos == rw_copa_custo[0] - rw_copa_custo[2] - 15 and energia_semana == rw_copa_custo[1]
        assert eval favor_estado("copa_aterro")["concluido"]
        assert eval favor_estado("copa_aterro")["resultado"] == "revisao_com_apoio"
        assert eval ("copa_cartao" in favores_itens) == maior
        $ rw_copa_repetiu = favor_concluir("copa_aterro", "revisao_com_apoio")
        assert eval not rw_copa_repetiu
        $ rw_copa_repetiu = favor_entregar("copa_aterro", "copa_casos")
        assert eval not rw_copa_repetiu
        assert eval len(copa_estado()["historico"]) == 2
        assert eval not any(renpy.showing(tag) for tag in COPA_POSES)

    testcase formulario_real_e_rascunho_sem_segunda_cobranca:
        parameter caso = [(4, False), (5, False), (8, False), (9, False), (5, True)]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ favor_iniciar("copa_aterro")
        $ favor_retornar("copa_aterro", "combinar")
        $ copa_alterar("politica", "ordem_completos")
        $ copa_alterar("botao", "Enviar pedido")
        $ im_iniciar(4)
        $ im_local = "copa_mesa"
        $ energia_semana = 2
        $ rw_copa_etapa = "conferir"
        run Jump("rw_copa_encontro")
        advance until screen "choice"
        click "A narração fica."
        advance until screen "copa_site"
        run Function(hud_avisos_limpar)
        screenshot rw_insp.cap("formulario_" + str(caso[0]) + str(caso[1]), maior)
        click expression str(caso[0])
        scroll amount 4 pos (1000, 700)
        if eval caso[1]:
            click "Pessoa repetida: não"
        pause 0.3
        screenshot rw_insp.cap("formulario_rolado_" + str(caso[0]) + str(caso[1]), maior)
        click id "copa_enviar_pedido"
        pause until eval "A" in copa_estado()["pedidos"]
        assert eval len(copa_estado()["pedidos"]["A"]["elenco"]) == caso[0]
        scroll amount 4 pos (1000, 700)
        click "Conferir pedido com Danilo"
        pause until eval copa_estado()["pedidos"]["A"]["estado"] != "recebido"
        assert eval bool(copa_estado()["pedidos"]["A"]["erros"]) == (caso[0] in (4, 9) or caso[1])
        click id "copa_guardar"
        advance until "Fim do encontro da copa."
        assert eval energia_semana == 1
        assert eval "conferir" not in favor_estado("copa_aterro")["etapas"]
        $ rw_copa_antes = (im_minutos, energia_semana, copa_estado())
        run Jump("rw_copa_encontro")
        advance until screen "choice"
        click "A narração fica."
        advance until screen "copa_site"
        click id "copa_guardar"
        advance until "Fim do encontro da copa."
        assert eval (im_minutos, energia_semana, copa_estado()) == rw_copa_antes

    testcase perda_da_janela_nao_fabrica_conclusao:
        $ favor_iniciar("copa_aterro")
        $ favor_retornar("copa_aterro", "combinar")
        $ im_semana_atual = 6
        assert eval favor_etapa_bloqueio(favor_alvo("copa_aterro:conferir")) is not None
        $ rw_copa_publicou = copa_publicar(1, "organização")
        assert eval not rw_copa_publicou
        assert eval not favor_estado("copa_aterro")["concluido"]
        assert eval not favores_itens

    testcase mapa_varal_e_consulta_publica:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ favor_iniciar("varal_chuva")
        $ favor_concluir("varal_chuva", "rodizio")
        $ im_local = "copa_mesa"
        $ im_mostrar_local({"poi": "copa_mesa"})
        $ rw_copa_antes = (im_minutos, energia_semana)
        run Jump("rw_fp_interior")
        pause until screen "im_interior"
        run Function(hud_avisos_limpar)
        assert eval renpy.get_widget("im_interior", "im_sala_favor_aterro") is not None
        assert eval set(favor_presentes("copa_mesa", 3)) == set(COPA_POSES)
        screenshot rw_insp.cap("mapa_mesa_exposicao", maior)
        click id "copa_conversa_publica"
        advance until screen "im_interior"
        assert eval not favor_aceito("copa_aterro")
        click id "im_sala_favor_aterro"
        pause until eval im_local == "favor_aterro"
        assert eval (im_minutos, energia_semana) == rw_copa_antes
        assert eval favor_estado("varal_chuva")["concluido"]
        assert eval not any(renpy.showing(tag) for tag in COPA_POSES)
        screenshot rw_insp.cap("mapa_abrigo_exposicao", maior)

    testcase aguardar_recebimento_salvar_e_retomar:
        # Só o teste observa a faixa. Uma redescoberta no load esconderia a perda da coleção.
        $ renpy._rw_copa_observador = config.periodic_callbacks.index(rw_player_observe)
        $ config.periodic_callbacks.remove(rw_player_observe)
        $ favor_iniciar("copa_aterro")
        $ favor_retornar("copa_aterro", "combinar")
        $ im_semana_atual = 4
        $ copa_alterar("politica", "ordem_completos")
        $ copa_alterar("botao", "Enviar pedido")
        $ copa_ajudar_testes()
        $ copa_horario(870, "Tomás")
        $ copa_publicar(1, "organização")
        $ favor_retornar("copa_aterro", "conferir")
        $ im_iniciar(6)
        $ im_local = "copa_mesa"
        $ rw_copa_etapa = "remarcar"
        run Jump("rw_copa_encontro")
        advance until screen "choice"
        click "O Renato, que cuida dos avisos"
        advance until screen "copa_site"
        keysym "K_PAGEDOWN"
        click "Aguardar resposta e guardar proposta"
        advance until "Fim do encontro da copa."
        assert eval copa_estado()["publica"] == 1 and copa_estado()["esperando"]
        assert eval copa_estado()["recebimentos"]["D"] == "pendente"
        python hide:
            renpy._rw_copa_wait_cost = (im_minutos, energia_semana)
        # Simula o primeiro reconhecimento da faixa ao voltar do favor.
        run Function(rw_audio_music_play, RW_AUDIO_ASSETS["music"]["favor_campeonato"], 0.)
        pause until eval rw_player_inicio_confirmado() == RW_AUDIO_ASSETS["music"]["favor_campeonato"]
        assert not eval "favor_campeonato" in rw_player_found
        run Function(rw_player_observe)
        assert eval "favor_campeonato" in rw_player_found
        run FileSave("rw_copa_espera", confirm=False)
        pause 0.2
        $ copa_alterar("esperando", False)
        run FileLoad("rw_copa_espera", confirm=False)
        pause until eval copa_estado()["esperando"]
        assert eval "favor_campeonato" in rw_player_found
        run Jump("rw_copa_encontro")
        advance until screen "copa_site"
        assert eval copa_estado()["recebimentos"]["D"] == "Renato"
        keysym "K_PAGEDOWN"
        click "Antigo e novo lado a lado; motivo depois"
        pause until eval copa_estado()["formato"] == "comparacao_curta"
        advance until screen "copa_site"
        keysym "K_PAGEDOWN"
        click id "copa_publicar_v2"
        advance until "Fim do encontro da copa."
        assert eval copa_estado()["publica"] == 2
        assert eval (im_minutos, energia_semana) == renpy._rw_copa_wait_cost
