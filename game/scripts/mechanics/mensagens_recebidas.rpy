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
    def mensagem_recebida_preparar(cid):
        if renpy.is_skipping() or renpy.in_rollback():
            return False
        store.mensagem_remota_corrente = cid
        if not mensagem_vibracao_tocando():
            inventario_feedback("mensagem", "message_new")
        return True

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
        # Numa ligação a pessoa fala seguido; não chega mensagem a cada resposta.
        if renpy.get_screen("chamada_recebida_aviso"):
            return
        inventario_feedback("mensagem", "message_new")

    config.all_character_callbacks.append(mensagem_recebida_callback)

# Chamado antes do retrato e da primeira fala. O callback continua atendendo
# cenas antigas, sem adicionar um segundo toque à entrada explícita.
label mensagem_recebida_entrada(cid):
    if mensagem_recebida_preparar(cid):
        show screen mensagem_recebida_aviso(cid)
        $ renpy.pause(0.7)
        hide screen mensagem_recebida_aviso
    return

transform mensagem_celular_vibra:
    xoffset 0
    linear 0.05 xoffset -6
    linear 0.05 xoffset 6
    linear 0.05 xoffset -4
    linear 0.05 xoffset 4
    linear 0.05 xoffset 0

screen mensagem_recebida_aviso(cid):
    zorder 140
    frame:
        align (0.5, 0.38)
        background Solid("#16212bf2")
        padding (30, 22)
        hbox:
            spacing 20
            if hud_movimento():
                add Transform("images/evolucao/objetos/celular.png", xysize=(74, 74), fit="contain") at mensagem_celular_vibra
            else:
                add Transform("images/evolucao/objetos/celular.png", xysize=(74, 74), fit="contain")
            vbox:
                yalign 0.5
                spacing 4
                text _("Nova mensagem") style "hud_texto" size hud_tam(26)
                text __(AMIGOS_DATA.get(cid, {}).get("name", cid)) style "hud_dica" size hud_tam(22)

# Chamada de voz: o aviso nomeia quem liga, separado de quem atende na cena.
# Um único sinal de vibração; com movimento reduzido o "brr" fica parado e,
# em mudo, o aviso continua dizendo quem ligou.
label chamada_recebida_entrada(cid):
    if not (renpy.is_skipping() or renpy.in_rollback()):
        play sound "audio/effects/cell_vibration.ogg"
    show screen chamada_recebida_aviso(cid)
    return

# Quem joga é que liga: toca do outro lado, e o aparelho daqui não vibra.
label chamada_feita_entrada(cid):
    $ rw_audio_sfx("phone_ring_soft")
    show screen chamada_recebida_aviso(cid, ligando=True)
    return

transform chamada_brr_vibra:
    xoffset 0
    linear 0.05 xoffset -5
    linear 0.05 xoffset 5
    linear 0.05 xoffset -3
    linear 0.05 xoffset 3
    linear 0.05 xoffset 0

# particular: ligação só entre os dois, com o celular no ouvido.
screen chamada_recebida_aviso(cid, atendida=False, ligando=False, particular=False):
    zorder 140
    $ nome = __(AMIGOS_DATA.get(cid, {}).get("name", cid))
    frame:
        xalign 0.5
        ypos 470
        background Solid("#16212bf2")
        padding (30, 18)
        hbox:
            spacing 20
            add Transform("images/evolucao/objetos/celular.png", xysize=(64, 64), fit="contain") yalign 0.5
            vbox:
                yalign 0.5
                spacing 2
                text (_("Ligando para [nome]") if ligando else _("Em ligação com [nome]") if particular else _("Chamada de [nome]")) style "hud_texto" size hud_tam(28)
                text (_("Viva-voz desligado") if particular else _("No viva-voz da sala") if atendida else _("Chamando…")) style "hud_dica" size hud_tam(22)
            if not atendida and not ligando:
                if hud_movimento():
                    text _("brr") style "hud_texto" size hud_tam(34) italic True yalign 0.5 at chamada_brr_vibra
                else:
                    text _("brr") style "hud_texto" size hud_tam(34) italic True yalign 0.5
