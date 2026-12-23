# Changelog de `evolucao25d-joice`

Mais novo no topo: data e hora | SHA | o que mudou | arquivos compartilhados tocados.

| Quando (-03) | SHA | O que mudou | Compartilhados |
|---|---|---|---|
| 2026-12-23 02:02 | `159eee07` | merge de `evolucao25d-g1` até `807c821f`: traz `9f217744`, `bc739b2b`, `61782bcd` e `dad99c07` | os do grupo g1 |
| 2026-12-23 01:40 | `e8a18bf5` (base) | branch criada de `evolucao25d-integracao` | nenhum |

## Planos por cena

O cenário original fica; o novo entra como mais um plano. Nenhum arquivo de arte original foi apagado.

| Cena | Planos | Por quê |
|---|---|---|
| Favor, `preparar` | mural, laboratório aberto (original), monitor de perto (novo) | cena longa: alterna |
| Favor, `retorno` | café (original), com a câmera chegando à mesa | cena de uma mesa só; um segundo cenário não acrescentava |
| Favor, `continuidade` | sala da casa (original), escrivaninha (nova) | a sala situa, a mesa aproxima |
| Semana 4 | mesa (original), mural no abraço, mesa de novo | o abraço pede gente em pé |
| Semana 6 em casa | sala (original), escrivaninha (nova), sala | **substituição:** a escrivaninha entrou no lugar do tapete, porque a fala diz "aqui na mesa". O tapete segue na semana 3 |
| Abertura | caderno (original) e a selfie viva ao lado | **substituição:** a selfie entrou no lugar do retrato pequeno; os dois mostravam a mesma pessoa |
| Projeto Startup | coworking aberto e plano à mesa (originais) | cena longa: alterna |
| Projeto Saúde | calçada do café (arte que existia sem uso) | cena curta: um plano, com a câmera |
| Projeto Corporativo | café do térreo (original, dia e noite) | cena curta: um plano, com a câmera |

## Ganchos nos arquivos das rotas

Uma linha de `call` em cada um; nenhuma fala existente mudou.

| Arquivo | Linha | Onde |
|---|---|---|
| `game/story/rota_startup/st_16_codificacao.rpy` | 314 | depois do chat, antes do fim da semana 6 |
| `game/story/act5_implementacao/scene_18_codificacao_implementacao.rpy` | 192 | depois dos dois finais da noite, antes do cartão da semana |
| `game/story/rota_corporativo/co_16_codificacao.rpy` | 239 | depois do tempo livre, antes do cartão da semana |

## Aprendizados

- Procurar no jogo antes de pedir arte: o laboratório didático e a calçada do café já existiam e quase não apareciam.
- Na folha de rostos, busto grande precisa da caixa da cabeça em `folhas.json`; a medida automática pegou só o cabelo da selfie.
- Contorno de olho justo em `expressoes.json`: com folga, a pálpebra fechada apaga a sobrancelha.
- Pose nova muda `game/data/emotes_cabecas.json`; rodar `tools/emotes_cabecas.py` junto com o recorte.
