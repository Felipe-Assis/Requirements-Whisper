# Revisão final do catálogo Luna

15/11/2026 · Sol · task_b5efa0dce589

**SPEC: NÃO APROVADA. QUALIDADE: NÃO APROVADA.** As quatro lacunas de conteúdo foram atendidas, mas restam três ajustes concretos abaixo. Não há pedido de nova campanha, novo SDK ou captura de cada variante.

Alvo exclusivo: **`7337a4472a910523bcaefb1491d3d71066adf703`**, com main `a7eb42d` incorporada. Nenhuma edição no checkout da Luna, produto, HTML, teste, índice ou asset. O trabalho paralelo do gerador de metadados `659` não faz parte deste parecer.

## Important

### I1 — dois links de fonte apontam para arquivos inexistentes

`docs/catalogo/interacoes-data.js:31` e `:33`:

- Card `joice-prévia`, link **Tela**: `../../game/scripts/mechanics/joice_prévia.rpy`. O arquivo real é `joice_previa.rpy`, sem acento.
- Card `resumo-rota-final`, link **Screen do epílogo**: `../../game/story/epilogue/scene_epílogo_conquistas_final.rpy`. O arquivo real é `scene_epilogo_conquistas_final.rpy`, sem acento.

Reprodução: as referências não existem na árvore Git do alvo e GET dos dois caminhos no servidor imutável retornou **404**. Corrigir somente os caminhos; os rótulos em português podem conservar os acentos. Os demais caminhos de imagens e links de arquivo dos cards existem.

### I2 — o botão Fechar da galeria fica branco sobre branco

`docs/catalogo/interacoes.css:56`, em conjunto com a criação do botão em `interacoes.js:18`.

Abrir uma captura por Enter em 390×844 mostra um retângulo branco sem rótulo visível. O DOM contém `Fechar ×` e `aria-label="Fechar captura"`, mas os estilos computados são **texto `rgb(255,255,255)` e fundo `rgb(255,255,255)`**, contraste 1:1. Evidência: `X:/dev-tmp/Requirements-Whisper/sol-luna-final-review-20261115a/mobile-galeria-390.jpg`.

Escape funciona e devolve o foco à miniatura. Isso não substitui o rótulo visual do controle de fechamento por mouse/toque. Definir cores contrastantes para o botão da galeria, preservando o foco visível, resolve o caso sem redesenhar a página.

### I3 — completar as delegações com destinos realmente publicados

`interacoes-data.js:15`, `:17`, `:31` e `:32`:

- **Rastreabilidade:** o link nomeado existe, mas aponta a `integral.html#mechanic-rastreabilidade`. Essa âncora não existe no HTML publicado. O destino real é **`integral.html#rastreabilidade`**; o DOM contém a seção com o título esperado. A espera pelo seletor antigo expirou, com a página carregada e sem erro de console.
- **Organizador GranaGo:** há uma imagem real acrescentada à oficina Startup, mas a legenda apenas diz “ver Atlas”; os links continuam sendo fonte, página de oficinas e teste. Falta o vínculo nomeado ao guia efetivo do organizador solicitado para a delegação.
- **Joice:** o card novo tem tela, origem e imagem; não tem o vínculo nomeado à seção explicativa do Atlas. O destino publicado existente é **`integral.html#joice-previa`**. Isso também permite ler a distinção entre mostrar, guardar a revisão vista e aprovar tecnicamente.
- **Entregas:** o card Planejamento continua com dois prints de planejamento e links apenas para `.rpy`; não contém vínculo nomeado ao fluxo/prova de entrega demonstrada. O painel técnico não deve ser inferido do print do plano. Reutilizar `capturas-interacoes-entregas/entrega_antes.jpg`, `entrega_incorporada.jpg` e seu manifesto/guia revisado, ou apontar para outra seção publicada com esse conteúdo e aceite da coordenação. Não é necessário executar nova captura.

Correção ao meu parecer anterior: derivei algumas âncoras e a presença de capturas no Atlas de `integral.js`/`integral-data.js`. **O `integral.html` publicado não carrega esses arquivos**; usa HTML estático com `localidades*.js` e `timeline*.js`. No alvo, não há `#mechanic-retomada`, `#produtos` nem as imagens `entrega_*` ou `granago-organizador` nesse HTML. Portanto, não repetir as âncoras antigas propostas por mim. Usar destinos existentes, ou provas já publicadas nos cards. Não se pede uma duplicação de toda UI do Atlas.

## Quatro lacunas originais: resultado da conferência

| Lacuna | Resultado |
|---|---|
| Prova manual | **Atendida.** Texto atual exige seleção, prévia e confirmação; orientação não escolhe nem avança. As 14 imagens corrigidas estão vinculadas. As anteriores estão identificadas como históricas anteriores a `6dac59d`. Não reabro o defeito do produto. |
| Tocador | **Atendida.** Entrada própria `player-música`, condição de recompensa após favor, faixas encontradas, controles, retorno, silêncio narrativo e volume descritos; print legítimo derivado do PNG existente. O acento no ID interno não é defeito: índice e card usam o mesmo ID. |
| Currículo | **Atendida.** `curriculo-portal` inclui o formulário real do gate de integração, com origem explícita, além de lista/comparação/confirmação/convite. |
| Resumo da rota | **Atendida.** Card e legenda declaram estado plantado por teste, sem representar campanha terminada. A imagem é do modal real e está separada da consulta de conquistas e do painel do projeto. |

