# Xô, Pombo!: o que cada coisa da mesa 2 faz

29/12/2026. Proposta. Nada mudou em `game/`. Código em `prototipos/jogos11.js`, que entra no lugar do `jogos10.js`.

## Como estava

**Era só aparência.** Colher, chave, óculos e açúcar mudavam o desenho e o nome falado. O pombo subia em 2,3 segundos com qualquer uma. Os pontos, o tamanho, a descida e a devolução também eram iguais. A única diferença real era entre as coisas e o pão, que sobe em 1,6 segundo.

## Como ficou

Uma regra só: **coisa leve sobe mais rápido.**

| Coisa | Peso | O pombo sobe em | O que fazer |
|---|---|---|---|
| Óculos | leves | 1,6 s, igual ao pão | Molhar primeiro |
| Açúcar | leve | 1,6 s, igual ao pão | Molhar primeiro |
| Colher | pesada | 3 s | Dá tempo |
| Chave | pesada | 3 s | Dá tempo |

São dois pesos, e não quatro. Óculos e açúcar jogam igual entre si, e colher e chave também. Quatro velocidades seriam difíceis de perceber numa partida.

Os pontos não mudaram: 15 para quem está levando, seja o que for. A média das quatro subidas continua 2,3 segundos.

## Como quem joga percebe

1. A placa da mesa diz “Coisa leve sobe mais rápido”.
2. Embaixo de cada prato há uma etiqueta: clara para leve, escura para pesada, sempre com a palavra.
3. Quando o pombo pega, aparece “Leve!” ou “Pesada!” no prato vazio, sem cobrir o pombo.
4. A subida mostra o resto: a pesada leva quase o dobro do tempo.
5. A voz diz o mesmo: “Um pombo pegou a chave. Pesa, ele sobe devagar”.

## Ajustes para o texto não tapar o jogo

- A dica “Molhe quem está levando” só aparece nas mesas com pão. Na mesa 2 ela cobria o pombo com a coisa.
- A dica “Acertar em seguida vale mais” passou do fim da mesa 1 para o fim da mesa 2. Antes ela aparecia junto com a placa da mesa 2.
- Em “Jogar daqui”, a mesma dica voltava a cada pombo. Agora aparece uma vez por rodada. A frase de abertura também passou a ser a da mesa escolhida, sem falar de pão onde não há.
- A segunda linha das placas ficou creme, porque o amarelo tinha pouco contraste (3,7; agora 4,8).

## Simulação

Mediana de 300 partidas por linha. São robôs, não gente.

| Xô, Pombo! | Fraco, antes | Fraco, agora | Médio, antes | Médio, agora | Bom, antes | Bom, agora |
|---|---|---|---|---|---|---|
| Normal | 930 | 927 | 1266 | 1245 | 1753 | 1745 |
| Sem pressa | 727 | 730 | 1483 | 1483 | 1880 | 1880 |

Nenhum recorde nem nível precisou mudar. O Pingo continua com 10. O Frescobol deu os mesmos números nas 18 linhas.

De cada 100 vezes que um pombo pegou a coisa, quantas ele conseguiu levar embora (robô médio, modo normal):

| | Óculos | Açúcar | Colher | Chave |
|---|---|---|---|---|
| Antes | 22 | 28 | 28 | 17 |
| Agora | 40 | 49 | 19 | 11 |

## O que foi conferido

No navegador sem janela, em 1500 e 390 de largura, e em 390 com menos movimento:

- As quatro coisas sendo levadas, a placa, a tela das mesas e o Sem pressa, olhando as capturas.
- Tempo de subida medido na tela: 1,6 e 3 segundos, também com menos movimento.
- Setas, espaço e teclas 1 e 7. O botão de pausa foi acionado por script.
- Sem erro e sem rolagem lateral. Contraste das etiquetas acima de 13.

## O que não foi testado

Nenhuma pessoa jogou esta versão. Também faltam celular de verdade, Safari, Firefox, leitor de tela e o jogo em Ren'Py.

Para repetir a simulação, use `rodada-10/ferramentas/simula-jogos.js` com `jogos11.js` no lugar de `jogos10.js` na linha do `require`.
