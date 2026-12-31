# "Caixa de fala" (T07): com a caixa, que é o padrão, ou só o texto sobre o cenário.
# A tela say usa estas peças; com a caixa, todas valem zero ou None e nada muda.
default persistent.rw_so_texto = False

# Contorno fino e opaco, mais uma sombra que se desfaz em dois passos. A primeira camada é a mais larga.
define FALA_CONTORNO = [(6, "#0a121647", 0, 0), (4, "#0a121657", 0, 0), (2, "#0a1216f0", 0, 0)]
# Tom médio atrás do texto nos cenários claros: a cor dos nomes sobe até ler sobre ele.
define FALA_FUNDO = "#4a5457"

init python:
    def fala_so_texto():
        return bool(persistent.rw_so_texto)

    def fala_contorno():
        return FALA_CONTORNO if fala_so_texto() else []

    def fala_borda():
        # O motor empurra o texto pela largura do contorno; a tela desconta para a letra não sair do lugar.
        return FALA_CONTORNO[0][0] if fala_so_texto() else 0

    class FalaSombra(renpy.Displayable):
        """O escurecido atrás do texto. Vai até a esquerda e a base da tela, sobe com a altura da fala
        e some aos poucos para cima e para a direita: sem borda, não vira mancha em mesa clara."""
        CIMA, DIREITA, SOBRA = 180, 500, 400

        def __init__(self, **kwargs):
            super(FalaSombra, self).__init__(**kwargs)
            self.imagem = Frame("gui/fala_sombra.png", Borders(0, self.CIMA, self.DIREITA, 0))

        def render(self, width, height, st, at):
            sombra = renpy.render(self.imagem, self.SOBRA + width + self.DIREITA,
                                  self.CIMA + height + self.SOBRA, st, at)
            rv = renpy.Render(width, height)
            rv.blit(sombra, (-self.SOBRA, -self.CIMA))
            return rv

        def visit(self):
            return [self.imagem]

    def fala_sombra(what):
        return FALA_SOMBRA if fala_so_texto() and what else None

    def fala_retrato(imagem):
        """Quem está longe. Sem a caixa, a base do retrato some aos poucos em vez de terminar num corte reto."""
        retrato = Transform(imagem, xysize=(220, 220), fit="contain")
        return AlphaMask(retrato, Frame("gui/fala_retrato.png", Borders(0, 0, 0, 74))) if fala_so_texto() else retrato

    def fala_nome(who):
        """O nome na cor da pessoa, clareada só o bastante para ler sem a caixa."""
        cor = (renpy.get_widget_properties("who") or {}).get("color")
        if not fala_so_texto() or not cor:
            return who
        return "{color=%s}%s{/color}" % (destaque_cor(Color(cor).hexcode, FALA_FUNDO), who)

    def fala_exemplo(maior, so_texto):
        """Um pedaço de cena com a fala como ela fica no jogo, para a página do texto."""
        largura, altura = 360, 146
        cena = Crop((100, 150, largura, altura), Transform("bg escritorio_tarde_bancada", xysize=(570, 380)))
        fala = Text(_("“Boas-vindas!”"), style="nb_texto", size=(42 if maior else gui.text_size), color="#f5f0e7",
                    outlines=(FALA_CONTORNO if so_texto else []), align=(0.5, 0.5))
        fundo = (Transform(FalaSombra(), xysize=(largura, 44), yalign=1.0) if so_texto
                 else Transform(moldura_dialogo(310), xysize=(largura - 12, 74), align=(0.5, 0.5)))
        frente = Fixed(fundo, fala, xysize=(largura, 74), yalign=1.0, yoffset=-6)
        return Crop((0, 0, largura, altura), Fixed(cena, frente, xysize=(largura, altura)))

define FALA_SOMBRA = FalaSombra()
