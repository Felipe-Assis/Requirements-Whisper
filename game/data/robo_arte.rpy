# Imagens de "O robô sou eu". A arte aprovada entra em images/evolucao/robo/<nome>.webp; enquanto não chega, vale o
# desenho simples de mesmo nome em .svg.

init python:
    def robo_img(nome):
        base = "images/evolucao/robo/" + nome
        return base + (".webp" if renpy.loadable(base + ".webp") else ".svg")

# Depois de data/jogos_ludicos.json e antes dos retratos (jogos_ludicos_base.rpy, init 5).
init 4 python hide:
    for nome, arquivo, quem, area in (
            ("yasmin", "images/characters/yasmin/neutral.png", "yasmin", [300, 20, 420]),
            ("yasmin_ri", "images/characters/yasmin/positive.png", "yasmin", [300, 20, 420]),
            ("samuel", "images/characters/samuel/neutral.png", "samuel", [300, 20, 420]),
            ("aline", "images/characters/aline/neutral.png", "favor_aline", [300, 20, 420]),
            ("bento", "images/characters/bento/neutral.png", "favor_bento", [300, 20, 420])):
        if not renpy.loadable(arquivo):
            arquivo = "images/evolucao/robo/robo_retrato.svg"
            area = [0, 0, 260]
        JL["retratos"][nome] = {"arquivo": arquivo, "quem": quem, "area": area}
