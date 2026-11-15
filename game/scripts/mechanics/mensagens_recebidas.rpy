# mensagens_recebidas.rpy
# -------------------------------
# TOQUE DE MENSAGEM RECEBIDA
# -------------------------------
# As cenas mostram mensagens do celular com o retrato do remetente
# (show <personagem> portrait at retrato_remoto). Este é o ponto comum de
# recebimento: na primeira fala de uma sequência vinda de um remetente remoto
# toca um sinal breve, antes de o texto aparecer. Falas seguidas do mesmo
# remetente não repetem; uma fala de outra pessoa ou a narração encerra a
# sequência.
# - Abrir o histórico do chat, renderizar telas e reler não passam por aqui.
# - Skip e rollback não tocam (o som respeita rw_audio_allowed e inventario_feedback).
# - A sequência corrente é um valor salvo: carregar um save no meio dela não
#   toca de novo.
# - Cenas que já tocam a vibração antes da mensagem (play sound ... cell_vibration)
#   não ganham um segundo sinal: o toque só entra se a vibração não estiver tocando.

default mensagem_remota_corrente = None

init 25 python:
    def mensagem_remetente_remoto(cid):
        if not cid:
            return False
        tags = renpy.get_showing_tags("master")
        if cid in tags and retrato_remoto in (renpy.get_at_list(cid, layer="master") or []):
            return True
        return (cid == getattr(store, "pe_cid", None) and "presenca_remota" in tags
                and retrato_remoto in (renpy.get_at_list("presenca_remota", layer="master") or []))

    def mensagem_vibracao_tocando():
        tocando = renpy.music.get_playing(channel="sound")
        return bool(tocando and "cell_vibration" in tocando)

    def mensagem_recebida_callback(event, interact=True, what=None, rw_audio_character=None, **kwargs):
        if event != "begin" or not interact:
            return
        cid = rw_audio_character
        if not mensagem_remetente_remoto(cid):
            if store.mensagem_remota_corrente is not None:
                store.mensagem_remota_corrente = None
            return
        if store.mensagem_remota_corrente == cid:
            return
        store.mensagem_remota_corrente = cid
        if renpy.is_skipping() or renpy.in_rollback() or mensagem_vibracao_tocando():
            return
        inventario_feedback("mensagem", "message_new")

    config.all_character_callbacks.append(mensagem_recebida_callback)
