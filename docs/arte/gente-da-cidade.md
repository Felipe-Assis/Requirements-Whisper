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

## Campo do Aterro

- Edite o estudo `gente-lugares/campo.png` com `bg/aterro_parque_dia.png`. Às 16h o céu ainda é azul. Preserve baía e Pão de Açúcar à direita. Deixe só pedestres distantes na chegada. Mude a câmera para o banco com área plana na frente e depois para dentro do campo com as duas traves e a rede inteiras. Na despedida use `aterro_parque_tarde.png` para a luz dourada à esquerda, água entre barcos e mureta, sem sol em quadro. A faixa de água é recortada da própria baía para a animação.
- Isole o cavalete do estudo com o cartão vinho à esquerda e verde à direita. Quebre a travessa e solte o último aro. Depois, recoloque o aro, alinhe os cartões e mostre a emenda clara parafusada. No consertado os centros úteis dos cartões são (605, 460) e (1040, 460) na arte de 1536×1024. O resultado entra pelo roteiro.
- Três momentos de corrida de costas. Duas camisas vinho com calção creme de `copa_danilo/camisa23_neutral.png`, sem o número, cercam uma jogadora de polo verde com calção branco. Alterne arrancada, marcação e toque. Na chegada, use zoom de 0,18 e base em y=610. Bola preta e branca gasta em camada independente. Seis torcedores em três quartos de costas, uns atentos, outros vibrando. Na beira, posicione o placar perto de (490, 935) pelo centro da base com zoom de 0,22.
