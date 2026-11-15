# Integração das Preferências com o guia opcional

Data: 2026-11-15. Task `task_c970747053ca`. Código: `3be1ee7`.

Checkpoint `checkpoint-sol-preferencias-20261115` em `9f25f90`; árvore limpa antes da atualização. `git merge --no-edit main` avançou por fast-forward até `9197009`, base desta correção. A main estava sendo atualizada pela coordenação; registro o commit efetivamente incorporado. Não houve merge desta branch na main, push nem merge da branch Sonnet.

## Correção e cobertura

Só `game/tests/revisao_aprendizagem.rpy` mudou no código. Nenhuma tela real foi apagada, renomeada ou substituída; produção e R27 permanecem iguais à base.

O teste antigo `preferencias_funcionam_sem_tela_do_guia_isolado` pressupunha que `tutorial_rever_botao` não existia. O teste `preferencias_funcionam_com_guia_opcional` cobre oito combinações: menu inicial/partida, fonte normal/maior e consulta real/ausência simulada. A simulação responde `False` somente para a consulta de existência desse componente, delegando as demais telas à função original. A função original e a existência registrada são verificadas antes/depois; a restauração também está no `after testcase`, inclusive em falhas.

Quando o componente real existe, o teste confere `pref_rever_guia`, sua sensibilidade apenas em partida e, em partida, abre o guia real em modo revisão e sai com Escape. Relógio, energia, decisões, registros e preferências permanecem iguais. Na ausência simulada, o botão não é renderizado, mas a definição real continua registrada. Fonte maior e transições são alternadas duas vezes e conferidas; Escape retorna à partida ou ao menu inicial. O snapshot de preferências sobrevive a MainMenu; o hook da suíte restaura os valores anteriores a cada caso.

## Ensaio com o componente real

O checkout da main incorporada ainda não contém `game/scripts/mechanics/tutorial_guiado.rpy`. Para validar presença sem editar a branch Sonnet nem incluir produção em nosso commit, criei um projeto temporário em `X:/dev-tmp/Requirements-Whisper/sol-integracao-preferencias-20261115a/ensaio-sonnet`:

- Fontes/configurações locais copiadas da base `9197009`; nenhum `.git`, worktree ou asset grande foi duplicado.
- Arquivo real `game/scripts/mechanics/tutorial_guiado.rpy` extraído integralmente por `git show 66dcf5c:<arquivo>`, sem mudanças.
- Um arquivo exclusivo do ensaio acrescenta o `game/` original a `config.searchpath`, para leitura dos assets existentes. A produção do checkout não recebe esse arquivo.
- O teste alterado é idêntico, byte a byte, entre checkout e ensaio; o componente é idêntico ao blob Sonnet. [Manifesto e SHA256](integracao-preferencias/ensaio-manifesto.json).

Esse ensaio combina nossa main com o arquivo real do guia; não é uma integração completa da branch Sonnet. Não valida notebook/HUD/abertura ou a suíte global.

## Comandos e resultados

SDK: `C:/Program Files (x86)/renpy-8.5.3-sdk`, launcher `lib/py3-windows-x86_64/python.exe renpy.py <projeto>`, Ren'Py 8.5.3.26051504/Python 3.12.7. Savedirs sintéticos sob a pasta exclusiva da execução; nenhum save real usado. Para a suíte própria, `RW_INSPECAO_DIR=<execução>/capturas`, `RW_INSPECAO_FASE=depois`.

| Comando | Resultado próprio |
| --- | --- |
| SDK `<checkout> lint`, antes de editar | exit 0, sem diagnósticos; [baseline](integracao-preferencias/lint-baseline.txt) |
| SDK `<ensaio> test revisao_aprendizagem::preferencias_funcionam_sem_tela_do_guia_isolado --savedir <execução>/saves-baseline --hide-execution all`, antes da correção | exit 1; quatro falhas na asserção de ausência; [RED completo](integracao-preferencias/sdk-red-componente-real.txt) |
| SDK `<ensaio> test revisao_aprendizagem::preferencias_funcionam_com_guia_opcional --savedir <execução>/saves-componente-real --hide-execution all` | exit 0; oito casos/68 asserções; [saída completa](integracao-preferencias/sdk-componente-real.txt) |
| SDK `<checkout> test revisao_aprendizagem --savedir <execução>/saves-checkout --hide-execution all --overwrite-screenshots` | exit 0; 40 casos/188 asserções; [saída completa](integracao-preferencias/sdk-checkout.txt) |
| SDK `<checkout> lint`, final | exit 0, sem diagnósticos; [saída](integracao-preferencias/lint-final.txt) |
| `git diff --check 9197009 HEAD` | exit 0; [diff de código sem contexto](integracao-preferencias/diff.patch) |

A baseline de quatro falhas já era relatada por Sonnet (`sonnet-dispositivos-report.md`, seção do conflito entre branches); esse relato é evidência externa. Reproduzi agora as mesmas quatro falhas no ensaio com o arquivo real. Uma primeira chamada do seletor usou ponto em vez de `::` e não iniciou casos; corrigi o comando antes do RED acima. Uma execução intermediária da fixture encontrou diferença entre o módulo Python `renpy` importado e o alias disponível no store: quatro casos passaram e quatro tiveram erro no callback de simulação. O callback final captura diretamente a consulta original por closure; [saída intermediária preservada](integracao-preferencias/sdk-fixture-alias-renpy.txt). As duas execuções finais passaram.

Sem teste global desnecessário nesta rodada. Não houve inspeção visual ou audição; as capturas dos outros casos foram produzidas automaticamente e são descartáveis. Não alterei estilos, preferências de produção, efeitos do guia, itens, defaults, labels ou IDs salvos. O nome do testcase foi atualizado; não é identificador de save.

## Limpeza e pendências

Outputs exclusivos em `X:/dev-tmp/Requirements-Whisper/sol-integracao-preferencias-20261115a`: 862 arquivos/104.117.461 bytes antes da limpeza. Alvo absoluto, ancestrais, zero reparse points e zero processos utilizando a pasta foram conferidos; [recibo](integracao-preferencias/limpeza-verificacao.json). Evidências pequenas foram preservadas neste diretório de validação.

A exclusão do alvo exato via `Remove-Item -LiteralPath ... -Recurse -Force`, com `try/finally`, foi rejeitada por `blocked by policy`. Não houve tentativa por outro meio. Pasta preservada para a coordenação revisar no fechamento; [retenção e espaço C:/X:](integracao-preferencias/limpeza.json). Pastas bloqueadas de rodadas anteriores não foram tocadas. Nenhum Docker foi criado/utilizado, nenhum worker foi disparado, e branch/worktree não foram removidos; o checkpoint fica para a coordenação.

Resta revisão independente do diff a partir de `9197009` e integração pela coordenação antes da branch Sonnet. Não se declara aprovação independente nem suíte global verde.
