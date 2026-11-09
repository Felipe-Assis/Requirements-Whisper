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
