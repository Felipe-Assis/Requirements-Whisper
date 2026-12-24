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

## O ponto de ônibus

Só acontece quando o encontro termina em namoro, sempre à noite. Embaixo do poste, Joice entrega o desenho. No ponto vazio (21:10; 22:20 depois do cinema), o ônibus dela chega, ela não quer ir e vocês deixam passar. Na casa dela, o ônibus é o de quem joga.

| Resposta à deixa | O que acontece |
|---|---|
| Posso te beijar? | Ela diz que pode, e o beijo acontece |
| Chegar mais perto e esperar por ela | Ela vem o resto do caminho |
| Ainda não. Fica aqui comigo. | Vocês ficam de mãos dadas, sem perder nada; na ligação, ela fala disso |

O beijo tem dois quadros, de olhos fechados e de olhos abertos, com a roupa do dia. `beijo_cg(roupa, abertos)`, em `game/logic/namoro.rpy`, é o único lugar que escolhe a ilustração. Uma roupa nova pede uma linha em `BEIJO_CGS` e os dois quadros em `CGS`.

Durante o beijo o pulo fica desligado e o clique não corta as pausas (`beijo_pausa`): são 3,2 segundos no quadro fechado e menos de um na troca. Salvar, carregar, voltar e o menu continuam funcionando.

A música começa em silêncio, com o som da rua. Na espera entra `joice_ponto`; no escuro antes do beijo, ela passa em 2,5 segundos para `joice_valsa`. De mãos dadas, a primeira segue até o próximo ônibus.

Em casa, quarenta minutos depois, aparece a conquista **Deixa esse passar**, com ou sem beijo. Quem joga liga ou deixa o celular do lado e espera a ligação dela. As falas mudam com o beijo, a casa dela, a semana 7 e a última ocasião. Na semana 7, a mensagem de apoio chega meia hora depois.

Uma lembrança que ainda não entrou no encontro aparece na espera, com fala própria. O segundo encontro, a última ocasião e a cena que se perdeu no cinema também têm uma fala cada.

## Como termina

Quem joga escolhe entre namorar, mais um encontro e amizade. Joice também decide: aceita com 60 pontos (40 no segundo encontro) e, sem história suficiente, propõe ir com calma. Cabem dois encontros por partida. Nenhum desfecho tira pontos, e o namoro não entra no ranking.

Namorando: Joice abre a lista de contatos com moldura rosa, coração e “juntos desde a semana N”; o coração aparece no chat; o desenho dela vai para a parede do quarto ou para a mochila; Rafa e uma pessoa da equipe reagem; ela manda bom dia e apoio antes da entrega, inclusive a quem começa a namorar na semana 7, e essas mensagens ficam na conversa do celular; os encontros das semanas 7 e 8 ganham um trecho; há duas conquistas e um final próprios.

## Testes

