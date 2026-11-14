# Posse, coleção e escolha pertencem à partida e acompanham save/rollback.
default rw_player_owned = False
default rw_player_reward_offered = False
default rw_player_found = []
default rw_player_selected = None
default rw_player_silence = None

init 21 python:
    def rw_player_reward_available():
        # Também permite reclamar a recompensa em saves anteriores à atualização.
        return (not store.rw_player_owned and
                any(r.get("concluido") for r in store.favores_dados.values()))

    def rw_player_receive():
        if not rw_player_reward_available():
            return False
        store.rw_player_owned = True
        renpy.retain_after_load()
        return True

    def rw_player_select(key):
        if not store.rw_player_owned:
            return False
        if key is not None and (key not in store.rw_player_found or key == "menu" or key not in RW_AUDIO_ASSETS["music"]):
            return False
        store.rw_player_selected = key
        store.rw_audio_context = None
        # A Mochila usa ShowMenu: salvar nesta mesma visita deve conservar
        # a escolha quando o statement da história for reexecutado no load.
        renpy.retain_after_load()
        rw_audio_tick()
        return True

    def rw_player_choose(key):
        # Uma Action Function com retorno não nulo encerra a interação.
        rw_player_select(key)

    def rw_player_receive_action():
        rw_player_receive()

    def rw_player_observe():
        if store.main_menu or not rw_audio_allowed() or renpy.music.get_pause(channel="music"):
            return
        # get_playing pode devolver só uma entrada enfileirada. A posição
        # positiva confirma que o decodificador iniciou, mesmo com mixer mudo.
        position = renpy.music.get_pos(channel="music")
        if position is None or position <= 0:
            return
        playing = renpy.music.get_playing(channel="music")
        for key, path in RW_AUDIO_ASSETS["music"].items():
            if key != "menu" and path == playing and key not in store.rw_player_found:
                store.rw_player_found = store.rw_player_found + [key]
                renpy.retain_after_load()
                return

    def rw_player_context_music(music, bg, label):
        silence = getattr(store, "rw_player_silence", None)
        if silence is not None:
            if silence == (bg, label):
                return None
            store.rw_player_silence = None
        if music is None:
            return None
        selected = getattr(store, "rw_player_selected", None) if getattr(store, "rw_player_owned", False) else None
        return RW_AUDIO_ASSETS["music"].get(selected, music)

    def rw_player_pause(end_day=False):
        store.rw_player_silence = (rw_audio_background(), store.rw_audio_label)
        if end_day:
            store.rw_player_selected = None
        rw_audio_music_stop(fadeout=1.)

    def rw_player_new_day():
        store.rw_player_selected = None
        store.rw_player_silence = None
        store.rw_audio_context = None

    def rw_player_title(key):
        return __(RW_PLAYER_TITLES.get(key, key.replace("_", " ").capitalize()))

    # O mute continua silencioso, mas não para o decodificador: isso permite
    # confirmar o início e manter a coleção mesmo sem escuta audível.
    renpy.music.register_channel("music", mixer="music", loop=True, stop_on_mute=False)
    config.periodic_callbacks.append(rw_player_observe)
