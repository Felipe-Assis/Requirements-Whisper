# Reconciliacao do contrato de preservacao

## Acompanhamento

1. Diagnostico e rastreio de evidencias: concluido.
2. Contrato, destinos historicos e testes negativos: concluido.
3. Verificacao final e lista seletiva: concluido; commit reservado ao coordenador.

TodoWrite indisponivel; este registro acompanha apenas esta tarefa. Coordenador mantem a consolidacao.

## Causa e decisao

O visual-manifest.json e JSON valido e permanece byte a byte intacto. O erro document.invalid era causado por sete referencias a caminhos arquivados, nao por sintaxe. O verificador agora resolve apenas referencias documentais historicas por sete movimentos explicitos de arquivamento, com hash do manifesto e do original; referencias runtime continuam obrigadas a existir no caminho ativo.

Sete fontes e 23 assets tinham revisoes superadas. Nenhum hash original foi reescrito; cada atualizacao exige hash ja registrado em snapshot/manifesto independente. As revisoes anteriores permanecem no contrato. Os 23 originais foram encontrados e conferidos por hash; o quadro abaixo separa arquivo ativo e copia historica.

Esta verificacao nao produz novas aprovacoes artisticas nem checks de execucao. O reflexo de Iara continua ambiguo; os limites de campanha, web e audicao dos relatorios anteriores permanecem. Nenhum runtime, arte ou audio foi editado.

## Matriz de proveniencia

| Arquivo ativo | Evidencia do hash atual | Original preservado |
|---|---|---|
| `game/data/backgrounds.rpy` | `docs/arte/producao-cenarios-2026-11-12/snapshot-qa-vida4.json` | `Fonte historica: hash original e revisoes anteriores preservados no contrato` |
| `game/data/intermissoes_saude.rpy` | `docs/arte/producao-cenarios-2026-11-12/snapshot-qa-vida4.json` | `Fonte historica: hash original e revisoes anteriores preservados no contrato` |
| `game/data/intermissoes_startup.rpy` | `docs/arte/producao-cenarios-2026-11-12/snapshot-qa-vida4.json` | `Fonte historica: hash original e revisoes anteriores preservados no contrato` |
| `game/data/intermissoes_corporativo.rpy` | `docs/arte/producao-cenarios-2026-11-12/snapshot-qa-vida4.json` | `Fonte historica: hash original e revisoes anteriores preservados no contrato` |
| `game/logic/intermissao.rpy` | `docs/arte/campeonato-2026-11-13/integracao/snapshot-final.json` | `Fonte historica: hash original e revisoes anteriores preservados no contrato` |
| `game/story/intermissoes/startup/mentoria.rpy` | `docs/arte/producao-cenarios-2026-11-12/snapshot-qa-vida4.json` | `Fonte historica: hash original e revisoes anteriores preservados no contrato` |
| `game/story/intermissoes/saude/mentoria_encontros.rpy` | `docs/arte/producao-cenarios-2026-11-12/snapshot-qa-vida4.json` | `Fonte historica: hash original e revisoes anteriores preservados no contrato` |
| `game/images/evolucao/quarto/quarto_manha_base.png` | `docs/arte/mainquests-progresso-2026-11-13/snapshot-qa-sete-quarto.json` | `docs/arte/interiores-piloto/originais/quarto_manha_base.png` |
| `game/images/evolucao/quarto/quarto_noite_base.png` | `docs/arte/mainquests-progresso-2026-11-13/snapshot-qa-sete-quarto.json` | `docs/arte/interiores-piloto/originais/quarto_noite_base.png` |
| `game/images/bg/cozinha_noite.png` | `docs/arte/producao-cenarios-2026-11-12/manifesto-integracao-vida.json` | `docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-cozinha-cinema/cozinha_noite.png` |
| `game/images/bg/empresa_cafe_manha.png` | `docs/arte/producao-cenarios-2026-11-12/manifesto-integracao-vida.json` | `docs/arte/producao-cenarios-2026-11-12/_deprecated/polo-refinos-originais/empresa_cafe_manha.png` |
| `game/images/bg/empresa_cafe_tarde.png` | `docs/arte/producao-cenarios-2026-11-12/manifesto-integracao-vida.json` | `docs/arte/producao-cenarios-2026-11-12/_deprecated/polo-refinos-originais/empresa_cafe_tarde.png` |
| `game/images/bg/empresa_exterior_manha.png` | `docs/arte/producao-cenarios-2026-11-12/manifesto-documentacao.json` | `docs/arte/producao-cenarios-2026-11-12/_deprecated/fachadas-originais/empresa_exterior_manha.png` |
| `game/images/bg/empresa_exterior_noite.png` | `docs/arte/producao-cenarios-2026-11-12/manifesto-documentacao.json` | `docs/arte/producao-cenarios-2026-11-12/_deprecated/fachadas-originais/empresa_exterior_noite.png` |
| `game/images/bg/escritorio_interior_festa.png` | `docs/arte/producao-cenarios-2026-11-12/manifesto-integracao-vida.json` | `docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_festa.png` |
| `game/images/bg/escritorio_interior_manha.png` | `docs/arte/producao-cenarios-2026-11-12/manifesto-integracao-localidades.json` | `docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_manha.png` |
| `game/images/bg/escritorio_interior_noite.png` | `docs/arte/producao-cenarios-2026-11-12/manifesto-integracao-localidades.json` | `docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_noite.png` |
| `game/images/bg/escritorio_interior_tarde.png` | `docs/arte/producao-cenarios-2026-11-12/manifesto-integracao-localidades.json` | `docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_tarde.png` |
| `game/images/bg/escritorio_interior_vazio.png` | `docs/arte/producao-cenarios-2026-11-12/manifesto-integracao-localidades.json` | `docs/arte/producao-cenarios-2026-11-12/_deprecated/escritorios-originais/escritorio_interior_vazio.png` |
| `game/images/bg/fachada_instituto_tarde.png` | `docs/arte/producao-cenarios-2026-11-12/manifesto-documentacao.json` | `docs/arte/producao-cenarios-2026-11-12/_deprecated/fachadas-originais/fachada_instituto_tarde.png` |
| `game/images/bg/refeitorio_tarde.png` | `docs/arte/producao-cenarios-2026-11-12/manifesto-integracao-localidades.json` | `docs/arte/producao-cenarios-2026-11-12/_deprecated/originais/refeitorios/refeitorio_tarde.png` |
| `game/images/bg/sala_reunioes_manha.png` | `docs/arte/producao-cenarios-2026-11-12/manifesto-integracao-localidades.json` | `docs/arte/producao-cenarios-2026-11-12/_deprecated/polo-refinos-originais/sala_reunioes_manha.png` |
| `game/images/bg/sala_reunioes_tarde.png` | `docs/arte/producao-cenarios-2026-11-12/manifesto-integracao-localidades.json` | `docs/arte/producao-cenarios-2026-11-12/_deprecated/polo-refinos-originais/sala_reunioes_tarde.png` |
| `game/images/bg/startup_coworking_manha.png` | `docs/arte/producao-cenarios-2026-11-12/manifesto-integracao-vida.json` | `docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-coworking-telas/startup_coworking_manha.png` |
| `game/images/bg/startup_coworking_noite.png` | `docs/arte/producao-cenarios-2026-11-12/manifesto-integracao-vida.json` | `docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-coworking-telas/startup_coworking_noite.png` |
| `game/images/bg/startup_coworking_tarde.png` | `docs/arte/producao-cenarios-2026-11-12/manifesto-integracao-vida.json` | `docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-coworking-telas/startup_coworking_tarde.png` |
| `game/images/bg/transicao_onibus.png` | `docs/arte/producao-cenarios-2026-11-12/manifesto-documentacao.json` | `docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-transicoes/transicao_onibus.png` |
| `game/images/bg/transito_manha.png` | `docs/arte/producao-cenarios-2026-11-12/manifesto-integracao-vida.json` | `docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-transito/transito_manha.png` |
| `game/images/bg/transito_noite.png` | `docs/arte/producao-cenarios-2026-11-12/manifesto-integracao-vida.json` | `docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-transito/transito_noite.png` |
| `game/images/bg/transito_tarde.png` | `docs/arte/producao-cenarios-2026-11-12/manifesto-integracao-vida.json` | `docs/arte/producao-cenarios-2026-11-12/_deprecated/originais-transito/transito_tarde.png` |

