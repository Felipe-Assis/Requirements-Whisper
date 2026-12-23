# Changelog da junção final da evolução 2.5D

Branch `evolucao25d-final`, criada da `main` em `dd2e5aac`. Mais novo no topo. Um commit não contém o próprio SHA.

## Branches juntadas

| Ordem | Branch | Ponta | Merge |
|---|---|---|---|
| 1 | `evolucao25d-saude` | `8a5f7a5c` | `6da97e99` |
| 2 | `evolucao25d-startup` | `1ef042a0` | `f3e19c08` |
| 3 | `evolucao25d-g1` | `c1ad72b3` | `85fcb241` |
| 4 | `evolucao25d-g2` | `5d6d51ee` | `a7721461` |
| 5 | `evolucao25d-g3` | `4160997f` | `f46dc9e2` |
| 6 | `evolucao25d-corp` | `62ffd1e3` | `f5414190` |
| 7 | `evolucao25d-joice` | `aeac8f4a` | `3a9a399c` |

## O que foi corrigido na junção

| Problema | Correção |
|---|---|
| A volta suave da câmera antes de uma transição dobrava pessoas, em todo o jogo | a câmera só se move depois do `with`; `tools/test_transicoes_camera.py` acusa a ordem errada nas três rotas |
| A entrada e a saída de ilustração fundiam a pessoa pintada com a pose em cena | `cg_troca` escurece rápido quando há um rosto vivo em cena; sem ninguém, continua o dissolve |
| Sol no tampo e no chão de 12 planos noturnos | artes refeitas por `tools/cenarios/luz_noturna.py` |
| A mesinha do café ficava de dia às 18h50 na st_07 | versão noturna, que entra quando os postes acendem |
| Salas com luz de um horário e relógio de outro nas cenas 17, 19 e 20 | relógio acertado; já era assim na `main` |
| Fachada do instituto de dia às 19 h no mapa | as artes da manhã e da noite, que já existiam, foram declaradas |
| Rosto de Rayane atrás da faixa do lugar, na orla | posição e foco da câmera |
| Resto de recorte magenta em poses sentadas de Emily, da segunda médica e de Rafa | pixels recoloridos |
| `npc_roommate mesa` declarada por dois grupos, com artes diferentes | a do jantar passou a se chamar `npc_roommate jantar` |
| Rosângela por cima do rosto de Neusa e de Paulo na baia da central | ela fica atrás de quem atende, mais à direita |
| Valéria e Kauã pequenos entre os visitantes na apresentação da co_18 | mesma distância da câmera, mais espaço entre as pessoas |
| Lucas na mesma cadeira de Daiana, na cena 19 | entra de pé, à direita |
| Vinícius e Davi saindo dos ombros de Lorena na festa da st_14 | foram para perto da mesa da pizza |
| Celular de Davi na frente do rosto de Joice, no ensaio do app | Joice entra já ao lado dele |
| Coworking no pôr do sol às 15h e de manhã no minuto seguinte, na semana 1 | a abertura do tempo livre usa a mesma luz do mapa |
| Teste de Ademar à espera de uma pose que a roda do cineclube não usa mais | o teste espera a pose sentada na poltrona |
| Guia visual e catálogo sem o favor "Final, agora vai" | capítulo com prints e escolha no guia, verbete no inventário e nos favores |
| Testes dos favores que esperavam, ou não esperavam, o menu "Trocar contato" | contatos marcados no preparo; cliques antigos retirados de `varal_serie` e `varal_ensaio` |
| Contagem de favores parada em quinze | `docs/jogo-atual.md`, `docs/roteiros/README.md` e o título do guia visual, que agora conta sozinho |

## Poses novas comparadas com as originais

Uma imagem de cada pose nova (desde `e6563980`) foi posta ao lado de uma original da mesma pessoa, com o rosto no mesmo
tamanho, e olhada em folha. A cor da pele foi medida entre os olhos e a boca. O tamanho do rosto em tela foi medido nos
quadros do piloto e os pares mais desiguais foram olhados: a diferença vem da distância até a câmera.

Reprovadas na comparação e o que foi feito:

| Pose | Motivo | Situação |
|---|---|---|
| `joice abraco_neutral` | mais magra que a do campus | em refação na branch de Joice |
| `joice notebook_neutral` (favor "Final, agora vai") | quadril e pernas mais finos que os da pose do campus | em refação na branch de Joice |
| `aline faixa` | cintura, quadril e saia mais estreitos | redesenhada |
| `aline_banco` | cabelo puxado para o rosa e pele mais clara; o corpo está certo | só a cor corrigida |
| `developer_requirements recepcao` | pele mais clara e alaranjada que a original | só a cor corrigida |
| `developer_requirements entrevista_*` | pele mais clara, contorno mais grosso e tênis branco em vez de azul | redesenhada |
| `favor_nina cadeira_*` | pele bem mais clara que a original | só a cor corrigida |
| `doutora_1 mesa_*` | calça e sapato pretos em vez de cáqui e marrom; a mesa cobre na cena 6 | redesenhada |
| `nara mesa` | topo do cabelo cortado na borda da tela | remontada sem o corte |
| `co_legado chegada` | um pouco mais magro; caso de fronteira | redesenhada |
| `doutora_2 mesa_*` | contorno mais grosso e pele mais viva que as da original | redesenhada |
