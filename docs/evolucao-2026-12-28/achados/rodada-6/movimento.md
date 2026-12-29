# Movimento: chegadas mais vivas, telas acesas e vapor

Seis prévias animadas para o dono votar, em `prototipos/vivo6.js` e `prototipos/vivo6/`. Aqui fica o que se mexe em cada uma, como não deformar a arte, quanto custa e como levar ao Ren'Py 8.5.3. Nada disto está no jogo ainda.

## O que vale para todas

- **O rígido não passa por deslocamento.** Cada arte foi separada em camadas. Só copa, galho, toldo, luminária pendente, nuvem e vapor mudam de lugar. Parede, janela, poste e letreiro são lidos sempre no mesmo ponto da arte.
- **Atrás do que balança existe fundo pintado.** Sem isso, a borda da folha arrastaria um pedaço da fachada.
- **O movimento tem causa comum.** Uma rajada atravessa o quadro da esquerda para a direita e passa por copas e folhas soltas.
- **Com uma escolha na tela, tudo congela onde está.** Ao tirar a escolha, volta devagar. Com "Sem movimento" fica a ilustração parada. Fora da tela, nenhum quadro é desenhado.
- **Com movimento reduzido no sistema**, a cena já abre parada.

## Cena por cena

| Cena | Arte | O que se percebe | Máscaras | Meio no Ren'Py |
|---|---|---|---|---|
| `mercado` | `mercado_exterior_dia` e `_noite` | Nuvens cruzam o céu, a árvore florida e as copas do fundo balançam, pétalas caem e pousam na calçada, sombra de nuvem passa pelo telhado. A barra dos toldos ondula e a luminária oscila. À noite, insetos nas lâmpadas. | céu, copas, galho próximo, peso do vento, sombra no chão, luz | shader da cena, `SpriteManager` para pétalas |
| `cineclube` | `cineclube_exterior_dia` e `_noite` | Abre à noite. A luz corre pela marquise, a cor do filme muda nas janelas de cima, as duas árvores balançam e soltam pétalas. | as mesmas, com a luz separada em entrada, marquise e janelas | shader da cena, `SpriteManager` |
| `torre` | `torre_vertice_exterior_manha` e `_noite` | Nuvens grandes passam no céu e no vidro da torre, folhas caem da árvore próxima, aves passam. À noite, andares apagam e acendem. | as mesmas, mais vidro e três grupos de janelas | shader da cena, `SpriteManager` para folhas e aves |
| `saude` | `empresa_exterior_manha` e `_noite` | Palmeiras próximas e distantes balançam em tempos diferentes, folhas atravessam a rua, nuvens passam. À noite, salas apagam e acendem. | as mesmas, mais três grupos de salas | shader da cena, `SpriteManager` |
| `telas` | `escritorio_interior_tarde` e `_noite` | Nove telas com código, testes, gráfico, tarefas e cópia de segurança. A luz de cada uma cai na mesa, no chão, na parede e na borda das cadeiras, e muda de cor com o conteúdo. A luz da sala acende e apaga. | tela e número do monitor, nove mapas de luz, sala apagada | shader da luz, telas como displayables com `Transform` em perspectiva |
| `cafe-vapor` | planos `cafe_mesinha` e `cafe_casarao_tarde` e `_noite` | Vapor sobe das duas xícaras e se desfaz. A árvore balança atrás dos caixilhos, pétalas caem do lado de fora, o sol se mexe na mesa. No balcão, a máquina solta vapor em ciclos. | vidro, peso do vento, sol na mesa | shader do vapor sobre a arte, `SpriteManager` para pétalas |

### Sinais usados

- Vento: soma de senos lentos, com fase diferente por planta, mais um tremor pequeno nas folhas. Tronco e base têm peso zero e a ponta tem o peso maior.
- Nuvem: duas faixas em velocidades diferentes. As nuvens foram recortadas dos céus do próprio jogo.
- Vapor: ruído que sobe e se entorta. Fica preso à boca da xícara e se abre em cima. De dia clareia com a janela, à noite com a luminária.
- Telas: o conteúdo anda em passos, como em um monitor. A luz acompanha a troca em cerca de um décimo de segundo. Só aparece o que anda sozinho, porque as cadeiras estão vazias.

## Medidas da prévia

Navegador sem janela, 1600 × 900, em uma RTX 5070 Ti. Não foi medido em vídeo integrado nem em celular real.

| Cena | Texturas | Quadros por segundo | Tempo por quadro | Muda em 1 s | Muda em 3 s |
|---|---|---|---|---|---|
| `mercado` | 657 KB | 60 | 0,64 ms | 21% da tela | 37% |
| `cineclube` | 646 KB | 60 | 0,50 ms | 30% | 20% |
| `torre` | 675 KB | 60 | 0,53 ms | 27% | 38% |
| `saude` | 680 KB | 60 | 0,52 ms | 27% | 44% |
| `telas` | 333 KB | 60 | 0,46 ms | 8% | 21% |
| `cafe-vapor` | 597 KB | 60 | 0,42 ms | 10% | 13% |