Hashes completos e cadeia de revisoes: [registro JSON](preservacao-reconciliada.json).

Sete destinos historicos: registro JSON acima e [manifesto de arquivamento](../localidades-final-2026-11-12/arquivamento.json).

Nenhuma geracao HTML foi necessaria: a correcao trata do contrato historico, sem mudar conteudo ou consumidores do atlas.

## Verificacoes

O verificador de preservacao passou nas 543 verificacoes, sem falhas nem desvios: [resultado](check-preservacao-final.json). O verificador do atlas passou em 858 arquivos/hashes, 2931 links HTML e 83 movimentos historicos. Visual-manifest e map-manifest continuam sem diff.

Os testes adicionais rejeitam manifesto de arquivamento adulterado, evidencia de revisao alterada, original preservado corrompido e caminho historico ausente usado pelo runtime. A cadeia anterior de revisoes nao foi descartada.

Nenhum SDK, Docker, WSL ou worktree foi criado. O log da rodada fica em `X:/dev-tmp/requirements-whisper/preservation-tests-final.log` para revisao do coordenador; as fixtures temporarias dos testes fazem limpeza automatica. Os arquivos autorais e a previa de audio externa foram preservados.

A suite combinada terminou com **57 testes OK** (preservacao, ocorrencias e catalogo completo). O PowerShell sinalizou stderr do unittest como erro nativo apesar do resumo OK; a suite de preservacao foi repetida capturando explicitamente o codigo do processo, registrado em [resultado dos testes](testes-preservacao-final.json). Nenhuma falha foi ocultada por atualizacao de baseline.
