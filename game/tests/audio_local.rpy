label rw_audio_teste_base:
    scene bg escritorio_medica
    $ rw_audio_label = "scene_2_escritorio"
    $ rw_audio_last_voice = None
    $ rw_audio_voice_line = -10
    $ rw_audio_voice_lines = {}
    "Base de áudio."
    developer_requirements "Uhum. Vou conferir com você."
    co_mentora "Ah, agora entendi."
    "Fim do teste de áudio."
    return

label rw_audio_teste_literal:
    "Neusa" "Hum... Vou conferir."
    return

testsuite audio_local:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Jump("rw_audio_teste_base")
        pause until "Base de áudio."

    testcase ambiente_e_redraw:
        pause until eval renpy.music.get_playing(channel="rw_ambience") == RW_AUDIO_ASSETS["ambience"]["ambulatorio"] timeout 3
        assert eval renpy.music.get_playing(channel="rw_ambience") == RW_AUDIO_ASSETS["ambience"]["ambulatorio"]
        $ rw_audio_n = len(RW_AUDIO_LOG)
        run Function(rw_audio_tick)
        run Function(rw_audio_tick)
        assert eval len(RW_AUDIO_LOG) == rw_audio_n
        assert eval renpy.loadable(RW_AUDIO["voices"]["favor_malu"]["risadinha"])

    testcase legado_nao_reenfileira_durante_fade:
        $ rw_audio_legacy_seen = None
        run Play("music", RW_AUDIO["legacy_music"][0])
        pause .1
        $ rw_audio_n = len(RW_AUDIO_LOG)
        run Function(rw_audio_tick)
        run Function(rw_audio_tick)
        run Function(rw_audio_tick)
        assert eval sum(kind == "context" for kind, value in RW_AUDIO_LOG[rw_audio_n:]) <= 1
        pause until eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"]["saude_escuta"] timeout 3
        assert eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"]["saude_escuta"]

    testcase voz_pelo_dialogo:
        advance until "Uhum. Vou conferir com você."
        pause .1
        assert eval ("voice", ("developer_requirements", "concordancia")) in RW_AUDIO_LOG
        assert eval renpy.music.get_playing(channel="voice") == RW_AUDIO["voices"]["developer_requirements"]["concordancia"]
        assert eval _rw_audio_duck

    testcase favor_sem_repeticao:
        $ _rw_audio_ui_time = -10
        $ rw_audio_fav_antes = RW_AUDIO_LOG.count(("ui", "favor_accept"))
        run Function(favor_iniciar, "portfolio")
        assert eval RW_AUDIO_LOG.count(("ui", "favor_accept")) == rw_audio_fav_antes + 1
        run Function(favor_iniciar, "portfolio")
        assert eval RW_AUDIO_LOG.count(("ui", "favor_accept")) == rw_audio_fav_antes + 1
        pause .3
        run Function(favor_retornar, "portfolio", "preparar")
        $ rw_audio_etapas = RW_AUDIO_LOG.count(("ui", "favor_update"))
        run Function(favor_retornar, "portfolio", "preparar")
        assert eval RW_AUDIO_LOG.count(("ui", "favor_update")) == rw_audio_etapas

    testcase pessoa_com_nome_literal:
        run Stop("voice")
        run Jump("rw_audio_teste_literal")
        pause until "Hum... Vou conferir."
        pause .1
        assert eval ("voice", ("neusa", "duvida")) in RW_AUDIO_LOG
        assert eval renpy.music.get_playing(channel="voice") == RW_AUDIO["voices"]["neusa"]["duvida"]

    testcase resposta_vocal_na_linha_seguinte:
        advance until "Uhum. Vou conferir com você."
        pause until eval renpy.music.get_playing(channel="voice") is not None timeout 3
        advance until "Ah, agora entendi."
        pause .1
        assert eval ("voice", ("co_mentora", "percepcao")) in RW_AUDIO_LOG
        assert eval renpy.music.get_playing(channel="voice") == RW_AUDIO["voices"]["co_mentora"]["percepcao"]

    testcase deixa_dirigida_tem_dono_e_fonte:
        $ rw_audio_cue_teste = RW_AUDIO_CUES[0]
        assert eval rw_audio_cue(rw_audio_cue_teste["character"], renpy.substitute(rw_audio_cue_teste["text"]), rw_audio_cue_teste["source"].rsplit(":", 1)[0]) == (rw_audio_cue_teste["character"], rw_audio_cue_teste["reaction"])
        assert eval rw_audio_cue("joice", renpy.substitute(rw_audio_cue_teste["text"]), rw_audio_cue_teste["source"].rsplit(":", 1)[0]) is None
        assert eval rw_audio_cue(None, renpy.substitute(rw_audio_cue_teste["text"]), "game/story/outra_cena.rpy") is None

    testcase transporte_e_skip:
        run Function(rw_audio_transport, {"som": RW_AUDIO_ASSETS["ambience"]["metro"], "volume": .5})
        pause .1
        assert eval renpy.music.get_playing(channel="rw_travel") == RW_AUDIO_ASSETS["ambience"]["metro"]
        run Function(rw_audio_transport_stop)
        pause .4
        assert eval renpy.music.get_playing(channel="rw_travel") is None
        $ rw_audio_skip_antes = len(RW_AUDIO_LOG)
        $ config.skipping = "fast"
        run Function(rw_audio_ui, "favor_complete")
        $ config.skipping = None
        assert eval len(RW_AUDIO_LOG) == rw_audio_skip_antes

    testcase preferencias_e_objeto:
        $ rw_audio_mixer = _preferences.get_mixer("music")
        $ _preferences.set_mixer("music", 0.0)
        run Function(rw_audio_volumes)
        assert eval _preferences.get_mixer("music") == 0.0
        $ _preferences.set_mixer("music", rw_audio_mixer)
        $ item_garrafinha = True
        $ garrafinha_cheia = True
        run Function(rw_audio_use, beber_agua, "water_drink")
        assert eval not garrafinha_cheia
        $ rw_audio_agua = RW_AUDIO_LOG.count(("sfx", "water_drink"))
        run Function(rw_audio_use, beber_agua, "water_drink")
        assert eval RW_AUDIO_LOG.count(("sfx", "water_drink")) == rw_audio_agua

    testcase load_e_redraw_nao_repetem:
        $ rw_audio_n = len(RW_AUDIO_LOG)
        run Function(rw_audio_after_load)
        run Function(rw_audio_tick)
        assert eval not any(kind in ("voice", "ui") for kind, value in RW_AUDIO_LOG[rw_audio_n:])

