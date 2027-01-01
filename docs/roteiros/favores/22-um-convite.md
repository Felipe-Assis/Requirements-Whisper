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

## A cor e a roupa

Antes do convite, com 4 de afinidade ou mais, Joice chama para salvar as tintas dela na sala de estudo do campus (`story/joice_tintas.rpy`, jogo em `scripts/mechanics/joice_tintas.rpy`). A cena abre no fim da semana, antes da oferta do encontro. No jogo, dois tubos por vez formam verde, laranja e rosa. “Deixar com Joice” ou Esc sai sem perda. Depois ela pergunta a sua cor e não diz para quê. Quem recusa o chamado recebe mais um noutra sexta, se ainda houver: na Saúde e na Startup, a da semana 7 é a última; nada disso tranca o encontro.

Se você já disse a sua cor no ateliê dela, na história da página, ela lembra e não pergunta de novo, mas dá para dizer que mudou de ideia: é assim que quem respondeu lá chega ao marrom, que o ateliê não oferece. A última cor dita aqui é a que vale. O contrário também: a cor dita aqui já espera na tigela do ateliê.

| Cor | Look no encontro | De onde vem |
|---|---|---|
| Amarelo | Frente única amarela | Roupa de passeio, que o encontro já usava |
| Rosa | Vestido rosa com a flor no ombro | Roupa de celebração, que o cinema já usava |
| Azul | Camisa listrada aberta, regata preta e short cru | Look do passeio da semana 7 |
| Vermelho | Vestido vermelho e colar de contas verdes | Roupa nova |
| Marrom | Blusa marrom, jaqueta jeans cinza-escura, jeans e tênis | Roupa do dia a dia no campus, em três poses sem o caderno |
| Sem resposta | Casual preto | Look do café da semana 2, com uma pose pensativa nova |

Ela chega com a roupa, comenta e fica com ela até o beijo no ponto. `joice_cor()` diz a cor, `encontro_look()` o look e `encontro_cg(base, look)` a ilustração; tudo sai de `ENCONTRO_LOOKS`, em `game/data/namoro.rpy`. Cada look tem uma ilustração por programa e uma do “sim”, 42 no total, mais os dois quadros do beijo (`BEIJO_CGS`). Para trocar uma roupa, mude a descrição em `tools/arte/looks_encontro.py` e gere de novo.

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

Suítes `joice_tintas` (quando o chamado cabe, misturas, mouse, teclado, recusa a pergunta que não se repete e a troca da cor) e `looks_do_encontro` (as cinco cores e o casual preto, da chegada ao beijo). Suíte `namoro_alcance`: campanha inteira nas três rotas, com a sopa feita sem Joice e sem conversas, até o namoro. Suíte `namoro_ponto`: as três respostas à deixa com cada jeito de ligar, o rosto livre nos dois tamanhos de texto, o pulo bloqueado, salvar, carregar e voltar no meio do beijo. Suíte `namoro_lugares`: os seis lugares, da chegada à ligação. Suíte `namoro`: abertura em 10 e não em 9,5, choque de horário com a copa, pontos sem repetição, três históricos com encontros diferentes, os três desfechos, namoro nas três rotas, segundo encontro na última ocasião, apoio de quem começa na semana 7, conversa só para leitura, celular e save sem os campos novos.
## Cenas

