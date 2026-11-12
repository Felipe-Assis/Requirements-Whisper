# Auditoria das vozes e reações

Data: 2026-11-11. Inspeção estática do checkout atual, cuja versão declarada é `1.7.0-cenas`; a investigação foi motivada pelo teste da integração `1.6.1-audio`. O SDK e o jogo não foram executados. Nenhum arquivo de runtime ou história foi alterado. Sem escuta humana, não se afirma que o áudio sintetizado pronuncia corretamente o pedido.

## Checklist

- [x] Ler regras e callback, conferir banco e personagens.
- [x] Contar deixas por personagem e rota e investigar supressões.
- [x] Selecionar uma primeira leva de deixas reais e registrar correções verificáveis.
- [x] Ampliar o JSON com 25 assentimentos, percepções e dúvidas escolhidos pelo contexto, conforme direção autorizada.

TodoWrite não está disponível nesta sessão; o checklist registra as etapas da auditoria.

## Resultado

O banco existe, mas quase nunca é solicitado. Há **767 células (59 pessoas × 13 gestos), 1.534 WAVs de produção e 767 associações no manifesto de runtime**. Em 112 arquivos `.rpy` de `game/story`, foram encontrados **3.746 falas diretas de Characters e 29 falas com nome literal**. O callback reconhece apenas **36 falas diretas e três narrações**, antes do cooldown: menos de 1% das 3.775 falas diretas. Apenas **34 das 767 células (4,43%)** são alcançadas por esses gatilhos estáticos.

Os números são ocorrências no código, incluindo alternativas de menus e cenas opcionais. Não são previsão de execução nem contagem de uma partida. Falas montadas em `game/data` e enviadas por `renpy.say` (por exemplo retornos de exploração e conversas offline) ficam fora desse denominador. Narração não foi somada às falas; as três narrações com dono explícito entram apenas nos gatilhos. Comentários, traduções e testes foram excluídos. A busca analisou declarações `define ... = Character(...)`, say simples em uma linha e say com nome literal; não usa o parser/SDK Ren'Py.

## Achados por prioridade

### Alta — o reconhecimento lexical cobre uma fração mínima da história

`game/logic/audio_local.rpy:47–58` aceita somente Uhum/Aham/Hum/Ah, Sim/Não/Certo com pontuação imediata, Entendi/Combinado com pontuação imediata. Não há gatilho geral para gesto expressivo ou reação de cena. No corpus encontrado não há uma única deixa elegível para `concordancia`, `concordancia_aham`, `sim` ou `suspiro`. Os 59 suspiros e as 177 células de Uhum/Aham/Sim ficam sem chamada nessa história.

Distribuição atual: percepção 14; certo 10; dúvida 4; não 4; surpresa 2; risada aberta 2; risadinha 1; risada curta 1; risada contida 1. São somente cinco risadas em todo o corpus. Saúde tem zero, corporativo tem zero; três ficam na startup e duas nos favores.

Correção proposta: criar deixas explícitas por fala/cena, com dono e gesto, começando pela seleção abaixo. Conservar o reconhecimento lexical apenas quando a palavra gravada existe na fala. Não inferir um “Hum” pelo atributo `thinking`, pela presença de `?` nem a cada terceira fala.

### Alta — 15 IDs do banco não recebem identidade no callback

`game/logic/audio_local.rpy:275–279` procura `getattr(store, cid, None)` e registra apenas objetos `ADVCharacter`. Os 44 Characters definidos em `game/data` possuem banco; outros 15 IDs de banco não têm objeto correspondente. Assim, **195 células** não podem ser usadas por esse registro. Parte da história usa nomes literais, que não levam `rw_audio_character`: `Neusa` (7), `Supervisor da noite` (6), `Paciente` (4), `Atendente` (1), `Colega da optativa` (3), `Pessoa no corredor` (1), `Visitante` (6), `Pessoa no fundo` (1).

