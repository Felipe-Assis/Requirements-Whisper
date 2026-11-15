# Revisão independente — frente audiovisual E7 (Opus)

Revisor: worker Orca `task_f888c925b350`. Revisão só de leitura: nada no repositório foi editado, integrado ou gerado.
Alvo: `Felipe-Assis/jogabilidade-opus`, base `22a4737` → HEAD `83f4e0d`, 9 commits, 118 arquivos. O worktree estava limpo antes e depois da revisão.

## Veredictos

| Eixo | Veredicto |
|---|---|
| **SPEC** | **Parcial: não é o "E7 completo".** O código compartilhado está entregue e é integrável. Ainda faltam itens da checklist: escuta humana, câmera, missão/conclusão/confirmação sem chamador, favores genéricos e convivência sem emote, emote no celular e catálogo. Os ganchos de Sol e Sonnet também faltam nesta branch. O autor declara a maior parte disso com honestidade. |
| **QUALIDADE** | **Boa com ressalvas. Nenhum Critical.** São 5 Important: dois de contrato de integração, um de prioridade sonora, um editorial de voz e um de alcance da âncora. Há ainda vários Minor. Estado com dono único, saves, IDs, `NOME_*`, `_()`, skip/rollback/load e thread de áudio foram preservados. |

## O que conferi (e como)

- Li o brief, o relatório do autor e o pacote de diff. Li por inteiro `game/logic/audio_local.rpy` e `game/scripts/mechanics/reacoes_visuais.rpy`, além dos testes novos em `game/tests/audio_local.rpy` e `game/tests/reacoes_visuais.rpy`.
- Vi as 5 capturas em `docs/validacao/evolucao-jogabilidade/audiovisual/`: Saúde com três personagens, Compasso com texto maior antes e depois da correção, documento da Saúde e caneta de Joice.
- **Reexecutei só os testes Python**, porque a pasta de execução do autor foi apagada e não há log durável. Rodei todos os `tools/test_audio_*.py` e `tools/test_emotes.py`: **72 testes, OK**, o que bate com o relatório. Usei TEMP no X:, e o worktree ficou limpo.
- **Não reexecutei** as suítes SDK, o lint, o autopiloto nem o `test_bindings` dentro do venv Chatterbox. A evidência deles é só o relatório do autor. Não encontrei contradição que justificasse rodar de novo: a execução gravaria `log.txt` e cache no worktree alheio.
- Conferi hashes: 12 `fb_*` e 70 `_b.wav` batem com o manifesto e com os JSON de proveniência, e todos os 70 arquivos existem. O primeiro item de cada `voice_variants` é igual ao `voices` preferido.
- Contei as 101 deixas novas contra `22a4737`: risadinha 50, risada_contida 18, risada_curta 8 (**76 risos**), suspiro 19, surpresa 3, concordância 2 e percepção 1. Conferi o contexto das deixas limítrofes no roteiro.
- Para conferir o contrato, li os ganchos das outras branches sem editar: `jogabilidade-sol/game/logic/learning.rpy`, `jogabilidade-sonnet/game/logic/inventory.rpy`, `objetos_uso.rpy`, `mensagens_recebidas.rpy`, `tests/dispositivos.rpy` e `jogabilidade-sol/game/screens.rpy`.
- **Não houve escuta.** Nada aqui afirma audibilidade, fadiga, identidade vocal ou volume relativo.

## Findings

### Critical
Nenhum.

### Important

**I1. Contrato com Sonnet: os eventos `acesso`/`kit` não existem na tabela, e o som some ao integrar.**
- Opus: `game/data/audio_local.json` (`feedback`) + `game/logic/audio_local.rpy:93-95`. Evento desconhecido retorna `False` sem tocar nada.
- Sonnet: `jogabilidade-sonnet/game/logic/inventory.rpy:25-32,40`. `inventario_feedback` usa a API sempre que ela existe e só cai em `rw_audio_ui(alternativa)` sem a API. Com as duas branches integradas, "Mochila disponível" e "Kit preparado" (`reward_access`) ficam **mudos**.
- Também quebra o teste de Sonnet `jogabilidade-sonnet/game/tests/dispositivos.rpy:52,55`, que conta `("ui", "message_new")`. A API registra `("feedback", "mensagem")` e toca `fb_mensagem`.
- Próximo passo: o coordenador escolhe uma saída. (a) Acrescentar `acesso`/`kit` à tabela, apontando para `reward_access`. (b) Fazer `rw_audio_feedback` devolver um sinal de "evento desconhecido" para o chamador usar o fallback. Em seguida, ajustar a contagem do teste de Sonnet e rodar `dispositivos` + `audio_local` juntos.

