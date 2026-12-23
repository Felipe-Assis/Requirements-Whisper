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
| 8 | `evolucao25d-joice`, com as poses refeitas | `a755dbc7` | `f9f4dd3b` |
| 9 | `evolucao25d-joice`, só o changelog | `33f6aa59` | `e1527c7d` |
| 10 | `evolucao25d-joice`, manifesto de som | `9b744d12` | `03996c16` |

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
| Joice só aparecia sentada nos encontros da semana | recebe de pé no café, no sofá e no tapete, senta em seguida, e se despede de pé no campus; corte com escuro curto, sem fundir as poses, e sem mudar falas (`86569965`) |
| Rafa bocejando em todas as falas do jantar e no mapa | pose acordada nova, `amigo/neutral.png`; o bocejo fica na `st_03` (`ff92d3fa`) |
| Risadas de Joice e 47 retratos parados | piscam e mexem a boca na caixa de fala; no chat só piscam; a grade de contatos e o mapa seguem parados (`ff92d3fa`) |
| Fala com dentes cerrados quase o tempo todo em 60 das 485 poses | terceira forma de boca (`boca_aberta` ou `boca_dentes` em `rostos.json`): os dentes ficam em 12% da fala; `tools/rostos/bocas.py` gera e recorta |
| 37 trocas que fundiam duas poses da mesma pessoa, vistas na branch de Joice | já corrigidas pelos grupos Startup, corporativo e Saúde antes da junção; restavam 3, nas reações do documento, corrigidas em `067a1623`. `tools/test_fusoes.py` agora lê a história inteira e as telas, com todas as personagens |
| Resto de recorte na borda esquerda de três retratos (`co_mentora`, `developer_project`, `developer_quality`), visível na caixa de fala | apagado |
| Um save antigo com rosto na tela quebrava o jogo depois das bocas novas (o rosto salvo não tinha o campo novo e podia citar recorte apagado) | ao carregar, o rosto recebe as peças de hoje; teste `save_antigo_recebe_as_pecas_de_hoje` |
| Lorena sentada virava a pose em pé no mesmo lugar, na inspeção da st_11 | continua sentada (`067a1623`) |
| 35 planos da Startup, do corporativo e das fachadas fora do manifesto de som, o que reprovava `tools/audio/test_bindings.py` | declarados com o som que já tocavam (`0d257f31`) |

Peças de boca retiradas de `game/images/rostos/` porque a nova forma tomou o lugar delas e nada mais as usa:
`developer_quality__mesa_serious`, `developer_quality__mesa_thinking`, `developer_requirements__mesa_serious`,
`developer_requirements__mesa_thinking`, `figurinos__emily_campo_thinking`, `figurinos__joice_casual_preto_positive` e
`st_mobile__thinking` (todas `__boca.webp`; a última versão está no commit `ff92d3fa`).

## Poses novas comparadas com as originais

Uma imagem de cada pose nova (desde `e6563980`) foi posta ao lado de uma original da mesma pessoa, com o rosto no mesmo
tamanho, e olhada em folha. A cor da pele foi medida entre os olhos e a boca. O tamanho do rosto em tela foi medido nos
quadros do piloto e os pares mais desiguais foram olhados: a diferença vem da distância até a câmera.

Reprovadas na comparação e o que foi feito:

| Pose | Motivo | Situação |
|---|---|---|
| `joice abraco_neutral` | mais magra que a do campus | redesenhada em `a755dbc7` |
| `joice notebook_neutral` (favor "Final, agora vai") | quadril e pernas mais finos que os da pose do campus | redesenhada em `a755dbc7` |
| `aline faixa` | cintura, quadril e saia mais estreitos | redesenhada |
| `aline_banco` | cabelo puxado para o rosa e pele mais clara; o corpo está certo | só a cor corrigida |
| `developer_requirements recepcao` | pele mais clara e alaranjada que a original | só a cor corrigida |
| `developer_requirements entrevista_*` | pele mais clara, contorno mais grosso e tênis branco em vez de azul | redesenhada |
| `favor_nina cadeira_*` | pele bem mais clara que a original | só a cor corrigida |
| `doutora_1 mesa_*` | calça e sapato pretos em vez de cáqui e marrom; a mesa cobre na cena 6 | redesenhada |
| `nara mesa` | topo do cabelo cortado na borda da tela | remontada sem o corte |
| `co_legado chegada` | um pouco mais magro; caso de fronteira | redesenhada |
| Demais poses de lugar de Joice (café, HD, celular, escrivaninha, laboratório, mural, tapete) | refeitas a pedido do dono junto com as duas acima | redesenhadas e conferidas ao lado das originais |
| `doutora_2 mesa_*` | contorno mais grosso e pele mais viva que as da original | redesenhada |

## Conferências no estado final

| Conferência | Resultado |
|---|---|
| Lint | sem apontamentos |
| Testes Python em `tools/` | 732 passaram, 2 pulados |
| Autopiloto oficial, primeira e última opção nas três rotas | 6 de 6 chegaram ao epílogo com 8 de 8 registros, sem erro, imagem ou som faltando |
| `favores_campanha` completa | 30 de 30, em cópia anterior às bocas, aos retratos e a Joice de pé |
| Suítes do jogo das áreas mexidas | 91 suítes de saves, retorno de falas e encenação, repetidas como instalação nova (sem `game/saves`): passaram. O caso opcional `save_original_defaults_e_continuidade` pede um save externo e não rodou |
| Saves antigos (`*_carregado`) | joice 6, planos 7, corp 3, g1 12, planos_saude 24, g2 13, g3 80: todos passaram |
| Trocas de pose com fusão, na história inteira | nenhuma (`tools/test_fusoes.py`) |

Testes que esperavam a encenação antiga e foram atualizados: `versoes_joice` (Joice de pé e sentada),
`informacoes_cenarios` (contato e ilustração na Mostra), `interiores_integracao` (consultório no plano da mesa),
`localidades_cenarios`, `rostos_vivos`. `mainquest_documentos` e `figurinos_expressoes` não fechavam documentos
que a `main` já mostrava na história.

Falhas vistas por outra sessão num worktree limpo:

| Suíte | Causa | Correção |
|---|---|---|
| `celular_feedback` (3), `emotes_personagens` (5) | teste: com as transições ligadas (padrão), a suíte saltava da abertura antes da primeira fala, sem ponto de retorno. As duas também falham na `main` limpa; as cópias daqui escondiam, com transições desligadas por outras suítes. Quem joga não é afetado | `game/tests/global.rpy` fixa as transições antes de cada caso |
| `planos_startup` (1) | teste: o limite de posição não contava a escala, e Davi foi para x 1790 no fundo do terraço, inteiro na tela | limite proporcional ao tamanho da figura |
| `figurinos_expressoes` (2) | teste: não fechava o documento da st_03 | `80b1ce68` |
| `revisao_aprendizagem` (2, já na `main`) | teste: clicava em "Rever guia de uso" sem rolar as Preferências; o botão funciona | o teste rola antes |
| `corp_save_carregado::classificacao` | falta dos saves de `corp_save_base`, gerados antes em `e6563980`; com eles, 3 de 3 | a suíte agora acusa isso na hora |

## Pendências

- Topo do cabelo de Lorena e de Bia fica um pouco atrás da faixa do lugar, no bandejão.
- A história da Startup usa o coworking do pôr do sol a partir de 13h40; no tempo livre ele só entra às 16h.
- Os prints da campanha no guia visual são anteriores à evolução 2.5D; os dos favores foram refeitos.
- `tools/audio` tem testes que precisam de `soundfile` e `pyloudnorm`, que não estão instalados aqui; só `test_bindings.py` rodou.