IDs sem Character: `ana_solicitante`, `atendente_casarao`, `carlos`, `colega_optativa`, `exp_lia`, `julio`, `neusa`, `paciente_ambulatorio`, `pessoa_corredor`, `pessoa_mostra`, `sabrina`, `supervisor_noite`, `tecnica_laboratorio`, `ticket_rodrigo`, `visitante_mostra`.

Não se deve converter automaticamente todo “Visitante” no mesmo ID: há contextos diferentes. Os sete nomes próprios/IDs restantes podem pertencer a conteúdo dinâmico fora do recorte ou a produção planejada; ausência em `game/story` não prova conteúdo removido. Correção: identificar o dono na origem e fornecer `cb_rw_audio_character` no say ou um Character estável onde necessário; validar o parâmetro contra o contrato do SDK antes de implementar. Reaproveitar as referências existentes, sem inventar novo elenco.

### Alta — o fallback `Entendi`/`Combinado` toca outra palavra

`game/logic/audio_local.rpy:55–56` mapeia `Entendi` e `Combinado` para `certo`. Nove das dez ocorrências de `certo` vêm dessas palavras; só uma contém “Certo!”. Isso já viola a exigência de não falar palavra diferente da escrita. Exemplos: `game/story/joice.rpy:77`, `game/story/favores/03_concurso_joice.rpy:47`, `game/story/rota_corporativo/co_09_historias.rpy:150`. Correção: retirar esses dois aliases ou produzir células próprias `entendi`/`combinado` quando houver demanda concreta. Uma vocalização não verbal de assentimento só serve após direção e escuta que confirmem ausência de palavra; não renomear o WAV “Certo” para fingir compatibilidade.

### Média — cooldown global também pode apagar uma deixa escrita

`game/logic/audio_local.rpy:87–91,113–115` conta todo say interativo, inclusive narrador, e exige diferença de três. A trava pertence ao diálogo inteiro, não à pessoa; a reação de um personagem pode bloquear a de outro e os risos narrados passam pela mesma trava. O evento rejeitado desaparece, sem razão no log. Contudo, **nenhum dos 39 candidatos está a menos de três says do candidato anterior no mesmo arquivo**, na ordem textual. Logo, não há evidência estática de que o cooldown explique a escassez atual; o filtro lexical já a explica. Fluxos por chamadas e conteúdo dinâmico exigem traço de execução para medir bloqueios reais.

Correção proporcional: distinguir deixa explícita de fallback lexical. Deixas dirigidas não devem desaparecer por uma contagem global de falas; interromper voz ativa ou enfileirar precisa de regra clara. Manter proteção contra skip/rollback, repetição do callback e sobreposição, e registrar causa de supressão. Medir intervalos por pessoa/tempo antes de escolher valores; não baixar a trava para produzir sons em frases sem indicação.

### Média — riso narrado depende de nome e texto fixo

As três regras em `game/logic/audio_local.rpy:93–97` dependem de “Davi”, “Tainá” e de um prefixo exato. `Davi`/`Tainá` não acompanham alterações em `NOME_*` nem tradução. A história contém vários outros risos inequívocos sem regra: doutora_2 com `(risos)`, Ivo rindo do próprio time, co_legado rindo da caneca, co_qualidade rindo da própria brincadeira. `suspiro` sequer tem caminho de seleção. Referenciar uma deixa estável da cena/linha e seu dono elimina essa dependência do nome visível.

Não usar busca solta por “risada”: há memórias, menções a rir, risoto, e risos do jogador. `game/story/joice.rpy:128` diz “Você ri”; atribuir isso a Joice seria incorreto. Também não vocalizar automaticamente mensagens escritas: `game/story/act3_especificacao/scene_12_especificacao_requisitos.rpy:207` é “(mensagem no grupo)” com `(risos)`.

### Baixa — diversidade produzida e metadados não refletem uso

O manifesto escolhe uma opção por célula; `rw_audio_speak` não alterna tomadas. Repetição pode ficar perceptível quando houver mais deixas, mas seleção aleatória não resolve a ausência atual e não é requisito desta correção. O relatório do banco ainda declara `runtime_integrated: false` apesar de o manifesto ter 767 entradas; é metadado de produção desatualizado, não evidência de áudio ausente. `human_listening: not_claimed` e a observação de que o pedido não equivale a transcrição exigem escuta antes de aprovar a semântica de cada gesto usado.