**I2. Duas prioridades sonoras sem dono único: aviso secundário é descartado em vez de enfileirado.**
- `game/logic/audio_local.rpy:57-58`. O debounce de 0,22 s de `rw_audio_ui` roda **antes** da fila (`:59-68`). Depois de um resultado tocado por `rw_audio_feedback`, que grava `_rw_audio_ui_priority` = 4 em `:121`, um aviso de prioridade 2–3 nesses 0,22 s (`achievement_unlocked` em `:498`, `contact_unlocked`) é **perdido**, não enfileirado. Isso contradiz o comentário "avisos secundários entram depois dele".
- No sentido inverso, `rw_audio_feedback` (`:109-122`) ignora o debounce e o `_rw_audio_ui_priority`. Um `item_recebido` (2) logo após `favor_complete`/`favor_accept`/`achievement_unlocked` (3, tocados por `rw_audio_ui`) **corta** o aviso de prioridade 3. Na base, `rw_audio_ui("item_receive", 2)` era descartado nesse caso.
- Hoje o conteúdo separa `favor_concluir` e `favor_historia_presente` por um menu, então o risco atual é baixo. Com `decisao()`/`registrar()` de Sol, resultado e conquista caem no mesmo passo.
- O teste `feedback_tem_dono_prioridade_e_skip` (`game/tests/audio_local.rpy:224-240`) só cobre feedback contra feedback.
- Próximo teste: `rw_audio_feedback("adequado")` seguido de `rw_audio_ui("achievement_unlocked", 3)` em menos de 0,22 s deve dar `ui_queued`. Em seguida, `rw_audio_ui("favor_complete", 3)` → `rw_audio_feedback("item_recebido")` não deve trocar o arquivo em `rw_notice`.

**I3. Âncora do emote não acompanha a câmera (requisito explícito da direção, linha 116).**
- `game/scripts/mechanics/reacoes_visuais.rpy:135-148` usa `renpy.get_image_bounds(tag, layer="master")`, em coordenadas da camada. O projeto tem câmera: `game/ui/styles/vida_transforms.rpy:56-66` faz `cam_foco` com `renpy.show_layer_at(..., layer="master", camera=True)`, zoom 1,04 e `xoffset`. O emote fica na camada `screens` e não recebe essa transformação.
- Com `cam_foco` ativo, o sinal se desloca cerca de 4% da distância da cabeça ao centro, por volta de 30 px em x para uma cabeça na lateral.
- A frase do autor "o projeto não usa `camera`" é imprecisa: não há chamada a `cam_foco` em `game/story` em nenhuma branch (só `game/tests/mecanicas.rpy:402,407`), mas o recurso existe. `vida_respira`/`fala_foco` entram via `config.show` como `at_list` e estão cobertos pelos bounds.
- Hoje o impacto é latente. O SPEC fica não atendido nesse item.
- Próximo teste: emote em `left_zoom` com `cam_foco(0.3)`, comparando a âncora com a caixa da cabeça transformada ou com uma captura.

**I4. Risos que podem destoar da emoção (precisam de decisão editorial ou escuta antes de liberar).**
- `game/data/audio_voice_cues.json:1188`, `st_qualidade` → `risada_contida` em `st_14_comemoracao.rpy:44`. A narração da linha anterior diz "Lorena tira os óculos e passa a mão nos olhos": ela está comovida. A justificativa do cue ("me pegou, lendo avaliações") lê a fala como flagrante. Um suspiro ou silêncio parece mais coerente.
- Limítrofes:
  - `:1476`: Joice, `joice.rpy:337`, pose `thinking`, confissão vulnerável. "Engraçado" aqui quer dizer "curioso". O emote `constrangimento` na mesma fala é coerente.
  - `:1076`: `doutora_1`, `scene_21:102`, ramo DevOps. A risadinha pode suavizar uma queixa justa.
  - `:812`: `developer_quality` se desculpando por interromper.
- Concentração de risos para priorizar na escuta: `scene_11_almoco_equipe` (9 deixas de riso, espalhadas em ramos) e `intermissoes/saude/s04` (9). Por personagem: `st_mobile` 11, `co_legado` 9 e `developer_test` 8.
- O autor já sinaliza "76 das 101 são risos". Isto **não** é uma conclusão de fadiga, que depende de ouvir.

