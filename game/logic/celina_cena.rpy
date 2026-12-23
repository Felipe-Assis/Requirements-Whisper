init python:
    def celina_imagem(roupa, gesto, foyer=None):
        if roupa not in ("preparo", "sessao") or gesto not in ("acolher", "conferir", "explicar"):
            raise ValueError("Pose de Celina desconhecida")
        arquivo = "images/favores/personagens/celina_%s_%s.png" % (roupa, gesto)
        if not renpy.loadable(arquivo):
            raise Exception("Sprite de Celina ausente: " + arquivo)
        if foyer is None:
            foyer = renpy.showing("bg favor_cine_foyer") or renpy.showing("bg favor_cine_foyer_noite")
        # Pés medidos nas seis fontes; corpo inteiro no piso, sem falso corte de balcão.
        altura = 1514 if roupa == "preparo" else 1511
        return Transform(rosto_vivo(arquivo, "celina", "favor_celina"), crop=(0, 0, 1024, altura), zoom=0.48,
            xanchor=0.5, yanchor=1.0, xpos=680 if foyer else 1650, ypos=980 if foyer else 1040)

    def celina_mostrar(roupa, gesto, lugar=None):
        if lugar:
            # A cena escolheu onde ela está (planos_pessoa); a posição padrão do saguão e da sala não entra.
            arquivo = "images/favores/personagens/celina_%s_%s.png" % (roupa, gesto)
            renpy.show("celina", what=rosto_vivo(arquivo, "celina", "favor_celina"), at_list=[lugar])
        else:
            renpy.show("celina", what=celina_imagem(roupa, gesto))
