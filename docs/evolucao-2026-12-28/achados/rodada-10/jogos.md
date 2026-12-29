# Frescobol e Xô, Pombo! com fases, rodada 10

29/12/2026. Proposta. Nada mudou em `game/`. Código em `prototipos/jogos10.js`, com os protótipos `frescobol10`, `pombo10` e `jogos10`. Ele funciona sem o `jogos9.js`.

Cada jogo ganhou uma tela que mostra as fases e deixa começar em qualquer uma. Ela só existe na prévia, e a rodada feita por ali não conta no recorde.

## Frescobol: cinco momentos

São os mesmos 75 segundos, ou 36 trocas no Sem pressa. A manhã abre e o pôr do sol fecha. Os três do meio trocam de ordem a cada rodada.

| Momento | O que muda no jeito de jogar |
|---|---|
| Manhã calma | A bola cai perto. Ninguém atravessa |
| Vento | O vento entorta a bola e empurra a queda para um lado. No meio do momento ele vira |
| Maré alta | A água sobe e você sobe junto. O caminho encurta e a bola chega antes. Passa o menino da boia |
| Praia cheia | Passam o caramelo, o vendedor de mate e a boia, um por vez. A bola que toca neles muda de rumo e vale 25 |
| Pôr do sol | Bola alta e lenta, cada troca vale o dobro |

O nome do momento aparece riscado na areia, embaixo da bola, e fica escrito no alto. A mudança só vale para a próxima bola da dupla. As duas primeiras bolas de cada momento, e toda bola desviada na sua direção, mostram onde vão cair.

## Xô, Pombo!: mesas com e sem pão

| Mesa | O que os pombos querem | O que muda |
|---|---|---|
| 1. Pão na chapa | Quatro pães | Ensina a regra |
| 2. Mesa sem pão | Colher, chave, óculos e açúcar | Sobem mais devagar, porque pesa. Dá tempo de fazer devolver |
| 3. Revoada | Nada | Três bandos atravessam a tela. Uma seta avisa o lado. Nada a perder |
| 4. O Síndico | Dois pães | Guarda-chuva aberto protege |
| 5. O último pão | Um pão só, no meio | Todos vão para o mesmo lugar |

Depois da quinta, voltam sem pão, revoada, Síndico e último pão, um pouco mais difíceis. O Sem pressa tem as quatro primeiras.

### O papel do pão

Antes o pão era três coisas: alvo dos pombos, escudo que segurava a sua água e pontos no fim. **Agora é uma só: é o que eles querem.**

- A rodada abre com uma seta no pão: “Os pombos querem este pão”.
- O primeiro pombo abre as asas em cerca de um segundo. Uma linha mostra o pedaço que ele quer.
- Ele pega e sobe com o pedaço no bico. Molhado no caminho, devolve.
- A água passa por cima da mesa.
- Se levarem tudo, a rodada não acaba. Vem outra mesa, sem o bônus daquela.

Nenhum pombo se machuca. Molhado, ele reclama e vai embora.

**Pontos:** o primeiro pombo de cada mesa vale 10, os outros 4, e no ar 15. Mesa limpa vale 20 vezes o número dela, menos o que levaram. Do terceiro acerto seguido em diante, cada um vale mais. No Sem pressa, cada acerto ganha 8 pontos a mais e a sequência conta desde o segundo.

## Simulação

Mediana de 300 partidas por linha. São robôs, não gente. No Frescobol, a dupla é a do jeito Guto.

| | Fraco, antes | Fraco, agora | Médio, antes | Médio, agora | Bom, antes | Bom, agora |
|---|---|---|---|---|---|---|
| Frescobol | 443 | 437 | 928 | 901 | 1811 | 1891 |
| Frescobol, Sem pressa | 1097 | 1096 | 1362 | 1343 | 1762 | 1744 |
| Xô, Pombo! | 901 | 930 | 1125 | 1266 | 1825 | 1753 |
| Xô, Pombo!, Sem pressa | 608 | 727 | 1535 | 1483 | 1845 | 1880 |

- **Nenhum recorde nem nível precisou mudar.** Os 1760 da TIA NEIDE ficam na mediana do robô bom. Os 1800 da NO DOBRO ficam abaixo da mediana dele no Sem pressa.
- O Pingo continua com 10: um toque e largar deu 10 em 1.000 sementes.
- O jogador médio do pombo faz uns 13% a mais e o fraco do Sem pressa, uns 20%. A água não para mais no pão, então erra-se menos.
- No Frescobol com o jeito Danilo, o bom subiu de 1927 para 2031, por causa do dobro no fim.
- Todos os robôs chegam ao Síndico. Ninguém fica preso na primeira mesa.

Para repetir: `node achados/rodada-10/ferramentas/simula-jogos.js 300`.

## Jorge e a TIA NEIDE

As prévias diziam só que ele não sabia na semana 7, o que continua certo. Agora a cena da Ingrid avisa que ele descobre na 8, e a lista do Corporativo diz isso na semana 8. A fala da descoberta não está aqui. O item 2 das dúvidas de `rodada-9/jogos-na-historia.md` está vencido.

O convite do Edson termina com “Só não molha o pão”. Ainda funciona como graça, mas não é mais regra do jogo.

## O que foi conferido

No navegador, sem placa de vídeo, em 1500 e 390 de largura:

- Todas as telas, sem texto cortado, rolagem lateral, erro ou botão menor que 44 px no celular.
- Rodadas inteiras jogadas por um robô, nos dois jogos e nos dois modos, com as cinco fases.
- Só de teclado, do Tab até o fim da rodada. Durante a partida, as teclas foram simuladas dentro da página. No Sem pressa do pombo, com as teclas 1 a 7 e espaço.
- Pausa, sair no meio, começar numa fase, movimento reduzido, e o 9 e o 10 na mesma página.

## O que não foi testado

- Nenhuma pessoa jogou. Falta saber se o pão ficou claro e se as fases divertem.
- Celular de verdade, Safari e Firefox. O toque foi simulado, e o robô movia a raquete e o borrifador direto pela posição.
- Som, leitor de tela e jogar só de ouvido. Conferi os textos da voz, sem ouvir.
- O jogo em Ren'Py.
