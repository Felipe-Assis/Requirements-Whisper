# M09 ligado à chegada: a câmera entra, o nome surge e some, e só então vem o cartão com as orientações.
label rw_lc_chegada:
    $ set_time(rw_lc_hora, 0)
    call cenario_chegada(rw_lc_lugar, forcar=True) from _rw_lc_chegada
    "Já na porta."
    return

testsuite evo_lugar_chegada:
    enabled False

    setup:
        $ _test.timeout = 20
    teardown:
        $ _test.timeout = 5

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ renpy.set_physical_size((1920, 1080))
        $ hud_avisos_limpar()
        $ _preferences.text_cps = 0
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ LUGAR_TITULO_TEMPO = 3.6
        $ rw_lc_lugar, rw_lc_hora = "casarao", 9

    after testcase:
        $ LUGAR_TITULO_TEMPO = 0
        $ persistent.texto_maior = False
        $ _preferences.transitions = 0
        $ rw_lt_calar()

    testcase letreiro_e_depois_cartao:
        $ rw_lt_ouvir()
        run Jump("rw_lc_chegada")
        pause until screen "lugar_titulo"
        assert not screen "cenario_endereco"
        pause until screen "cenario_endereco"
        assert not screen "lugar_titulo"
        pause 0.3
        # O cartão não repete, nem na voz, o nome que acabou de sair.
        assert eval renpy.get_widget("cenario_endereco", "lugar_cartao_nome") is None
        assert eval " | ".join(renpy._lt_lido).count("Casarão amarelo") == 1
        keysym "K_RETURN"
        pause until "Já na porta."
        # Na volta, em outro horário, só o cartão, agora dizendo o nome.
        $ renpy._lt_lido = []
        $ renpy.display.tts.tts = renpy._lt_lido.append
        $ rw_lc_hora = 21
        run Jump("rw_lc_chegada")
        pause until screen "cenario_endereco" timeout 2
        pause 0.3
        assert eval renpy.get_widget("cenario_endereco", "lugar_cartao_nome") is not None
        assert eval " | ".join(renpy._lt_lido).count("Casarão amarelo") == 1

    testcase visita_sem_fachada:
        # Praça, orla, Aterro e casa da Joice não têm chegada: o nome surge já no lugar, antes das pessoas.
        $ chosen_job = "startup"
        $ im_iniciar(3)
        $ set_time(15, 0)
        $ im_minutos = 120
        $ im_local = "mesa"
        run Call("im_visitar", 3, "ponto")
        pause until screen "lugar_titulo"
        assert eval lugar_titulos.vistos == ("orla",) and renpy.get_screen("lugar_titulo").scope["lugar"] == "orla"
        assert not screen "cenario_endereco"

    testcase cartao:
        parameter lugar = ["casarao", "mercado", "predio_projeto", "pontes"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ persistent.vida_movimento = False
        $ LUGAR_TITULO_TEMPO = 0
        $ rw_lc_lugar, rw_lc_hora = lugar, 21 if lugar == "mercado" else 9
        run Jump("rw_lc_chegada")
        pause until screen "cenario_endereco"
        pause 0.4
        screenshot rw_insp.cap("cartao_" + lugar, maior)

    testcase avancar_tira_o_nome_e_a_camera_termina:
        # Primeira visita: Enter tira só o letreiro; a câmera vai até o fim antes do cartão.
        $ persistent.rw_chegadas = set()
        $ rw_lc_lugar = "mercado"
        run Jump("rw_lc_chegada")
        pause until screen "lugar_titulo"
        pause 0.5
        keysym "K_RETURN"
        pause 0.3
        assert not screen "lugar_titulo"
        assert not screen "cenario_endereco"
        assert eval rw_chegada_andando()
        pause until screen "cenario_endereco"
        assert eval persistent.rw_chegadas == {"mercado"} and "mercado" in lugar_titulos.vistos
        assert "Continuar · Enter"

    testcase lugar_ja_visto_em_outra_partida:
        # O nome surge de novo na partida nova, e um Enter pula nome e câmera.
        $ persistent.rw_chegadas = {"mercado"}
        $ rw_lc_lugar = "mercado"
        run Jump("rw_lc_chegada")
        pause until screen "lugar_titulo"
        pause 0.5
        keysym "K_RETURN"
        pause until screen "cenario_endereco" timeout 1
        assert "Continuar · Enter"
