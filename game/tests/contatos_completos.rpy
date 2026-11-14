# Opt-in: a grade cheia inclui Joice e usa o call screen da cena.
init python:
    def rw_contatos_retrato_arquivo(screen_name, widget_id):
        imagem = renpy.get_displayable(screen_name, widget_id)
        while getattr(imagem, "child", None) is not None:
            imagem = imagem.child
        return getattr(imagem, "filename", None)


label rw_contatos_chat_legado_fluxo:
    call screen chat_with_backend(NOME_NPC_ROOMMATE, "images/evolucao/figurinos/npc_roommate_base_positive.png")
    "A conversa antiga voltou à mesma cena."
    return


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

    testcase retratos_proprios_na_grade_e_no_chat:
        parameter cid = ["npc_roommate", "saude_npc_recepcao", "saude_npc_ivo", "saude_npc_celia", "st_npc_joana", "st_npc_rayane", "st_npc_italo", "favor_helena", "favor_nara", "favor_sergio", "favor_malu", "favor_aline", "favor_bento", "copa_tomas", "copa_danilo", "copa_renato", "developer_requirements"]
        parameter maior = [False, True]
        $ chosen_job = CONTATOS_CIDADE.get(cid, {}).get("rota") or "saude"
        $ persistent.texto_maior = maior
        $ joice_conhecida = False
        $ chat_conhecer(cid)
        $ setattr(store, "contato_" + cid, True)
        $ setattr(store, "disponivel_" + cid, True)
        assert eval AMIGOS_DATA[cid]["portrait"].endswith("portrait.png")
        assert eval "portrait_crop" not in AMIGOS_DATA[cid]
        assert eval renpy.loadable(AMIGOS_DATA[cid]["portrait"])
        run Jump("rw_contatos_completos_fluxo")
        advance until screen "contacts_screen"
        assert eval renpy.get_displayable("contacts_screen", "contato_retrato_" + cid) is not None
        if eval maior and cid in ("npc_roommate", "copa_renato", "developer_requirements"):
            screenshot rw_insp.cap("retrato_grade_" + cid, maior)
        click id ("contato_" + cid)
        advance until screen "chat_with_backend"
        assert eval chat_contato_ativo == cid
        assert eval renpy.get_screen("chat_with_backend").scope["char_image"] == AMIGOS_DATA[cid]["portrait"]
        assert eval renpy.get_screen("chat_with_backend").scope["char_name"] == AMIGOS_DATA[cid]["name"]
        assert eval renpy.get_displayable("chat_with_backend", "chat_retrato") is not None
        assert eval rw_contatos_retrato_arquivo("chat_with_backend", "chat_retrato") == AMIGOS_DATA[cid]["portrait"]
        assert eval not is_waiting
        if eval maior and cid in ("npc_roommate", "copa_renato", "developer_requirements"):
            screenshot rw_insp.cap("retrato_chat_" + cid, maior)
        click id "chat_fechar"
        advance until "A lista completa voltou à mesma cena."
        assert eval rw_contatos_completos_retornos == 1

    testcase retrato_atual_ao_carregar_chat_com_argumento_antigo:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "saude"
        $ contato_npc_roommate = True
        $ disponivel_npc_roommate = True
        $ chat_abrir("npc_roommate")
        run Jump("rw_contatos_chat_legado_fluxo")
        advance until screen "chat_with_backend"
        assert eval rw_contatos_retrato_arquivo("chat_with_backend", "chat_retrato") == AMIGOS_DATA["npc_roommate"]["portrait"]
        run Function(renpy.save, "rw-retrato-legado")
        run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Function(renpy.load, "rw-retrato-legado")
        pause until screen "chat_with_backend"
        assert eval chat_contato_ativo == "npc_roommate"
        assert eval rw_contatos_retrato_arquivo("chat_with_backend", "chat_retrato") == AMIGOS_DATA["npc_roommate"]["portrait"]
        keysym "K_ESCAPE"
        advance until "A conversa antiga voltou à mesma cena."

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
