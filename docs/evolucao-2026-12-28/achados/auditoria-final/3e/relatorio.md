# Frente 3E, correções da releitura do Astra

Modelo: claude-opus-5-6. Branch `evo/3e`, feita sobre `3b71cf20`. Depois juntei `evo/junta` em `6ca2623c`, com a costura das telas, e repeti a rodada.

## Commits

| Item | SHA | O que mudou | Teste (em `evo_ligacoes`) |
|---|---|---|---|
| A | `11cb3b09` | Ligar para a Vó e riscar o print acontecem na história, mesmo quando se chega pela mochila ou pelo notebook. | `vo_pela_mochila` (2), `print_pela_historia` (4) |
| B | `7ac19914` | A sexta da semana 4 e o dia do encontro ficam reservados antes de tocar. | `dia_de_cada_um` (3 rotas) e o percurso |
| 3 | `9eed6341` | Recentes mostra a figura genérica até Rafa contar que era ele. | `rosto_do_numero_desconhecido` |
| Sônia | `41ce2ac2` | O relógio chega às 19h20 antes de discar. Se já for mais tarde, Recentes mostra a hora de verdade. | `hora_da_sonia` (19h10 e 19h45) |
| Vinícius | `bf6a8d77` | As duas trocas do parecer. No caminho remoto a fala com "Oi!" continua igual. | `vinicius_nao_cumprimenta_duas_vezes` (2) |
| B | `25cf4813` | O domingo também fica fechado para o encontro depois de uma ligação. | `dia_de_cada_um` |
| Junção | `bb0fcc22` | `evo/junta` em `6ca2623c`, sem conflito. | a rodada inteira |

## A: por que não usei a troca sugerida

A mochila com `Show` e o celular com `Call(..., from_current=True)` criariam três problemas:

- com a mochila aberta por cima da fala, o avanço automático poderia andar com a história atrás dela;
- toda abertura do celular repetiria a fala no Histórico, mesmo sem ligar para ninguém;
- a pergunta que fica em cima de um menu sumiria na volta, porque só o menu se repete.

A mochila e o celular continuam no menu, como o contrato do catálogo pede. Só o que é cena sai dele. Ao tocar em "Ligar de volta" ou "Tirar print", o menu fecha, a cena começa na história e, no fim, a mesma fala volta, com a pergunta quando há um menu. `inventory_screen.rpy` não mudou.

O teste usa o botão real (`hud_mochila`, celular, aplicativo) e confere:

- `renpy.context_nesting_level() == 0` durante a ligação e o print;
- salvar no segundo menu da Vó, voltar, carregar e cair de novo nele;
- sair e terminar pelo outro acesso (Recentes e Papo), com uma linha só em Recentes;
- a fala de fundo uma vez só no Histórico;
- print pelo celular, pelo notebook e pelo notebook da mochila, com risco solto e com os botões ao lado; o risco volta igual ao carregar, e há uma entrega, uma resposta e uma comparação.

Se o pedido cair no meio de um bloco Python de várias linhas, a ligação começa na linha seguinte, porque repetir o bloco repetiria os efeitos dele. É o caso do laço de `story/interiores/ladeira.rpy`. Esse caminho não tem teste.

## B: como ficou

- Em dia reservado, o botão dá lugar a "Hoje não é um bom dia para ligar. Dá para falar com ela depois.", em Recentes e no Papo. O aviso não conta quem vai ligar.
- Os percursos de quem recusou a Vó acharam dia livre na semana 4 nas três rotas, e nunca a sexta.
- Se o encontro com Joice for no domingo da semana 4, o prazo da Vó vai até o fim da semana 5.
- No outro sentido, quem liga para a Vó no sábado ou no domingo não consegue marcar o encontro para o mesmo dia. O domingo não tinha essa trava: `logic/namoro.rpy` agora responde "O domingo já começou.", como já fazia com o sábado (`25cf4813`).

## Achado fora da tarefa

"Abrir Notas" no menu rápido usa `Call("celular_abrir", "notas")` sem repetir a fala, então a fala da tela é pulada. Vi pela leitura do código e não mudei.

## Vozes

Não mudei nenhuma fala de `ligacoes.json` ou `papo.json`. A fala nova de Vinícius ao vivo não está em lote nenhum e precisa entrar para ser gravada.

