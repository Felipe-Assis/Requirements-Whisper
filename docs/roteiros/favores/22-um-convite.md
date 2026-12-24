# Um convite

**História opcional implementada nas três rotas.** Identificador: `convite_joice`. Regras em `game/logic/namoro.rpy`, textos variáveis em `game/data/namoro.rpy`, cenas em `game/story/favores/22_um_convite.rpy`, tela em `game/scripts/mechanics/encontro_convite.rpy`.

Um encontro com Joice, marcado pelo celular. Não aparece no mapa e não disputa o tempo livre: acontece no fim de semana, entre a noite de sexta e a segunda seguinte.

## Quando abre

Com **10 de afinidade** com Joice, em qualquer semana. O topo da conversa com ela mostra quanto falta; ao chegar a 10, vira o botão do convite. Na primeira vez o jogo também oferece no fim da semana, e há uma última ocasião antes do epílogo.

De onde vêm os pontos, sempre uma vez por acontecimento:

| Fonte | Pontos |
|---|---:|
| Assunto terminado no celular | 1 (um por cena) |
| Encontro da semana | 0,5 |
| Etapa de favor com ela, inclusive as visitas ao gato do jardim | 0,5 |
| Favor com ela concluído | 0,5 |
| História do estágio contada a ela | 0,5 |
| Caneta emprestada | 0,5 |

As quatro últimas são novas. Uma partida salva antes disso recebe, ao carregar, o que já viveu.

Afinidade no fim de cada semana, medida com o piloto na campanha inteira (`RW_AUTOPILOTO_JOICE` = conversas por semana):

| Rota e jogador | S1 | S2 | S3 | S4 | S5 | Chega a 10 |
|---|---:|---:|---:|---:|---:|---|
| Saúde, todas as conversas | 4 | 7 | 9,5 | 10 | 10 | semana 4 |
| Startup, todas as conversas | 5 | 7 | 9,5 | 10 | 10 | semana 4 |
| Corporativo, todas as conversas | 5 | 7 | 9,5 | 10 | 10 | semana 4 |
| Saúde, uma conversa por semana | 2 | 4 | 6,5 | 10 | 10 | semana 4 |
| Startup, uma conversa por semana | 2 | 4 | 6,5 | 9,5 | 10 | semana 5 |
| Corporativo, uma conversa por semana | 2 | 4 | 6,5 | 9,5 | 10 | semana 5 |

O piloto também vai aos encontros e aceita favores com ela. Antes das quatro fontes novas, quem fazia tudo só chegava a 10 na semana 5, nas três rotas.

## O que o histórico muda

| Parte | Regra |
|---|---|
| Programas | Praça e orla existem sempre. Meia hora sem luz abre a orla à noite; cineclube ou retrato, o cinema; versões ou visita à casa, a tarde na casa dela; página, concurso ou campus, a galeria |
| O que levar | Vela, caneta, lápis da cor escolhida, fotos, bilhete ou sopa, só se a história existiu |
| Lembranças | Ela cita duas coisas que aconteceram, da mais marcante para a mais leve. São 17, e nenhuma aparece sem ter sido vivida |
| Pendência | Favor parado há duas semanas, convite recusado ou sumiço entram na conversa e podem ser reparados ali |
| Clima | 60 pontos do histórico e 40 do dia. A partir de 60, perto; de 35, leve; abaixo, calma. Muda as falas do fim e a ilustração |

## Como termina

Quem joga escolhe entre namorar, mais um encontro e amizade. Joice também decide: aceita com 60 pontos (40 no segundo encontro) e, sem história suficiente, propõe ir com calma. Cabem dois encontros por partida. Nenhum desfecho tira pontos, e o namoro não entra no ranking.

Namorando: Joice abre a lista de contatos com moldura rosa, coração e “juntos desde a semana N”; o coração aparece no chat; o desenho dela vai para a parede do quarto ou para a mochila; Rafa e uma pessoa da equipe reagem; ela manda bom dia e apoio antes da entrega; os encontros das semanas 7 e 8 ganham um trecho; há uma conquista e um final próprios.