As famílias comuns continuam agrupadas adequadamente. Coworking é projeção/consulta contextual; componentes da prévia, folhas comuns, variantes de rota com o mesmo layout e ramos de diálogo não requerem novos cards. A pendência de delegação está limitada a I3.

## Browser e conferências independentes

Foi aberto **um tab próprio** do Orca Browser, page ID `e8db9791-d225-469a-ac02-31294ba2ee8a`, em servidor local temporário. O servidor lia exclusivamente os objetos Git do commit alvo, sem checkout, cópia de assets ou SDK. URL utilizada: `http://127.0.0.1:53916/docs/catalogo/interacoes.html`. HTML, CSS e os dois JS foram comparados byte a byte com Git; todos iguais e com cabeçalho `X-Review-Commit` correto.

- **Desktop 1440×1000:** 31 cards; documento de 1425 px, grade de duas colunas de 578 px; busca Prova mostra um card. Inspecionada a apresentação inicial.
- **390×844:** documento de 390 px, sem overflow horizontal observado. Filtros Dispositivos e objetos + Comum mostram mochila/celular/notebook, três resultados. Busca Resumo mostra dois resultados coerentes com os campos pesquisados, incluindo o resumo final.
- **Galeria:** abrir por foco + Enter, fechar por Escape e retorno do foco conferidos; legenda do resumo simulado visível. Problema visual de Fechar em I2.
- **Imagens:** execução dos dados reais resulta em **31 cards, 131 referências, 127 caminhos únicos**, todos existentes no alvo. No browser, 127 URLs distintas foram carregadas e nenhuma imagem quebrada foi observada. Havia uma instância lazy pendente, repetida, com a mesma URL já carregada em outra miniatura; não é imagem ausente.
- **Console da página de interações:** vazio após busca, filtros, galeria e percurso pelas imagens. O Atlas também não apresentou erro de console; o problema de âncora é de destino, não exceção JavaScript.
- **Links:** todos os caminhos de arquivo dos cards foram conferidos contra a árvore Git, identificando somente I1. A ida explícita ao URL do Atlas confirmou a ausência da âncora antiga e os IDs publicados atuais. Cliques em links retornaram `page unchanged` no Orca; não alego que todos tenham navegado pelo clique nessa superfície.

Comandos usados: `git show <alvo>:<arquivo>`, `git ls-tree -r --name-only <alvo>`, avaliação de `INTERACOES_CATALOGO` em Node/vm, comparação SHA-256 dos blobs/arquivos-fonte citados e `orca tab create`, `viewport`, `snapshot`, `fill`, `select`, `focus`, `keypress`, `eval`, `screenshot`, `goto`, `console`, `tab close`, todos com o page ID próprio.

## Manifestos, instrumentação e Minors

- **89/89 registros** do manifesto de interações conferem em SHA-256, bytes e dimensões com os blobs publicados. **14/14 imagens** da Prova conferem com `capturas.json`. Todos os 131 caminhos de imagem dos dados executados existem. Nenhum hash foi atualizado ou aprovado por esta revisão.
- Resumo: SHA do teste **`78998d84f5a2681bc270fb310702d08092f5635c165c5970444e4cdabce6ed94`** confere com o conteúdo LF no alvo; blob **`d3f6b1f84d93e72f6b8467dbdc7c5e3ee4a6e1cd`** também confere. A PNG original retida existe e confere com o hash `bbafd33e...`; a JPEG publicada confere com `2d785e0c...`.
- O caso opt-in planta registro/conquista/decisão/escrita, entra no epílogo, confere projeto não avaliado, `1 de 8` registros e uma conquista, captura o modal e sai por Continuar. Não foi executado novamente nesta revisão. Isso é compatível com a legenda de estado simulado.
- **Minor já conhecido de proveniência:** `instrumentation_commit=53f15ee` é histórico e não contém a instrumentação final do resumo. O overlay real está identificado corretamente por SHA, blob e `source_snapshot`; a cadeia pode ser reconstruída. Não trato esse campo histórico como prova do teste final nem reabro a revisão separada do gerador `659`.
- **Minor de contagem documental:** o relatório da Luna cita 120 referências; o valor executando o JS é 131. Também corrijo a minha contagem anterior: a regex usada no parecer inicial omitia o objeto R28 formatado de modo diferente. O checkpoint antigo `6dff378b` tem **27 cards/116 referências**, e o atual tem **31/131**. R28 já estava coberto; não há família nova faltando por esse motivo. A correção necessária é do número relatado, sem inventar mídia ou card adicional.

## Fechamento e limites

Para re-review, basta corrigir **I1/I2/I3** e atualizar a contagem relatada; não é necessário reexecutar SDK, percursos, campanha ou catálogo global. Capturas históricas rotuladas de Prova, Sônia e áudio não são motivo para reabrir os respectivos reparos aprovados.

Tab de revisão fechado; servidor local PID 26468 encerrado normalmente, com saída 0 e fechamento em `finally`. Não houve SDK, savedir, rede externa, edição no repositório ou tentativa de limpeza recusada. Worktree do worker permaneceu limpo. Pequena evidência de revisão retida em `X:/dev-tmp/Requirements-Whisper/sol-luna-final-review-20261115a/`: servidor reproduzível e dois JPEG de browser, dono Sol/coordenação até a revisão dos fixes. Screenshots temporários originais do Orca permanecem sob a retenção própria da ferramenta.

Sem alegação de campanha completa, inspeção humana de todas as imagens, teste de todos os eventos condicionais ou audição das variantes off. A revisão foi feita sobre o alvo exato publicado, sem assumir que alterações posteriores da Luna já estavam presentes.
