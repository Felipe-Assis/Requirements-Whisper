# Baseline da integração do mundo original

Verificação iniciada em 09/11/2026, no commit `481a761`, antes de incorporar alterações da integração. O jogo original do autor não foi modificado nem encerrado.

## Acompanhamento

- [completed] Criar checkout detached do commit e conferir as instruções e os testes existentes.
- [completed] Rodar lint e confirmar execução isolada do motor.
- [completed] Rodar suítes originais e registrar abertura, rotas, mochila, notebook, mapa, chat e finais.
- [completed] Conferir explicitamente os caminhos Saúde de descanso e de virar a noite.
- [in_progress] Registrar resultados completos e remover checkout, saves e saídas temporárias próprios.

TodoWrite não está disponível entre as ferramentas desta sessão. Esta lista mantém uma única etapa em andamento.

## Ambiente e isolamento

- Checkout de teste: `X:/dev-tmp/Requirements-Whisper/integracao-original/baseline`, detached em `481a761`.
- SDK existente reutilizado: `C:/Users/Felipe/.cache/requirements-whisper-tools/renpy-8.5.3-sdk`.
- Versões efetivamente informadas pelo runner: Ren'Py `8.5.3.26051504`, Python `3.12.7`, jogo `1.1`, Windows 11.
- Saves, logs de execução e relatórios isolados em `X:/dev-tmp/Requirements-Whisper/integracao-original/qa`.
- Nenhum container ou imagem Docker foi necessário. Os testes usam o SDK local existente.
- Nenhum envio ao backend foi feito. O chat de interface usa `st_mentora`, offline; o autopiloto só envia quando `chat_is_offline` confirma o contato.

O `AGENTS.md` original descreve uma versão anterior sem suítes e com 728 falas. O checkout atual contém suítes reais em `game/tests/` e 5.297 blocos de diálogo. A execução abaixo registra a base atual, sem tomar os números antigos como critério.

## Comando de referência

O motor não progrediu usando `SDL_VIDEODRIVER=dummy`, mesmo com renderização por software forçada por `--safe-mode`. Essa tentativa parou na inicialização do renderizador; não é falha de uma asserção do jogo. Os dois processos próprios foram encerrados pelos respectivos PIDs, sem procurar ou fechar outras janelas.

Funcionou usar SDL nativo com ANGLE, áudio dummy e janela fora da área de trabalho. `Start-Process` deve usar `-WindowStyle Hidden`. Não combinar seleção de uma suíte com `--enable-all`: o help do SDK informa que esse parâmetro altera a seleção. `inspecao` fica desabilitada por padrão e produz capturas para revisão visual separada.

```powershell
$sdk = 'C:/Users/Felipe/.cache/requirements-whisper-tools/renpy-8.5.3-sdk'
$projeto = 'X:/dev-tmp/Requirements-Whisper/integracao-original/baseline'
$qa = 'X:/dev-tmp/Requirements-Whisper/integracao-original/qa'
Remove-Item Env:SDL_VIDEODRIVER -ErrorAction SilentlyContinue
$env:SDL_AUDIODRIVER = 'dummy'
$env:RENPY_RENDERER = 'angle2'
$env:SDL_VIDEO_WINDOW_POS = '-32000,-32000'
Start-Process -FilePath "$sdk/lib/py3-windows-x86_64/python.exe" `
    -ArgumentList "$sdk/renpy.py", $projeto, 'test', 'notebook', `
        '--savedir', "$qa/notebook-saves", '--report-detailed' `
    -WindowStyle Hidden -PassThru `
    -RedirectStandardOutput "$qa/notebook.stdout.txt" `
    -RedirectStandardError "$qa/notebook.stderr.txt"
```

Os caminhos acima não contêm espaços; para usar outro caminho, manter as aspas no vetor de argumentos enviado ao processo. Para todas as suítes habilitadas, retirar apenas `'notebook'`. Para lint:

```powershell
& "$sdk/lib/py3-windows-x86_64/python.exe" "$sdk/renpy.py" $projeto lint `
    --savedir "$qa/lint-saves"
```

## Resultados já concluídos

| Execução | Resultado observado |
|---|---|
| Lint original | Exit 0; nenhum erro ou aviso; 5.297 blocos, 275 menus, 232 imagens, 56 telas |
| `test notebook --report-detailed` | PASSED, 4 casos e 15 asserções; 9,185 s; contagem, abrir/fechar, mochila e teclado |
| `test --report-detailed` (todas as suítes originais habilitadas) | PASSED, 69 casos, 366 asserções e 122 hooks; 573,183 s; zero falhas |
| `test preservacao_integracao --report-detailed` (harness novo sobre runtime original) | PASSED, 1 caso, 14 asserções e 3 hooks; 45,937 s; zero falhas |
| Lint após adicionar o harness de descanso | Exit 0; nenhum erro ou aviso; contagens produtivas iguais às do lint original |

