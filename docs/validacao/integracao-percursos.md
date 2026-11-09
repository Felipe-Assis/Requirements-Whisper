# Percursos completos da integração

Verificação em 09/11/2026 no worktree `integra-mundo-original`. Esta rodada executa o conjunto global habilitado, depois das verificações individuais do baseline, notebook, quarto, oficinas e objetos.

## Acompanhamento

- [completed] Aguardar liberação do SDK e iniciar a preparação com fonte estável.
- [completed] Acompanhar o global e diagnosticar falhas sem enfraquecer asserções.
- [completed] Corrigir somente harness antigo incompatível com a coleta clicável e reexecutar os casos afetados.
- [completed] Reexecutar juntos os cinco saves afetados após avançar checkpoints reais e testar save/load chegando à bancada pelo roteiro completo.
- [completed] Registrar resultado completo e revisão independente final.
- [completed] Reexecutar cobertura dirigida dos novos interiores, figurinos e fundo noturno incorporados após a compilação do global.
- [completed] Carregar cópia serializada original e verificar defaults novos e continuidade, registrando o limite de ausência de save antigo após as oficinas.
- [completed] Liberar SDK e transferir os temporários próprios ao coordenador para limpeza.

TodoWrite permanece indisponível; esta lista mantém uma única etapa em andamento. O teste usa o SDK local existente, `RENPY_RENDERER=angle2`, áudio dummy, janela fora da área visível e `Start-Process -WindowStyle Hidden`. Não usa `--enable-all`, não envia ao backend e não encerra a partida aberta do autor.

O SDK grava também em `game/saves`, além do `--savedir`. A execução global usa exclusividade do SDK neste checkout para não disputar o arquivo `persistent`. Saves e stdout/stderr desta rodada ficam em `X:/dev-tmp/Requirements-Whisper/integracao-original/qa/percurso-global-*`.

## Adaptação do harness de perfil

Antes do global, a suíte `interface` original foi executada sem mudar suas asserções. Os dois casos `nome_vazio_vira_alex` e `nome_sem_tags` falharam por timeout de cinco segundos em `advance until screen "input"`. O stack trace mostrou `call screen quarto_objetos(alvo)` aguardando a coleta do notebook; os demais quatro casos passaram. Resultado original: quatro casos passaram, dois falharam, 14,172 s.

Os dois casos passaram a clicar nos objetos reais da abertura, primeiro `quarto_obj_notebook`, depois `quarto_obj_celular`, esperando a mudança do alvo entre eles. A verificação de nome vazio, gênero e sanitização ficou intacta. Não foi adicionado bypass ao jogo nem ligada a automação global nesses testes.

A reexecução de `test interface --report-detailed` passou: seis casos e 17 asserções, 4,818 s. Esses cliques são passos curtos do harness dentro dos dois casos; o DSL de testes deste SDK não oferece uma chamada de bloco de passos para compartilhá-los.

## Isolamento da preferência de acessibilidade

A primeira tentativa global encontrou timeout no teste gráfico `intermissoes.mapa_deslocamento_e_transicao`, ao clicar no pin do Bandejão. O perfil estava com `persistent.texto_maior=True`, confirmado pela leitura dos opcodes do arquivo persistente de teste; nesse modo o próprio mapa escolhe a lista acessível. O caso Trocado que verificava texto maior ligava essa preferência e não a restaurava ao terminar uma execução anterior.

O harness Trocado passou a guardar/restaurar essa preferência por caso. O teste de deslocamento gráfico agora escolhe explicitamente texto normal e mapa gráfico, verifica essa condição e preserva todas as asserções de trajeto, tempo e transições. A suíte de intermissões guarda/restaura texto maior e transições entre seus casos. Nenhuma regra produtiva ou escolha de acessibilidade do jogo foi modificada.