Fonte: [game/story/joice_tintas.rpy](../../../game/story/joice_tintas.rpy)
<!-- story-docs:begin game/story/joice_tintas.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `joice_tintas` · linha 29 | Ir para a sala de estudo | `call joice_tintas_mesa from _joice_tintas_mesa` |
| `joice_tintas` · linha 34 | Dizer que hoje não dá | Resposta: joice "(mensagem) Tranquilo! Vou salvando o que der por aqui" |
| `joice_tintas_mesa` · `if jt_cor` · linha 72 | Você lembrou. | Resposta: joice "Ué, claro. Aniversário eu esqueço. Cor, não." |
| `joice_tintas_mesa` · `if jt_cor` · linha 74 | O que você vai fazer com ele? | Resposta: joice "Nada. Guardar. Por enquanto." |
| `joice_tintas_mesa` · `if jt_cor` · linha 76 | Mudei de ideia desde aquele dia. | `jt_mudou = True` |
| `joice_tintas_mesa` · `if jt_mudou or not jt_cor` · linha 83 | {image=tinta_amarelo} Amarelo | `tintas_cor = "amarelo"` |
| `joice_tintas_mesa` · `if jt_mudou or not jt_cor` · linha 87 | {image=tinta_vermelho} Vermelho | `tintas_cor = "vermelho"` |
| `joice_tintas_mesa` · `if jt_mudou or not jt_cor` · linha 91 | {image=tinta_azul} Azul | `tintas_cor = "azul"` |
| `joice_tintas_mesa` · `if jt_mudou or not jt_cor` · linha 95 | {image=tinta_rosa} Rosa | `tintas_cor = "rosa"` |
| `joice_tintas_mesa` · `if jt_mudou or not jt_cor` · linha 99 | {image=tinta_marrom} Marrom | `tintas_cor = "marrom"` |
| `joice_tintas_mesa` · `if jt_mudou or not jt_cor; visível se jt_mudou` · linha 103 | Pensando bem, fica a mesma | Resposta: joice "Então fica. O tubo nem chegou a sair da minha mão." |
| `joice_tintas_mesa` · `if jt_mudou or not jt_cor; visível se not jt_mudou` · linha 106 | Não sei escolher uma só | Resposta: joice "Tudo bem. Eu também mudo toda semana." |
| `joice_tintas_mesa` · `if jt_mudou or not jt_cor; if tintas_cor` · linha 112 | Pra que você quer saber? | Resposta: joice "Pra nada. Curiosidade. Nossa, olha a hora." |
| `joice_tintas_mesa` · `if jt_mudou or not jt_cor; if tintas_cor` · linha 114 | E a sua, qual é? | Resposta: joice "Hoje? A que não saiu da minha unha. Me passa o pano?" |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 58 | `joice_tintas_mesa` | `if _return` |
| 61 | `joice_tintas_mesa` | `else` |
| 66 | `joice_tintas_mesa` | `if jt_cor` |
| 79 | `joice_tintas_mesa` | `if jt_mudou or not jt_cor` |
| 109 | `joice_tintas_mesa` | `if tintas_cor` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 22 | `scene bg favor_praca_tarde` |
| 26 | `show joice portrait at retrato_remoto` |
| 38 | `scene black` |
| 49 | `show joice mesa_neutral at campus_enquadramento()` |
| 59 | `show joice mesa_laugh at tintas_ao_lado` |
| 62 | `show joice mesa_positive at tintas_ao_lado` |
| 69 | `show joice mesa_positive at tintas_ao_lado` |
| 80 | `show joice mesa_thinking at tintas_ao_lado` |
| 85 | `show joice mesa_positive at tintas_ao_lado` |
| 89 | `show joice mesa_positive at tintas_ao_lado` |
| 93 | `show joice mesa_positive at tintas_ao_lado` |
| 97 | `show joice mesa_positive at tintas_ao_lado` |
| 101 | `show joice mesa_positive at tintas_ao_lado` |
| 104 | `show joice mesa_positive at tintas_ao_lado` |
| 107 | `show joice mesa_neutral at tintas_ao_lado` |
| 116 | `show joice mesa_positive at tintas_ao_lado` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 25 | `joice_tintas` | `call mensagem_recebida_entrada("joice") from _joice_tintas_mensagem` |
| 33 | `joice_tintas` | `call joice_tintas_mesa from _joice_tintas_mesa` |
| 56 | `joice_tintas_mesa` | `call screen joice_tintas_tela` |

</details>

<!-- story-docs:end -->