label rw_audio_teste_reacoes:
    scene bg escritorio_medica
    $ rw_audio_label = "scene_2_escritorio"
    $ rw_audio_moment = None
    $ rw_audio_activity = False
    $ rw_audio_last_voice = None
    $ rw_audio_voice_lines = {}
    $ rw_audio_inferred_line = -10
    "Reações vocais."
    developer_requirements "Exato. Vamos conferir o fluxo."
    "Pausa um."
    "Pausa dois."
    "Pausa três."
    developer_requirements "Exatamente. Agora o próximo."
    "Pausa quatro."
    "Pausa cinco."
    "Pausa seis."
    developer_requirements "(mensagem) Exato, combinado."
    "Fim das reações."
    return

label rw_audio_teste_silencio:
    scene bg escritorio_medica
    $ rw_audio_last_voice = None
    $ rw_audio_voice_lines = {}
    $ rw_audio_inferred_line = -10
    $ rw_audio_direct("foco")
    "Silêncio dirigido."
    developer_quality "Exato. Esse critério dá para medir."
    "Fim do silêncio."
    return

testsuite audio_reacoes:
    before testcase:
        python hide:
            renpy._rw_ar_cps = _preferences.text_cps
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            _preferences.text_cps = renpy._rw_ar_cps
            del renpy._rw_ar_cps

    testcase gesto_pelo_sentido_alterna_takes_e_ignora_mensagem:
        run Jump("rw_audio_teste_reacoes")
        pause until "Reações vocais."
        $ rw_audio_n = len(RW_AUDIO_LOG)
        advance until "Exato. Vamos conferir o fluxo."
        pause .1
        assert eval ("voice", ("developer_requirements", "concordancia")) in RW_AUDIO_LOG[rw_audio_n:]
        assert eval ("voice_file", RW_AUDIO["voices"]["developer_requirements"]["concordancia"]) in RW_AUDIO_LOG[rw_audio_n:]
        advance until "Exatamente. Agora o próximo."
        pause .1
        # A regra alterna uhum/aham; a mesma gravação não volta em seguida.
        assert eval ("voice", ("developer_requirements", "concordancia_aham")) in RW_AUDIO_LOG[rw_audio_n:]
        $ rw_audio_m = len(RW_AUDIO_LOG)
        advance until "Fim das reações."
        assert eval not any(kind == "voice" for kind, value in RW_AUDIO_LOG[rw_audio_m:])

    testcase variantes_nao_ouvidas_ficam_desligadas_por_padrao:
        # Segundo take ainda sem escuta: o preferido toca sempre.
        assert eval RW_AUDIO.get("voice_variants_ativas") is False
        $ rw_audio_a = rw_audio_voice_file("developer_requirements", "concordancia")
        $ rw_audio_b = rw_audio_voice_file("developer_requirements", "concordancia")
        assert eval rw_audio_a == rw_audio_b == RW_AUDIO["voices"]["developer_requirements"]["concordancia"]
        # Ligadas para o A/B, alternam com o arquivo real instalado.
        $ RW_AUDIO["voice_variants_ativas"] = True
        $ rw_audio_c = rw_audio_voice_file("developer_requirements", "concordancia")
        $ rw_audio_d = rw_audio_voice_file("developer_requirements", "concordancia")
        $ RW_AUDIO["voice_variants_ativas"] = False
        assert eval rw_audio_c != rw_audio_d and renpy.loadable(rw_audio_c) and renpy.loadable(rw_audio_d)

    testcase foco_e_documento_ficam_em_silencio:
        run Jump("rw_audio_teste_silencio")
        pause until "Silêncio dirigido."
        $ rw_audio_n = len(RW_AUDIO_LOG)
        advance until "Fim do silêncio."
        assert eval not any(kind == "voice" for kind, value in RW_AUDIO_LOG[rw_audio_n:])
        assert eval ("voice_suppressed", ("developer_quality", "concordancia_abertura", "moment")) in RW_AUDIO_LOG[rw_audio_n:]

    testcase historico_e_rollback_nao_tocam_voz_nova:
        run Jump("rw_audio_teste_reacoes")
        pause until "Reações vocais."
        advance until "Pausa um."
        pause until eval renpy.music.get_playing(channel="voice") is None timeout 4
        run ShowMenu("history")
        pause until screen "history"
        pause .3
        # Reler o histórico não reproduz a voz da fala anterior.
        assert eval renpy.music.get_playing(channel="voice") is None
        keysym "game_menu"
        pause until not screen "history"
        pause until screen "say"
        keysym "rollback"
        pause until "Exato. Vamos conferir o fluxo."
        pause .15
        # O log é revertido junto com o store; o canal é a evidência externa.
        assert eval renpy.music.get_playing(channel="voice") is None

    testcase feedback_tem_dono_prioridade_e_skip:
        $ _rw_audio_feedback_state.update(until=0.0, priority=0, key=None, time=-10.0)
        $ _rw_audio_notice_fila.clear()
        $ rw_audio_n = len(RW_AUDIO_LOG)
        run Function(rw_audio_feedback, "adequado")
        run Function(rw_audio_feedback, "confirmacao")
        run Function(rw_audio_feedback, "adequado")
        assert eval RW_AUDIO_LOG[rw_audio_n:].count(("feedback", "adequado")) == 1
        assert eval ("feedback_suppressed", ("confirmacao", "masked")) in RW_AUDIO_LOG[rw_audio_n:]
        assert eval renpy.music.get_playing(channel="rw_notice") == RW_AUDIO_ASSETS["ui"]["fb_adequado"]
        $ config.skipping = "fast"
        $ rw_audio_m = len(RW_AUDIO_LOG)
        run Function(rw_audio_feedback, "conclusao")
        $ config.skipping = None
        assert eval len(RW_AUDIO_LOG) == rw_audio_m
        assert eval all(renpy.loadable(RW_AUDIO_ASSETS["ui"][spec["asset"]]) for spec in RW_AUDIO["feedback"].values())

    testcase conquista_logo_apos_resultado_entra_na_fila:
        $ _rw_audio_feedback_state.update(until=0.0, priority=0, key=None, time=-10.0)
        $ _rw_audio_notice_fila.clear()
        $ _rw_audio_ui_time = -10.0
        $ rw_audio_n = len(RW_AUDIO_LOG)
        run Function(rw_audio_feedback, "adequado")
        run Function(rw_audio_ui, "achievement_unlocked", 3)
        # Decisão registrada: o resultado tocou e a conquista entrou na fila,
        # sem ter sido descartada pelo debounce nem cortar o resultado.
        assert eval RW_AUDIO_LOG[rw_audio_n:][:2] == [("feedback", "adequado"), ("ui_queued", "achievement_unlocked")]
        assert eval ("ui", "achievement_unlocked") not in RW_AUDIO_LOG[rw_audio_n:]

    testcase item_depois_de_concluir_favor_nao_corta:
        $ _rw_audio_feedback_state.update(until=0.0, priority=0, key=None, time=-10.0)
        $ _rw_audio_notice_fila.clear()
        $ _rw_audio_ui_time = -10.0
        $ rw_audio_n = len(RW_AUDIO_LOG)
        run Function(rw_audio_ui, "favor_complete", 3)
        pause .3
        run Function(rw_audio_feedback, "item_recebido")
        assert eval ("feedback_queued", "item_recebido") in RW_AUDIO_LOG[rw_audio_n:]
        assert eval ("feedback", "item_recebido") not in RW_AUDIO_LOG[rw_audio_n:]

    testcase conclusao_real_de_favor_uma_vez_com_item_na_fila:
        run Function(favor_iniciar, "portfolio")
        pause .2
        $ _rw_audio_feedback_state.update(until=0.0, priority=0, key=None, time=-10.0)
        $ _rw_audio_notice_fila.clear()
        $ _rw_audio_ui_time = -10.0
        $ rw_audio_n = len(RW_AUDIO_LOG)
        $ rw_audio_concluiu = favor_concluir("portfolio", "revisao_recebida_por_nara")
        assert eval rw_audio_concluiu
        assert eval RW_AUDIO_LOG[rw_audio_n:].count(("feedback", "conclusao")) == 1
        assert eval RW_AUDIO["feedback"]["conclusao"]["asset"] == "favor_complete"
        # Item entregue na mesma etapa espera a conclusão terminar.
        run Function(rw_audio_feedback, "item_recebido")
        assert eval ("feedback_queued", "item_recebido") in RW_AUDIO_LOG[rw_audio_n:]
        assert eval ("feedback", "item_recebido") not in RW_AUDIO_LOG[rw_audio_n:]
        # Reentrada não conclui nem toca de novo.
        $ rw_audio_repetiu = favor_concluir("portfolio", "de novo")
        assert eval not rw_audio_repetiu
        assert eval RW_AUDIO_LOG[rw_audio_n:].count(("feedback", "conclusao")) == 1

    testcase api_real_de_aprendizagem_com_prioridade:
        $ chosen_job = "saude"
        $ _rw_audio_feedback_state.update(until=0.0, priority=0, key=None, time=-10.0)
        $ _rw_audio_notice_fila.clear()
        $ _rw_audio_ui_time = -10.0
        $ rw_audio_n = len(RW_AUDIO_LOG)
        $ rw_audio_rid = next(r["id"] for r in route_records() if r["id"] not in registros)
        # Resultado (Sol) -> registro novo -> conquista, no mesmo passo.
        $ aprendizagem_submeter("rw_audio_teste_decisao")
        $ decisao("rw_audio_teste_decisao", True)
        $ registrar(rw_audio_rid)
        run Function(rw_audio_ui, "achievement_unlocked", 3)
        $ rw_audio_seq = [e for e in RW_AUDIO_LOG[rw_audio_n:] if e[0] in ("feedback", "feedback_queued", "ui", "ui_queued")]
        assert eval rw_audio_seq[:3] == [("feedback", "adequado"), ("feedback_queued", "registro"), ("ui_queued", "achievement_unlocked")]
        # Reentrada da mesma decisão sem nova submissão fica silenciosa.
        $ rw_audio_m = len(RW_AUDIO_LOG)
        $ decisao("rw_audio_teste_decisao", True)
        assert eval not any(k.startswith("feedback") for k, v in RW_AUDIO_LOG[rw_audio_m:])
        # Apoio revelado uma vez soa; repetir a orientação não soa de novo.
        $ _rw_audio_feedback_state.update(until=0.0, priority=0, key=None, time=-10.0)
        $ _rw_audio_notice_fila.clear()
        $ _rw_audio_ui_time = -10.0
        $ rw_audio_m = len(RW_AUDIO_LOG)
        $ aprendizagem_orientar("rw_audio_teste_apoio")
        $ aprendizagem_orientar("rw_audio_teste_apoio")
        assert eval [e for e in RW_AUDIO_LOG[rw_audio_m:] if e[0].startswith("feedback")] == [("feedback", "apoio")]

    testcase n3_resultado_preempta_sem_apagar_avisos_pendentes:
        # Conquista (3) tocando, contato (2) na fila, resultado (4) chega.
        # Observa a sequência real tocada no canal rw_notice (SDK 8.5.3).
        $ _rw_audio_feedback_state.update(until=0.0, priority=0, key=None, time=-10.0)
        $ _rw_audio_notice_fila.clear()
        $ _rw_audio_ui_time = -10.0
        $ renpy.music.stop(channel="rw_notice")
        pause 0.3
        $ rw_audio_n = len(RW_AUDIO_LOG)
        python hide:
            renpy._rw_n3_seq = []
            def _rw_n3_observa():
                atual = renpy.music.get_playing(channel="rw_notice")
                if atual and (not renpy._rw_n3_seq or renpy._rw_n3_seq[-1] != atual):
                    renpy._rw_n3_seq.append(atual)
            renpy._rw_n3_observa = _rw_n3_observa
            config.periodic_callbacks.append(_rw_n3_observa)
        run Function(rw_audio_ui, "achievement_unlocked", 3)
        run Function(rw_audio_ui, "contact_unlocked", 2)
        run Function(rw_audio_feedback, "adequado")
        pause 4.0
        python hide:
            config.periodic_callbacks.remove(renpy._rw_n3_observa)
            import json as _j, os as _o
            open(_o.path.join(config.savedir, "n3-sequencia.json"), "w", encoding="utf-8").write(_j.dumps({"tocados": renpy._rw_n3_seq, "decisoes": [list(map(str, e)) for e in RW_AUDIO_LOG[rw_audio_n:]]}, ensure_ascii=False, indent=1))
        $ rw_n3_ui = RW_AUDIO_ASSETS["ui"]
        # Depois do resultado, a conquista interrompida e o contato ainda tocam, nessa ordem.
        assert eval renpy._rw_n3_seq[renpy._rw_n3_seq.index(rw_n3_ui["fb_adequado"]):] == [rw_n3_ui["fb_adequado"], rw_n3_ui["achievement_unlocked"], rw_n3_ui["contact_unlocked"]]

    testcase acesso_e_kit_tocam_o_som_de_acesso:
        $ _rw_audio_feedback_state.update(until=0.0, priority=0, key=None, time=-10.0)
        $ _rw_audio_notice_fila.clear()
        $ _rw_audio_ui_time = -10.0
        $ rw_audio_n = len(RW_AUDIO_LOG)
        run Function(rw_audio_feedback, "acesso")
        # O evento é reconhecido e resolve para o som de acesso já integrado.
        assert eval ("feedback", "acesso") in RW_AUDIO_LOG[rw_audio_n:] or ("feedback_queued", "acesso") in RW_AUDIO_LOG[rw_audio_n:]
        assert eval RW_AUDIO["feedback"]["acesso"]["asset"] == "reward_access" and renpy.loadable(RW_AUDIO_ASSETS["ui"]["reward_access"])
        assert eval RW_AUDIO["feedback"]["kit"]["asset"] == "reward_access"
        assert eval rw_audio_feedback("evento_que_nao_existe") is None

