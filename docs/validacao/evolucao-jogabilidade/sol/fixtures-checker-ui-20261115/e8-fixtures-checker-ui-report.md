# Fixtures de material e sentinelas do portal e da mochila

Entrega de Sol para `task_78fb13708966`, em 15/11/2026. Os dois casos SDK voltam a conferir o destaque depois de consultar o documento real; as sentinelas reconhecem os adaptadores integrados sem aprovar hashes. **Checker do produto: REVIEW, zero erros e as mesmas 31 ocorrências pendentes.** Não é aprovação global da main.

## Base, propriedade e commits

- Checkpoint anterior: `d547ae9cc65603e50f5e1ee2deec11f7d5bc47e1`.
- Main incorporada na branch do worker: `7da77b6305fcd2da6d73604afe0b09a54d5d7e85`, com R29 e Sônia, pelo merge `4b0c46e82740558ace68ec9afc8a615bf4f2cf0d`.
- Fixture: `367d4a6fb25a52b81b014c559c778c17edd30504` — consulta e fechamento do material antes da questão.
- Checker, testes e contrato: `a4c4a7b8bc7da8d90fa5a95bb1ed8d351fd5ecb0`.
- Alterações próprias: somente `game/tests/revisao_aprendizagem.rpy`, `tools/check_catalog_preservation.py`, `tools/test_catalog_preservation.py`, `docs/catalogo/preservation-contract.json` e relatórios/evidências autorizados. Código e testes de outros owners, inclusive Luna, não foram editados nesta rodada.
- Sem merge na main, push, novos workers, geração de índices ou aceite de assets/fontes.

O SDK rodou em `X:/dev-tmp/Requirements-Whisper/sol-e8-fixtures-20261115a/sdk`, snapshot novo de 394 arquivos rastreados da base integrada. Reutilizou **somente para leitura** os assets congelados em `sol-e8-main-20261115a/main-python/game`: o diff de mídia entre aquela revisão e a base atual foi vazio, portanto nenhum clone completo ou cópia adicional do catálogo foi necessário. Fontes atuais, inclusive R29/Sônia, vieram da base integrada, não da branch antiga. A conferência final das 394 fontes encontrou somente a alteração autorizada do fixture; SHA256 conjunto final `b7cfd13aea061cfe2df62c0fe44a3ddb402f8dff78a68ae9faf60ec48bd5d6b9`.

## Correções e limites

### Material antes da questão

Os dois parâmetros `maior=False/True` de `destaque_real_no_legado_com_foco_em_outra_alternativa` agora esperam `av_documento_tela`, conferem o ID `co_doc_ciclo_legado`, o título curto renderizado e as etapas inicial/final do conteúdo. Conferem que a consulta ainda não gravou `co_ok_manutencao`, fecham pelo **Esc real da tela** e seguem à choice e às assertions existentes de orientação/foco. O timeout continua em **35 segundos**, sem Jump adicional nem chamada direta de mutador para contornar o documento.

### Checker e contrato

- `intro.inventory` continua exigindo os seis itens, acesso à mochila e chegada existente; exige chamadas efetivas de currículo, portal e convite, na ordem atual e no nível principal da cena. Rejeita atribuição de rota na introdução.
- Os adaptadores `curriculo_preencher` e `portal_vagas_candidatura` têm suas sequências atuais conferidas, inclusive retorno da tela, validação das três rotas e gravação do valor confirmado. Os IDs `portal_candidatar`/`portal_confirmar` precisam pertencer aos botões com as ações reais; comentários não contam. O portal não pode devolver uma rota por outro botão/atalho ou embrulhar a confirmação em ação inoperante.
- `inventory.hover` reconhece `mochila_hover_imagem()` e verifica por AST o corpo atual do provider: mochila completa usa a imagem completa e os demais estados a vazia. O botão real precisa ter hover único, ID único e a lista de ações que fecha a dica e abre a mochila, sob `inventory_enabled`.
- IDs, ações e guardas são associados por indentação no escopo conhecido; propriedades posteriores que anulam o ID/action/hover anterior são rejeitadas. `_scope` passou a encerrar também em dedent relativo, necessário para o provider dentro de `init python`.
- O contrato só mudou nos dois grupos de regras, na lista de fontes lidas (portal/provider) e na descrição dos limites. **Baseline, hashes, documentos históricos, reviewed_source_changes, reviewed_asset_changes e originais preservados ficaram idênticos.** A verificação estruturada está em `protection-verification.json`.

