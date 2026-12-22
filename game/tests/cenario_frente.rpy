label rw_frente_expressao:
    $ quick_menu = False
    scene expression "bg quarto_noite" as bg
    "Quarto por expressão."
    return

testsuite cenario_frente:
    # Um nome errado no registro não dá erro no jogo: a camada só deixa de aparecer.
    testcase registro_completo:
        python:
            for nome, dados in CENARIO_FRENTE.items():
                assert renpy.has_image("bg " + nome, exact=True), nome
                assert renpy.loadable(dados["arquivo"]), dados["arquivo"]
                assert renpy.image_size(dados["arquivo"]) == (config.screen_width, config.screen_height), dados["arquivo"]

    testcase fundo_por_expressao:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Jump("rw_frente_expressao")
        pause until "Quarto por expressão."
        assert eval renpy.get_attributes("frente", layer="frente") == ("quarto_noite",)
