# Changelog da branch evolucao25d-saude

Base: `26e1753e` (`evolucao25d-integracao`, 23/12/2026). Mais novo no topo. Um commit não contém o próprio SHA: a
entrada nasce como "este commit" e recebe o SHA no commit seguinte.

data e hora | SHA | cenas | arquivos compartilhados tocados | pendências

2026-12-23 08:47 -03 | este commit | co_03 (cozinha) | `game/logic/audio_local.rpy`: os planos entram nas ligações de som na carga; `game/tests/seis_pontos_espaciais.rpy` e `tools/test_cronologia_quarto.py`: planos novos; cena `co_03`, só a cozinha | nenhuma

2026-12-23 05:00 -03 | `333343fb` | nenhuma (o jogo já tocava certo; faltava na consulta direta usada pelo teste da integração) | `game/logic/audio_local.rpy`: `rw_audio_resolve` traduz o plano para o fundo da sala | suítes e autopiloto em andamento

2026-12-23 04:56 -03 | `58c5b281` | 3, 6, 7, 10, 12, 14, 15, 16, 18, 18.2, 19 e 20 com save antigo; merge da main (`18c480a2`) | `tools/cenarios/fusoes.py`: reconhece `corte_com_gente` como corte. Novos: `game/logic/planos_save_antigo_saude.rpy`, `game/tests/compatibilidade_planos_saude.rpy` | suítes e autopiloto em andamento

2026-12-23 02:57 -03 | `65f80d45` | 2 e 8 | cenas 2 e 8: iguais às da ponta `6b80c6bc`, sem os meus cortes, para a junção não ter conflito | somar `corte_com_gente` a `SEM_FUSAO` em `tools/cenarios/fusoes.py` na junção

2026-12-23 02:56 -03 | `f003b649` | testes | `game/tests/rostos_vivos.rpy`: o rosto da entrevista, sentado e em quadro inteiro, pode ir até 54% da altura; `game/tests/direcao_cena.rpy`: a volta da cena 21 é no ônibus; `game/tests/seis_pontos_espaciais.rpy`: pontos de parada das cenas 3 e 6 | suítes e autopiloto no fim do lote

2026-12-23 02:56 -03 | `0aa48cd1` | 10 e 21 | nenhum | refilmar as duas; suítes e autopiloto no fim do lote

2026-12-23 02:37 -03 | `bf596b6b` | 63 conversas do tempo livre, mentoria e retornos; oficina e evolução da Saúde (posições) | `game/data/intermissoes_saude.rpy`: sala de reuniões e consultório abrem no plano da mesa; `game/scripts/mechanics/oficina_saude.rpy` e `game/story/act5_implementacao/evolucao_saude.rpy`: só a posição das pessoas | nove conversas conferidas em filme, as outras só pelo padrão repetido; suítes e autopiloto no fim do lote

2026-12-23 02:37 -03 | `076ce64e` | 20 (só o corte para a equipe em V) | nenhum | suítes e autopiloto no fim do lote

2026-12-23 02:37 -03 | `e316277e` | st_15 (só o trecho no quarto) | cena `st_15` da startup, só o trecho de casa. `st_15:102` ainda dissolve duas poses da Tainá; é do grupo da startup | suítes e autopiloto no fim do lote

2026-12-23 02:30 -03 | `28dcf25c` | co_03, co_08, co_12, st_03 e st_12 (só os trechos no quarto e na cozinha da república) | cenas das outras rotas: `co_03`, `co_08`, `co_12`, `st_03`, `st_12`, só nos trechos de casa | suítes e autopiloto no fim do lote

2026-12-23 02:20 -03 | `b970025e` | 21 | nenhum | suítes e autopiloto no fim do lote

2026-12-23 02:20 -03 | `92b379c8` | 16 | nenhum | suítes e autopiloto no fim do lote

2026-12-23 02:20 -03 | `4af1d62e` | 14 | `game/scripts/mechanics/quadros_cena.rpy`: o desenho acompanha o plano do quadro, letra menor nas caixas e o desenho que sai fica no lugar durante o dissolve | suítes e autopiloto no fim do lote

2026-12-23 02:20 -03 | `5b80c2d6` | 8 (só o corte) | cena 8, já aprovada: o corte para o balcão virou `corte_com_gente` | suítes e autopiloto no fim do lote

2026-12-23 02:20 -03 | `55a90b13` | 7 | nenhum | suítes e autopiloto no fim do lote

2026-12-23 02:20 -03 | `28e7fe20` | 3 (foco novo e corte sem fundir poses) | nenhum | suítes e autopiloto no fim do lote

