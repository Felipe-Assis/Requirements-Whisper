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
        $ RW_AUDIO_LOG[:] = []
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

    testcase todo_plano_tem_som_de_sala:
        # Fundo novo sem contexto fica mudo: cada plano herda o som da sala dele.
        assert eval [n for n in set(CENARIO_FRENTE) | set(CENARIO_PLANOS) if rw_audio_resolve("bg " + n, "corporativo", "co_05_entrevista") is None] == []
        assert eval rw_audio_resolve("bg torre_reuniao_mesa", "corporativo", "co_05_entrevista") == rw_audio_resolve("bg torre_reuniao_dia", "corporativo", "co_05_entrevista")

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
        pause until eval renpy.music.get_playing(channel="voice") == RW_AUDIO["voices"]["co_mentora"]["percepcao"] timeout 3
        assert eval ("voice", ("co_mentora", "percepcao")) in RW_AUDIO_LOG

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

    testcase gestos_e_ambiente_do_lugar:
        run Jump("rw_audio_teste_pia")
        pause until "Antes da pia."
        run FileSave("pia", page="rwaudio", confirm=False)
        pause .3
        advance until "Na pia."
        pause until eval renpy.music.get_playing(channel="rw_ambience") == RW_AUDIO_ASSETS["ambience"]["pia_louca"] timeout 3
        run Function(rw_audio_gesto, "parapeito")
        pause until eval renpy.music.get_playing(channel="rw_gesto") == RW_AUDIO_ASSETS["sfx"]["parapeito"] timeout 2
        keysym "rollback"
        pause until "Antes da pia."
        assert eval not renpy.music.get_playing(channel="rw_gesto")
        assert eval renpy.music.get_loop(channel="rw_ambience") != [RW_AUDIO_ASSETS["ambience"]["pia_louca"]]
        advance until "Na pia."
        run Function(rw_audio_gesto, "giz_chao")
        run FileLoad("pia", page="rwaudio", confirm=False)
        pause until "Antes da pia." timeout 8
        assert eval not renpy.music.get_playing(channel="rw_gesto")
        assert eval renpy.music.get_loop(channel="rw_ambience") != [RW_AUDIO_ASSETS["ambience"]["pia_louca"]]
        advance until "Na pia."
        python:
            config.skipping = "fast"
            rw_audio_tick()
            rw_audio_gesto("trinco")
            config.skipping = None
        assert eval not renpy.music.get_loop(channel="rw_ambience")
        assert eval ("sfx", "trinco") not in RW_AUDIO_LOG
        run Function(rw_audio_tick)
        pause until eval renpy.music.get_playing(channel="rw_ambience") == RW_AUDIO_ASSETS["ambience"]["pia_louca"] timeout 3
        advance until "Depois da pia."
        assert eval not renpy.music.get_loop(channel="rw_ambience")

    testcase ladeira_sala_e_louca:
        python hide:
            for base in ("favor_ladeira_largo", "ladeira_escada", "ladeira_laje", "ladeira_rente") + LADEIRA_PLANOS:
                for luz in ("", "_dourada", "_noite"):
                    plano = "bg " + base + luz
                    mix = rw_audio_resolve(plano, "saude", "im_intermissao")
                    assert mix and mix[1] == RW_AUDIO_ASSETS["ambience"]["ladeira"], (plano, mix)
            sala = "bg favor_pontes_sala_plantao"
            criancas = RW_AUDIO_ASSETS["ambience"]["sala_robo"]
            assert rw_audio_resolve(sala, "saude", "favor_historia_robo")[1] == criancas
            assert rw_audio_resolve(sala, "saude", "im_intermissao")[1] != criancas
        run Jump("momento_louca_de_hoje")
        pause until "lavando a própria caneca" timeout 8
        assert eval renpy.music.get_loop(channel="rw_ambience") == [RW_AUDIO_ASSETS["ambience"]["pia_louca"]]
        advance until screen "choice"
        click "Quando foi a última vez"
        advance until screen "choice"
        click "Ainda não sei"
        advance until "Com a mão pingando"
        assert eval renpy.music.get_loop(channel="rw_ambience") != [RW_AUDIO_ASSETS["ambience"]["pia_louca"]]

