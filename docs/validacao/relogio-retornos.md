# Relógio nos retornos ao quarto

Revisão independente em 9 de novembro de 2026. Comparação do patch com `1709f7c`, leitura do helper de cenário e execução dos testes Python; nenhum runtime foi editado por esta revisão. O agente de agenda implementou a correção. A global canônica de `1709f7c` não contém este patch e não é usada para aprová-lo.

## Defeito confirmado e correção

| Fonte e ponto atual | Antes | Depois |
| --- | --- | --- |
| `game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy:128` e `:133` | Escritório noturno e quarto noturno ainda às 15h, embora a fala já diga “No fim do dia”. | `time_at_least(18, 0)` antes do escritório noturno; quarto usa o fundo correspondente ao relógio. O helper não atrasa uma hora já posterior. |
| `game/story/act5_implementacao/scene_18_2_codificacao_final.rpy:149` e `:160` | Escritório da tarde às 08h11 durante a transição, 08h28 depois dela; quarto noturno às 08h28 durante o fade e 08h40 depois do deslocamento. | O encerramento da revisão passa para pelo menos 15h; os 17 minutos são aplicados antes do escritório, e os 12 minutos antes do quarto. No caminho usual, 15h17 e 15h29, com quarto diurno. |
| `game/story/act5_implementacao/scene_21_avaliacao_final.rpy:151` | Quarto fixo noturno, herdando 14h. | Quarto diurno às 14h. A fala “De volta ao quarto” não exige uma noite inventada; o horário permanece. |
| `game/story/rota_startup/st_16_codificacao.rpy:276` | Quarto noturno entrava antes de atualizar o relógio para 21h30. | 21h30 é definido antes de `scene` e `with fade`. O horário da fala seguinte permanece o mesmo. |
| `game/story/rota_startup/st_18_lancamento.rpy:330` | Quarto noturno entrava antes de atualizar o relógio para 22h. | 22h é definido antes da imagem e da transição. O horário da fala seguinte permanece o mesmo. |

Os dois retornos diurnos de Saúde usam a arte já existente `bg quarto_manha`, escolhida pelo helper também à tarde. Há duas variantes de iluminação do quarto, não três. O patch corrige a contradição dia/noite; não acrescenta uma nova arte vespertina nem recalcula a duração de cada viagem narrada.

## Continuidade e alcance

O diff foi conferido integralmente. Não muda texto, menus, condições de avaliação, recompensas, contatos, `call`, `jump` ou `return`. Uma comparação adicional retirou apenas declarações de cenário e operações de relógio dos cinco fontes e confirmou igualdade de todo o conteúdo restante com `1709f7c`. Os nomes dos labels e a sequência das escolhas ficam preservados.

A festa já dizia “No fim do dia”; por isso o piso de 18h acompanha a passagem narrada. O encerramento de codificação já mostrava escritório da tarde, sem exigir noite na volta para casa. O final de Saúde tampouco exige noite. Na Startup, apenas a posição das atribuições muda: os valores de 21h30 e 22h já existiam. Não há nova cobrança de energia ou minutos de atividade da intermissão.

`time_at_least` opera no relógio de horas/minutos existente, sem criar uma data ou migrar saves. Esta revisão não prova retomada de um save parado em cada um desses statements nem elimina todos os saltos de horário da campanha. Também não é uma avaliação da duração narrativa de cada apresentação ou deslocamento.

## Verificação

- `python -B -m unittest tools.test_cronologia_quarto tools.test_world_routine`: **17 testes aprovados**, executados nesta revisão. Os seis casos novos executam os helpers reais de relógio e fundo nas operações extraídas dos trechos; os demais incluem limites de período e preservação de hora posterior.
- `git diff --check` nos cinco fontes: aprovado.
- Checker de preservação antes e depois do patch: **508 verificações, zero erros e zero desvios**. JSONs em `X:/dev-tmp/requirements-whisper/continuidade-qa/relogio-retornos-preservacao-before.json` e `relogio-retornos-preservacao-after.json`.
- O teste Python não renderiza o fade, não percorre integralmente as cenas nem comprova save/load. O SDK dirigido, o lint e o rebuild posteriores ao patch ficam sob execução serial do coordenador. Resultados de uma versão anterior não são atribuídos a esta revisão.

## Contrato e hashes revisados

Nenhum dos cinco fontes consta nominalmente em `source_files`, regras ou revisões de hash de `docs/catalogo/preservation-contract.json`; o checker também não encontrou desvio de referência indireta. Portanto este patch não exige atualizar hashes do contrato. Não foi feita nenhuma alteração nele.

SHA-256 dos bytes dos arquivos revisados no worktree, após o patch:

| Arquivo | SHA-256 |
| --- | --- |
| `game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy` | `7c922132e467dc6d74c742a14b98fa484f19e001a6c59fced6320c36fbf5d140` |
| `game/story/act5_implementacao/scene_18_2_codificacao_final.rpy` | `4462c8c5f38ad3b42572bb6e91852745d36ae92c0a29ee9a85f3752699588d59` |
| `game/story/act5_implementacao/scene_21_avaliacao_final.rpy` | `6d9e90eb7a88a948fbfeb8aaaf3d599d27adf6ee0a59005b561742ee29efda6f` |
| `game/story/rota_startup/st_16_codificacao.rpy` | `a3fcb945ec414f04cf4d72d108c61b11ec221a089654eb2e4ab796fb12645a8d` |
| `game/story/rota_startup/st_18_lancamento.rpy` | `5c8ec2c7fb4530e3180e96a1f1d12a0a86d20552499f090cc7ca762c26554424` |
| `tools/test_cronologia_quarto.py` | `845bc688409e3ee2873efbe8bba2b028ca855d7e184fd7687ad83ab5e26f1cc1` |

A lista identifica o conteúdo examinado, não autoriza diferenças posteriores silenciosamente. O teste novo está incluído para distinguir esta verificação da suíte global anterior.

## Execução posterior ao patch

O coordenador executou `ponta_a_ponta::rota_completa` no SDK 8.5.3 após os cinco ajustes: **três casos, 36 asserções e sete hooks aprovados**, em 192,353 segundos, com stderr vazio. Saúde, Startup e Corporativo chegaram ao final. O patch foi integrado na main canônica em `a52dd6d`; o build posterior teve lint limpo. Essa rodada comprova os percursos automatizados examinados, sem se apresentar como repetição integral da global de `1709f7c`.