2026-12-23 02:06 -03 | `4a2e62ea` | 20 | nenhum | suítes e autopiloto no fim do lote

2026-12-23 02:06 -03 | `c58a5989` | 19 | nenhum | suítes e autopiloto no fim do lote

2026-12-23 02:06 -03 | `3db2ddbc` | 18 e 18.2 | nenhum | suítes e autopiloto no fim do lote

2026-12-23 02:06 -03 | `0ce2b1b5` | 17 | nenhum | suítes e autopiloto no fim do lote

2026-12-23 02:06 -03 | `74419506` | 15 | nenhum | suítes e autopiloto no fim do lote

2026-12-23 02:06 -03 | `30c2e748` | 13 | nenhum | suítes e autopiloto no fim do lote

2026-12-23 02:06 -03 | `b78d6aec` | 12 | nenhum | suítes e autopiloto no fim do lote

2026-12-23 02:05 -03 | `86285617` | 10 | nenhum | suítes e autopiloto no fim do lote

2026-12-23 02:05 -03 | `2b01aff3` | 9 | nenhum | suítes e autopiloto no fim do lote

2026-12-23 02:05 -03 | `13085509` | 6 | nenhum | suítes e autopiloto no fim do lote

2026-12-23 02:05 -03 | `63145733` | 5 | nenhum | suítes e autopiloto no fim do lote

2026-12-23 02:05 -03 | `0044c17b` | 4 | nenhum | suítes e autopiloto no fim do lote

2026-12-23 02:05 -03 | `0df57f95` | 2 (só os dois cortes) | cena 2, já aprovada: dois `Dissolve(0.3)` viraram `corte_com_gente`; `game/tests/saude_capturas.rpy` e `tools/evolucao25d/filme_saude.py` são do grupo | suítes e autopiloto no fim do lote

2026-12-23 01:18 -03 | `fdd7af0d` | 3 (reunião inicial), mais a arte e os planos usados pelas próximas | `game/logic/audio_local.rpy`: o som do ambiente reconhece os planos próximos (`RW_AUDIO_PLANOS`); `game/data/rostos.json` e `game/data/emotes_cabecas.json`: gerados, com as poses novas; `game/scripts/mechanics/quadros_cena.rpy`: quadro branco com área própria nos planos próximos; `game/tests/cenario_frente.rpy`: aceita as frentes da Saúde (`FRENTES_SAUDE`) | cenas 4 em diante

2026-12-23 00:40 -03 | `2d1609fd` | nenhuma; levantamento e brainstorming | nenhum | produção das cenas

## Rostos e movimento por cena

Rosto "sim": toda pose usada na cena tem olhos e boca em `game/data/rostos.json`. "Escurece e abre" é o corte
`corte_com_gente`, usado quando a mesma pessoa está nos dois planos (o dissolve mostrava as duas poses juntas).

