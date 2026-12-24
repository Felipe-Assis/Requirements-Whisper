# Um convite

**História opcional implementada nas três rotas.** Identificador: `convite_joice`. Regras em `game/logic/namoro.rpy`, textos variáveis em `game/data/namoro.rpy`, cenas em `game/story/favores/22_um_convite.rpy`, tela em `game/scripts/mechanics/encontro_convite.rpy`.

Um encontro com Joice, marcado pelo celular. Não aparece no mapa e não disputa o tempo livre: acontece no fim de semana, entre a noite de sexta e a segunda seguinte.

## Quando abre

Com **10 de afinidade** com Joice, em qualquer semana. O topo da conversa com ela mostra quanto falta; ao chegar a 10, vira o botão do convite. Na primeira vez o jogo também oferece no fim da semana, e há uma última ocasião antes do desfecho. Se o primeiro encontro ficar para essa hora e terminar pedindo mais um, o segundo é oferecido em seguida, ainda antes do desfecho.

Com Joice indisponível, a conversa abre só para reler e o convite não aparece.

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
| O que levar | Vela, caneta, lápis da cor escolhida, fotos, bilhete ou sopa, só se a história existiu. O pote de sopa vale mesmo se Joice não foi à cozinha |
| Lembranças | Ela cita duas coisas que aconteceram, da mais marcante para a mais leve. São 17, e nenhuma aparece sem ter sido vivida |
| Pendência | Favor parado há duas semanas, convite recusado ou sumiço entram na conversa e podem ser reparados ali |
| Clima | 60 pontos do histórico e 40 do dia. A partir de 60, perto; de 35, leve; abaixo, calma. Muda as falas do fim e a ilustração |

**A conta da sopa** entra em pontos, histórico, pendências e lembranças só se Joice esteve em alguma das visitas (`sopa_com_joice()`). Sem ela, ainda dá para chegar a 10 de afinidade e a 60 de histórico. Medido com o piloto nas três rotas: com uma conversa por semana no celular, os dois chegam na semana 6; sem nenhuma conversa, na semana 8, a tempo da última ocasião para o convite.

## Como termina

Quem joga escolhe entre namorar, mais um encontro e amizade. Joice também decide: aceita com 60 pontos (40 no segundo encontro) e, sem história suficiente, propõe ir com calma. Cabem dois encontros por partida. Nenhum desfecho tira pontos, e o namoro não entra no ranking.

Namorando: Joice abre a lista de contatos com moldura rosa, coração e “juntos desde a semana N”; o coração aparece no chat; o desenho dela vai para a parede do quarto ou para a mochila; Rafa e uma pessoa da equipe reagem; ela manda bom dia e apoio antes da entrega, inclusive a quem começa a namorar na semana 7, e essas mensagens ficam na conversa do celular; os encontros das semanas 7 e 8 ganham um trecho; há uma conquista e um final próprios.

## Testes

Suíte `namoro_alcance`: campanha inteira nas três rotas, com a sopa feita sem Joice e sem conversas, até o namoro. Suíte `namoro`: abertura em 10 e não em 9,5, choque de horário com a copa, pontos sem repetição, três históricos com encontros diferentes, os três desfechos, namoro nas três rotas, segundo encontro na última ocasião, apoio de quem começa na semana 7, conversa só para leitura, celular e save sem os campos novos.

## Cenas

