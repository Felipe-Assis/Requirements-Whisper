# A gente da cidade · J19

Arte em `game/images/evolucao/gente/`, declarada em [gente_imagens.rpy](../../game/data/gente_imagens.rpy). Geração em 31/12/2026 com a ferramenta image_gen embutida no Codex, a partir de arte do jogo e dos estudos da [proposta aprovada](../evolucao-2026-12-28/gente-da-cidade.html). Sem material de terceiros acrescentado. Receitas para repetir os pedidos, com variação esperada entre gerações.

Use as [referências do estilo C](README.md) e [estilo_padrao.py](../../tools/arte/estilo_padrao.py). Na edição, a primeira imagem determina identidade e composição. Anexe o escritório para o traço dos cenários, Emily e a prancha de rostos para as pessoas. Fundo horizontal 1536×1024, perspectiva precisa e textura leve de papel. Corpo inteiro 1024×1536 RGBA, centralizado com ambas as solas inteiras, sem sombra projetada. Preserve a anatomia, pele, cabelo e expressão da referência salvo a mudança indicada. Sem letras, números ou marcas. Aplique o enquadramento de cobertura em 1920×1080 aos fundos. As posições abaixo são em pixels dessa tela, antes de qualquer movimento de câmera.

## Padaria

- Parta de `gente-lugares/padaria.png` do estudo. Preserve portas azuis, sobrado com varal, balcão à direita e luz da tarde. Remova o atendente. Varie tamanhos, cortes e tons das cascas, misture pão trançado, roscas, sonhos e pães de queijo. Para a noite, edite o resultado com iluminação âmbar das luminárias, rua azul-escura e uma janela acesa.
- No balcão, aproxime a câmera da cesta de pão francês em pano xadrez azul, com máquina de café ao fundo. Na mesa, sente junto à janela, com pão na chapa e xícara branca de filete azul. Gere sem vapor. As camadas de café e pão aproveitam o vapor do jogo em escalas e opacidades distintas.
- Isole o atendente do estudo de costas e até o quadril, de quepe branco e avental de laço azul, primeiro com os cotovelos baixos, depois se virando à esquerda com a xícara. Posicione pelo centro da base em (1350, 447). Dois pedestres de costas em passadas distintas, vestido amarelo e camisa azul, cruzam a outra calçada. Recorte a passagem pelo vão da porta, x de 470 a 810, base em y=535.

## Nina no cinema

Edite `characters/favor_nina/alternativo_neutral.png`. O estudo 3 escolhido veste Nina de pantacourt índigo, sandália amarela e blusa marfim com folhas de costela-de-adão e laço no ombro à esquerda do quadro. Mostre um ingresso coral dobrado no bolso, sem material de costura. Preserve a meia-lua à esquerda e troque o outro brinco pela andorinha do estudo 1. Use a nova pose neutra para abrir a mão à esquerda ao explicar e levar a outra à cintura ao reagir com a sobrancelha levantada. Confira a pele com a referência original nas três poses. O vestido do concurso continua independente.

As medidas das solas em `gente_imagens.rpy` usam [medir](../../tools/sombra_solas.py) e conferência visual. Para um só apoio, repita a medida do pé no chão.