A suíte global original passou integralmente: `atividades`, `interface`, `intermissoes`, `mecanicas`, `notebook`, `ponta_a_ponta` e `rotas`, mais a suíte agregadora `global`. A suíte `inspecao` estava desabilitada e seus 27 casos foram pulados. Não foram detectadas falhas anteriores do jogo nas execuções realizadas.

| Percurso completo original | Duração | Resultado |
|---|---:|---|
| Saúde, tempo livre normal | 66,111 s | PASSED |
| Startup, tempo livre normal | 69,866 s | PASSED |
| Corporativo, tempo livre normal | 73,247 s | PASSED |
| Saúde, pulando tempo livre | 43,178 s | PASSED |
| Startup, pulando tempo livre | 49,721 s | PASSED |
| Corporativo, pulando tempo livre | 49,528 s | PASSED |
| Saúde, abordagem inovadora e virar a noite | 55,135 s | PASSED |
| Chat durante `st_03`, retornando à cozinha | 0,272 s | PASSED |

Os seis primeiros percursos verificaram chegada ao epílogo, ausência de cenas esperadas faltantes e de erros de runtime; os três percursos normais também conferiram coerência entre final exibido/calculado e ausência de imagens/áudios faltantes. Os percursos pulando tempo livre confirmaram os oito registros obrigatórios. O caminho de virar a noite confirmou a escolha e a ausência da chamada de `scene_18_2_codificacao_final`.

Passar lint ou automatizar interações não substitui revisão visual nem representa uma partida manual completa.

## Cobertura do percurso

| Parte preservada | Evidência procurada no runner |
|---|---|
| Abertura no quarto e perfil | `interface.nome_vazio_vira_alex`, `interface.nome_sem_tags` e início pelo `Start()` nos percursos completos |
| Escolha de Saúde, Trocado e Farol | `rotas.despacho_*` e `ponta_a_ponta.rota_completa`, com labels esperados até o epílogo |
| Mochila, notebook, retorno e teclado | `notebook.conta_e_fecha`, `abre_pela_mochila`, `mochila_pelo_teclado` |
| Mapa e retorno à casa | `intermissoes.mapa_deslocamento_e_transicao`, `mapa_como_lista`, `volta_para_casa` e oito intermissões por rota |
| Celular e chat sem rede | `interface.chat_offline_sem_rede` e `ponta_a_ponta.chat_pela_cena_continua_a_cena` |
| Finais e registros | Percursos completos nas três rotas, inclusive pulando tempo livre; final calculado coincide com o final exibido |
| Descanso e noite na Saúde | `ponta_a_ponta.saude_virar_a_noite` e teste adicional `preservacao_integracao.saude_descansa_e_revisa`; descanso visita `scene_18_2_codificacao_final` e recebe `mindfulness_dev` |

O teste adicional é um acréscimo ao conjunto original: não altera cenas, estado produtivo nem autopiloto. Foi copiado para o checkout detached apenas depois de a suíte global original terminar. Passou ao forçar a abordagem inovadora e escolher descanso: visitou `scene_18_2_codificacao_final`, fez revisão de função e validação, zerou os bugs e recebeu `selo_codigo_sem_bugs` e `mindfulness_dev`. Concluiu a Saúde com oito registros, final exibido/calculado coerente e nenhum erro de runtime, imagem ou áudio. A execução separada levou 44,694 s no caso, 45,937 s incluindo hooks/inicialização do runner.

## Limpeza e transferência ao coordenador

A cópia do harness foi retirada do baseline. Antes da remoção, `git status --porcelain` ficou vazio, `git merge-base --is-ancestor HEAD integra-mundo-original` retornou 0 e a consulta de processos não encontrou Python usando o baseline. Não restou processo próprio de teste ativo.

A política de execução bloqueou o comando de limpeza com `blocked by policy`, antes de executar qualquer parte dele. A limpeza ficou em andamento e foi transferida ao coordenador, conforme a regra do projeto para workers que não conseguem apagar pastas. Caminho do checkout: `X:/dev-tmp/Requirements-Whisper/integracao-original/baseline`; remover pelo Git e depois executar `git worktree prune`.

Em `X:/dev-tmp/Requirements-Whisper/integracao-original/qa`, os temporários deste QA são apenas:

- Diretórios `baseline-lint-saves`, `baseline-notebook-saves`, `baseline-notebook-safe-saves`, `baseline-notebook-native-saves`, `baseline-global-saves` e `baseline-preservacao-saves`.
- Arquivos `global.stdout.txt`, `global.stderr.txt`, `notebook-native.stdout.txt`, `notebook-native.stderr.txt`, `preservacao.stdout.txt` e `preservacao.stderr.txt`.

Os resultados úteis já estão neste relatório. Outros arquivos e diretórios de `qa`, como os testes do quarto do coordenador, pertencem a outras execuções e devem ser preservados. O SDK é preexistente e permanece instalado.
