# Exercita os cortes do roteiro a partir da última fala dentro de cada edifício.
init python:
    def rw_teste_fala_interna(cena, trecho):
        for ident, node in renpy.game.script.translator.default_translates.items():
            if ident.startswith(cena + "_") and trecho in getattr(node, "what", ""):
                return node.name
        raise AssertionError(trecho)

    def rw_teste_parar_na_fachada(event, what="", **kwargs):
        if event == "begin" and store.rw_teste_chegada in (what or ""):
            store.rw_teste_avancou = bool(renpy.is_skipping())
            config.skipping = None

    def rw_teste_amostra(canal):
        botoes = []
        renpy.get_screen("preferences").visit_all(botoes.append)
        for item in botoes:
            acao = getattr(item, "action", None)
            if isinstance(acao, Play) and acao.channel == canal:
                return acao
        raise AssertionError("Amostra ausente nas preferências: " + canal)

testsuite audio_saidas:
    before testcase:
        $ RW_AUDIO_LOG[:] = []
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        run Function(cg_retirar, False)
        run Jump("rw_audio_teste_base")
        pause until "Base de áudio."
        $ renpy._rw_saida_mixers = {m: (_preferences.volumes[m], _preferences.get_mute(m)) for m in ("voice", "sfx")}
        $ renpy._rw_saida_skip = _preferences.skip_unseen
        $ _preferences.set_mute("voice", False)
        $ _preferences.set_volume("voice", 1.)

    after testcase:
        if eval rw_teste_parar_na_fachada in config.all_character_callbacks:
            $ config.all_character_callbacks.remove(rw_teste_parar_na_fachada)
        $ config.skipping = None
        python hide:
            for mixer, (volume, mute) in renpy._rw_saida_mixers.items():
                _preferences.set_mute(mixer, mute)
                _preferences.volumes[mixer] = volume
            _preferences.skip_unseen = renpy._rw_saida_skip

    testcase reacao_no_mixer:
        parameter modo = ["audivel", "zero", "mudo"]
        if eval modo == "zero":
            $ _preferences.set_mixer("voice", 0.)
        if eval modo == "mudo":
            $ _preferences.set_mute("voice", True)
        advance until "Uhum. Vou conferir com você."
        assert eval ("voice", ("developer_requirements", "concordancia")) in RW_AUDIO_LOG
        if eval modo == "audivel":
            pause until eval _rw_audio_duck and renpy.music.get_pos(channel="voice") is not None timeout 3
            assert eval _rw_crossfade_gain == rw_audio_music_gain * .44
        else:
            run Function(rw_audio_volumes)
            assert not eval _rw_audio_duck
            assert eval _rw_crossfade_gain == rw_audio_music_gain
        pause until eval renpy.music.get_pos(channel="voice") is None and not _rw_audio_duck timeout 3
        assert eval _rw_crossfade_gain == rw_audio_music_gain

    testcase botoes_das_preferencias:
        parameter canal = ["voice", "sound"]
        run ShowMenu("preferences", pagina="som")
        pause until screen "preferences"
        $ rw_amostra = config.sample_voice if canal == "voice" else config.sample_sound
        assert eval rw_amostra and renpy.loadable(rw_amostra)
        $ rw_mixer_amostra = "sfx" if canal == "sound" else "voice"
        $ _preferences.set_mute(rw_mixer_amostra, False)
        $ _preferences.set_volume(rw_mixer_amostra, .4)
        run rw_teste_amostra(canal)
        pause until eval renpy.music.get_playing(channel=canal) == rw_amostra and renpy.music.get_pos(channel=canal) is not None timeout 3
        assert eval renpy.music.get_channel(canal).actual_volume == .4 * _preferences.get_volume("main")
        $ _preferences.set_mute(rw_mixer_amostra, True)
        run rw_teste_amostra(canal)
        pause until eval renpy.music.get_channel(canal).actual_volume == 0 and renpy.music.get_pos(channel=canal) is None timeout 3

    testcase interior_para_rua:
        parameter rota = ["saude", "corporativo"]
        parameter rapido = [False, True]
        $ chosen_job = rota
        $ set_time(15, 0)
        if eval rota == "saude":
            $ cena, fala, rw_teste_chegada = "scene_6_entrevista_stakeholders", "Combina com saúde", "Na volta pelo campus"
            $ interior, exterior = "escritorio_medica", "fachada_instituto_tarde"
            $ antes, depois, trilha, trilha_rua = "ambulatorio", "campus", "emily_calma", "saude_escuta"
        else:
            $ cena, fala, rw_teste_chegada = "co_18_implantacao_avaliacao", "E a carga do histórico já", "Já passa das sete"
            $ interior, exterior = "central_atendimento_tarde", "torre_vertice_exterior_noite"
            $ antes, depois, trilha, trilha_rua = "corporativo", "cidade_noite", "epilogo_reflexivo", "epilogo_reflexivo"
        run Function(renpy.show, "bg " + interior)
        run Jump(rw_teste_fala_interna(cena, fala))
        pause until expression fala
        pause until eval renpy.music.get_playing(channel="rw_ambience") == RW_AUDIO_ASSETS["ambience"][antes] timeout 15
        pause until eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"][trilha] timeout 15
        if eval rota == "corporativo":
            advance until screen "choice"
            click "Deixar para outro dia."
            pause until "Fica anotado. A fila não foge."
            advance until screen "co_bastao_bilhete"
            click id "co_bastao_modelo"
            click id "co_bastao_manaus"
            click id "co_bastao_colar"
        $ rw_teste_avancou = False
        if eval rapido:
            $ config.all_character_callbacks.append(rw_teste_parar_na_fachada)
            $ _preferences.skip_unseen = True
            run Skip()
        else:
            advance until expression rw_teste_chegada
        pause until expression rw_teste_chegada
        assert eval rw_teste_avancou == rapido
        assert eval renpy.get_attributes("bg", layer="master") == (exterior,)
        assert eval rw_audio_context[0] == "bg " + exterior
        pause until eval renpy.music.get_playing(channel="rw_ambience") == RW_AUDIO_ASSETS["ambience"][depois] and renpy.music.get_pos(channel="rw_ambience") is not None timeout 15
        assert eval renpy.music.get_loop(channel="rw_ambience") == [RW_AUDIO_ASSETS["ambience"][depois]]
        pause until eval renpy.music.get_playing() == RW_AUDIO_ASSETS["music"][trilha_rua] timeout 10