É um reconhecedor estático finito dos adaptadores e botões atuais, sem importar/executar Ren'Py. Não interpreta chamadas arbitrárias, efeitos de funções externas, todas as guardas de renderização, overrides dinâmicos ou toda a navegação. Os corpos dos dois labels usam a forma textual atual; o provider e as ações usam AST. Mudanças de estrutura, sintaxe ou formatação não reconhecidas exigem revisão, em vez de receber PASS automático. Os testes SDK complementam essa checagem, mas também não certificam todos os percursos possíveis.

Os fixtures do catálogo são **sintéticos**, com bytes/hashes próprios e um caso canônico do fluxo novo; não requerem que o produto esteja globalmente verde. Permanecem os testes de drift futuro, revisão explícita e preservação dos originais. Negativos novos cobrem item ausente, chamada comentada/condicional, vaga forçada, confirmação ignorada, Return fora da confirmação, hover/provider quebrado, comentário inline, ações embrulhadas, guardas falsas e propriedades sobrescritas.

## Red, green e comandos

SDK: Ren'Py **8.5.3.26051504 / Python 3.12.7**. `python` dos testes unitários: **3.10.5** instalado; o Python embutido do SDK não distribui `unittest`, e a tentativa com ele falhou explicitamente com `No module named unittest`. Não houve nova descoberta global.

| Verificação | Antes / red | Depois / green |
|---|---|---|
| Lint SDK | exit 0, antes das edições | exit 0, depois das edições |
| Dois casos de destaque legado | 2 FAIL, timeout na tela de documento | 2 PASS, 8 assertions |
| Catálogo unitário, fixture novo | 26 testes, 7 falhas por regras antigas | 26 PASS |
| Negativos de sobrescrita adicionais | 3 falhas: hover duplicado e IDs anulados ainda escapavam | incluídos no conjunto final aprovado |
| Catálogo + chat de roteiro + emotes + ajuda | execução final direcionada | **79 PASS**, 11,317 s |
| SDK `revisao_aprendizagem` completo | base reproduzida nos dois casos específicos | **40 PASS, 204 assertions**, 52,515 s |
| SDK `portal_vagas` | — | **16 PASS, 78 assertions**, 33,470 s |
| SDK `dispositivos` | — | **10 PASS, 32 assertions**, 18,411 s |
| Checker real | **FAIL**, exit 1, 546 checks, 2 erros, 31 revisões | **REVIEW**, exit 2, 549 checks, **0 erros e 31 revisões idênticas** |

As três suites SDK finais somam 66 casos e 314 assertions aprovadas; não somar o ensaio isolado dos dois casos como cobertura adicional. O exit 2 do checker significa revisão pendente, não falha ocultada nem PASS. A comparação das listas completas de findings de severidade `review` antes/depois foi igual, inclusive mensagens e caminhos.

Comandos reais e suas saídas estão nos logs desta pasta; forma usada:

```powershell
# Runner exclusivo, SDK sequencial, savedir por chamada e game/saves no snapshot:
python X:/dev-tmp/Requirements-Whisper/sol-e8-fixtures-20261115a/sdk-run.py lint
python X:/dev-tmp/Requirements-Whisper/sol-e8-fixtures-20261115a/sdk-run.py test revisao_aprendizagem::destaque_real_no_legado_com_foco_em_outra_alternativa red
# Depois da correção:
python X:/dev-tmp/Requirements-Whisper/sol-e8-fixtures-20261115a/sdk-run.py test revisao_aprendizagem final
python X:/dev-tmp/Requirements-Whisper/sol-e8-fixtures-20261115a/sdk-run.py test portal_vagas final
python X:/dev-tmp/Requirements-Whisper/sol-e8-fixtures-20261115a/sdk-run.py test dispositivos final
python X:/dev-tmp/Requirements-Whisper/sol-e8-fixtures-20261115a/sdk-run.py lint final
# env RW_CATALOG_TEST_DIR/TEMP/TMP na pasta exclusiva desta execução:
python -m unittest tools.test_catalog_preservation tools.test_chat_roteiro tools.test_emotes tools.test_ajuda_desafios
python tools/check_catalog_preservation.py --repo . --report X:/dev-tmp/Requirements-Whisper/sol-e8-fixtures-20261115a/checker-final.json
git diff --check
```

