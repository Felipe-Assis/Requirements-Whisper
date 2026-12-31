# A gente da cidade · J19

Arte em `game/images/evolucao/gente/`, declarada em [gente_imagens.rpy](../../game/data/gente_imagens.rpy). Geração em 31/12/2026 com a ferramenta image_gen embutida no Codex, a partir de arte do jogo e dos estudos da [proposta aprovada](../evolucao-2026-12-28/gente-da-cidade.html). Sem material de terceiros acrescentado. Receitas para repetir os pedidos, com variação esperada entre gerações.

Use as [referências do estilo C](README.md) e [estilo_padrao.py](../../tools/arte/estilo_padrao.py). Na edição, a primeira imagem determina identidade e composição. Anexe o escritório para o traço dos cenários, Emily e a prancha de rostos para as pessoas. Fundo horizontal 1536×1024, perspectiva precisa e textura leve de papel. Corpo inteiro 1024×1536 RGBA, centralizado com ambas as solas inteiras, sem sombra projetada. Preserve a anatomia, pele, cabelo e expressão da referência salvo a mudança indicada. Sem letras, números ou marcas. Aplique o enquadramento de cobertura em 1920×1080 aos fundos. As posições abaixo são em pixels dessa tela, antes de qualquer movimento de câmera.

Na revisão, mantenha os 34 corpos em PNG. Exporte os fundos e as peças de cena em WebP com as qualidades de [cidade_viva.py](../../tools/cenarios/cidade_viva.py), 90 para fundo e 88 para camada transparente, método 6. Conserve a área original dos planos para o recorte de `bg_cobrir`. Reduza a bola para 272×272 e os dois placares para 843×562 com Lanczos, com folga de duas vezes incluindo a câmera. As declarações repõem a escala original para preservar o recorte do conserto e o zoom em campo.

## Padaria

No plano geral, mantenha os pés de quem conversa entre x=530 e x=1040 com base em y=1010 e zoom 0,45. Mais à direita, a sola invade o rodapé da vitrine.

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

Na chegada, evite a torcida sobre o banco à esquerda. Experimente o meio do campo em (1220, 675) com zoom 0,23. No gol, a trave fica abaixo do topo do cabelo de Nina a 0,32. Para vê-la dentro do gol, use (990, 780) com zoom 0,25. Com Rayane em (1360, 1020) a 0,43, aproxime a bola da chuteira em (1100, 874) a 0,085. As posições usam o centro da base do PNG.

## No caminho

Use `cidade/onibus_em_pe_manha.webp` e `cidade/metro_vagao_cheio.webp` como bases para abrir o corredor e reservar os assentos da direita. Mantenha gente distante à esquerda, inclusive um passageiro cochilando no metrô. Para cada pessoa, edite a pose neutra em `characters/` preservando o figurino. Desenhe sem assento em três quartos para a esquerda e com ambos os pés no chão. Use os pontos de assento abaixo para alinhar a camada ao banco do fundo.

| Base | Gesto | Apoio no PNG | Destino na tela e zoom sugerido |
| --- | --- | --- | --- |
| sergio | Abajur verde de madeira no colo | 685, 1050 | Ônibus 1140, 708 a 0,55 |
| favor_ademar | Aponta pela janela | 685, 1050 | Ônibus 1140, 708 a 0,55 |
| nara | Desenha a lápis no caderno lilás | 645, 1060 | Metrô 1410, 705 a 0,56 |
| st_npc_italo | Em pé, mochila e barra amarela | Barra em x=775 | Ônibus, topo em y=0 e zoom 0,65 |
| favor_nair | Puxa carrinho xadrez com verduras | Solas, sem contar as rodas | Calçada |
| favor_iara | Segura guarda-chuva amarelo | Solas | Calçada, zoom 1,09 vezes o usual para compensar a altura da sombrinha |

## Trilhos

Use o segundo estudo em Antônio como referência do uniforme. Polo verde-escura com dois filetes finos de ouro na vertical e quatro travessas curtas à esquerda de quem veste. Calção branco, meião verde com faixa dourada e chuteiras pretas. Nina inverte as cores da camisa e usa luvas brancas e verdes. Preserve o boné azul e os óculos de César. Para cada pessoa, gere primeiro a pose parada com a base abaixo, depois use o resultado como referência para as outras duas. A bola entra separada.

