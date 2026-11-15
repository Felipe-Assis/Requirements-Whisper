# Feedback de celular e amizade

15/11/2026. Trabalho sobre `72c0fab`, descendente da base solicitada `e4a608b`.
Implementação e testes no commit `6a408f7fd5a87bfe756e4f3a3a4db4e3db7bdfc2`.
Os hashes em `sources.json` são dos arquivos reais do trabalho, incluindo alterações ainda não commitadas na hora do teste; não representam o conteúdo histórico da base.

## O que mudou

O chat roteirizado guarda a mensagem do jogador no clique e a resposta pendente no estado do próprio contato. Um timer de 1 segundo entrega a resposta e, quando cabível, concede a amizade uma única vez. A pendência acompanha save/load e fechar/reabrir; outro contato não pode recebê-la. O estado não usa a fila, o token ou a thread HTTP. O timer usa `ui_manter_tela`, como as escolhas, para seu retorno não encerrar o `call screen`.

O histórico ganhou 90 px de altura, tanto na fonte normal quanto na maior. As opções usam altura máxima, em vez de reservar um bloco vazio inteiro para uma única resposta. Histórico e escolhas têm rolagem por teclado; foco, Enter e Esc preservam os controles existentes `nb_*`.

`mensagem_recebida_entrada(cid)` mostra o celular, o nome do remetente e um sinal breve **antes** do retrato/fala remota. Reaproveita `inventario_feedback` e o callback existente, sem segundo toque na mesma sequência. A animação respeita movimento/transições; som segue o mixer existente. Skip e rollback pulam o sinal e a pausa. O aviso dura até 0,7 s e pode ser avançado pelo jogador.

Foram inseridas **28 chamadas em 20 cenas**, discriminadas em [cobertura.json](cobertura.json), incluindo Saúde, Startup e Corporativo. Só linhas de entrada/som foram alteradas nas cenas, com `from` estável. `st_03_casa_sem1` pertence a Terra: o contrato de chamada foi enviado e aceito pelo coordenador e por Terra; este commit não altera esse arquivo. A conversa dinâmica `presenca_elenco_conversa` e mensagens sem `show <cid> portrait at retrato_remoto` conservam o callback anterior; não se afirma migração visual completa dessas entradas. Não foram modificados sprites, âncoras/JSON de emotes, `intermissao.rpy`, catálogo ou ledger global.

## Causa da duplicação da amizade

Reprodução: amizade inicial 1 → ganhar 1 → total 2 → rollback para antes do ganho → amizade volta a 1 → avançar novamente → amizade 2. A fila visual é `NoRollback`: antes da correção, o primeiro aviso permanecia e a reexecução acrescentava outro. A captura abaixo reproduz os dois cartões “+1 Tainá, Total 2” com **amizade real 2**, não 3. O teste também confirma um único registro de `hud_ouvinte_amizade` em `AMIZADE_EVENTOS`.

| Antes | Depois |
| --- | --- |
| ![Dois avisos com total 2](capturas/antes_amizade_rollback_reexecucao.jpg) | ![Um aviso com total 2](capturas/depois_amizade_rollback_reexecucao.jpg) |

O callback de interação limpa a fila abandonada ao entrar em rollback. Não foi acrescentado limite aos ganhos, nem alterado `add_friendship_point`. Dois ganhos consecutivos legítimos continuam somando 2 e exibindo totais distintos 1 e 2, como mostra [esta captura](capturas/depois_amizade_dois_ganhos.jpg). O teste falhou com o HUD original restaurado de `72c0fab` somente no snapshot, e passou com a correção; ver `baseline-hud-sha.json` e `motor/baseline-rollback.txt`.

## Verificação

Python: **67 testes passaram**, com transporte HTTP simulado, sem envio real. Comando: `python -B -m unittest tools.test_chat_roteiro tools.test_chat_contextual tools.test_mensagens_recebidas tools.test_audio_sfx_runtime tools.test_audio_transition_runtime`; saída em `motor/python.txt`.

