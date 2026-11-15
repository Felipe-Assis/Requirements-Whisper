# Momentos de emote por cena (E7)

Fonte de verdade: [emotes_cenas.json](../../../../game/data/emotes_cenas.json), gerado a partir de [curadoria_emotes_20261114.json](../../../../tools/curadoria_emotes_20261114.json). 31 momentos, 15 tipos: `constrangimento` 5, `riso` 3, `ideia` 3, `reflexao` 3, `frustracao` 2, `cansaco` 2, `surpresa` 2, `preocupacao` 2, `alivio` 2, `afeto` 2, `duvida` 1, `confusao` 1, `alegria` 1, `determinacao` 1, `lembranca_caneta` 1.

Critério: o momento precisa de um sinal que a fala ou o rosto não deixam claro, em geral percepção, pergunta, pausa ou compreensão. Leituras de documento e exercícios continuam sem emote, com no máximo três por cena. Riso e alegria aparecem só onde o texto já marca humor. O balão de pensamento com objeto mostra só a caneta que o protagonista emprestou. Nenhum momento depende de `!`, `?` ou `...` no texto.

| Cena (arquivo:linha) | Personagem | Emote | Motivo |
|---|---|---|---|
| `story/act2_levantamento/scene_6_entrevista_stakeholders.rpy:53` | `doutora_2` | `frustracao` | Relata a perda da entrevista inteira; frustração com o sistema atual. |
| `story/act2_levantamento/scene_6_entrevista_stakeholders.rpy:153` | `doutora_2` | `riso` | Brincadeira da tela verdinha (risos); combina com a vocalização. |
| `story/act2_levantamento/scene_7_avaliacao_requisitos.rpy:40` | `developer_quality` | `ideia` | Tem uma sugestão para o protagonista. |
| `scripts/mechanics/reacoes_visuais.rpy:38` | `developer_quality` | `ideia` | Compreende entrada e resultado ao reler o requisito. |
| `story/act2_levantamento/scene_8_cafe_informal.rpy:51` | `developer_test` | `constrangimento` | Conta que rodou limpeza na base errada. |
| `story/act3_especificacao/scene_11_almoco_equipe.rpy:175` | `developer_ai` | `constrangimento` | Confessa ter tentado hackear o próprio sistema. |
| `story/act3_especificacao/scene_12_especificacao_requisitos.rpy:202` | `developer_quality` | `cansaco` | Admite que revisar é chato depois da inspeção. |
| `story/intermissoes/saude/s04.rpy:31` | `developer_security` | `cansaco` | Log, café, mais log. |
| `story/intermissoes/saude/s04.rpy:87` | `developer_management` | `surpresa` | Estimativa 8 inesperada no planning poker. |
| `story/intermissoes/saude/s04.rpy:108` | `developer_test` | `duvida` | Pede para lembrar a regra da HAD. |
| `story/intermissoes/saude/s04.rpy:143` | `doutora_1` | `preocupacao` | Faz tudo duas vezes depois de já ter perdido fichas. |
| `story/act4_arquitetura/scene_14_discussao_arquitetura.rpy:199` | `doutora_1` | `reflexao` | Pondera o trabalho manual que ainda vai fazer. |
| `story/rota_startup/st_05_entrevista.rpy:73` | `st_estudante` | `confusao` | Achou que tinha perdido dinheiro e não achou como apagar. |
| `story/rota_startup/st_09_historias.rpy:37` | `st_mobile` | `constrangimento` | 'Rapidamente' era a palavra favorita dele. |
| `story/rota_startup/st_10_almoco.rpy:75` | `st_mentora` | `riso` | Pelo menos é engraçada. |
| `scripts/mechanics/reacoes_visuais.rpy:54` | `st_mentora` | `ideia` | Relê a regra de cancelamento e entende o que fica. |
| `story/rota_startup/st_14_comemoracao.rpy:64` | `st_qualidade` | `reflexao` | Feliz, mas pondera que cadastro não é uso. |
| `story/rota_startup/st_16_codificacao.rpy:197` | `st_mobile` | `surpresa` | O leitor de tela só diz 'botão'. |
| `story/intermissoes/startup/s04.rpy:61` | `st_ceo` | `alegria` | Hoje deixa eu sorrir. |
| `story/rota_startup/st_18_lancamento.rpy:253` | `st_estudante` | `alivio` | Conta o almoço duplicado que agora não se repete. |
| `story/rota_corporativo/co_05_entrevista.rpy:67` | `co_solicitante` | `frustracao` | Técnico parado um dia inteiro na base. |
| `story/rota_corporativo/co_07_cafe.rpy:24` | `co_legado` | `constrangimento` | 'Culpado. Sexta à noite, 2010.' |
| `scripts/mechanics/reacoes_visuais.rpy:69` | `co_qualidade` | `alivio` | Relaxa os ombros ao saber de quem é a decisão. |
| `story/rota_corporativo/co_14_comemoracao.rpy:98` | `co_legado` | `afeto` | Agradece a homenagem antes da aposentadoria. |
| `story/rota_corporativo/co_16_codificacao.rpy:61` | `co_legado` | `determinacao` | Retoma o roteiro com calma antes de alterar o legado. |
| `story/rota_corporativo/co_18_implantacao_avaliacao.rpy:104` | `co_mentora` | `reflexao` | Pede para consultar o plano antes de agir. |
| `story/rota_corporativo/co_18_implantacao_avaliacao.rpy:127` | `co_dev` | `preocupacao` | Assume que o script de carga era dele. |
| `story/joice.rpy:50` | `joice` | `lembranca_caneta` | Lembra da caneta que o protagonista emprestou antes de devolvê-la. |
| `story/joice.rpy:203` | `joice` | `afeto` | Agradece por levarem o trabalho dela a sério. |
| `story/joice.rpy:269` | `joice` | `riso` | Bolsa que teria vergonha de vender. |
| `story/joice.rpy:337` | `joice` | `constrangimento` | Teve medo de não ter assunto sem os desenhos. |

## Favores com `favor_historia_pessoa`

As histórias de favor exibem a pessoa com a tag genérica `favor_pessoa`. Essa tag não tem medida de cabeça própria e não corresponde ao id canônico, por isso esses momentos não foram curados. Encontros de convivência mostram a pessoa por helper chamado em outro label. A conferência estática não os enxerga, então ficaram fora até haver teste de runtime por cena.

## Capturas do motor (inspeção feita nesta entrega)

Capturas geradas por `test inspecao_emotes` e reduzidas para 1280 px:

- [Saúde, três personagens](emotes_saude.jpg): `?`, rosto de riso e balão de reticências, cada um junto à cabeça de quem reage.
- [Compasso, texto maior, antes da correção](emotes_corporativo_maior_antes-correcao.jpg): com Jorge à frente de Ingrid, os sinais cruzavam e caíam sobre a cabeça vizinha.
- [Compasso, texto maior, depois](emotes_corporativo_maior.jpg): o lado livre é escolhido para cada pessoa.
- [Reação com documento (Saúde)](emote_documento_saude.jpg): a lâmpada de Daiana vai para o lado sem o sinal de releitura.
- [Joice devolve a caneta](emote_joice_caneta.jpg): balão com caneta e reticências no encontro real. O fundo de escritório é do teste, não do campus.

Essas capturas mostram posição, sobreposição e legibilidade no tamanho real. Elas não substituem a avaliação de ritmo, de excesso ao longo de uma campanha ou de clareza para quem joga.