A tentativa global parcial foi encerrada pelo PID próprio, antes dos percursos completos, para evitar repetir esses percursos sobre um harness já conhecido como inválido. Ela não é contada como uma execução global completa. A reexecução isolada correta é `test intermissoes::mapa_deslocamento_e_transicao`: PASSED, um caso e 11 asserções, 5,217 s incluindo hooks. O seletor de caso neste SDK usa `::`; uma tentativa anterior com ponto foi rejeitada antes do runner e não foi contada como teste.

O global foi então reiniciado do início, com timeout de 1.200 s e stdout/stderr em `qa/percurso-global-final.*.txt`.

## Checkpoint de fala do teste antigo

O global reiniciado encontrou um timeout em `mecanicas.destaque_de_quem_fala`, após carregar o save da fala auxiliar: o stack trace mostrava a primeira fala da abertura, enquanto o teste esperava `developer_test`. O harness esperava apenas `get_say_image_tag()`, que pode mudar antes de a fala auxiliar ter sido apresentada e criado seu checkpoint. A correção mantém as verificações de personagem, sprites, foco e rollback, acrescentando a espera pelo texto real da fala antes de salvar e após carregar. Será validada isoladamente após o global; não é considerada resolvida apenas pela edição.

O global continuou até o fim para cobrir todos os percursos; os saves afetados serão repetidos juntos em outro processo. Não se apresenta essa rodada global como verde enquanto houver uma falha no resumo.

## Resultado da execução global completa

O global sem `--enable-all` terminou em **FAILED**, em 767,146 s: 122 casos passaram, cinco falharam e 37 foram pulados nas duas suítes de inspeção desabilitadas. Os 205 hooks passaram. Das 642 asserções, 640 passaram e duas falharam; as outras três falhas de casos foram timeout/erro ao acessar o estado restaurado. Esse resultado não é apresentado como um global verde.

Os cinco casos afetados foram `mecanicas.destaque_de_quem_fala`, `oficina_farol.salva_motivo_nota_e_retorna`, `oficina_saude.tela_retorno_e_save`, `oficina_trocado.save_durante_confirmacao_retoma_mesmo_id` e `oficina_trocado.layout_preserva_resultado_e_save`. Todos os cinco voltaram ao checkpoint da primeira fala da abertura após carregar. As execuções individuais anteriores haviam passado; a composição da suíte expôs a fragilidade.

O ajuste refinado acrescenta uma fala anterior à âncora nos helpers desses saves e avança pela interação real antes de salvar. Para o Farol, a fala precede o `call screen`; os outros testes salvam na segunda fala do helper. A correspondência e os objetos já avançavam interações reais antes de salvar e passaram no global. A validação agrupada dos cinco casos ainda é necessária.

Passaram os três percursos normais (Saúde 67,618 s, startup 71,594 s, corporativo 74,423 s), os três pulando tempo livre (43,444 s, 50,713 s, 50,059 s), o ramo Saúde de virar a noite (56,819 s), o retorno de chat à cena (1,574 s) e o descanso com revisão. Também passaram os testes de abertura clicável, despacho das rotas, finais/registros, mapa gráfico e lista acessível, intermissões das três rotas e as demais mecânicas/oficinas.

O SDK foi liberado explicitamente ao worker de arte após o encerramento do PID próprio. Os novos hooks de interiores, figurinos e fundo noturno foram incorporados após a compilação desta execução e precisam de cobertura dirigida; não são considerados verificados pelo global acima.

## Fixture original para migração

Foi localizada a saída preservada `qa/baseline-global-saves/auto-10-LT1.save`, criada no baseline `481a761`. `git diff d6b9403 481a761 -- game` não apresentou diferenças; o runtime corresponde ao original. O save tem nome Alex, ainda sem rota selecionada, dentro da abertura. Não foi encontrado nesse baseline um save de percurso real posterior aos novos encaixes de oficina; saves do doador campanha/evolução não representam o mesmo modelo e não serão usados como substitutos.