O conjunto unitário ainda emite `DeprecationWarning: invalid escape sequence '\%'` ao analisar fontes em testes existentes; não houve erro nem suppressão dos avisos. As tentativas de instrumentação também foram registradas: seletor SDK inicialmente com `.` em vez de `::`; nome de log Windows inicialmente incompatível com `::`; primeiro título esperado como texto único, embora a tela separe assinatura e título curto; argumento vazio removido pelo PowerShell em uma chamada extra de lint. Esta última gerou um arquivo de relatório `final` de 618 bytes no cwd: o conteúdo/origem foram conferidos e ele foi movido para a pasta exclusiva em X, deixando o repo sem esse resíduo. O lint foi reexecutado com argumentos corrigidos. Nenhuma dessas tentativas foi apresentada como green.

## Relatório anterior e evidências

`integracao-main-20261115/e8-main-curriculo-report.md` foi corrigido em UTF-8: acentos, símbolos e aspas perdidos pelo transporte de texto via shell voltaram a ser legíveis. O conteúdo técnico, os resultados daquela revisão `1ef35e0` e os limites permanecem os mesmos; não foi rebatizado como ensaio da main atual. A cópia compartilhada foi atualizada com os mesmos bytes.

Conferi uma renderização textual do início com DejaVuSans do SDK, preservada em `report-utf8-render.png`; não é screenshot do jogo nem inspeção de todas as páginas. O arquivo corrigido não contém `?` residual nem U+FFFD. **Os 47 artefatos do manifesto anterior mantêm os hashes originais**, sem reescrever o manifesto ou rehash para obter aprovação. Só o relatório textual recebeu correção; `protection-verification.json` registra seus hashes anterior/corrigido para rastreio.

Esta pasta contém logs, comparação de findings, manifesto das 394 fontes, runner utilizado e evidências pequenas (cerca de 192 KB antes deste relatório). Não houve audição, playtest novo completo das três rotas, inspeção visual global, execução web/mobile ou investigação de i18n/figurinos nesta rodada. Essas pendências continuam com os owners definidos; os findings anteriores de sobreposição não são declarados resolvidos por estes testes.

## Limpeza e pendências

A pasta antiga **`X:/dev-tmp/Requirements-Whisper/sol-e8-main-20261115a` (5,4 GB)** foi mantida sem alteração e sem nova tentativa de exclusão. A nova execução ocupou **109.192.854 bytes** em `X:/dev-tmp/Requirements-Whisper/sol-e8-fixtures-20261115a`; antes da limpeza foram conferidos o alvo absoluto, a ausência de reparse points e de processos Python/Ren'Py usando o caminho. Os runners já registravam `try/finally` e a retenção até arquivar evidências.

**A tentativa única de exclusão da pasta nova por `Remove-Item -LiteralPath ... -Recurse -Force` também foi rejeitada antes da execução: `blocked by policy`.** Nenhum outro mecanismo foi tentado. O coordenador fica responsável pelos dois caminhos preservados e pela liberação/limpeza na revisão desta entrega. Nenhum Docker, clone completo adicional ou worktree foi criado; este worktree/branch continua sob responsabilidade do coordenador. Não houve exclusão de saves reais.

Restam a revisão independente deste diff e a eventual integração pelo coordenador, além das 31 pendências do catálogo e dos trabalhos de R28/R30/outros owners. Não foram atualizados índices nem aceitos hashes para encerrá-las.
