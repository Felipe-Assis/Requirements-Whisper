# Paletas por camada (guia: docs/guia/paletas-interface.md).
# Navegação = petróleo + latão, a mesma família da moldura da caixa de fala.
# Produto (ByeByeFumo, GranaGo, Compasso) fica com o acento da marca.
# Avaliação (Prova) = papel fosco, grafite para o rascunho e a caneta verde
# da Helena para a orientação. Em todas as camadas o foco é um contorno e o
# estado marcado tem barra lateral, além do texto que já diz o estado.

init -2 python:
    PAL = {
        # navegação (fundo escuro)
        "petroleo": "#172a30",
        "petroleo_elevado": "#22393f",
        "petroleo_inativo": "#1d2d32",
        "papel_texto": "#f3eee2",
        "cromo_meta": "#b9c6c4",
        "cromo_inativo": "#8a9b9e",
        "latao": "#d4ad5a",
        "latao_claro": "#ecd08a",
        "foco_escuro": "#fff6dc",
        "contorno_voltar": "#8ea3a4",
        "tinta_sobre_latao": "#1b2326",
        # ação principal sobre superfície clara (produto ou papel)
        "petroleo_acao": "#1f4a52",
        "petroleo_acao_foco": "#163a41",
        # Prova
        "papel": "#f3eee2",
        "papel_coluna": "#e6dfcf",
        "cartao": "#fbf8f1",
        "borda_papel": "#857c68",
        "tinta": "#22292d",
        "tinta_meta": "#535b5e",
        "margem": "#c4868a",
        "grafite": "#4b5459",
        "grafite_fundo": "#e1dccf",
        "caneta_verde": "#2e6a4e",
        "verde_fundo": "#e4ede4",
        "foco_papel": "#173d47",
    }

    def pal_caixa(fundo, borda=None, espessura=3, barra=None, barra_larg=8):
        """Fundo escalável com contorno e/ou barra lateral fixos em pixels."""
        lado = max(espessura, barra_larg if barra else 0) + 2
        tam = lado * 2 + 4
        partes = [(0, 0), Solid(borda or fundo, xysize=(tam, tam))]
        if borda:
            partes += [(espessura, espessura), Solid(fundo, xysize=(tam - 2 * espessura, tam - 2 * espessura))]
        if barra:
            partes += [(0, 0), Solid(barra, xysize=(barra_larg, tam))]
        return Frame(Composite((tam, tam), *partes), lado, lado)

    def pal_sublinhado(cor, fundo="#00000000", espessura=4):
        """Fundo com uma faixa na base: estado ligado de botões de texto."""
        return Frame(Composite((8, 16),
            (0, 0), Solid(fundo, xysize=(8, 16)),
            (0, 16 - espessura), Solid(cor, xysize=(8, espessura))), 0, 0, 0, espessura + 1)

    def pal_margem():
        """Papel com a linha de margem da folha de prova."""
        return Frame(Composite((72, 24),
            (0, 0), Solid(PAL["papel"], xysize=(72, 24)),
            (46, 0), Solid(PAL["margem"], xysize=(2, 24))), 70, 0, 0, 0)

# ---------------------------------------------------------------- navegação
# Sobre o cromo escuro: principal cheia em latão, secundária discreta, voltar
# só com contorno. Foco = contorno claro, sem depender da troca de cor.
style pal_acao is button:
    padding (30, 16)
    ysize None

style pal_acao_text is text:
    font gui.interface_text_font
    size 28

style pal_acao_primaria is pal_acao:
    background pal_caixa(PAL["latao"])
    hover_background pal_caixa(PAL["latao_claro"], PAL["foco_escuro"], 4)
    insensitive_background pal_caixa(PAL["petroleo_inativo"], PAL["petroleo_elevado"], 2)

style pal_acao_primaria_text is pal_acao_text:
    color PAL["tinta_sobre_latao"]
    hover_color PAL["tinta_sobre_latao"]
    insensitive_color PAL["cromo_inativo"]
    bold True

style pal_acao_secundaria is pal_acao:
    background pal_caixa(PAL["petroleo_elevado"])
    hover_background pal_caixa(PAL["petroleo_elevado"], PAL["latao"], 4)
    insensitive_background pal_caixa(PAL["petroleo_inativo"])

