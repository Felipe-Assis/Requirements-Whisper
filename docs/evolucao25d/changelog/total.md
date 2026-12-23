# Changelog de `evolucao-total`

Conjunto com tudo o que foi aprovado depois de `evolucao25d-final` (`fcbe0cea`). Mais novo no topo; um commit não contém o próprio SHA.

| Quando (-03) | SHA | O que mudou |
|---|---|---|
| 2026-12-23 | `4b0049d2` | junção de `temas-restantes` (`cd9c4d9d`), com a cronologia da semana 6, o segundo cartaz falso e os fatos de saúde corrigidos |
| 2026-12-23 | `31e4382d` | opções do menu mais perto da fala, traduções religadas e testes atualizados às cenas novas |
| 2026-12-23 | `1d2abaf4` | junção de `ext-historia` (`03ce9fdb`) |
| 2026-12-23 | `90c5240f` | cenas opcionais com contexto, resposta do jogador e fecho; opções do menu encostadas na caixa de fala |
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
- Semana 6 da Startup: "Programei em duas noites" passou das 9h30 para as 14h de sexta, depois da visita de Joice às 10h, e diz onde Lorena está.
- Semana 6 da Saúde: depois de "Catorze resumos" o dia fecha, e a codificação abre na terça de manhã.
- O cartaz falso da semana 5 e o da rede, na semana 7, são dois: quem viu o primeiro ouve Rafa falar do segundo.
- Fatos de saúde: a direção aprova a ferramenta, o Instituto avalia se avisa a ANPD e o paciente é avisado antes. Não substitui a leitura de um médico e de alguém de proteção de dados.
- `hud_faixa` não fixava `persistent.im_pular`, e o tempo livre era pulado quando a preferência vinha ligada. O teste agora guarda, desliga e devolve essa preferência.

## Aprendizados

- Mudar uma fala quebra as listas que a citam: rodar `tools/linhas_citadas.py`, atualizar o texto em `audio_voice_cues.json`, `audio_sfx_cues.json` e `emotes_cenas.json`, e procurar a fala antiga em `game/tests/`.
