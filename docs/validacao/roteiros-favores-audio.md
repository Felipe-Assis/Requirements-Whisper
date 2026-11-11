# Favores, conquistas e roteiros — entrega

Versão 1.5.0-favores. Três autores Astra escreveram os 14 roteiros completos em docs/roteiros/favores. Revisão cruzada conferiu continuidade de Joice, agenda, nomes e variantes de rota; corrigiu a referência de sessão futura do cineclube e distinguiu Nina, Lia e Rosa. Os roteiros continuam documentais, não são 14 missões já integradas à campanha.

## Implementado

- Catálogo de 14 favores, com 14 símbolos SVG distintos. O aceite real de ajuda a Joice na semana 3 registra “Bonita quando se move”; não registra participação num concurso.
- Aviso superior com título/símbolo, quatro segundos, som temporário feedback_positive.ogg e transição curta. Respeita volume, mute e movimento/transições desligados.
- Mochila → notebook → Conquistas e Favores. Conquistas consulta somente desbloqueios reais da partida; Favores mostra somente aceites efetivos. Consultar, rolar e fechar não altera estado.
- Centro Pontes reposicionado no estudo HTML para a encosta residencial. A cidade jogável não ganhou esse POI nesta entrega.
- HTML principal e sidequests com roteiros, símbolos, prévia silenciosa do aviso e capturas reais. Documento de áudio com famílias, cues, especificação de produção e mapa estático de 94 arquivos de roteiro.

## Verificação

235 testes Python passaram. Ren’Py 8.5.3: 7 casos/21 asserções de favores e símbolos; 4 casos/26 asserções do notebook. Foram conferidos aceite real e alternativa sem aceite, duplicação, rollback, save/load, fonte normal/maior, estado vazio/preenchido e teclado Esc/N. Lint limpo. Preservação: 511 verificações, sem erro ou drift.

Capturas: [aviso e símbolos](capturas/favores/) e [abas do notebook](capturas/conquistas-notebook/). São estados de teste preparados e cenas reais do fluxo, não uma partida humana completa.

Browser: 14 prévias com título/símbolo, duração de quatro segundos, movimento reduzido, navegação por teclado; desktop1440 e celular390 sem overflow, imagens quebradas ou erros JavaScript. Links aos roteiros e documentos conferidos.

O áudio novo ainda será produzido: esta entrega documenta a direção e usa um efeito já existente no aviso. O mapa de memórias das futuras histórias continua proposto; não há certificação técnica por aceitar favores nem publicação automática de artefatos.

## Limpeza

Integração local concluída na pasta canônica `GitHub/Renpy Projects/Requirements-Whisper`. Commits 7453b6e e 4cd6bd3 integrados; worktree e branch removidos depois de conferir estado limpo e ancestralidade. As 63 alterações preexistentes do autor foram preservadas por hash. ZIP 1.5.0-favores SHA-256: `3e3ef28e27f16399bb8c56b59e8c09ee758c8759b1385b951c67f8c6f47562b6`.

Executável extraído: `X:/dev-tmp/requirements-whisper/entregas/1.5.0-favores/TheRequirementsWhisperer-1.5.0-favores-win/TheRequirementsWhisperer.exe`.

SDK e navegador encerrados após testes, sem Docker. Capturas de evidência foram preservadas. A revisão automática bloqueou limpeza de X:/dev-tmp/requirements-whisper/conquistas-consulta-qa com “blocked by policy”, sem detalhe adicional; não houve tentativa de contornar o bloqueio.
