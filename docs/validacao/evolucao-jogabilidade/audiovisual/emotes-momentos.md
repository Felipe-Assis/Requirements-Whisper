# Momentos de emote por cena (E7)

Fonte de verdade: [emotes_cenas.json](../../../../game/data/emotes_cenas.json), gerado de [curadoria_emotes_20261114.json](../../../../tools/curadoria_emotes_20261114.json) por `tools/apply_emote_curation.py`. `--refresh` reancora linhas que mudaram de lugar.

São 41 momentos (Saúde 12, Favores/convivência 11, GranaGo 7, Compasso 7, Joice 4) e 15 tipos: `constrangimento` 7, `ideia` 5, `reflexao` 5, `riso` 4, `frustracao` 3, `surpresa` 3, `alegria` 3, `cansaco` 2, `preocupacao` 2, `afeto` 2, `duvida` 1, `confusao` 1, `alivio` 1, `determinacao` 1, `lembranca_caneta` 1.

Critério: o sinal entra quando a fala ou o rosto sozinhos não marcam a percepção, a pergunta, a pausa ou a compreensão. Leitura de documento e exercício ficam sem emote. O limite é de três momentos por label. Riso e alegria aparecem só onde o texto já tem humor. O balão com objeto mostra apenas a caneta que o protagonista emprestou. Nenhum momento é disparado por `!`, `?` ou `...` no texto.

| Cena (arquivo:linha) | Personagem | Emote | Motivo |
|---|---|---|---|
| `story/act2_levantamento/scene_6_entrevista_stakeholders.rpy:53` | `doutora_2` | `frustracao` | Relata a perda da entrevista inteira; frustração com o sistema atual. |
| `story/act2_levantamento/scene_6_entrevista_stakeholders.rpy:153` | `doutora_2` | `riso` | Brincadeira da tela verdinha (risos); combina com a vocalização. |
| `story/act2_levantamento/scene_7_avaliacao_requisitos.rpy:40` | `developer_quality` | `ideia` | Tem uma sugestão para o protagonista. |
| `scripts/mechanics/reacoes_visuais.rpy:38` | `developer_quality` | `ideia` | Compreende entrada e resultado ao reler o requisito. |
| `story/act2_levantamento/scene_8_cafe_informal.rpy:51` | `developer_test` | `constrangimento` | Conta que rodou limpeza na base errada. |
| `story/act3_especificacao/scene_11_almoco_equipe.rpy:175` | `developer_ai` | `constrangimento` | Confessa ter tentado hackear o próprio sistema. |
| `story/act3_especificacao/scene_12_especificacao_requisitos.rpy:205` | `developer_quality` | `cansaco` | Admite que revisar é chato depois da inspeção. |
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
| `story/rota_corporativo/co_05_entrevista.rpy:67` | `co_solicitante` | `frustracao` | Técnico parado um dia inteiro na base. |
| `story/rota_corporativo/co_07_cafe.rpy:24` | `co_legado` | `constrangimento` | 'Culpado. Sexta à noite, 2010.' |
| `scripts/mechanics/reacoes_visuais.rpy:69` | `co_qualidade` | `alivio` | Relaxa os ombros ao saber de quem é a decisão. |
| `story/rota_corporativo/co_14_comemoracao.rpy:98` | `co_legado` | `afeto` | Agradece a homenagem antes da aposentadoria. |
| `story/rota_corporativo/co_16_codificacao.rpy:61` | `co_legado` | `determinacao` | Retoma o roteiro com calma antes de alterar o legado. |
| `story/rota_corporativo/co_18_implantacao_avaliacao.rpy:104` | `co_mentora` | `reflexao` | Pede para consultar o plano antes de agir. |
| `story/rota_corporativo/co_18_implantacao_avaliacao.rpy:127` | `co_dev` | `preocupacao` | Assume que o script de carga era dele. |
| `story/joice.rpy:50` | `joice` | `lembranca_caneta` | Lembra da caneta que o protagonista emprestou antes de devolvê-la. |
| `story/joice.rpy:203` | `joice` | `afeto` | Agradece por levarem o trabalho dela a sério. |
| `story/joice.rpy:337` | `joice` | `constrangimento` | Teve medo de não ter assunto sem os desenhos. |
| `story/favores/01_mostra.rpy:10` | `favor_helena` | `constrangimento` | A caixa da atividade 'desmente' o anúncio pequeno que ela fez. |
| `story/favores/01_mostra.rpy:70` | `favor_helena` | `surpresa` | Pergunta do público que não estava no ensaio. |
| `story/favores/02_prova.rpy:27` | `favor_helena` | `riso` | Brinca que não ganha ponto por confundir a turma. |
| `story/favores/10_portfolio.rpy:28` | `favor_nara` | `alegria` | Reconhece a própria voz no texto revisado. |
| `story/favores/10_portfolio.rpy:95` | `favor_nara` | `reflexao` | Pondera a diferença entre o que viu primeiro e o que precisava fazer. |
| `story/favores/11_catalogo.rpy:13` | `favor_sergio` | `frustracao` | Página promete peça que já não existe ('irmã gêmea'). |
| `story/favores/11_catalogo.rpy:47` | `favor_sergio` | `alegria` | Trocou a página sozinho pela primeira vez. |
| `story/intermissoes/convivencia.rpy:38` | `favor_nina` (mostrada por `convivencia_encontro`) | `riso` | Brinca que compraria a vitrine inteira pelo cheiro. |
| `story/intermissoes/convivencia.rpy:112` | `favor_guto` (mostrada por `convivencia_encontro`) | `ideia` | Apresenta a teoria sobre comédia. |
| `story/intermissoes/convivencia.rpy:150` | `favor_malu` (mostrada por `convivencia_encontro`) | `constrangimento` | Jura que a lista de músicas não é para a aula. |
| `story/intermissoes/convivencia.rpy:342` | `st_npc_joana` (mostrada por `convivencia_encontro`) | `reflexao` | Quer reler um trecho do livro com calma. |
| `story/joice.rpy:309` | `joice` | `ideia` | Percebe o problema da costura ao ver a peça em movimento. |

