# Ícones de traço branco em gui/icones, tingidos na hora. ✓ e ▶ vêm daqui para não
# dependerem da fonte. Quem usa um ícone sozinho num botão precisa dar o alt.
init -1 python:
    def rw_icone(nome, cor="#ffffff", tam=38, **posicao):
        return Transform("gui/icones/" + nome + ".svg", matrixcolor=TintMatrix(cor),
                         xysize=(tam, tam), fit="contain", **posicao)

    def rw_placa(cor, borda=None, foco=False):
        """Fundo de cantos arredondados que estica com o conteúdo."""
        def dentro(fundo, x, y):
            return Window(Null(), style="empty", background=fundo, margin=(x, y), xfill=True, yfill=True)
        if borda:
            grossura = 6 if foco else 3
            return Fixed(rw_placa(borda), dentro(rw_placa(cor), grossura, grossura))
        # A cruz cobre as emendas do Frame, que aparecem como fios claros em janelas de escala quebrada.
        return Fixed(Frame(Transform("gui/icones/placa.svg", matrixcolor=TintMatrix(cor)), 20, 20),
                     dentro(Solid(cor), 0, 18), dentro(Solid(cor), 18, 0))

    def rw_marcas(cor, foco=False, marcado=False, x=14):
        """✓ do que está escolhido, na altura da letra e junto dela, e ▶ de quem está com o foco.
        O ✓ ocupa 28 pixels a partir de x: o botão abre esse espaço com selected_padding."""
        partes = []
        if marcado:
            partes.append(rw_icone("visto", cor, 28, xpos=x, yalign=0.5))
        if foco:
            partes.append(rw_icone("foco", cor, 11, xpos=4, yalign=0.5))
        return Fixed(*partes)