| Pessoa e base em `characters/` | Comemoração | Jogo |
| --- | --- | --- |
| Nina · `favor_nina/alternativo_neutral` | Ri olhando as luvas | Joelhos flexionados e palmas abertas |
| Antônio · `malu/neutral` | Punhos nos ombros | Arranca para a direita |
| Rafa · `amigo/neutral` | Grita de olhos fechados | Domina com a parte interna do pé |
| Joice · `joice/passeio_neutral` | Braços em V | Dribla para a esquerda |
| Ítalo · `st_npc_italo/neutral` | Punho no peito | Corre surpreso atrás do passe |
| Rayane · `st_npc_rayane/neutral` | Mão no quadril e punho erguido | Chuta olhando para o outro lado |
| César · `developer_test/confident` | Dois polegares para cima | Corre para a esquerda com o joelho alto |
| Kauã · `co_dev/neutral` | Ri com o punho erguido | Vira para correr à direita |

Na revisão das nove poses de Nina, Joice e Rayane e dos três quadros de corrida, edite apenas o calção branco. Use o corte solto de Antônio, com a barra pouco acima do joelho. Na torcida, alongue o jeans azul e o short coral até o meio da coxa. Preserve a arte original fora da área do ajuste e confira o alfa entre as pessoas.

Para Joice na torcida, volte à base de passeio e mantenha a roupa. Para as sombras, use `medir` de [sombra_solas.py](../../tools/sombra_solas.py) na arte final. Nas poses com um pé no ar, repita o ponto da chuteira apoiada para os dois recortes.

### Nina no gol

Em 31/12/2026, o image_gen embutido editou o retrato de goleira da base `d8c0fb5d`, com Emily como referência de traço. Pedido: prenda o crespo preto num puff alto e volumoso, com faixa verde-escura da cor da gola, cachos curtos na testa e na nuca e orelhas sem brincos. Deixe as luvas livres e preserve a linha do cabelo, o rosto e a camisa amarela.

Aproveite só o cabelo e a faixa da edição. Alinhe a mesma camada pela orelha e pela testa em `nina_parado.png`, `nina_jogando.png` e `nina_comemorando.png`, acompanhando a inclinação de cada cabeça. Preserve as feições e o corpo de cada original. Atualize a mesma região de `nina_goleira_portrait.png` pelo recorte da pose parada descrito abaixo. Nos demais figurinos, o cabelo continua solto.

## Mapa e retratos

(31/12/2026) Para `game/images/mapa/lugares/padaria.png`, desenhe com o image_gen embutido uma loja térrea larga em três quartos, com telha cerâmica, portas azuis, balcão com pães e luz da tarde de `padaria_tarde.webp`, calçada de ondas e um pão sem letras no letreiro. Recorte RGBA de 1840 × 800, com o pé em (340, 860) e largura 190 na base do mapa. Para `nina_cinema_portrait.png` e `nina_goleira_portrait.png`, recorte 544 × 544 a partir de (238, 0) em `nina_cinema_neutral.png` e `nina_parado.png`, respectivamente, arredondando a base sem redesenhar o rosto. Sem material externo.

(31/12/2026, roupa de passeio da Nina) Edite com o image_gen embutido cada pose de `characters/favor_nina/alternativo_*.png` conforme o estudo 1 (`gente-arte/estudos/nina1.png`). Em `nina_passeio_neutral.png`, `nina_passeio_explicando.png` e `nina_passeio_reacao.png`, mantenha a camisa verde amarrada com 14 andorinhas marfim e uma coral no peito à direita de quem olha, parcialmente coberta pela mão quando Nina explica. Short-saia coral transpassado até o meio da coxa, dois botões, argola e pingente de andorinha. Preserve os rostos, os pés e as sandálias das bases. Em `gente_imagens.rpy`, reaproveite as solas e os recortes de olhos e boca das três poses. Para `nina_passeio_portrait.png`, recorte 544 × 544 a partir de (238, 0) na pose neutra, arredonde a base e desloque os recortes do rosto 238 px à esquerda. Sem material de terceiros. No jogo, ela sai de um lugar só: `NINA_DIA_A_DIA`, em `game/data/gente_cidade.rpy`. As poses `alternativo_*` não aparecem mais, mas os arquivos ficam, porque as solas e o rosto da roupa nova vêm delas.

O cartão virado e o cartão torto do placar (`placar_virado.webp` e `placar_torto.webp`) saem de `placar_consertado.webp`: o cartão verde é redesenhado num tom mais claro, reto ou girado 13° pelo aro esquerdo, e os aros originais voltam por cima. O piscar e a boca de `nina_cinema_*` em `game/images/rostos/` usam os recortes de `favor_nina/alternativo_*`, ajustados à cor do rosto novo.
