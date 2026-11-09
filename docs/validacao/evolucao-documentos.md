# Documentos e planejamento nas três rotas

## Escopo e fontes

Trabalho feito no checkout `X:/dev-tmp/Requirements-Whisper/evolucao-mundo/worktree`, a partir de `d76f97b`. O fluxo e os dados das rotas Saúde, Trocado e Grupo Vértice continuam sendo os originais deste checkout.

Referências lidas: `DESIGN.md`, os estilos `nb_documento_*`, as oficinas existentes e `scripts/lab_development.rpy` do donor `X:/dev-tmp/requirements-whisper/campanha-completa/worktree` (somente leitura). O donor oferece a referência de instrumento utilizável: trabalho visível, estado atual e ação concreta. Não foi copiado seu sistema de campanha.

## Entrega

- Editor de requisito com pedido de origem, campo em papel claro, contador, roteiro e checklist na margem. A revisão mostra o documento e as marcas em áreas independentes com rolagem.
- Botão e Ctrl + Enter entregam o campo. Enter sozinho é absorvido e não permite saltar os dois campos por repetição. Texto digitado continua escapado na fronteira de armazenamento; espaços vazios não habilitam confirmação.
- Plano da próxima entrega em duas colunas, candidato e selecionado, com vagas numeradas, capacidade e revisão de cobertura no próprio instrumento. Usa o mesmo label nas três rotas; mantém a primeira cobertura, a possibilidade de revisar e o retorno numérico usado pelas cenas.
- Matriz em papel claro com colunas requisito, critério e teste/cobertura. Cada linha tem vínculo legível e estado escrito. Alterar uma célula remove a conferência anterior daquela linha e as mensagens antigas. A regra pedagógica da lacuna e o registro da primeira decisão são mantidos.
- Inspeção de ambiguidade na mesma folha clara, com termos selecionados indicados por colchetes e avisos em tinta escura. A ação e a correção pedagógica continuam iguais.
- Teclado na matriz: cima/baixo segue requisito, teste e próxima linha; esquerda/direita troca o valor; Enter abre a lista; Alt + cima/baixo rola as referências. As listas de opções têm rolagem própria.

## Arquivos

`game/scripts/mechanics/documento_styles.rpy` concentra os estilos derivados de `nb_*`. `learning_activities.rpy` contém o editor, revisão e backlog. `rastreabilidade.rpy` contém a matriz; `ambiguidade.rpy`, a inspeção. Não houve mudança nos conteúdos de pedidos ou critérios de aprendizagem das cenas.

`game/tests/atividades.rpy` e os casos de escrita/plano de `inspecao.rpy` acompanham a nova interação. `autopiloto.rpy` reconhece o quadro e mantém os roteiros de cobertura 0/1/2 e revisão. `game/tests/documentos.rpy` acrescenta persistência e capturas das três rotas. O caso de acessibilidade em `interface.rpy` ganhou um menu narrativo longo próprio para continuar verificando `choice_scroll` e teclado, sem depender do planejamento, que agora tem tela própria.

## Checklist

- [x] Diagnosticar regressões e ler referências.
- [x] Implementar os instrumentos e preservar contratos das cenas.
- [x] Preparar suites de interação, save/load, rollback e fonte maior.
- [x] Conferir sintaxe Python dos helpers e `git diff --check` dos arquivos deste escopo.
- [x] Executar lint e suites no motor, em rodada coordenada pelo agente principal.
- [x] Inspecionar as capturas reais normal/fonte maior e corrigir falhas observadas.

## Verificações e limites

Os blocos Python de `learning_activities.rpy` e `rastreabilidade.rpy` passaram na análise sintática local; os diffs deste escopo passaram em `git diff --check`. Isso não comprova renderização Ren'Py.

Rodada solicitada ao agente principal: `atividades`, `documentos` e `mecanicas`; capturas de `inspecao` para escrita/plano e `documentos_inspecao` para matriz, seletor e backlog nas três rotas, com fonte normal e maior. Saídas devem ir para `X:/dev-tmp/Requirements-Whisper/evolucao-mundo/qa-docs/`.

Casos adicionais preparados: Enter repetido não entrega campo; save/load preserva texto ainda em edição e checklist; backlog preserva seleção por save/load e aceita rollback da conferência; matriz preserva vínculo por save/load e invalida mensagem após edição. Escaping e marcas de saves antigos continuam cobertos por `atividades`.

O SDK foi usado somente após reserva exclusiva concedida pelo agente principal. Nenhuma promessa de aprovação semântica do requisito ou de execução real de teste foi adicionada.

