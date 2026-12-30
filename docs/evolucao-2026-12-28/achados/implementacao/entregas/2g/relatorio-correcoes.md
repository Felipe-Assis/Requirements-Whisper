# Frente 2G: correções da revisão

Claude Opus 5.6, esforço high (configurados pelo Orca, `ctx_45668aa73166`). Branch `evo/2g`, com a main até `bae59e04` (merge `32c7e6bd`). Sem push.

| # | SHA | Correção | Antes | Depois |
|---|---|---|---|---|
| 1 | `082315fd` | A pausa conta como usada desde o começo da partida e isso fica no save, sem pontos nem partida | 3 casos falham | passam |
| 2 | `b12d1da1` | Todo menu do jogo solta teclas, para os sons e pausa. Vale também para o menu de acessibilidade, que abre por cima | 6 casos falham | passam |
| 3 | `e2afff26` | Q ou o botão "Ouvir os pontos (Q)" diz o total | 6 casos falham | passam |
| 4 | `3afe9477` | "Última peça" no relógio, aviso escrito e falado, regra na capa, queda sozinha em 5 s | 1 caso falha | passa |
| 5 | `959a1890` | "200 pontos, ou 3 rodadas" e "450 pontos, ou 6 rodadas" | 1 caso falha | passa |

Os 17 casos falharam no código anterior e os 13 antigos passavam: `correcoes-antes.txt`. No caso 3, o código antigo não tinha a função, então a falha mostra só a ausência. Versão final: `correcoes-depois.txt`.

## Versão final
| Prova | Resultado |
|---|---|
| `evo_jogos` | 30 casos, 134 verificações, passou |
| `evo_apps` | passou, 9 verificações |
| `dispositivos` | passou, 33 verificações |
| `celular_feedback` | passou, 49 verificações |
| Lint | limpo |
| Comparador, 60 partidas dos três jogos | 0 diferentes, diferença máxima 3,35e-10 |
| Comparador, mais 600 só da louça | 0 diferentes. Em 97 das 300 com tempo, a última peça foi solta depois da visita; a mais lenta usou 1,5 dos 5 s |

Capturas do que mudou, no texto normal e no maior: `correcoes/`.

## Como ficou
- **Pontos por voz:** o motor não avisa quando a voz termina. O jogo estima a duração da dica pelo tamanho do texto; o total espera esse tempo ou sai junto com a próxima fala. O botão só aparece com a leitura em voz ligada. Durante a partida ele é do dedo e do mouse, porque Enter e setas são do jogo; na pausa o teclado também chega nele.
- **Capa na pausa do trabalho:** o aviso "Uma rodada usa a sua pausa" some depois que ela foi usada.

## Textos novos (`textos-novos.md` atualizado: 544 no total)
- Ouvir os pontos (Q)
- Ouvir os pontos. Tecla Q
- Q diz os seus pontos.
- %s pontos.
- %s pontos, ou %s rodadas
- Última peça
- Última peça!|Ela cai sozinha em %s segundos
- Alterado: "Quando a visita chega, em 75 segundos, ou na terceira quebra. A última peça ainda vale: solte em 5 segundos, ou ela cai sozinha"

## Pendências
- Não ouvi a voz sintetizada de verdade: conferi o texto enviado a ela. Também falta aparelho físico e build web.
- Uma execução da suíte travou antes do primeiro teste, ao iniciar o vídeo por software, com outras frentes rodando o Ren'Py. A seguinte iniciou normalmente e não se repetiu.
- O pior quadro (cerca de 60 ms), citado na revisão, não foi tratado aqui.

A cópia de teste foi apagada.