## Cobertura por rota

| Recorte de arquivos | Falas diretas de Character | Deixas atuais (inclui narração dirigida) |
|---|---:|---:|
| comum/epilogue | 0 | 0 |
| comum/favores | 314 | 6 |
| comum/interiores | 6 | 0 |
| comum/joice | 69 | 1 |
| corporativo | 1132 | 6 |
| saude | 508 | 7 |
| saude/base | 495 | 5 |
| startup | 1219 | 14 |

`saude/base` reúne os atos 1–5 (inclui abertura compartilhada e cenas da rota saúde); `saude` contém intermissões. Startup/corporativo incluem rota principal e intermissões. Conteúdo comum pode aparecer nas três partidas. As 29 falas com nome literal não estão nesta tabela; somadas ao corpus dão 3.775 falas diretas.

## Cobertura por personagem

Todas as 59 referências têm 13 células no banco. A tabela lista os 44 Characters existentes; os 15 IDs sem objeto foram listados acima e têm zero gatilhos por esse registro. “Deixas” inclui narração dirigida: uma para `favor_iara`, uma para `st_mobile`, uma para `st_mentora`.

| ID | Falas diretas | Deixas atuais |
|---|---:|---:|
| `co_dev` | 183 | 2 |
| `co_legado` | 286 | 2 |
| `co_mentora` | 244 | 0 |
| `co_qualidade` | 239 | 1 |
| `co_solicitante` | 71 | 1 |
| `co_supervisora` | 106 | 0 |
| `developer_ai` | 58 | 2 |
| `developer_coding` | 107 | 2 |
| `developer_management` | 80 | 0 |
| `developer_project` | 50 | 0 |
| `developer_quality` | 83 | 1 |
| `developer_requirements` | 190 | 3 |
| `developer_security` | 103 | 1 |
| `developer_test` | 103 | 0 |
| `doutora_1` | 78 | 0 |
| `doutora_2` | 125 | 0 |
| `favor_ademar` | 6 | 1 |
| `favor_aline` | 18 | 0 |
| `favor_bento` | 20 | 1 |
| `favor_celina` | 13 | 0 |
| `favor_dora` | 7 | 0 |
| `favor_guto` | 7 | 0 |
| `favor_helena` | 43 | 0 |
| `favor_iara` | 12 | 1 |
| `favor_lia` | 14 | 0 |
| `favor_malu` | 15 | 0 |
| `favor_nair` | 18 | 0 |
| `favor_nara` | 23 | 0 |
| `favor_nina` | 5 | 1 |
| `favor_sergio` | 18 | 0 |
| `joice` | 150 | 3 |
| `npc_roommate` | 20 | 0 |
| `saude_npc_celia` | 14 | 2 |
| `saude_npc_ivo` | 11 | 0 |
| `saude_npc_recepcao` | 9 | 1 |
| `st_ceo` | 131 | 2 |
| `st_estudante` | 115 | 4 |
| `st_mentora` | 248 | 3 |
| `st_mobile` | 213 | 2 |
| `st_npc_italo` | 13 | 0 |
| `st_npc_joana` | 16 | 0 |
| `st_npc_rayane` | 26 | 1 |
| `st_qualidade` | 249 | 1 |
| `st_techlead` | 206 | 1 |

## Primeira leva: 32 deixas adicionais

São propostas de direção para pontos determinados, não regras automáticas. As primeiras 22 apoiam-se em gesto já escrito; as dez últimas acrescentam interpretação não verbal a humor ou frustração explícitos. Estas exigem aprovação de direção e escuta; não contam como falha objetiva de integração. Nenhuma exige dizer palavra ausente. Todos os gestos sugeridos já existem no banco. Cada execução de ramo dispara apenas sua própria deixa. Quando há `(risos)` dentro da fala, colocar o som no gesto/segmento correspondente, e não necessariamente no início do parágrafo inteiro.

