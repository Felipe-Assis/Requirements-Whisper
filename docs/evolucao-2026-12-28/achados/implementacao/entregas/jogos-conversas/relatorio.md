# As conversas dos joguinhos (C15 e C17)

Modelo Claude Opus 5.6, esforço high, configurados pelo Orca (`ctx_2c8f63127b25`). Branch `evo/jogos-conversas`, commits locais, sem push.

## O que entrou
| Parte | Onde | Quando aparece |
|---|---|---|
| Rafa e a louça, uma fala por nível e uma para quem nunca jogou | `game/story/jogos/rafa_louca.rpy`, na cozinha da república | Semanas 4 a 8. A conversa pendente leva o Rafa para a cozinha; na semana 5 o banco da praça vem primeiro |
| O 720 é do primo, e a volta dele | mesmo arquivo | `louca_sabe_leo` no nível 4, no copo da primeira conversa ou na semana 7. `leo_revanche` é fixado na virada da semana 6 |
| Mateus, Michelle, Seu Ivo, Joana, Otávio, Jorge, Ingrid e Edson | `game/story/jogos/papos.rpy` | Uma linha de `call` no fim da conversa que já existia |
| Davi, Seu Ivo e Joana por mensagem, Joice e a cola | `game/story/jogos/recados.rpy` e `joice.rpy` | No fim da semana, no máximo uma mensagem de jogo por semana |
| Pilha bonita, pombo na janela, comentário da partida e a confissão no encontro | `joice.rpy` e `game/data/namoro.rpy` | Semanas 4 e 5, encontro seguinte à partida e encontro do namoro |
| Uma rodada gasta a pausa | `game/story/jogos/pausa.rpy` | Em "Descansar", para quem já tem algum jogo. Mesmo tempo e mesma energia do descanso |
| César, Davi e Kauã | `pausa.rpy` | Na pausa das semanas 5, 6 e 5, só para quem já jogou a louça |
| Quem jogou frescobol com você comenta | `papos.rpy` | Uma vez, antes da próxima conversa com a pessoa |

As condições ficam em `game/logic/jogos_conversas.rpy`. `jogos_conversas` guarda o que já foi dito. Nada dá amizade, registro ou conquista.

## Decisões
- **Quem não joga:** ninguém comenta que a pessoa não jogou. Os papos falam do jogo de quem está falando.
- **Rafa na semana 7:** depois da volta do primo, as conversas dos níveis 4 e 5 não aparecem, porque nelas o Rafa ainda estaria surpreso com o 720.
- **Primo Léo:** a primeira menção diz "Léo, meu primo". O camisa 8 da copa é outra pessoa.
- **"Ontem" saiu dos comentários de partida:** a conversa pode acontecer dias depois.
- **Limite de três conversas por semana (2C):** `jogos_recado_da_semana` consulta `recados_cabe`. Sem lugar, a mensagem de jogo não vem. Davi, Seu Ivo e Joana não começam duas conversas na mesma semana. Joice pode começar duas na semana 7, como diz o texto aprovado, desde que caibam nas três. Para quem namora, o convite vem na noite seguinte à do apoio.
- **Horários:** as mensagens são domingo à noite ou de manhã, sem hora, porque o relógio do jogo ainda marca o fim da cena anterior.
- **Textos que escrevi:** as respostas de César, Davi e Kauã, uma segunda ou terceira resposta para Seu Ivo e Joana, e as variações de Rafa quando a conversa chega atrasada. Vale a leitura do dono em voz alta.

## Encaixes
Pedidos cumpridos: `encaixes.md`, convites e pontos de entrada da 2G (`jogos_segredo`, `jogos_fixar_revanche`, `jogos_partida`, `joguinhos_abrir(pausa=True)`) e Jorge e Ingrid, que eram da 3C.