## Rodada

Sobre a junção `bb0fcc22`:

- lint limpo;
- `evo_ligacoes` 101 de 102. A falha era do caso `rosto_do_numero_desconhecido`, que mudava o estado sem pedir o redesenho da tela. Corrigi o teste e ele passou sozinho duas vezes. Não repeti a suíte inteira depois disso;
- `evo_ligacoes_percurso` 6 de 6 (três rotas, atendendo e recusando);
- `evo_celular`, só os cinco casos que abrem o celular pela mochila: 31 de 31;
- `evo_tempo::dias_das_cenas` 1 de 1.

Com a trava do domingo (`25cf4813`): `dia_de_cada_um` 3 de 3, `namoro` 33 de 33 e lint limpo. O percurso não foi repetido depois dela.

Python: `test_voz_cena`, `test_linhas_citadas`, `test_sombra_solas` e `test_fusoes` passam. `test_catalog_preservation` passa (36) lendo o contrato direto do Git, porque `docs/catalogo` não está neste checkout parcial.

`evo/junta` está agora em `a6b3a893` e junta sem conflito; os commits que entraram depois de `6ca2623c` não foram testados aqui.

Capturas em `capturas/releitura/`.

---

# Frente 3E, correções do parecer

Modelo: claude-opus-5-6. Branch `evo/3e`, com `evo/junta` em `94d5dfcd`. O relatório da primeira entrega está logo abaixo.

Conferi os dez pontos no código antes de mexer. Todos procediam.

## Commits

| SHA | O que entrou |
|---|---|
| `014a4903` | Vó, Recentes, Jorge, dia de cada ligação e lotes de voz |
| `7ea661f8` | Três mensagens por semana e o que virou conversa ao vivo |
| `800457de` | Vagas no notebook, print congelado, cabeçalho do grupo e saves no meio |
| `ca7597ea` | Transcrição da Vó sem a frase repetida |
| `46e9bae3`, `5eaf561b` | Reforço dos testes |
| `365384c4`, `e936bfa5`, `9e85970d` | Junções de `evo/junta` |

## Ponto por ponto

| Nº | O que mudou | Teste do defeito (em `evo_ligacoes`, salvo indicação) |
|---|---|---|
| 1 | A Vó só cita o que ela mesma fez, e a ficha da Saúde está no futuro. Falas da tabela. | `vo_no_papo` |
| 2 | A Vó retoma no menu em que parou, sem repetir a primeira pergunta. Uma linha em Recentes, com cada fala uma vez. O botão some e o label recusa quando há alguém na linha ou a conversa acabou. | `vo_no_meio`, `uma_ligacao_de_cada_vez` |
| 3 | A perdida diz "Tocou, e você não atendeu." até a cena que conta o motivo. "Você ligou" traz a hora e a semana do retorno. | `agora_nao_em_todas`, `hora_do_retorno` |
| 4 | Nada da ligação do Jorge entra no Histórico nem no livro, nem num jogo salvo no meio. Legenda e voltar continuam. A fala de segunda não cita duração. | `jorge_sem_transcricao` |
| 5 | Uma ligação por dia. O convite de Joice agora vem na sexta, e a ligação que colide cede. | `dia_do_encontro`, `sabado_ja_tocou` |
| 6 | Contam a Vó das semanas 2 e 8 e o Davi da 7. A exclusão por prefixo saiu do teste. | `evo_mensagens::semana_2_e_7_da_startup` e o percurso |
| 7 | A comparação das vagas fica em Documentos, no notebook, e em Notas, nas três rotas. O app do Rafa usa a fase de demonstração de `fases_startup.rpy`. | `cozinha_granago`, `cozinha_so_olhou`, `cozinha_startup` |
| 8 | O print congela os gastos da tela, e o "depois" tira só o repetido. No Compasso, vale a fase 6. | `print_com_mais_gastos`, `print_compasso_depois` |
| 9 | O risco, a ficha e a notícia ficam no jogo salvo. | `print_salvo_no_meio`, `cozinha_startup`, `cozinha_granago` |
| 10 | Cabeçalho do grupo com 516 px. | `grupo_da_saude`, com captura |

## Para onde cada ligação vai quando colide