## Testes

Suíte `namoro`: abertura em 10 e não em 9,5, choque de horário com a copa, pontos sem repetição, três históricos com encontros diferentes, os três desfechos, namoro nas três rotas, celular e save sem os campos novos.

## Cenas

Fonte: [game/story/favores/22_um_convite.rpy](../../../game/story/favores/22_um_convite.rpy)
<!-- story-docs:begin game/story/favores/22_um_convite.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `encontro_oferecer` · linha 44 | Convidar [NOME_JOICE] para um encontro | `call screen encontro_convite(chamada=True)`; `call mensagem_recebida_entrada("joice") from _encontro_resposta` |
| `encontro_oferecer` · linha 58 | Deixar para outra hora | Resposta: "{i}Você guarda o celular. O convite continua na conversa com ela, para quando der vontade.{/i}" |
| `encontro_joice` · `else` · linha 122 | Posso arrumar uma, se ajudar. | `encontro_somar(2)` |
| `encontro_joice` · `else` · linha 125 | Eu também não tenho nenhuma. | `encontro_somar(2)` |
| `encontro_joice` · linha 153 | Quero namorar você. | `ej_fim = "namoro" if ej_aceita else "calma" if ej_outra else "amizade"` |
| `encontro_joice` · `visível se ej_outra` · linha 155 | Quero mais um encontro. Vamos com calma. | `ej_fim = "mais_um"` |
| `encontro_joice` · linha 157 | Gosto de ser seu par de amizade. | `ej_fim = "par"` |
| `encontro_sim` · linha 285 | A gente pode treinar. | Resposta: joice "Com régua, se precisar." |
| `encontro_sim` · linha 287 | Para mim, ficou no lugar certo. | Resposta: joice "Ai. Essa eu vou ter que desenhar." |
| `namoro_bom_dia` · linha 318 | Bom dia. E servia bem? | Resposta: joice "(mensagem) Servia sim. Fiquei com inveja 😂 Vai, toma café. Café de verdade, não vale só o cheiro" |
| `namoro_bom_dia` · linha 320 | Bom dia. Dormi pensando em você. | Resposta: joice "(mensagem) Para, que eu tô no ônibus e fiquei rindo sozinha 😅 A moça do lado sorriu tb. Agora é de nós três" |
| `namoro_bom_dia` · linha 327 | É a [NOME_JOICE]. | Resposta: npc_roommate "Pô, finalmente! Eu já estava escrevendo o discurso. Tem duas páginas." |
| `namoro_bom_dia` · linha 329 | É um meme da [NOME_JOICE]. | Resposta: npc_roommate "Os dois! Que fase boa. Chama ela para o jantar, mas avisa que a panela é uma só." |
| `namoro_equipe` · linha 358 | Contar que você está namorando a [NOME_JOICE] | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `namoro_equipe` · linha 360 | Dizer que a semana foi boa, e que ela tem nome | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `namoro_apoio_entrega` · linha 382 | Como você sabe? | Resposta: joice "(mensagem) Pq eu tô encarando o tecido dobrado 😅 Fecha o olho 1 min. Eu fecho daqui tb" |
| `namoro_apoio_entrega` · linha 384 | Estou com medo de dar errado. | Resposta: joice "(mensagem) Se der errado, vc conserta e me conta. Se der certo, me conta tb. Eu fico nas duas 💛" |
| `namoro_palmeiras` · linha 399 | Dar a mão antes de responder | Resposta: joice "Isso foi um sim muito bem desenhado." |
| `namoro_palmeiras` · linha 401 | Pode. Eu gosto que você pergunte. | Resposta: joice "Então eu vou perguntar até a gente ficar velhinho. Pera. Falei alto?" |
| `namoro_brinde` · linha 408 | A quem respondeu 'topo'. | Resposta: joice "Eu digitei 'topo' em meio segundo. Depois fingi que tinha pensado." |
| `namoro_brinde` · linha 410 | À linha torta do seu desenho. | Resposta: joice "À linha torta! Que ela nunca seja consertada." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 15 | `encontro_do_fim_de_semana` | `if encontro_situacao() == "pode" and not encontro_avisado` |
| 18 | `encontro_do_fim_de_semana` | `if encontro_marcado` |
| 20 | `encontro_do_fim_de_semana` | `elif namorando()` |
| 27 | `encontro_antes_do_fim` | `if encontro_situacao() == "pode"` |
| 29 | `encontro_antes_do_fim` | `if encontro_marcado` |
| 41 | `encontro_oferecer` | `if encontros_feitos` |
| 48 | `encontro_oferecer` | `if encontro_marcado` |
| 51 | `encontro_oferecer` | `if encontros_feitos` |
| 53 | `encontro_oferecer` | `else` |
| 56 | `encontro_oferecer` | `else` |
| 80 | `encontro_joice` | `if caneta_emprestada_para == "joice"` |
| 84 | `encontro_joice` | `if ej["objeto"] == "lapis"` |
| 92 | `encontro_joice` | `while ej_n < len(ej_lembrancas)` |
| 95 | `encontro_joice` | `if ej_n == 0` |
| 107 | `encontro_joice` | `if ej_pendencia` |
| 113 | `encontro_joice` | `if ENCONTRO_REPARAR[ej_escolha][3]` |
| 118 | `encontro_joice` | `else` |
| 136 | `encontro_joice` | `if ej_clima != "calma" and cg_disponivel(ej_cg)` |
| 145 | `encontro_joice` | `else` |
| 159 | `encontro_joice` | `if ej_fim == "namoro"` |
| 161 | `encontro_joice` | `elif ej_fim == "calma"` |
| 165 | `encontro_joice` | `elif ej_fim == "amizade"` |
| 169 | `encontro_joice` | `elif ej_fim == "mais_um"` |
| 173 | `encontro_joice` | `else` |
| 178 | `encontro_joice` | `if ej_fim == "namoro"` |
| 180 | `encontro_joice` | `if favor_item_destino("convite_desenho", "quarto")` |
| 182 | `encontro_joice` | `else` |
| 202 | `encontro_lugar` | `if programa == "praca"` |
| 203 | `encontro_lugar` | `if game_hour < 12` |
| 205 | `encontro_lugar` | `else` |
| 208 | `encontro_lugar` | `elif programa == "orla"` |
| 211 | `encontro_lugar` | `elif programa == "orla_noite"` |
| 214 | `encontro_lugar` | `elif programa == "cinema"` |
| 217 | `encontro_lugar` | `elif programa == "casa"` |
| 220 | `encontro_lugar` | `else` |
| 227 | `encontro_chegada` | `if programa == "praca"` |
| 230 | `encontro_chegada` | `elif programa == "orla"` |
| 233 | `encontro_chegada` | `elif programa == "orla_noite"` |
| 236 | `encontro_chegada` | `elif programa == "cinema"` |
| 239 | `encontro_chegada` | `elif programa == "casa"` |
| 242 | `encontro_chegada` | `else` |
| 245 | `encontro_chegada` | `if encontros_feitos` |
| 247 | `encontro_chegada` | `elif encontro_historico() < 15` |
| 255 | `encontro_atividade` | `if programa == "cinema"` |
| 262 | `encontro_atividade` | `else` |
| 278 | `encontro_sim` | `if cg_disponivel(es_cg)` |
| 297 | `namoro_fim_de_semana` | `if semana == 7 and "entrega" not in namoro_reacoes_vistas` |
| 299 | `namoro_fim_de_semana` | `elif "bom_dia" not in namoro_reacoes_vistas` |
| 301 | `namoro_fim_de_semana` | `elif "equipe" not in namoro_reacoes_vistas` |
| 345 | `namoro_equipe` | `if ne_rota == "saude"` |
| 348 | `namoro_equipe` | `elif ne_rota == "startup"` |
| 351 | `namoro_equipe` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 38 | `scene bg quarto_noite` |
| 50 | `show joice portrait at retrato_remoto` |
| 60 | `scene black` |
| 141 | `$ cg_mostrar(ej_cg)` |
| 188 | `scene black` |
| 204 | `scene bg favor_praca_manha` |
| 206 | `scene bg favor_praca_tarde` |
| 209 | `scene bg favor_orla_tarde` |
| 212 | `scene bg favor_orla_noite` |
| 215 | `scene bg favor_cine_foyer` |
| 218 | `scene bg joice_casa_tarde` |
| 221 | `scene bg favor_galeria_corredor` |
| 258 | `scene bg favor_cine_sala_escura` |
| 281 | `$ cg_mostrar(es_cg)` |
| 311 | `scene bg quarto_manha` |
| 315 | `show joice portrait at retrato_remoto` |
| 323 | `show npc_roommate base_positive at center_zoom` |
| 332 | `scene black` |
| 346 | `scene bg escritorio_interior_tarde_ocupado` |
| 347 | `show developer_requirements neutral at sa_lugar(right_zoom)` |
| 349 | `scene bg startup_coworking_tarde` |
| 350 | `show st_mentora neutral at st_lugar("perto")` |
| 352 | `scene bg compasso_escritorio_tarde_ocupado` |
| 353 | `show co_mentora neutral at corp_pos(1180, 0.62)` |
| 364 | `scene black` |
| 375 | `scene bg quarto_noite` |
| 379 | `show joice portrait at retrato_remoto` |
| 389 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 17 | `encontro_do_fim_de_semana` | `call encontro_oferecer from _encontro_oferecer_semana` |
| 19 | `encontro_do_fim_de_semana` | `call encontro_joice from _encontro_joice_semana` |
| 21 | `encontro_do_fim_de_semana` | `call namoro_fim_de_semana(semana) from _namoro_fim_de_semana` |
| 28 | `encontro_antes_do_fim` | `call encontro_oferecer from _encontro_oferecer_fim` |
| 30 | `encontro_antes_do_fim` | `call encontro_joice from _encontro_joice_fim` |
| 46 | `encontro_oferecer` | `call screen encontro_convite(chamada=True)` |
| 49 | `encontro_oferecer` | `call mensagem_recebida_entrada("joice") from _encontro_resposta` |
| 77 | `encontro_joice` | `call encontro_lugar(ej["programa"], ej_roupa) from _encontro_lugar_chegada` |
| 78 | `encontro_joice` | `call encontro_chegada(ej["programa"]) from _encontro_chegada` |
| 100 | `encontro_joice` | `call encontro_responder(ej_respostas) from _encontro_responder_lembranca` |
| 130 | `encontro_joice` | `call encontro_atividade(ej["programa"], ej_roupa) from _encontro_atividade` |
| 160 | `encontro_joice` | `call encontro_sim(ej_roupa) from _encontro_sim` |
| 267 | `encontro_atividade` | `call encontro_responder(ea_respostas) from _encontro_responder_atividade` |
| 298 | `namoro_fim_de_semana` | `call namoro_apoio_entrega from _namoro_apoio_entrega` |
| 300 | `namoro_fim_de_semana` | `call namoro_bom_dia from _namoro_bom_dia` |
| 302 | `namoro_fim_de_semana` | `call namoro_equipe from _namoro_equipe` |
| 314 | `namoro_bom_dia` | `call mensagem_recebida_entrada("joice") from _namoro_bom_dia_mensagem` |
| 356 | `namoro_equipe` | `call finais_fala(ne_rota, ne_a) from _namoro_equipe_a` |
| 362 | `namoro_equipe` | `call finais_pose_feliz(ne_rota) from _namoro_equipe_pose` |
| 363 | `namoro_equipe` | `call finais_fala(ne_rota, ne_b) from _namoro_equipe_b` |
| 378 | `namoro_apoio_entrega` | `call mensagem_recebida_entrada("joice") from _namoro_apoio_mensagem` |

</details>

<!-- story-docs:end -->