| Local e label | Dono | Trecho real | Gesto | Motivo |
|---|---|---|---|---|
| [game/story/act2_levantamento/scene_6_entrevista_stakeholders.rpy:24](../../game/story/act2_levantamento/scene_6_entrevista_stakeholders.rpy#L24)<br>`scene_6_entrevista_stakeholders` | `doutora_2` | Se servir café eu fico mais calma, viu? (risos) Mas falando sério, a rotina aqui é puxada. Precisamos de algo que ajude de verdade. | `risadinha` | Rubrica `(risos)` na própria fala. |
| [game/story/act2_levantamento/scene_6_entrevista_stakeholders.rpy:152](../../game/story/act2_levantamento/scene_6_entrevista_stakeholders.rpy#L152)<br>`scene_6_entrevista_stakeholders` | `doutora_2` | Exatamente! Pode contar comigo também, [player_name]. Ah, e se der, deixa a tela inicial verdinha? Combina com saúde. (risos) | `risada_curta` | Rubrica `(risos)` após a brincadeira da tela verde. |
| [game/story/act5_implementacao/scene_20_deploy_final.rpy:93](../../game/story/act5_implementacao/scene_20_deploy_final.rpy#L93)<br>`scene_20_deploy_final` | `developer_test` | Só não derruba no notebook, hein! (risos) | `risadinha` | Rubrica `(risos)` ao brincar sobre o notebook. |
| [game/story/intermissoes/saude/comum.rpy:105](../../game/story/intermissoes/saude/comum.rpy#L105)<br>`im_saude_fio_developer_requirements_2` | `developer_requirements` | Ela ri da sua cara de surpresa. | `risadinha` | Narrador atribui riso à entrevistadora presente. |
| [game/story/intermissoes/saude/mentoria_encontros.rpy:17](../../game/story/intermissoes/saude/mentoria_encontros.rpy#L17)<br>`im_saude_mentoria_1` | `doutora_2` | Veio mesmo! Achei que o pessoal da computação tinha alergia a ambulatório. (risos) | `risada_curta` | Rubrica `(risos)` no encontro presencial. |
| [game/story/intermissoes/saude/mentoria_encontros.rpy:51](../../game/story/intermissoes/saude/mentoria_encontros.rpy#L51)<br>`im_saude_mentoria_2` | `saude_npc_ivo` | Da turma do computador? Então senta aí e aprende comigo o que não fazer. (risos) | `risadinha` | Rubrica `(risos)` na fala de Ivo. |
| [game/story/intermissoes/saude/s02.rpy:96](../../game/story/intermissoes/saude/s02.rpy#L96)<br>`im_saude_s2_observar_ambulatorio` | `saude_npc_recepcao` | Você anota sem interromper. Sônia tira o papel mais antigo, olha, suspira e prende de novo no mesmo lugar. | `suspiro` | Sônia suspira explicitamente ao recolocar o papel. |
| [game/story/intermissoes/saude/retornos_pessoas.rpy:10](../../game/story/intermissoes/saude/retornos_pessoas.rpy#L10)<br>`im_saude_retorno_ivo` | `saude_npc_ivo` | Ele ri e aponta o caderno fechado no seu colo. | `risada_curta` | Ivo ri da brincadeira com o próprio time. |
| [game/story/intermissoes/startup/s01.rpy:99](../../game/story/intermissoes/startup/s01.rpy#L99)<br>`im_startup_s1_conversar_st_mobile` | `st_mobile` | Ele ri da própria piada. Você ri também, mais da risada dele do que da piada. | `risada_curta` | Davi ri da própria piada; não vocalizar o jogador. |
| [game/story/intermissoes/startup/s01.rpy:209](../../game/story/intermissoes/startup/s01.rpy#L209)<br>`im_startup_s1_conversar_st_qualidade` | `st_qualidade` | Você não faz ideia. Ela também não. As duas risadas saem juntas. | `risadinha` | Uma das duas risadas é da personagem presente. |
| [game/story/intermissoes/startup/s02.rpy:132](../../game/story/intermissoes/startup/s02.rpy#L132)<br>`im_startup_s2_conversar_st_mentora` | `st_mentora` | Você confessa que teria tentado convencer um dos dois. Ela ri. | `risadinha` | Ela ri explicitamente da confissão do jogador. |
| [game/story/intermissoes/startup/s07.rpy:86](../../game/story/intermissoes/startup/s07.rpy#L86)<br>`im_startup_s7_conversar_st_mobile` | `st_mobile` | Você ri mesmo assim. Ele também, e os ombros dele descem um pouco. | `risada_contida` | Riso nervoso seguido de relaxamento dos ombros. |
| [game/story/intermissoes/startup/s08.rpy:95](../../game/story/intermissoes/startup/s08.rpy#L95)<br>`im_startup_s8_conversar_st_estudante` | `st_estudante` | Bia está numa mesa do canto, cercada de calouros com as listas da monitoria de Cálculo. Quando você chega, ela respira fundo. | `suspiro` | Respiração funda antes da conversa; usar só tomada de inspiração compatível. |
| [game/story/intermissoes/startup/s08.rpy:201](../../game/story/intermissoes/startup/s08.rpy#L201)<br>`im_startup_s8_ajudar_st_ceo` | `st_ceo` | Você boceja no meio do aplauso de mentira. Vinícius ri. | `risada_curta` | Vinícius ri explicitamente do bocejo. |
| [game/story/intermissoes/corporativo/s02.rpy:97](../../game/story/intermissoes/corporativo/s02.rpy#L97)<br>`im_corporativo_s2_observar_central` | `co_supervisora` | [NOME_CO_SUPERVISORA] também viu. Ela suspira, mas não levanta da cadeira. | `suspiro` | Suspiro escrito, dono explícito. |
| [game/story/intermissoes/corporativo/s02.rpy:133](../../game/story/intermissoes/corporativo/s02.rpy#L133)<br>`im_corporativo_s2_conversar_co_solicitante` | `co_solicitante` | Ele ri, termina o pão de queijo em duas mordidas e vai para o elevador com o notebook do Wellington. | `risada_curta` | Ele ri da própria provocação à diretoria. |
| [game/story/intermissoes/corporativo/s03.rpy:166](../../game/story/intermissoes/corporativo/s03.rpy#L166)<br>`im_corporativo_s3_conversar_co_qualidade` | `co_qualidade` | Ela ri sozinha. | `risadinha` | Ela ri sozinha da brincadeira anterior. |
| [game/story/intermissoes/corporativo/s06.rpy:258](../../game/story/intermissoes/corporativo/s06.rpy#L258)<br>`im_corporativo_s6_ajudar_co_qualidade` | `co_qualidade` | Você pergunta o que acontece se o CAB disser não. Ela respira fundo. | `suspiro` | Respira fundo diante da pergunta sobre o CAB; conferir inspiração. |
| [game/story/rota_corporativo/co_14_comemoracao.rpy:61](../../game/story/rota_corporativo/co_14_comemoracao.rpy#L61)<br>`co_14_comemoracao` | `co_legado` | [NOME_CO_LEGADO] ri, tira os óculos de leitura e fica um tempo olhando para a caneca. | `risada_contida` | Riso emocionado ao receber a caneca. |
| [game/story/rota_corporativo/co_14_comemoracao.rpy:101](../../game/story/rota_corporativo/co_14_comemoracao.rpy#L101)<br>`co_14_comemoracao` | `co_legado` | A sala cai na risada. [NOME_CO_LEGADO] ri mais alto que todo mundo. | `risada_aberta` | Texto diz que ri mais alto que a sala. |
| [game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy:144](../../game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy#L144)<br>`co_18_implantacao_avaliacao` | `co_dev` | Enquanto isso, [NOME_CO_DEV] respira fundo e volta para o terminal. | `suspiro` | Respiração funda explícita antes do terminal; conferir inspiração. |
| [game/story/intermissoes/saude/mentoria_encontros.rpy:148](../../game/story/intermissoes/saude/mentoria_encontros.rpy#L148)<br>`im_saude_mentoria_4` | `doutora_2` | Você mostra também o minuto nove: o campo obrigatório que não tinha nada a ver com a conversa. Ela ri, sem humor. | `risada_contida` | Riso sem humor: exige tomada seca compatível; se o banco soar alegre, produzir `riso_sem_graca`. |
| [game/story/favores/03_concurso_joice.rpy:49](../../game/story/favores/03_concurso_joice.rpy#L49)<br>`favor_historia_concurso_joice_cena` | `joice` | Vou pensar e dormir antes de desmanchar. Hoje estou defendendo essa linha como se ela pagasse aluguel. | `risadinha` | Direção: autocrítica com a linha que pagaria aluguel. |
| [game/story/favores/03_concurso_joice.rpy:65](../../game/story/favores/03_concurso_joice.rpy#L65)<br>`favor_historia_concurso_joice_cena` | `joice` | Passei a semana tirando excesso e vim vestida de sobra. | `risada_curta` | Direção: humor sobre tirar excesso e vir vestida de sobra. |
| [game/story/favores/03_concurso_joice.rpy:71](../../game/story/favores/03_concurso_joice.rpy#L71)<br>`favor_historia_concurso_joice_cena` | `joice` | Era justamente o que tirei para conseguir terminar. Estou um pouco frustrada. Ainda gosto dela. | `suspiro` | Direção: frustração declarada após não ganhar; tomada serena, sem dramatização. |
| [game/story/favores/12_academia.rpy:7](../../game/story/favores/12_academia.rpy#L7)<br>`favor_historia_academia` | `favor_malu` | Está acompanhando a curvatura da Terra. Pode sentar no banco. Foi comprado para isso; até agora recebeu mais mochilas. | `risadinha` | Direção: humor com o banco que recebe mais mochilas. |
| [game/story/favores/12_academia.rpy:43](../../game/story/favores/12_academia.rpy#L43)<br>`favor_historia_academia` | `favor_malu` | Consegui sentar antes de guardar mochila aqui. Estou evoluindo. | `risada_curta` | Direção: brincadeira sobre conseguir sentar no banco. |
| [game/story/favores/10_portfolio.rpy:18](../../game/story/favores/10_portfolio.rpy#L18)<br>`favor_historia_portfolio` | `favor_nara` | Gosto da arara. Só não quero morar dentro do bico pelo resto da vida. | `risadinha` | Direção: humor sobre morar no bico da arara. |
| [game/story/favores/10_portfolio.rpy:25](../../game/story/favores/10_portfolio.rpy#L25)<br>`favor_historia_portfolio` | `favor_nara` | Agora parece minha voz quando esqueço de ficar com vergonha. A arara continua empregada, com expediente menor. | `risada_curta` | Direção: humor da arara empregada com expediente menor. |
| [game/story/favores/01_mostra.rpy:7](../../game/story/favores/01_mostra.rpy#L7)<br>`favor_historia_mostra` | `favor_helena` | Eu anunciei uma atividade pequena. A caixa está tentando me desmentir. | `risadinha` | Direção: caixa desmente o tamanho pequeno da atividade. |
| [game/story/favores/14_animais.rpy:23](../../game/story/favores/14_animais.rpy#L23)<br>`favor_historia_animais_cena` | `favor_bento` | Trabalha meio período. Uma orelha por vez. Não é ele na página: esse já mora comigo e acha que o sofá também. | `risadinha` | Direção: cão trabalha uma orelha de cada vez. |
| [game/story/favores/14_animais.rpy:41](../../game/story/favores/14_animais.rpy#L41)<br>`favor_historia_animais_cena` | `favor_bento` | Ela está fazendo alguma coisa, não esperando alguém decidir a vida inteira pela foto. Não vamos demitir o focinho, só mudar de lugar. | `risada_curta` | Direção: brincadeira de não demitir o focinho. |

As 32 deixas elevam o inventário estático de 39 para até 71 eventos potenciais antes da remoção dos nove aliases de palavra incompatível. Isso não promete frequência por partida: escolhas, visitas e supressões continuam determinantes. A implantação deve mostrar quais ocorreram de fato.

## Novas produções: somente após escuta do banco

Atualização de direção: o JSON foi ampliado de 30 para **55 deixas**. As 25 novas incluem sete da saúde, sete da startup, sete do corporativo e quatro comuns (Joice/favores). Nesta leva, `Uhum`/`Aham` são gestos de concordância antes de uma fala que confirma algo; `Ah` marca percepção e `Hum` marca dúvida concreta. A direção autorizou essas vocalizações mesmo quando a sílaba não está escrita. Essa regra não autoriza trocar uma palavra lexical por outra: “Certo” continua inadequado sobre “Entendi”/“Combinado”. Cada motivo no JSON descreve a resposta anterior ou a decisão do menu que sustenta o gesto. Saudações como “Boa tarde” e instruções como “Pode deixar a mochila” não foram tratadas como concordância. O consumidor pode ler o motivo sem inferir semântica por regex.

Para a primeira integração, `game/data/audio_voice_cues.json` materializa 30 deixas: 28 da tabela (exclui três inspirações preparatórias e o riso sem humor) mais duas brincadeiras, em `game/story/joice.rpy:43` e `game/story/favores/10_portfolio.rpy:7`. As 30 têm texto completo sem tags, dono, reação, motivo e origem. Foram conferidas contra o texto fonte e as células existentes; nenhuma repete uma deixa lexical atual. Quatro textos preservam interpolação (`player_name`/`NOME_*`), que o consumidor deve resolver pelo mesmo caminho do say antes de comparar. A tabela permanece como inventário de direção mais amplo.

- `riso_sem_graca`/riso seco para doutora_2 em `mentoria_encontros.rpy:148`, se `risada_contida` for alegre. São emoções diferentes.
- `inspiracao_preparo` para Bia, co_qualidade e co_dev nos três pontos de “respira fundo”, se o `suspiro` existente for só expiração cansada. Não tratar respiração preparatória como derrota.
- `entendi` e `combinado` apenas para preservar esses nove pontos lexicais caso a direção queira manter voz neles; não necessários para aumentar gestos não verbais. Priorizar os IDs das nove ocorrências, sem gerar 59×2 por padrão.
- Nenhuma nova voz de pessoa é necessária para as 32 propostas. Resolver primeiro a identidade dos NPCs já produzidos.

## Verificação recomendada para a implementação

1. Testar a seleção sem áudio: registrar origem/ID/gesto, rejeições por semântica/cooldown e contar eventos executados em uma passagem de cada rota, um encontro de Joice e dois favores. Separar candidato de reprodução.
2. Garantir que “Combinado” e “Entendi” não toquem “Certo”; mensagens escritas e risos do jogador não gerem voz alheia; as 32 deixas tenham dono válido e arquivo carregável.
3. Cobrir cooldown entre duas pessoas, uma risada narrada após interjeição, redraw da mesma fala, revisita legítima ao mesmo say, load, skip e rollback. O teste atual `game/tests/audio_local.rpy:40` usa um Uhum criado só para teste e por isso não mede cobertura real da história.
4. Depois de autorizada a alteração de runtime: lint/execução SDK e escuta dirigida dos trechos. Esta auditoria não executou essa etapa.

Fontes principais: `game/logic/audio_local.rpy`, `game/data/audio_local.json`, `game/data/characters.rpy`, `game/data/joice.rpy`, `game/data/favores_historias.rpy`, todos os 112 `.rpy` de `game/story` e `docs/design/audio-vozes-banco.json`. O contrato local de callback foi conferido por leitura de `renpy/character.py:60–89,702–704` do SDK 8.5.3: `what` chega ao evento begin e `cb_args` é repassado. Isso confirma o mecanismo, sem executar o SDK.