| Ligação | Dia de costume | Dia livre |
|---|---|---|
| Vó | domingo da 3, 10h05 | segunda da 4, 8h05 |
| Rafael | domingo da 5, 19h | segunda da 6, 7h |
| Davi | sábado da 6, 7h20 | domingo da 6, 7h20 |
| César | domingo da 6, 19h | segunda da 7, 19h |
| Vinícius | domingo da 7, 20h30 | segunda da 8, 7h30 |

O encontro não some. Na semana 7, com encontro marcado, a cozinha vem na véspera. Tomás espera a semana 6 se Joice já ligou naquele dia.

## O que virou conversa ao vivo

- **Otávio, semana 2:** a pergunta do horário acontece antes do café de quinta, com a mesma resposta e o mesmo ponto de amizade.
- **Vinícius, semana 7:** ele chama você pessoalmente para ver o texto da loja, com as mesmas duas respostas.

## Encaixes, escolhas e falas

- **Falas prontas:** todas as da tabela do parecer estão no jogo, inclusive a do Vinícius ("Eu te chamei de mãe, né?"). Os identificadores são os mesmos.
- **Uma troca:** no convite do epílogo do Corporativo, ficou a frase que a coordenação já tinha posto na junção, "leram sobre a troca do sistema que o Grupo Vértice usa desde 2008".
- **Gelo da festa:** quem atendeu puxa o balde que trouxe. Quem recusou desce para buscar.
- **Túnel:** você conta ao Davi antes de ele escrever e vira a tela para Lorena antes de ela responder.
- **Vinícius:** "avisou logo" e "ouviu tudo" agora têm comentários diferentes.
- **Rafa:** cada página tem o seu fecho.

## O dia no celular

Mantive as linhas `cena_dia` da junção. Rafael, Davi, Vinícius, César e a Vó marcam o dia efetivo, conforme a ligação tenha ou não mudado. A cozinha, a manhã seguinte e o encontro também marcam o seu.

## Decisões técnicas

- **Saves:** a Vó guarda o menu em `vo_parou`, e cada menu tem um label. A despedida e o novo alô saem da transcrição.
- **Vaga:** quem escolhe "Deixar para lá" não encontra a comparação em lugar nenhum.
- **Print longo:** com mais de seis gastos, mostra seis e "e mais N", sempre com os dois repetidos.

## Vozes, para gravar

`docs/vozes/lotes/ligacoes.json` tem 119 falas e `papo.json`, 16, com o texto final. Mudaram `lig_rafa_01`, `lig_vinicius_02`, `lig_vinicius_11`, `lig_vinicius_12`, `lig_jorge_06`, `lig_ingrid_05` e `papo_vo_st_1`. `lig_vinicius_12` é a versão de segunda cedo. Nada foi gravado.

## Provas

Tudo rodou sobre `9e85970d`, o último commit da branch.

| Prova | Resultado |
|---|---|
| Lint | limpo |
| `evo_ligacoes` | 88 de 88 |
| `evo_ligacoes_percurso` | 6 de 6: três rotas, atendendo e recusando |
| `evo_mensagens` | 49 de 49. O `percurso` rodou só na Startup, nos três jeitos |
| `evo_conversas` | 7 de 7 |
| `evo_tempo::dias_das_cenas` | 1 de 1 |
| `test_voz_cena`, `test_linhas_citadas`, `test_sombra_solas`, `test_fusoes` | passaram |

Escrevi os casos novos junto com as correções e não os rodei no código antigo. O defeito de cada um foi confirmado pela leitura do código.

Nos três percursos da Startup, as semanas 2 e 7 fecham com três mensagens pessoais cada. A resposta do Davi ocupa um lugar, embora agora você escreva primeiro.

Um erro do jogo apareceu nos testes e foi corrigido: a frase de retomada da Vó ficava duas vezes na transcrição.

Capturas em `capturas/`: `grupo_saude_maior.png` é a pedida, com Texto maior. O nome fica em uma linha e a lista em duas.

## Para a junção rodar

`namoro`, `joice_tintas`, `intermissoes`, `rede`, `encontros_semana7`, `evo_gente`, `evo_celular`, `evo_final`, `evo_tempo` inteira, `rotas`, os percursos de `evo_mensagens` da Saúde e do Corporativo e o autopiloto nas três rotas.

## Pendências

- Gravar os lotes `ligacoes` e `papo`.
- Traduzir os 559 textos de `textos-novos.md`. Não rodei `translate english`.