## Diagnóstico durante a rodada coordenada

O agente principal cedeu uso exclusivo do SDK para a rodada. O primeiro lint com `--compile` passou sem erro ou aviso. As primeiras execuções acharam dois problemas de interface, corrigidos antes da repetição: o input recebia o evento antes do atalho de teclado (o handler foi movido para depois do frame), e o terceiro candidato exigia rolagem (cartões compactados e testes passaram a rolar a lista).

Também foi identificado um detalhe do simulador do SDK: `keysym "ctrl_K_RETURN"` posta o KEYUP do Enter com Ctrl ainda marcado; um clique posterior funciona como Ctrl + clique até outro evento liberar o modificador. Os testes gerais usam o botão de avançar, e o caso dedicado ao atalho envia a liberação de Ctrl, como aconteceria no teclado real. Nenhum comportamento do produto foi alterado para contornar esse detalhe do harness.

O teste de save/load encontrou perda real do texto ainda em edição e retorno ao checkpoint anterior da matriz. O editor passou a usar uma variável revertível do store; os instrumentos passaram a usar `renpy.retain_after_load()` no evento de abertura, seguindo o padrão existente das oficinas. A repetição confirmou restauração do texto, do checklist e dos vínculos, mantendo rollback funcional no backlog.

| Rodada após correções | Resultado |
| --- | --- |
| `atividades` | PASSED: 5 casos, 26 asserções, 6 hooks; 8,797 s |
| `documentos` | PASSED: 4 casos, 21 asserções, 9 hooks; 11,083 s |
| `mecanicas` | PASSED: 10 casos, 62 asserções, 21 hooks; 19,329 s |
| `inspecao::escrita`, captura final | PASSED: 2 casos (normal/maior), 5 hooks; 8,470 s; 14 capturas |
| `inspecao::planejamento`, captura final | PASSED: 2 casos (normal/maior), 5 hooks; 4,230 s; 6 capturas |
| `documentos_inspecao`, captura final | PASSED: 12 casos, 25 hooks; 29,612 s; 30 capturas nas três rotas |
| `interface::texto_maior_em_falas_e_escolhas` | PASSED: 1 caso, 3 asserções, 3 hooks; 5,314 s |
| Lint final com `--compile` | Exit 0, sem erros ou avisos; 5.385 blocos, 276 menus, 264 imagens e 77 telas no checkout integrado |

O teste de inspeção do plano em fonte maior também revelou que Page Down era consumido pela coluna selecionada mesmo vazia. O quadro agora tem Alt + cima/baixo para candidatos e Page Up/Down para selecionados, com orientação no rodapé. O limite da rolagem é lido no momento da ação, depois que os cartões foram medidos. A repetição normal/maior passou.

Foram produzidos 50 PNGs finais em `X:/dev-tmp/Requirements-Whisper/evolucao-mundo/qa-docs/capturas/1920/`. Todos foram conferidos por dimensão: exatamente 1920 × 1080. A revisão visual incluiu editor com texto longo, revisão com checklist, quadro vazio/cheio/resultado e matriz aberta, seletor e cobertura conferida nas três rotas, com fonte normal e maior. Conteúdo longo fica nas áreas roláveis; as ações permanecem fora delas. Não foi reduzida a fonte para acomodar o conteúdo.

Referências úteis para a revisão: `escrita_campo2_longo_maior.png`, `escrita_revisao_longa_maior.png`, `plano_resultado_maior.png`, `matriz_corporativo_maior.png`, `matriz_escolha_corporativo_maior.png`, `matriz_conferida_startup_maior.png` e `backlog_conferido_corporativo_maior.png`.

Ambiente da captura: SDK Ren'Py 8.5.3 existente, `Start-Process -WindowStyle Hidden`, áudio dummy, `RENPY_RENDERER=angle2`, `RENPY_HIGHDPI=1` e janela em `-32000,-32000`. A escala de DPI do Windows era 150%; sem `RENPY_HIGHDPI=1`, uma janela lógica 1920 × 1080 produz PNG 2880 × 1620. Os testes usam savedirs próprios em X:, sem rede ou Docker. O uso exclusivo do SDK foi devolvido ao agente principal após encerrar os processos.

O piloto completo e a regressão global do checkout integrado ficam sob coordenação do agente principal. Este relatório não os apresenta como executados nesta rodada. Os arquivos de QA no X: são temporários para a revisão e podem ser removidos pelo coordenador ao encerrar a entrega, depois de preservar as evidências que ele escolher integrar.
