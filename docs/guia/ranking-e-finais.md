# Ranking, finais e o convite

Contas em `game/logic/finais.rpy`, textos e limiares em `game/data/finais.rpy`, telas em `game/scripts/mechanics/finais_tela.rpy`, desfecho em `game/story/epilogue/desfecho.rpy`. Testes: suítes `finais`, `finais_telas` e `namoro`.

O ranking lê o que a partida guardou e não concede nada durante o jogo. **O namoro não vale pontos**: quem não quer romance pode chegar a S+. Terminar não certifica domínio, e a retrospectiva diz isso.

## Pontos (100)

| Parte | Máximo | Conta |
|---|---:|---|
| Entrega | 30 | consistente 30, pendente 18, em revisão 8, sem demonstração 0 |
| Decisões | 25 | 1 por decisão sem apoio e 0,7 com revisão guiada, sobre as decisões da rota (15 na saúde, 30 na startup, 24 no corporativo). Contam as melhores respostas, então responder a mais uma nunca reduz a nota |
| Notebook | 10 | proporção dos 8 registros |
| Escrita e planejamento | 5 | 2,5 pela escrita confirmada (1 se pendente) e 2,5 pela cobertura do plano |
| Amizades na equipe | 15 | soma das amizades sobre a meta: 32 na saúde, que tem oito pessoas, e 28 nas outras |
| Vida fora do estágio | 10 | 2 por favor concluído e 1 por passeio ou encontro diferente; ficar e descansar na areia são o mesmo passeio. As conversas que continuam na cidade (`GENTE_ENCONTROS`) e as visitas a Rafa na cozinha não somam |
| Cenas e jogos extras | 5 | 1 por conquista extra e 0,5 por registro extra; as duas do namoro não contam |

| Letra | A partir de | Condição |
|---|---:|---|
| S+ | 95 | entrega consistente |
| S | 85 | sem falha crítica |
| A | 70 | sem falha crítica |
| B | 55 | teto de quem entrega com falha crítica |
| C | 40 | |
| D | 0 | |

As seis letras são alcançadas nas três rotas pela suíte `finais`, com a bancada ensaiada de verdade.

## Finais

O final de carreira e o de vida são independentes, então há 16 combinações. O álbum guarda os oito em `persistent.rw_finais`: cada final entra só depois da cena dele, com a rota em que apareceu, e o cartão usa a arte dessa rota. A melhor letra entra quando aparece na retrospectiva.

| Carreira | Quando |
|---|---|
| Convite para ficar | entrega consistente e letra A ou maior |
| Estágio renovado | entrega consistente com B ou C, ou pendente com B ou maior |
| Mais um ciclo, com mentoria | consistente com D, pendente com C ou D, ou falha crítica com B |
| Despedida com plano de correção | falha crítica ou sem demonstração, com C ou D |

| Vida | Quando |
|---|---|
| Com Joice | namoro aceito pelos dois |
| Amizade com Joice | resposta dada no encontro, ou amizade 2 e três encontros com ela |
| A turma | 75% da meta de amizades da equipe e dois favores concluídos |
| Foco no trabalho | nenhum dos anteriores |

## O convite

O encontro com Joice está em [Um convite](../roteiros/favores/22-um-convite.md).