---

# Primeira entrega da frente 3E (histórico)

Modelo e esforço: claude-opus-5-6, high. Branch `evo/3e`, base `8c52ca81`, com `evo/junta` em `410d3567`.

## O que mudou

| Código | SHA | O que entrou |
|---|---|---|
| H12 | `8462b2a3` | Onze ligações, até cinco por partida. Tela de chamada, faixa durante a conversa e Recentes com transcrição e "Ligar de volta". A do Jorge não guarda transcrição. A da Sônia depende do convite da Joice. |
| H04 | `47a333e8` | A Vó no Papo com o autorretrato torto: mensagem da abertura, mamoeiro na semana 2, ligação no domingo da 3 (dá para sair no meio e retomar até o fim da 4) e recado da 8, que muda com a rota e com a conversa. |
| C08 e P15 | `b9897731` | Rafa mostra o GranaGo na cozinha (Saúde e Corporativo). Na Startup, a página pública do ByeByeFumo ou a notícia do Compasso. |
| H09 | `238668c0` | Riscar o print do defeito com mouse, toque ou teclado e mandar no grupo. Ele volta na semana 6. |
| Encaixes | `684559c8` | Chamadas de uma linha e os comentários de quem atendeu ou não, nas cenas das rotas. |
| Junções | `8ea336ae`, `5dde7da7` | `evo/junta`, as 13 mensagens reescritas, os lotes de voz e o conserto do teste da Vó. |
| P15 e nome | `2a641d1b` | A vaga vista chega ao convite do epílogo, e o nome escolhido do colega vale nas telas. |

**Variável do P15:** grava `epi_vaga_explorada`, a da 3D, com a última empresa aberta. Quem recusa fica com `None`. Tirei o meu `vaga_explorada`.

## Provas

Sobre o resultado juntado com `410d3567`:

| Prova | Resultado |
|---|---|
| Lint | limpo |
| `evo_ligacoes` | 69 de 69 (antes dos consertos, 66: `vo_no_meio` nas três rotas) |
| `evo_ligacoes_percurso` | 6 de 6: três rotas, atendendo e recusando |
| `chat_roteiro` e `evo_conversas` | 13 de 13 e 7 de 7 |
| `evo_final.noite::p15_vaga_explorada` | 3 de 3 |
| `evo_mensagens::percurso`, Corporativo com namoro | **falha**, por causa da 3D (abaixo) |

Sobre a junção anterior (`85079db1`): oito dos nove percursos de `evo_mensagens` terminaram sem erro antes do meu limite de 900 s, e passaram `quarta_conversa_muda_de_semana` e os dois `gancho_guarda_a_semana_de_origem`.

**Vaga no epílogo:** `cozinha_recusa` prova que quem recusa fica com `None` e com a vaga de sempre. `cozinha_startup` abre dois destinos em sequência, salva, carrega e confere a vaga e a frase no convite. `cozinha_granago` confere a Startup para Saúde e Corporativo.

**A falha do percurso:** `rw_msg.fora_da_conta()` acusa `bastao:0`, o bilhete do Kauã no epílogo (J14), que entrou com a 3D. O teste não conhece esse prefixo, e a falha deve aparecer em outras rotas. É de quem cuida da 3D ou do teste. Pelo registro do percurso, as outras condições se cumprem.


Antes, nada disso existia: os comandos de ligação, a Vó fora da abertura, a cozinha e o print são novos, então não há defeito antigo a reproduzir. O caso `vo_no_meio` falhava por erro do teste: o filtro de menu não reconhecia a lista escrita no passo do teste. O jogo estava certo.

`joice_celular` 35/35 e `evo_celular` 113/113 rodaram antes de juntar `evo/junta`. Depois dela, só o caso que mudei em `evo_celular`.

**Python:** 75 de 83 módulos passam. `test_fusoes` falha por `st_16_codificacao.rpy:295` (Lorena dobrada no plano), arquivo idêntico ao de `evo/junta`: não é desta frente. Os outros sete só dão `FileNotFoundError` em `docs/arte`, `docs/catalogo` ou `docs/validacao`: `test_catalog_preservation`, `test_catalogo_extras_manifest`, `test_harmonizacao`, `test_interiores_integracao`, `test_localizacao`, `test_revisao_rayane_italo`, `test_varal_serie`. `test_full_catalog` não rodou, como combinado.

