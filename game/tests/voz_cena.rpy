label rw_voz_teste:
    scene bg escritorio_medica
    show developer_requirements neutral at sa_lugar(center_zoom)
    "Antes da voz."
    developer_requirements "Uhum. Vou conferir com você." id rw_voz_teste_a
    developer_requirements "Mais uma vez." id rw_voz_teste_b
    developer_requirements "Esta linha continua sem som." id rw_voz_teste_ausente
    "Depois da voz."
    return

testsuite voz_cena:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        run Function(cg_retirar, False)
        python hide:
            renpy._voz_prefs = (persistent.rw_voz_cenas, persistent.rw_so_texto, persistent.texto_maior,
                persistent.vida_movimento, _preferences.language, _preferences.text_cps, _preferences.afm_time,
                _preferences.afm_enable, _preferences.skip_unseen, _preferences.volumes["voice"], _preferences.get_mute("voice"))
            persistent.rw_voz_cenas = True
            _preferences.text_cps = 0
            _preferences.afm_enable = False
            _preferences.set_volume("voice", 1.)
            _preferences.set_mute("voice", False)
        # A cópia de inspeção pode trazer um tom sintético no manifesto. Sem ele,
        # use um efeito já instalado para testar o mesmo canal sem gravar arquivos.
        $ rw_tom = RW_VOZ_CENAS.get("rw_voz_teste_a", {}).get("arquivo", "audio/local/sfx/typing_short.wav")
        $ RW_VOZ_CENAS = {ident: dict(quem="developer_requirements", arquivo=rw_tom) for ident in ("rw_voz_teste_a", "rw_voz_teste_b")}
        $ RW_VOZ_CENAS["rw_voz_teste_ausente"] = dict(quem="developer_requirements", arquivo="audio/voz/ausente.ogg")
        $ RW_VOZ_ARQUIVOS = {rw_tom}
        run Jump("rw_voz_teste")
        pause until "Antes da voz."
        $ RW_AUDIO_LOG[:] = []

    after testcase:
        $ renpy.stop_skipping()
        if eval rw_teste_parar_na_fachada in config.all_character_callbacks:
            $ config.all_character_callbacks.remove(rw_teste_parar_na_fachada)
        run Language(renpy._voz_prefs[4])
        python hide:
            (persistent.rw_voz_cenas, persistent.rw_so_texto, persistent.texto_maior, persistent.vida_movimento,
                idioma, _preferences.text_cps, _preferences.afm_time, _preferences.afm_enable,
                _preferences.skip_unseen, volume, mudo) = renpy._voz_prefs
            _preferences.set_mute("voice", mudo)
            _preferences.volumes["voice"] = volume
            del renpy._voz_prefs

    testcase corte_e_mixagem:
        advance until "Uhum. Vou conferir com você."
        pause until eval _rw_audio_duck timeout 3
        assert eval renpy.music.get_playing("voice") == rw_tom
        assert eval not any(k == "voice" for k, v in RW_AUDIO_LOG)
        assert eval _rw_crossfade_gain == rw_audio_music_gain * .44
        assert eval rw_pc.volume("rw_ambience") == .30 and rw_pc.volume("rw_gesto") == .55
        assert id "voz_repetir"
        screenshot rw_insp.cap("voz_fala")
        advance until "Mais uma vez."
        assert eval renpy.music.get_playing("voice") == rw_tom
        advance until "Esta linha continua sem som."
        pause until eval not _rw_audio_duck timeout 1
        assert eval not renpy.music.is_playing("voice")
        assert eval rw_pc.volume("rw_ambience") == .55 and rw_pc.volume("rw_gesto") == 1.
        assert not id "voz_repetir"
        advance until "Depois da voz."
        assert not id "voz_repetir"

    testcase bloqueios:
        parameter modo = ["desligada", "ingles", "zero"]
        if eval modo == "desligada":
            $ persistent.rw_voz_cenas = False
        elif eval modo == "ingles":
            run Language("english")
        else:
            $ _preferences.set_volume("voice", 0.)
        advance until "Uhum. Vou conferir com você."
        assert not id "voz_repetir"
        assert eval renpy.music.get_playing("voice") != rw_tom
        if eval modo == "desligada":
            assert eval ("voice", ("developer_requirements", "concordancia")) in RW_AUDIO_LOG
        advance until "Mais uma vez."
        pause until eval not _rw_audio_duck and not renpy.music.is_playing("voice") timeout 1

    testcase repetir_e_historico:
        $ persistent.texto_maior = persistent.rw_so_texto = True
        $ persistent.vida_movimento = False
        advance until "Uhum. Vou conferir com você."
        screenshot rw_insp.cap("voz_so_texto", True)
        run Stop("voice", fadeout=0)
        keysym "K_r"
        assert eval renpy.music.get_playing("voice") == rw_tom
        run Stop("voice", fadeout=0)
        click id "voz_repetir"
        assert eval renpy.music.get_playing("voice") == rw_tom
        run ShowMenu("history")
        pause until screen "history"
        pause .3
        assert eval not renpy.music.is_playing("voice")
        screenshot rw_insp.cap("voz_historico", True)
        click "Repetir"
        assert eval renpy.music.get_playing("voice") == rw_tom
        keysym "game_menu"
        pause until screen "say"
        assert "Uhum. Vou conferir com você."

    testcase voltar_e_carregar:
        advance until "Uhum. Vou conferir com você."
        assert eval renpy.music.get_playing("voice") == rw_tom
        run FileSave("rw_voz", confirm=False)
        advance until "Mais uma vez."
        keysym "rollback"
        pause until "Uhum. Vou conferir com você."
        pause .3
        assert eval not renpy.music.is_playing("voice")
        assert id "voz_repetir"
        advance until "Mais uma vez."
        run FileLoad("rw_voz", confirm=False)
        pause until "Uhum. Vou conferir com você." timeout 15
        pause .3
        assert eval not renpy.music.is_playing("voice")
        click id "voz_repetir"
        assert eval renpy.music.get_playing("voice") == rw_tom
        run FileDelete("rw_voz", confirm=False)

    testcase opcoes:
        advance until "Uhum. Vou conferir com você."
        run ShowMenu("preferences", pagina="som")
        pause until screen "preferences"
        screenshot rw_insp.cap("voz_som")
        click id "pref_voz_cenas_testar"
        assert eval renpy.music.get_playing("voice") == rw_tom
        click id "pref_voz_cenas_nao"
        pause until eval not renpy.music.is_playing("voice") timeout 1
        keysym "game_menu"
        pause until screen "say"
        assert not id "voz_repetir"
        advance until "Mais uma vez."
        assert eval not renpy.music.is_playing("voice")

    testcase automatico:
        advance until "Mais uma vez."
        $ _preferences.afm_time = .1
        run Preference("auto-forward", "enable")
        pause 1.0
        assert "Mais uma vez."
        assert eval renpy.music.get_playing("voice") == rw_tom
        pause until "Esta linha continua sem som." timeout 8
        assert eval not renpy.music.is_playing("voice")

    testcase pular:
        advance until "Uhum. Vou conferir com você."
        $ _preferences.skip_unseen = True
        $ rw_teste_chegada = "Esta linha continua sem som."
        $ config.all_character_callbacks.append(rw_teste_parar_na_fachada)
        run Skip()
        pause until "Esta linha continua sem som."
        assert eval rw_teste_avancou and not renpy.music.is_playing("voice")

    testcase ligacao:
        parameter ligada = [True, False]
        $ persistent.rw_voz_cenas = ligada
        $ rw_pc.cena("corporativo", 6)
        python hide:
            for ident, node in renpy.game.script.translator.default_translates.items():
                if ident.startswith("co_16b_incidente_") and getattr(node, "who", None) in ("co_dev", "co_legado"):
                    RW_VOZ_CENAS[ident] = dict(arquivo=rw_tom, quem=node.who)
        run Jump("co_16b_incidente")
        advance until "Eu tô com o dedo no botão"
        pause .3
        assert eval cg_ativa == "c4" and rw_pausa == ligada
        assert eval (rw_pc.volume("rw_ambience") == 0) == ligada
        assert eval (renpy.music.get_playing("voice") == rw_tom) == ligada
        if eval ligada:
            screenshot rw_insp.cap("voz_ligacao")
        advance until "Tira o dedo daí"
        pause .3
        assert eval not rw_pausa and rw_pc.volume("rw_ambience") > 0
        advance until "E eu fico aqui olhando"
        assert eval rw_pausa == ligada
        advance until "Fecha a porta e deixa a luz acesa."
        assert eval not rw_pausa
