# Amizade no máximo: fração sem arredondar, marca escrita no contato e uma frase a mais no aviso do HUD.
label rw_laco_cena:
    scene bg quarto_noite
    "Cena do laço."
    return

label rw_laco_rollback:
    "Antes do dez."
    $ add_friendship_point("st_mentora", 0.5)
    "Depois do dez."
    "Fim do dez."
    return

label rw_laco_lista:
    "A lista vai abrir."
    window hide
    call screen contacts_screen
    window auto
    "A lista fechou."
    return

init python:
    def rw_laco_texto(wid):
        w = renpy.get_widget("contacts_screen", wid)
        return None if w is None else "".join(t for t in w.text if isinstance(t, str))

    def rw_laco_avisos():
        return [a for a in hud_fila.itens if a["tipo"] == "amizade"]

testsuite amizade_laco:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 40
            renpy._laco_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Jump("rw_laco_cena")
        pause until "Cena do laço."
        $ hud_avisos_limpar()
        $ chosen_job = "startup"
        $ amizade_laco_avisados = None
        $ contato_st_mentora = True
        $ disponivel_st_mentora = True

    after testcase:
        $ persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._laco_prefs
        $ hud_avisos_limpar()
        $ HUD_TEMPO = 1.0

    testcase fracao_sem_fabricar_dez:
        assert eval amizade_fmt(9.5) == "9,5" and amizade_fmt(7.0) == "7" and amizade_fmt(10) == "10"
        assert eval amizade_fmt(0.5) == "0,5" and amizade_fmt(0) == "0"
        assert eval amizade_fmt(9.999) == "9,99" and amizade_fmt(9.996) != "10"
        assert eval not amizade_no_maximo(9.5) and not amizade_no_maximo(9.999) and amizade_no_maximo(10.0)

    testcase primeiro_dez_uma_vez_no_mesmo_aviso:
        $ HUD_TEMPO = 5.0
        $ amizade_st_mentora = 9.0
        $ add_friendship_point("st_mentora", 0.5)
        assert eval amizade_st_mentora == 9.5 and rw_laco_avisos()[-1]["total"] == "9,5"
        assert eval not rw_laco_avisos()[-1]["laco"] and rw_laco_avisos()[-1]["delta"] == "+0,5"
        $ rw_laco_audio = len(RW_AUDIO_LOG)
        $ add_friendship_point("st_mentora", 1)
        assert eval amizade_st_mentora == 10 and rw_laco_avisos()[-1]["laco"]
        assert eval len(rw_laco_avisos()) == 2 and len(hud_fila.itens) == 2
        # Sem som a mais e sem cartão a mais.
        assert eval len(RW_AUDIO_LOG) == rw_laco_audio
        pause 0.3
        screenshot rw_insp.cap("laco_aviso")
        # No teto, ganho sem delta não avisa; nova chegada a 10 após queda também não.
        $ add_friendship_point("st_mentora", 1)
        assert eval len(rw_laco_avisos()) == 2
        $ add_friendship_point("st_mentora", -0.5)
        $ add_friendship_point("st_mentora", 0.5)
        assert eval amizade_st_mentora == 10 and not rw_laco_avisos()[-1]["laco"]
        assert eval amizade_laco_avisados == {"st_mentora"}
        # Outro contato tem o próprio primeiro aviso; pontos não mudam além do pedido.
        $ amizade_st_ceo = 9.5
        $ add_friendship_point("st_ceo", 0.5)
        assert eval rw_laco_avisos()[-1]["laco"] and amizade_st_ceo == 10 and amizade_st_mentora == 10

    testcase save_antigo_em_dez_sem_retroativo:
        $ amizade_st_mentora = 10.0
        $ amizade_st_ceo = 9.5
        $ amizade_laco_avisados = None
        $ add_friendship_point("st_ceo", -0.5)
        assert eval amizade_laco_avisados == {"st_mentora"}
        $ add_friendship_point("st_mentora", -0.5)
        $ add_friendship_point("st_mentora", 0.5)
        assert eval amizade_st_mentora == 10 and not rw_laco_avisos()[-1]["laco"]

    testcase rollback_recomputa:
        $ HUD_TEMPO = 5.0
        $ amizade_st_mentora = 9.5
        run Jump("rw_laco_rollback")
        pause until "Antes do dez."
        click pos (960, 900)
        pause until "Depois do dez."
        assert eval amizade_st_mentora == 10 and amizade_laco_avisados == {"st_mentora"}
        run Rollback()
        pause until "Antes do dez."
        assert eval amizade_st_mentora == 9.5 and not amizade_laco_avisados
        $ hud_avisos_limpar()
        click pos (960, 900)
        pause until "Depois do dez."
        assert eval amizade_st_mentora == 10 and amizade_laco_avisados == {"st_mentora"}
        assert eval len(rw_laco_avisos()) == 1 and rw_laco_avisos()[0]["laco"]

    testcase lista_mostra_fracao_e_marca:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ amizade_st_mentora = 9.5
        $ amizade_laco_avisados = set()
        run Jump("rw_laco_lista")
        advance until screen "contacts_screen"
        assert eval rw_laco_texto("contato_amizade_st_mentora") == "9,5/10"
        assert eval renpy.get_widget("contacts_screen", "contato_laco_st_mentora") is None
        assert eval "amizade 9,5 de 10" in renpy.get_widget("contacts_screen", "contato_st_mentora").style.alt
        click id "contatos_fechar"
        advance until "A lista fechou."
        # Nova visita: o valor real muda e a lista reaberta reflete, sem mexer em pontos.
        $ add_friendship_point("st_mentora", 0.5)
        run Jump("rw_laco_lista")
        advance until screen "contacts_screen"
        assert eval rw_laco_texto("contato_amizade_st_mentora") == "10/10"
        assert eval rw_laco_texto("contato_laco_st_mentora") == "Laço firme"
        assert eval renpy.get_widget("contacts_screen", "contato_st_mentora").style.alt.endswith("laço firme")
        screenshot rw_insp.cap("laco_lista", maior)
        click id "contatos_fechar"
        advance until "A lista fechou."
        run Jump("rw_laco_lista")
        advance until screen "contacts_screen"
        assert eval rw_laco_texto("contato_laco_st_mentora") == "Laço firme" and amizade_st_mentora == 10
        keysym "K_ESCAPE"
        advance until "A lista fechou."
