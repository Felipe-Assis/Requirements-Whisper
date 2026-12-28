# Medidas da coordenação

28/12/2026 · versão 1.8.2 (`23a2d497`) · Windows. Contagens automáticas da coordenação (Claude Opus 5.6) sobre o roteiro e sobre três campanhas completas do piloto automático, que jogou da abertura ao epílogo escolhendo sempre a primeira opção. As três chegaram ao fim sem erro. São medidas do texto e do código, não de jogadores.

## Dá para acertar sem ler?

Menus de ensino com resposta orientada: 148. Em 78 deles há uma só opção: a "revisão guiada" depois do erro é um botão, não uma nova tentativa. Nos demais 70, a tela `choice` mostra as opções sempre na ordem do roteiro, sem embaralhar.

| Posição da resposta adequada | Saúde e comum | Startup | Corporativo | Total |
|---|---:|---:|---:|---:|
| 1ª | 8 | 22 | 5 | 35 |
| 2ª | 4 | 2 | 11 | 17 |
| 3ª | 6 | 2 | 7 | 15 |
| Mais de uma adequada | | | | 3 |

- Startup: a adequada é a primeira em 22 de 26 menus.
- Entre os 67 menus com uma só adequada, ela é a opção **mais longa em 56 (84%)**. A revisão independente recontou e chegou a 56, ou 57 quando se conta o texto como aparece na tela.
- Método: leitura do roteiro por expressão regular; o tamanho é aproximado quando há nome interpolado. A persona Nando contou por conta própria 20 de 23 na Startup, com recorte um pouco menor.

**Prova prática.** O piloto clica sempre na primeira opção. Decisões registradas como acerto sem apoio:

| Rota | Acertou sem apoio | Precisou de apoio | Acerto |
|---|---:|---:|---:|
| Startup | 28 | 8 | 78% |
| Saúde | 8 | 13 | 38% |
| Corporativo | 10 | 20 | 33% |

Com três opções, o acaso daria perto de 33%. O problema de posição está na Startup; o de tamanho, nas três.

## Ritmo

Trechos de falas sem nenhuma escolha, medidos no que apareceu na tela:

| Rota | Maiores trechos (falas / palavras) | Onde |
|---|---|---|
| Startup | 40 / 675 e 30 / 538 | Chegada, linhas 30 a 144 e 201 em diante (semana 1) |
| Startup | 25 / 427 | Fim da entrevista até a classificação |
| Corporativo | 26 / 406, 26 / 375 e 25 / 396 | Mentoria |
| Corporativo | 24 / 354 | Testes, semana 7 |
| Saúde | 25 / 455, 22 / 401 e 21 / 419 | Encontros de mentoria |

A auditoria do Sol mediu a mesma chegada da Startup só pelo roteiro (41 e 30 blocos).

## Tamanho e repetição

| Rota | Palavras de fala distintas | Só leitura, 180 palavras/min | Texto igual ao de outra rota |
|---|---:|---:|---:|
| Saúde | 20,6 mil | cerca de 1h55 | 8% |
| Startup | 21,7 mil | cerca de 2h00 | 8% |
| Corporativo | 22,0 mil | cerca de 2h00 | 8% |

O tempo não inclui decidir, explorar, minijogos nem favores que o piloto não fez. Pouco texto se repete entre rotas: há conteúdo novo de verdade para uma segunda partida.

## Salvamento automático

Conferido no código, sem teste em partida: o projeto desliga o automático por tempo (`game/logic/autosave_marcos.rpy:6`), mas mantém o do Ren'Py a cada menu (`renpy/config.py:579`, `renpy/exports/menuexports.py:169-170`). Os dois usam os mesmos 10 espaços, e os criados por menu saem sem nome. Dez gravações novas bastam para apagar da lista o marco "Semana N concluída".