label rw_audio_teste_pia:
    scene bg cozinha_noite
    "Antes da pia."
    $ rw_audio_direct("pia_louca")
    "Na pia."
    $ rw_audio_direct(None)
    scene black
    "Depois da pia."
    return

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

# N3: avisos de rw_notice em interações separadas, rollback e load.
label rw_n3_interacoes:
    $ rw_audio_feedback("adequado")
    "I um."
    $ rw_audio_ui("achievement_unlocked", 3)
    "I dois."
    $ rw_audio_ui("contact_unlocked", 2)
    "I três."
    return

label rw_n3_mesmo_passo:
    $ rw_audio_feedback("registro")
    $ renpy.music.set_pause(True, channel="rw_notice")
    "M um."
    python:
        renpy.music.set_pause(False, channel="rw_notice")
        rw_audio_ui("favor_complete", 3)
        renpy._rw_n3["logo_apos_play"] = renpy.music.get_playing(channel="rw_notice")
        rw_audio_ui("achievement_unlocked", 3)
    "M dois."
    $ rw_audio_feedback("adequado")
    "M três."
    return

label rw_n3_preempcoes:
    $ rw_audio_ui("achievement_unlocked", 3)
    "P um."
    $ rw_audio_ui("contact_unlocked", 2)
    "P dois."
    $ rw_audio_feedback("adequado")
    "P três."
    $ rw_audio_feedback("adequado")
    "P quatro."
    return

# Mudo do sfx no meio da fila: o SDK para rw_notice (stop_on_mute).
label rw_n3_mudo:
    $ rw_audio_feedback("adequado")
    "U um."
    $ rw_audio_ui("achievement_unlocked", 3)
    "U dois."
    $ rw_audio_ui("contact_unlocked", 2)
    "U três."
    $ rw_audio_feedback("registro")
    "U quatro."
    $ rw_audio_feedback("adequado")
    "U cinco."
    return

# Rollback ou load até antes do menu e outra escolha: a conquista fica
# desfeita (não é refeita), e contato e resultado são eventos novos.
label rw_n3_desfeito:
    "D um."
    menu:
        "Caminho com conquista":
            $ rw_audio_ui("achievement_unlocked", 3)
            "D dois."
        "Caminho com contato":
            $ rw_n3_sondar("no_contato")
            $ rw_audio_ui("contact_unlocked", 2)
            $ rw_n3_sondar_fila("apos_contato")
            # O teste precisa interromper o contato ainda no canal, mesmo num quadro lento.
            $ renpy.music.set_pause(True, channel="rw_notice")
            "D três."
            $ renpy.music.set_pause(False, channel="rw_notice")
            $ rw_audio_feedback("adequado")
            $ rw_n3_sondar_fila("apos_resultado")
            "D quatro."
    return