**I5. Os 70 takes `_b` foram escolhidos só por critério técnico; o conteúdo falado não foi verificado.**
- `tools/audio/install_reacoes.py:70-95` escolhe `alternatives[0]` por duração, pico e `longer_alternatives`. O próprio banco declara em `docs/design/audio-vozes-banco.json` (`cells[].basis`): "texto solicitado não é transcrição reconhecida". `human_listening: not_claimed` foi registrado corretamente.
- Como a alternância (`audio_local.rpy:141-147`) toca o `_b` a cada segunda ocorrência, **metade das execuções dos gestos mais frequentes** usa um take que ninguém ouviu. Isso inclui `concordancia` de 18 personagens. A regra "sem palavras faladas sem texto" não pode ser verificada sem escuta ou ASR.
- Recomendação: o gate de liberação deve exigir A/B humano dos 70 takes, ou manter `voice_variants` desligado até lá. Não peço reverter agora.

### Minor

- **M1.** `game/data/audio_voice_rules.json:70` `Sério\?` e `:87` `Ai,` / `Xi[,.]`, seguidos de `\b`, nunca casam com "Sério? …" ou "Ai, …". Confirmei por regex. Hoje afeta uma fala do roteiro.
- **M2.** `reacoes_visuais.rpy:190-197`: `_vn_emote_posicionar` retorna `0` sempre. A tela redesenha a cada frame e recalcula bounds de todos os personagens enquanto o item vive, inclusive depois do fade (cerca de 1,7 s) até o avanço da fala. Custo baixo, mas impede que o motor fique ocioso.
- **M3.** `game/data/emotes.json:5,26`: só a margem de 100 px e o `vn_sinal_releitura` são obstáculos. A coluna esquerda da HUD fica fora: `hud_local` em `xpos 106, ypos 10` e `hud_avisos` com zorder 150 (`scripts/mechanics/hud_faixa.rpy:417-422,603-628`). Ela pode cobrir o emote de um personagem alto à esquerda, porque o emote está em zorder 4. Na captura de Joice não há sobreposição, porque ela está no centro. Próximo teste: captura com `left_zoom`, `hud_local` e dois cartões de aviso.
- **M4.** `reacoes_visuais.rpy:167-169`: o runtime não considera outros emotes como obstáculo. O teste `rw_emote_caixas_validas` só prova a ausência de sobreposição nas posições testadas. Na captura do Compasso, o sinal de um personagem quase todo encoberto por `co_legado` continua ambíguo, mesmo depois da correção. Para leitura humana de quem reagiu.
- **M5.** `reacoes_visuais.rpy:256-259` e `audio_local.rpy:188-196`: o casamento é por texto exato em PT-BR. Em outro idioma, os 31 momentos e as 205 deixas não disparam, o que já era a limitação das deixas antigas. Não quebra i18n, mas o recurso some silenciosamente.
- **M6.** `audio_local.rpy:261-281`: deixas curadas ignoram `rw_audio_voice_silenced`, que só vale para inferência. Por exemplo, `co_18:12` suspiro e `co_18:16` risada_curta dentro do bloco de incidente. Parece decisão editorial, mas deve ser documentada como tal.
- **M7.** `tools/audio/voice_density.py` reimplementa em Python as regras do runtime, com risco de divergência. Só mede gatilhos estáticos, como o próprio doc diz.
- **M8.** O relatório do autor diz "Saúde 11, GranaGo 8, Compasso 8" e "14 tipos". O `emotes_cenas.json` dá Saúde 12, GranaGo 8, Compasso 7, Joice 4 = 31, e `emotes-momentos.md` diz 15 tipos. "Máx. 3 por cena" vale por label: `s04` da Saúde tem 4 momentos em 4 labels alternativos.
- **M9.** O teste `movimento_reduzido_usa_sinal_estatico` (`game/tests/reacoes_visuais.rpy:283-289`) só checa `_vn_emote_movimento()`, não o transform aplicado. `modal_skip_load_e_rollback_removem` testa o load chamando o callback direto; o load real está em outro teste, que existe e está correto.

## Pontos verificados como corretos

