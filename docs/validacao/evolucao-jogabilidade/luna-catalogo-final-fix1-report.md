# Revisao final do catalogo Luna - correcoes fix1

Data: 2026-11-15
Base revisada: 7337a4472a910523bcaefb1491d3d71066adf703
Main integrada: a7eb42d4fb8d5dc0b314f06b20c7de58a4a30f80

## Correcoes aplicadas

- I1: os links de fonte agora apontam para `game/scripts/mechanics/joice_previa.rpy` e `game/story/epilogue/scene_epilogo_conquistas_final.rpy`; os rotulos em portugues mantem os acentos.
- I2: o botao Fechar da galeria recebeu fundo e texto escuros, borda e hover contrastantes. O estilo global `:focus-visible` continua ativo; Escape e o retorno de foco permanecem pelo dialogo nativo.
- I3: os destinos do Atlas sao os IDs publicados `#rastreabilidade` e `#joice-previa`; o card Startup tem link nomeado para `docs/guia/produtos-e-artefatos.md#granago`. O card de Planejamento agora vincula o manifesto, o guia do estado de entrega e as capturas `entrega_antes.jpg` e `entrega_incorporada.jpg`, com legendas que separam ensaio pendente, revisao incorporada e ausencia de aprovacao humana.

## Verificacoes

- Orca Browser: a 390 x 844 CSS px, largura do documento 390 px e 31 cards; a 1440 x 1000, largura 1425 px, 31 cards e grade de duas colunas de 578 px.
- Galeria por teclado: foco na miniatura e Enter abrem o dialogo. O botao visivel `Fechar x` teve cores computadas fg `rgb(16, 42, 54)` e bg `rgb(245, 242, 233)`, contraste calculado 13.34:1 e outline de foco visivel. Escape fecha e devolve o foco a miniatura.
- Console do Orca Browser sem erros. A pagina preserva 31 cards. Execucao de `INTERACOES_CATALOGO` no DOM: 133 referencias e 129 caminhos unicos apos adicionar os dois quadros de entrega ao card. A base 7337a44 anterior a esses dois links tinha 131 referencias e 127 caminhos unicos.
- As duas fontes RenPy, o guia GranaGo, manifesto e imagens de entrega existem. Os dois JPEGs conferem com os hashes e bytes do manifesto: `entrega_antes.jpg` 470634 bytes, SHA-256 `6824d998434b6f128d47cf4a3c8e23396a32048cb47e75b17f4cd42af1254d27`; `entrega_incorporada.jpg` 438923 bytes, SHA-256 `70478eb50d0d7d3a7ecb0e6de85d72e6c29744898c179c18769ef15a19267d94`.
- IDs publicados conferidos no HTML: `rastreabilidade`, `joice-previa` e `finais`. `node --check` passou para dados e JavaScript; `git diff --check` passou.
- Nenhum SDK, jogo, captura, manifestos protegidos, fonte de producao, teste ou conteudo de outro worker foi alterado. Nenhum asset foi duplicado.

## Proveniencia e escopo

O caso do resumo continua ligado ao snapshot de produto antigo e ao overlay de instrumentacao historico ja descritos em `luna-catalogo-fix1-report.md`; os hashes e o blob do teste nao foram reclassificados. O catalogo conserva as quatro lacunas de conteudo como atendidas. Esta correcao trata apenas I1, I2 e I3 da revisao `e8-luna-final-review-report.md`; nao pede nova campanha ou novas capturas.

Commit desta correcao: `db41fc5a020c36f2b99ee83ff9c66031ecb0ccaa`. Sem merge ou push.