A fixture também foi preservada permanentemente em `docs/validacao/fixtures/d6b9403-abertura.save`, fora do pacote do jogo. Tem 167.295 bytes e SHA-256 `C23A1A8BE3AD7572158535CA1DE11B868C13B3A45DE2C98415CD48BB9CE869AF`. É cópia idêntica do perfil sintético de QA, criado pelo SDK `8.5.3.26051504`, Python `3.12.7`, sem backend ou dados do autor. A origem `qa/baseline-global-saves/auto-10-LT1.save` foi preservada sem modificações.

O pickle contém valores como nome Alex em suas raízes, mas o `FileLoad` real reconstrói o checkpoint da primeira fala BIP, com nome vazio, rota ainda não escolhida e itens ainda não recolhidos. O teste usa esse ponto efetivo, em vez de inventar um estado depois da abertura. Antes de carregar, ele preenche estados novos de QA para conferir que não vazam para o save original. A prova de continuidade segue depois pelo roteiro até a chegada na startup.

O caso opt-in `preservacao_integracao::save_original_defaults_e_continuidade` fica desabilitado no global comum porque exige copiar explicitamente a fixture para um slot do perfil de QA. Para repetir, usando `$sdk` e `$projeto` como nos comandos anteriores:

```powershell
$qa = 'X:/dev-tmp/Requirements-Whisper/integracao-original/qa/migracao-repeticao'
New-Item -ItemType Directory -Force $qa | Out-Null
Copy-Item "$projeto/docs/validacao/fixtures/d6b9403-abertura.save" `
    "$qa/rwqa-original_before-LT1.save"
& "$sdk/lib/py3-windows-x86_64/python.exe" "$sdk/renpy.py" $projeto `
    test 'preservacao_integracao::save_original_defaults_e_continuidade' `
    --savedir $qa --report-detailed
