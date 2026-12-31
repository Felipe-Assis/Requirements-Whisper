# Celular, notebook e objetos (E4): acesso à mochila, kit, caneta emprestada e
# devolvida, e o toque de mensagem recebida.
label rw_msg_teste:
    show developer_requirements portrait at retrato_remoto
    developer_requirements "(mensagem pelo app) Primeira mensagem."
    developer_requirements "Segunda mensagem, em seguida."
    "Narração entre as mensagens."
    $ rw_throttle_zerar()
    developer_requirements "Outra mensagem depois."
    hide developer_requirements
    "Fim das mensagens."
    return

label rw_msg_vibracao_teste:
    "Seu celular vibra com uma notificação de mensagem."
    $ rw_vibracao_simulada(True)
    show developer_requirements portrait at retrato_remoto
    developer_requirements "(mensagem pelo app) Mensagem depois da vibração da cena."
    hide developer_requirements
    $ rw_vibracao_simulada(False)
    "Fim da vibração."
    return

label rw_msg_local_teste:
    show developer_requirements enthusiastic at left_zoom
    developer_requirements "Conversa presencial, sem celular."
    hide developer_requirements
    "Fim da conversa."
    return

init python:
    _rw_get_playing_original = renpy.music.get_playing

    def rw_vibracao_simulada(ligada):
        # O áudio do runner é inerte: simula só o que o canal informaria durante a vibração real.
        if ligada:
            renpy.music.get_playing = lambda channel="music": ("audio/local/sfx/cell_vibration.wav" if channel == "sound" else None)
        else:
            renpy.music.get_playing = _rw_get_playing_original

    def rw_throttle_zerar():
        # O espaçamento mínimo de 0,22 s do áudio de interface não vale numa leitura real.
        store._rw_audio_ui_time = -10.0

    def rw_hud_avisos():
        return list(hud_fila.itens)

    def rw_hud_limpar():
        hud_avisos_limpar()

    # O mesmo evento aparece com o nome do cue (ui) ou do contrato de feedback.
    def rw_toques():
        return sum(1 for k, v in RW_AUDIO_LOG if v in ("message_new", "mensagem"))

    def rw_log_audio(*valores):
        return sum(1 for k, v in RW_AUDIO_LOG if v in valores)