Fica para outras frentes:
- **3D:** `jogos_epilogo` e `jogos_fim_rafa`, em `epilogo_vivo.rpy`.
- **`evo/gente-historia`:** mexe no mesmo trecho de `convivencia_encontro`. O conflito é uma linha: manter o `if cv_id != "rafa_cozinha"` na despedida.
- **Dono dos fatos:** `fatos.json` não tem os fatos 1 a 7 da rodada 9 (apelidos, duplas e o recorde no papel). Não mexi no arquivo.
- **Coordenação:** extração dos textos em `textos-para-traducao.tsv`.

## Prova
Rodada final em 31/12 sobre `2e2afaa2`, já com a main de `74254d6c`. A main avançou depois só em documentos.

| Verificação | Resultado |
|---|---|
| lint | limpo |
| `jogos_conversas` | 52 de 52. A primeira rodada tinha 4 falhas, todas do próprio teste |
| `jogos_conversas_capturas` | 22 de 22, 44 imagens olhadas, letra normal e Texto maior |

`jogos_conversas` cobre sem jogar, nível 1 e nível 5 nas três rotas, revanche aceita, recusada e esquecida, salvar no meio, carregar e voltar a fala (também em Só o texto e em Texto maior), uma mensagem de jogo por semana e a semana já cheia. Nas capturas o relógio aparece porque a suíte abre a cena direto; no jogo, `jogos_fim_de_semana` o esconde.

**Python:** todos os `tools/test_*.py`, menos `test_full_catalog`, sobre a main junta. Falham sete, só por arquivo ausente em `docs/arte`, `docs/catalogo` ou `docs/validacao`: `test_catalog_preservation`, `test_catalogo_extras_manifest`, `test_harmonizacao`, `test_interiores_integracao`, `test_localizacao`, `test_revisao_rayane_italo` e `test_varal_serie`.

**Rodado antes de juntar a 2C e a 3C, vale só como indício:** `evo_jogos` 33 de 33, `joice` 11 de 11, `namoro` 33 de 33, `evo_conversas` 7 de 7. O autopiloto chegou ao epílogo sem erro em `corporativo:primeira`, `saude:primeira` e `saude:aleatorio:2`.

**Defeitos achados e corrigidos aqui:**
- A conversa gastava o assunto antes de a visita contar, e o Rafa podia aparecer na praça na mesma semana. A visita agora conta no começo da cena.
- Rafa falava ao telefone durante a conversa na cozinha, e Seu Ivo e Joana apareciam sem retrato nas mensagens.
- `intermissoes` tinha duas falhas (45 passaram), porque a mensagem do Davi passou a chegar na semana 5 da Startup. O teste foi ajustado e **ainda não foi repetido**.

## Suítes largas para a junção
| Suíte | Motivo |
|---|---|
| `intermissoes` | Confirmar o ajuste acima; a pausa e a virada da semana mudaram |
| `convivencia`, `planos_g2`, `jogos_convivencia` | A visita `rafa_cozinha` é nova, e a despedida de `convivencia_encontro` ganhou uma condição |
| `evo_mensagens`, `evo_conversas`, `joice_celular` | As mensagens de jogo entram no limite de três por semana |
| `joice`, `namoro`, `encontros_semana7` | Três chamadas em `joice.rpy`, uma lembrança nova no encontro e a noite do apoio na semana 7 |
| `evo_jogos`, `evo_retomada`, `autosave_marcos` | Partida na pausa e a conversa antes do autosave da semana |
| `evo_tempo_livre_corporativo` | Chamadas em `s06` e `s07`, que a 3C também editou |
| `evo_emotes`, `evo_celular`, `rede` | Linhas dos catálogos mudaram, retratos novos no Papo e a ordem da parada da semana 7 |
| Autopiloto: `startup:primeira`, `startup:aleatorio:1`, `corporativo:ultima` | Não rodaram aqui. A Startup ainda não tem percurso completo com esta frente |

## Pendências
- Não há arte da pia cheia na semana 8: o fundo mostra a cozinha comum.
- Os textos que escrevi esperam a leitura do dono.
- Revisão independente do código.

## Commits
`77eaaeb4`, `05a61e89`, `92cdc406`, `d8fd7520`, `dc0dcb40` (junção com a main de `74254d6c`), `2e2afaa2` e o deste relatório.