Suíte `namoro_alcance`: campanha inteira nas três rotas, com a sopa feita sem Joice e sem conversas, até o namoro. Suíte `namoro_ponto`: as três respostas à deixa com cada jeito de ligar, o rosto livre nos dois tamanhos de texto, o pulo bloqueado, salvar, carregar e voltar no meio do beijo. Suíte `namoro_lugares`: os seis lugares, da chegada à ligação. Suíte `namoro`: abertura em 10 e não em 9,5, choque de horário com a copa, pontos sem repetição, três históricos com encontros diferentes, os três desfechos, namoro nas três rotas, segundo encontro na última ocasião, apoio de quem começa na semana 7, conversa só para leitura, celular e save sem os campos novos.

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
| `encontro_joice` · linha 175 | Quero namorar você. | `ej_fim = "namoro" if ej_aceita else "calma" if ej_outra else "amizade"` |
| `encontro_joice` · `visível se ej_outra` · linha 177 | Quero mais um encontro. Vamos com calma. | `ej_fim = "mais_um"` |
| `encontro_joice` · linha 179 | Gosto de ser seu par de amizade. | `ej_fim = "par"` |
| `encontro_sim` · linha 319 | Minha boca é torta assim? | Resposta: joice "Não é, não. É que você não parava de rir." |
| `encontro_sim` · linha 321 | Posso ficar com ele? | Resposta: joice "É seu, ué. Fiz pra você." |
| `encontro_ponto` · `if ep_casa` · linha 366 | Vou no próximo. | Resposta: joice "Era isso que eu queria ouvir." |
| `encontro_ponto` · `if ep_casa` · linha 369 | Você quer que eu vá? | Resposta: joice "Quero nada. Fica aqui comigo." |
| `encontro_ponto` · `else` · linha 375 | Fica. Pega o próximo. | Resposta: joice "Era isso que eu queria ouvir." |
| `encontro_ponto` · `else` · linha 378 | Você quer ir nesse? | Resposta: joice "Quero nada. Quero ficar aqui com você." |
| `encontro_ponto` · linha 403 | Posso te beijar? | `ep_beijo = True` |
| `encontro_ponto` · linha 407 | Chegar mais perto e esperar por ela | `ep_beijo = True` |
| `encontro_ponto` · linha 410 | Ainda não. Fica aqui comigo. | `ep_beijo = False` |
| `encontro_ponto` · `if ep_beijo` · linha 447 | A gente pode treinar. | Resposta: joice "Com régua, se precisar." |
| `encontro_ponto` · `if ep_beijo` · linha 449 | Para mim, ficou no lugar certo. | Resposta: joice "Ai. Essa eu vou ter que desenhar." |
| `encontro_ponto` · `if ep_beijo` · linha 455 | Está. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `encontro_ligacao` · linha 498 | Ligar para [NOME_JOICE] | `call chamada_feita_entrada("joice") from _encontro_ligacao_feita`; `renpy.pause(1.8)` |
| `encontro_ligacao` · linha 506 | Só queria saber se você chegou bem. | Resposta: joice "(no telefone) Eu só subi a rua, né? E você, tudo certo?" |
| `encontro_ligacao` · linha 511 | Já tava com saudade. | Resposta: joice "(no telefone) Ai, para. Não faz nem uma hora. Eu também." |
| `encontro_ligacao` · linha 513 | Deixar o celular do lado e esperar | `call chamada_recebida_entrada("joice") from _encontro_ligacao_recebida`; `renpy.pause(1.4)` |
| `encontro_ligacao` · linha 522 | Acabei de entrar. | Resposta: joice "(no telefone) Ah, bom. Eu já tava olhando o celular de minuto em minuto." |
| `encontro_ligacao` · linha 524 | Eu tava criando coragem pra ligar. | Resposta: joice "(no telefone) Coragem pra quê? Sou eu." |
| `encontro_ligacao` · linha 538 | Eu também vim rindo no ônibus. | Resposta: joice "(no telefone) Ai, que bom. Achei que era só eu." |
| `encontro_ligacao` · linha 540 | Hoje foi muito bom. | Resposta: joice "(no telefone) Foi, né? Tô até sem sono." |
| `encontro_ligacao` · linha 550 | Desliga você primeiro. | Resposta: joice "(no telefone) Eu não. Você." |
| `encontro_ligacao` · linha 553 | Boa noite, [NOME_JOICE]. | Resposta: joice "(no telefone) Boa noite. Sonha com uma coisa boa. Comigo, no caso." |
| `namoro_bom_dia` · linha 585 | Bom dia. E servia bem? | `namoro_mensagem(_("Bom dia. E servia bem?"))` |
| `namoro_bom_dia` · linha 588 | Bom dia. Dormi pensando em você. | `namoro_mensagem(_("Bom dia. Dormi pensando em você."))` |
| `namoro_bom_dia` · linha 597 | É a [NOME_JOICE]. | Resposta: npc_roommate "Pô, finalmente! Eu já estava escrevendo o discurso. Tem duas páginas." |
| `namoro_bom_dia` · linha 599 | É um meme da [NOME_JOICE]. | Resposta: npc_roommate "Os dois! Que fase boa. Chama ela para o jantar, mas avisa que a panela é uma só." |
| `namoro_apoio_entrega` · linha 652 | Como você sabe? | `namoro_mensagem(_("Como você sabe?"))` |
| `namoro_apoio_entrega` · linha 655 | Estou com medo de dar errado. | `namoro_mensagem(_("Estou com medo de dar errado."))` |
| `namoro_palmeiras` · linha 673 | Dar a mão antes de responder | Resposta: joice "Isso foi um sim muito bem desenhado." |
| `namoro_palmeiras` · linha 675 | Pode. Eu gosto que você pergunte. | Resposta: joice "Então eu vou perguntar até a gente ter cabelo branco. Pera. Falei alto?" |
| `namoro_brinde` · linha 682 | A quem respondeu 'topo'. | Resposta: joice "Eu digitei 'topo' em meio segundo. Depois fingi que tinha pensado." |
| `namoro_brinde` · linha 684 | À linha torta do seu desenho. | Resposta: joice "À linha torta! Que ela nunca seja consertada." |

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
| 158 | `encontro_joice` | `if ej_clima != "calma" and cg_disponivel(ej_cg)` |
| 167 | `encontro_joice` | `else` |
| 181 | `encontro_joice` | `if ej_fim == "namoro"` |
| 195 | `encontro_joice` | `elif ej_fim == "calma"` |
| 199 | `encontro_joice` | `elif ej_fim == "amizade"` |
| 203 | `encontro_joice` | `elif ej_fim == "mais_um"` |
| 207 | `encontro_joice` | `else` |
| 211 | `encontro_joice` | `if ej_fim != "namoro"` |
| 215 | `encontro_joice` | `if cg_ativa` |
| 218 | `encontro_joice` | `else` |
| 233 | `encontro_lugar` | `if programa == "praca"` |
| 234 | `encontro_lugar` | `if game_hour < 12` |
| 236 | `encontro_lugar` | `else` |
| 240 | `encontro_lugar` | `elif programa == "orla"` |
| 243 | `encontro_lugar` | `elif programa == "orla_noite"` |
| 246 | `encontro_lugar` | `elif programa == "cinema"` |
| 249 | `encontro_lugar` | `elif programa == "casa"` |
| 252 | `encontro_lugar` | `else` |
| 259 | `encontro_chegada` | `if programa == "praca"` |
| 262 | `encontro_chegada` | `elif programa == "orla"` |
| 265 | `encontro_chegada` | `elif programa == "orla_noite"` |
| 268 | `encontro_chegada` | `elif programa == "cinema"` |
| 271 | `encontro_chegada` | `elif programa == "casa"` |
| 274 | `encontro_chegada` | `else` |
| 277 | `encontro_chegada` | `if encontros_feitos` |
| 279 | `encontro_chegada` | `elif encontro_historico() < 15` |
| 287 | `encontro_atividade` | `if programa == "cinema"` |
| 294 | `encontro_atividade` | `else` |
| 309 | `encontro_sim` | `if cg_disponivel(es_cg)` |
| 312 | `encontro_sim` | `else` |
| 325 | `encontro_sim` | `if favor_item_destino("convite_desenho", "quarto")` |
| 327 | `encontro_sim` | `else` |
| 346 | `encontro_ponto` | `if not ep_casa` |
| 356 | `encontro_ponto` | `if ep_casa` |
| 358 | `encontro_ponto` | `else` |
| 360 | `encontro_ponto` | `if ultima` |
| 362 | `encontro_ponto` | `elif len(encontros_feitos) > 1` |
| 364 | `encontro_ponto` | `if ep_casa` |
| 373 | `encontro_ponto` | `else` |
| 393 | `encontro_ponto` | `if ep_fala` |
| 417 | `encontro_ponto` | `if ep_beijo` |
| 451 | `encontro_ponto` | `if perdeu_cena` |
| 468 | `encontro_ponto` | `if ep_casa` |
| 470 | `encontro_ponto` | `else` |
| 473 | `encontro_ponto` | `if ep_casa` |
| 477 | `encontro_ponto` | `else` |
| 507 | `encontro_ligacao` | `if el_casa` |
| 509 | `encontro_ligacao` | `else` |
| 526 | `encontro_ligacao` | `if el_casa` |
| 528 | `encontro_ligacao` | `else` |
| 531 | `encontro_ligacao` | `if not beijo` |
| 533 | `encontro_ligacao` | `elif el_casa` |
| 535 | `encontro_ligacao` | `else` |
| 542 | `encontro_ligacao` | `if ultima` |
| 544 | `encontro_ligacao` | `elif semana == 7` |
| 546 | `encontro_ligacao` | `else` |
| 564 | `namoro_fim_de_semana` | `if semana == 7 and "entrega" not in namoro_reacoes_vistas` |
| 566 | `namoro_fim_de_semana` | `elif "bom_dia" not in namoro_reacoes_vistas` |
| 568 | `namoro_fim_de_semana` | `elif "equipe" not in namoro_reacoes_vistas` |
| 615 | `namoro_equipe` | `if ne_rota == "saude"` |
| 618 | `namoro_equipe` | `elif ne_rota == "startup"` |
| 621 | `namoro_equipe` | `else` |
| 645 | `namoro_apoio_entrega` | `if mesma_noite` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 49 | `scene bg quarto_noite` |
| 61 | `show joice portrait at retrato_remoto` |
| 71 | `scene black` |
| 163 | `$ cg_mostrar(ej_cg)` |
| 188 | `scene black` |
| 216 | `scene black` |
| 219 | `scene black` |
| 235 | `scene bg favor_praca_manha` |
| 237 | `scene bg favor_praca_tarde` |
| 241 | `scene bg favor_orla_tarde` |
| 244 | `scene bg favor_orla_noite` |
| 247 | `scene bg favor_cine_foyer` |
| 250 | `scene bg joice_casa_tarde` |
| 253 | `scene bg favor_galeria_corredor` |
| 290 | `scene bg favor_cine_sala_escura` |
| 311 | `$ cg_mostrar(es_cg)` |
| 313 | `scene bg favor_praca_noite` |
| 340 | `$ rw_audio_direct("rua")` |
| 341 | `scene bg ponto_noite` |
| 352 | `show bg ponto_noite_onibus` |
| 383 | `show bg ponto_noite` |
| 390 | `$ rw_audio_direct("espera")` |
| 423 | `$ rw_audio_direct("beijo")` |
| 425 | `scene bg ponto_noite` |
| 426 | `show black` |
| 431 | `$ cg_mostrar(beijo_cg(roupa))` |
| 442 | `scene bg ponto_noite` |
| 459 | `$ rw_audio_direct("despedida")` |
| 463 | `show bg ponto_noite_onibus` |
| 474 | `scene bg onibus_noite` |
| 481 | `scene black` |
| 490 | `$ rw_audio_direct("chegada")` |
| 492 | `scene bg quarto_noite` |
| 501 | `show joice portrait at retrato_remoto` |
| 517 | `show joice portrait at retrato_remoto` |
| 530 | `$ rw_audio_direct("conversa")` |
| 556 | `$ rw_audio_direct("depois")` |
| 578 | `scene bg quarto_manha` |
| 582 | `show joice portrait at retrato_remoto` |
| 593 | `show npc_roommate base_positive at center_zoom` |
| 602 | `scene black` |
| 616 | `scene bg escritorio_interior_tarde_ocupado` |
| 617 | `show developer_requirements neutral at sa_lugar(right_zoom)` |
| 619 | `scene bg startup_coworking_tarde` |
| 620 | `show st_mentora neutral at st_lugar("perto")` |
| 622 | `scene bg compasso_escritorio_tarde_ocupado` |
| 623 | `show co_mentora neutral at corp_pos(1180, 0.62)` |
| 632 | `scene black` |
| 643 | `scene bg quarto_noite` |
| 649 | `show joice portrait at retrato_remoto` |
| 663 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 17 | `encontro_do_fim_de_semana` | `call encontro_oferecer from _encontro_oferecer_semana` |
| 19 | `encontro_do_fim_de_semana` | `call encontro_joice from _encontro_joice_semana` |
| 22 | `encontro_do_fim_de_semana` | `call namoro_fim_de_semana(semana, mesma_noite=True) from _namoro_fim_de_semana_encontro` |
| 24 | `encontro_do_fim_de_semana` | `call namoro_fim_de_semana(semana) from _namoro_fim_de_semana` |
| 33 | `encontro_antes_do_fim` | `call encontro_oferecer(ultima=True) from _encontro_oferecer_fim` |
| 35 | `encontro_antes_do_fim` | `call encontro_joice(ultima=True) from _encontro_joice_fim` |
| 39 | `encontro_antes_do_fim` | `call encontro_oferecer(ultima=True) from _encontro_oferecer_fim_segundo` |
| 41 | `encontro_antes_do_fim` | `call encontro_joice(ultima=True) from _encontro_joice_fim_segundo` |
| 57 | `encontro_oferecer` | `call screen encontro_convite(chamada=True)` |
| 60 | `encontro_oferecer` | `call mensagem_recebida_entrada("joice") from _encontro_resposta` |
| 68 | `encontro_oferecer` | `call encontro_adiar(ultima) from _encontro_adiar_tela` |
| 70 | `encontro_oferecer` | `call encontro_adiar(ultima) from _encontro_adiar_menu` |
| 95 | `encontro_joice` | `call encontro_lugar(ej["programa"], ej_roupa) from _encontro_lugar_chegada` |
| 96 | `encontro_joice` | `call encontro_chegada(ej["programa"]) from _encontro_chegada` |
| 118 | `encontro_joice` | `call encontro_responder(ej_respostas) from _encontro_responder_lembranca` |
| 150 | `encontro_joice` | `call encontro_atividade(ej["programa"], ej_roupa) from _encontro_atividade` |
| 192 | `encontro_joice` | `call encontro_sim(ej_roupa, ej_lembrancas) from _encontro_sim` |
| 193 | `encontro_joice` | `call encontro_ponto(ej["programa"], ej_roupa, ej_perdeu, ultima) from _encontro_ponto` |
| 194 | `encontro_joice` | `call encontro_ligacao(ej["programa"], ej["semana"], _return, ultima) from _encontro_ligacao` |
| 299 | `encontro_atividade` | `call encontro_responder(ea_respostas) from _encontro_responder_atividade` |
| 499 | `encontro_ligacao` | `call chamada_feita_entrada("joice") from _encontro_ligacao_feita` |
| 515 | `encontro_ligacao` | `call chamada_recebida_entrada("joice") from _encontro_ligacao_recebida` |
| 565 | `namoro_fim_de_semana` | `call namoro_apoio_entrega(mesma_noite) from _namoro_apoio_entrega` |
| 567 | `namoro_fim_de_semana` | `call namoro_bom_dia from _namoro_bom_dia` |
| 569 | `namoro_fim_de_semana` | `call namoro_equipe from _namoro_equipe` |
| 581 | `namoro_bom_dia` | `call mensagem_recebida_entrada("joice") from _namoro_bom_dia_mensagem` |
| 630 | `namoro_equipe` | `call finais_pose_feliz(ne_rota) from _namoro_equipe_pose` |
| 631 | `namoro_equipe` | `call finais_fala(ne_rota, ne_b) from _namoro_equipe_b` |
| 648 | `namoro_apoio_entrega` | `call mensagem_recebida_entrada("joice") from _namoro_apoio_mensagem` |

</details>

<!-- story-docs:end -->
