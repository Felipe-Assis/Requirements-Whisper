# Joice: auditoria de cor do cabelo

Revisão visual de 10/11/2026, no worktree `cabelo-joice-helena`. Escopo: conferir as imagens atuais, sem editar ou regenerar sprites.

**O cabelo ainda não está preto de maneira consistente em todas as variações.** Os 18 arquivos atuais do jogo conservam mechas e reflexos castanhos/taupe quentes. As três propostas revisadas de praia, casual preto e chiclete estão com cabelo preto e reflexos frios. Portanto, a correção anterior resolveu os conceitos, mas não o conjunto usado no jogo.

Os sprites antigos têm sombras muito escuras; não são cabelos castanhos claros. A diferença aparece nas mechas iluminadas e na leitura do conjunto. O critério não exige preencher todo o cabelo com preto puro: reflexos cinza ou azulados continuam permitindo uma leitura preta. Nas imagens do jogo, os reflexos puxam para marrom quente.

## Método e cobertura

Foram inventariados e inspecionados **todos os 21 arquivos atuais**: 17 sprites de corpo inteiro e um retrato em `game/images/characters/joice`, mais os três conceitos atuais. Cada arquivo foi renderizado no Edge, sem filtros, sobre branco `#ffffff` e cinza `#808080`, com ampliação visual da região do cabelo. As sete folhas de comparação foram abertas com `view_image`; o retrato também foi inspecionado diretamente.

A ampliação e a composição foram feitas apenas em HTML/CSS de QA. Nenhum PNG foi recortado, recolorido, redimensionado ou salvo novamente. Não houve geração de imagem nesta auditoria.

Ficaram fora da contagem as versões históricas em `docs/arte/sidequests/joice/revisao-anterior/` e `praia-estudo-sandalias.png`. Elas não são propostas atuais e podem conservar a aparência antiga. As capturas em `joice/verificacao/` também não são sprites adicionais.

## Arquivos atuais do jogo: 18 conferidos

| Arquivo | Leitura visual do cabelo | Observação |
| --- | --- | --- |
| [campus_caring.png](../../game/images/characters/joice/campus_caring.png) | Escuro com reflexos castanhos quentes | Mechas do topo e dos cachos laterais puxam para marrom/taupe. |
| [campus_laugh.png](../../game/images/characters/joice/campus_laugh.png) | Escuro com reflexos castanhos quentes | A expressão muda; a coloração quente permanece. |
| [campus_neutral.png](../../game/images/characters/joice/campus_neutral.png) | Preto quente com mechas castanhas | Não corresponde ao preto frio dos conceitos revisados. |
| [campus_positive.png](../../game/images/characters/joice/campus_positive.png) | Castanho muito escuro na leitura das mechas | Calor visível no topo e nas laterais. |
| [campus_thinking.png](../../game/images/characters/joice/campus_thinking.png) | Escuro com reflexos castanhos quentes | A sombra é próxima de preto; as mechas continuam marrons. |
| [casa_neutral.png](../../game/images/characters/joice/casa_neutral.png) | Castanho escuro quente | Uma das variações em que o castanho fica mais evidente. |
| [casa_positive.png](../../game/images/characters/joice/casa_positive.png) | Castanho escuro quente | Mesmo desvio de cor da versão neutra de casa. |
| [casa_thinking.png](../../game/images/characters/joice/casa_thinking.png) | Castanho escuro quente | Tom quente permanece nos dois fundos. |
| [celebracao_neutral.png](../../game/images/characters/joice/celebracao_neutral.png) | Escuro com reflexos castanhos/taupe | Cabelo preso; desvio mais sutil, visível no coque e nas mechas soltas. |
| [celebracao_positive.png](../../game/images/characters/joice/celebracao_positive.png) | Escuro com reflexos castanhos/taupe | O coque mantém reflexos quentes. |
| [celebracao_thinking.png](../../game/images/characters/joice/celebracao_thinking.png) | Escuro com reflexos castanhos quentes | Topo e mechas soltas ainda não acompanham o preto revisado. |
| [chuva_neutral.png](../../game/images/characters/joice/chuva_neutral.png) | Escuro com reflexos castanhos quentes | Os cachos conservam marrom/taupe, mesmo com a roupa azul. |
| [chuva_positive.png](../../game/images/characters/joice/chuva_positive.png) | Escuro com reflexos castanhos quentes | A coloração quente permanece na expressão positiva. |
| [chuva_thinking.png](../../game/images/characters/joice/chuva_thinking.png) | Escuro com reflexos castanhos quentes | Mesmo desvio, confirmado nos dois fundos. |
| [passeio_neutral.png](../../game/images/characters/joice/passeio_neutral.png) | Castanho escuro quente | O conjunto dos cachos lê como castanho. |
| [passeio_positive.png](../../game/images/characters/joice/passeio_positive.png) | Castanho escuro quente | Mechas iluminadas marrons bem perceptíveis. |
| [passeio_thinking.png](../../game/images/characters/joice/passeio_thinking.png) | Castanho escuro quente | Não acompanha o preto frio das novas propostas. |
| [portrait.png](../../game/images/characters/joice/portrait.png) | Base quase preta com reflexos taupe quentes | Desvio mais discreto; o retrato também conserva a paleta antiga. |

## Conceitos atuais: três conferidos

| Arquivo | Leitura visual do cabelo | Resultado |
| --- | --- | --- |
| [praia.png](sidequests/joice/praia.png) | Preto, com reflexos cinza frios | Conforme a revisão; sem predominância castanha. |
| [casual-preto.png](sidequests/joice/casual-preto.png) | Preto, com reflexos cinza frios | Conforme a revisão. |
| [casual-preto-chiclete.png](sidequests/joice/casual-preto-chiclete.png) | Preto, com reflexos cinza frios | Conforme a revisão; bolha preservada. |

A [proveniência dos conceitos](sidequests/joice/proveniencia.json) documenta a correção anterior e seu histórico. Ela se refere a esses três arquivos, sem afirmar que os 18 sprites do jogo tenham sido corrigidos.

## Alcance do problema e encaminhamento

O desvio está distribuído pelos cinco figurinos e pelo retrato do jogo, não em uma expressão isolada. Casa e passeio têm a leitura castanha mais forte; campus e chuva também a apresentam. Celebração e retrato são mais sutis, mas continuam quentes em comparação com as três propostas atuais.

Esta entrega é somente o diagnóstico solicitado. Nenhum sprite ou arquivo de proveniência foi alterado. Uma eventual correção deve preservar rosto, curvas, roupas, poses, expressões e transparência, mudando apenas a cor do cabelo; os três conceitos atuais já servem como referência do preto desejado.

As folhas de QA e o inventário com hashes foram produzidos temporariamente em `X:/dev-tmp/requirements-whisper/cabelo-joice-helena-qa/joice/`: sete folhas, com uma comparação em dois fundos para cada arquivo. Não são cenas do jogo nem novos assets de produção.
