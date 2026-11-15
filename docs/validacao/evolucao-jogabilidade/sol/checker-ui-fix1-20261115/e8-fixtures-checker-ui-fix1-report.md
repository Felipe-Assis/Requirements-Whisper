# Correção I1/I2 das sentinelas de UI

Sol, 15/11/2026, tarefa `task_f21283ce5ea4`. Base exata `95ce414c698a84e38951f4ece535cf2b03968114`; correção no commit `8e5a8ae`. Sem merge, push ou alteração no produto. O fixture de aprendizagem já avaliado não foi reescrito.

## Correções

**I1:** `_ui_action` agora confere a propriedade `sensitive` dentro do botão associado ao ID. Aceita ausência da propriedade ou um único literal `True`; rejeita `False`, propriedades duplicadas e expressões não reconhecidas. Comentários continuam removidos antes da verificação. Não avalia expressões arbitrárias nem pretende resolver a linguagem de telas.

As regressões cobrem `hud_mochila`, `portal_candidatar` e `portal_confirmar`, inserindo `sensitive False` na mesma indentação do ID. Também cobrem tabulação/comentário inline e os positivos `sensitive True # sensitive False`. Os botões originais continuam aceitos.

**I2:** `_intro_portal_valid` exige exatamente uma ativação `show screen inventory_button` no nível principal suportado da cena. O padrão de `intro.inventory` no contrato recebeu a mesma ancoragem. A regressão move a ativação para o corpo de `if False` e confere a rejeição tanto pelo helper quanto pelo checker completo do fixture.

O diff funcional é local: seis linhas no checker e uma linha de padrão no contrato, com os cobridores correspondentes. Nenhuma mudança em labels, estados, áudio, assets ou telas do produto. O limite continua sendo o reconhecimento finito da estrutura atual; não há prova geral de alcançabilidade, overrides dinâmicos ou execução de todas as ações possíveis. Outra forma sintática exige revisão.

## RED/GREEN e comandos

| Verificação | RED | GREEN |
|---|---|---|
| Fontes reais, mutações apenas em memória | Três botões desativados e ativação inalcançável retornavam `True` | Os quatro retornam `False`; introdução e hover originais continuam `True` |
| Catálogo unitário | 29 testes, 7 falhas/subfalhas: um caso I2 e duas variantes em cada um dos três botões I1 | 29 testes PASS, 2,846 s |
| Catálogo + chat de roteiro + emotes | — | 53 testes PASS, 10,709 s |
| Checker real | Referência anterior: REVIEW, 549 checks, zero erros, 31 revisões | REVIEW, exit 2, 549 checks, zero erros, **31 findings idênticos** à evidência da base |
| Diff completo da rodada | — | `git diff --check` sem problemas |

Comandos executados, a partir deste checkout:

```powershell
python X:/dev-tmp/Requirements-Whisper/sol-e8-checker-fix1-20261115a/run-targeted.py red
python X:/dev-tmp/Requirements-Whisper/sol-e8-checker-fix1-20261115a/probe-real.py red
python X:/dev-tmp/Requirements-Whisper/sol-e8-checker-fix1-20261115a/run-targeted.py green
python X:/dev-tmp/Requirements-Whisper/sol-e8-checker-fix1-20261115a/probe-real.py green
python X:/dev-tmp/Requirements-Whisper/sol-e8-checker-fix1-20261115a/run-targeted.py final
python tools/check_catalog_preservation.py --repo . --report X:/dev-tmp/Requirements-Whisper/sol-e8-checker-fix1-20261115a/checker-real.json
git diff --check
```

O runner chama `python -m unittest tools.test_catalog_preservation` em RED/GREEN e acrescenta `tools.test_chat_roteiro tools.test_emotes` no final. Usa Python instalado **3.10.5**, TEMP/TMP e `RW_CATALOG_TEST_DIR` exclusivos em X, com `try/finally` para registrar resultado e ausência de arquivos residuais dos fixtures. Não houve descoberta global nem nova execução SDK, pois nenhum `.rpy` foi alterado. As saídas dos testes finais ainda contêm o aviso existente `DeprecationWarning: invalid escape sequence '\%'`; ele não foi suprimido ou tratado como erro.

O probe lê as fontes reais do checkout, aplica as quatro mutações somente a strings e chama os helpers. Não escreve fontes nem inicia o jogo. `real-probe-red.json` e `real-probe-green.json` preservam os resultados antes/depois.

## Preservação e evidências

`preservation-verification.json` registra a comparação estrutural: somente a regra `intro.inventory` difere no contrato; baseline, hashes, revisões e históricos continuam iguais. A lista completa de findings do checker real, incluindo mensagens, caminhos e severidades, é igual à de `95ce414`. O exit 2 significa revisão pendente, **não aprovação das 31 ocorrências**.

Os 47 arquivos do manifesto original mantêm seus hashes, conferidos novamente sem modificar o manifesto. `game/tests/revisao_aprendizagem.rpy` permanece idêntico à base. Não foram atualizados índices ou editados arquivos de outros owners.

Evidências duráveis nesta pasta: logs RED/GREEN/final, probe, runner, resultados reais do catálogo, verificação de preservação e manifesto SHA256, cerca de 26 KB antes deste relatório. Os arquivos de texto estão em UTF-8/LF. Não houve playtest, inspeção visual ou audição nesta rodada; as correções são estáticas e ainda dependem de re-review de I1/I2.

## Limpeza

Pasta exclusiva: `X:/dev-tmp/Requirements-Whisper/sol-e8-checker-fix1-20261115a`, **24.017 bytes** na conferência anterior à limpeza. Os fixtures temporários foram removidos pelo runner. Antes da tentativa de excluir a pasta, foram conferidos o caminho absoluto, zero reparse points e nenhum processo Python/Ren'Py usando o alvo; as provas pequenas já estavam preservadas no repositório.

**A tentativa única de `Remove-Item -LiteralPath ... -Recurse -Force`, com `try/finally`, foi rejeitada antes da execução por `blocked by policy`.** Não houve mecanismo alternativo ou nova tentativa. A pasta permanece para ação do coordenador na revisão desta entrega. Nenhuma pasta anteriormente bloqueada foi alterada ou recebeu nova tentativa de exclusão.

Nenhum Docker, novo clone, worktree ou asset foi criado. Este worktree/branch continua com o coordenador para revisão e integração; não foi removido. Restam o re-review desta correção, as pendências externas já registradas e a limpeza bloqueada.
