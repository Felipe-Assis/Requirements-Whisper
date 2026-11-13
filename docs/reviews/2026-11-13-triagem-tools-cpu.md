# Triagem da suíte CPU `tools/` — 13/11/2026

Fechamento posterior pelo coordenador: as cinco pendências abaixo foram resolvidas pelas frentes de áudio e preservação. A execução consolidada teve 431 testes, zero falhas e um opcional pulado. A matriz e os totais intermediários foram mantidos para rastrear o diagnóstico; ver [fechamento final](2026-11-13-fechamento-elenco-copa-varal.md).

Pasta canônica, HEAD `619e2be` + árvore de trabalho. Só testes foram alterados (8 arquivos, +56/−10); nenhum runtime, catálogo, áudio ou arte. Diff em [`2026-11-13-triagem-tools-cpu.patch`](2026-11-13-triagem-tools-cpu.patch); hashes em [`2026-11-13-triagem-tools-cpu.json`](2026-11-13-triagem-tools-cpu.json). Sem commit e sem HTML. Não foi preciso SDK: nada de runtime mudou.

## Resultado

| | Antes | Depois |
|---|---|---|
| Testes | 421 | 427 (as duas suítes que não importavam passaram a rodar) |
| Falhas + erros | 48 + 24 no primeiro relato; 14 + 24 depois que a frente de áudio reancorou 34 cues | **4 + 1** |
| Restantes | | 4 em `test_catalog_preservation` (catálogo) e 1 em `test_audio_transition_runtime` (âncora de áudio) |

**Nenhuma das 38 falhas veio do código novo desta entrega.** Para separar baseline de falha nova, exportei o texto do HEAD (`.rpy`, `.py`, `.json`, `.md`) para o X e rodei os mesmos módulos lá: todos os grupos abaixo, exceto onde indicado, já falhavam no HEAD. Duas falhas eram sensíveis ao conteúdo novo (CGs e identidades da Copa); elas foram resolvidas com teste mais forte, não mais fraco.

## Matriz

| # | Falha (casos) | Causa | HEAD já falhava? | Correção | Resultado |
|---|---|---|---|---|---|
| 1 | `NameError: cenarios_poi_estado` / `cenario_cafe_luz` — `test_world_routine` 11, `test_interiores_exploracao` 8, `test_agenda_semanal` 2 (21 erros) | `logic/intermissao.rpy` passou a chamar `logic/cenarios_novos.rpy` (commit `cb9d801`); as fixtures carregavam só a intermissão | sim | As 3 fixtures carregam o módulo real; `CENARIOS_ACOES` (dado de ações novas, com testes próprios no SDK) entra vazio. Nenhuma asserção mudou | 51 testes OK |
| 2 | `test_cidade_aberta` (5, mascarados) e `test_audio_cenarios` (módulo não importa) — 2 `_FailedTest` | `import test_world_routine` e `import test_audio_music_direction` sem prefixo só funcionam de dentro de `tools/`; `test_cidade_aberta` também sofria a causa 1 | sim | Import com `tools.` e fallback para o nome simples; fixture como na causa 1 | 8 testes OK, da raiz e de dentro de `tools/` |
| 3 | `test_cgs`: `test_ids_do_dados_batem_com_os_17` (1) e janelas de `story/joice.rpy` (5) | O teste congela a onda 1 (17 CGs); as CGs de Joice (j6–j10), dos favores e da Copa chegaram depois. As janelas de Joice têm `window hide / pause 1.0 / window auto` por contrato (commit `2e59e29`, `joice_cgs_figurinos`) | sim (os 6) | Os 17 continuam obrigatórios; os demais ids precisam de `image cg_<id>` e de `"momento"` (cobre `copa_aterro_revisao` e `_noite`). Em `joice.rpy` só vale exatamente `pause 1.0` depois de `window hide`; qualquer outra pausa ou outro arquivo continua reprovando | 9 OK (1 pulado: exige `RW_CGS_FINAL=1`) |
| 4 | `test_cronologia_quarto` (1) | A cena 18.2 usa `escritorio_interior_tarde_ocupado` desde `cb9d801`; o teste esperava o nome antigo | sim | Atualizado o nome do fundo; as asserções de relógio (15:17 e 15:29) são as mesmas | 6 OK |
| 5 | `test_figurinos`: identidades visuais (1) | `define … Character(image=…)` dos sete colegas (HEAD) e das três pessoas da Copa (esta entrega) não estavam no conjunto esperado | sim, pelos sete; a Copa agrava | O conjunto inclui os dois grupos **e** o teste passou a exigir as 6 imagens registradas e o PNG de cada gesto dos sete (42) e das 18 poses da Copa | 8 OK |
| 6 | `test_interiores_integracao` (2: quarto manhã e noite) | Os dois fundos do quarto foram substituídos de propósito pela frente "sete quarto"; o manifesto antigo exige os bytes do candidato inicial | sim (o HEAD já tem os bytes novos) | Aceita só o hash registrado em `mainquests-progresso-2026-11-13/snapshot-qa-sete-quarto.json`, que tem de diferir do original; qualquer outro desvio reprova | 5 OK |
| 7 | `test_audio_transition_runtime` (1) | Cue `day_end` aponta para `scene_9_retorno_casa_sem2.rpy:50`, hoje uma linha vazia; o texto está em `:51` | sim (`scene_9` não foi tocada) | Frente de áudio corrigiu somente `source`, de `:50` para `:51`, após conferir texto único e narrador. Delta em `../arte/campeonato-2026-11-13/integracao/ancoras-audio-transicoes.patch` | resolvido: 3 testes de transições e 22 testes relacionados aprovados |
| 8 | `test_catalog_preservation` (4) | O contrato `docs/catalogo/preservation-contract.json` (último commit `2e59e29`) registra revisões que já não batem com 9 fontes e arquivos | sim: nenhuma das 7 fontes bate com o hash original nem com o revisado no HEAD | **Não alterado (catálogo).** Ver abaixo | aberto |

