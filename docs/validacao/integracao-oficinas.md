# Validação das oficinas e objetos

QA em 09/11/2026 no worktree `integra-mundo-original`, com SDK Ren'Py `8.5.3.26051504`. Esta rodada verifica o código da integração, posterior ao baseline original registrado em `integracao-baseline.md`.

## Acompanhamento

- [completed] Rodar lint e as quatro suítes individuais, registrando os resultados.
- [completed] Diagnosticar falhas e corrigir somente o harness autorizado das oficinas e objetos.
- [completed] Reexecutar os casos corrigidos e as suítes afetadas.
- [completed] Revisar independentemente a lógica das oficinas e registrar achados P1/P2.
- [in_progress] Consolidar resultados e transferir ao coordenador a limpeza dos temporários próprios, bloqueada pela política de execução.

TodoWrite não está disponível nesta sessão; a lista mantém uma etapa em andamento. Saves e saídas desta rodada usam nomes `worker-*` em `X:/dev-tmp/Requirements-Whisper/integracao-original/qa`.

## Ambiente de teste

Cada suíte executa em processo próprio iniciado com `Start-Process -WindowStyle Hidden`, `SDL_AUDIODRIVER=dummy`, `RENPY_RENDERER=angle2`, `SDL_VIDEO_WINDOW_POS=-32000,-32000`, sem `SDL_VIDEODRIVER` e sem `--enable-all`. O critério de sucesso é `Status: PASSED` no stdout, além da leitura do resumo e stderr. O código de saída de `Start-Process` pode não estar disponível e não substitui o resumo do runner.

O SDK também grava em `game/saves`, mesmo com `--savedir`: `renpy/savelocation.py`, função `init()`, adiciona as duas localizações. Uma primeira execução Farol foi abortada por `WinError 32` ao gravar `game/saves/persistent` enquanto havia outras execuções no mesmo checkout. Não chegou a fornecer resultado da suíte. A partir desse diagnóstico, os agentes combinaram execução serial do SDK neste checkout.

## Diagnóstico e ajustes do harness

O primeiro `oficina_saude.tela_retorno_e_save` falhou depois de carregar. O teste mudava o estado por comandos do runner enquanto o roteiro permanecia na primeira fala da abertura; ao carregar, o motor reconstruía esse checkpoint anterior. Os outros seis casos Saúde passaram.

O harness passou a saltar para um label de teste que prepara o ensaio pelo roteiro e entra em uma nova fala antes de salvar. Todas as asserções de restauração e de retorno à interface foram preservadas. A suíte Saúde então passou: sete casos e 27 asserções, em 2,680 s. Nenhum arquivo produtivo foi alterado por esse ajuste.

O coordenador corrigiu separadamente um erro real de interpolação das chaves do registro na tela Farol. As execuções Farol registradas como finais precisam incluir essa correção.

O runner avalia a expressão de `assert eval` duas vezes em `renpy/test/testast.py`, `Assert.execute()`. Por isso, chamadas que alteram estado não podem ficar nessa expressão: a primeira abertura de uma confirmação retorna verdadeiro e a segunda já a encontra aberta. Isso causou três falhas da rodada inicial Trocado e também duplicaria eventos de auditoria no Farol. Os testes agora executam essas ações uma vez em `$ rw_acao_resultado = ...` e verificam o resultado guardado. As condições originais foram mantidas, inclusive recusa de operações inválidas e contagem dos eventos.

Na rodada inicial Trocado, três casos passaram e seis falharam. Além das mutações nas asserções, havia dois saves sem checkpoint do roteiro e um timeout de retorno do organizador. Helpers de teste agora estabelecem a confirmação, o checkpoint do layout e uma fala explícita de retorno do organizador. Após esses ajustes, oito casos e 43 asserções passaram; o timeout do organizador permaneceu.