- **API `rw_audio_feedback`** (`audio_local.rpy:84-123`): toca só em evento explícito. A idempotência usa `(evento, filename_line)` em 1 s. A prioridade 1 não mascara um resultado; as prioridades 2–3 entram na fila após o resultado. Não registra acerto, posse, tempo ou amizade.
- **Interação com `INVENTARIO_EVENTOS`** (`:540-542`) e `FAVORES_EVENTOS` (`:523-531`): o `recebido` de favor e o `add_to_inventory` na mesma linha não duplicam, porque a chave é a mesma. Mantém os assets já integrados (`item_receive/lend/return`, `day_end`) e usa o piloto como alternativa, sem substituição sem A/B. O piloto só cobre eventos que antes não soavam (`minigame_check/revise` não tinham chamador).
- **Canais e mix**: o feedback fica em `rw_notice` (mixer sfx) e a voz no canal nativo `voice` com `voice_tag`, preservando o mute por personagem. Ducking e caudas de transporte ficaram intactos. Não há thread nova, e `rw_audio_filename` continua só de leitura no thread de áudio.
- **Skip e rollback**: `rw_audio_allowed()` vale em voz, SFX, feedback e emote. O histórico não toca voz (teste com `ShowMenu("history")`). `_rw_audio_turns` e `_vn_emote_itens` ficam fora do save e do rollback. `after_load` limpa os emotes, e o load real não reapresenta o sinal.
- **Saves**: só há `default rw_audio_inferred_line` e `default persistent.vn_emotes` novos. Nenhum label, ID ou `NOME_*` foi renomeado. As strings de preferência usam `_()`.
- **Emotes**: as 15 artes existem em `images/evolucao/jogabilidade/emotes/`, com glifo de reserva. A âncora usa bounds × proporção de cabeça medida por pose e acompanha posição e zoom (teste `ancora_acompanha_posicao_e_zoom`). Sem alvo, não aparece. A duração é 0,18 + 1,3 + 0,25 s, sem espera. No movimento reduzido ou com transições desligadas, o sinal é estático. O sinal de releitura foi preservado como obstáculo.
- **Capturas**: os sinais ficam acima e ao lado da cabeça, sem cobrir o rosto nem o relógio. No documento da Saúde, a lâmpada desvia do sinal de releitura. Na Saúde e no Compasso com texto maior, a leitura fica intacta. A correção v1 → v2 no Compasso foi real.
- **Contrato com Sol**: `learning.rpy:50-51,82-83,132-133` chama `apoio`, `registro` e `adequado/revisar`, que existem na tabela. `screens.rpy:979-980` de Sol já usa `vn_emote_preferencia` com `has_screen`, então o nome bate.

## Pendências de integração (não declarar integrado)

1. **Sonnet:** resolver I1 (`acesso`/`kit` e contagem `message_new` no teste) antes de fundir. A caneta (`item_emprestado/devolvido`) e a `mensagem` batem com a tabela. `devolver_caneta` não passa por `INVENTARIO_EVENTOS`, então não duplica.
2. **Sol:** `decisao()` chama `rw_audio_feedback` **antes** da guarda de primeira tentativa (`jogabilidade-sol/game/logic/learning.rpy:132-133`), então toca a cada chamada. A idempotência de E7 só cobre a mesma linha em até 1 s. É preciso decidir se a revisão guiada repetida soa de novo. A preferência de emotes só fica visível depois da integração da `screens.rpy` de Sol; até lá, `persistent.vn_emotes` fica `True` sem controle na UI.
3. **Eventos sem chamador em nenhuma branch:** `missao`, `conclusao` e `confirmacao`. O SPEC pede missão integrada.
4. **Lacunas de cobertura da fase E7/E8 (não são defeito do código compartilhado):** favores com a tag genérica `favor_pessoa` e convivência não têm emote nem cabeça medida. O runtime aceita qualquer tag, com proporção padrão `(.5, .03, .22)`, mas uma tag genérica impede ancorar por pessoa. Também faltam emote no celular (retrato ou balão, direção linha 116) e mais densidade em GranaGo, Compasso, S5–S8 e Joice (13–14 falas por reação).
5. **Depois da integração na `main`:** `py -3 tools/audio/apply_voice_curation.py --refresh`, `py -3 -m unittest tools.test_audio_npc_direction tools.test_emotes`, lint 8.5.3, as suítes `audio_local`, `audio_reacoes`, `audio_direction`, `reacoes_visuais`, `emotes_personagens` e `dispositivos`, e o autopiloto nas 3 rotas. Por último, regenerar o catálogo (`tools/audio/catalog.py`).

## Limites verificáveis

- **Não verificado por mim:** suítes SDK, lint, autopiloto/trace e `test_bindings` (falha preexistente). Não há log durável, porque a pasta da execução foi apagada, e não rodei de novo para não sujar o worktree. A condição para fechar é rodar as suítes listadas no item 5 depois da integração, com `--savedir` no X:.
- **Não verificável sem pessoa:** audibilidade, fadiga de risos, adequação dos 70 `_b`, volume do piloto contra o mix e leitura de "quem reagiu" em sprites sobrepostos. O trace acelerado do autopiloto mede só cobertura.
- **Densidade 4–8:** é hipótese de ensaio, aplicada por espaçamento em falas, sem timer nem quota. Só Saúde S1–S4 está na faixa (6,2, medição estática).

## Limpeza

Criei só `X:\dev-tmp\Requirements-Whisper\opus-review-20261114\` como TEMP dos unittests e apaguei a pasta ao final. Não alterei o worktree `jogabilidade-opus` nem as outras branches; o `git status` estava vazio no fim. Sem push, merge ou limpeza de outras frentes.