Detalhe do item 8, exatamente o que o verificador imprime hoje (`tools/check_catalog_preservation.py`): `source.review_drift` ×9 (`game/data/backgrounds.rpy`, `intermissoes_saude|startup|corporativo.rpy`, `game/logic/intermissao.rpy`, `story/intermissoes/startup/mentoria.rpy`, `story/intermissoes/saude/mentoria_encontros.rpy`, `evolucao/quarto/quarto_manha_base.png` e `quarto_noite_base.png`), `asset.drift` ×21 (fundos de empresa, escritório, coworking, trânsito…), `manifest.reference_missing` ×7 e `document.invalid` em `docs/catalogo/visual-manifest.json`. A mensagem do coordenador dizia que o catálogo foi reconciliado, mas `preservation-contract.json` continua sem alteração; se a frente documental o atualizou em outro arquivo, este teste não o enxerga. A única diferença causada por esta entrega é que `logic/intermissao.rpy` ganhou 3 linhas (Copa, `im_ja_feita`); ele já estava em deriva e continua.

## Efeitos colaterais verificados

- As 8 mudanças em testes não afrouxam asserção: onde o esperado mudou, há evidência de contrato (commit ou snapshot citado) e a verificação passa a cobrir mais (itens 3, 5, 6).
- Os testes relacionados à Varal e à Copa continuam passando: `test_varal_serie`, `test_campeonato`, `test_favores*`, `test_corpos_favores`, `test_audio_npc_direction` (102 OK na rodada anterior; a suíte inteira, 427 testes, só falha nos 5 acima).
- Preservados: os 63 arquivos autorais, `previa_transicoes.ogg` e as demais alterações; a correção da Varal está intacta.

## Limites

Sem SDK (runtime não mudou), sem reexecução das suítes de motor. O baseline foi montado com o **texto** do HEAD; os módulos que dependem de PNG (`test_figurinos`, `test_interiores_integracao`) foram julgados pelo hash do HEAD (`git show`) e pelos snapshots, não por uma segunda árvore completa (o HEAD completo ocupa 4 GB no X, acima do limite de 1 GB). Os 51 MB da exportação ficam em `X:/dev-tmp/requirements-whisper/triagem-tools-13nov/` junto com os logs `cpu-1.txt` e `cpu-2.txt`.
