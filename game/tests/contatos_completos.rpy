# Opt-in: a grade cheia inclui Joice e usa o call screen da cena.
label rw_contatos_completos_fluxo:
    "A lista completa será aberta nesta cena."
    window hide
    call screen contacts_screen
    window auto
    $ rw_contatos_completos_retornos += 1
    "A lista completa voltou à mesma cena."
    return

testsuite contatos_completos:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            renpy._rw_contatos_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            ts._test.timeout = 30
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ rw_contatos_completos_retornos = 0
        $ selected_contact_description = ""

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_contatos_prefs
            del renpy._rw_contatos_prefs

    testcase todos_liberados:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ chosen_job = rota
        $ persistent.texto_maior = maior
        $ joice_conhecida = True
        python hide:
            for cid in route_contacts_order():
                setattr(store, "contato_" + cid, True)
                setattr(store, "disponivel_" + cid, True)
            for cid, pessoa in CONTATOS_CIDADE.items():
                if pessoa["rota"] in ("", current_route()):
                    setattr(store, "contato_" + cid, True)
                    setattr(store, "disponivel_" + cid, True)
        assert eval len(route_contacts_order()) == (11 if rota == "saude" else 7)
        assert eval all(getattr(store, "contato_" + cid) for cid in route_contacts_order())
        assert eval len(chat_contatos_ordem()) == {"saude": 32, "startup": 28, "corporativo": 25}[rota]
        run Jump("rw_contatos_completos_fluxo")
        advance until screen "contacts_screen"
        pause 0.3
        screenshot rw_insp.cap("contatos_completos_" + rota, maior)
        keysym "K_PAGEDOWN"
        run Function(renpy.set_focus, "contacts_screen", "contato_copa_renato")
        pause 0.1
        screenshot rw_insp.cap("contatos_cidade_fim_" + rota, maior)
        click id "contatos_fechar"
        advance until "A lista completa voltou à mesma cena."
        assert eval rw_contatos_completos_retornos == 1
        assert not screen "contacts_screen"

    testcase teclado_abre_chat_e_retorna:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ persistent.texto_maior = True
        $ joice_conhecida = True
        python hide:
            for cid in route_contacts_order():
                setattr(store, "contato_" + cid, True)
                setattr(store, "disponivel_" + cid, True)
        run Jump("rw_contatos_completos_fluxo")
        advance until screen "contacts_screen"
        run Function(renpy.set_focus, "contacts_screen", "contatos_fechar")
        pause 0.1
        keysym "K_DOWN"
        keysym "K_PAGEDOWN"
        pause 0.1
        run Function(renpy.set_focus, "contacts_screen", "contato_joice")
        pause 0.1
        screenshot rw_insp.cap("contatos_fim_" + rota, True)
        keysym "K_RETURN"
        advance until screen "chat_with_backend"
        assert eval amigo_selecionado == "joice"
        assert eval chat_contato_ativo == amigo_selecionado
        keysym "K_ESCAPE"
        advance until "A lista completa voltou à mesma cena."
        assert eval rw_contatos_completos_retornos == 1
        assert not screen "contacts_screen"
        assert not screen "chat_with_backend"
        python hide:
            for cid in route_contacts_order():
                setattr(store, "contato_" + cid, cid == "joice")
        run Jump("rw_contatos_completos_fluxo")
        advance until screen "contacts_screen"
        assert eval renpy.get_displayable("contacts_screen", "contato_joice") is not None
        assert eval all(renpy.get_displayable("contacts_screen", "contato_" + cid) is None for cid in route_contacts_order() if cid != "joice")
        screenshot rw_insp.cap("contatos_so_joice_" + rota, True)
        keysym "K_ESCAPE"
        advance until "A lista completa voltou à mesma cena."
        assert eval rw_contatos_completos_retornos == 2