## Suítes largas para a junção rodar

`joice_celular`, `mundo_rotina`, `dispositivos`, `rolagem_toque`, `evo_celular`, `evo_mensagens` inteira (`percurso` sozinho leva uns 17 minutos: usar limite de 1500 s ou dividir por rota), `encontros_semana7`, `revisao_percursos`, `rotas` e o autopiloto nas três rotas.

## Vozes

- `docs/vozes/lotes/ligacoes.json`: 118 falas, 106 por telefone. Redirigi todas pela regra de 31/12: 254 trechos, nenhum neutro, e as palavras são as da tela.
- Os 13 áudios da Vó passaram de `papo-vo-espera` para `papo.json`, com a direção que já estava em `evo/junta`.
- `tools/voz_cena.py`: "82" se diz "oitenta e dois". `voz_cena.json` e `quem-fala.md` foram refeitos.
- Nada foi gravado. Sem gravação, tudo funciona com texto, e o botão Ouvir só aparece quando o arquivo existe.

## Mensagens

As 13 trocas entraram como vieram. Pela tabela, também ajustei as respostas de quem joga para a Vó (sem ponto final) e a do Kauã no grupo (maiúscula, sem "kkk"). As da Vó ficaram como estavam. Nenhum teste citava os textos trocados.

Também acertei cinco mensagens das ligações: acentos do Davi e maiúscula inicial do Vinícius e do César.

A primeira fala do Rafa ao telefone era "Sou eu, o Rafa" e virou "Sou eu, do quarto do lado". O nome dele é escolha de quem joga (Rafa, Rafael ou Fael), e uma gravação só não serviria para os três. Nos demais textos, "Rafa" fixo virou o nome escolhido, também em Recentes.

## Esboço e jogo

Lado a lado em `lado-vo7.jpg`, `lado-casa6.jpg`, `lado-ligacoes8.jpg` e `lado-vizinho5.jpg`, nesta pasta. Diferenças grandes:

- O fundo da chamada é liso, sem degradê, e a cena de trás escurece.
- As páginas ocupam o notebook inteiro, sem papel de parede nem abas laterais. A notícia usa a foto da torre.
- No app do Rafa se lança Café, Lanche ou Ônibus. O Rafa fala por um cartão ao lado do aparelho.
- A linha do notebook vai para Notas, no celular.
- A frase da notícia do Compasso virou "É de uso dos funcionários. Quem é de fora não tem acesso."
- No print, os textos da Saúde e do Corporativo são meus: o aprovado só cobria a Startup.

## Decisões técnicas

- O áudio da Vó não conta entre as três conversas pessoais da semana, como a ligação e o grupo.
- A mensagem do Davi na semana 7 mudou de identificador, de `st_s7_tunel` para `lig_davi_s7`, pela mesma regra.
- A Vó fica fora da amizade, dos finais e da grade de contatos.

## Arquivos fora da minha reserva

`celular_home`, `chat_screen`, `contacts_screen`, `app_granago`, `recados_semanais`, `chat_roteiro`, `scene_1_quarto`, `movimento_ambientes`, `tools/voz_cena.py`, `docs/vozes/quem-fala.md`, `docs/vozes/lotes/papo.json` e os testes `autopiloto`, `chat_roteiro`, `evo_celular` e `evo_mensagens`.

Os encaixes nas cenas das rotas deviam ser pedidos às rotas. Eu os escrevi e deixei isolados em `684559c8`, para cada uma conferir ou recusar: `scene_15`, `scene_16`, `scene_21`, `co_14`, `co_15`, `co_17`, `co_18`, `st_14`, `st_17`, `st_18` e `evolucao_vinicius`.

## Para `encaixes.md`

- **Fecha:** "3E: áudio da Vó no Papo, para ouvir de novo, e pelo menos três falas dela com voz". Falta só gravar.
- **Fecha:** o convite do epílogo vê a vaga aberta na cozinha.
- **Para as vozes:** gravar `ligacoes` e os 13 áudios da Vó.
- **Para o guia visual:** tela de chamada, faixa de ligação, Recentes, páginas da outra vaga e print riscado.

## Pendências

