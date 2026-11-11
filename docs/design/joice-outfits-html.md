# Roupas de Joice no atlas

Revisão de 11/11/2026 solicitada pelo autor: acrescentar os figurinos já gerados à mesma grade das cinco roupas atuais. A grade passa a reunir sete roupas: cinco do jogo e dois conceitos produzidos. Nenhuma arte ou arquivo de runtime foi alterado.

TodoWrite não está disponível nesta sessão; acompanhamento equivalente:

1. **Concluído:** conferir arquivos, aliases canônicos e hashes do inventário e dos conceitos produzidos.
2. **Concluído:** acrescentar Casual preto e Praia, com seus estados e marcação de integração; atualizar URLs para evitar arte antiga em cache.
3. **Concluído:** conferência visual, modal, teclado e tela estreita no mesmo passe do catálogo de áudio, pelo coordenador.

| Roupa | Estados físicos | Prévia escolhida |
| --- | --- | --- |
| Campus | Neutra, Reflexiva, Positiva, Acolhedora e Riso | Alias `joice campus_neutral` |
| Em casa | Neutra, Reflexiva e Positiva | Alias `joice casa_neutral` |
| Celebração | Neutra, Reflexiva e Positiva | Alias `joice celebracao_neutral` |
| Chuva | Neutra, Reflexiva e Positiva | Alias `joice chuva_neutral` |
| Passeio | Neutra, Reflexiva e Positiva | Alias `joice passeio_neutral` |
| Casual preto | Base e Chiclete | `docs/arte/sidequests/joice/casual-preto.png` |
| Praia | Base com chinelos de dedo | `docs/arte/sidequests/joice/praia.png` |

Os 17 estados e o retrato em `game/images/characters/joice/` coincidem por SHA-256 com `integral-data.js`. O retrato permanece separado de figurino. Os três PNGs de conceito em `docs/arte/sidequests/joice/` coincidem com sua `proveniencia.json`; são dois figurinos, pois Chiclete é uma expressão do Casual preto. O estudo de praia com sandálias e as versões com halo são históricos, não opções atuais.

As URLs das 18 imagens agora incluem parte do hash do conteúdo. Isso faz o navegador buscar a arte harmonizada mesmo quando o nome do PNG permaneceu igual. Cartões, modal de personagem, acervo e comparação de revisão usam a mesma URL atual. O arquivo de origem e seus hashes continuam os mesmos.

Cada cartão prioriza o arquivo associado ao alias canônico da roupa, com fallback para a pose neutra física. O clique abre essa pose na ficha existente, que conserva acesso aos demais estados. O link de intenção “Ver expressões desta roupa” torna essa possibilidade visível.

Os dois cartões novos usam o modal existente com seus próprios estados, fonte e PNG original. O rótulo “Arte produzida · fora do jogo” permanece visível no cartão e na ficha. Eles não são inseridos em `D.assets` nem em `D.characters.wardrobes`: o acervo de runtime e sua matriz de integração conservam o escopo factual. A página não lê nem exibe fotografias pessoais usadas como referência na geração.

Verificações concluídas: `node --check docs/catalogo/integral.js`, `git diff --check` e comparação SHA-256 das 18 imagens do jogo e dos três conceitos. A inspeção real do navegador fica registrada pelo coordenador junto da audioteca; não foi inferida de leitura estática.

O coordenador conferiu no Chromium: sete cartões, Casual preto/Chiclete e Praia carregando, Esc/retorno de foco e largura 390 px sem overflow. As capturas ficam junto da evidência da audioteca HTML.
