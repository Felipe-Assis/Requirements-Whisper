# "Caixa de fala" (T07): com a caixa, que é o padrão, ou só o texto sobre o cenário.
# A tela say usa estas peças; com a caixa, todas valem zero ou None e nada muda.
default persistent.rw_so_texto = False

# Contorno fino e opaco, mais uma sombra em volta. A primeira camada é a mais larga.
define FALA_CONTORNO = [(6, "#0a121673", 0, 0), (2, "#0a1216f0", 0, 0)]
# Quanto o escurecido passa do texto. A imagem some antes da borda.
define FALA_SOMBRA_FOLGA = 150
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

    def fala_sombra(what):
        return fala_sombra_imagem() if fala_so_texto() and what else None

    def fala_sombra_imagem():
        return Frame("gui/fala_sombra.png", 150, 150)

    def fala_retrato(imagem):
        """Quem está longe. Sem a caixa, a base do retrato some aos poucos em vez de terminar num corte reto."""
        retrato = Transform(imagem, xysize=(220, 220), fit="contain")
        return AlphaMask(retrato, "gui/fala_retrato.png") if fala_so_texto() else retrato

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
        # A sombra é maior que o recorte, como no jogo: aqui só aparece o miolo dela.
        fundo = (Transform(fala_sombra_imagem(), xysize=(largura + 160, 340), align=(0.5, 0.5)) if so_texto
                 else Transform(moldura_dialogo(310), xysize=(largura - 12, 74), align=(0.5, 0.5)))
        frente = Fixed(fundo, fala, xysize=(largura, 74), yalign=1.0, yoffset=-6)
        return Crop((0, 0, largura, altura), Fixed(cena, frente, xysize=(largura, altura)))