## Favores, convivência, CG e celular

- **Favores com `favor_historia_pessoa`.** A pessoa aparece com a tag genérica `favor_pessoa`. O runtime observa o helper (sem mudar o que ele mostra) e resolve `favor_<nome>` para essa tag enquanto aquela pessoa está em cena. A âncora usa a medida do próprio arquivo exibido (`arquivos_favor_pessoa` em `emotes_cabecas.json`), inclusive Malu sentada no banco. Se o pedido for para quem já saiu, não aparece sinal.
- **Convivência.** `convivencia_encontro` mostra a pessoa antes de chamar o label. Esses momentos são conferidos por teste de motor (`convivencia_real_*`), não pela leitura estática.
- **CG.** Com CG na camada `cg`, não há emote. Por isso saíram `st_18:253` e `joice:269`: as duas falas acontecem durante a CG.
- **Celular.** Não há cabeça para ancorar. `vn_emote_icone(tipo, tamanho)` entrega o sinal estático para o dono da tela de chat pôr junto do retrato ou do balão. A inserção depende desse dono.

## Capturas do motor (inspeção feita nesta entrega)

Capturas geradas por `test inspecao_emotes` e reduzidas para 1280 px:

- [Saúde, três personagens](emotes_saude.jpg): `?`, rosto de riso e balão de reticências, cada um junto à cabeça de quem reage.
- [Compasso, texto maior, antes da correção](emotes_corporativo_maior_antes-correcao.jpg): com Jorge à frente de Ingrid, os sinais cruzavam e caíam sobre a cabeça vizinha.
- [Compasso, texto maior, depois](emotes_corporativo_maior.jpg): o lado livre é escolhido para cada pessoa.
- [Reação com documento (Saúde)](emote_documento_saude.jpg): a lâmpada de Daiana vai para o lado sem o sinal de releitura.
- [Joice devolve a caneta](emote_joice_caneta.jpg): balão com caneta e reticências no encontro real. O fundo de escritório é do teste, não do campus.

Essas capturas mostram posição, sobreposição e legibilidade no tamanho real. Elas não substituem a avaliação de ritmo, de excesso ao longo de uma campanha ou de clareza para quem joga.

### Rodada 1 da revisão

- **Retificação (rodada 2):** a captura `emote_camera.jpg` da rodada 1 **não mostrava câmera ativa** (fundo idêntico ao sem câmera) e foi removida. O teste chamava `cam_foco` no meio da interação da fala; `camera_list` mudava, mas a cena só é recomposta numa nova interação. A evidência válida está em [camera/](camera/): manifesto com medidas em pixels de tela, recorte com caixas e diferença de fundo.
- [Aviso da HUD à esquerda](emote_hud_oculto.jpg): o cartão "Contato adicionado" bloqueia os dois lados da cabeça de Emily, então o sinal espera oculto em vez de aparecer pela metade.