testsuite audio_reacoes:
    before testcase:
        $ RW_AUDIO_LOG[:] = []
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
            renpy.music.set_pause(False, channel="rw_notice")
            _preferences.text_cps = renpy._rw_ar_cps
            del renpy._rw_ar_cps
            if hasattr(renpy, "_rw_fade_antes"):
                config.fadeout_audio = renpy._rw_fade_antes
                del renpy._rw_fade_antes
            # Se um caso de mudo falhar no meio, devolve a preferência original.
            if hasattr(renpy, "_rw_mudo_antes"):
                _preferences.set_mute("sfx", renpy._rw_mudo_antes)
                del renpy._rw_mudo_antes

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
        $ rw_n3_preparar(None)
        $ rw_audio_n = len(RW_AUDIO_LOG)
        run Function(rw_audio_feedback, "adequado")
        run Function(rw_audio_feedback, "confirmacao")
        run Function(rw_audio_feedback, "adequado")
        assert eval RW_AUDIO_LOG[rw_audio_n:].count(("feedback", "adequado")) == 1
        assert eval ("feedback_suppressed", ("confirmacao", "masked")) in RW_AUDIO_LOG[rw_audio_n:]
        assert eval renpy.music.get_playing(channel="rw_notice") == RW_AUDIO_ASSETS["ui"]["fb_adequado"]
        # Uma interação nova cancela o skip antes de executar uma ação Function.
        python:
            rw_audio_m = len(RW_AUDIO_LOG)
            config.skipping = "fast"
            try:
                rw_audio_pulado = rw_audio_feedback("conclusao")
            finally:
                config.skipping = None
        assert eval rw_audio_pulado is False and len(RW_AUDIO_LOG) == rw_audio_m
        assert eval all(renpy.loadable(RW_AUDIO_ASSETS["ui"][spec["asset"]]) for spec in RW_AUDIO["feedback"].values())

    testcase conquista_logo_apos_resultado_entra_na_fila:
        $ rw_n3_preparar(None)
        $ _rw_audio_ui_time = -10.0
        $ rw_audio_n = len(RW_AUDIO_LOG)
        run Function(rw_audio_feedback, "adequado")
        run Function(rw_audio_ui, "achievement_unlocked", 3)
        # Decisão registrada: o resultado tocou e a conquista entrou na fila,
        # sem ter sido descartada pelo debounce nem cortar o resultado.
        assert eval RW_AUDIO_LOG[rw_audio_n:][:2] == [("feedback", "adequado"), ("ui_queued", "achievement_unlocked")]
        assert eval ("ui", "achievement_unlocked") not in RW_AUDIO_LOG[rw_audio_n:]

    testcase item_depois_de_concluir_favor_nao_corta:
        $ rw_n3_preparar(None)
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
        $ rw_n3_preparar(None)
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
        $ rw_n3_preparar(None)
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
        $ rw_n3_preparar(None)
        $ _rw_audio_ui_time = -10.0
        $ rw_audio_m = len(RW_AUDIO_LOG)
        $ aprendizagem_orientar("rw_audio_teste_apoio")
        $ aprendizagem_orientar("rw_audio_teste_apoio")
        assert eval [e for e in RW_AUDIO_LOG[rw_audio_m:] if e[0].startswith("feedback")] == [("feedback", "apoio")]

    testcase n3_resultado_preempta_sem_apagar_avisos_pendentes:
        # Conquista (3) tocando, contato (2) na fila, resultado (4) chega na
        # mesma interação.
        $ rw_n3_preparar("n3_mesma_interacao")
        pause 0.3
        $ rw_n3_observar()
        run Function(rw_audio_ui, "achievement_unlocked", 3)
        run Function(rw_audio_ui, "contact_unlocked", 2)
        run Function(rw_audio_feedback, "adequado")
        pause 4.0
        $ rw_n3_encerrar()
        assert eval rw_n3_desde("fb_adequado") == rw_n3_caminhos("fb_adequado", "achievement_unlocked", "contact_unlocked")

    testcase n3_fila_sobrevive_a_interacoes_separadas:
        # I1: resultado (4) tocando; conquista (3) e contato (2) chegam em
        # interações diferentes. Nenhum dos dois pode apagar o anterior.
        $ rw_n3_preparar("n3_interacoes_separadas")
        pause 0.3
        $ rw_n3_observar()
        run Jump("rw_n3_interacoes")
        pause until "I um."
        advance until "I dois."
        advance until "I três."
        pause 4.0
        $ rw_n3_encerrar()
        assert eval rw_n3_desde("fb_adequado") == rw_n3_caminhos("fb_adequado", "achievement_unlocked", "contact_unlocked")

    testcase n3_dois_avisos_no_mesmo_passo_durante_o_fade:
        # Registro tocando; conclusão e conquista no mesmo passo, enquanto o
        # SDK ainda informa o registro cortado; depois um resultado.
        $ rw_n3_preparar("n3_mesmo_passo")
        pause 0.3
        $ rw_n3_observar()
        run Jump("rw_n3_mesmo_passo")
        pause until "M um."
        pause 0.1
        advance until "M dois."
        advance until "M três."
        pause 5.0
        $ rw_n3_encerrar()
        assert eval rw_n3_desde("fb_adequado") == rw_n3_caminhos("fb_adequado", "favor_complete", "fb_registro", "achievement_unlocked")

    testcase n3_preempcoes_repetidas_em_interacoes:
        # Conquista (3), contato (2) e resultado (4) em interações separadas;
        # outro resultado corta a conquista que voltou. Ganhos não somem.
        $ rw_n3_preparar("n3_preempcoes_repetidas")
        pause 0.3
        $ rw_n3_observar()
        run Jump("rw_n3_preempcoes")
        pause until "P um."
        advance until "P dois."
        advance until "P três."
        pause 0.9
        advance until "P quatro."
        pause 4.0
        $ rw_n3_encerrar()
        assert eval rw_n3_desde("fb_adequado") == rw_n3_caminhos("fb_adequado", "achievement_unlocked", "fb_adequado", "achievement_unlocked", "contact_unlocked")

    testcase n3_rollback_nao_ressuscita_aviso_desfeito:
        # I2: a conquista é desfeita por rollback; contato e resultado novos
        # chegam antes do fim que ela teria. Só os eventos novos tocam.
        $ rw_n3_preparar("n3_rollback")
        pause 0.3
        $ rw_n3_observar()
        run Jump("rw_n3_desfeito")
        pause until "D um."
        advance until screen "choice"
        click "Caminho com conquista"
        pause until "D dois."
        $ rw_n3_sondar("antes_do_rollback")
        keysym "rollback"
        pause until screen "choice"
        $ rw_n3_marcar()
        click "Caminho com contato"
        pause until "D três."
        advance until "D quatro."
        pause 4.0
        $ rw_n3_encerrar()
        # A conquista desfeita não volta; o contato novo, cortado pelo resultado, volta depois dele.
        assert eval rw_n3_sem_desfeito("achievement_unlocked")
        assert eval rw_n3_apos_antigo("achievement_unlocked")[-2:] == rw_n3_caminhos("fb_adequado", "contact_unlocked")
        assert eval rw_n3_marcado("fb_adequado") == rw_n3_caminhos("fb_adequado", "contact_unlocked")

    testcase n3_load_nao_ressuscita_aviso_desfeito:
        # Uma coleta completa entre amostras pode durar mais que os dois sons juntos.
        python hide:
            import gc
            gc.collect()
        # Mesmo caso atravessando load: salva antes do menu, a conquista toca,
        # carrega com ela tocando e segue pelo outro caminho.
        $ rw_n3_preparar("n3_load")
        pause 0.3
        $ rw_n3_observar()
        run Jump("rw_n3_desfeito")
        pause until "D um."
        run FileSave("rw_n3", page="rwaudio", confirm=False)
        pause 0.3
        advance until screen "choice"
        click "Caminho com conquista"
        pause until "D dois."
        run FileLoad("rw_n3", page="rwaudio", confirm=False)
        pause until "D um." timeout 8
        $ rw_n3_marcar()
        advance until screen "choice"
        click "Caminho com contato"
        pause until "D três."
        advance until "D quatro."
        pause 4.0
        $ rw_n3_encerrar()
        # A conquista desfeita não volta; o contato novo, cortado pelo resultado, volta depois dele.
        assert eval rw_n3_sem_desfeito("achievement_unlocked")
        assert eval rw_n3_apos_antigo("achievement_unlocked")[-2:] == rw_n3_caminhos("fb_adequado", "contact_unlocked")
        assert eval rw_n3_marcado("fb_adequado") == rw_n3_caminhos("fb_adequado", "contact_unlocked")

    testcase n3_rollback_com_fade_aberto:
        # Fixture: o rollback usa um fade longo (só aqui), então o SDK ainda
        # informa a conquista desfeita quando contato e resultado novos chegam.
        $ rw_n3_preparar("n3_rollback_fade")
        pause 0.3
        $ rw_n3_observar()
        run Jump("rw_n3_desfeito")
        pause until "D um."
        advance until screen "choice"
        click "Caminho com conquista"
        pause until "D dois."
        $ rw_n3_fade_abrir(3.0)
        keysym "rollback"
        pause until screen "choice"
        $ rw_n3_fade_fechar()
        $ rw_n3_marcar()
        click "Caminho com contato"
        pause until "D três."
        advance until "D quatro."
        pause 3.0
        $ rw_n3_encerrar()
        # A janela estava aberta: o contato chegou com o SDK informando a conquista.
        assert eval rw_n3_sonda("no_contato") == RW_AUDIO_ASSETS["ui"]["achievement_unlocked"]
        assert eval rw_n3_sem_desfeito("achievement_unlocked")
        assert eval rw_n3_fila("apos_resultado") == rw_n3_caminhos("fb_adequado", "contact_unlocked")
        assert eval rw_n3_apos_antigo("achievement_unlocked")[-2:] == rw_n3_caminhos("fb_adequado", "contact_unlocked")

    testcase n3_load_com_fade_aberto:
        # Mesmo caso atravessando load: salva no menu, toca a conquista, carrega
        # com fade longo e escolhe o contato enquanto o SDK ainda a informa.
        $ rw_n3_preparar("n3_load_fade")
        pause 0.3
        $ rw_n3_observar()
        run Jump("rw_n3_desfeito")
        pause until "D um."
        advance until screen "choice"
        run FileSave("rw_n3_fade", page="rwaudio", confirm=False)
        pause 0.3
        click "Caminho com conquista"
        pause until "D dois."
        $ rw_n3_fade_abrir(3.0)
        run FileLoad("rw_n3_fade", page="rwaudio", confirm=False)
        pause until screen "choice" timeout 8
        $ rw_n3_fade_fechar()
        $ rw_n3_marcar()
        click "Caminho com contato"
        pause until "D três."
        advance until "D quatro."
        pause 3.0
        $ rw_n3_encerrar()
        assert eval rw_n3_sonda("no_contato") == RW_AUDIO_ASSETS["ui"]["achievement_unlocked"]
        assert eval rw_n3_sem_desfeito("achievement_unlocked")
        assert eval rw_n3_fila("apos_resultado") == rw_n3_caminhos("fb_adequado", "contact_unlocked")
        assert eval rw_n3_apos_antigo("achievement_unlocked")[-2:] == rw_n3_caminhos("fb_adequado", "contact_unlocked")

    testcase n3_mudo_nao_ressuscita_aviso_e_preserva_ganho_novo:
        # Resultado (4) tocando e conquista (3) na fila; o jogador põe o sfx no
        # mudo. Um contato (2) chega no mudo. Ao tirar o mudo, nada disso volta;
        # registro (2) e resultado (4) novos tocam, e o registro cortado volta.
        $ rw_n3_preparar("n3_mudo")
        python hide:
            renpy._rw_mudo_antes = _preferences.get_mute("sfx")
            renpy._rw_mudo_prefs = (dict(_preferences.volumes), dict(_preferences.mute),
                                    _preferences.skip_unseen, _preferences.skip_after_choices, config.skipping)
        pause 0.3
        $ rw_n3_observar()
        run Jump("rw_n3_mudo")
        pause until "U um."
        advance until "U dois."
        python hide:
            renpy._rw_n3["antes_do_mudo"] = (renpy.music.get_playing(channel="rw_notice"), len(_rw_audio_notice_fila))
            _preferences.set_mute("sfx", True)
        pause 0.3
        # O SDK parou o canal: nem o resultado nem a conquista enfileirada seguem.
        assert eval renpy.music.get_playing(channel="rw_notice") is None
        advance until "U três."
        pause 0.3
        assert eval renpy.music.get_playing(channel="rw_notice") is None
        python hide:
            _preferences.set_mute("sfx", renpy._rw_mudo_antes)
        pause 0.3
        # Tirar o mudo não traz de volta nada do que estava na fila ou chegou no mudo.
        assert eval renpy.music.get_playing(channel="rw_notice") is None
        python hide:
            renpy._rw_n3["registro_ao_desmutar"] = len(_rw_audio_notice_fila)
        $ rw_n3_marcar()
        $ rw_mudo_n = len(RW_AUDIO_LOG)
        advance until "U quatro."
        advance until "U cinco."
        pause 3.0
        $ rw_n3_encerrar()
        $ rw_n3_ui = RW_AUDIO_ASSETS["ui"]
        assert eval rw_n3_ui["achievement_unlocked"] not in rw_n3_marcado()
        assert eval rw_n3_ui["contact_unlocked"] not in rw_n3_marcado()
        assert eval rw_n3_marcado("fb_adequado") == rw_n3_caminhos("fb_adequado", "fb_registro")
        # O registro novo tocou na hora: nenhum aviso antigo do registro o fez esperar.
        assert eval ("feedback", "registro") in RW_AUDIO_LOG[rw_mudo_n:]
        assert eval ("feedback_queued", "registro") not in RW_AUDIO_LOG[rw_mudo_n:]
        # Preferências e skip como estavam.
        assert eval _preferences.get_mute("sfx") == renpy._rw_mudo_antes
        assert eval (dict(_preferences.volumes), dict(_preferences.mute), _preferences.skip_unseen, _preferences.skip_after_choices, config.skipping) == renpy._rw_mudo_prefs

    testcase acesso_e_kit_tocam_o_som_de_acesso:
        $ rw_n3_preparar(None)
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
        $ RW_AUDIO_LOG[:] = []
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False)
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