testsuite audio_favores:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar)
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ joice_conhecida = True
        $ contato_joice = True
        $ joice_intro_vista = True
        $ joice_entrada_semana = 1
        $ im_bloco_atual = "principal"
        $ rw_fh_fim = False

    after testcase:
        $ rw_fh_piloto.desligar()

    testcase percursos_com_audio:
        parameter favor = ["prova", "cineclube", "varal_chuva", "portfolio"]
        $ chosen_job = "startup"
        $ rw_fh_id = favor
        $ rw_fh_piloto.ligar(0)
        run Jump("rw_fh_percurso")
        pause until eval rw_fh_fim timeout 120
        assert eval all(concluida is True for etapa, concluida in rw_fh_resultados)
        assert eval favor_estado(favor).get("concluido")

init 21 python:
    import os as _rw_at_os
    if _rw_at_os.environ.get("RW_AUDIO_TRACE"):
        from collections import Counter as _rw_at_counter
        _rw_at_counts = _rw_at_counter()
        _rw_at_playing = _rw_at_counter()
        _rw_at_lines = _rw_at_counter()
        _rw_at_last_poll = _rw_audio_time.monotonic()
        def _rw_at_poll():
            global _rw_at_last_poll
            now = _rw_audio_time.monotonic()
            elapsed = min(now - _rw_at_last_poll, .5)
            _rw_at_last_poll = now
            for channel in ("music", "rw_music_tail", "rw_ambience", "rw_atmosphere", "rw_travel", "sound", "voice", "rw_ui", "rw_notice"):
                path = renpy.music.get_playing(channel=channel)
                if path:
                    path = rw_audio_filename(path)
                    _rw_at_playing[channel + ":" + path] += elapsed
        def _rw_at_line(event, interact=True, rw_audio_character=None, what=None, **kwargs):
            if event == "begin" and interact:
                cid = rw_audio_character or "narrator"
                _rw_at_lines[cid] += 1
        config.periodic_callbacks.append(_rw_at_poll)
        config.all_character_callbacks.append(_rw_at_line)
        _rw_at_log = rw_audio_log
        def _rw_at_record(kind, value):
            _rw_at_log(kind, value)
            _rw_at_counts[kind + ":" + str(value)] += 1
        rw_audio_log = _rw_at_record
        def _rw_at_export():
            import json
            with open(_rw_at_os.environ["RW_AUDIO_TRACE"], "w", encoding="utf-8") as stream:
                json.dump(dict(_rw_at_counts), stream, ensure_ascii=False, indent=2)
            with open(_rw_at_os.environ["RW_AUDIO_TRACE"] + ".usage.json", "w", encoding="utf-8") as stream:
                json.dump({"sampled_playing_seconds": dict(_rw_at_playing), "dialogue_lines": dict(_rw_at_lines)}, stream, ensure_ascii=False, indent=2)
        config.quit_callbacks.append(_rw_at_export)
