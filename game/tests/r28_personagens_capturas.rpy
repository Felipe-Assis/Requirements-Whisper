# Opt-in: R28, evidência visual no motor com savedir e capturas isolados.
init python:
    def rw_r28_preparar(caso):
        tag, pose = caso.split(":")
        renpy.hide_screen("quarto_ambiente")
        renpy.scene()
        renpy.show("bg startup_coworking_manha" if tag == "st_techlead" else "bg escritorio_interior_tarde")
        config.show(tag + " " + pose, at_list=[right_zoom])
        store.rw_r28_tag = tag
        return tag

label rw_r28_fala:
    $ vn_emote_mostrar(rw_r28_tag, "lampada")
    "Uma reação durante a conversa."
    return

label rw_r28_corpo:
    window hide
    pause
    window show
    return

label rw_r28_contatos:
    call screen contacts_screen
    "Contatos fechados."
    return

testsuite r28_personagens_capturas:
    enabled False
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 90
            renpy._rw_r28_prefs = (persistent.texto_maior, persistent.vida_movimento, persistent.vn_emotes, _preferences.text_cps, _preferences.transitions)
            persistent.vida_movimento = False
            persistent.vn_emotes = True
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            (persistent.texto_maior, persistent.vida_movimento, persistent.vn_emotes, _preferences.text_cps, _preferences.transitions) = renpy._rw_r28_prefs
            del renpy._rw_r28_prefs

    testcase poses:
        parameter caso = ["st_techlead:neutral", "st_techlead:thinking", "st_techlead:serious", "st_techlead:positive", "st_techlead:retorno", "st_techlead:retorno_positive", "st_techlead:retorno_thinking", "co_solicitante:neutral", "co_solicitante:thinking", "co_solicitante:positive", "co_solicitante:base_positive", "co_solicitante:retorno", "co_solicitante:retorno_positive", "co_solicitante:retorno_thinking"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_r28_preparar(caso)
        if eval not maior:
            run Jump("rw_r28_corpo")
            pause 0.4
            screenshot rw_insp.cap("r28_corpo_" + caso.replace(":", "_"))
        run Jump("rw_r28_fala")
        pause until "Uma reação durante a conversa."
        pause 0.3
        assert eval len(vn_emote_ativos()) == 1
        assert eval rw_emote_caixas_validas(rw_emote_caixas())
        screenshot rw_insp.cap("r28_" + caso.replace(":", "_"), maior)

    testcase retrato_chat:
        parameter cid = ["st_techlead", "co_solicitante"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup" if cid == "st_techlead" else "corporativo"
        $ setattr(store, "contato_" + cid, True)
        $ setattr(store, "disponivel_" + cid, True)
        $ amigo_selecionado = cid
        run Jump("chat_amigo")
        advance until screen "chat_with_backend"
        pause 0.4
        screenshot rw_insp.cap("r28_chat_" + cid, maior)

    testcase retratos_contatos:
        parameter cid = ["st_techlead", "co_solicitante"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup" if cid == "st_techlead" else "corporativo"
        $ chat_conhecer(cid)
        $ setattr(store, "contato_" + cid, True)
        $ setattr(store, "disponivel_" + cid, True)
        run Jump("rw_r28_contatos")
        pause until screen "contacts_screen"
        pause 0.4
        assert eval renpy.get_displayable("contacts_screen", "contato_retrato_" + cid) is not None
        screenshot rw_insp.cap("r28_contatos_" + cid, maior)
        click id ("contato_" + cid)
        advance until screen "chat_with_backend"
        assert eval chat_contato_ativo == cid
        assert eval renpy.get_displayable("chat_with_backend", "chat_retrato") is not None
        screenshot rw_insp.cap("r28_fluxo_chat_" + cid, maior)

    testcase cena_st14:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        # Sem a ligação de Lorena, que toca na chegada.
        $ ligacoes["lorena_s4"] = "atendida"
        run Jump("st_14_comemoracao")
        advance until screen "choice"
        click "Monto a playlist com o Davi."
        advance until "Quer achar a queimada com a gente?"
        advance until screen "choice"
        click "Deixar com Otávio."
        advance until "Concordo. Segunda a gente põe isso na"
        screenshot rw_insp.cap("r28_cena_st14", maior)

    testcase cena_st18:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        run Jump("st_18_lancamento")
        advance until "E na quinta tem demo day."
        screenshot rw_insp.cap("r28_cena_st18", maior)

    testcase cena_co18:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "corporativo"
        run Jump("co_18_implantacao_avaliacao")
        advance until screen "choice"
        click "Desfazer a carga e ir para o passo cinco."
        advance until screen "co_ensaio_monitor"
        click id "co_monitor_seguir"
        advance until screen "choice"
        click "\"Seguimos o roteiro. Foi para isso que ensaiamos.\""
        advance until screen "choice"
        click "São dois minutos de diferença."
        advance until "Agora é a minha vez. É o 48213 de novo! No sábado à tarde"
        screenshot rw_insp.cap("r28_cena_co18", maior)
