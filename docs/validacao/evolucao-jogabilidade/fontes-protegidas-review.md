# Revisão independente — cinco fontes protegidas do catálogo

Revisão somente leitura dos bytes físicos na main: iniciada no HEAD `5ebd181c8723e2ac9c4d88dbebdc023220c23ef0` e conferida ao final no HEAD `1efe5cf06a25f516dbeaa8acd61491364be26d90`. Entre os dois houve apenas mudança em `docs/validacao/evolucao-jogabilidade-execucao.md`; os cinco hashes foram recalculados e permaneceram iguais. O contrato, índices, manifests, snapshots e fontes não foram alterados. Este parecer não reconcilia automaticamente o catálogo; se qualquer uma das cinco fontes mudar, seu hash e parecer precisam ser revalidados.

## Hashes SHA-256 físicos

| Fonte | Original protegido | Revisão anterior | Arquivo físico revisado |
| --- | --- | --- | --- |
| `game/data/friends_data.rpy` | `4d68643bc4fc029c277bdbb8d1df279dbb2fa89b94cab898affddd35cc46804a` | `8eba19bc00b5fde866d94dd89b3df40c24e876928cdb81a8d38be8554660b783` | `1c36924634f2f6a7bf021bae82d2d837a47251132758c3f867a662eea891c17c` |
| `game/data/mapa_cidade.rpy` | `1b7a84c59f8486f69412cbf3199c353b7c04f4a29e35519e74542e0a8edf48a3` | `97acf1bf767fa5b7857b97408d621961953805c5d2f5e167b44a4b8f966feafa` | `ba9b740af2f93ad250dd568ab047cf5ffd39d2eb1969e2af0c3ace69d9019f02` |
| `game/logic/intermissao.rpy` | `a4fdddee212a88bcf70c3319de882061c71f3ae0fa7e7104e4b002724acccfb8` | `4d108b5bca19dd4f5c3b166d9fc52b0ec3109146983318d61b119bd04421dc4c` | `a168ad5fa777ac6b2a4ddfaad660809dfa21f9fdbdb9531c46043d0982e8ce15` |
| `game/story/intermissoes/saude/mentoria_encontros.rpy` | `94a549bb587e33184a4a7ca8625080e4349d3f511a4050228755cdb06d55487f` | `e55e21389cbc17851cfe7032220c02ebcbab167269ac2f9451cdb98340b03bd6` | `95fd1da9c985ac4bd320a3700fb93cbda25314a25595f9f0e95349103ac4702c` |
| `game/story/intermissoes/startup/mentoria.rpy` | `f200dc6000f4c516e6d431f10706ccdbcebc6c1b50c0ad3e973b45de17d84c4e` | `adc2873535596b0dcf897a046fc509b4f48c87f0fc72b9e83203d351d5282bc2` | `dff48b47552bd985f26a1242bad334aac927f7d111161054dcec6a493358e144` |

Os pares históricos vêm de `e8-catalogo-auditoria-fontes-assets.json`; os atuais foram calculados diretamente dos arquivos, sem normalização de quebras de linha. O mapa mudou desde a auditoria preparatória (`7b33c7aa…`): contém também ajuste do balão do Casarão, revisado no lote Terra `c45d8d2`. Comparação Git confirma conteúdo do mapa igual ao daquele lote e da intermissão igual a `9d662c3`; o SHA acima é dos bytes físicos atuais. Não confundí-los com hash do blob Git.

## Veredictos por fonte