Fonte: [game/story/favores/22_um_convite.rpy](../../../game/story/favores/22_um_convite.rpy)
<!-- story-docs:begin game/story/favores/22_um_convite.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `encontro_oferecer` · linha 59 | Convidar [NOME_JOICE] para um encontro | `call screen encontro_convite(chamada=True)`; `call mensagem_recebida_entrada("joice") from _encontro_resposta`; `call encontro_adiar(ultima) from _encontro_adiar_tela` |
| `encontro_oferecer` · linha 73 | Deixar para outra hora | `call encontro_adiar(ultima) from _encontro_adiar_menu` |
| `encontro_joice` · `else` · linha 147 | Posso arrumar uma, se ajudar. | `encontro_somar(2)` |
| `encontro_joice` · `else` · linha 150 | Eu também não tenho nenhuma. | `encontro_somar(2)` |
| `encontro_joice` · linha 182 | Quero namorar você. | `ej_fim = "namoro" if ej_aceita else "calma" if ej_outra else "amizade"` |
| `encontro_joice` · `visível se ej_outra` · linha 184 | Quero mais um encontro. Vamos com calma. | `ej_fim = "mais_um"` |
| `encontro_joice` · linha 186 | Gosto de ser seu par de amizade. | `ej_fim = "par"` |
| `encontro_sim` · linha 340 | Minha boca é torta assim? | Resposta: joice "Não é, não. É que você não parava de rir." |
| `encontro_sim` · linha 342 | Posso ficar com ele? | Resposta: joice "É seu, ué. Fiz pra você." |
| `encontro_ponto` · `if ep_casa` · linha 387 | Vou no próximo. | Resposta: joice "Era isso que eu queria ouvir." |
| `encontro_ponto` · `if ep_casa` · linha 390 | Você quer que eu vá? | Resposta: joice "Quero nada. Fica aqui comigo." |
| `encontro_ponto` · `else` · linha 396 | Fica. Pega o próximo. | Resposta: joice "Era isso que eu queria ouvir." |
| `encontro_ponto` · `else` · linha 399 | Você quer ir nesse? | Resposta: joice "Quero nada. Quero ficar aqui com você." |
| `encontro_ponto` · linha 424 | Posso te beijar? | `ep_beijo = True` |
| `encontro_ponto` · linha 428 | Chegar mais perto e esperar por ela | `ep_beijo = True` |
| `encontro_ponto` · linha 431 | Ainda não. Fica aqui comigo. | `ep_beijo = False` |
| `encontro_ponto` · `if ep_beijo` · linha 468 | A gente pode treinar. | Resposta: joice "Com régua, se precisar." |
| `encontro_ponto` · `if ep_beijo` · linha 470 | Pra mim, foi no lugar certo. | Resposta: joice "Ai. Essa eu vou ter que desenhar." |
| `encontro_ponto` · `if ep_beijo` · linha 476 | Está. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `encontro_ligacao` · linha 519 | Ligar para [NOME_JOICE] | `call chamada_feita_entrada("joice") from _encontro_ligacao_feita`; `renpy.pause(1.8)` |
| `encontro_ligacao` · linha 527 | Só queria saber se você chegou bem. | Resposta: joice "(no telefone) Eu só subi a rua, né? E você, tudo certo?" |
| `encontro_ligacao` · linha 532 | Já tava com saudade. | Resposta: joice "(no telefone) Ai, para. Não faz nem uma hora. Eu também." |
| `encontro_ligacao` · linha 534 | Deixar o celular do lado e esperar | `call chamada_recebida_entrada("joice") from _encontro_ligacao_recebida`; `renpy.pause(1.4)` |
| `encontro_ligacao` · linha 543 | Acabei de entrar. | Resposta: joice "(no telefone) Ah, bom. Eu já tava olhando o celular de minuto em minuto." |
| `encontro_ligacao` · linha 545 | Eu tava criando coragem pra ligar. | Resposta: joice "(no telefone) Coragem pra quê? Sou eu." |
| `encontro_ligacao` · linha 559 | Eu também vim rindo no ônibus. | Resposta: joice "(no telefone) Ai, que bom. Achei que era só eu." |
| `encontro_ligacao` · linha 561 | Hoje foi muito bom. | Resposta: joice "(no telefone) Foi, né? Tô até sem sono." |
| `encontro_ligacao` · linha 571 | Desliga você primeiro. | Resposta: joice "(no telefone) Eu não. Você." |
| `encontro_ligacao` · linha 574 | Boa noite, [NOME_JOICE]. | Resposta: joice "(no telefone) Boa noite. Sonha com uma coisa boa. Comigo, no caso." |
| `namoro_bom_dia` · `visível se "mangas" in momentos_vistos` · linha 610 | Bom dia. E servia bem? | `namoro_mensagem(_("Bom dia. E servia bem?"))` |
| `namoro_bom_dia` · `visível se "mangas" not in momentos_vistos` · linha 613 | Bom dia. O sonho foi bom? | `namoro_mensagem(_("Bom dia. O sonho foi bom?"))` |
| `namoro_bom_dia` · linha 616 | Bom dia. Dormi pensando em você. | `namoro_mensagem(_("Bom dia. Dormi pensando em você."))` |
| `namoro_bom_dia` · linha 625 | É a [NOME_JOICE]. | Resposta: npc_roommate "Pô, finalmente! Eu já tava escrevendo o discurso. Tem duas páginas." |
| `namoro_bom_dia` · linha 627 | É um meme da [NOME_JOICE]. | Resposta: npc_roommate "Os dois! Que fase boa! Chama ela pro jantar, mas avisa que a panela é uma só." |
| `namoro_apoio_entrega` · linha 680 | Como você sabe? | `namoro_mensagem(_("Como você sabe?"))` |
| `namoro_apoio_entrega` · linha 683 | Estou com medo de dar errado. | `namoro_mensagem(_("Estou com medo de dar errado."))` |
| `namoro_palmeiras` · linha 701 | Dar a mão antes de responder | Resposta: joice "Isso foi um sim muito bem desenhado." |
| `namoro_palmeiras` · linha 703 | Pode. Eu gosto que você pergunte. | Resposta: joice "Então eu vou perguntar até a gente ter cabelo branco. Pera. Falei alto?" |
| `namoro_brinde` · linha 710 | A quem respondeu 'topo'. | Resposta: joice "Eu digitei 'topo' em meio segundo. Depois fingi que tinha pensado." |
| `namoro_brinde` · linha 712 | À linha torta do seu desenho. | Resposta: joice "À linha torta! Que ela nunca seja consertada." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 15 | `encontro_do_fim_de_semana` | `if tintas_pode()` |
| 17 | `encontro_do_fim_de_semana` | `if encontro_situacao() == "pode" and not encontro_avisado` |
| 20 | `encontro_do_fim_de_semana` | `if encontro_marcado` |
| 23 | `encontro_do_fim_de_semana` | `if semana == 7 and namorando()` |
| 25 | `encontro_do_fim_de_semana` | `elif namorando()` |
| 34 | `encontro_antes_do_fim` | `if tintas_pode()` |
| 36 | `encontro_antes_do_fim` | `if encontro_situacao() == "pode"` |
| 38 | `encontro_antes_do_fim` | `if encontro_marcado` |
| 41 | `encontro_antes_do_fim` | `if len(encontros_feitos) > ef_antes and encontro_situacao() == "pode"` |
| 44 | `encontro_antes_do_fim` | `if encontro_marcado` |
| 56 | `encontro_oferecer` | `if encontros_feitos` |
| 63 | `encontro_oferecer` | `if encontro_marcado` |
| 66 | `encontro_oferecer` | `if encontros_feitos` |
| 68 | `encontro_oferecer` | `else` |
| 71 | `encontro_oferecer` | `else` |
| 81 | `encontro_adiar` | `if ultima` |
| 83 | `encontro_adiar` | `else` |
| 105 | `encontro_joice` | `if caneta_emprestada_para == "joice"` |
| 109 | `encontro_joice` | `if ej["objeto"] == "lapis"` |
| 117 | `encontro_joice` | `while ej_n < len(ej_lembrancas)` |
| 120 | `encontro_joice` | `if ej_n == 0` |
| 132 | `encontro_joice` | `if ej_pendencia` |
| 138 | `encontro_joice` | `if ENCONTRO_REPARAR[ej_escolha][3]` |
| 143 | `encontro_joice` | `else` |
| 165 | `encontro_joice` | `if ej_clima != "calma" and ej_cg` |
| 174 | `encontro_joice` | `else` |
| 188 | `encontro_joice` | `if ej_fim == "namoro"` |
| 202 | `encontro_joice` | `elif ej_fim == "calma"` |
| 206 | `encontro_joice` | `elif ej_fim == "amizade"` |
| 210 | `encontro_joice` | `elif ej_fim == "mais_um"` |
| 214 | `encontro_joice` | `else` |
| 218 | `encontro_joice` | `if ej_fim != "namoro"` |
| 222 | `encontro_joice` | `if cg_ativa` |
| 225 | `encontro_joice` | `else` |
| 240 | `encontro_lugar` | `if programa == "praca"` |
| 241 | `encontro_lugar` | `if game_hour < 12` |
| 243 | `encontro_lugar` | `else` |
| 247 | `encontro_lugar` | `elif programa == "orla"` |
| 250 | `encontro_lugar` | `elif programa == "orla_noite"` |
| 253 | `encontro_lugar` | `elif programa == "cinema"` |
| 256 | `encontro_lugar` | `elif programa == "casa"` |
| 259 | `encontro_lugar` | `else` |
| 266 | `encontro_chegada` | `if programa == "praca"` |
| 269 | `encontro_chegada` | `elif programa == "orla"` |
| 272 | `encontro_chegada` | `elif programa == "orla_noite"` |
| 275 | `encontro_chegada` | `elif programa == "cinema"` |
| 278 | `encontro_chegada` | `elif programa == "casa"` |
| 281 | `encontro_chegada` | `else` |
| 284 | `encontro_chegada` | `if encontros_feitos` |
| 286 | `encontro_chegada` | `elif encontro_historico() < 15` |
| 294 | `encontro_repara` | `if encontros_feitos and encontros_feitos[-1].get("look") == look` |
| 297 | `encontro_repara` | `if er_repara` |
| 308 | `encontro_atividade` | `if programa == "cinema"` |
| 315 | `encontro_atividade` | `else` |
| 331 | `encontro_sim` | `if es_cg` |
| 333 | `encontro_sim` | `else` |
| 346 | `encontro_sim` | `if favor_item_destino("convite_desenho", "quarto")` |
| 348 | `encontro_sim` | `else` |
| 367 | `encontro_ponto` | `if not ep_casa` |
| 377 | `encontro_ponto` | `if ep_casa` |
| 379 | `encontro_ponto` | `else` |
| 381 | `encontro_ponto` | `if ultima` |
| 383 | `encontro_ponto` | `elif len(encontros_feitos) > 1` |
| 385 | `encontro_ponto` | `if ep_casa` |
| 394 | `encontro_ponto` | `else` |
| 414 | `encontro_ponto` | `if ep_fala` |
| 438 | `encontro_ponto` | `if ep_beijo` |
| 472 | `encontro_ponto` | `if perdeu_cena` |
| 489 | `encontro_ponto` | `if ep_casa` |
| 491 | `encontro_ponto` | `else` |
| 494 | `encontro_ponto` | `if ep_casa` |
| 498 | `encontro_ponto` | `else` |
| 528 | `encontro_ligacao` | `if el_casa` |
| 530 | `encontro_ligacao` | `else` |
| 547 | `encontro_ligacao` | `if el_casa` |
| 549 | `encontro_ligacao` | `else` |
| 552 | `encontro_ligacao` | `if not beijo` |
| 554 | `encontro_ligacao` | `elif el_casa` |
| 556 | `encontro_ligacao` | `else` |
| 563 | `encontro_ligacao` | `if ultima` |
| 565 | `encontro_ligacao` | `elif semana == 7` |
| 567 | `encontro_ligacao` | `else` |
| 585 | `namoro_fim_de_semana` | `if semana == 7 and "entrega" not in namoro_reacoes_vistas` |
| 587 | `namoro_fim_de_semana` | `elif "bom_dia" not in namoro_reacoes_vistas` |
| 589 | `namoro_fim_de_semana` | `elif "equipe" not in namoro_reacoes_vistas` |
| 604 | `namoro_bom_dia` | `if "mangas" in momentos_vistos` |
| 606 | `namoro_bom_dia` | `else` |
| 643 | `namoro_equipe` | `if ne_rota == "saude"` |
| 646 | `namoro_equipe` | `elif ne_rota == "startup"` |
| 649 | `namoro_equipe` | `else` |
| 673 | `namoro_apoio_entrega` | `if mesma_noite` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 53 | `scene bg quarto_noite` |
| 65 | `show joice portrait at retrato_remoto` |
| 75 | `scene black` |
| 170 | `$ cg_mostrar(ej_cg)` |
| 195 | `scene black` |
| 223 | `scene black` |
| 226 | `scene black` |
| 242 | `scene bg favor_praca_manha` |
| 244 | `scene bg favor_praca_tarde` |
| 248 | `scene bg favor_orla_tarde` |
| 251 | `scene bg favor_orla_noite` |
| 254 | `scene bg favor_cine_foyer` |
| 257 | `scene bg joice_casa_tarde` |
| 260 | `scene bg favor_galeria_corredor` |
| 311 | `scene bg favor_cine_sala_escura` |
| 332 | `$ cg_mostrar(es_cg)` |
| 334 | `scene bg favor_praca_noite` |
| 361 | `$ rw_audio_direct("rua")` |
| 362 | `scene bg ponto_noite` |
| 373 | `show bg ponto_noite_onibus` |
| 404 | `show bg ponto_noite` |
| 411 | `$ rw_audio_direct("espera")` |
| 444 | `$ rw_audio_direct("beijo")` |
| 446 | `scene bg ponto_noite` |
| 447 | `show black` |
| 452 | `$ cg_mostrar(beijo_cg(roupa))` |
| 463 | `scene bg ponto_noite` |
| 480 | `$ rw_audio_direct("despedida")` |
| 484 | `show bg ponto_noite_onibus` |
| 495 | `scene bg onibus_noite` |
| 502 | `scene black` |
| 511 | `$ rw_audio_direct("chegada")` |
| 513 | `scene bg quarto_noite` |
| 522 | `show joice portrait at retrato_remoto` |
| 538 | `show joice portrait at retrato_remoto` |
| 551 | `$ rw_audio_direct("conversa")` |
| 577 | `$ rw_audio_direct("depois")` |
| 599 | `scene bg quarto_manha` |
| 603 | `show joice portrait at retrato_remoto` |
| 621 | `show npc_roommate base_positive at center_zoom` |
| 630 | `scene black` |
| 644 | `scene bg escritorio_interior_tarde_ocupado` |
| 645 | `show developer_requirements neutral at sa_lugar(right_zoom)` |
| 647 | `scene bg startup_coworking_tarde` |
| 648 | `show st_mentora neutral at st_lugar("perto")` |
| 650 | `scene bg compasso_escritorio_tarde_ocupado` |
| 651 | `show co_mentora neutral at corp_pos(1180, 0.62)` |
| 660 | `scene black` |
| 671 | `scene bg quarto_noite` |
| 677 | `show joice portrait at retrato_remoto` |
| 691 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 16 | `encontro_do_fim_de_semana` | `call joice_tintas from _joice_tintas_semana` |
| 19 | `encontro_do_fim_de_semana` | `call encontro_oferecer from _encontro_oferecer_semana` |
| 21 | `encontro_do_fim_de_semana` | `call encontro_joice from _encontro_joice_semana` |
| 24 | `encontro_do_fim_de_semana` | `call namoro_fim_de_semana(semana, mesma_noite=True) from _namoro_fim_de_semana_encontro` |
| 26 | `encontro_do_fim_de_semana` | `call namoro_fim_de_semana(semana) from _namoro_fim_de_semana` |
| 35 | `encontro_antes_do_fim` | `call joice_tintas from _joice_tintas_fim` |
| 37 | `encontro_antes_do_fim` | `call encontro_oferecer(ultima=True) from _encontro_oferecer_fim` |
| 39 | `encontro_antes_do_fim` | `call encontro_joice(ultima=True) from _encontro_joice_fim` |
| 43 | `encontro_antes_do_fim` | `call encontro_oferecer(ultima=True) from _encontro_oferecer_fim_segundo` |
| 45 | `encontro_antes_do_fim` | `call encontro_joice(ultima=True) from _encontro_joice_fim_segundo` |
| 61 | `encontro_oferecer` | `call screen encontro_convite(chamada=True)` |
| 64 | `encontro_oferecer` | `call mensagem_recebida_entrada("joice") from _encontro_resposta` |
| 72 | `encontro_oferecer` | `call encontro_adiar(ultima) from _encontro_adiar_tela` |
| 74 | `encontro_oferecer` | `call encontro_adiar(ultima) from _encontro_adiar_menu` |
| 101 | `encontro_joice` | `call encontro_lugar(ej["programa"], ej_roupa) from _encontro_lugar_chegada` |
| 102 | `encontro_joice` | `call encontro_chegada(ej["programa"]) from _encontro_chegada` |
| 103 | `encontro_joice` | `call encontro_repara(ej_look) from _encontro_repara` |
| 125 | `encontro_joice` | `call encontro_responder(ej_respostas) from _encontro_responder_lembranca` |
| 157 | `encontro_joice` | `call encontro_atividade(ej["programa"], ej_roupa) from _encontro_atividade` |
| 199 | `encontro_joice` | `call encontro_sim(ej_roupa, ej_lembrancas) from _encontro_sim` |
| 200 | `encontro_joice` | `call encontro_ponto(ej["programa"], ej_roupa, ej_perdeu, ultima) from _encontro_ponto` |
| 201 | `encontro_joice` | `call encontro_ligacao(ej["programa"], ej["semana"], _return, ultima) from _encontro_ligacao` |
| 320 | `encontro_atividade` | `call encontro_responder(ea_respostas) from _encontro_responder_atividade` |
| 520 | `encontro_ligacao` | `call chamada_feita_entrada("joice") from _encontro_ligacao_feita` |
| 536 | `encontro_ligacao` | `call chamada_recebida_entrada("joice") from _encontro_ligacao_recebida` |
| 586 | `namoro_fim_de_semana` | `call namoro_apoio_entrega(mesma_noite) from _namoro_apoio_entrega` |
| 588 | `namoro_fim_de_semana` | `call namoro_bom_dia from _namoro_bom_dia` |
| 590 | `namoro_fim_de_semana` | `call namoro_equipe from _namoro_equipe` |
| 602 | `namoro_bom_dia` | `call mensagem_recebida_entrada("joice") from _namoro_bom_dia_mensagem` |
| 658 | `namoro_equipe` | `call finais_pose_feliz(ne_rota) from _namoro_equipe_pose` |
| 659 | `namoro_equipe` | `call finais_fala(ne_rota, ne_b) from _namoro_equipe_b` |
| 676 | `namoro_apoio_entrega` | `call mensagem_recebida_entrada("joice") from _namoro_apoio_mensagem` |

</details>

<!-- story-docs:end -->
