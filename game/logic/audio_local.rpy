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
default rw_audio_moment = None
default rw_audio_music_gain = .55
default rw_audio_activity = False
default rw_audio_activity_before = False
default rw_audio_projection = False
default rw_audio_story = None
default rw_audio_inferred_line = -10

init 20 python:
    import json as _rw_audio_json
    import re as _rw_audio_re
    import time as _rw_audio_time
    import collections as _rw_audio_collections

    RW_AUDIO = _rw_audio_json.loads(renpy.file("data/audio_local.json").read().decode("utf-8"))
    # Plano próximo da mesma sala: usa o som dela (lista em cenas_saude.rpy).
    RW_AUDIO["planos"] = RW_AUDIO_PLANOS
    for _plano, _sala in RW_AUDIO_PLANOS.items():
        RW_AUDIO["bindings"].setdefault(_plano, RW_AUDIO["bindings"][_sala])
    RW_AUDIO_ASSETS = RW_AUDIO["assets"]
    RW_AUDIO_CUES = _rw_audio_json.loads(renpy.file("data/audio_voice_cues.json").read().decode("utf-8"))
    RW_AUDIO_SFX_CUES = _rw_audio_json.loads(renpy.file("data/audio_sfx_cues.json").read().decode("utf-8"))
    RW_AUDIO_TRANSITION_CUES = _rw_audio_json.loads(renpy.file("data/audio_transition_cues.json").read().decode("utf-8"))
    RW_AUDIO_RULES = _rw_audio_json.loads(renpy.file("data/audio_voice_rules.json").read().decode("utf-8"))
    _rw_audio_rule_rx = [(rule, _rw_audio_re.compile(rule["pattern"], _rw_audio_re.I)) for rule in RW_AUDIO_RULES["rules"]]
    # Alternância só da apresentação: não entra em save e reinicia com a partida.
    _rw_audio_turns = {}
    _rw_audio_feedback_state = {"key": None, "time": -10.0}
    # Avisos pedidos a rw_notice, na ordem do canal: o primeiro é o que toca.
    # Só apresentação, fora do save e do rollback. É conferido com o que o SDK
    # diz estar tocando antes de cada decisão (_rw_audio_notice_sincronizar).
    _rw_audio_notice_fila = _rw_audio_collections.deque()
    # Som que o último play() de rw_notice interrompeu, enquanto o SDK o informa.
    _rw_audio_notice_cortado = [None]
    RW_AUDIO_LOG = []
    _rw_audio_ui_time = -10.0
    _rw_audio_ui_priority = 0
    _rw_audio_duck = False
    _rw_audio_mix = None

    def rw_audio_log(kind, value):
        RW_AUDIO_LOG.append((kind, value))
        del RW_AUDIO_LOG[:-200]

    def rw_audio_allowed():
        return not renpy.is_skipping() and not renpy.in_rollback()

    def _rw_audio_notice_sincronizar():
        """Descarta do registro o que rw_notice já tocou ou parou; devolve o
        que o SDK informa estar tocando.

        Usa só renpy.music.get_playing: o que tocou antes do som corrente saiu
        do canal; canal parado (fim da fila, rollback, load ou mudo, que o SDK
        para) não tem nada pendente. Um aviso desfeito por rollback, portanto,
        não volta. Se o mesmo arquivo aparece duas vezes, vale o primeiro:
        no pior caso um ganho se repete, nunca some.
        """
        fila = _rw_audio_notice_fila
        tocando = renpy.music.get_playing(channel="rw_notice")
        # Logo depois de play(), o SDK ainda informa o som cortado enquanto
        # dura o fade (config.fadeout_audio); o registro já começa no novo.
        if tocando is not None and tocando == _rw_audio_notice_cortado[0]:
            return tocando
        _rw_audio_notice_cortado[0] = None
        caminhos = [item["path"] for item in fila]
        if tocando not in caminhos:
            fila.clear()
            return tocando
        for _ in range(caminhos.index(tocando)):
            fila.popleft()
        return tocando

    def _rw_audio_notice(path, priority, kind, name, volume):
        """Único ponto que decide tocar, enfileirar ou descartar em rw_notice.

        Vale para avisos de interface e para eventos semânticos. Som de
        prioridade maior tocando não é cortado; dentro de 0,22 s, uma rajada
        de prioridade igual ou menor também não corta o anterior. Nesses dois
        casos, ganhos (prioridade >= 2) esperam no fim da fila e toques de foco
        ou confirmação (prioridade 1) são descartados.
        """
        global _rw_audio_ui_time, _rw_audio_ui_priority
        now = _rw_audio_time.monotonic()
        tocando = _rw_audio_notice_sincronizar()
        fila = _rw_audio_notice_fila
        busy = bool(fila) and priority < fila[0]["priority"]
        burst = now - _rw_audio_ui_time < .22 and priority <= _rw_audio_ui_priority
        aviso = {"path": path, "volume": volume, "name": name, "priority": priority}
        if busy or burst:
            if priority < 2:
                rw_audio_log(kind + "_suppressed", (name, "masked" if busy else "debounce"))
                return False
            # clear_queue=False: o padrão do SDK apagaria o que outra interação
            # já tinha enfileirado.
            renpy.music.queue(path, channel="rw_notice", loop=False, clear_queue=False, relative_volume=volume)
            fila.append(aviso)
            rw_audio_log(kind + "_queued", name)
            return True
        # play() do SDK interrompe o som atual e esvazia a fila do canal. Ganhos
        # (prioridade >= 2) ainda não iniciados voltam depois deste som, na ordem
        # original. O ganho interrompido (o primeiro do registro) volta do início
        # só se perdeu para uma prioridade maior; trocado por um par, não se repete.
        voltam = [item for i, item in enumerate(fila)
                  if item["priority"] >= 2 and (i > 0 or item["priority"] < priority)]
        fila.clear()
        _rw_audio_notice_cortado[0] = tocando
        renpy.music.play(path, channel="rw_notice", loop=False, relative_volume=volume)
        fila.append(aviso)
        for item in voltam:
            renpy.music.queue(item["path"], channel="rw_notice", loop=False, clear_queue=False, relative_volume=item["volume"])
            fila.append(item)
        if voltam:
            rw_audio_log("notice_requeued", [item["name"] for item in voltam])
        _rw_audio_ui_time, _rw_audio_ui_priority = now, priority
        rw_audio_log(kind, name)
        return True

    def _rw_audio_notice_limpar():
        """Esquece a apresentação de rw_notice: registro, som cortado, rajada e
        repetição. Para quando o que ela guardava foi desfeito (load, rollback).
        """
        global _rw_audio_ui_time, _rw_audio_ui_priority
        _rw_audio_notice_fila.clear()
        _rw_audio_notice_cortado[0] = None
        _rw_audio_ui_time, _rw_audio_ui_priority = -10.0, 0
        _rw_audio_feedback_state.update(key=None, time=-10.0)

    def _rw_audio_notice_ao_interagir():
        # Interação começando em rollback: os avisos do registro foram desfeitos.
        # O SDK só os tira do canal com fade, e enquanto isso ainda os informa;
        # o decisor fica mudo durante o rollback (rw_audio_allowed).
        if renpy.in_rollback():
            _rw_audio_notice_limpar()

    def rw_audio_ui(name, priority=1):
        if not rw_audio_allowed():
            return False
        path = RW_AUDIO_ASSETS["ui"].get(name)
        if not path:
            return False
        return _rw_audio_notice(path, priority, "ui", name, .7)

    def rw_audio_feedback(evento):
        """Som de um evento semântico real (resultado, item, mensagem, missão).

        Dono do retorno chama uma vez no ponto da mutação/resultado. Não
        registra acerto, posse, tempo ou amizade. Ordem de prioridade:
        resultado > conclusão/apoio > item/registro/mensagem > confirmação.
        Repetir o último evento aceito na mesma fala em até 1 s não toca outro som.
        Evento fora da tabela devolve None, para o chamador poder usar outro som.
        """
        spec = RW_AUDIO.get("feedback", {}).get(evento)
        if not spec:
            rw_audio_log("feedback_unknown", evento)
            return None
        if not rw_audio_allowed():
            return False
        path = RW_AUDIO_ASSETS["ui"].get(spec["asset"])
        if not path:
            return False
        now = _rw_audio_time.monotonic()
        state = _rw_audio_feedback_state
        key = (evento, renpy.get_filename_line())
        if key == state["key"] and now - state["time"] < 1.0:
            rw_audio_log("feedback_suppressed", (evento, "duplicate"))
            return False
        aceito = _rw_audio_notice(path, spec.get("priority", 1), "feedback", evento, .75)
        # Uma confirmação descartada não libera a repetição do resultado da mesma fala.
        if aceito:
            state["key"], state["time"] = key, now
        return aceito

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

    def _rw_audio_turn(key, size):
        turn = _rw_audio_turns.get(key, 0)
        _rw_audio_turns[key] = turn + 1
        return turn % size

    def rw_audio_voice_file(cid, reaction):
        # Takes reais do banco alternam por pessoa e reação; o primeiro é
        # sempre o preferido. Desligado até a escuta dos segundos takes.
        options = RW_AUDIO.get("voice_variants", {}).get(cid, {}).get(reaction)
        if options and RW_AUDIO.get("voice_variants_ativas"):
            return options[_rw_audio_turn(("voice", cid, reaction), len(options))]
        return RW_AUDIO["voices"].get(cid, {}).get(reaction)

    def rw_audio_speak(cid, reaction):
        if not persistent.rw_reacoes_curtas:
            return False
        if not RW_AUDIO["voices"].get(cid, {}).get(reaction) or not rw_audio_allowed():
            return False
        path = rw_audio_voice_file(cid, reaction)
        store.voice(path, tag=cid)
        rw_audio_log("voice", (cid, reaction))
        rw_audio_log("voice_file", path)
        return True

    def rw_audio_voice_silenced():
        """Silêncio dirigido: atividade, leitura de documento e tensão."""
        if getattr(store, "rw_audio_activity", False):
            return "activity"
        directed = getattr(store, "rw_audio_moment", None)
        if directed and directed[1] in RW_AUDIO_RULES["silent_moments"]:
            return "moment"
        for name in RW_AUDIO_RULES["silent_screens"]:
            if renpy.get_screen(name):
                return "screen"
        return None

    def rw_audio_inferred(cid, text):
        """Gesto pelo sentido da abertura da fala (dados em audio_voice_rules.json)."""
        if text.startswith(tuple(RW_AUDIO_RULES["skip_prefixes"])):
            return None
        for rule, rx in _rw_audio_rule_rx:
            if rx.search(text):
                options = [r for r in rule["reactions"] if r in RW_AUDIO["voices"].get(cid, {})]
                if not options:
                    return None
                silenced = rw_audio_voice_silenced()
                if silenced:
                    rw_audio_log("voice_suppressed", (cid, rule["id"], silenced))
                    return None
                return options[_rw_audio_turn(("rule", cid, rule["id"]), len(options))]
        return None

    def rw_audio_cue(cid, text, filename):
        for cue in RW_AUDIO_CUES:
            if cid is not None and cid != cue["character"]:
                continue
            if not filename.replace("\\", "/").endswith(cue["source"].rsplit(":", 1)[0]):
                continue
            if text == renpy.substitute(cue["text"]):
                return cue["character"], cue["reaction"]
        return None

    def rw_audio_sfx(name, volume=.65):
        path = RW_AUDIO_ASSETS["sfx"].get(name)
        if path and rw_audio_allowed():
            renpy.sound.play(path, relative_volume=volume)
            rw_audio_log("sfx", name)

    def rw_audio_gesto(name, volume=.55, trecho=""):
        if rw_audio_allowed():
            store._rw_gesto_fundo = rw_audio_background()
            renpy.music.play(trecho + RW_AUDIO_ASSETS["sfx"][name], channel="rw_gesto", relative_volume=volume)
            rw_audio_log("sfx", name)

    def rw_audio_chamada(teste=False):
        """Ligação recebida: vibra sempre; toca só se a pessoa ligou o toque em Preferências."""
        if not (teste or rw_audio_allowed()):
            return
        renpy.music.play(RW_AUDIO_ASSETS["sfx"]["cell_vibration"], channel="sound", loop=False)
        if persistent.rw_toque_celular:
            renpy.music.queue(RW_AUDIO_ASSETS["sfx"]["phone_ring_soft"], channel="sound", loop=False)
        rw_audio_log("chamada", bool(persistent.rw_toque_celular))

    def rw_audio_use(action, sound):
        result = action()
        if result:
            rw_audio_sfx(sound)
        return result

    def rw_audio_scene_sfx(cid, text, filename):
        if not rw_audio_allowed():
            return False
        for cue in RW_AUDIO_SFX_CUES:
            if cid != cue["character"]:
                continue
            if not filename.replace("\\", "/").endswith(cue["source"].rsplit(":", 1)[0]):
                continue
            if text != renpy.substitute(cue["text"]):
                continue
            renpy.sound.play(RW_AUDIO_ASSETS["sfx"][cue["sfx"]], relative_volume=cue.get("volume", .5))
            rw_audio_log("sfx", cue["sfx"])
            return True
        return False

    def rw_audio_scene_transition(cid, text, filename):
        if not rw_audio_allowed():
            return
        for cue in RW_AUDIO_TRANSITION_CUES:
            if cid != cue["character"] or not filename.replace("\\", "/").endswith(cue["source"].rsplit(":", 1)[0]):
                continue
            if text != renpy.substitute(cue["text"]):
                continue
            rw_audio_ui("travel_arrive")
            rw_audio_log("transition", cue["event"])
            return

    def rw_audio_fim_do_dia():
        """A semana fecha: o toque de fim do dia, e a música e o lugar silenciam."""
        rw_audio_feedback("fim_dia")
        rw_player_pause(end_day=True)
        for channel in ("rw_ambience", "rw_atmosphere"):
            renpy.music.stop(channel=channel, fadeout=1.)

    def rw_audio_character(event, interact=True, what=None, rw_audio_character=None, **kwargs):
        if event != "begin" or not interact or not rw_audio_allowed():
            return
        cid = rw_audio_character
        text = _rw_audio_re.sub(r"\{[^}]*\}", "", what or "").strip()
        key = (renpy.get_filename_line(), cid, text)
        # Ao fechar Objetos desta sala, a mesma fala volta por from_current.
        if store.rw_audio_last_voice == key:
            store._rw_voz_repetida = renpy.get_translation_identifier()
            return
        store._rw_voz_repetida = None
        store.rw_audio_last_voice = key
        store.rw_audio_line += 1
        # Efeitos narrados têm ação e fonte explícitas; não saem de getters/UI.
        rw_audio_scene_sfx(cid, text, renpy.get_filename_line()[0])
        rw_audio_scene_transition(cid, text, renpy.get_filename_line()[0])
        # Uma reação explícita no canal de voz teria prioridade sobre auto_voice.
        if _preferences.language is not None or rw_voz_auto(renpy.get_translation_identifier()):
            return
        reaction = rw_audio_reaction(text) if cid else None
        if cid == "st_mentora" and text.startswith("Ah, assim não vale"):
            reaction = "risada_contida"
        if cid == "favor_bento" and text.startswith("Acho que o passeio dele tem capítulos"):
            reaction = "risada_curta"
        cue = rw_audio_cue(cid, text, renpy.get_filename_line()[0])
        if cue:
            cid, reaction = cue
        inferred = False
        if not reaction and cid in RW_AUDIO["voices"]:
            reaction = rw_audio_inferred(cid, text)
            inferred = bool(reaction)
        # Pessoas diferentes podem responder com um gesto na linha seguinte.
        # Ao avançar o texto, o canal nativo encerra/substitui a voz anterior.
        last = store.rw_audio_voice_lines.get(cid, -10)
        if reaction:
            if store.rw_audio_line - last < RW_AUDIO_RULES["person_spacing_lines"]:
                rw_audio_log("voice_suppressed", (cid, reaction, "person_spacing"))
            elif inferred and store.rw_audio_line - store.rw_audio_inferred_line < RW_AUDIO_RULES["inferred_global_spacing_lines"]:
                # Inferência não vira ladainha: deixa espaço entre gestos automáticos.
                rw_audio_log("voice_suppressed", (cid, reaction, "global_spacing"))
            elif rw_audio_speak(cid, reaction):
                store.rw_audio_voice_line = store.rw_audio_line
                store.rw_audio_voice_lines[cid] = store.rw_audio_line
                if inferred:
                    store.rw_audio_inferred_line = store.rw_audio_line

    def rw_audio_label(name, abnormal):
        if name == "start":
            _rw_audio_turns.clear()
        # Helpers e labels locais não substituem a atividade do chamador.
        if name in ("favor_historia_convite", "favor_historia_presente", "favor_historia_acesso") or name.startswith(("sa_oficina_", "st_oficina_", "co_oficina_")):
            return
        if name == "creditos_finais" or name.startswith(("scene_", "st_", "co_", "im_", "agenda_", "favor_", "joice_")):
            owner = name.split(".", 1)[0]
            # Subrotinas do incidente continuam na mesma fase até a próxima deixa.
            if owner.startswith("co_16b_") or owner == "co_minijogo_porta_luz":
                owner = "co_16b_incidente"
            elif owner.startswith("st_16b_"):
                owner = "st_16b_duas_noites"
            if owner != store.rw_audio_label and owner.startswith(("scene_", "st_", "co_", "favor_historia_")):
                store.rw_audio_moment = None
            store.rw_audio_label = owner

    def rw_audio_story_label(filename, fallback):
        source = filename.replace("\\", "/")
        stem = source.rsplit("/", 1)[-1].removesuffix(".rpy")
        if "/story/intermissoes/" in source:
            return "im_intermissao"
        if "/story/" in source and stem.startswith(("scene_", "st_", "co_")):
            return stem
        stories = {
            "01_mostra": "mostra", "02_prova": "prova", "03_concurso_joice": "concurso_joice",
            "04_feira": "feira", "05_jantar": "jantar", "06_cineclube": "cineclube",
            "07_varal": "varal_chuva", "08_campus_avesso": "campus_avesso",
            "09_foto_joice": "foto_joice", "10_portfolio": "portfolio", "11_catalogo": "catalogo",
            "12_academia": "academia", "13_voluntariado": "voluntariado", "14_animais": "animais",
            "16_campeonato": "copa_aterro", "17_versoes_joice": "versoes_joice", "21_pagina_joice": "pagina_joice",
            "18_conta_sopa": "conta_sopa", "19_camisas": "camisas", "20_plaquinha": "plaquinha", "23_robo": "robo",
        }
        # O jardim é um arco próprio no mesmo arquivo da foto.
        if stem == "09_foto_joice" and fallback.startswith("favor_jardim_"):
            return fallback
        return "favor_historia_" + stories[stem] if stem in stories else fallback

    def rw_audio_direct(moment):
        # Dono explícito permite retomar a cena depois de um helper sem vazar
        # tensão para a intermissão ou para outro lugar.
        owner = getattr(store, "rw_audio_story", None) or rw_audio_story_label(renpy.get_filename_line()[0], store.rw_audio_label)
        store.rw_audio_moment = (owner, moment)

    def rw_audio_direction(bg, route, label, moment=None, activity=False, stage=None):
        # Atividade com tema próprio: rw_audio_activity traz o nome da música.
        if isinstance(activity, str):
            return activity, .22 if activity.startswith("rede_") else .4, 1.
        label = label.split(".", 1)[0]
        bg = bg or ""
        office = bg.startswith(("bg escritorio_interior", "bg startup_coworking", "bg startup_sala", "bg sala_reunioes", "bg compasso_escritorio", "bg casarao_reuniao", "bg torre_reuniao"))
        if label == "co_14_comemoracao" and bg in ("bg escritorio_interior_festa", "bg compasso_escritorio_festa") and moment == "silencio":
            return None, 0., .8
        # O momento pertence à cena inteira, inclusive nos planos de detalhe.
        if label == "scene_17b_resumos_ia":
            if activity:
                return "emily_agitada", .31, 1.2
            if moment == "revelacao":
                return None, 0., .8
            return "emily_calma", .35, 1.5
        if label == "st_16b_duas_noites":
            if activity:
                return "startup_tensao", .34, 1.2
            if moment == "problema":
                return "incidente_media", .32, 1.
            return "taina_calma", .38, 1.5
        if label == "co_16b_incidente":
            if bg == "bg cidade_metro_entrada_manha":
                return "metro", .37, 1.2
            if moment == "problema":
                return "incidente_agitada", .28, 1.
            if moment == "contido":
                return "incidente_media", .32, 1.2
            if moment == "recuperacao":
                return "incidente_calma", .34, 1.6
            return "valeria_agitada", .34, 1.2
        if activity and route in ("saude", "startup", "corporativo"):
            return route + "_foco", .4, 1.
        # Os MP3 da primeira edição têm masters mais altos. O ganho é por faixa.
        secondary = RW_AUDIO["secondary_music"].get(label)
        if secondary and bg.startswith(secondary["bg"]) and moment == secondary["moment"]:
            return secondary["path"], secondary["gain"], 1.4
        if label in ("scene_9_retorno_casa_sem2", "scene_13_retorno_casa_sem3") and bg.startswith("bg transito"):
            return "onibus", .38, 1.2
        if label == "scene_1_quarto" and bg.startswith("bg quarto_"):
            return "jogador_media", .41, 1.5
        if label in ("scene_2_escritorio", "st_01_chegada", "co_01_chegada") and office:
            return "jogador_agitada", .40, 1.5
        if (label.startswith("scene_epilogo") and bg != "bg creditos") or (
                label in ("scene_4_retorno_casa", "st_03_casa_sem1", "co_03_casa_sem1") and bg.startswith("bg quarto_")):
            return "jogador_calma", .38, 1.8
        if label in ("escolha_joice", "escolha_joice_noite"):
            return label.removeprefix("escolha_"), .42, 1.2
        if label == "joice_semana_5" and bg.startswith(("bg joice_casa_chuva", "bg joice_sofa_chuva")):
            return "joice_chuva", .32, 1.5
        if label.startswith("joice_semana_"):
            if label.startswith("joice_semana_5"):
                return "joice_calma", .29, 1.8
            if label == "joice_semana_8":
                return "joice_agitada", .30, 1.3
            return "joice_media", .40, 1.5
        if label == "encontro_atividade" and not bg.startswith("bg favor_cine_sala"):
            return "joice_media", .36, 1.5
        if label == "encontro_sim" and not bg.startswith("bg favor_cine_sala"):
            return "joice_calma", .32, 1.8
        # O ponto: só a rua até ela dar a deixa; o tema dela na espera e a valsa a partir do beijo.
        if label == "encontro_ponto":
            return {"espera": ("joice_ponto", .32, 2.5), "beijo": ("joice_valsa", .34, 2.5)}.get(moment, (None, 0., 2.5))
        if label == "encontro_ligacao":
            return ("joice_calma", .18, 2.5) if moment == "conversa" else (None, 0., 1.)
        if label in ("scene_3_reuniao_inicial", "scene_16_reuniao_gerenciamento") and office:
            return "emily_media", .4, 1.5
        if label == "scene_6_entrevista_stakeholders" and bg.startswith("bg escritorio_medica"):
            return "emily_calma", .35, 1.5
        if label in ("st_02_reuniao_ciclo", "st_15_gestao") and office:
            return "taina_media", .4, 1.5
        if label == "st_18_lancamento" and bg.startswith("bg demo_day_"):
            if moment == "palco":
                return "taina_agitada", .34, 1.5
            if moment == "resultado":
                return "epilogo_reflexivo", .38, 1.8
            return "startup_apresentacao", .44, 1.5
        if label == "co_05_entrevista" and office:
            return "valeria_calma", .36, 1.5
        if label in ("co_02_ciclo_legado", "co_15_gestao") and office:
            return "valeria_media", .40, 1.5
        if label == "co_17_testes_seguranca" and bg.startswith("bg central_atendimento"):
            return "valeria_agitada", .34, 1.2
        if moment == "social" and office:
            return {"saude": "saude_escritorio", "startup": "startup", "corporativo": "corporativo"}.get(route, "saude_escritorio"), .55, 1.5
        if label == "co_18_implantacao_avaliacao" and bg in ("bg central_atendimento_tarde", "bg torre_vertice_exterior_noite"):
            return "epilogo_reflexivo", .38, 1.8
        if label == "scene_21_avaliacao_final" and bg == "bg escritorio_medica":
            return "epilogo_reflexivo", .38, 1.8
        if bg in ("bg escritorio_interior_festa", "bg compasso_escritorio_festa") and route in ("saude", "corporativo"):
            return route + "_celebracao", .44, 1.5
        if label == "st_14_comemoracao" and bg == "bg startup_terraco_noite":
            return "startup_celebracao", .30 if moment == "conversa" else .44, 1.5
        if label == "scene_20_deploy_final" and office and moment == "celebracao":
            return "saude_celebracao", .44, 1.5
        if label in ("st_18_lancamento", "co_18_implantacao_avaliacao") and office:
            if moment == "problema":
                return route + "_tensao", .38, 1.2
            if label.startswith("co_") and moment != "recuperacao":
                return "corporativo_plantao", .4, 1.5
            return route + "_foco", .4, 1.5
        technical = {
            "saude": ("scene_5_preparacao_entrevista", "scene_7_avaliacao_requisitos", "scene_10_criacao_casos_uso", "scene_12_especificacao_requisitos", "scene_14_discussao_arquitetura", "scene_16_reuniao_gerenciamento", "scene_17_tarde_estudos_tecnicos", "scene_17b_resumos_ia", "scene_18_codificacao_implementacao", "scene_18_2_codificacao_final", "scene_19_testes_seguranca", "scene_20_deploy_final", "scene_21_avaliacao_final"),
            "startup": ("st_04_preparacao", "st_06_classificacao", "st_09_historias", "st_11_inspecao", "st_13_arquitetura", "st_15_gestao", "st_16_codificacao", "st_16b_duas_noites", "st_17_testes_seguranca"),
            "corporativo": ("co_02_ciclo_legado", "co_04_preparacao", "co_06_avaliacao", "co_09_historias", "co_11_inspecao", "co_13_arquitetura", "co_15_gestao", "co_16_codificacao", "co_16b_incidente", "co_17_testes_seguranca"),
        }
        if office and label in technical.get(route, ()) and not (route == "corporativo" and (bg or "").startswith("bg sala_reunioes")):
            return route + "_foco", .4, 1.5
        if route == "saude" and bg == "bg escritorio_medica":
            return "saude_escuta", .35, 1.5
        # Temas próprios ficam na atividade; a visita livre segue o lugar.
        # A faixa original da Copa é a média. Nas outras quatro famílias é a calma.
        stories = {
            "mostra": ("favor_helena", .45), "prova": ("favor_helena", .35),
            "concurso_joice": ("joice_media", .45), "campus_avesso": ("favor_joice", .40),
            "foto_joice": ("joice_media", .35), "versoes_joice": ("joice_media", .40), "pagina_joice": ("joice_media", .40), "feira": ("favor_feira", .50),
            "jantar": ("favor_jantar", .45), "cineclube": ("favor_cineclube", .45),
            "varal_chuva": ("favor_varal", .45), "portfolio": ("favor_nara", .45),
            "catalogo": ("favor_sergio", .45), "academia": ("favor_academia", .45),
            "voluntariado": ("favor_voluntariado", .45), "animais": ("favor_animais", .45),
            "copa_aterro": ("favor_campeonato", .45),
            "conta_sopa": ("favor_jantar", .45), "camisas": ("favor_campeonato", .45), "plaquinha": ("favor_animais", .45),
            "robo": ("favor_voluntariado", .45),
        }
        story = label.removeprefix("favor_historia_").removesuffix("_cena") if label.startswith("favor_historia_") else None
        if story in stories:
            family, gain = stories[story]
            if stage in ("preparar", "combinar") and moment is None:
                return ("patio_animal" if story == "animais" else ""), .45, 1.5
            if family in ("favor_helena", "favor_jantar", "favor_cineclube", "favor_animais", "favor_campeonato", "joice_media"):
                if moment == "climax" or stage in ("remarcar", "robo") or (stage == "evento" and story in ("mostra", "concurso_joice", "cineclube")):
                    return family.removesuffix("_media") + "_agitada", .32, 1.3
                if moment == "calma" or stage in ("retorno", "continuidade", "relato"):
                    if family in ("favor_campeonato", "joice_media"):
                        family = family.removesuffix("_media") + "_calma"
                    return family, .35, 1.8
                if family not in ("favor_campeonato", "joice_media"):
                    family += "_media"
            return family, gain, 1.5
        return "", .55, 1.

    def rw_audio_resolve(bg, route, label, stage=None, cinema=None, moment=None, activity=False, projection=None):
        # Os planos próximos de um lugar usam o som do plano aberto (planos_startup.rpy).
        bg = RW_AUDIO.get("planos", {}).get(bg, bg)
        # O plano próximo da festa é a mesma sala.
        bg = {"bg compasso_escritorio_festa_bolo": "bg compasso_escritorio_festa"}.get(bg, bg)
        # As fachadas têm arte própria e compartilham o som do campus ou da rua.
        alias = {"bg torre_vertice_exterior_manha": "bg empresa_exterior_manha",
                 "bg torre_vertice_exterior_tarde": "bg empresa_exterior_manha",
                 "bg torre_vertice_exterior_noite": "bg empresa_exterior_noite",
                 "bg empresa_exterior_tarde": "bg empresa_exterior_manha",
                 "bg republica_exterior_tarde": "bg republica_exterior_manha",
                 "bg startup_terraco_poente": "bg startup_terraco_dia",
                 "bg casarao_exterior_manha": "bg republica_exterior_manha",
                 "bg casarao_exterior_tarde": "bg republica_exterior_manha",
                 "bg casarao_exterior_noite": "bg republica_exterior_noite",
                 "bg fachada_instituto_manha": "bg fachada_instituto_tarde",
                 "bg fachada_instituto_noite": "bg fachada_instituto_tarde",
                 "bg empresa_cafe_tarde_balcao": "bg empresa_cafe_tarde",
                 "bg refeitorio_tarde_perto": "bg refeitorio_tarde_ocupado",
                 "bg onibus_noite_vermelho": "bg cidade_onibus_janela_chuva",
                 "bg transicao_onibus_noite": "bg cidade_onibus_janela_chuva",
                 "bg torre_reuniao_mesa": "bg torre_reuniao_dia"}.get(bg, bg)
        binding = RW_AUDIO["bindings"].get(alias)
        if not binding:
            return None
        music = binding["route_music"].get(route) or binding["music"]
        ambience = binding["ambience"]
        if bg == "bg cozinha_noite" and moment == "pia_louca":
            ambience = RW_AUDIO_ASSETS["ambience"]["pia_louca"]
        if bg == "bg fachada_instituto_noite":
            ambience = RW_AUDIO_ASSETS["ambience"]["campus_noite"]
        detail = None
        if bg.startswith(("bg favor_ladeira_largo", "bg ladeira_")):
            ambience = RW_AUDIO_ASSETS["ambience"]["ladeira"]
        elif label == "favor_historia_robo" and bg.startswith("bg favor_pontes_sala_"):
            ambience = RW_AUDIO_ASSETS["ambience"]["sala_robo"]
        if bg == "bg escritorio_medica" and route == "saude":
            music = RW_AUDIO_ASSETS["music"]["saude_escuta"]
        if bg.startswith("bg escritorio_interior"):
            music = RW_AUDIO_ASSETS["music"][{"saude":"saude_escritorio", "startup":"startup", "corporativo":"corporativo"}.get(route, "saude_escritorio")]
        if route == "saude" and label.startswith("scene_6_entrevista"):
            music = RW_AUDIO_ASSETS["music"]["saude_escuta"]
        if (bg == "bg fachada_instituto_noite" and not label.startswith("scene_6_entrevista")) or (bg.startswith("bg campus_") and "noite" in bg):
            music = RW_AUDIO_ASSETS["music"].get("campus_noite", music)
        if bg == "bg demo_day_auditorio":
            music = RW_AUDIO_ASSETS["music"]["startup_apresentacao"]
        if bg in ("bg escritorio_interior_festa", "bg compasso_escritorio_festa"):
            ambience = RW_AUDIO_ASSETS["ambience"]["escritorio_noite" if label == "co_14_comemoracao" and moment == "silencio" else "office_gathering"]
        if route == "corporativo" and bg in ("bg central_atendimento_noite", "bg escritorio_interior_noite"):
            music = RW_AUDIO_ASSETS["music"]["corporativo_plantao"]
        family, gain, transition = rw_audio_direction(bg, route, label, moment, activity, stage)
        if family is None:
            music = None
        elif family in RW_AUDIO["legacy_music"]:
            music = family
        elif family:
            music = RW_AUDIO_ASSETS["music"][family]
        if label.startswith("favor_historia_prova") and stage == "evento":
            music = None
        if label.startswith("favor_historia_varal_chuva") or "favor_aterro_abrigo" in bg:
            ambience = RW_AUDIO_ASSETS["ambience"]["after_rain_shelter"]
        if label.startswith("favor_historia_cineclube") and stage == "evento" and cinema != "roda":
            music = None
        # O mapa pode manter a sala acesa durante a sessão; quem liga o
        # projetor é o trecho exibido, não a luminosidade da imagem.
        if bg.startswith("bg favor_cine_sala_") and (projection is True or (projection is None and cinema != "roda" and label.startswith("favor_historia_cineclube") and stage == "evento" and moment == "projecao")):
            detail = RW_AUDIO_ASSETS["ambience"]["projector_loop"]
            music = None
        if bg in ("bg joice_casa_chuva", "bg joice_sofa_chuva", "bg joice_casa_chuva_noite", "bg joice_sofa_chuva_noite", "bg joice_sofa_apagao", "bg joice_sofa_vela", "bg joice_casa_vela", "bg cafe_esquina_chuva", "bg cafe_esquina_chuva_noite"):
            detail = RW_AUDIO_ASSETS["ambience"]["chuva_janela"]
        # Jardim nublado e abrigo depois da chuva não recebem temporal por cor.
        return music, ambience, detail

    def rw_audio_background():
        attrs = renpy.get_attributes("bg", layer="master")
        if attrs:
            fundo = "bg " + " ".join(attrs)
            return RW_AUDIO.get("planos", {}).get(fundo, fundo)
        # cenario_exibir conserva a identidade do local mesmo com displayable sem atributos.
        local = getattr(store, "cenario_local_ativo", None)
        if local and renpy.showing("bg", layer="master"):
            hora = store.game_hour
            periodo = "noite" if time_period() == "noite" else "dia"
            if local == "praia_areia":
                periodo = "noite" if periodo == "noite" else "tarde" if hora >= 12 else "manha"
            return "bg " + local + "_" + periodo
        return None

    def rw_audio_ambiente_local(path):
        return path in (RW_AUDIO_ASSETS["ambience"][k] for k in
                        ("ladeira", "sala_robo", "padaria", "campo_sabado", "pia_louca"))

    def rw_audio_telas(tags, foto_pelo_app=False):
        # A troca de página ou de fase não fecha e reabre o mesmo aparelho ou jogo.
        grupos = set()
        # foto_capturar faz uma interação sem telas antes de desenhar o visor.
        if foto_pelo_app:
            grupos.add("celular")
        for tag in tags:
            if tag == "joguinhos":
                grupos.add("celular" if hasattr(store, "cel_direto") else "atividade")
            elif tag in ("celular_inicio", "contacts", "chat_with_backend", "app_notas", "app_fotos"):
                # A câmera também abre Notas diretamente, fora de celular_abrir.
                grupos.add("celular")
            elif tag.startswith("app_"):
                grupos.add("celular" if hasattr(store, "cel_direto") else "notebook")
            elif tag in ("agenda_semanal", "joice_caderno", "av_documento_tela", "artefatos_vivos_tela",
                         "aprendizagem_oficina_orientacao", "escrita_evidencias_tela", "joice_previa_projeto"):
                grupos.add("papel")
            elif tag.startswith(("jl_", "jc_", "robo_")) or tag in (
                    "mj_tela", "sa_oficina_cadastro_tela", "co_oficina_farol", "co_limite_tela",
                    "st_gastos_tela", "st_interface_tela", "projeto_painel", "planejamento_quadro",
                    "escrita_input", "escrita_revisao", "escrita_exemplo"):
                grupos.add("atividade")
            else:
                grupos.add(tag)

        sons = (("objeto_uso", "item_inspect", "ui_back"), ("papel", "document_open", "document_close"),
                ("atividade", "ui_tab", "ui_back"), ("celular", "ui_tab", "ui_back"),
                ("notebook", "notebook_open", "notebook_close"), ("inventory", "bag_open", "bag_close"),
                ("im_mapa", "map_open", "map_close"))
        anterior = store.rw_audio_screens
        atual = tuple(nome for nome, _, _ in sons if nome in grupos)
        if atual == anterior:
            return
        store.rw_audio_screens = atual
        if anterior is None or not rw_audio_allowed():
            return
        # Um gesto, um som. Se uma tela substitui outra, prevalece a que entrou.
        for nome, abrir, _ in sons:
            if nome in atual and nome not in anterior:
                return rw_audio_ui(abrir)
        for nome, _, fechar in sons:
            if nome in anterior and nome not in atual:
                return rw_audio_ui(fechar)

    def rw_audio_tick():
        if not hasattr(store, "rw_audio_context"):
            return
        menu = getattr(store, "main_menu", False)
        if renpy.music.get_playing(channel="rw_gesto") and (menu or store.rw_audio_in_transit
                or not rw_audio_allowed() or getattr(store, "_rw_gesto_fundo", None) != rw_audio_background()):
            renpy.music.stop(channel="rw_gesto", fadeout=0)
        if menu:
            store.rw_audio_music_gain = .55
            for channel in ("rw_ambience", "rw_atmosphere", "rw_travel"):
                if renpy.music.get_playing(channel=channel):
                    renpy.music.stop(channel=channel, fadeout=.4)
            store.rw_audio_context = None
            return
        if store.rw_audio_in_transit:
            return
        bg = rw_audio_background()
        route = current_route()
        label = store.rw_audio_label
        # Retornar de uma subrotina não dispara label_callback no chamador.
        # O arquivo do statement restaura a fase narrativa da campanha.
        label = getattr(store, "rw_audio_story", None) or rw_audio_story_label(renpy.get_filename_line()[0], label)
        store.rw_audio_label = label
        directed = getattr(store, "rw_audio_moment", None)
        moment = directed[1] if directed and directed[0] == label else None
        stage = getattr(store, "etapa", None)
        cinema = favor_historia_valor("cineclube", "formato")
        activity = getattr(store, "rw_audio_activity", False)
        porta = getattr(store, "co_porta", None)
        if porta and label == "co_16b_incidente":
            if porta["fase"] == "jogo" and not porta["dica"]:
                activity = "rede_agitada" if porta["rodada"] >= 3 else "rede_media"
            else:
                activity = "rede_calma"
        projection = getattr(store, "rw_audio_projection", False)
        context = (bg, route, label, stage, cinema, moment, activity, projection)
        resolved = rw_audio_resolve(bg, route, label, stage, cinema, moment, activity, projection)
        # O corte para preto não tem ambiente para substituir o anterior.
        if not resolved:
            loop = renpy.music.get_loop(channel="rw_ambience")
            if loop and rw_audio_ambiente_local(loop[0]):
                renpy.music.stop(channel="rw_ambience", fadeout=0)
        if resolved:
            music, ambience, detail = resolved
            music = rw_player_context_music(music, bg, label)
            changed = context != store.rw_audio_context
            playing = renpy.music.get_playing()
            legacy = playing if playing in RW_AUDIO["legacy_music"] else None
            replace_legacy = legacy is not None and legacy != store.rw_audio_legacy_seen
            store.rw_audio_legacy_seen = legacy
            manual_changed = (getattr(store, "rw_player_selected", None) is not None
                              and music is not None and renpy.music.get_loop(channel="music") != [music])
            silence_broken = music is None and bool(renpy.music.get_loop(channel="music"))
            if changed or replace_legacy or manual_changed or silence_broken:
                family, gain, transition = rw_audio_direction(bg, route, label, moment, activity, stage)
                if family in RW_AUDIO["legacy_music"] and music != family:
                    gain = .4
                # Compensa os masters aprovados sem recodificá-los, mesmo no tocador.
                if music:
                    gain *= RW_AUDIO.get("music_trim", {}).get(music, 1.)
                store.rw_audio_music_gain = gain
                if music:
                    rw_audio_music_play(music, transition=transition)
                else:
                    rw_audio_music_stop(fadeout=transition if label == "encontro_ponto" else .6)
                rw_audio_log("context", context)
                rw_audio_log("music", (music, gain, transition))
            if rw_audio_ambiente_local(ambience):
                # O mesmo fundo pode voltar sem laço depois de pular ou voltar a fala.
                if not rw_audio_allowed():
                    renpy.music.stop(channel="rw_ambience", fadeout=0)
                elif renpy.music.get_loop(channel="rw_ambience") != [ambience]:
                    renpy.music.play(ambience, channel="rw_ambience", fadeout=.25, fadein=.35)
            elif changed:
                renpy.music.play(ambience, channel="rw_ambience", fadeout=.4, fadein=.7, if_changed=True)
            if changed:
                if detail:
                    renpy.music.play(detail, channel="rw_atmosphere", fadeout=.5, fadein=1., if_changed=True)
                elif renpy.music.get_playing(channel="rw_atmosphere"):
                    renpy.music.stop(channel="rw_atmosphere", fadeout=.6)
            store.rw_audio_context = context
        rw_audio_telas(renpy.get_showing_tags("screens", sort=True), getattr(renpy.context(), "foto_pelo_app", False))
        achievements = set(getattr(store, "hud_conquistas_vistas", None) or ())
        if store.rw_audio_achievements is not None and achievements - store.rw_audio_achievements:
            rw_audio_ui("achievement_unlocked", 3)
        store.rw_audio_achievements = achievements

    def rw_audio_volumes():
        global _rw_audio_duck, _rw_audio_mix
        if not hasattr(store, "rw_audio_context"):
            return
        # O nome já aparece na fila antes de tocar; posição só existe durante a reprodução.
        speaking = (renpy.music.get_pos(channel="voice") is not None
                    and all(_preferences.get_volume(m) > 0 and not _preferences.get_mute(m)
                            for m in ("voice", "main")))
        gain = 0 if getattr(store, "rw_pausa_musica", False) else getattr(store, "rw_audio_music_gain", .55)  # pausa_de_conversa.rpy
        parado = getattr(store, "rw_pausa", False)  # pausa_dramatica.rpy
        mix = (speaking, gain, parado)
        if mix == _rw_audio_mix:
            return
        _rw_audio_mix = mix
        _rw_audio_duck = speaking
        if parado:
            rw_audio_music_volume(0, delay=.15)
            for channel in ("rw_ambience", "rw_atmosphere", "rw_gesto"):
                renpy.music.set_volume(0, delay=.15, channel=channel)
            return
        renpy.music.set_volume(.55 if speaking else 1., delay=.18 if speaking else .6, channel="rw_gesto")
        rw_audio_music_volume(gain * .44 if speaking else gain, delay=.18 if speaking else .6)
        renpy.music.set_volume(.30 if speaking else .55, delay=.18 if speaking else .6, channel="rw_ambience")
        renpy.music.set_volume(.15 if speaking else .3, delay=.18 if speaking else .6, channel="rw_atmosphere")

    def rw_audio_after_load():
        global _rw_audio_mix
        _rw_audio_mix = None
        renpy.music.stop(channel="rw_gesto", fadeout=0)
        _rw_audio_notice_limpar()
        store.rw_audio_screens = None
        store.rw_audio_context = None
        store.rw_audio_legacy_seen = None

    def rw_audio_favor(event, favor_id, item_id):
        # Aceite/conclusão já saem do mutador; não duplicar pelo observador.
        semantic = {"recebido": "item_recebido", "emprestado": "item_emprestado", "devolvido": "item_devolvido"}.get(event)
        if semantic:
            rw_audio_feedback(semantic)
            return
        if event == "atualizado":
            # Etapa de favor = avanço de missão; o manifesto mantém favor_update.
            rw_audio_feedback("missao")
        elif event == "entregue":
            rw_audio_ui("reward_object", 2)

    def rw_audio_energy(before, after, reason):
        if before != after:
            rw_audio_ui("ui_toggle_on" if after > before else "ui_toggle_off")

    def rw_audio_contact(cid):
        rw_audio_ui("contact_unlocked", 2)

    def rw_audio_item(item):
        # Mesmo evento semântico usado pelos donos de mutação; sem duplicar.
        rw_audio_feedback("item_recebido")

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
    renpy.music.register_channel("rw_gesto", mixer="sfx", loop=False)
    config.interact_callbacks.append(_rw_audio_notice_ao_interagir)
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
        _rw_obj = getattr(store, "favor_colega" if _rw_cid == "colega_optativa" else _rw_cid, None)
        if isinstance(_rw_obj, renpy.character.ADVCharacter):
            _rw_obj.cb_args["rw_audio_character"] = _rw_cid
            _rw_obj.voice_tag = _rw_cid
    for _rw_meio, _rw_family in (("onibus", "onibus"), ("metro", "metro"), ("elevador", None), ("campus", None), ("escada", None), ("calcada", None)):
        MAPA_MEIOS[_rw_meio]["som"] = RW_AUDIO_ASSETS["ambience"][_rw_family] if _rw_family else RW_AUDIO_ASSETS["sfx"][{"elevador":"elevator_move", "campus":"walk_campus", "escada":"walk_stairs", "calcada":"walk_sidewalk"}[_rw_meio]]
    rw_audio_music_volume(.55)
    renpy.music.set_volume(.55, channel="rw_ambience")
    renpy.music.set_volume(.3, channel="rw_atmosphere")