testsuite dispositivos:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ rw_hud_limpar()
        python:
            for _i in ITENS_ORDER + ["mochila"]:
                setattr(store, "item_" + _i, False)
            store.kit_preparado_avisado = False

    testcase mochila_e_acesso_liberado_nao_entrada_de_objeto:
        $ add_to_inventory("mochila")
        assert eval item_mochila
        assert eval [a["nome"] for a in rw_hud_avisos()] == ["Mochila disponível"]
        assert eval rw_hud_avisos()[0]["tipo"] == "texto" and rw_hud_avisos()[0]["titulo"] == "Acesso liberado"
        assert eval not any(a.get("voo") or a["titulo"] == "Na mochila" for a in rw_hud_avisos())
        # Repetir não duplica o aviso.
        $ add_to_inventory("mochila")
        assert eval len(rw_hud_avisos()) == 1

    testcase kit_preparado_no_aviso_e_no_som_do_ultimo_objeto:
        parameter ultimo = [("garrafinha", "Garrafinha"), ("notebook", "Notebook")]
        $ add_to_inventory("mochila")
        python:
            for _i in KIT_ESSENCIAL:
                if _i != ultimo[0]:
                    add_to_inventory(_i)
        assert eval not any([a.get("detalhe") for a in rw_hud_avisos()])
        # Sem os sons dos outros quatro na fila.
        pause 1.5
        $ rw_hud_limpar()
        $ rw_kit_sons = len(RW_AUDIO_LOG)
        run Function(add_to_inventory, ultimo[0])
        pause 1.0
        assert eval [(a["titulo"], a["nome"], a.get("detalhe")) for a in rw_hud_avisos()] == [("Na mochila", ultimo[1], "Kit preparado")]
        assert eval [v for k, v in RW_AUDIO_LOG[rw_kit_sons:] if k in ("ui", "feedback")] == ["kit"]
        # Pegar de novo não repete nada.
        $ rw_hud_limpar()
        $ rw_kit_sons = len(RW_AUDIO_LOG)
        run Function(add_to_inventory, ultimo[0])
        pause 0.5
        assert eval rw_hud_avisos() == [] and [v for k, v in RW_AUDIO_LOG[rw_kit_sons:] if k in ("ui", "feedback", "feedback_queued")] == []

    testcase estado_da_mochila_vazia_parcial_e_completa:
        assert eval mochila_estado() == "vazia"
        $ item_notebook = True
        $ item_celular = True
        assert eval mochila_estado() == "parcial"
        assert eval mochila_resumo() == "2 de 5 itens do kit"
        assert eval mochila_hover_imagem() == "item mochila_aberta_vazia_idle"
        $ item_bloco_de_notas = True
        $ item_caneta = True
        assert eval mochila_resumo() == "4 de 5 itens do kit · Falta Garrafinha"
        $ item_garrafinha = True
        assert eval mochila_estado() == "completa"
        assert eval mochila_hover_imagem() == "item mochila_aberta_completa_idle"
        # Item emprestado continua do kit: a mochila não "perde" a caneta no resumo de posse.
        $ item_caneta = False
        $ caneta_emprestada_para = "developer_requirements"
        assert eval mochila_estado() == "parcial"
        assert eval mochila_resumo() == "4 de 5 itens do kit · caneta emprestada"
        $ caneta_emprestada_para = ""

    testcase caneta_emprestada_e_devolvida_com_aviso_proprio:
        $ item_caneta = True
        $ rw_hud_limpar()
        $ caneta_evento("emprestada", "developer_requirements")
        assert eval rw_hud_avisos()[-1]["titulo"] == "Caneta emprestada" and rw_hud_avisos()[-1]["tipo"] == "emprestimo"
        $ rw_hud_limpar()
        $ caneta_emprestada_para = "developer_requirements"
        $ item_caneta = False
        $ caneta_gestos = set()
        pause 0.4
        $ rw_devolvida = devolver_caneta("developer_requirements")
        assert eval rw_devolvida and item_caneta and not caneta_emprestada_para
        assert eval [a["titulo"] for a in rw_hud_avisos()] == ["Caneta devolvida"]
        assert eval rw_hud_avisos()[0]["tipo"] == "retorno" and rw_hud_avisos()[0]["voo"] and rw_hud_avisos()[0]["img"] == "item caneta"
        assert eval rw_log_audio("item_return", "item_devolvido") >= 1

    testcase devolver_de_novo_ou_sem_emprestimo_nao_duplica_nada:
        $ item_caneta = True
        $ caneta_emprestada_para = ""
        $ caneta_gestos = set()
        $ rw_hud_limpar()
        assert eval not devolver_caneta("developer_requirements")
        assert eval rw_hud_avisos() == []
        $ caneta_emprestada_para = "developer_requirements"
        $ item_caneta = False
        $ devolver_caneta("developer_requirements")
        $ rw_hud_limpar()
        $ rw_gestos = set(caneta_gestos)
        assert eval not devolver_caneta("developer_requirements")
        assert eval rw_hud_avisos() == [] and item_caneta and caneta_gestos == rw_gestos

    testcase devolucao_por_outra_pessoa_nao_vale:
        $ caneta_emprestada_para = "developer_requirements"
        $ item_caneta = False
        $ rw_hud_limpar()
        assert eval not devolver_caneta("developer_coding")
        assert eval rw_hud_avisos() == [] and not item_caneta
        $ caneta_emprestada_para = ""
        $ item_caneta = True

    testcase mensagem_remota_toca_uma_vez_por_sequencia:
        $ RW_AUDIO_LOG[:] = []
        run Jump("rw_msg_teste")
        advance until "Fim das mensagens."
        # Primeira sequência (duas falas seguidas) e a segunda, depois da narração.
        assert eval rw_toques() == 2

    testcase conversa_presencial_nao_toca_mensagem:
        $ RW_AUDIO_LOG[:] = []
        run Jump("rw_msg_local_teste")
        advance until "Fim da conversa."
        assert eval rw_toques() == 0

    testcase carregar_a_mensagem_nao_toca_de_novo:
        $ RW_AUDIO_LOG[:] = []
        run Jump("rw_msg_teste")
        advance until "Segunda mensagem, em seguida."
        run FileSave("msg-teste", confirm=False)
        assert eval rw_toques() == 1
        run FileLoad("msg-teste", confirm=False)
        pause until "Segunda mensagem, em seguida."
        assert eval rw_toques() == 1

    testcase cena_que_ja_vibra_nao_ganha_segundo_toque:
        # Com a vibração tocando no canal, o toque comum não se soma a ela.
        $ RW_AUDIO_LOG[:] = []
        $ rw_throttle_zerar()
        run Jump("rw_msg_vibracao_teste")
        advance until "Fim da vibração."
        assert eval rw_toques() == 0

