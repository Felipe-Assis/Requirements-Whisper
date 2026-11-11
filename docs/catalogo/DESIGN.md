# Catálogo visual do jogo

Documento de apresentação e revisão em português, destinado ao autor. A fonte é o jogo completo d6b9403, não a prévia criada no checkout curto.

O elemento central é o mapa real da cidade: seus lugares, personagens e agendas precisam ser reconhecíveis. O documento usa as próprias artes do jogo, preserva os nomes e distingue comportamento comprovado, simulação documental e proposta ainda não integrada.

Paleta do catálogo: azul `#102a36`, superfície clara `#f1f5f1`, menta `#7dc7b5`, âmbar `#edbe6b`. Tipografia legível com títulos editoriais e corpo de sistema, sem fontes de rede. Não é uma mudança da direção de arte do jogo.

O HTML funciona por arquivo local, sem backend, CDN, telemetria ou chamadas ao chat. Os dados entram por `data.js`; as imagens referenciam `../../game/`. Interações devem ter alternativa por teclado, foco visível, nomes acessíveis, fechamento por Esc e movimento reduzido. A seleção de roupa nunca é inferida de uma pose ou de um alias do mesmo PNG.

Validar filtros, mapa, horários/semana, galeria, mochila, contatos, simulações e exportação de revisão. Inspecionar desktop e largura de 390 px. Capturas do navegador são evidência do catálogo; não devem ser chamadas de capturas de uma partida Ren'Py.

## Atlas integral da versão integrada

`integral.html` é a consulta atual; `index.html` continua como referência histórica. Os tokens de `integral.css :root` implementam a mesma paleta acima (`--ink`, `--paper`, `--mint`, `--amber`). Títulos usam Georgia, corpo Segoe UI/Arial e caminhos Consolas, todas fontes locais. O quarto abre a apresentação; o mapa com as artes originais mantém a identidade do jogo. Não há nova direção de arte para o runtime.

Capítulos seguem o fluxo de compreensão: jornada, cidade, elenco, ambientes, mecânicas, documentos, movimento, roteiros, acervo e limites. O acervo tem paginação de 24 arquivos; filtros são locais e não fazem chamadas à rede. Seletores são nativos deliberadamente, mantendo teclado, toque e popup do sistema. O modal nativo `dialog` centraliza fichas, Esc, foco inicial e retorno à origem. A consulta usa um único componente de cartão de arquivo e um único modal.

Busca do acervo e categoria podem ir para a URL quando o navegador permite `history` em arquivo local. Demais seleções são transitórias; não representam save do jogo. Ausência de resultados, personagem sem sprite e arquivo sem uso estático encontrado têm texto explícito. O carregamento depende apenas dos dois arquivos JS locais; erro de dados mantém link ao relatório estático.

Galerias carregam imagens sob demanda. Áudio só começa por ação do usuário e para ao iniciar outro áudio ou fechar uma ficha. Movimento reduzido remove rolagem suave. Tabelas extensas possuem rolagem horizontal local; a página mantém rolagem natural.

A continuidade mantém esses tokens e componentes. O capítulo Estado da entrega distingue Implementado, Validado no motor, Dependência externa e Conceito por rótulos e fontes; cor não é o único sinal. A matriz por roupa usa arquivos físicos, expressões, conteúdo único por hash, referência narrativa estática e captura identificada em colunas distintas. Seleção de estado e filtros de personagem são consultas locais transitórias, sem representar uma partida. Imagens estáticas de artefatos são Ilustração; oficinas operadas no runtime são Protótipo interativo no jogo; as capturas mostram apenas o estado registrado. A galeria não transforma alias ou cópia de arquivo em arte nova.

A iteração de Joice mantém a mesma ficha de personagem e o modal existente: cinco roupas abrem a pose correspondente, com todas as expressões acessíveis. A casa mostra quatro ilustrações do mesmo cenário ficcional; o caderno é uma ilustração de criação. As aulas são descritas como protótipos didáticos executados no jogo, sem simular uma segunda implementação no HTML. O ícone local do caderno e lápis aparece no cabeçalho e na aba. A data e o escopo da iteração permanecem visíveis; fotografias pessoais não entram na apresentação ou no inventário.

A seção de Joice tem atalhos locais para roupas, prévia compartilhada e casa, pois reúne conteúdo extenso. O atlas descreve a confirmação e a memória de uma versão, sem implementar outra simulação do produto. Capturas pendentes têm aviso próprio. A harmonização de Bia e Lorena é agrupada nas roupas existentes; a ficha prioriza o arquivo apontado pelo alias canônico e o retrato indicado nos dados do contato, mantendo os arquivos anteriores consultáveis.

A revisão de 10/11 acrescenta cidade pública, oficina com Daiana e consultas visuais dos artefatos da partida. A comparação de Joice, Rayane e Ítalo usa dois arquivos na mesma altura de apresentação, legendas explícitas e seletores nativos de pessoa/pose. Em 390 px, as figuras empilham. `artRevisions` é um índice editorial separado: os originais de `docs/arte/referencias-2026-11-10` não contam como assets de `game/`. O retrato de Joice fica marcado sem mudança; estudos intermediários não são apresentados como arte final. Os tokens `--ink`, `--paper`, `--line` e `--amber` e o foco existentes também governam esta composição.

O pacote Windows de 9/11 aparece como histórico, com hash/revisão próprios. O digest do inventário cobre as fontes lidas do checkout; o último commit do jogo é identificado separadamente. A chuva continua uma ocasião de Joice na semana 5, sem prometer um sistema global de clima.

## Audioteca e figurinos produzidos

`audio.html` reutiliza `integral.css` e seus tokens, controles nativos e foco. A busca local tem botão Limpar, filtros por família/pessoa/lote e páginas de 12 amostras; parâmetros ficam na URL quando possível. Áudio só toca por ação e pausa o anterior; mudar filtros interrompe reprodução. Falha de arquivo recebe texto próprio. As amostras OGG são locais, sem conta ou serviço, e não aprovam tomadas nem alteram o jogo. Conteúdo gerado, escolha de voz, aprovação artística e integração aparecem separados. A grade de Joice reúne cinco roupas do motor e dois looks já produzidos fora do jogo; Chiclete é estado do Casual preto e o estudo com sandálias permanece histórico.
