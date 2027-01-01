label rw_cinema_janela_curta:
    scene bg favor_cine_sala_acesa
    call cinema_curta
    "Fim da curta."
    return

testsuite cinema_janela:
    enabled False
    setup:
        $ _test.timeout = 20
    teardown:
        $ _test.timeout = 45
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ renpy.set_physical_size((1920, 1080))
        $ _preferences.text_cps = 0
        $ hud_avisos_limpar()
        $ favor_iniciar("cineclube")
        $ set_time(19, 0)
        $ im_minutos = 60

    # Alternar e ver os três quadros não grava nada, nem conta Maré como vista.
    testcase voltar_sem_mudar:
        parameter saida = ["botao", "esc"]
        assert eval cinema_janela_fit() == "contain"
        run Jump("rw_cinema_abertura")
        pause until screen "choice"
        pause 0.3
        click "Ver com Celina como a cópia cabe na tela"
        pause until screen "cinema_janela"
        click "Preencher a tela"
        pause until eval renpy.get_screen("cinema_janela").scope["escolha"] == "cheia"
        click "Próximo quadro"
        click "Próximo quadro"
        pause until eval renpy.get_screen("cinema_janela").scope["indice"] == 2
        if eval saida == "esc":
            keysym "K_ESCAPE" pos (20, 20)
        else:
            click "Voltar sem mudar"
        click "Continuar só com a visita à cabine"
        advance until "Fim da abertura opcional"
        assert eval rw_cinema_resultado is False
        assert eval favor_historia_valor("cineclube", "janela") is None
        assert eval not favor_historia_valor("cineclube", "mare_estrelas_assistido", False)
        assert eval (game_hour, game_minute, im_minutos) == (19, 0, 60)

    testcase telas_da_janela:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_cinema_abertura")
        pause until screen "choice"
        pause 0.3
        click "Ver com Celina como a cópia cabe na tela"
        pause until screen "cinema_janela"
        pause 0.4
        screenshot rw_insp.cap("janela_inteira", maior)
        click "Preencher a tela"
        pause 0.4
        screenshot rw_insp.cap("janela_cheia", maior)
        click "Voltar sem mudar"
        click "Continuar só com a visita à cabine"
        advance until "Fim da abertura opcional"

    # Confirmar vale já para Maré, sobrevive a save/load e volta com rollback.
    testcase confirmar_cheia_persiste:
        run Jump("rw_cinema_abertura")
        pause until screen "choice"
        pause 0.3
        click "Ver com Celina como a cópia cabe na tela"
        pause until screen "cinema_janela"
        click "Preencher a tela"
        click "Usar em Maré de Estrelas e nas sessões alternativas"
        advance until "Assistir a Maré de Estrelas"
        assert eval favor_historia_valor("cineclube", "janela") == "cheia"
        run FileSave("rw_cinema_janela", page="cenarios", confirm=False)
        $ favor_escolher("cineclube", "janela", "inteira")
        run FileLoad("rw_cinema_janela", page="cenarios", confirm=False)
        click "Assistir a Maré de Estrelas"
        pause until screen "cinema_quadro"
        assert eval cinema_janela_fit() == "cover"
        assert eval renpy.get_screen("cinema_quadro").scope["fit"] == "cover"
        pause 0.4
        screenshot rw_insp.cap("mare_cheia")
        click "Encerrar exibição"
        advance until "Fim da abertura opcional"
        assert eval (game_hour, game_minute, im_minutos) == (19, 0, 60)

    testcase sessao_alternativa_usa_janela:
        $ favor_escolher("cineclube", "janela", "cheia")
        $ rw_cinema_filme = "ponte_nuvens"
        run Jump("rw_cinema_sessao")
        click "Assistir a A Ponte das Nuvens"
        pause until screen "cinema_quadro"
        assert eval renpy.get_screen("cinema_quadro").scope["fit"] == "cover"
        click "Encerrar exibição"
        advance until "Fim da sessão alternativa"

    # A curta de Rita nunca é cortada, qualquer que seja a janela escolhida.
    testcase curta_sempre_inteira:
        $ favor_escolher("cineclube", "janela", "cheia")
        run Jump("rw_cinema_janela_curta")
        pause until screen "cinema_quadro"
        assert eval renpy.get_screen("cinema_quadro").scope["fit"] == "contain"
        pause 0.4
        screenshot rw_insp.cap("curta_com_cheia")
        click "Próximo quadro"
        click "Próximo quadro"
        click "Próximo quadro"
        pause until eval renpy.get_screen("cinema_quadro").scope["arquivo"].endswith("onibus.png")
        assert eval renpy.get_screen("cinema_quadro").scope["fit"] == "contain"
        click "Próximo quadro"
        advance until "Fim da curta"
