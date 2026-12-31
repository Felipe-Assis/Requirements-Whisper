# O Ren'Py guarda o identificador em h.voice.tlid, inclusive nas falas sem áudio.
# O catálogo e os arquivos podem chegar em etapas diferentes.
init 21 python:
    import os as _rw_voz_os
    RW_VOZ_CENAS = (_rw_audio_json.loads(renpy.file("data/voz_cena.json").read().decode("utf-8").strip() or "{}")
                    if renpy.loadable("data/voz_cena.json") else {})
    RW_VOZ_ARQUIVOS = {fala["arquivo"] for fala in RW_VOZ_CENAS.values() if fala.get("arquivo")}
    _rw_voz_no_menu = False
    _rw_voz_repetida = None

    def rw_voz_ligada():
        return (persistent.rw_voz_cenas and _preferences.language is None and not _preferences.self_voicing
                and all(_preferences.get_volume(m) > 0 and not _preferences.get_mute(m)
                        for m in ("voice", "main")))

    def rw_voz_arquivo(ident, baixar=False, pedido=False):
        fala = RW_VOZ_CENAS.get(ident)
        if not fala or not rw_voz_ligada():
            return None
        arquivo = fala.get("arquivo")
        if not arquivo or not renpy.loadable(arquivo):
            return None
        # Na web, loadable também aceita um arquivo que só existe no servidor.
        # Enfileirar esse nome no canal prenderia o avanço automático sem rede.
        if not pedido and renpy.emscripten and arquivo in renpy.loader.remote_files and not renpy.exists(arquivo):
            if baixar:
                renpy.webloader.enqueue(arquivo, "voice", None)
            return None
        return arquivo

    def rw_voz_auto(ident):
        if ident != _rw_voz_repetida and rw_audio_allowed():
            return rw_voz_arquivo(ident, baixar=True)

    def rw_voz_amostra():
        if rw_voz_ligada():
            for ident in RW_VOZ_CENAS:
                arquivo = rw_voz_arquivo(ident, pedido=True)
                if arquivo:
                    return arquivo

    def rw_voz_cortar():
        if renpy.music.get_playing("voice") in RW_VOZ_ARQUIVOS:
            renpy.music.stop(channel="voice", fadeout=0)

    def rw_voz_conferir():
        global _rw_voz_no_menu
        if not rw_voz_ligada() or renpy.is_skipping() or (_rw_voz_no_menu and not _menu):
            rw_voz_cortar()
        _rw_voz_no_menu = _menu

    def rw_voz_descartes():
        # No SDK 8.5.3, um download que falhou também entra na fila de exclusão.
        # Remova a entrada antes que o motor tente apagar o arquivo inexistente.
        fila = renpy.webloader.to_unlink
        for caminho in tuple(fila):
            if not _rw_voz_os.path.exists(caminho):
                del fila[caminho]

    if renpy.emscripten:
        config.periodic_callbacks.append(rw_voz_descartes)

    def rw_voz_fala(event, interact=True, **kwargs):
        if not interact:
            return
        if event == "end":
            # A próxima interação pode vir só depois de uma transição longa.
            rw_voz_cortar()
        if getattr(store, "cg_ativa", None) != "c4":
            return
        # Na ligação, a sala para nas perguntas de Kauã até Jorge responder.
        if event == "begin":
            ident = renpy.get_translation_identifier()
            if rw_voz_auto(ident) and RW_VOZ_CENAS[ident]["quem"] == "co_dev":
                rw_pausa_comeca()
        elif event == "end" and store.rw_pausa:
            rw_pausa_termina()

    config.auto_voice = rw_voz_auto
    config.all_character_callbacks.append(rw_voz_fala)
    config.interact_callbacks.append(rw_voz_conferir)
    config.after_load_callbacks.append(rw_voz_cortar)