SDK **8.5.3.26051504**, renderer ANGLE, áudio dummy, área virtual 1920×1080. O Windows produziu capturas físicas 2880×1620; os JPEGs mantêm essas dimensões, sem corte ou redimensionamento. [capturas.json](capturas.json) registra origem, conversão e hashes. Foram inspecionadas as capturas de espera, resposta com fonte maior, entrada remota estática/com movimento e amizade antes/depois.

| Suíte | Casos distintos aprovados |
| --- | ---: |
| celular_feedback | 7 |
| chat_roteiro | 10 |
| chat_contextual | 7 |
| chat_presenca | 6 |
| dispositivos | 10 |
| dispositivos_emote | 3 |
| dispositivos_mute_emotes | 2 |
| hud_faixa | 8 |
| hud_faixa_colisoes | 11 |
| Total nas rodadas | **64** |

As rodadas iniciais não foram ocultadas: `motor/celular_feedback.txt` contém um timeout intermitente ao salvar logo na abertura da fala. O teste agora espera 0,3 s para o checkpoint da fala ficar pronto; a repetição completa passou 7/7 (`celular_feedback-recheck.txt`). A rodada ampla de `hud_faixa` passou 5/8: o teste do interior parava na fachada que pede Continuar, e dois casos de conquista usavam um clique que podia apenas terminar a transição. Os testes passaram a avançar até a fala esperada, mantendo as mesmas asserções; os três casos afetados passaram nas repetições específicas. Não se apresenta a primeira rodada ampla como integralmente aprovada.

Os casos novos cobrem: mensagem do jogador antes da resposta; espera observável após 0,3 s; resposta posterior; ausência de espera HTTP; save/load com resposta pendente; fechar/reabrir e trocar de contato; recompensa única; rollback de histórico/nó/amizade; dois ganhos legítimos; entrada anterior ao retrato; ausência de segundo toque após carregar; preferências e fonte maior. O teclado foi exercitado nas três rotas, nas duas fontes, pela suíte `chat_roteiro`.

Lint SDK: **exit 0**, sem erros/avisos, em `motor/lint.txt`. `git diff --check` passou. O auditor estático premium no escopo `game` não encontrou problemas (`premium-audit.json`), mas não entende screens Ren'Py e não substitui o SDK. O contrato visual usado foi `DESIGN.md`, com estilos `nb_*`, `chat_styles.rpy` e a HUD existente.

## Isolamento e reprodução

Somente o snapshot `X:/dev-tmp/requirements-whisper/celular-feedback-20261115/run1/sdk` foi executado no SDK. **396 arquivos-fonte** foram conferidos byte a byte entre trabalho e snapshot. Assets foram lidos do checkout pelo searchpath, sem cópia, hardlink ou alteração. Saves primários: `run1/saves`; secundários locais: `run1/sdk/game/saves`; `RENPY_PATH_TO_SAVES`, tokens e backups: `run1/secondary`. Nenhum SDK foi lançado no checkout canônico ou neste worktree. Docker não foi usado.

`setup.py.txt`, `run-tests.py.txt` e `archive.py.txt` preservam os comandos de preparação, testes e arquivamento. O runner registra o processo e encerra somente seu próprio filho em caso de interrupção; as evidências são arquivadas antes da limpeza da pasta exclusiva. Os testes podem ser repetidos por suíte; os registros JSON contêm comandos e exits reais.

Limites: não houve escuta humana (driver dummy); o transporte HTTP real e a integração final das frentes de Terra/emotes/arte não foram testados aqui. A chamada em st03 e o playtest após integração pertencem ao coordenador. Em conflitos nos testes de dispositivos, preservar a curadoria do outro worker e acrescentar apenas as esperas por `chat_roteiro_pendente`.

Limpeza: a política da ferramenta bloqueou a exclusão de `X:\dev-tmp\requirements-whisper\celular-feedback-20261115\run1` antes de executar o comando. Não houve tentativa por ferramenta alternativa. O snapshot descartável permanece para remoção pelo coordenador após a revisão das evidências arquivadas. `limpeza.json` registra tamanho, espaço por volume e conferência de ausência de processos da tarefa. O worktree e a branch ficam preservados até o coordenador integrar o commit; o despacho proíbe o worker de fazer merge em main.
