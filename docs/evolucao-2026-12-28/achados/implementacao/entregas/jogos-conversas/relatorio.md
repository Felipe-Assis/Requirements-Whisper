# As conversas dos joguinhos (C15 e C17)

Modelo Claude Opus 5.6, esforço high, configurados pelo Orca (`ctx_2c8f63127b25`). Branch `evo/jogos-conversas`, commits locais, sem push.

## O que entrou
| Parte | Onde | Quando aparece |
|---|---|---|
| Rafa e a louça, uma fala por nível e uma para quem nunca jogou | `game/story/jogos/rafa_louca.rpy`, na cozinha da república | Semanas 4 a 8. A conversa pendente leva o Rafa para a cozinha; na semana 5 o banco da praça vem primeiro |
| O 720 é do primo, e a volta dele | mesmo arquivo | `louca_sabe_leo` no nível 4, no copo da primeira conversa ou na semana 7. `leo_revanche` é fixado na virada da semana 6 |
| Mateus, Michelle, Seu Ivo, Joana, Otávio, Jorge, Ingrid e Edson | `game/story/jogos/papos.rpy` | Uma linha de `call` no fim da conversa que já existia |
| Davi, Seu Ivo e Joana por mensagem | `game/story/jogos/recados.rpy` | No fim da semana, no máximo uma mensagem de jogo por semana, contando os convites |
| Joice e a cola | `joice.rpy` e a entrada `jogos_joice` em `game/data/recados_semanais.rpy` | No Papo, na virada da semana 7 ou no começo do tempo livre da 8, com "Ler agora" e "Depois" |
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
- **Limite de três conversas por semana (2C):** sem lugar, a mensagem de jogo não vem naquela virada e tenta de novo na seguinte. Seu Ivo e Joana passam na frente, porque a revelação só cabe até a semana 7. Depois vem Davi, que pode chegar da virada da 5 à da 7. Joice fica por último e pode esperar a 8.
- **Joice duas vezes na mesma semana:** a rodada 10 permite, dentro das três. A conferência de `evo_mensagens.rpy` ganhou essa exceção.
- **Joice lida só na semana 8:** a resposta passa a ser "Só vi agora! Ainda dá pra jogar uma?", e ela ainda joga.
- **Horários:** as mensagens da virada ficam sem hora no Papo, porque o relógio do jogo ainda marca o fim da cena anterior. O relógio não muda, e o celular aberto na virada também não mostra a hora no topo.
- **Textos que escrevi:** as respostas de César, Davi e Kauã, uma segunda ou terceira resposta para Seu Ivo e Joana, e as variações de Rafa quando a conversa chega atrasada. Vale a leitura do dono em voz alta.

## Encaixes
Pedidos cumpridos: `encaixes.md`, convites e pontos de entrada da 2G (`jogos_segredo`, `jogos_fixar_revanche`, `jogos_partida`, `joguinhos_abrir(pausa=True)`) e Jorge e Ingrid, que eram da 3C.

Fica para outras frentes:
- **3D:** `jogos_epilogo` e `jogos_fim_rafa`, em `epilogo_vivo.rpy`.
- **`evo/gente-historia`:** mexe no mesmo trecho de `convivencia_encontro`. O conflito é uma linha: manter o `if cv_id != "rafa_cozinha"` na despedida.
- **Dono dos fatos:** `fatos.json` não tem os fatos 1 a 7 da rodada 9 (apelidos, duplas e o recorde no papel). Não mexi no arquivo.
- **Coordenação:** extração dos textos em `textos-para-traducao.tsv`.

## Prova
Rodada da primeira entrega, em 31/12, sobre `2e2afaa2`, já com a main de `74254d6c`. A main avançou depois só em documentos.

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
- Conferência das correções pela revisão independente.

## Revisão do Astra (`rev-jogos-conversas.md`)
| Achado | Commit | Teste |
|---|---|---|
| Duas mensagens de jogo na mesma semana | `b047793d` | `quem_ouve_o_que` |
| Revelação perdida para o convite de Joice, sem ler depois | `1e44e8c1` | `quem_ouve_o_que`, `joice_frescobol_e_depois`, `joice_ler_depois`, `joice_adiada_para_a_oito` |
| Rafa e o placar 900 contra 910, com empate | `ab48504a` | `placar_na_semana_oito`, `empate_na_semana_sete` |
| Joana sem dizer NO DOBRO | `46e69468` | `papos_uma_vez` |
| Hora errada nas mensagens da virada | `04439c0e` | `recados_guardados`, `joice_ler_depois` |
| Colega fala da peça sem jogo à vista | `a2cfde71` | `pausa_do_trabalho` |
| Seu Ivo "em primeiro" para quem já passou dele | `cbdc9354` | `ivo_na_lista` |

**Prova em 31/12 sobre `cbdc9354`:** lint limpo e `jogos_conversas` com 65 de 65. Com os mesmos testes sobre o código revisado (`cda2fdba`), 20 dos 65 falham, com pelo menos uma falha em cada achado.

**Achado durante a correção:** responder pelo Papo dá um ponto de amizade, e conversa de jogo não pode dar. O convite de Joice ficou de fora. Os convites de jogo da 2C continuam dando o ponto, como qualquer mensagem do Papo; não mexi neles.

A suíte `jogos_conversas_capturas` não foi repetida depois da revisão, nem as largas.

Arquivos de outras frentes tocados: `recados_semanais.rpy` (a entrada `jogos_joice`, `recados_tem_jogo` e a escolha entre "Bora" e "Peraí que eu baixo"), `conversas.rpy` (`papo_sem_hora`), `chat_roteiro.rpy` (responder ao convite de Joice não dá amizade), `chat_screen.rpy` (a hora no topo), uma linha em `celular_home.rpy` e uma em `intermissao_fluxo.rpy`, e a conferência de `evo_mensagens.rpy`. A suíte de capturas perdeu o caso da Joice, porque a cena agora é o Papo; as duas imagens dela saem de `jogos_conversas`.

## Commits
`77eaaeb4`, `05a61e89`, `92cdc406`, `d8fd7520`, `dc0dcb40` (junção com a main de `74254d6c`), `2e2afaa2` e `cda2fdba`. Depois da revisão, `032397b3` (junção com a main), os sete da tabela acima e o deste relatório.