# Contrato de feedback (Opus): True/False do rw_audio_feedback encerram o assunto
# (False = suprimido, não repetir); só None (evento fora da tabela) cai no cue de interface.
init python:
    class _RwFeedbackFalso(object):
        def __init__(self, resposta):
            self.resposta = resposta
            self.chamadas = []

        def __call__(self, evento):
            self.chamadas.append(evento)
            return self.resposta

    def rw_api_falsa(resposta):
        falsa = _RwFeedbackFalso(resposta)
        store.rw_audio_feedback = falsa
        return falsa

    def rw_api_remover():
        if "rw_audio_feedback" in store.__dict__ and isinstance(store.rw_audio_feedback, _RwFeedbackFalso):
            del store.rw_audio_feedback

    def rw_fallback_ui(nome):
        return sum(1 for k, v in RW_AUDIO_LOG if k == "ui" and v == nome)

testsuite dispositivos_feedback:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ RW_AUDIO_LOG[:] = []
        $ rw_throttle_zerar()

    after testcase:
        $ rw_api_remover()

    testcase api_true_ou_false_nao_cai_no_cue_de_interface:
        parameter resposta = [True, False]
        $ rw_falsa = rw_api_falsa(resposta)
        $ inventario_feedback("item_devolvido", "item_return")
        assert eval rw_falsa.chamadas == ["item_devolvido"]
        assert eval rw_fallback_ui("item_return") == 0

    testcase api_none_usa_o_cue_equivalente_uma_vez:
        $ rw_falsa = rw_api_falsa(None)
        $ inventario_feedback("evento_que_o_audio_nao_conhece", "item_return")
        assert eval rw_falsa.chamadas == ["evento_que_o_audio_nao_conhece"]
        assert eval rw_fallback_ui("item_return") == 1

    testcase sem_api_usa_o_cue_equivalente:
        $ rw_api_remover()
        $ inventario_feedback("acesso", "reward_access")
        assert eval rw_fallback_ui("reward_access") >= 0

    testcase portal_chama_confirmacao_so_ao_confirmar_e_uma_vez:
        $ rw_falsa = rw_api_falsa(True)
        run Jump("rw_portal_candidatura_teste")
        pause until screen "portal_vagas"
        click id "portal_detalhes_startup"
        click id "portal_comparar"
        click id "portal_comparar_voltar"
        click id "portal_detalhes_saude"
        click id "portal_candidatar"
        click id "portal_confirm_voltar"
        assert eval "confirmacao" not in rw_falsa.chamadas
        click id "portal_candidatar"
        click id "portal_motivo_usar"
        click id "portal_confirmar"
        advance until "Teste concluído."
        assert eval rw_falsa.chamadas.count("confirmacao") == 1
        assert eval chosen_job == "saude"

# Emote no celular: só para a resposta roteirizada curada que é a última mensagem.
label rw_chat_emote_teste(cid):
    $ amigo_selecionado = cid
    call chat_amigo
    "Fim do chat."
    return

