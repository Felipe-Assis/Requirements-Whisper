# Ensaio final de celular, continuidade e emotes

**HEAD congelado e testado: `6437eb17839b5166eac48bbc207ada6079908199`.** Todos os 399 arquivos `.rpy` do snapshot foram extraídos diretamente desse commit, sem alterações de fonte ou teste. Apenas um init de infraestrutura acrescenta o searchpath de assets. `sources.json` registra cada hash e `ensaio.py.txt` reproduz a preparação e os comandos.

Durante o ensaio, main avançou para `62795292d0f2b29a118fea6560460c24a6ca2ff0`; as árvores **game são idênticas**, conforme `head-identity.json`. Não se atribui a execução a um HEAD diferente do efetivamente congelado.

## Resultados

SDK Ren'Py **8.5.3.26051504**, ANGLE e áudio dummy. Todos os comandos retornaram **exit 0**; comandos completos, PIDs e exits reais em `results.json`.

| Alvo solicitado | Casos | Asserções |
| --- | ---: | ---: |
| `celular_feedback` completo, incluindo resumo | 9 | 49 |
| `retornos_continuidade::startup_mensagem_sinal_antes_da_fala` | 1 | 2 |
| `intermissoes::ponto_salvo_avanca_uma_vez` | 1 | 3 |
| `emotes_personagens::n2_load_atravessando_troca_de_pessoa` | 1 | 4 |
| Total | **12** | **58** |

Lint: exit 0, sem erros/avisos (`lint.txt`). Não houve falha nem necessidade de correção de produção. Não se repetiram os 64 casos anteriores ou a suíte Python completa, que ficou com a coordenação.

O resumo foi conferido nas fontes normal e maior: não aparece o chip do local anterior nem o aviso de energia sobre o título. A fila mantém os mesmos IDs durante quatro segundos e o cartão retorna após Continuar, com energia 9. As quatro capturas arquivadas mostram esses dois estados nas duas fontes. Foram inspecionadas as capturas do resumo maior e do aviso retomado; as demais seguem a mesma regressão parametrizada. JPEG 90 sem corte/redimensionamento, com hashes dos PNGs de origem e dos JPEGs em `capturas.json`.

Os demais alvos aprovados exercitam o sinal antes da fala real de Tainá em st03, save/load do ponto de parada avançando uma única vez e save/load atravessando a troca de pessoa dos emotes. Este é o ensaio conjunto mínimo solicitado; não equivale a playthrough completo de campanha. O driver dummy não permite escuta humana do áudio.

## Integridade e isolamento

`before.json`, `after.json` e `comparison.json` comprovam igualdade antes/depois de:

- 399 fontes do snapshot e 399 fontes do checkout canônico;
- init gerado exclusivamente para leitura dos assets;
- três fontes tipográficas do SDK (DejaVu Sans, DejaVu Sans Bold e Twemoji);
- metadados dos savedirs reais, agregados sem copiar seu conteúdo.

A conferência Git de `game` contra o HEAD congelado também ficou vazia depois do teste. Assets foram apenas lidos do canônico. Nenhum SDK foi lançado no canônico ou no worktree, e nenhum save real foi usado. O SDK instalado foi reutilizado; não houve Docker.

Snapshot e saídas: `X:/dev-tmp/requirements-whisper/celular-feedback-20261115/integracao-main-final/`. Saves primários em `saves`, secundários em `sdk/game/saves`, e `RENPY_PATH_TO_SAVES=secondary` para persistência auxiliar, tokens e backups. TEMP/TMP também ficaram nessa pasta exclusiva. O runner registra cada filho e encerra somente seu próprio processo em interrupção, com coleta de hashes no `finally`.

## Temporários e encerramento

`temp-inventory.json` registra quatro diretórios próprios, tamanho, zero reparse points, nenhum processo Python da frente ativo e espaço disponível em C:/X:. Os três diretórios antigos (`run1`, `run2`, `run3`) tiveram exclusão bloqueada anteriormente e não foram tocados novamente, conforme instrução. A pasta desta execução fica retida **para revisão final do coordenador**, com responsável e revisão em 15/11/2026; as evidências pequenas já estão arquivadas aqui. A remoção após revisão cabe ao coordenador.

Nenhum worktree/branch foi removido nesta frente; o coordenador encerra o worktree após incorporar este relatório. O commit contém somente registros na pasta atribuída, sem merge em main, sem mudanças de funcionalidades, catálogo ou ledger.
