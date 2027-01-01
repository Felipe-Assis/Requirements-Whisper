label rw_voz_teste:
    scene bg escritorio_medica
    show developer_requirements neutral at sa_lugar(center_zoom)
    "Antes da voz."
    developer_requirements "Uhum. Vou conferir com você." id rw_voz_teste_a
    developer_requirements "Mais uma vez." id rw_voz_teste_b
    developer_requirements "Esta linha continua sem som." id rw_voz_teste_ausente
    "Depois da voz."
    return

label rw_voz_menu:
    menu:
        developer_requirements "Qual deles?" id rw_voz_pergunta
        "O primeiro.":
            pass
    "Depois do menu."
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
                _preferences.afm_enable, _preferences.skip_unseen, _preferences.volumes["voice"], _preferences.get_mute("voice"),
                persistent._file_page, persistent.rw_retomada_ativa, _preferences.self_voicing)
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
        if eval hasattr(renpy, "_voz_web"):
            python hide:
                renpy.emscripten, renpy.exists, renpy.webloader.enqueue, renpy.loader.remote_files = renpy._voz_web
                del renpy._voz_web, renpy._voz_baixou, renpy._voz_pedidos
        $ renpy.stop_skipping()
        if eval rw_teste_parar_na_fachada in config.all_character_callbacks:
            $ config.all_character_callbacks.remove(rw_teste_parar_na_fachada)
        run Language(renpy._voz_prefs[4])
        python hide:
            (persistent.rw_voz_cenas, persistent.rw_so_texto, persistent.texto_maior, persistent.vida_movimento,
                idioma, _preferences.text_cps, _preferences.afm_time, _preferences.afm_enable,
                _preferences.skip_unseen, volume, mudo, persistent._file_page, persistent.rw_retomada_ativa,
                _preferences.self_voicing) = renpy._voz_prefs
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
        parameter maior = [False, True]
        $ persistent.texto_maior = persistent.rw_so_texto = maior
        $ persistent.vida_movimento = False
        advance until "Uhum. Vou conferir com você."
        if eval maior:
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
        $ rw_repetir = "historico_repetir_%d" % (len(_history_list) - 1)
        run Function(renpy.set_focus, "history", rw_repetir)
        pause .1
        keysym "K_LEFT"
        pause .1
        keysym "K_RETURN"
        pause .2
        assert eval rw_falas_marcadas[0]["texto"] == "Uhum. Vou conferir com você."
        assert id "historico_frases"
        assert eval all(fim <= inicio for fim, inicio in rw_nb2.marcas_e_nomes())
        screenshot rw_insp.cap("voz_historico", maior)
        if eval maior:
            keysym "K_RIGHT"
            pause .1
            keysym "K_RETURN"
        else:
            click "Repetir"
        assert eval renpy.music.get_playing("voice") == rw_tom
        keysym "game_menu"
        pause until screen "say"
        assert eval not renpy.music.is_playing("voice")
        assert "Uhum. Vou conferir com você."

    testcase historico_so_repete_as_gravadas:
        advance until "Depois da voz."
        # A lista tem narração, duas falas da mesma pessoa e um arquivo ausente.
        run ShowMenu("history")
        pause until screen "history"
        $ rw_botoes = rw_nb2.botoes("history")
        $ rw_repeticoes = [t for t in rw_botoes if t.startswith("Repetir fala")]
        assert eval len(rw_repeticoes) == 2
        assert eval any("Vou conferir" in t for t in rw_repeticoes)
        assert eval any("Mais uma vez" in t for t in rw_repeticoes)
        assert eval sum(t.startswith("Guardar") for t in rw_botoes) == 3
        assert not id "historico_frases"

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

    testcase automatico_sem_voz:
        parameter ausente = [True, False]
        $ persistent.rw_voz_cenas = ausente
        if eval ausente:
            advance until "Esta linha continua sem som."
        else:
            advance until "Mais uma vez."
        $ _preferences.afm_time = .1
        run Preference("auto-forward", "enable")
        pause until "Depois da voz." timeout 8
        assert eval not renpy.music.is_playing("voice")

    testcase fala_em_menu:
        $ RW_VOZ_CENAS["rw_voz_pergunta"] = dict(quem="developer_requirements", arquivo=rw_tom)
        run Jump("rw_voz_menu")
        pause until screen "choice"
        assert eval renpy.music.get_playing("voice") == rw_tom
        assert id "voz_repetir"
        click "O primeiro."
        pause until "Depois do menu."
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

    testcase retomada:
        parameter modo = ["partida", "menu", "ausente", "leitura", "web"]
        $ persistent.rw_retomada_ativa = True
        $ persistent.texto_maior = modo == "menu"
        $ chosen_job = "startup"
        $ agenda_entrar_semana(3)
        # A semana já começou. A mentora dá as boas-vindas de volta.
        $ RW_VOZ_CENAS["semana_d8e28896"] = dict(quem="st_mentora", arquivo=("audio/voz/ausente.ogg" if modo == "ausente" else rw_tom))
        run Jump("rw_teste_partida")
        pause until "Ponto da partida."
        $ renpy.save("8-4", extra_json={"_ctime": time.time() - 96 * 3600})
        if eval modo == "menu":
            run MainMenu(confirm=False)
            pause until screen "main_menu"
            $ persistent._file_page = "8"
            run ShowMenu("load")
            pause until screen "load"
            click id "slot_4"
            click id "partida_continuar"
        else:
            if eval modo == "leitura":
                $ _preferences.self_voicing = "debug"
            if eval modo == "web":
                python hide:
                    renpy._voz_web = (renpy.emscripten, renpy.exists, renpy.webloader.enqueue, renpy.loader.remote_files)
                    renpy._voz_baixou = False
                    renpy._voz_pedidos = []
                    renpy.loader.remote_files = {rw_tom: dict(type="voice", size=0)}
                    renpy.exists = lambda f: renpy._voz_baixou if f == rw_tom else renpy._voz_web[1](f)
                    renpy.webloader.enqueue = lambda *args: renpy._voz_pedidos.append(args)
                    renpy.emscripten = True
            run FileLoad("8-4", slot=True, confirm=False)
        pause until screen "retomada_resumo" timeout 15
        assert id "retomada_fala"
        pause .3
        if eval modo == "web":
            assert eval not renpy.music.is_playing("voice") and (rw_tom, "voice", None) in renpy._voz_pedidos
            $ renpy._voz_baixou = True
            pause until id "retomada_repetir" timeout 4
            assert eval renpy.music.get_playing("voice") == rw_tom
            run Stop("voice", fadeout=0)
            pause 1.2
            assert eval not renpy.music.is_playing("voice")
            click id "retomada_continuar"
            pause until not screen "retomada_resumo"
            run Jump("rw_voz_teste")
            advance until "Uhum. Vou conferir com você."
            $ renpy._voz_baixou = False
            run ShowMenu("history")
            pause until screen "history"
            assert "Repetir"
            assert eval rw_voz_amostra() == rw_tom
            keysym "game_menu"
        elif eval modo in ("ausente", "leitura"):
            assert not id "retomada_repetir"
            assert eval not renpy.music.is_playing("voice")
            keysym "game_menu"
        else:
            assert eval renpy.music.get_playing("voice") == rw_tom
            screenshot rw_insp.cap("voz_retomada", modo == "menu")
            run Stop("voice", fadeout=0)
            keysym "K_RIGHT"
            run Function(renpy.restart_interaction)
            assert eval not renpy.music.is_playing("voice")
            run Show("confirm", message=layout.QUIT, yes_action=Hide("confirm"), no_action=Hide("confirm"))
            pause until screen "confirm"
            click "Não"
            pause until screen "retomada_resumo"
            assert eval not renpy.music.is_playing("voice")
            click id "retomada_repetir"
            assert eval renpy.music.get_playing("voice") == rw_tom
            if eval modo == "menu":
                click id "retomada_desligar"
            else:
                click id "retomada_continuar"
        pause until not screen "retomada_resumo"
        assert eval not renpy.music.is_playing("voice")
        $ renpy.unlink_save("8-4")
