label rw_abertura_joice_visual:
    scene bg quarto_manha
    call joice_apresentacao from _rw_abertura_joice_visual
    "As vagas continuam esperando sua escolha."
    return

testsuite abertura_joice:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ joice_intro_vista = False
        $ joice_conhecida = False
        $ set_time(7, 0)

    testcase anexo_acompanha_mensagem_e_some:
        parameter ouvir = [True, False]
        run Jump("rw_abertura_joice_visual")
        advance until screen "choice"
        if eval ouvir:
            click "Ouvir a mensagem"
            advance until screen "joice_mensagem_abertura"
            pause until eval renpy.get_say_image_tag() == "joice"
            assert eval joice_conhecida and contato_joice
            pause 0.8
            screenshot rw_insp.cap("joice_mensagem_abertura")
            advance until screen "choice"
            click "Mandar um coração"
        else:
            click "Responder depois"
            assert not screen "joice_mensagem_abertura"
        advance until "As vagas continuam esperando sua escolha."
        assert not screen "joice_mensagem_abertura"
        assert eval joice_intro_vista

    testcase luz_do_quarto_acompanha_relogio:
        parameter hora = [7, 15, 19]
        $ set_time(hora, 0)
        assert eval interior_exploracao_fundo("quarto") == ("bg quarto_noite" if hora == 19 else "bg quarto_manha")
        # Manhã e noite têm a mesma escrivaninha: bloco e garrafa ficam no mesmo lugar.
        assert eval interior_exploracao_pos("quarto", "bloco") == (1585, 567)
