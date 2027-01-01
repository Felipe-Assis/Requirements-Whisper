# A sala comunitária do Pontes: pela porta se vê a rua, com a árvore, os canteiros e o varal no mesmo vento da ladeira,
# e a sombra das folhas que entra no chão. A imagem de sempre fica embaixo; por cima entra só o pedaço que se mexe.
# Máscaras: tools/movimento/ladeira.py sala.

init 501 python hide:
    salas = {
        "favor_pontes_sala_janela": ("manha", "images/favores/bg/pontes_sala_manha%s.png", (1000, 110, 1500, 980)),
        "favor_pontes_sala_plantao": ("tarde", "images/favores/bg/pontes_sala_tarde%s.png", (1000, 110, 1500, 980)),
        "favor_pontes_sala_fazer": ("fazer", "images/favores/bg/pontes_sala_fazer%s.png", (1000, 110, 1500, 980)),
        "animais_sala": ("animais", "images/planos_g2/animais_sala_fundo%s.webp", (460, 80, 900, 480)),
        "favor_pontes_fazer_g3": ("bancada", "images/planos/g3/pontes_fazer_fundo%s.webp", (1260, 140, 1920, 1010)),
    }
    for nome, (mascara, arte, caixa) in salas.items():
        for luz in ("", "_noite"):
            inteira = not arte.startswith("images/favores/")
            rua = RwAr(arte % luz, LADEIRA_AR + "sala_" + mascara + luz, caixa, (0, 0, 1920) if inteira else (0, 80, 1536),
                tam=(1920, 1080) if inteira else (1536, 1024), noite=luz == "_noite", solta=1, sombra=.5, cada=.03,
                lugar=("sala_" + mascara + luz, LADEIRA_PERTO), parado=Null(1920, 1080))
            renpy.image("bg " + nome + luz, Fixed(renpy.display.image.images[("bg", nome + luz)], rua, xysize=(1920, 1080)))
