# O Ren'Py guarda o identificador em h.voice.tlid, inclusive nas falas sem áudio.
# O catálogo e os arquivos podem chegar em etapas diferentes.
init 21 python:
    RW_VOZ_CENAS = (_rw_audio_json.loads(renpy.file("data/voz_cena.json").read().decode("utf-8"))
                    if renpy.loadable("data/voz_cena.json") else {})
    RW_VOZ_ARQUIVOS = {fala["arquivo"] for fala in RW_VOZ_CENAS.values()}

    def rw_voz_ligada():
        return (persistent.rw_voz_cenas and _preferences.language is None and not _preferences.self_voicing
                and all(_preferences.get_volume(m) > 0 and not _preferences.get_mute(m)
                        for m in ("voice", "main")))

    def rw_voz_arquivo(ident, baixar=False):
        fala = RW_VOZ_CENAS.get(ident)
        if not fala or not rw_voz_ligada():
            return None
        arquivo = fala["arquivo"]
        if not arquivo or not renpy.loadable(arquivo):
            return None
        # Na web, loadable também aceita um arquivo que só existe no servidor.
        # Enfileirar esse nome no canal prenderia o avanço automático sem rede.
        if renpy.emscripten and arquivo in renpy.loader.remote_files and not renpy.exists(arquivo):
            if baixar:
                renpy.webloader.enqueue(arquivo, "voice", None)
            return None
        return arquivo

    def rw_voz_auto(ident):
        if rw_audio_allowed():
            return rw_voz_arquivo(ident, baixar=True)

    def rw_voz_amostra():
        if rw_voz_ligada():
            for ident in RW_VOZ_CENAS:
                arquivo = rw_voz_arquivo(ident)
                if arquivo:
                    return arquivo

    def rw_voz_cortar():
        if renpy.music.get_playing("voice") in RW_VOZ_ARQUIVOS:
            renpy.music.stop(channel="voice", fadeout=0)

    def rw_voz_conferir():
        if not rw_voz_ligada() or renpy.is_skipping():
            rw_voz_cortar()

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