style pal_acao_secundaria_text is pal_acao_text:
    color PAL["papel_texto"]
    insensitive_color PAL["cromo_inativo"]

style pal_acao_voltar is pal_acao:
    background pal_caixa(PAL["petroleo"], PAL["contorno_voltar"], 2)
    hover_background pal_caixa(PAL["petroleo"], PAL["latao"], 4)

style pal_acao_voltar_text is pal_acao_text:
    color PAL["papel_texto"]
    hover_color PAL["latao_claro"]

# Sobre superfície clara (tela de produto, papel): a principal inverte para
# petróleo cheio. No foco vira latão com contorno escuro: um anel de latão
# sobre fundo claro ficaria abaixo de 3:1.
style pal_acao_primaria_clara is pal_acao:
    background pal_caixa(PAL["petroleo_acao"])
    hover_background pal_caixa(PAL["latao"], PAL["petroleo_acao_foco"], 4)

style pal_acao_primaria_clara_text is pal_acao_text:
    color "#ffffff"
    hover_color PAL["tinta_sobre_latao"]
    bold True

# --------------------------------------------------------------------- Prova
style prova_painel is frame:
    background Solid(PAL["petroleo"])
    padding (40, 28)

style prova_titulo is text:
    font gui.interface_text_font
    color PAL["papel_texto"]
    size 44
    bold True

style prova_dica is text:
    font gui.interface_text_font
    color PAL["cromo_meta"]
    size 22

# Coluna do enunciado: papel com margem. Coluna das alternativas: papel mais
# escuro, para os cartões de resposta se destacarem.
style prova_coluna_doc is frame:
    background pal_margem()
    padding (64, 22, 18, 22)

style prova_coluna_opcoes is frame:
    background Solid(PAL["papel_coluna"])
    padding (22, 22, 18, 22)

style prova_documento is frame:
    background None
    padding (0, 0, 0, 10)
    xfill True

style prova_documento_titulo is text:
    font gui.interface_text_font
    color PAL["tinta"]
    size 36
    bold True

style prova_documento_texto is text:
    font gui.interface_text_font
    color PAL["tinta"]
    size 28

style prova_documento_meta is prova_documento_texto:
    color PAL["tinta_meta"]
    size 22

# Anotação da Helena (orientação) e rascunho do jogador (prévia não confirmada).
style prova_anotacao is frame:
    background pal_caixa(PAL["verde_fundo"], barra=PAL["caneta_verde"])
    padding (26, 18, 20, 18)
    xfill True

style prova_rascunho is frame:
    background pal_caixa(PAL["grafite_fundo"], barra=PAL["grafite"])
    padding (26, 18, 20, 18)
    xfill True

style prova_opcoes_dica is prova_documento_meta

# Alternativa: cartão com borda fina; foco = contorno petróleo grosso;
# marcada = barra de grafite + fundo grafite claro.
style prova_opcao is button:
    background pal_caixa(PAL["cartao"], PAL["borda_papel"], 2)
    hover_background pal_caixa(PAL["cartao"], PAL["foco_papel"], 5)
    selected_background pal_caixa(PAL["grafite_fundo"], PAL["grafite"], 2, barra=PAL["grafite"], barra_larg=12)
    selected_hover_background pal_caixa(PAL["grafite_fundo"], PAL["foco_papel"], 5, barra=PAL["grafite"], barra_larg=12)
    padding (28, 16, 22, 16)

style prova_opcao_text is text:
    font gui.interface_text_font
    color PAL["tinta"]
    size 28

# Pedir orientação é ajuda da Helena: contorno na cor da caneta dela.
style prova_ajuda is button:
    background pal_caixa(PAL["cartao"], PAL["caneta_verde"], 2)
    hover_background pal_caixa(PAL["verde_fundo"], PAL["foco_papel"], 5)
    padding (28, 14)

style prova_ajuda_text is text:
    font gui.interface_text_font
    color PAL["caneta_verde"]
    hover_color PAL["foco_papel"]
    bold True
    size 28

style prova_vscrollbar is vscrollbar:
    xsize 12
    base_bar Solid("#00000014")
    thumb Solid(PAL["grafite"])
    unscrollable "hide"

# Sem tema: as colunas da folha ficam como antes (sem fundo nem margem).
style folha_coluna_nb is frame:
    background None
    padding (0, 0)
