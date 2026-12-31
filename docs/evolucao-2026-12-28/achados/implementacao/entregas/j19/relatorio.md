# J19, história · a gente da cidade

Modelo: Claude Opus 5.6, esforço high. Branch `evo/gente-historia`.

## O que mudou

| Parte | O que a pessoa vê | Onde |
|---|---|---|
| Encontros | 15 encontros novos no sistema que já existia, sem ponto nem lista. Dá para parar, acenar ou pedir opinião. Acenar não gasta a conversa | `data/gente_cidade.rpy`, `story/gente/encontros.rpy` |
| Fios | Receita, catálogo, zine, Danilo e a janela da Nara passam de uma pessoa a outra. Quem não viveu o favor não ouve falar dele | `story/gente/recados.rpy`, `logic/gente_cidade.rpy` |
| Campeonato | Tomás liga, a pessoa decide jogar, ficar na beira ou não ir, e chama até três. Sérgio conserta o placar na Galeria. No sábado, a cena do Aterro. Depois, cada um lembra do jogo uma vez | `story/gente/campeonato.rpy` |
| Padaria | Lugar novo em Laranjeiras, nas três rotas, com Seu Ademar, Dora e Rafa | `story/gente/padaria.rpy` |
| Caminho | Nove encontros no ônibus, no metrô e a pé. Um por semana, da 2 à 8, nunca em duas viagens seguidas, cinco por partida | `story/gente/caminho.rpy` |

## Decisões

- Sem placar final: Renato diz que o resultado sai na página. Nada contradiz a tabela.
- O campo não entra no mapa. A cena acontece na passagem da semana 6 e tem letreiro próprio.
- Quem recusa o pedido do Tomás não vê o sábado, e o campeonato segue como antes.
- Joice que só assiste não ocupa vaga. Encontro marcado para sábado à noite ou domingo continua de pé, e ela o cita na despedida.
- Uma conversa que continua outra vem antes do passeio antigo da mesma pessoa. Por isso, a partir da semana 5, a janela da Nara pode aparecer antes do passeio dela no Aterro.
- O caminho sai do estado do jogo, sem sorteio: carregar não muda quem aparece. A viagem obrigatória nunca tem encontro.
- A página falava em no máximo duas pessoas por tarde. O pedido não repetiu isso, e o mapa de hoje já mostra mais. Não pus esse teto.

## Encaixes

Cumprido: roupa nova da Nina e uniformes em cena (`encaixes.md`, linha 272).

Para outras frentes:

- **Mapa (arte):** falta `game/images/mapa/lugares/padaria.png`. Até lá, a padaria usa o bloco simples. O pé fica em (340, 860), e o desenho precisa ser baixo, com altura de até 45% da largura. Mais alto, o balão de quem está lá cobre a etiqueta do Centro Comunitário. Com o desenho, o nome no mapa é só "Padaria".
- **Catálogo (coordenação):** `category()` em `tools/build_full_catalog.py` não conhece `evolucao/gente/`, e as imagens caem em "other".
- **Guia visual (coordenação):** incluir a roupa da Nina, os uniformes, a padaria e o campo na lista de figurinos e no guia.
- **Junção com a ladeira (3H):** ela também mexe em `lugar_titulo.rpy` e `evo_lugar_titulo.rpy`. Ao juntar, o teste passa a esperar `{"ladeira", "campo"}`.
- **Falas:** revisão por outro modelo antes da junção.
- **Tradução:** [textos novos](textos-novos.md).

## Provas

Rodada final em 31/12/2026, com o código da `main` até `78fcbeb3` (depois dela só vieram anotações e uma ferramenta do catálogo):

| Verificação | Antes | Depois |
|---|---|---|
| `evo_gente` (suíte nova) | não existia | 56 de 56 |
| `convivencia` | 26 de 34 com os encontros novos | 34 de 34 |
| `mapa_convites`, `mapa_presenca`, `evo_lugar_chegada`, `cidade_aberta`, `favores` | | 13, 19, 27, 6 e 7, todos passam |
| `evo_lugar_titulo` | 16 de 17 com o campo | 17 de 17 |
| `evo_corporativo` (veio da `main`) | | 46 de 46 |
| Autopiloto do Corporativo | | 2 partidas até o epílogo, 0 erros |
| Lint | limpo | limpo |
| Python (`tools/test_*.py`) | | 70 módulos passam, 7 falham |

Rodadas na base anterior (`10a7d191`), sem repetir depois da última junção, que só trouxe o Corporativo:

- `campeonato` 28, `planos_g2` 34, `cidade_viva` 33, `fachadas_transporte` 144, `agenda_semanal` 61, `evo_emotes_encaixe` 1, `correspondencia` 20, `encontros_semana7` 44 e `joice` 11. Todos passaram.
- Autopiloto da Saúde e da Startup: 2 partidas cada, até o epílogo, 0 erros.

Sobre as falhas:

- As 8 da `convivencia` e a 1 da `evo_lugar_titulo` eram teste vencido: a agenda ganhou encontros e o campo tem letreiro sem estar no mapa. Atualizei os testes.
- `test_fusoes` apontou defeito meu, gente dobrada nas passagens do jogo. Corrigido em `05c849c7`.
- As 7 do Python são só falta de `docs/arte`, `docs/catalogo` e `docs/validacao` nesta worktree: `test_catalog_preservation`, `test_catalogo_extras_manifest`, `test_harmonizacao`, `test_interiores_integracao`, `test_localizacao`, `test_revisao_rayane_italo` e `test_varal_serie`.
- As capturas do mapa mostraram outro defeito meu: o nome da República cobria o da padaria. Mudei a padaria de lugar e rodei de novo as suítes de mapa.
- Numa das rodadas finais, um caso do jogo na `evo_gente` estourou 25 s com a máquina cheia. A cena avançava; cada foto da suíte é que levava quase 2 s. Reduzi as fotos, sem mexer no limite, e os casos caíram de uns 40 s para 10 s.
- `test_full_catalog` não rodou, como manda o pedido.

`evo_gente` cobre salvar no meio, voltar a fala, ninguém conhecido antes da hora, limite de encontros, vagas, convites, jogo com e sem o jogador em campo e partida sem o pedido.

## Um erro de processo

Entre 03:52 e 04:07 duas execuções minhas do Ren'Py podem ter rodado juntas, contra a regra de uma por vez. Cancelei as senhas extras e passei a rodar tudo em uma sequência só.

## Commits

`57fd6b15` conversas e padaria · `041d51d2` caminho · `51e3df3f` junção com a arte · `230e73f5` campeonato · `05c849c7` passagens do jogo · `ed0ea1c3` testes · `76764138` e `5ce92bd3`, teste da Nara · `4ae5b212` junção com o Corporativo · `222d139c` padaria no mapa · fotos da suíte e este relatório, nos dois últimos.

`57fd6b15` sozinho cita labels que só chegam em `230e73f5`; junte a branch inteira.

## Capturas

Ficam em `X:/dev-tmp/requirements-whisper/evolucao/gente-historia/capturas/` até a revisão. As folhas `_fimA`, `_fimB`, `_fimC` e `_vista` são as mais novas. Não há esboço próprio desta frente em `referencias/`; comparei com `gente-da-cidade.html`.