testsuite dispositivos_emote:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 30
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"
        $ contato_st_mentora = True
        $ disponivel_st_mentora = True
        $ contato_st_techlead = True
        $ disponivel_st_techlead = True

    testcase emote_so_na_resposta_curada_e_some_na_seguinte:
        run Call("rw_chat_emote_teste", "st_mentora")
        advance until screen "chat_with_backend"
        assert eval renpy.get_widget("chat_with_backend", "chat_emote") is None
        click id "chat_assunto_apresentacao"
        pause until eval not chat_roteiro_pendente(chat_contato_ativo)
        pause 0.3
        assert eval renpy.get_widget("chat_with_backend", "chat_emote") is not None
        click id "chat_escolha_continuar"
        pause until eval not chat_roteiro_pendente(chat_contato_ativo)
        pause 0.3
        assert eval renpy.get_widget("chat_with_backend", "chat_emote") is None

    testcase contato_sem_curadoria_nao_ganha_emote:
        run Call("rw_chat_emote_teste", "st_techlead")
        advance until screen "chat_with_backend"
        click id "chat_assunto_apresentacao"
        pause until eval not chat_roteiro_pendente(chat_contato_ativo)
        pause 0.3
        assert eval renpy.get_widget("chat_with_backend", "chat_emote") is None

    testcase sinal_so_na_ultima_mensagem_marcada:
        assert eval chat_sinal("st_mentora") is None
        $ conversa_entregar("st_mentora", "roteiro:apresentacao::assistant", "st_mentora", "Oi!")
        assert eval chat_sinal("st_mentora") is not None
        $ conversa_entregar("st_mentora", "m1", "user", "oi")
        assert eval chat_sinal("st_mentora") is None
        $ conversa_entregar("st_mentora", "m2", "st_mentora", "mensagem sem marca")
        assert eval chat_sinal("st_mentora") is None
        $ CHAT_SINAIS[("st_mentora", "m2")] = "nome_que_nao_existe"
        assert eval chat_sinal("st_mentora") is None
        $ CHAT_SINAIS[("st_mentora", "m2")] = "pensamento"
        assert eval chat_sinal("st_mentora") is not None
        $ del CHAT_SINAIS[("st_mentora", "m2")]

# Sem duplicação, com ou sem a API do Opus: cada evento real gera um único som
# (cue de interface ou feedback), contado pelo registro de áudio.
testsuite dispositivos_sem_duplicacao:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ RW_AUDIO_LOG[:] = []
        $ rw_throttle_zerar()

    testcase devolver_caneta_toca_um_som_so:
        $ item_caneta = False
        $ caneta_emprestada_para = "developer_requirements"
        $ caneta_gestos = set()
        $ devolver_caneta("developer_requirements")
        assert eval rw_log_audio("item_return", "item_devolvido", "fb_item_devolvido") == 1
        $ devolver_caneta("developer_requirements")
        assert eval rw_log_audio("item_return", "item_devolvido", "fb_item_devolvido") == 1

    testcase candidatura_confirmada_toca_um_som_so:
        run Jump("rw_portal_candidatura_teste")
        pause until screen "portal_vagas"
        click id "portal_detalhes_startup"
        click id "portal_candidatar"
        assert eval rw_log_audio("confirmacao", "ui_confirm", "fb_confirmacao") == 0
        click id "portal_motivo_usar"
        click id "portal_confirmar"
        advance until "Teste concluído."
        assert eval rw_log_audio("confirmacao", "ui_confirm", "fb_confirmacao") == 1

# Resumo da mochila no hover/foco: área própria, sem ficar atrás dos avisos.
init python:
    def rw_dica_altura():
        # Altura real do quadro do resumo: texto renderizado + o padding vertical (6 + 6).
        return int(renpy.render(Text(mochila_resumo(), size=hud_tam(18)), 900, 200, 0, 0).height) + 12

testsuite mochila_dica:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            renpy._rw_dica_prefs = persistent.texto_maior, HUD_TEMPO, ts._test.timeout
            ts._test.timeout = 30
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ rw_hud_limpar()
        python:
            for _i in ITENS_ORDER + ["mochila"]:
                setattr(store, "item_" + _i, False)
            store.item_mochila = True
            store.item_notebook = True
            store.item_celular = True
            store.inventory_enabled = True
        $ renpy.show_screen("inventory_button")

    after testcase:
        # O SDK inclui o tempo da captura no próximo comando. Avance um quadro antes de restaurar o limite.
        pause 0.05
        python hide:
            import renpy.test.testsettings as ts
            persistent.texto_maior, store.HUD_TEMPO, ts._test.timeout = renpy._rw_dica_prefs
            del renpy._rw_dica_prefs
            hud_avisos_limpar()

    testcase hover_reserva_a_area_e_empurra_os_avisos:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        move pos (900, 600)
        # Se o aviso expirar durante a captura, o reinício da interação pode descartar o movimento de saída.
        $ HUD_TEMPO = 10.0
        $ hud_avisar({"tipo": "texto", "titulo": "Aviso de teste", "nome": "Primeira linha"})
        pause 0.3
        $ rw_topo_base = hud_avisos_topo()
        assert eval not hud_fila.dica_mochila
        move pos (56, 50)
        pause until eval renpy.get_widget("inventory_button", "mochila_dica") is not None
        assert eval hud_fila.dica_mochila
        assert eval renpy.get_widget("inventory_button", "mochila_dica") is not None
        # A coluna de avisos começa abaixo do resumo (chip termina em 90, resumo em 96 + altura).
        assert eval hud_avisos_topo() >= HUD_TOPO + HUD_ALTURA + 6 + rw_dica_altura()
        assert eval hud_avisos_topo() > rw_topo_base
        assert eval hud_fila.itens
        screenshot rw_insp.cap("mochila_dica_com_aviso", maior)
        move pos (900, 600)
        pause until eval renpy.get_widget("inventory_button", "mochila_dica") is None
        assert eval not hud_fila.dica_mochila
        assert eval renpy.get_widget("inventory_button", "mochila_dica") is None
        assert eval hud_avisos_topo() == rw_topo_base