"Muda" conta pixels com diferença maior que 10 em 255 em algum canal. Inclui luz e sombra, não só deslocamento.

**Teste do rígido.** Com a luz congelada e o vento andando, comparei seis instantes, só fora das máscaras e de uma margem de cerca de 14 pixels em volta delas. A diferença máxima foi 0 em `mercado`, `torre`, `cineclube` e `telas`, 1 em `saude` e 5 em `cafe-vapor` (média 0,002). Na mesa do café, a área do vapor ficou fora da conta. Com a luz ligada, a parede muda de claridade, e isso é intencional.

## Custo e cuidados no Ren'Py 8.5.3

- Uma textura de 1536 × 1024 ocupa cerca de 6 MiB na memória de vídeo. A prévia carrega dia e noite, perto de 35 MiB por cena externa. No jogo a hora é fixa em cada cena, então bastam a arte, o fundo e a máscara daquela hora, perto de 20 MiB.
- Usar `renpy.register_shader` com nome próprio, como já fazem `rw.atelie` e `rw.coworking_tela`. As várias texturas entram por `Model().texture(...)`. O piloto precisa confirmar quantas texturas cabem no build web e em aparelhos antigos. Se faltar espaço, juntar máscaras em canais ou desenhar as copas em outra passada.
- O tempo do lugar deve ser um contador próprio, que para com escolha, mensagem ou atividade. `u_time` sozinho não serve, porque continua correndo.
- Folhas, pétalas e aves cabem em `SpriteManager`. O pouso no chão e a sombra pedem regra própria, que `SnowBlossom` não oferece.
- A entrada da câmera fica em ATL. A camada próxima anda um pouco mais que o fundo.
- As telas não precisam de shader para o conteúdo: cada monitor é um displayable pequeno, atualizado poucas vezes por segundo. O shader só soma a luz.
- Ligar tudo a `persistent.vida_movimento` e manter a ilustração parada como alternativa. Hoje o texto da opção fala só dos personagens e teria de mudar.
- Personagem em cena recebe a luz da sala. Em `telas`, o sprite precisará de um tom frio por `matrixcolor`, senão parece colado.

## Quanto movimento cabe em cada tipo de lugar

É um guia de coerência, sem limite de quantidade.

| Lugar | O que combina | O que evitar |
|---|---|---|
| Chegada ao ar livre | Movimento amplo: nuvens, copas, folhas, aves, sombra passando, câmera entrando | Vento igual em todas as plantas, construção que ondula |
| Rua ou praça durante uma conversa | O mesmo lugar depois da chegada, com o vento mais calmo e rajadas ocasionais | Folha passando sobre o rosto de quem fala |
| Fachada à noite | Luz que acende e apaga, letreiro, insetos nas lâmpadas, nuvem discreta | Pisca-pisca rápido e muitas luzes mudando juntas |
| Escritório de dia | Telas ativas ao fundo, sol se mexendo na parede, árvore atrás do vidro | Luz de tela forte competindo com o sol |
| Escritório à noite | Telas como fonte principal de luz, com cor e alcance visíveis | Todas as telas trocando ao mesmo tempo sem motivo |
| Café e copa | Vapor bem visível, luz quente, movimento do lado de fora da janela | Vapor cobrindo rosto ou texto |
| Conversa séria ou triste | Um movimento lento e contínuo, como chuva, cortina ou luz | Movimento alegre ou novo no meio da fala |
| Escolha, mensagem ou atividade | Tudo para com suavidade | Qualquer coisa andando atrás do texto a ler |

## Como refazer as camadas

Os programas que geraram as texturas eram temporários e foram apagados. O caminho para repetir com outra arte:

1. Conferir se dia e noite estão alinhados. Diferença de mais de 1 pixel aparece como fantasma.
2. Marcar copas por região desenhada à mão mais regra de cor. Recorte automático puxou pedaços da fachada.
3. Marcar o céu por cor e excluir morro, vidro e estátua à mão.
4. Completar o fundo atrás das camadas móveis espelhando o que está ao lado. Em calçada e canteiro, completar na mesma linha horizontal.
5. Guardar o peso do vento sem perda e com zero exato longe das plantas. Compressão com perda criou riscos no telhado.
6. Comparar vários instantes com a luz congelada. Fora das máscaras, a diferença deve ser zero.

## Limites conhecidos

- O fundo completado é inventado a partir da vizinhança. Aparece por pouco tempo no começo da chegada, principalmente em `saude`, em volta dos troncos próximos.
- As folhas de cada copa se movem em bloco suave, não uma a uma.
- `cafe-vapor` amplia mais de duas vezes o recorte do balcão, que por isso fica mais macio que a mesa. No jogo, esse enquadramento pede arte própria. A atendente fica imóvel.
- Em `telas`, a paisagem da janela não se mexe, e o texto dos monitores do fundo é pequeno demais para ler. A luz é uma aproximação pintada, não um cálculo físico.
- A hora intermediária mistura as pinturas de dia e de noite. Serve para comparar, não é um entardecer desenhado.