init 21 python:
    # Observação de rw_notice para os casos N3: o que o SDK diz estar tocando,
    # amostrado a cada passo periódico. Só testes.
    def rw_n3_preparar(nome):
        _rw_audio_feedback_state.update(key=None, time=-10.0)
        _rw_audio_notice_fila.clear()
        _rw_audio_notice_cortado[0] = None
        store._rw_audio_ui_time = -10.0
        renpy.music.stop(channel="rw_notice")
        renpy._rw_n3 = {"nome": nome, "tocados": [], "marca": None, "log": len(RW_AUDIO_LOG)}

    def _rw_n3_amostra():
        atual = renpy.music.get_playing(channel="rw_notice")
        seq = renpy._rw_n3["tocados"]
        if not seq or seq[-1] != atual:
            seq.append(atual)
            rw_n3_sondar("troca")

    def rw_n3_observar():
        config.periodic_callbacks.append(_rw_n3_amostra)

    def rw_n3_marcar():
        renpy._rw_n3["marca"] = len(renpy._rw_n3["tocados"])
        renpy._rw_n3["log_marca"] = len(RW_AUDIO_LOG)
        rw_n3_sondar("marca")

    def rw_n3_fade_abrir(segundos):
        # Fade longo só na fixture: abre a janela em que o SDK ainda informa o som antigo.
        renpy._rw_fade_antes = config.fadeout_audio
        config.fadeout_audio = segundos

    def rw_n3_fade_fechar():
        config.fadeout_audio = renpy._rw_fade_antes
        del renpy._rw_fade_antes

    def rw_n3_sondar_fila(ponto):
        # Registro do decisor (caminhos, na ordem) num ponto; só leitura.
        if hasattr(renpy, "_rw_n3"):
            renpy._rw_n3.setdefault("filas", {})[ponto] = [i["path"] for i in _rw_audio_notice_fila]

    def rw_n3_fila(ponto):
        return renpy._rw_n3.get("filas", {}).get(ponto)

    def rw_n3_sonda(ponto):
        for nome, tocando, _t in renpy._rw_n3.get("sondas", []):
            if nome == ponto:
                return tocando

    def rw_n3_decisoes_marca():
        return RW_AUDIO_LOG[renpy._rw_n3["log_marca"]:]

    def rw_n3_sem_desfeito(nome):
        # Depois da marca, nenhuma decisão toca ou reenfileira o aviso desfeito.
        for tipo, valor in rw_n3_decisoes_marca():
            if tipo == "notice_requeued" and nome in valor:
                return False
            if tipo in ("ui", "ui_queued", "feedback", "feedback_queued") and valor == nome:
                return False
        return True

    def rw_n3_apos_antigo(nome):
        # Canal depois da marca, sem lacunas e sem a amostra inicial do som
        # antigo (o fade do SDK); o que vier depois é emissão nova.
        seq = [t for t in renpy._rw_n3["tocados"][renpy._rw_n3["marca"]:] if t]
        antigo = RW_AUDIO_ASSETS["ui"][nome]
        while seq and seq[0] == antigo:
            seq.pop(0)
        return seq

    def rw_n3_sondar(ponto):
        # (ponto, o que rw_notice informa, segundos desde o início do caso)
        if not hasattr(renpy, "_rw_n3"):
            return
        dados = renpy._rw_n3
        agora = _rw_audio_time.monotonic()
        dados.setdefault("t0", agora)
        dados.setdefault("sondas", []).append(
            (ponto, renpy.music.get_playing(channel="rw_notice"), round(agora - dados["t0"], 4)))

    def rw_n3_encerrar():
        import json, os
        if _rw_n3_amostra in config.periodic_callbacks:
            config.periodic_callbacks.remove(_rw_n3_amostra)
        dados = renpy._rw_n3
        destino = os.environ.get("RW_N3_EVIDENCIA")
        if destino:
            with open(os.path.join(destino, dados["nome"] + ".json"), "w", encoding="utf-8") as saida:
                json.dump({"tocados": dados["tocados"], "marca": dados["marca"],
                       "logo_apos_play": dados.get("logo_apos_play"),
                       "antes_do_mudo": dados.get("antes_do_mudo"),
                       "registro_ao_desmutar": dados.get("registro_ao_desmutar"),
                       "sondas": dados.get("sondas"),
                       "filas": dados.get("filas"),
                       "log_marca": dados.get("log_marca"),
                           "decisoes": [[str(k), str(v)] for k, v in RW_AUDIO_LOG[dados["log"]:]]},
                          saida, ensure_ascii=False, indent=1)

    def rw_n3_caminhos(*nomes):
        return [RW_AUDIO_ASSETS["ui"][n] for n in nomes]

    def rw_n3_desde(nome):
        # Sequência sem lacunas a partir do primeiro `nome` tocado.
        seq = [t for t in renpy._rw_n3["tocados"] if t]
        alvo = RW_AUDIO_ASSETS["ui"][nome]
        return seq[seq.index(alvo):] if alvo in seq else seq

    def rw_n3_marcado(desde=None):
        # O que tocou depois do rollback/load marcado, a partir do aviso indicado.
        seq = [t for t in renpy._rw_n3["tocados"][renpy._rw_n3["marca"]:] if t]
        alvo = desde and RW_AUDIO_ASSETS["ui"][desde]
        return seq[seq.index(alvo):] if alvo in seq else seq