| Fonte | SPEC | QUALIDADE | Evidência e limites |
| --- | --- | --- | --- |
| `friends_data.rpy` | **Aprovado** | **Aprovado** | Diff contra `162a33d` altera somente comentários, não valores. O comentário descreve chat roteirizado e dados legados, coerente com a separação entre dados e autorização de rede; não certifica o backend externo. |
| `mapa_cidade.rpy` | **Aprovado** | **Aprovado** | Duração normal 2,5 s, cartão desligado 1 s, e balão Casarão à esquerda. Conteúdo igual ao de `c45d8d2`; reaproveito a revisão de mapa e a correção posterior de tecla, condicionadas aos limites dos testes integrados. A duração visual não cobra custo de jogo. |
| `intermissao.rpy` | **Aprovado com limite histórico** | **Aprovado com limite histórico** | Conteúdo igual ao de `9d662c3`, abrangido pela rodada Terra e correção posterior de R24; código de retorno verifica conclusão e flag com fallback legado, seleção de arte fixa variante no segmento, e áudio devolve contexto ao dono. A comparação funcional da auditoria contra `ff3b687` não é prova do diff contra a revisão anterior `4d108b5b…`, cujo blob não foi localizado; preservar snapshot e documentação existentes. |
| `saude/mentoria_encontros.rpy` | **Reprovado** | **Reprovado** | A oferta à recepcionista Sônia está fora de contexto presencial, conforme achado I1. Ivo e Célia são chamados antes de suas saídas narradas; a troca depende de escolha do jogador. |
| `startup/mentoria.rpy` | **Aprovado** | **Aprovado com ressalva de cobertura** | O diff contra `cb9d801` adiciona chamadas para Joana, Rayane e Ítalo após interações em grupo, sem removê-las; não há saída declarada antes das ofertas examinadas. Consentimento do jogador e idempotência são do label comum; os testes lidos não demonstram execução real de cada uma dessas ofertas nem save/load em cada chamada. |

## Achados

**Critical:** nenhum.

**Important I1 — `game/story/intermissoes/saude/mentoria_encontros.rpy:114-132`: troca com Sônia após afastamento.** A narração diz que a doutora puxa o jogador de volta para o corredor, onde seguem conversando, e o código oferece `convivencia_trocar_contato("saude_npc_recepcao")` ao final dessa conversa. O label comum apresenta “Trocar contato com Sônia” e afirma que ambos salvam os contatos, sem retorno narrado à recepção ou presença de Sônia no corredor. A escolha do jogador não supre esse contexto: a troca é apresentada como presencial quando a cena estabelece a separação. Reposicionar a oferta enquanto ambos interagem ou narrar um retorno/encontro efetivo e validar as opções e retorno; reexaminar o hash final antes de aprovar essa fonte.

**Minor M1 — cobertura de chamadas de mentoria.** `game/tests/convivencia.rpy` verifica troca e recusa com Nina, save/load e retorno presencial de Ivo; `tools/test_chat_roteiro.py` cobre a presença dinâmica em agendas de Saúde/Startup, flag antiga e volta a outro local. Essa cobertura é relevante, mas não demonstra consentimento/contexto e repetição de cada chamada nova nas duas mentorias. Recomenda-se caso dirigido às cenas reais, inclusive recusa, repetição e save/load, ao corrigir I1.

## Contratos examinados

- `convivencia_trocar_contato` registra conhecimento, bloqueia disponibilidade presencial, só oferece a troca se ainda não existe contato, permite recusar e só chama `add_contact` na escolha positiva. No retorno normal de `im_executar`, a disponibilidade é recalculada com presentes; `chat_contato_disponivel` também impede acesso por flag antiga se encontro/mentoria ou favor estiver no local. Ter contato e estar disponível são condições distintas. O texto genérico pressupõe assentimento mútuo ao salvar, mas não contém fala específica de resposta do NPC; o problema de Sônia é a separação explícita documentada acima.
- `im_retorno_apresentado` considera apenas bloco concluído e conserva inferência para saves antigos não pulados; o fluxo de viagem executa cobrança uma vez após telas. `im_preparar_variante` fixa a seleção no dicionário do segmento e só alterna ônibus/metrô disponíveis, sem mexer em custos; o dono de áudio recupera o contexto posteriormente. Os relatórios `terra-review-report.md` e `terra-fix1-review-report.md` documentam correção e teste do caso de fallback de sábado e regressões de retorno, tecla e auto. A revisão de som é contratual, não audição humana.
- Os pareceres anteriores foram utilizados somente onde o conteúdo Git corresponde exatamente às fontes verificadas. A revisão prévia de `intermissao.rpy` tem o SHA no snapshot, mas não foi localizado blob histórico equivalente; `ff3b687` é uma referência comparativa distinta. Conservar o histórico em vez de atribuir um commit inexistente. `friends_data` e as duas mentorias receberam revisão própria aqui, sem aceite automático pelo relatório de catálogo.
- Não executei testes nesta revisão: a lacuna identificada é específica de contexto narrativo na cena, comprovável por leitura; os testes existentes indicados foram examinados, não reexecutados. Não usei `game/saves`, nem testei áudio ou percurso completo no motor. A revisão não aceita assets nem altera os dois erros conhecidos do checker de catálogo.

