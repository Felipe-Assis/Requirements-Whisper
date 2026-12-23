# Changelog de `evolucao-total`

Conjunto com tudo o que foi aprovado depois de `evolucao25d-final` (`fcbe0cea`). Mais novo no topo; um commit não contém o próprio SHA.

| Quando (-03) | SHA | O que mudou |
|---|---|---|
| 2026-12-23 17:00 | (este) | cenas opcionais com contexto, resposta do jogador e fecho; opções do menu encostadas na caixa de fala |
| 2026-12-23 | `a0ebc113` | junção de `ext-favores` (`85c6b124`) |
| 2026-12-23 | `0c478b55` | cenas das três rotas com contexto, passagem de tempo e resposta do jogador |
| 2026-12-23 | `d39b948c` | junção de `joice-portfolio` (`05351c73`) |
| 2026-12-23 | `f980dbbe` | junção de `joice-detalhes` (`93621bef`) |
| 2026-12-23 | `49d5c5d7` | junção de `temas-ataque` (`cb27e820`) |
| 2026-12-23 | `b5c5cd05` | junção de `jogo-rede` (`b068945a`) |
| 2026-12-23 | `be23f948` | junção de `jogos-convivencia` (`6c28ee67`) |
| 2026-12-23 | `c837e184` | junção de `jogos-ludicos` (`3a77542f`) |
| 2026-12-23 | `30ddc4c0` | junção de `ext-celular` (`7c6cd5d8`) |
| 2026-12-23 | `4b833f2a` | junção de `telas-corrigidas` (`7f08dd61`) |

## Decisões das junções

- As conquistas novas entram em `conquistas_extra()`; `route_achievements()`, os 8 registros e o final não mudam. As de cena ficam no grupo "Cenas".
- Os favores são 20: os 16 de antes, `pagina_joice`, `conta_sopa`, `camisas` e `plaquinha`.
- Imagens de Guto, Danilo, Joice e das seis ilustrações dos favores estavam declaradas em `ext-celular` e em `ext-favores`: ficou a declaração de `characters.rpy` e `cgs.rpy`.
- `emotes_cabecas.json` foi refeito por `tools/emotes_cabecas.py` depois de cada junção.
- `revisao_percursos` ganhou o grupo `J` (`pagina_joice`), que faltava para todos os favores aparecerem na cobertura.

## Correções de cena

- Origem: revisão das cenas das três rotas e das opcionais. Os itens das cenas de Joice ficaram para `joice-jogador`.
- Nas semanas em que a cena seguinte é com a equipe, encerrar o tempo livre volta ao trabalho em vez de ir para casa (`IM_VOLTA_AO_TRABALHO`, em `logic/intermissao.rpy`).
- Corporativo, semana 7: continua indo para casa pelo mapa. Rever quando o encontro com Kauã entrar.
- Fim de prova sem entregar a questão 2: a revisão pedia cortar uma fala repetida que não existe no arquivo atual. Entrou uma despedida, porque a saída era muda.
- As opções do menu ficavam no meio da tela, na altura dos rostos. Agora ficam logo acima da caixa de fala (`screen choice`).

## Aprendizados

- Mudar uma fala quebra as listas que a citam: rodar `tools/linhas_citadas.py`, atualizar o texto em `audio_voice_cues.json`, `audio_sfx_cues.json` e `emotes_cenas.json`, e procurar a fala antiga em `game/tests/`.
