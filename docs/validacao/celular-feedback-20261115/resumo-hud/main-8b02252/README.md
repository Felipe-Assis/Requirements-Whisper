# Resumo da HUD na composição integrada

15/11/2026. Validação solicitada de `main 8b02252 + c982a3b`. Durante a preparação, o coordenador já havia integrado o fix em **`2ce2beb6a144fcfb3ea4d92f83695032bb9268da`**. O preparador confirma que o HUD desse commit é byte a byte o HUD de `8b02252` com as duas mudanças de lista de `c982a3b`; a condição de local de Terra e a proteção de rollback estão preservadas. Não houve alteração adicional de produção.

O snapshot foi extraído diretamente dos objetos Git de `2ce2beb`, sem executar o SDK no checkout canônico. Foram conferidos os hashes de **400 arquivos-fonte** (incluindo o teste Python). Assets foram lidos do checkout canônico; o preparador conferiu ausência de diferenças rastreadas em `game` contra o alvo. Alterações alheias em documentação do checkout não foram tocadas. `sources.json` registra hashes do commit e do snapshot separadamente: a única mudança de teste foi acrescentar a asserção `hud_local_dados() is None` durante o resumo, para validar a integração com Terra. Há ainda o init de searchpath para leitura dos assets. Nenhum código de produção foi sobrescrito no snapshot.

| Verificação | Resultado |
| --- | --- |
| Python `tools/test_hud_resumo.py` extraído de main, executado no snapshot | 2/2 passaram |
| SDK `celular_feedback::resumo_pausa_avisos_sem_consumir_fila` | 2 fontes, 16/16 asserções |
| SDK `celular_feedback::rollback_nao_deixa_aviso_da_linha_abandonada` | 1 caso, 4/4 asserções |
| Lint SDK 8.5.3 | exit 0, sem erros/avisos |
| Diff de documentação | `git diff --check` limpo |

O ensaio confirma a ausência da coluna de avisos e do local anterior durante `im_resumo`, preservação dos IDs por quatro segundos, energia 9 e reaparecimento do aviso após Continuar. O rollback mantém um único aviso com total 2. As cinco capturas foram arquivadas como JPEG 90 sem corte/redimensionamento; as duas fontes foram inspecionadas. Logs e comandos estão nos arquivos `sdk-*.txt`, `python.txt`, `lint.txt` e `test-results.json`; hashes e origens das imagens em `capturas.json`.

Preparação reproduzível: `setup.py.txt` nesta pasta, seguido pelo runner da pasta superior com `/run1` substituído por `/run3`, selecionando somente os dois casos indicados. O runner registra o processo filho e o encerra em caso de interrupção. SDK/ANGLE/áudio dummy somente em `X:/dev-tmp/requirements-whisper/celular-feedback-20261115/run3/sdk`; saves primários em `run3/saves`, secundários em `run3/sdk/game/saves`, tokens/backups com `RENPY_PATH_TO_SAVES=run3/secondary`. Nenhum Docker e nenhum save real usado. Este é um ensaio de integração da HUD, não um playthrough adicional da história de Terra.

Após arquivar as evidências e conferir zero processos da tarefa e zero reparse points, a política da ferramenta rejeitou a exclusão da pasta exata `X:\dev-tmp\requirements-whisper\celular-feedback-20261115\run3`. Nenhuma alternativa foi tentada. O coordenador deve limpar essa sobra descartável; tamanho e espaço por volume estão em `limpeza.json`. O worktree foi preservado conforme orientação anterior.