| Cena | Rostos | Movimento | Se não, por quê |
|---|---|---|---|
| 1 quarto | sem pessoas | aproximação lenta da janela (aprovada antes) | |
| 2 chegada | sim | percurso lateral, corte para o notebook, deslize (aprovada antes; igual à da integração) | |
| 3 reunião inicial | sim | aberto, porta, mesa; foco em Daiana, Emily e Mateus | |
| 4 volta para casa | sim | aproximação lenta da mesa, corte para a cozinha, foco em Rafa jantando | |
| 5 preparação | sim | ônibus cresce no fundo e para no ponto; corte para a bancada; foco em Emily | |
| 6 entrevista | sim | corte para a mesa; foco passa da Dra. Nathalia para a Dra. Michelle no relato da perda | |
| 7 classificação | sim | foco Emily, depois Daiana, diante do quadro; aproximação lenta na bancada | |
| 8 café informal | sim | aprovada antes; igual à da integração | |
| 9 volta para casa | sem pessoas | cidade corre no vidro do ônibus; abre no notebook e recua; aproximação do celular | |
| 10 casos de uso | sim | foco em Emily, Lucas entra e puxa o foco, volta para ela; aproximação no fecho | |
| 11 almoço | sim | aprovada antes | |
| 12 inspeção | sim | câmera vai ao quadro; Daiana puxa o foco e Emily responde; aproximação no fecho | |
| 13 volta para casa | sem pessoas | ônibus; deslize pela escrivaninha; aproximação na frase da disciplina | |
| 14 arquitetura | sim | foco no quadro; telão da Dra. Michelle, depois Joseph | |
| 15 aniversário | sim | porta em foco atrás do bolo, Mateus caminha e a câmera recua; aproximação no agradecimento | |
| 16 gerenciamento | sim | Robert, Emily e recuo no projetor; bancada com troca de foco; aproximação lenta à tarde | |
| 17 estudos | sim | foco em César, deslize para o notebook; aproximação da escrivaninha em casa | |
| 18 codificação | sim | foco Joseph e César; aproximação na avaliação; Daiana e Lucas à noite | |
| 18.2 codificação final | sim | aproximação de Joseph e recuo lento; Emily chega pela direita; foco Daiana e Lucas | |
| 19 testes | sim | abre em Daiana e desliza até Mateus; aproximação lenta; corte rápido no resultado | |
| 20 deploy | sim | foco em Robert; três opiniões, três focos; recuo que revela a equipe em V | |
| 21 avaliação | sim | ônibus; deslize pela mesa do consultório; aproximação na despedida; foco em Emily e na equipe | |
| Epílogo | sem pessoas | não mudou | a tela é de conquistas e o quarto final é interativo; a câmera moveria os alvos de clique |
| Tempo livre (63 conversas) | sim | quatro usos alternados: aproximação lenta, deslize, aproximação no fecho, abre perto e recua | |
| Aberturas de semana, descanso no café e na praça | sem pessoas | corte do mapa para o lugar | uma ou duas linhas de narração antes do mapa |
| Casa nas outras rotas (co_03, co_08, co_12, st_03, st_12, st_15) | sim | notebook e recuo, deslize ou aproximação, um por cena; foco em Rafa na cozinha | |

## Cenários originais

Escolha por cena. "Aberto" é o cenário original:

| Cenas | Planos | Por quê |
|---|---|---|
| 1, epílogo | só o original | cena curta de interação ou tela de conquistas |
| 2, 8, 11 | aberto e próximo | aprovadas antes |
| 3, 6, 10, 18.2 | aberto e um ou dois próximos | o aberto situa a sala, o próximo fica com a conversa |
| 7, 12, 14, 16, 20 | aberto, quadro e bancada | cenas longas: o plano muda junto com o assunto (quadro, código, decisão) |
| 15 | dois abertos (antes e durante a festa) e o bolo de perto | a surpresa pede a porta e o bolo no mesmo quadro |
| 17, 18, 19 | aberto e bancada, em mais de um horário | trabalho à mesa; o aberto volta na passagem do dia |
| 5, 21 | aberto do trajeto, ônibus ou ponto e mesa | o caminho faz parte do texto |
| 4, 9, 13 e a casa nas rotas (co_03, co_08, co_12, st_03, st_12, st_15) | quarto aberto e escrivaninha; cozinha aberta e mesa quando há jantar | cenas curtas, uma troca por ambiente |
| co_03 (cozinha) | Rafa à mesa; na reação ao horário da madrugada, a cozinha aberta com ele de pé | as poses originais `base_thinking` e `base_positive` tinham ficado sem uso; voltaram |
| Tempo livre | cada conversa em um plano, o original ou o próximo | poucas falas: o plano varia entre visitas |

Nenhum arquivo de arte foi apagado. Nas cenas, os planos novos entram ao lado do plano aberto original. As exceções,
feitas antes do pedido do dono de manter os originais (ele dispensou reverter):

| Onde | Saiu da cena | Entrou | Motivo |
|---|---|---|---|
| 12, 14, 15, 16, 18 (dois pontos) e 20, fecho à noite | `escritorio_interior_noite` | `escritorio_noite_bancada` | variar o ângulo no fecho; não havia defeito. O aberto da noite continua no jogo vazio na cena 17 e com gente na 19 |
| 21, volta para casa | `transito_tarde` | `onibus_tarde` | o texto diz "No ônibus, a cidade passa pela janela"; a rua continua na ida |
| Tempo livre, sala de reuniões e consultório das médicas (dia e noite) | `sala_reunioes_tarde`, `escritorio_medica`, `saude_consultorio_noite` | os mesmos lugares, à mesa | defeito: a pessoa aparecia sobre o móvel. Os abertos seguem nas cenas 3, 6 e 21 |

## Verificação final

Feita em 23/12/2026, depois do merge da main (`18c480a2`).