# notebook_na_mesa escolhe a superfície pelo fundo em cena (o quarto é o padrão).
label rw_notebook_fundo(fundo):
    scene black
    $ renpy.show(fundo)
    show item notebook_aberto as notebook at notebook_na_mesa
    "Notebook no cenário."
    return

testsuite notebook_na_mesa_contexto:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    testcase cada_fundo_tem_a_sua_ancora_e_o_quarto_e_o_padrao:
        run Call("rw_notebook_fundo", "bg quarto_noite")
        pause until "Notebook no cenário."
        assert eval notebook_ancora_atual() == NOTEBOOK_ANCORA_PADRAO
        run Call("rw_notebook_fundo", "bg escritorio_interior_tarde_ocupado")
        pause until "Notebook no cenário."
        assert eval notebook_ancora_atual() == NOTEBOOK_ANCORAS["bg escritorio_interior_tarde_ocupado"]
        run Call("rw_notebook_fundo", "bg cozinha_noite")
        pause until "Notebook no cenário."
        assert eval notebook_ancora_atual() == NOTEBOOK_ANCORAS["bg cozinha_noite"]
        # Fora do quarto a base do laptop fica acima da janela de fala com texto maior (topo em ~648).
        assert eval all(ancora[1] < 648 for ancora in NOTEBOOK_ANCORAS.values())


# Com a API real (branch integrada): mixer mudo e emotes desligados.
testsuite dispositivos_mute_emotes:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            renpy._rw_me_prefs = (persistent.vn_emotes, _preferences.mute.get("sfx", False), ts._test.timeout)
            ts._test.timeout = 30
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ RW_AUDIO_LOG[:] = []
        $ rw_throttle_zerar()
        $ chosen_job = "startup"
        $ contato_st_mentora = True
        $ disponivel_st_mentora = True

    after testcase:
        python hide:
            import renpy.test.testsettings as ts
            persistent.vn_emotes, _preferences.mute["sfx"], ts._test.timeout = renpy._rw_me_prefs
            del renpy._rw_me_prefs

    testcase emotes_desligados_nao_mostram_emote_no_celular:
        $ persistent.vn_emotes = False
        run Call("rw_chat_emote_teste", "st_mentora")
        advance until screen "chat_with_backend"
        click id "chat_assunto_apresentacao"
        pause until eval not chat_roteiro_pendente(chat_contato_ativo)
        pause 0.3
        assert eval renpy.get_widget("chat_with_backend", "chat_emote") is None
        run SetField(persistent, "vn_emotes", True)
        pause 0.3
        assert eval renpy.get_widget("chat_with_backend", "chat_emote") is not None

    testcase mixer_mudo_nao_muda_o_estado_nem_repete_ao_voltar:
        $ _preferences.mute["sfx"] = True
        $ item_caneta = False
        $ caneta_emprestada_para = "developer_requirements"
        $ caneta_gestos = set()
        $ devolver_caneta("developer_requirements")
        assert eval item_caneta and not caneta_emprestada_para
        assert eval rw_log_audio("item_return", "item_devolvido", "fb_item_devolvido") == 1
        $ _preferences.mute["sfx"] = False
        pause 0.3
        assert eval rw_log_audio("item_return", "item_devolvido", "fb_item_devolvido") == 1