A primeira rodada Farol após a correção da tela passou em nove casos e em todas as 48 asserções executadas, incluindo restauração de motivo e nota interna; terminou com timeout no retorno da interface. A troca da espera de `advance until` para `pause until` não resolveu o problema. O diagnóstico posterior encontrou um defeito produtivo comum aos dois timeouts: a ação Ren'Py `Function` encerra `call screen` quando a função devolve valor diferente de `None`. `co_farol_operar` e `st_interface_colocar` devolvem `True`; clicar em reabrir ou mover já fechava a oficina. Isso foi comunicado ao coordenador, responsável pelo ajuste das telas. As asserções de retorno não foram removidas.

## Revisão independente de correção

- **P1 confirmado — ações fechavam a bancada:** primeiro clique em uma ação que retorna bool/string encerrava `call screen`. A correção pertence ao coordenador e usa o wrapper `ui_manter_tela` para descartar o retorno do comando sem mudar sua lógica. O teste Trocado reproduziu o defeito e passou depois da correção; os testes agora também exigem que a tela permaneça aberta após mover/reabrir/beber. A Saúde ganhou um caso em `call screen`, que seleciona e move um passo e só fecha por Esc.
- **P2 confirmado — interpolação Farol:** chaves do registro sem aspas produziam `NameError` ao renderizar a ficha. O coordenador corrigiu a interpolação antes das execuções finais.

A leitura independente de `logic/oficina_saude.rpy`, `logic/oficina_farol.rpy`, `logic/oficina_trocado.rpy` e `logic/objetos_uso.rpy` não encontrou outro problema P1/P2 concreto. Foram conferidos cópias do estado, IDs dos lançamentos, invalidação de evidência, validação antes da gravação, ausência de documento, elegibilidade RN-07, recusa de operações por perfil e preservação da solução na reabertura. Essa leitura não amplia a cobertura para além dos casos executados abaixo.

## Resultados finais

| Comando de suíte | Casos | Asserções | Duração | Resultado |
|---|---:|---:|---:|---|
| `test oficina_saude --report-detailed` | 8 | 32 | 3,510 s | PASSED |
| `test oficina_farol --report-detailed` | 10 | 50 | 3,928 s | PASSED |
| `test oficina_trocado --report-detailed` | 9 | 45 | 3,576 s | PASSED |
| `test objetos_uso --report-detailed` | 12 | 67 | 4,142 s | PASSED |

As quatro execuções finais totalizam 39 casos e 194 asserções, sem falha e com stderr vazio. Incluem restauração dos ensaios e layout, reabertura com texto literal, preservação da nota interna, permanência das bancadas após ações, devolução da caneta após save/load e rollback e ausência de recompensa por água/empréstimo. A rodada de objetos que encontrou o erro de parse intermediário na tela Saúde foi descartada; não chegou ao runner. A rodada final ocorreu após o término desse refino.

O lint final, executado em 09/11/2026 às 13:24:59 locais, retornou exit 0 sem erros ou avisos: 5.350 blocos de diálogo, 277 menus, 232 imagens e 69 telas. `git diff --check` retornou exit 0. A mensagem do Git sobre normalização futura LF/CRLF no plano do coordenador não representa erro de lint nem mudança de responsabilidade deste QA.

## Temporários e passagem de controle

Todos os processos deste QA encerraram; a consulta de processos do checkout não encontrou Python ativo ao liberar o SDK para as capturas do worker de notebook. Nenhum Docker foi necessário e o SDK preexistente foi preservado.

Os stdout/stderr e saves temporários desta rodada têm prefixo `worker-` diretamente em `X:/dev-tmp/Requirements-Whisper/integracao-original/qa`: `worker-lint-saves`, `worker-oficina_saude-*`, `worker-oficina_farol-*`, `worker-oficina_trocado-*` e `worker-objetos_uso-*`. Foram preservados para o coordenador conferir os resultados e limpar junto com a integração. A remoção de diretórios pelo worker já foi bloqueada por política nesta sessão, conforme o relatório do baseline; a responsabilidade pela limpeza foi transferida ao coordenador. Outros arquivos de QA pertencem aos demais agentes e não foram removidos.

Não foi criado commit por este worker; o coordenador integra os arquivos de testes e este relatório com a implementação.