Fonte: [game/story/favores/22_um_convite.rpy](../../../game/story/favores/22_um_convite.rpy)
<!-- story-docs:begin game/story/favores/22_um_convite.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `encontro_oferecer` · linha 55 | Convidar [NOME_JOICE] para um encontro | `call screen encontro_convite(chamada=True)`; `call mensagem_recebida_entrada("joice") from _encontro_resposta`; `call encontro_adiar(ultima) from _encontro_adiar_tela` |
| `encontro_oferecer` · linha 69 | Deixar para outra hora | `call encontro_adiar(ultima) from _encontro_adiar_menu` |
| `encontro_joice` · `else` · linha 140 | Posso arrumar uma, se ajudar. | `encontro_somar(2)` |
| `encontro_joice` · `else` · linha 143 | Eu também não tenho nenhuma. | `encontro_somar(2)` |
| `encontro_joice` · linha 174 | Quero namorar você. | `ej_fim = "namoro" if ej_aceita else "calma" if ej_outra else "amizade"` |
| `encontro_joice` · `visível se ej_outra` · linha 176 | Quero mais um encontro. Vamos com calma. | `ej_fim = "mais_um"` |
| `encontro_joice` · linha 178 | Gosto de ser seu par de amizade. | `ej_fim = "par"` |
| `encontro_sim` · linha 313 | A gente pode treinar. | Resposta: joice "Com régua, se precisar." |
| `encontro_sim` · linha 315 | Para mim, ficou no lugar certo. | Resposta: joice "Ai. Essa eu vou ter que desenhar." |
| `namoro_bom_dia` · linha 355 | Bom dia. E servia bem? | `namoro_mensagem(_("Bom dia. E servia bem?"))` |
| `namoro_bom_dia` · linha 358 | Bom dia. Dormi pensando em você. | `namoro_mensagem(_("Bom dia. Dormi pensando em você."))` |
| `namoro_bom_dia` · linha 367 | É a [NOME_JOICE]. | Resposta: npc_roommate "Pô, finalmente! Eu já estava escrevendo o discurso. Tem duas páginas." |
| `namoro_bom_dia` · linha 369 | É um meme da [NOME_JOICE]. | Resposta: npc_roommate "Os dois! Que fase boa. Chama ela para o jantar, mas avisa que a panela é uma só." |
| `namoro_apoio_entrega` · linha 420 | Como você sabe? | `namoro_mensagem(_("Como você sabe?"))` |
| `namoro_apoio_entrega` · linha 423 | Estou com medo de dar errado. | `namoro_mensagem(_("Estou com medo de dar errado."))` |
| `namoro_palmeiras` · linha 441 | Dar a mão antes de responder | Resposta: joice "Isso foi um sim muito bem desenhado." |
| `namoro_palmeiras` · linha 443 | Pode. Eu gosto que você pergunte. | Resposta: joice "Então eu vou perguntar até a gente ter cabelo branco. Pera. Falei alto?" |
| `namoro_brinde` · linha 450 | A quem respondeu 'topo'. | Resposta: joice "Eu digitei 'topo' em meio segundo. Depois fingi que tinha pensado." |
| `namoro_brinde` · linha 452 | À linha torta do seu desenho. | Resposta: joice "À linha torta! Que ela nunca seja consertada." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 15 | `encontro_do_fim_de_semana` | `if encontro_situacao() == "pode" and not encontro_avisado` |
| 18 | `encontro_do_fim_de_semana` | `if encontro_marcado` |
| 21 | `encontro_do_fim_de_semana` | `if semana == 7 and namorando()` |
| 23 | `encontro_do_fim_de_semana` | `elif namorando()` |
| 32 | `encontro_antes_do_fim` | `if encontro_situacao() == "pode"` |
| 34 | `encontro_antes_do_fim` | `if encontro_marcado` |
| 37 | `encontro_antes_do_fim` | `if len(encontros_feitos) > ef_antes and encontro_situacao() == "pode"` |
| 40 | `encontro_antes_do_fim` | `if encontro_marcado` |
| 52 | `encontro_oferecer` | `if encontros_feitos` |
| 59 | `encontro_oferecer` | `if encontro_marcado` |
| 62 | `encontro_oferecer` | `if encontros_feitos` |
| 64 | `encontro_oferecer` | `else` |
| 67 | `encontro_oferecer` | `else` |
| 77 | `encontro_adiar` | `if ultima` |
| 79 | `encontro_adiar` | `else` |
| 98 | `encontro_joice` | `if caneta_emprestada_para == "joice"` |
| 102 | `encontro_joice` | `if ej["objeto"] == "lapis"` |
| 110 | `encontro_joice` | `while ej_n < len(ej_lembrancas)` |
| 113 | `encontro_joice` | `if ej_n == 0` |
| 125 | `encontro_joice` | `if ej_pendencia` |
| 131 | `encontro_joice` | `if ENCONTRO_REPARAR[ej_escolha][3]` |
| 136 | `encontro_joice` | `else` |
| 157 | `encontro_joice` | `if ej_clima != "calma" and cg_disponivel(ej_cg)` |
| 166 | `encontro_joice` | `else` |
| 180 | `encontro_joice` | `if ej_fim == "namoro"` |
| 190 | `encontro_joice` | `elif ej_fim == "calma"` |
| 194 | `encontro_joice` | `elif ej_fim == "amizade"` |
| 198 | `encontro_joice` | `elif ej_fim == "mais_um"` |
| 202 | `encontro_joice` | `else` |
| 206 | `encontro_joice` | `if ej_fim != "namoro"` |
| 210 | `encontro_joice` | `if cg_ativa` |
| 213 | `encontro_joice` | `else` |
| 228 | `encontro_lugar` | `if programa == "praca"` |
| 229 | `encontro_lugar` | `if game_hour < 12` |
| 231 | `encontro_lugar` | `else` |
| 235 | `encontro_lugar` | `elif programa == "orla"` |
| 238 | `encontro_lugar` | `elif programa == "orla_noite"` |
| 241 | `encontro_lugar` | `elif programa == "cinema"` |
| 244 | `encontro_lugar` | `elif programa == "casa"` |
| 247 | `encontro_lugar` | `else` |
| 254 | `encontro_chegada` | `if programa == "praca"` |
| 257 | `encontro_chegada` | `elif programa == "orla"` |
| 260 | `encontro_chegada` | `elif programa == "orla_noite"` |
| 263 | `encontro_chegada` | `elif programa == "cinema"` |
| 266 | `encontro_chegada` | `elif programa == "casa"` |
| 269 | `encontro_chegada` | `else` |
| 272 | `encontro_chegada` | `if encontros_feitos` |
| 274 | `encontro_chegada` | `elif encontro_historico() < 15` |
| 282 | `encontro_atividade` | `if programa == "cinema"` |
| 289 | `encontro_atividade` | `else` |
| 303 | `encontro_sim` | `if cg_disponivel(es_cg)` |
| 306 | `encontro_sim` | `else` |
| 321 | `encontro_sim` | `if favor_item_destino("convite_desenho", "quarto")` |
| 323 | `encontro_sim` | `else` |
| 334 | `namoro_fim_de_semana` | `if semana == 7 and "entrega" not in namoro_reacoes_vistas` |
| 336 | `namoro_fim_de_semana` | `elif "bom_dia" not in namoro_reacoes_vistas` |
| 338 | `namoro_fim_de_semana` | `elif "equipe" not in namoro_reacoes_vistas` |
| 385 | `namoro_equipe` | `if ne_rota == "saude"` |
| 388 | `namoro_equipe` | `elif ne_rota == "startup"` |
| 391 | `namoro_equipe` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 49 | `scene bg quarto_noite` |
| 61 | `show joice portrait at retrato_remoto` |
| 71 | `scene black` |
| 162 | `$ cg_mostrar(ej_cg)` |
| 187 | `scene black` |
| 211 | `scene black` |
| 214 | `scene black` |
| 230 | `scene bg favor_praca_manha` |
| 232 | `scene bg favor_praca_tarde` |
| 236 | `scene bg favor_orla_tarde` |
| 239 | `scene bg favor_orla_noite` |
| 242 | `scene bg favor_cine_foyer` |
| 245 | `scene bg joice_casa_tarde` |
| 248 | `scene bg favor_galeria_corredor` |
| 285 | `scene bg favor_cine_sala_escura` |
| 305 | `$ cg_mostrar(es_cg)` |
| 307 | `scene bg favor_praca_noite` |
| 348 | `scene bg quarto_manha` |
| 352 | `show joice portrait at retrato_remoto` |
| 363 | `show npc_roommate base_positive at center_zoom` |
| 372 | `scene black` |
| 386 | `scene bg escritorio_interior_tarde_ocupado` |
| 387 | `show developer_requirements neutral at sa_lugar(right_zoom)` |
| 389 | `scene bg startup_coworking_tarde` |
| 390 | `show st_mentora neutral at st_lugar("perto")` |
| 392 | `scene bg compasso_escritorio_tarde_ocupado` |
| 393 | `show co_mentora neutral at corp_pos(1180, 0.62)` |
| 402 | `scene black` |
| 413 | `scene bg quarto_noite` |
| 417 | `show joice portrait at retrato_remoto` |
| 431 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 17 | `encontro_do_fim_de_semana` | `call encontro_oferecer from _encontro_oferecer_semana` |
| 19 | `encontro_do_fim_de_semana` | `call encontro_joice from _encontro_joice_semana` |
| 22 | `encontro_do_fim_de_semana` | `call namoro_fim_de_semana(semana) from _namoro_fim_de_semana_encontro` |
| 24 | `encontro_do_fim_de_semana` | `call namoro_fim_de_semana(semana) from _namoro_fim_de_semana` |
| 33 | `encontro_antes_do_fim` | `call encontro_oferecer(ultima=True) from _encontro_oferecer_fim` |
| 35 | `encontro_antes_do_fim` | `call encontro_joice from _encontro_joice_fim` |
| 39 | `encontro_antes_do_fim` | `call encontro_oferecer(ultima=True) from _encontro_oferecer_fim_segundo` |
| 41 | `encontro_antes_do_fim` | `call encontro_joice from _encontro_joice_fim_segundo` |
| 57 | `encontro_oferecer` | `call screen encontro_convite(chamada=True)` |
| 60 | `encontro_oferecer` | `call mensagem_recebida_entrada("joice") from _encontro_resposta` |
| 68 | `encontro_oferecer` | `call encontro_adiar(ultima) from _encontro_adiar_tela` |
| 70 | `encontro_oferecer` | `call encontro_adiar(ultima) from _encontro_adiar_menu` |
| 95 | `encontro_joice` | `call encontro_lugar(ej["programa"], ej_roupa) from _encontro_lugar_chegada` |
| 96 | `encontro_joice` | `call encontro_chegada(ej["programa"]) from _encontro_chegada` |
| 118 | `encontro_joice` | `call encontro_responder(ej_respostas) from _encontro_responder_lembranca` |
| 150 | `encontro_joice` | `call encontro_atividade(ej["programa"], ej_roupa) from _encontro_atividade` |
| 189 | `encontro_joice` | `call encontro_sim(ej_roupa, ej_lembrancas) from _encontro_sim` |
| 294 | `encontro_atividade` | `call encontro_responder(ea_respostas) from _encontro_responder_atividade` |
| 335 | `namoro_fim_de_semana` | `call namoro_apoio_entrega from _namoro_apoio_entrega` |
| 337 | `namoro_fim_de_semana` | `call namoro_bom_dia from _namoro_bom_dia` |
| 339 | `namoro_fim_de_semana` | `call namoro_equipe from _namoro_equipe` |
| 351 | `namoro_bom_dia` | `call mensagem_recebida_entrada("joice") from _namoro_bom_dia_mensagem` |
| 400 | `namoro_equipe` | `call finais_pose_feliz(ne_rota) from _namoro_equipe_pose` |
| 401 | `namoro_equipe` | `call finais_fala(ne_rota, ne_b) from _namoro_equipe_b` |
| 416 | `namoro_apoio_entrega` | `call mensagem_recebida_entrada("joice") from _namoro_apoio_mensagem` |

</details>

<!-- story-docs:end -->
