# Posse, coleção e escolha pertencem à partida e acompanham save/rollback.
default rw_player_owned = False
default rw_player_reward_offered = False
default rw_player_found = []
default rw_player_save = _RWPlayerSave()
default rw_player_selected = None
default rw_player_silence = None
# Dica de primeiro uso: vale para o aparelho, não para uma partida.
default persistent.rw_player_dica_vista = False

init 21 python:
    # Um load reexecuta a última interação, inclusive a saída de um favor.
    # Preserve só a coleção decodificada até o save, sem reter o estado da cena.
    class _RWPlayerSave(NoRollback):
        tracks = None

        def __getstate__(self):
            return {"tracks": tuple(store.rw_player_found)}

    def rw_player_restore():
        if store.rw_player_save.tracks is not None:
            store.rw_player_found = list(store.rw_player_save.tracks)
            store.rw_player_save.tracks = None

    config.after_load_callbacks.append(rw_player_restore)

    def rw_player_reward_available():
        # Também permite reclamar a recompensa em saves anteriores à atualização.
        return (not store.rw_player_owned and
                any(r.get("concluido") for f, r in store.favores_dados.items() if f not in FAVORES_SO_LEMBRANCA))

    def rw_player_receive():
        if not rw_player_reward_available():
            return False
        store.rw_player_owned = True
        rw_app_apresentar("primeiro_favor", cel_rota(), cel_semana())
        renpy.retain_after_load()
        # Só no resgate efetivo: a posse impede um segundo True, e o aviso
        # ignora skip e rollback.
        rw_audio_ui("reward_object", 2)
        return True

    def rw_player_liberar_fila_web(destino):
        # O WebAudio pode manter o buffer anterior tocando após a troca.
        # Na escolha explícita, esvazia a fila antes de o roteiro enfileirar a nova faixa.
        if store.rw_player_selected != destino and renpy.variant("web"):
            rw_audio_music_stop(fadeout=0)
            renpy.music.pump()

    def rw_player_select(key):
        if not store.rw_player_owned:
            return False
        if key is not None and (key not in store.rw_player_found or key == "menu" or key not in RW_AUDIO_ASSETS["music"]):
            return False
        rw_player_liberar_fila_web(key)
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

    def rw_player_inicio_confirmado():
        # get_playing pode devolver só uma entrada enfileirada (na web, ainda
        # baixando). Canal sem pausa e posição positiva confirmam que o
        # decodificador iniciou, mesmo com mixer mudo.
        if renpy.music.get_pause(channel="music"):
            return None
        position = renpy.music.get_pos(channel="music")
        if position is None or position <= 0:
            return None
        return renpy.music.get_playing(channel="music")

    def rw_player_observe():
        if store.main_menu or not rw_audio_allowed():
            return
        playing = rw_player_inicio_confirmado()
        if playing is None:
            return
        for key, path in RW_AUDIO_ASSETS["music"].items():
            if key != "menu" and path == playing and key not in store.rw_player_found:
                # O callback pode rodar durante um return. Reter o estado inteiro
                # faria o load reentrar na chamada sem as variáveis locais dela.
                store.rw_player_found = store.rw_player_found + [key]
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

    def rw_player_faixas():
        # Filtra antes de decidir se a lista está vazia: um save antigo só com
        # chaves que saíram do manifesto mostra o aviso de coleção vazia.
        music = RW_AUDIO_ASSETS["music"]
        return [k for k in store.rw_player_found if k != "menu" and k in music]

    def rw_player_escolhida():
        key = store.rw_player_selected
        return key if key in rw_player_faixas() else None

    def rw_player_familia(key):
        return RW_PLAYER_FAMILIAS[RW_PLAYER_FAMILIA_DE.get(key, "caminho")]

    def rw_player_capa(key):
        return rw_player_familia(key)["capa"]

    def rw_player_linha(key):
        return __(rw_player_familia(key)["linha"])

    def rw_player_inicio_visor():
        faixas = rw_player_faixas()
        if not faixas:
            return None
        escolhida = rw_player_escolhida()
        if escolhida:
            return escolhida
        tocando = renpy.music.get_playing(channel="music")
        for key in faixas:
            if RW_AUDIO_ASSETS["music"][key] == tocando:
                return key
        return faixas[0]

    def rw_player_vizinha(key, passo):
        faixas = rw_player_faixas()
        if key not in faixas:
            return None
        i = faixas.index(key) + passo
        return faixas[i] if 0 <= i < len(faixas) else None

    def rw_player_mudo():
        prefs = renpy.store._preferences
        return any(prefs.get_mute(m) or prefs.get_volume(m) <= 0 for m in ("main", "music"))

    def rw_player_estado(key):
        """Estado do que se ouve, lido do canal, não da intenção."""
        if key is None:
            return __("Nenhuma música encontrada ainda.")
        # "Tocando" só com início confirmado; na fila ainda é "aguardando".
        tocando = rw_player_inicio_confirmado()
        na_fila = renpy.music.get_playing(channel="music")
        caminho = RW_AUDIO_ASSETS["music"][key]
        if key == rw_player_escolhida():
            if tocando == caminho:
                estado = __("Tocando agora. Escolhida até o fim do dia.")
            elif na_fila is None:
                estado = __("Escolhida até o fim do dia. A cena está em silêncio agora; a música volta depois.")
            else:
                estado = __("Escolhida até o fim do dia. Aguardando o áudio.")
        elif tocando == caminho:
            estado = __("Tocando agora na trilha da história.")
        else:
            estado = __("Na coleção. Tocar põe esta música no lugar da trilha.")
        if rw_player_mudo():
            estado += " " + __("Música no mudo nas preferências.")
        return estado

    def rw_player_tocar(key):
        # Gesto do aparelho: escolhe, toca e encerra a dica de primeiro uso.
        if key != store.rw_player_selected and rw_player_select(key):
            rw_audio_ui("ui_toggle_on")
        persistent.rw_player_dica_vista = True

    def rw_player_soltar():
        if store.rw_player_selected is not None and rw_player_select(None):
            rw_audio_ui("ui_toggle_off")

    def rw_player_devolver_roteiro():
        # Contrato com o quarto do epílogo: ao seguir, a trilha volta a ser do
        # roteiro. A coleção e a posse ficam como estão.
        rw_player_liberar_fila_web(None)
        store.rw_player_selected = None
        store.rw_player_silence = None
        store.rw_audio_context = None
        rw_audio_tick()

    def rw_player_atualizar():
        # Timer da tela: só redesenha quando o canal ou o mudo mudam, para
        # não roubar foco nem repetir teclas.
        global _rw_player_ultimo
        atual = (rw_player_inicio_confirmado(), renpy.music.get_playing(channel="music"), rw_player_mudo())
        if atual != _rw_player_ultimo:
            _rw_player_ultimo = atual
            renpy.restart_interaction()

    # O mute continua silencioso, mas não para o decodificador: isso permite
    # confirmar o início e manter a coleção mesmo sem escuta audível.
    _rw_player_ultimo = None
    renpy.music.register_channel("music", mixer="music", loop=True, stop_on_mute=False)
    config.periodic_callbacks.append(rw_player_observe)
