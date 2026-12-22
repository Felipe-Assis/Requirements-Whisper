# Registro do primeiro plano: um nome errado não dá erro no jogo, a camada só
# deixa de aparecer. Aqui ele falha.
testsuite cenario_frente:
    testcase registro_completo:
        python:
            for nome, dados in CENARIO_FRENTE.items():
                assert renpy.has_image("bg " + nome, exact=True), nome
                assert renpy.loadable(dados["arquivo"]), dados["arquivo"]
                assert renpy.image_size(dados["arquivo"]) == (config.screen_width, config.screen_height), dados["arquivo"]