```

Usar o mesmo ambiente ANGLE e exclusividade do SDK descritos acima; para rodar em segundo plano, usar `Start-Process -WindowStyle Hidden`. O teste passa pelo carregamento e pelas verificações normais de confiança do Ren'Py. Não se alterou a assinatura nem se desabilitou a verificação do save. Em outra máquina, qualquer confirmação de confiança exigida pelo motor deve ser tratada normalmente, após conferir origem e hash.

## Save durante a experiência real

A primeira reexecução agrupada passou em 57 casos e falhou em dois, em 245,778 s. Quatro saves antigos corrigidos passaram; Farol esperava a tela sem avançar a nova fala preparatória e teve sua espera inicial corrigida. O segundo caso foi um defeito produtivo confirmado: o percurso começou por `Start()`, atravessou a abertura e a rota startup até `st_16_codificacao`, entrou na bancada por seu `call` normal, escolheu o patch e abriu a confirmação de AL-18 por cliques reais. Após salvar, cancelar e carregar, a bancada voltou, mas perdeu a confirmação pendente. O teste conserva a asserção que encontrou isso.

O coordenador corrigiu a retenção do estado nas ações produtivas: `ui_manter_tela` passou a chamar `renpy.retain_after_load()` após o comando. A tela Farol também retém dados ao abrir para cobrir o input livre antes de qualquer outro clique. Essa API conserva alterações ao carregar sem bloquear rollback. O harness não chama essa API para simular a correção. O teste Farol agora digita o motivo na própria tela, em vez de preparar o texto antes de abri-la.

A nova rodada agrupada incluiu correspondência, intermissões, Farol e objetos completos, os demais saves afetados e o percurso real até a bancada, num único processo. As marcações `only True` foram seleção temporária de QA, retirada ao final; os compilados foram regenerados por recompilação forçada, conforme o fechamento abaixo. Nenhuma asserção de persistência ou rollback foi removida.

## Fechamento das reexecuções

| Execução | Resultado observado |
|---|---|
| Grupo após retenção produtiva, mesmo processo | 70 casos passaram; um falhou apenas porque `type` do SDK não reconhece o keysym `{`; 388/388 asserções passaram; 257,558 s |
| Save real pela história startup | PASS, 41,256 s: abertura, despacho e cenas até `st_16_codificacao`, confirmação AL-18, save/cancel/load/confirmar, total e ID corretos, retorno ao mesmo roteiro |
| Farol com texto literal por evento `SDL_TEXTINPUT` | PASS: motivo com colchetes, tags literais e quebra de linha entrou pelo input, foi salvo/carregado e reabriu o chamado preservando solução/nota |
| Notebook no mesmo statement | PASS: leu pela UI, salvou sem avançar, limpou o conjunto, carregou e recuperou o ID lido; reabriu pela Mochila e confirmou mensagem/corpo; fechou na mesma fala |
| Migração serializada do original | PASS, 2,709 s: defaults novos vazios após contaminar o perfil de QA, ponto BIP preservado, coleta e continuação natural até a chegada startup |
| Três últimos casos juntos | PASSED, 3 casos, 22 asserções e 6 hooks; 7,833 s; stderr vazio |

O erro de digitação foi corrigido no harness, sem mudar o texto esperado nem o produto. O teste de notebook inicialmente esperava que a tela transitória aberta por `Show` reaparecesse automaticamente no load. O estado de leitura já havia sido restaurado; a expectativa foi corrigida para o comportamento normal do motor: voltar à âncora, reabrir pela interface e conferir a leitura. O helper prepara posse do notebook e botão da Mochila antes do checkpoint; a abertura após load usa cliques reais.

As cinco falhas históricas do global receberam cobertura dirigida após as correções. O global completo acima continua registrado como FAILED; não foi reclassificado nem repetido integralmente. As reexecuções agrupadas e os três últimos casos fecham a cobertura afetada sem ocultar o resultado anterior.

## Interiores, figurinos e revisão final

A rodada agrupada carregou os novos hooks e executou novamente todas as 28 intermissões das três rotas: diretas, puladas e aleatórias, sem erro. O worker responsável pela arte executou separadamente `interiores_integracao`: 30 casos e 105 asserções passaram, em 10,576 s, incluindo retorno dos três sublocais e contrato de horário/fundo noturno. As capturas de interiores/folhas/personagens, seis figurinos e oficinas normal/maior passaram e foram revisadas pelo coordenador. Não se atribui essa cobertura ao global que havia compilado antes desses hooks.

A revisão independente não encontrou P1/P2 restante concreto após as correções. Os problemas produtivos encontrados durante esta QA foram fechamento de `call screen` por retorno de `Function` e perda de alterações feitas na tela ao carregar; ambos passaram por reproduções e testes de regressão. Permanecem explícitos os limites: não há fixture antiga de uma partida real posterior aos novos encaixes das oficinas, e automação/capturas não substituem uma partida manual completa.

## Estado de entrega e limpeza

Todas as marcações temporárias `only True` foram retiradas; a migração voltou a `enabled False`, executável por seletor explícito depois de copiar a fixture. A remoção manual dos oito `.rpyc` foi bloqueada pela política antes de executar. Como não houve módulo temporário novo nem arquivo órfão, o coordenador aceitou a alternativa segura de recompilação forçada. `lint --compile` regenerou os compilados a partir das fontes sem seleção e passou em 09/11/2026 às 14:17:40: exit 0, nenhum erro ou aviso, 5.358 blocos, 277 menus, 242 imagens e 71 telas. `git diff --check` passou e o hash da fixture permaneceu inalterado.

Nenhum processo SDK deste QA ficou ativo. Os temporários `qa/percurso-global-*` e os saves de QA foram transferidos ao coordenador para conferência e limpeza ao integrar o worktree. A fixture permanente em `docs/validacao/fixtures/` deve ser preservada no commit; não pertence à limpeza de temporários. Não foram escritos saves do autor nem criados containers ou imagens Docker. Os commits e a integração local pertencem ao coordenador.
