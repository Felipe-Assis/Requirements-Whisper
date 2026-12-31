# Rua da Ladeira · estudos de J17

Na [segunda visita de O robô sou eu](../final.md), Yasmin dá as ordens e quem joga atravessa o largo até a birosca. As duas escolhas são independentes. Abra cada imagem para ver em tamanho cheio.

## O largo no fim da tarde

| B2 · Na porta de casa | C2 · Debaixo da árvore |
| --- | --- |
| [![Escada diagonal, conserto de moto junto ao mural do passarinho e dominó ao lado da birosca](largo-b2.png)](largo-b2.png) | [![Trança no banco, bicicleta junto à subida e mural de peixes atrás da moto](largo-c2.png)](largo-c2.png) |

Em B2 e C2, nove moradores dividem o largo e as lajes. A janela da avó fica à esquerda e a birosca à direita. Os três varais continuam visíveis em 16∶9. Para mostrar também a pipa e o alto do morro, alinhe o recorte ao topo. O recorte central dá mais espaço ao chão.

### Primeira rodada

| A · Escadaria central | B · Escada na fachada | C · Banco à sombra |
| --- | --- | --- |
| [![Janela verde, escadaria e banca de frutas](largo-a.png)](largo-a.png) | [![Janela azul, moradora regando as plantas e birosca de azulejo](largo-b.png)](largo-b.png) | [![Janela com vaso suspenso, vizinhos conversando e balcão amarelo](largo-c.png)](largo-c.png) |

Compare com a [entrada do Pontes](../../../../../../game/images/favores/bg/pontes_exterior.png) e a [subida da rua](../../../../../../game/images/planos_g2/pontes_rua_fundo.webp). Em B, os três varais ficam abaixo das lajes. Em A e C, o mais alto fica perto da borda superior. Se um desses dois entrar no jogo, confira o recorte em 16∶9 para manter as três pistas à vista.

## Yasmin aos dez anos

| A · Camiseta de planeta | B · Jardineira com melancia | C · Óculos e tranças |
| --- | --- | --- |
| [![De mãos nos bolsos e uma sobrancelha levantada](yasmin-a.png)](yasmin-a.png) | [![Rindo, com as mãos atrás das costas](yasmin-b.png)](yasmin-b.png) | [![Concentrada, olhando para o chão](yasmin-c.png)](yasmin-c.png) |

## Samuel, dez anos, quase onze

Ao lado de Yasmin, Samuel mostra a tampinha com que marca o lugar do robô. Compare [A, camisa de time](samuel-a.png), [B, sardas e mangas de cor](samuel-b.png) e [C, tranças e faixa verde](samuel-c.png). As três figuras têm a mesma escala de Yasmin. A folha de comparação espelha Samuel para ele olhar para ela. Os sprites preservam a orientação original.

## Plano F, a vista da laje

[A, a escada e a antena](laje-a.png) deixa a pipa contra o céu. [B, a curva e a rabiola](laje-b.png) mostra a rabiola sobre as telhas. Ambas deixam espaço para a dupla de costas junto à mureta. A referência dos dois picos é a janela do ônibus. A cobertura da Torre segue a miniatura do mapa.

## Origem e receita

Estudos originais gerados em 30/12/2026 com a ferramenta integrada `image_gen` do Codex, usando apenas as referências do projeto. O [estilo C](../../../../../arte/README.md) segue Emily. A proporção de Yasmin foi adaptada à idade. Os estudos aguardam escolha antes de entrar no jogo.

Na raiz de uma cópia completa, use [prompts.json](prompts.json) com `tools/arte/gerar_codex.py`. As referências estão em ordem, com caminhos relativos à raiz. O passo `largo-b` usa a saída intermediária `largo-b-base` para retirar o quarto varal. Para os três estudos de Yasmin, use fundo transparente.

B2 e C2 partem dos PNGs B e C desta pasta. Em C2, o terceiro varal passou para a varanda e a posição das duas pessoas junto ao banco foi ajustada. O último passo de ambos pinta os geladinhos na frente do freezer.

Passe [saidas.json](saidas.json) e a pasta da geração a `tools/arte/posproc.py`, com destino em pasta de revisão vazia. Os largos são PNG RGB de 1536 × 1024. Os sprites são PNG RGBA de 1024 × 1536, com a figura de 1490 px e os pés a 22 px da base.
