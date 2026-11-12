# Arquivos escolhidos da produção local. Nenhum modelo roda junto do jogo.
default rw_audio_label = ""
default rw_audio_context = None
default rw_audio_legacy_seen = None
default rw_audio_in_transit = False
default rw_audio_last_voice = None
default rw_audio_line = 0
default rw_audio_voice_line = -10
default rw_audio_voice_lines = {}
default rw_audio_screens = None
default rw_audio_achievements = None

init 20 python:
    import json as _rw_audio_json
    import re as _rw_audio_re
    import time as _rw_audio_time

    RW_AUDIO = _rw_audio_json.loads(renpy.file("data/audio_local.json").read().decode("utf-8"))
    RW_AUDIO_ASSETS = RW_AUDIO["assets"]
    RW_AUDIO_CUES = _rw_audio_json.loads(renpy.file("data/audio_voice_cues.json").read().decode("utf-8"))
    RW_AUDIO_LOG = []
    _rw_audio_ui_time = -10.0
    _rw_audio_ui_priority = 0
    _rw_audio_duck = False
    _rw_audio_voice_time = -10.0

    def rw_audio_log(kind, value):
        RW_AUDIO_LOG.append((kind, value))
        del RW_AUDIO_LOG[:-200]

    def rw_audio_allowed():
        return not renpy.is_skipping() and not renpy.in_rollback()

    def rw_audio_ui(name, priority=1):
        global _rw_audio_ui_time, _rw_audio_ui_priority
        if not rw_audio_allowed():
            return False
        path = RW_AUDIO_ASSETS["ui"].get(name)
        if not path:
            return False
        now = _rw_audio_time.monotonic()
        if now - _rw_audio_ui_time < .22 and priority <= _rw_audio_ui_priority:
            return False
        _rw_audio_ui_time, _rw_audio_ui_priority = now, priority
        renpy.music.play(path, channel="rw_notice", loop=False, relative_volume=.7)
        rw_audio_log("ui", name)
        return True

    def rw_audio_reaction(text):
        text = _rw_audio_re.sub(r"\{[^}]*\}", "", text or "").strip()
        for pattern, reaction in (
            (r"^Uhum\b", "concordancia"), (r"^Aham\b", "concordancia_aham"),
            (r"^Hum\b", "duvida"), (r"^Ah!", "surpresa"),
            (r"^Ah(?:[, .]|$)", "percepcao"), (r"^Sim[,.!]", "sim"),
            (r"^Não[,.!]", "nao"), (r"^Certo[,.!]", "certo")):
            if _rw_audio_re.search(pattern, text, _rw_audio_re.I):
                return reaction
        return None

    def rw_audio_speak(cid, reaction):
        global _rw_audio_voice_time
        path = RW_AUDIO["voices"].get(cid, {}).get(reaction)
        if not path or not rw_audio_allowed():
            return False
        store.voice(path, tag=cid)
        _rw_audio_voice_time = _rw_audio_time.monotonic()
        rw_audio_log("voice", (cid, reaction))
        return True

    def rw_audio_cue(cid, text, filename):
        for cue in RW_AUDIO_CUES:
            if cid is not None and cid != cue["character"]:
                continue
            if not filename.replace("\\", "/").endswith(cue["source"].rsplit(":", 1)[0]):
                continue
            if text == renpy.substitute(cue["text"]):
                return cue["character"], cue["reaction"]
        return None

    def rw_audio_sfx(name):
        path = RW_AUDIO_ASSETS["sfx"].get(name)
        if path and rw_audio_allowed():
            renpy.sound.play(path, relative_volume=.65)
            rw_audio_log("sfx", name)

    def rw_audio_use(action, sound):
        result = action()
        if result:
            rw_audio_sfx(sound)
        return result

    def rw_audio_character(event, interact=True, what=None, rw_audio_character=None, **kwargs):
        if event != "begin" or not interact or not rw_audio_allowed():
            return
        cid = rw_audio_character
        text = _rw_audio_re.sub(r"\{[^}]*\}", "", what or "").strip()
        key = (renpy.get_filename_line(), cid, text)
        if store.rw_audio_last_voice == key:
            return
        store.rw_audio_last_voice = key
        store.rw_audio_line += 1
        # Risos descritos pelo narrador têm dono explícito; não inferir pelo
        # simples uso da palavra "risada" numa fala sobre outro momento.
        scripted = (
            ("Davi ri alto.", "st_mobile", "risada_aberta"),
            ("Tainá ri,", "st_mentora", "risada_aberta"),
            ("Ela ri primeiro e alisa o envelope.", "favor_iara", "risadinha"),
        )
        reaction = rw_audio_reaction(text) if cid else None
        for prefix, actor, gesture in scripted:
            if text.startswith(prefix):
                cid, reaction = actor, gesture
        if cid == "st_mentora" and text.startswith("Ah, assim não vale"):
            reaction = "risada_contida"
        if cid == "favor_bento" and text.startswith("Acho que o passeio dele tem capítulos"):
            reaction = "risada_curta"
        if text.startswith("Uma segunda pessoa olha para a própria mochila. A sala ri"):
            renpy.sound.play(RW_AUDIO_ASSETS["sfx"]["group_laugh_soft"], relative_volume=.6)
            rw_audio_log("sfx", "group_laugh_soft")
        if text.startswith("Vocês fazem duas composições. Quando alguém entra ao fundo"):
            rw_audio_ui("camera_shutter", 2)
        cue = rw_audio_cue(cid, text, renpy.get_filename_line()[0])
        if cue:
            cid, reaction = cue
        # Pessoas diferentes podem responder com um gesto na linha seguinte.
        # Ao avançar o texto, o canal nativo encerra/substitui a voz anterior.
        last = store.rw_audio_voice_lines.get(cid, -10)
        if reaction:
            if store.rw_audio_line - last < 3:
                rw_audio_log("voice_suppressed", (cid, reaction, "person_spacing"))
            elif rw_audio_speak(cid, reaction):
                store.rw_audio_voice_line = store.rw_audio_line
                store.rw_audio_voice_lines[cid] = store.rw_audio_line

    def rw_audio_label(name, abnormal):
        if name == "creditos_finais" or name.startswith(("scene_", "st_", "co_", "im_", "agenda_", "favor_", "joice_")):
            store.rw_audio_label = name

    def rw_audio_resolve(bg, route, label, stage=None, cinema=None):
        binding = RW_AUDIO["bindings"].get(bg)
        if not binding:
            return None
        music = binding["route_music"].get(route) or binding["music"]
        ambience = binding["ambience"]
        detail = None
        if bg == "bg escritorio_medica" and route == "saude":
            music = RW_AUDIO_ASSETS["music"]["saude_escuta"]
        if bg.startswith("bg escritorio_interior"):
            music = RW_AUDIO_ASSETS["music"][{"saude":"saude_escritorio", "startup":"startup", "corporativo":"corporativo"}.get(route, "saude_escritorio")]
        if route == "saude" and label.startswith("scene_6_entrevista"):
            music = RW_AUDIO_ASSETS["music"]["saude_escuta"]
        if label.startswith(("scene_10_criacao", "scene_12_especificacao", "scene_14_discussao", "scene_17_tarde", "scene_18_codificacao", "scene_18_2_codificacao", "scene_19_testes", "st_06_classificacao", "st_11_inspecao", "st_13_arquitetura", "st_16_codificacao", "st_17_testes")) and bg.startswith(("bg escritorio_interior", "bg startup_coworking")):
            music = RW_AUDIO_ASSETS["music"]["estudo"]
        if bg.startswith("bg campus_") and "noite" in bg:
            music = RW_AUDIO_ASSETS["music"].get("campus_noite", music)
        if label.startswith("scene_epilogo") and bg != "bg creditos":
            music = RW_AUDIO_ASSETS["music"]["epilogo_reflexivo"]
        if bg == "bg demo_day_auditorio":
            music = RW_AUDIO_ASSETS["music"]["startup_apresentacao"]
        if bg == "bg escritorio_interior_festa":
            ambience = RW_AUDIO_ASSETS["ambience"]["office_gathering"]
        if route == "corporativo" and bg in ("bg central_atendimento_noite", "bg escritorio_interior_noite"):
            music = RW_AUDIO_ASSETS["music"]["corporativo_plantao"]
        if label.startswith("favor_historia_prova") and stage == "evento":
            music = None
        if label.startswith("favor_historia_varal_chuva") or "favor_aterro_abrigo" in bg:
            ambience = RW_AUDIO_ASSETS["ambience"]["after_rain_shelter"]
        if label.startswith("favor_historia_cineclube") and stage == "evento" and cinema != "roda":
            music = None
        if "favor_cine_sala_escura" in bg and cinema != "roda" and label.startswith("favor_historia_cineclube") and stage == "evento":
            detail = RW_AUDIO_ASSETS["ambience"]["projector_loop"]
            music = None
        if bg == "bg joice_casa_chuva":
            detail = RW_AUDIO_ASSETS["ambience"]["chuva_janela"]
        # Jardim nublado e abrigo depois da chuva não recebem temporal por cor.
        return music, ambience, detail

    def rw_audio_tick():
        if not hasattr(store, "rw_audio_context"):
            return
        if getattr(store, "main_menu", False):
            for channel in ("rw_ambience", "rw_atmosphere", "rw_travel"):
                if renpy.music.get_playing(channel=channel):
                    renpy.music.stop(channel=channel, fadeout=.4)
            store.rw_audio_context = None
            return
        if store.rw_audio_in_transit:
            return
        attrs = renpy.get_attributes("bg", layer="master")
        bg = "bg " + " ".join(attrs) if attrs else None
        route = current_route()
        label = store.rw_audio_label
        # Retornar de uma subrotina não dispara label_callback no chamador.
        # O arquivo do statement restaura a fase narrativa da campanha.
        source = renpy.get_filename_line()[0].replace("\\", "/").rsplit("/", 1)[-1].removesuffix(".rpy")
        if source.startswith(("scene_", "st_", "co_")):
            label = source
        stage = getattr(store, "etapa", None)
        cinema = favor_historia_valor("cineclube", "formato")
        context = (bg, route, label, stage, cinema)
        resolved = rw_audio_resolve(bg, route, label, stage, cinema)
        if resolved:
            music, ambience, detail = resolved
            changed = context != store.rw_audio_context
            playing = renpy.music.get_playing()
            legacy = playing if playing in RW_AUDIO["legacy_music"] else None
            replace_legacy = legacy is not None and legacy != store.rw_audio_legacy_seen
            store.rw_audio_legacy_seen = legacy
            if changed or replace_legacy:
                if music:
                    renpy.music.play(music, fadeout=1., fadein=1., if_changed=True)
                else:
                    renpy.music.stop(fadeout=.6)
                rw_audio_log("context", context)
            if changed:
                renpy.music.play(ambience, channel="rw_ambience", fadeout=.4, fadein=.7, if_changed=True)
                if detail:
                    renpy.music.play(detail, channel="rw_atmosphere", fadeout=.5, fadein=1., if_changed=True)
                elif renpy.music.get_playing(channel="rw_atmosphere"):
                    renpy.music.stop(channel="rw_atmosphere", fadeout=.6)
            store.rw_audio_context = context
        screens = tuple(name for name in ("inventory_screen", "notebook_registros", "im_mapa", "objeto_uso") if renpy.get_screen(name))
        previous = store.rw_audio_screens
        store.rw_audio_screens = screens
        if previous is not None and rw_audio_allowed():
            for screen, opening, closing in (("inventory_screen", "bag_open", "bag_close"), ("notebook_registros", "notebook_open", "notebook_close"), ("im_mapa", "map_open", "map_close"), ("objeto_uso", "item_inspect", "ui_back")):
                if (screen in screens) != (screen in previous):
                    rw_audio_ui(opening if screen in screens else closing)
        achievements = set(getattr(store, "hud_conquistas_vistas", None) or ())
        if store.rw_audio_achievements is not None and achievements - store.rw_audio_achievements:
            rw_audio_ui("achievement_unlocked", 3)
        store.rw_audio_achievements = achievements

    def rw_audio_volumes():
        global _rw_audio_duck
        if not hasattr(store, "rw_audio_context"):
            return
        speaking = bool(renpy.music.get_playing(channel="voice")) or _rw_audio_time.monotonic() - _rw_audio_voice_time < .15
        if speaking == _rw_audio_duck:
            return
        _rw_audio_duck = speaking
        renpy.music.set_volume(.24 if speaking else .55, delay=.18 if speaking else .6)
        renpy.music.set_volume(.30 if speaking else .55, delay=.18 if speaking else .6, channel="rw_ambience")
        renpy.music.set_volume(.15 if speaking else .3, delay=.18 if speaking else .6, channel="rw_atmosphere")

    def rw_audio_after_load():
        store.rw_audio_screens = None
        store.rw_audio_context = None
        store.rw_audio_legacy_seen = None

    def rw_audio_favor(event, favor_id, item_id):
        # Aceite/conclusão já saem do mutador; não duplicar pelo observador.
        cue = {"atualizado":"favor_update", "recebido":"item_receive", "emprestado":"item_lend", "devolvido":"item_return", "entregue":"reward_object"}.get(event)
        if cue:
            rw_audio_ui(cue, 3 if event in ("aceito", "concluido") else 2)

    def rw_audio_energy(before, after, reason):
        if before != after:
            rw_audio_ui("ui_toggle_on" if after > before else "ui_toggle_off")

    def rw_audio_contact(cid):
        rw_audio_ui("contact_unlocked", 2)

    def rw_audio_item(item):
        rw_audio_ui("item_receive", 2)

    def rw_audio_transport(desl):
        store.rw_audio_in_transit = True
        store.rw_audio_context = None
        for channel in ("rw_ambience", "rw_atmosphere"):
            renpy.music.stop(channel=channel, fadeout=.3)
        rw_audio_ui("travel_depart")
        path = desl.get("som")
        if path and rw_audio_allowed():
            renpy.music.play(path, channel="rw_travel", fadein=.25, relative_volume=desl.get("volume", .6))
            rw_audio_log("travel", path)

    def rw_audio_transport_stop():
        store.rw_audio_in_transit = False
        store.rw_audio_context = None
        renpy.music.stop(channel="rw_travel", fadeout=.3)
        rw_audio_ui("travel_arrive")

    def rw_audio_filename(filename):
        # Esta callback roda no áudio: só leitura de dados estáticos, sem store.
        return RW_AUDIO["legacy_sfx"].get(filename, filename)

    _rw_audio_say_previous = config.say_arguments_callback
    def rw_audio_say_arguments(who, *args, **kwargs):
        if _rw_audio_say_previous:
            args, kwargs = _rw_audio_say_previous(who, *args, **kwargs)
        if isinstance(who, str):
            cid = RW_AUDIO["literal_speakers"].get(who)
            if cid:
                kwargs["cb_rw_audio_character"] = cid
                kwargs["voice_tag"] = cid
        return args, kwargs

    # Registro após os dados e ouvintes visuais já existentes.
    for _rw_ch in ("rw_ambience", "rw_atmosphere", "rw_travel"):
        renpy.music.register_channel(_rw_ch, mixer="sfx", loop=True)
    renpy.music.register_channel("rw_ui", mixer="sfx", loop=False)
    renpy.music.register_channel("rw_notice", mixer="sfx", loop=False)
    config.play_channel = "rw_ui"
    style.button.activate_sound = RW_AUDIO_ASSETS["ui"]["ui_confirm"]
    style.button.hover_sound = RW_AUDIO_ASSETS["ui"]["ui_focus"]
    config.audio_filename_callback = rw_audio_filename
    config.say_arguments_callback = rw_audio_say_arguments
    config.main_menu_music = RW_AUDIO_ASSETS["music"]["menu"]
    config.all_character_callbacks.append(rw_audio_character)
    config.label_callbacks.append(rw_audio_label)
    config.interact_callbacks.append(rw_audio_tick)
    config.periodic_callbacks.append(rw_audio_volumes)
    config.after_load_callbacks.append(rw_audio_after_load)
    FAVORES_EVENTOS.append(rw_audio_favor)
    ENERGIA_EVENTOS.append(rw_audio_energy)
    CONTATO_EVENTOS.append(rw_audio_contact)
    INVENTARIO_EVENTOS.append(rw_audio_item)
    for _rw_cid in RW_AUDIO["voices"]:
        _rw_obj = getattr(store, _rw_cid, None)
        if isinstance(_rw_obj, renpy.character.ADVCharacter):
            _rw_obj.cb_args["rw_audio_character"] = _rw_cid
            _rw_obj.voice_tag = _rw_cid
    for _rw_meio, _rw_family in (("onibus", "onibus"), ("metro", "metro"), ("elevador", None), ("campus", None), ("escada", None), ("calcada", None)):
        MAPA_MEIOS[_rw_meio]["som"] = RW_AUDIO_ASSETS["ambience"][_rw_family] if _rw_family else RW_AUDIO_ASSETS["sfx"][{"elevador":"elevator_move", "campus":"walk_campus", "escada":"walk_stairs", "calcada":"walk_sidewalk"}[_rw_meio]]
    renpy.music.set_volume(.55)
    renpy.music.set_volume(.55, channel="rw_ambience")
    renpy.music.set_volume(.3, channel="rw_atmosphere")
