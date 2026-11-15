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

    testcase kit_preparado_so_com_os_cinco_e_uma_vez:
        $ add_to_inventory("mochila")
        $ rw_hud_limpar()
        python:
            for _i in ("notebook", "celular", "bloco_de_notas", "caneta"):
                add_to_inventory(_i)
        assert eval not any(a["nome"] == "Kit preparado" for a in rw_hud_avisos())
        $ add_to_inventory("garrafinha")
        assert eval [a["nome"] for a in rw_hud_avisos()].count("Kit preparado") == 1
        $ add_to_inventory("garrafinha")
        assert eval [a["nome"] for a in rw_hud_avisos()].count("Kit preparado") == 1

    testcase estado_da_mochila_vazia_parcial_e_completa:
        assert eval mochila_estado() == "vazia"
        $ item_notebook = True
        $ item_celular = True
        assert eval mochila_estado() == "parcial"
        assert eval mochila_resumo() == "2 de 5 itens do kit"
        assert eval mochila_hover_imagem() == "item mochila_aberta_vazia_idle"
        $ item_bloco_de_notas = True
        $ item_caneta = True
        $ item_garrafinha = True
        assert eval mochila_estado() == "completa"
        assert eval mochila_hover_imagem() == "item mochila_aberta_completa_idle"
        # Item emprestado continua do kit: a mochila não "perde" a caneta no resumo de posse.
        $ item_caneta = False
        $ caneta_emprestada_para = "developer_requirements"
        assert eval mochila_estado() == "parcial"
        assert eval "caneta emprestada" in mochila_resumo()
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