- **Defeito que não é desta frente:** com Texto maior, o nome "Projeto ByeByeFumo" quebra linha no cabeçalho do grupo e a lista de pessoas vaza para a conversa (`chat_screen.rpy`). Não mexi.
- **Tradução:** 533 textos novos ou alterados em `textos-novos.md`, nesta pasta. Não rodei `translate english`.

## Terceira releitura: duas ligações no mesmo dia, Ladeira e avanço automático

Feito por Opus 5.6, esforço alto, sobre `93847038`. Commits: `2091523d` (dias), `0abdcfa0` (Ladeira) e `52aed92d` (avanço automático). Nenhum texto novo ou alterado.

**Dias.** A tabela `CHAMADAS`, em `data/ligacoes.rpy`, reúne as chamadas que não estão em `LIGACOES`. O botão da Vó consulta as duas tabelas. O dia fica reservado desde que a chamada está prevista, e não só quando toca.

| Chamada | Rota e dia | Quando o dia passa a ser dela |
|---|---|---|
| Recepção do Instituto | Saúde, primeiro dia | desde o começo |
| Joice, o corte | Startup, segunda da 3 | assim que você conhece Joice |
| Joice, a impressora | Saúde, sexta da 5 | assim que você conhece Joice |
| Tomás, da copa | todas, dia livre da 5; da 6 se o da 5 já teve ligação | no começo da semana, se ele ainda vai pedir |
| Joice, depois do encontro | todas, dia do encontro | ao marcar; continua depois do sim |
| Bia, no plantão | Startup, quarta da 8 | desde o começo |
| Dra. Michelle, na entrega | Saúde, semana 8 | desde o começo; a história não diz o dia |

**Terceiro caso, achado pelo percurso.** Depois do tempo livre da semana 5, a história fica um trecho sem dizer o dia, e a Vó podia ser chamada ali. Na Saúde, ainda podia ser a sexta da impressora. Agora, sem dia definido, o botão mostra "Hoje não é um bom dia para ligar". A conversa não se perde: nos percursos sobraram dias livres na semana 4 em todas as rotas e, com encontro no domingo da 4, também o sábado da 5.

**Provas.** Pela mochila e por Recentes, no ponto de ônibus (Startup e Saúde) e às 9h08 da sexta da impressora: o aviso aparece, o botão não, e a chamada de Joice é a única do dia. Doze partidas inteiras, quatro por rota, anotam toda chamada que toca, com as de Joice, e acusam duas pessoas no mesmo dia ou um dia em que a Vó ainda caberia. Outro caso varre o roteiro e falha se uma cena nova fizer o telefone tocar fora das tabelas. Com a regra antiga, os casos do botão, os oito de dia reservado e as seis partidas com Joice falham.

**Ladeira.** Cada observação virou uma instrução, com o mesmo texto e os mesmos sons. O print pedido na primeira abre nela. Fechar, voltar, carregar com o print aberto e carregar de dentro da mochila terminam sem pedido pendente e sem print sobre outra cena. Não há outro bloco assim no jogo, e um teste acusa se aparecer. No código antigo os quatro casos falham: em dois o print não abre; os outros dois nem chegam à cena, e não investiguei se foi sobra do caso anterior.

**Avanço automático.** Com ele ligado, a mochila segura a fala por quatro segundos, a ligação anda sozinha entre as escolhas e volta à mesma fala, uma vez só no Histórico. Depois a história continua.

**Resultado.** Lint limpo; `evo_ligacoes` 120/120; percurso 12/12; `evo_ladeira` 55/55; `namoro` 33/33; `evo_gente` 100/100; `evo_plantao` 47/47; `dias_das_cenas` 1/1; quatro testes Python de linhas e vozes. Depois da suíte inteira só mudei esperas e uma leitura em quatro casos de teste, e repeti esses quatro. Sete casos antigos ligavam para a Vó sem dizer o dia; dei a eles o dia da história.

**Para a junção.** `evo/3e` junta sem conflito com `evo/junta` (`e5a1204d`) e `evo/relogio` (`d18f89f2`), mas só conferi os arquivos: nenhum teste rodou com as frentes juntas. O caso `percurso_com_joice` marca o encontro direto, sem passar pela escolha de horário. Na Startup, com a chuva de domingo da `evo/relogio`, a variante `domingo_manha` testará um horário que o jogo não oferece.
