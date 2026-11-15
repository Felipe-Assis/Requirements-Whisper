# Catálogo de interações — feedback de 15/11/2026

Luna atualizou as galerias em `docs/catalogo/interacoes-data.js` e o texto de estado de `interacoes.html`, preservando os 31 cartões. Commit `6279529`. A coordenação corrigiu a codificação deste relatório; o conteúdo do catálogo já preservava os acentos.

As capturas versionadas mostram garrafa cheia/vazia, espera e resposta do chat, sinais de mensagens recebidas, amizade após rollback, artes aprovadas de Edson e Otávio, emotes, continuidade e terraço em horários diferentes. Imagens anteriores permanecem identificadas como históricas. Legendas distinguem fixtures, estados e limites; as amostras não representam uma campanha percorrida manualmente.

Verificações reportadas por Luna:

- Node: sintaxe de `interacoes-data.js` aprovada; 146 caminhos de imagens, nenhum ausente; 31 cartões mantidos.
- Browser Orca em 390 px e desktop de 1440 px: sem overflow horizontal nem imagens com erro de carregamento.
- Teclado: Enter abre a captura, foco em “Fechar captura”, Esc fecha e restaura o foco ao botão de origem.
- Guia: 53 documentos e 3.041 links locais, zero erros; esse checker não inclui `interacoes.html`.
- Preservação: 573 verificações, zero falhas, resultado REVIEW por 13 fontes/artes alteradas. A revisão explícita dessas mudanças e a regeneração dos inventários cabem à coordenação; o checker não as aceita automaticamente.

Luna não executou Ren'Py nem fez playthrough nesta tarefa. As imagens apontam para evidências de motor já versionadas e seus manifestos. As verificações finais da coordenação são registradas separadamente.
