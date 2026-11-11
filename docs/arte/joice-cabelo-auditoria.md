# Joice: auditoria e correção da cor do cabelo

Atualização de 10/11/2026, após a revisão no worktree `harmonizacao-final-elenco`.

**As 18 imagens atuais do jogo agora têm cabelo preto com reflexos frios.** Foram corrigidos os cinco figurinos, as expressões adicionais de campus e o retrato. Os três conceitos de praia, casual preto e chiclete já estavam corrigidos e continuam pretos; não foram regenerados nesta etapa.

A [auditoria anterior](harmonizacao-joice-2026-11-10/originais/joice-cabelo-auditoria.md), que encontrou reflexos castanhos nos 18 arquivos do jogo, está preservada. Ela descreve o estado anterior à correção.

## Conferência por arquivo

| Arquivo atual do jogo | Resultado do cabelo |
| --- | --- |
| [campus_caring.png](../../game/images/characters/joice/campus_caring.png) | Preto com reflexos frios; aprovado sobre claro e escuro. |
| [campus_laugh.png](../../game/images/characters/joice/campus_laugh.png) | Preto com reflexos frios; aprovado sobre claro e escuro. |
| [campus_neutral.png](../../game/images/characters/joice/campus_neutral.png) | Preto com reflexos frios; aprovado sobre claro e escuro. |
| [campus_positive.png](../../game/images/characters/joice/campus_positive.png) | Preto com reflexos frios; aprovado sobre claro e escuro. |
| [campus_thinking.png](../../game/images/characters/joice/campus_thinking.png) | Preto com reflexos frios; aprovado sobre claro e escuro. |
| [casa_neutral.png](../../game/images/characters/joice/casa_neutral.png) | Preto com reflexos frios; aprovado sobre claro e escuro. |
| [casa_positive.png](../../game/images/characters/joice/casa_positive.png) | Preto com reflexos frios; aprovado sobre claro e escuro. |
| [casa_thinking.png](../../game/images/characters/joice/casa_thinking.png) | Preto com reflexos frios; aprovado sobre claro e escuro. |
| [celebracao_neutral.png](../../game/images/characters/joice/celebracao_neutral.png) | Preto com reflexos frios; aprovado sobre claro e escuro. |
| [celebracao_positive.png](../../game/images/characters/joice/celebracao_positive.png) | Preto com reflexos frios; aprovado sobre claro e escuro. |
| [celebracao_thinking.png](../../game/images/characters/joice/celebracao_thinking.png) | Preto com reflexos frios; aprovado sobre claro e escuro. |
| [chuva_neutral.png](../../game/images/characters/joice/chuva_neutral.png) | Preto com reflexos frios; aprovado sobre claro e escuro. |
| [chuva_positive.png](../../game/images/characters/joice/chuva_positive.png) | Preto com reflexos frios; aprovado sobre claro e escuro. |
| [chuva_thinking.png](../../game/images/characters/joice/chuva_thinking.png) | Preto com reflexos frios; aprovado sobre claro e escuro. |
| [passeio_neutral.png](../../game/images/characters/joice/passeio_neutral.png) | Preto com reflexos frios; aprovado sobre claro e escuro. |
| [passeio_positive.png](../../game/images/characters/joice/passeio_positive.png) | Preto com reflexos frios; aprovado sobre claro e escuro. |
| [passeio_thinking.png](../../game/images/characters/joice/passeio_thinking.png) | Preto com reflexos frios; aprovado sobre claro e escuro. |
| [portrait.png](../../game/images/characters/joice/portrait.png) | Preto com reflexos frios; aprovado sobre claro e escuro. |

| Conceito atual | Resultado |
| --- | --- |
| [praia.png](sidequests/joice/praia.png) | Preto com reflexos frios; revisão anterior mantida. |
| [casual-preto.png](sidequests/joice/casual-preto.png) | Preto com reflexos frios; revisão anterior mantida. |
| [casual-preto-chiclete.png](sidequests/joice/casual-preto-chiclete.png) | Preto com reflexos frios; revisão anterior mantida. |

As versões em `sidequests/joice/revisao-anterior/` e o estudo histórico `praia-estudo-sandalias.png` ficam fora da contagem atual. Elas podem conservar a cor antiga.

## Como a correção foi verificada

Cada um dos 18 arquivos foi editado separadamente pela ferramenta integrada `image_gen`, em três lotes paralelos de seis. O pedido foi mudar somente a cor do cabelo, preservando rosto, pele, curvas do corpo, figurino, pose, expressão, objetos e enquadramento. Não houve edição de pixels, recorte ou redimensionamento por Python ou outro script.

As saídas foram comparadas com os originais e renderizadas no Edge sobre fundo claro `#faf8f2` e escuro `#18232f`. As seis folhas de comparação foram abertas com `view_image`: anterior, novo sobre claro e novo sobre escuro para cada arquivo. A inspeção confirmou o preto frio, a continuidade da identidade e do corpo e a ausência de halo difuso.

Foram mantidas as dimensões nativas de todos os arquivos: **17 sprites de 1024 × 1536 e retrato de 1254 × 1254**, todos RGBA. As artes selecionadas são cópias byte a byte das saídas da ferramenta.

O preto permite luz cinza ou azulada nos cachos; não exige preencher o cabelo inteiro com preto puro. O castanho/taupe quente dominante das versões anteriores foi retirado.

## Histórico e validação

Os 18 PNGs anteriores, o manifesto ativo anterior e a auditoria anterior foram preservados em [originais](harmonizacao-joice-2026-11-10/originais/joice-proveniencia.json). O [manifesto desta revisão](harmonizacao-joice-2026-11-10/manifest.json) registra os prompts completos, hashes anteriores e selecionados, fontes geradas e formatos antes/depois.

A [proveniência ativa de Joice](joice-proveniencia.json) cobre as 18 artes atuais. Cada linha aponta para o arquivo imediatamente anterior e preserva sua geração anterior; a autorização e os atributos de runtime continuam registrados.

Validação executada:

- `python -B -m unittest tools.test_joice_arte`: **dois testes aprovados**, cobrindo as 18 artes, dimensões, alpha, unicidade e proveniência.
- Hashes dos 18 originais e das 18 saídas selecionadas conferidos; nenhuma mudança de dimensão.
- Os três conceitos continuam correspondendo aos hashes da proveniência aprovada.

As folhas de QA foram produzidas temporariamente em `X:/dev-tmp/requirements-whisper/harmonizacao-final-elenco-qa/joice/`. São comparativos de arte, não capturas de uma cena da campanha.