- Lint limpo. 727 testes Python passam.
- Passaram no jogo: camera25d, rostos_vivos, cenario_frente, cenas_cafes, escritorios_profundidade, cena_olhar, cena_olhar_leva2, cgs, cgs_ganchos, cgs_final (com `RW_CGS_FINAL=1`), quadros_cena, direcao_cena, quarto_progresso, cronologia_semanal, narracao_continuidade, audio_cenarios, audio_direction, audio_local, audio_saidas, inspecao_arte, dispositivos, fachadas_transporte, presenca_elenco, figurinos, intermissoes, retornos_continuidade, retornos_pessoas, sa_cadastro_demonstracao, oficina_saude, evolucao_saude, mentoria_saude_sonia, rotas, ponta_a_ponta, reacoes_visuais, harmonizacao, planos_saude_carregado. As que passaram antes do merge (camera25d até quadros_cena, menos cgs_final) não foram repetidas.
- Autopiloto até o epílogo, sem erro: saúde (primeira, última, aleatório 1), startup e corporativo (primeira).
- Falhas que já existiam na base: revisao_aprendizagem (2 casos de Preferências com o guia) e seis_pontos_espaciais (12 casos; `polo_pauta` passa).
- Falham no menu de trocar contato, que essas suítes não preveem: colega_jantar e gestos_figurinos (4 casos). Nada do que elas usam mudou aqui, mas não foram repetidas na base.

## Aprendizados

data | contexto | o que aconteceu | regra prática

2026-12-23 | poses novas da Saúde | `show X positive` trocava a pose sentada pela de pé quando existia uma imagem com esse nome exato: pernas enormes na frente da mesa | em pose com prefixo (`mesa`, `entrevista`, `telao`), escrever a pose inteira em todo `show`

2026-12-23 | planos próximos | sem entrada em `CENARIO_PLANOS`, a pessoa ficou na posição padrão e pareceu flutuar (escritório à noite) | registrar o plano no mesmo commit da imagem e olhar cada horário

2026-12-23 | corte entre planos | `Dissolve` com a mesma pessoa em duas poses mostrou mãos e rostos duplicados por um instante | dissolve só quando ninguém se repete dos dois lados; senão, `corte_com_gente`. A troca de expressão entra sem transição

2026-12-23 | fotos para revisão | as capturas paradas saíam com as transições desligadas e escondiam o movimento e o defeito do dissolve | conferir também o filme (`RW_SA_FILME=1` e `tools/evolucao25d/filme_saude.py`)

2026-12-23 | suíte de capturas | a lista de cenas vinha da compilação anterior e a cena seguia para a próxima | apagar o `.rpyc` da suíte antes de rodar e limpar a pilha de retorno

2026-12-23 | câmera 2.5D | `cam25_foco(..., t=0)` seguido de `cam25_sai(...)` sem nada entre os dois apagou o fundo (quadriculado): a volta parte de uma câmera que ainda não foi desenhada | entre abrir perto e recuar, pôr uma fala, um `with` ou uma pausa, como em `co_01` e `st_01`

2026-12-23 | câmera e dissolve | nas cenas 10 e 21, a câmera voltava junto com a entrada de alguém e quem já estava em cena aparecia dobrado | mostrar com `with dissolve` primeiro e mover a câmera na linha seguinte; `tools/cenarios/fusoes.py` (integração) aponta os casos. Nela, `corte_com_gente` precisa entrar em `SEM_FUSAO`: é um `Fade`, não mistura os quadros

2026-12-23 | save antigo nas cenas da Saúde | 19 saves da versão `26e1753e`, abertos nesta: no consultório uma médica sentada, enorme, dividia a tela com as outras em pé; na 14 o telão saía cortado sobre a sala aberta; no escritório havia gente em duas escalas | `game/logic/planos_save_antigo_saude.rpy` leva a cena para o plano da pose; conferir com `game/tests/compatibilidade_planos_saude.rpy`

2026-12-23 | ler a posição de alguém logo depois de carregar | o transform do save ainda não rodou: `state.xpos` vem vazio, e ele não é o mesmo objeto que `left_zoom` | chamar `get_placement()` antes e comparar os valores, não o objeto; `xpos` vem como `position`, e a fração da tela está em `.relative`

2026-12-23 | `python hide` em teste do Ren'Py | o bloco não enxerga o `parameter` do caso, e a lista do `parameter` é lida antes de qualquer `init` | passar o valor numa linha `$` e escrever a lista no próprio `parameter`

2026-12-23 | pose trocada numa cena | ao sentar o Rafa na co_03, duas poses originais ficaram sem uso, e só o teste Python de figurinos avisou | rodar todos os testes Python (`python -m unittest discover -s tools`) antes de fechar o lote, e não só os do assunto
