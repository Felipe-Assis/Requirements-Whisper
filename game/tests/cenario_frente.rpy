label rw_frente_expressao:
    $ quick_menu = False
    scene expression "bg quarto_noite" as bg
    "Quarto por expressão."
    scene bg escritorio_chegada_perto
    "Só com a mesa."
    scene bg escritorio_interior_tarde
    "Plano aberto."
    return

testsuite cenario_frente:
    # Um nome errado no registro não dá erro no jogo: a camada só deixa de aparecer.
    testcase registro_completo:
        python:
            for nome, dados in CENARIO_FRENTE.items():
                assert renpy.has_image("bg " + nome, exact=True), nome
                arquivos = [dados[c] for c in ("arquivo", "mesa") if c in dados]
                assert arquivos, nome
                for arquivo in arquivos:
                    assert renpy.loadable(arquivo), arquivo
                    assert renpy.image_size(arquivo) == (config.screen_width, config.screen_height), arquivo

    testcase fundo_por_expressao:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Jump("rw_frente_expressao")
        pause until "Quarto por expressão."
        assert eval renpy.get_attributes("frente", layer="frente") == ("quarto_noite",)
        advance until "Só com a mesa."
        # O fundo em cena vai para o save.
        run FileSave("rw_cenario_frente", confirm=False)
        assert eval renpy.get_attributes("mesa", layer="mesa") == ("escritorio_chegada_perto",)
        assert eval renpy.get_attributes("frente", layer="frente") is None
        advance until "Plano aberto."
        assert eval renpy.get_attributes("mesa", layer="mesa") is None
