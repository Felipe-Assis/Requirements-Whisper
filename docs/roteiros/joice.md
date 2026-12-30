# Joice — amizade, criação e convivência

Joice é amiga do protagonista e estudante de moda e design, presente nas três campanhas. Ela tem estudos, limites e decisões próprias. O arco acompanha oito temas semanais; não exige romance e não dá aprovação técnica ao projeto do estágio. Conversar sobre o trabalho, ouvir o dela, fazer uma pausa e preferir encontros fora de casa são escolhas de convivência.

## Percurso semanal

| Semana | Encontro previsto | Tema e variantes |
|---|---|---|
| 1 | Campus | Recortes da coleção; ouvir o que ela quer destacar ou compartilhar expectativa do estágio. |
| 2 | Café | Limites da semana; conversa, preocupação ou pausa. Casual preto e seu gesto de chiclete quando o conjunto de arquivos está disponível. |
| 3 | Casa por convite ou campus | Peça bonita em movimento; oferecer observação aceita `concurso_joice`; ouvir não aceita o favor em silêncio. |
| 4 | Campus | Compartilhar situação do estágio, pedir companhia/abraço com consentimento ou ouvir como ela escolheu adiar. |
| 5 | Casa por convite ou campus | Chuva e pausa; tecido que não funciona, preocupação própria ou tempo sem trabalho. |
| 6 | Casa por convite ou campus | Revisão do desenho; ouvir a simplificação e guardar versões ou compartilhar uma revisão do estágio. |
| 7 | Praça ou campus | Companhia sem trabalho; passeio, pausa ou conversa breve sobre o estágio. Look praia no passeio previsto quando disponível. |
| 8 | Casa por convite ou campus | Comemoração de estudos, sem chamar a sequência de coleção pronta; celebrar, contar experiência ou admitir sentimentos ainda abertos. |

As oportunidades seguem a agenda real do bloco principal. Um encontro de semana não é recuperado fingindo presença posterior. Saves anteriores que ainda não conhecem Joice recebem uma oportunidade de apresentação no campus, sem lembranças implícitas.

## Convite de casa e memória

Após oportunidades de encontro nas semanas 1, 2, 4 ou 7, Joice pode convidar para combinar visitas. Aceitar liga `joice_convite_casa`; preferir campus e café liga `joice_prefere_fora`. Sem convite, os encontros previstos em casa migram para o campus. Só um POI de encontro é válido por ocasião. A disponibilidade no celular fica desligada durante a conversa presencial.

`joice_encontros` conserva semana, rota, escolha e local. `joice_fatos` registra apenas marcos do estágio que o jogador compartilhou; ela não conhece automaticamente todos os registros. A prévia de interface é uma cópia: comentário sobre composição não é execução de testes nem alteração da oficina. Caneta emprestada volta num encontro posterior; texto de chat distingue empréstimo em aberto e devolução.

## Histórias conectadas

- [Bonita quando se move](favores/03-concurso-joice.md): ajuda inicial pode ser aceita na semana 3, mas preparar, confirmar, evento/relato e retorno são acontecimentos separados. Confirmar o plano exige o encontro da semana 6.
- [Campus pelo avesso](favores/08-campus-avesso.md): dois passeios e seleção com destino explícito para as fotografias.
- [Uma foto só minha e jardim](favores/09-foto-joice.md): retrato exige dois encontros; jardim é independente do retrato e precisa de convite e presença.
- [Final, agora vai](favores/17-versoes-joice.md): o arquivo salvo por cima do original, a cópia testada e o recado de cada versão.
- [Um convite](favores/22-um-convite.md): o encontro com ela, a partir de 10 de afinidade, moldado pelo que vocês viveram.
- [Uma página para os desenhos](favores/21-pagina-joice.md): os desenhos dela numa página, o ateliê e a lojinha que vai de bilhete a painel e a robô.

## Visita aos projetos

Na semana 6 de cada rota há um encontro opcional com Joice e um colega: Davi na Startup, César na Saúde e Edson no Corporativo. Ela participa como pessoa de fora, sem ver dado real. Recusar ou não conhecer Joice só pula a cena. Nada muda em amizade, registros, avaliação ou final; `joice_projetos` guarda as escolhas para uma fala na semana 8. Fonte: [game/story/joice_projetos.rpy](../../game/story/joice_projetos.rpy).

## Direção de arte e som

Cinco roupas de base: campus, casa, passeio, chuva e celebração, cada uma com estados neutral/thinking/positive; campus também tem caring/laugh. Casual preto e praia acrescentam três gestos cada e só entram se o conjunto completo estiver carregável. O casual preto usa chiclete na posição de pausa/thinking, por decisão de encenação própria do look. Os favores usam sua seleção específica de roupa; a troca do encontro semanal não troca automaticamente os figurinos das CGs do retrato e do concurso.

CGs acompanham situações e condições: `j6_campus` no encontro 1 diurno; `j7_casual_preto` no encontro 2 quando a cena o permite; `j8_chuva` na pausa em casa da semana 5 diurna; `j9_casa`/`j9_casa_noite` na revisão da semana 6 com local/roupa/horário previstos; `j10_praia` no passeio diurno da semana 7 com look praia; `j5_casa` ou `j5_campus` na comemoração. Os nomes efetivamente chamados e os gates estão no índice abaixo. Retrato, jardim e concurso possuem CGs nas respectivas fichas.

O som acompanha ambiente e atividade (Joice, casa, campus, café, chuva ou noite). Há reações curtas selecionadas por fala; não se trata de dublagem integral. A regra de direção fica em [game/logic/audio_local.rpy](../../game/logic/audio_local.rpy) e os arquivos em [game/data/audio_local.json](../../game/data/audio_local.json).

## Escolhas e recursos do arco

Fonte: [game/story/joice.rpy](../../game/story/joice.rpy).
<!-- story-docs:begin game/story/joice.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `joice_apresentacao` · linha 10 | Ouvir a mensagem de [NOME_JOICE] | Resposta: joice "(mensagem) É hj que vc manda as candidaturas, né? Tô torcendo 💛 Vai na vaga que te der mais vontade de conhecer." |
| `joice_apresentacao` · linha 18 | Responder depois e continuar procurando as vagas | Resposta: "{i}Você deixa o áudio separado para ouvir com calma. O campus continua sendo um lugar para conversar quando houver tempo.{/i}" |
| `joice_encontro` · `if not joice_convite_casa and not joice_prefere_fora and im_semana_atual in (1, 2, 4, 7)` · linha 91 | Aceitar combinar uma visita quando ela estiver em casa | `joice_convite_casa = True` |
| `joice_encontro` · `if not joice_convite_casa and not joice_prefere_fora and im_semana_atual in (1, 2, 4, 7)` · linha 94 | Preferir os encontros no campus e no café | `joice_prefere_fora = True` |
| `joice_semana_1` · linha 145 | Olhar os rascunhos e ouvir o que ela queria destacar | `joice_escolha = "ouvir"` |
| `joice_semana_1` · linha 150 | Comparar o desenho com uma tela cheia de botões | `joice_escolha = "estudar"` |
| `joice_semana_1` · linha 155 | Dizer que hoje você precisa de uma conversa mais leve | `joice_escolha = "pausa"` |
| `joice_semana_1` · linha 160 | Contar do almoço | Resposta: joice "Com sobremesa? Então o dia já tá ganho!" |
| `joice_semana_1` · linha 162 | Contar de uma bobagem que fez você rir | Resposta: joice "Essa eu vou guardar. Amanhã eu conto pra alguém como se fosse minha." |
| `joice_semana_1` · `if item_caneta and not caneta_emprestada_para and "joice" not in caneta_gestos` · linha 168 | Emprestar a caneta | `caneta_evento("emprestada", "joice")` |
| `joice_semana_1` · `if item_caneta and not caneta_emprestada_para and "joice" not in caneta_gestos` · linha 173 | Ficar com a caneta para suas anotações | Resposta: joice "Claro. O lápis tá aqui pra essas horas." |
| `joice_semana_2` · linha 203 | Contar uma experiência que você já viveu no estágio | `joice_escolha = "compartilhar"`; `call joice_compartilhar_projeto from _joice_cafe_projeto` |
| `joice_semana_2` · linha 206 | Ouvir o que está pesando no projeto dela | `joice_escolha = "ouvir"` |
| `joice_semana_2` · linha 212 | Ficar um pouco sem discutir trabalho | `joice_escolha = "pausa"`; `g1_escurece("j7_casual_preto")`; `g1_escurece()` |
| `joice_semana_2` · linha 231 | Ela pediu mais cinco minutos. | Resposta: joice "Vou respeitar. É raro um móvel me entender." |
| `joice_semana_2` · linha 233 | Eu também precisava sentar. | Resposta: joice "Então fica. Não precisa inventar assunto." |
| `joice_semana_3` · linha 263 | Oferecer ajuda para anotar os movimentos | `joice_escolha = "estudar"`; `favor_aceitar("concurso_joice")` |
| `joice_semana_3` · linha 269 | Ouvir por que essa peça importa para ela | `joice_escolha = "ouvir"` |
| `joice_semana_4` · linha 290 | Falar de como foi a semana no estágio | `joice_escolha = "compartilhar"`; `call joice_compartilhar_projeto from _joice_prazos_projeto` |
| `joice_semana_4` · linha 293 | Admitir que hoje precisa só de companhia | `joice_escolha = "pausa"`; `joice_aproxima()`; `joice_escolha = "abraco"`; `joice_de_pe = campus_na_mesa() and joice_roupa() == "campus"`; `campus_corte("quadro")`; `cam25_foco(0.51, 0.06, z=1.10, t=2.4, desfoque=6.0)`; `campus_corte("mesa")`; `joice_escolha = "companhia"` |
| `joice_semana_4` · linha 299 | Aceitar um abraço | `joice_escolha = "abraco"`; `joice_de_pe = campus_na_mesa() and joice_roupa() == "campus"`; `campus_corte("quadro")`; `cam25_foco(0.51, 0.06, z=1.10, t=2.4, desfoque=6.0)`; `campus_corte("mesa")` |
| `joice_semana_4` · linha 314 | Preferir só a companhia | `joice_escolha = "companhia"` |
| `joice_semana_4` · linha 317 | Perguntar como ela escolheu o que adiar | `joice_escolha = "ouvir"` |
| `joice_semana_5` · linha 351 | Ouvir a frustração dela | `joice_escolha = "ouvir"` |
| `joice_semana_5` · linha 355 | Falar do estágio sem pedir uma solução | `joice_escolha = "compartilhar"`; `call joice_compartilhar_projeto from _joice_chuva_projeto` |
| `joice_semana_5` · linha 358 | Propor um intervalo sem assuntos de trabalho | `joice_escolha = "pausa"`; `joice_janela()`; `g1_escurece("j8_chuva")`; `joice_camera()`; `g1_escurece()` |
| `joice_semana_5` · linha 376 | Serve para guardar preocupação. | Resposta: joice "Só se tiver fundo, que hoje eu trouxe bastante." |
| `joice_semana_5` · linha 378 | Eu levaria um lanche. | Resposta: joice "Faz mais sentido que a minha. Eu ia sair com fome e com uma ideia ruim." |
| `joice_semana_6` · linha 416 | Pedir que ela conte a decisão que deu mais trabalho | `joice_escolha = "ouvir"`; `g1_escurece("j9_casa_noite" if time_period() == "noite" else "j9_casa")`; `g1_escurece()` |
| `joice_semana_6` · linha 431 | Guardar as duas lado a lado. | Resposta: joice "Isso. Não quero que pareça que eu já comecei sabendo." |
| `joice_semana_6` · linha 433 | Pedir que conte o que mudou no teste. | Resposta: joice "A costura puxava. No papel eu via a forma, mas o problema só apareceu com movimento." |
| `joice_semana_6` · linha 436 | Contar o que você precisou rever no estágio | `joice_escolha = "compartilhar"`; `call joice_compartilhar_projeto from _joice_revisao_projeto` |
| `joice_semana_6` · linha 445 | Uma calma | Resposta: joice "Boa. Hoje o dia já fez barulho demais." |
| `joice_semana_6` · linha 448 | Uma para cantar junto | Resposta: joice "Então canta mesmo, hein? Eu começo errado, e você me corrige." |
| `joice_semana_7` · linha 479 | Perguntar uma coisa que não tenha relação com trabalho | `joice_escolha = "passear"` |
| `joice_semana_7` · linha 485 | Perto do mar, sem hora para voltar | Resposta: joice "Eu vou junto. Levo a canga, e você escolhe onde tem sombra." |
| `joice_semana_7` · linha 487 | Em casa, sem ninguém me chamar | Resposta: joice "Também vale. Nesse dia eu nem mando mensagem, mando no dia seguinte." |
| `joice_semana_7` · linha 489 | Dizer que você gosta da companhia mesmo sem novidades | `joice_escolha = "pausa"` |
| `joice_semana_7` · linha 493 | Falar do estágio e perguntar se ela quer mudar de assunto | `joice_escolha = "compartilhar"`; `call joice_compartilhar_projeto from _joice_passeio_projeto` |
| `joice_semana_8` · linha 516 | Comemorar o trabalho dela e perguntar qual desenho ela vai guardar | `joice_escolha = "celebrar"` |
| `joice_semana_8` · linha 519 | Contar uma experiência que ficou com você | `joice_escolha = "compartilhar"`; `call joice_compartilhar_projeto from _joice_celebracao_projeto` |
| `joice_semana_8` · linha 522 | Dizer que ainda está organizando o que sente | `joice_escolha = "pausa"` |
| `joice_compartilhar_projeto` · `if joice_previa is not None` · linha 554 | Mostrar uma cópia da interface | `call screen joice_previa_projeto(joice_previa)`; `joice_comentario = joice_previa_comentario(joice_previa)`; `return` |
| `joice_compartilhar_projeto` · `if joice_previa is not None` · linha 567 | Falar do estágio sem mostrar a tela | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `joice_compartilhar_projeto` · `if joice_fato is None` · linha 574 | Errar na frente de todo mundo | Resposta: joice "Ah, esse medo eu conheço. Eu erro primeiro na frente do manequim, que não comenta nada." |
| `joice_compartilhar_projeto` · `if joice_fato is None` · linha 576 | Não saber o que perguntar | Resposta: joice "Então pergunta isso: ‘o que eu devia estar perguntando?’ Já me salvou numa aula." |
| `joice_compartilhar_projeto` · linha 592 | Dizer que eu não sabia | Resposta: joice "Eu ensaio essa frase no espelho, e na hora sai outra coisa." |
| `joice_compartilhar_projeto` · linha 594 | Decidir sem ter certeza | Resposta: joice "Sei como é. Antes de cortar tecido eu meço três vezes, e ainda corto de olho meio fechado." |
| `joice_olhar_caderno` · linha 606 | Abrir o caderno de Joice | `joice_caderno_visto.add(im_semana_atual)`; `call screen joice_caderno`; `call pagina_joice_abrir from _pagina_joice_abrir_caderno` |
| `joice_olhar_caderno` · linha 613 | Continuar a conversa | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 3 | `joice_apresentacao` | `if joice_intro_vista` |
| 27 | `joice_convite_legado` | `if joice_era_sem_convite and semana < 8` |
| 33 | `joice_encontro` | `if not joice_encontro_disponivel()` |
| 41 | `joice_encontro` | `if campus_na_mesa()` |
| 48 | `joice_encontro` | `if not joice_conhecida` |
| 57 | `joice_encontro` | `if im_local == "joice_passeio"` |
| 62 | `joice_encontro` | `else` |
| 65 | `joice_encontro` | `if caneta_emprestada_para == "joice"` |
| 71 | `joice_encontro` | `if im_semana_atual == 1` |
| 73 | `joice_encontro` | `elif im_semana_atual == 2` |
| 75 | `joice_encontro` | `elif im_semana_atual == 3` |
| 77 | `joice_encontro` | `elif im_semana_atual == 4` |
| 79 | `joice_encontro` | `elif im_semana_atual == 5` |
| 81 | `joice_encontro` | `elif im_semana_atual == 6` |
| 83 | `joice_encontro` | `elif im_semana_atual == 7` |
| 85 | `joice_encontro` | `else` |
| 87 | `joice_encontro` | `if not joice_convite_casa and not joice_prefere_fora and im_semana_atual in (1, 2, 4, 7)` |
| 97 | `joice_encontro` | `if im_semana_atual == 2` |
| 105 | `joice_encontro` | `if im_local == "joice_casa" and not (plano_nome() or "").startswith("joice_casa_")` |
| 107 | `joice_encontro` | `elif (plano_nome() or "").startswith("campus_sala_quadro")` |
| 116 | `joice_levanta` | `if campus_na_mesa() and joice_roupa() == "campus"` |
| 129 | `joice_semana_1` | `if im_semana_atual == 1 and im_local == "joice_campus" and joice_roupa() == "campus" and time_period() != "noite"` |
| 141 | `joice_semana_1` | `if not renpy.showing("joice")` |
| 164 | `joice_semana_1` | `if item_caneta and not caneta_emprestada_para and "joice" not in caneta_gestos` |
| 169 | `joice_semana_1` | `if joice_emprestar_caneta()` |
| 184 | `joice_semana_2` | `if im_local == "joice_cafe"` |
| 187 | `joice_semana_2` | `else` |
| 189 | `joice_semana_2` | `if im_local == "joice_cafe" and not joice_lugar` |
| 195 | `joice_semana_2` | `else` |
| 197 | `joice_semana_2` | `if joice_lugar` |
| 215 | `joice_semana_2` | `if im_local == "joice_cafe"` |
| 217 | `joice_semana_2` | `else` |
| 219 | `joice_semana_2` | `if im_semana_atual == 2 and im_local == "joice_cafe" and joice_roupa() == "casual_preto" and time_period() != "noite"` |
| 236 | `joice_semana_2` | `if im_local == "joice_cafe"` |
| 237 | `joice_semana_2` | `if joice_escolha != "pausa"` |
| 241 | `joice_semana_2` | `else` |
| 247 | `joice_semana_3` | `if im_local == "joice_casa"` |
| 250 | `joice_semana_3` | `else` |
| 253 | `joice_semana_3` | `if im_local == "joice_casa"` |
| 283 | `joice_semana_4` | `if 2 in joice_encontros and joice_encontros[2]["escolha"] == "ouvir"` |
| 285 | `joice_semana_4` | `else` |
| 303 | `joice_semana_4` | `if joice_de_pe` |
| 310 | `joice_semana_4` | `if joice_de_pe` |
| 323 | `joice_semana_4` | `if 2 in joice_encontros and joice_encontros[2]["escolha"] == "ouvir"` |
| 327 | `joice_semana_4` | `if joice_escolha != "abraco":  # no abraço ela já se levantou` |
| 334 | `joice_semana_5` | `if im_local == "joice_casa"` |
| 337 | `joice_semana_5` | `else` |
| 340 | `joice_semana_5` | `if im_local == "joice_casa" and not joice_lugar` |
| 347 | `joice_semana_5` | `else` |
| 363 | `joice_semana_5` | `if im_semana_atual == 5 and im_local == "joice_casa" and joice_roupa() == "chuva" and time_period() != "noite"` |
| 382 | `joice_semana_5` | `if joice_lugar == "sofa"` |
| 384 | `joice_semana_5` | `else` |
| 391 | `joice_semana_6` | `if im_local == "joice_casa"` |
| 393 | `joice_semana_6` | `else` |
| 395 | `joice_semana_6` | `if im_local == "joice_casa" and not joice_lugar` |
| 401 | `joice_semana_6` | `else` |
| 407 | `joice_semana_6` | `if im_local == "joice_casa" and joice_roupa() == "casa"` |
| 419 | `joice_semana_6` | `if im_semana_atual == 6 and im_local == "joice_casa" and joice_roupa() == "casa" and (game_hour >= 16 or game_hour < 6)` |
| 451 | `joice_semana_6` | `if im_local == "joice_casa"` |
| 453 | `joice_semana_6` | `else` |
| 459 | `joice_semana_7` | `if im_local == "joice_passeio"` |
| 461 | `joice_semana_7` | `else` |
| 465 | `joice_semana_7` | `if im_semana_atual == 7 and im_local == "joice_passeio" and joice_roupa() == "praia" and time_period() != "noite"` |
| 498 | `joice_semana_7` | `if im_local == "joice_passeio"` |
| 500 | `joice_semana_7` | `if namorando()` |
| 507 | `joice_semana_8` | `if im_local == "joice_casa"` |
| 509 | `joice_semana_8` | `else` |
| 526 | `joice_semana_8` | `if favor_estado("versoes_joice")["concluido"]` |
| 529 | `joice_semana_8` | `if current_route() in joice_projetos` |
| 531 | `joice_semana_8` | `if current_route() == "saude"` |
| 533 | `joice_semana_8` | `elif current_route() == "startup"` |
| 535 | `joice_semana_8` | `else` |
| 544 | `joice_semana_8` | `if namorando()` |
| 552 | `joice_compartilhar_projeto` | `if joice_previa is not None` |
| 558 | `joice_compartilhar_projeto` | `if _return` |
| 564 | `joice_compartilhar_projeto` | `else` |
| 570 | `joice_compartilhar_projeto` | `if joice_fato is None` |
| 583 | `joice_compartilhar_projeto` | `if current_route() == "saude"` |
| 585 | `joice_compartilhar_projeto` | `elif current_route() == "startup"` |
| 587 | `joice_compartilhar_projeto` | `else` |
| 603 | `joice_olhar_caderno` | `if not renpy.loadable("images/evolucao/joice/caderno_colecao.png")` |
| 610 | `joice_olhar_caderno` | `if _return == "pagina"` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 49 | `show expression joice_sprite("neutral") as joice at joice_enquadramento()` |
| 60 | `show expression joice_sprite("neutral") as joice at g1_vem(800, 0.30, 1010, 0.74)` |
| 63 | `show expression joice_sprite("neutral") as joice at joice_enquadramento()` |
| 88 | `show expression joice_sprite("positive") as joice at joice_enquadramento()` |
| 118 | `show expression joice_sprite("positive") as joice at joice_enquadramento()` |
| 127 | `show expression joice_sprite("laugh") as joice at joice_enquadramento()` |
| 132 | `$ cg_mostrar("j6_campus")` |
| 142 | `show expression joice_sprite("laugh") as joice at joice_enquadramento()` |
| 147 | `show expression joice_sprite("thinking") as joice at joice_enquadramento()` |
| 152 | `show expression joice_sprite("thinking") as joice at joice_enquadramento()` |
| 157 | `show expression joice_sprite("caring") as joice at joice_enquadramento()` |
| 165 | `show expression joice_sprite("neutral") as joice at joice_enquadramento()` |
| 171 | `show expression joice_sprite("positive") as joice at joice_enquadramento()` |
| 174 | `show expression joice_sprite("positive") as joice at joice_enquadramento()` |
| 176 | `show expression joice_sprite("positive") as joice at joice_enquadramento()` |
| 193 | `show expression joice_sprite("thinking") as joice at joice_enquadramento()` |
| 196 | `show expression joice_sprite("thinking") as joice at joice_enquadramento()` |
| 208 | `show expression joice_sprite("neutral") as joice at joice_enquadramento()` |
| 214 | `show expression joice_sprite("positive") as joice at joice_enquadramento()` |
| 221 | `$ cg_mostrar("j7_casual_preto")` |
| 235 | `show expression joice_sprite("positive") as joice at joice_enquadramento()` |
| 256 | `show expression joice_sprite("neutral") as joice at joice_enquadramento()` |
| 259 | `show expression joice_sprite("thinking") as joice at joice_enquadramento()` |
| 271 | `show expression joice_sprite("neutral") as joice at joice_enquadramento()` |
| 274 | `show expression joice_sprite("positive") as joice at joice_enquadramento()` |
| 287 | `show expression joice_sprite("thinking") as joice at joice_enquadramento()` |
| 295 | `show expression joice_sprite("caring") as joice at joice_enquadramento()` |
| 306 | `show joice abraco_neutral at planos_pessoa(980, 1167, 0.74)` |
| 312 | `show expression joice_sprite("caring") as joice at joice_enquadramento()` |
| 320 | `show expression joice_sprite("laugh") as joice at joice_enquadramento()` |
| 322 | `show expression joice_sprite("neutral") as joice at joice_enquadramento()` |
| 325 | `show expression joice_sprite("positive") as joice at joice_enquadramento()` |
| 344 | `show expression joice_sprite("thinking") as joice at joice_enquadramento()` |
| 348 | `show expression joice_sprite("thinking") as joice at joice_enquadramento()` |
| 360 | `show expression joice_sprite("neutral") as joice at joice_enquadramento()` |
| 365 | `$ cg_mostrar("j8_chuva")` |
| 380 | `show expression joice_sprite("positive") as joice at joice_enquadramento()` |
| 399 | `show expression joice_sprite("thinking") as joice at joice_enquadramento()` |
| 402 | `show expression joice_sprite("thinking") as joice at joice_enquadramento()` |
| 411 | `show expression joice_sprite("thinking") as joice at joice_enquadramento()` |
| 421 | `$ cg_mostrar("j9_casa_noite" if time_period() == "noite" else "j9_casa")` |
| 439 | `show expression joice_sprite("neutral") as joice at joice_enquadramento()` |
| 442 | `show expression joice_sprite("positive") as joice at joice_enquadramento()` |
| 467 | `$ cg_mostrar("j10_praia")` |
| 475 | `show expression joice_sprite("thinking") as joice at joice_enquadramento()` |
| 481 | `show expression joice_sprite("neutral") as joice at joice_enquadramento()` |
| 491 | `show expression joice_sprite("positive") as joice at joice_enquadramento()` |
| 497 | `show expression joice_sprite("positive") as joice at joice_enquadramento()` |
| 512 | `show expression joice_sprite("thinking") as joice at joice_enquadramento()` |
| 524 | `show expression joice_sprite("neutral") as joice at joice_enquadramento()` |
| 527 | `show expression joice_sprite("neutral") as joice at joice_enquadramento()` |
| 530 | `show expression joice_sprite("neutral") as joice at joice_enquadramento()` |
| 537 | `show expression joice_sprite("positive") as joice at joice_enquadramento()` |
| 539 | `$ cg_mostrar("j5_casa" if im_local == "joice_casa" else "j5_campus")` |
| 559 | `show expression joice_sprite("thinking") as joice at joice_enquadramento()` |
| 562 | `show expression joice_sprite("positive") as joice at joice_enquadramento()` |
| 571 | `show expression joice_sprite("neutral") as joice at joice_enquadramento()` |
| 582 | `show expression joice_sprite("thinking") as joice at joice_enquadramento()` |
| 589 | `show expression joice_sprite("neutral") as joice at joice_enquadramento()` |
| 597 | `show expression joice_sprite("positive") as joice at joice_enquadramento()` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 72 | `joice_encontro` | `call joice_semana_1 from _joice_semana_1` |
| 74 | `joice_encontro` | `call joice_semana_2 from _joice_semana_2` |
| 76 | `joice_encontro` | `call joice_semana_3 from _joice_semana_3` |
| 78 | `joice_encontro` | `call joice_semana_4 from _joice_semana_4` |
| 80 | `joice_encontro` | `call joice_semana_5 from _joice_semana_5` |
| 82 | `joice_encontro` | `call joice_semana_6 from _joice_semana_6` |
| 84 | `joice_encontro` | `call joice_semana_7 from _joice_semana_7` |
| 86 | `joice_encontro` | `call joice_semana_8 from _joice_semana_8` |
| 126 | `joice_semana_1` | `call joice_olhar_caderno from _joice_caderno_s1` |
| 178 | `joice_semana_1` | `call joice_levanta from _joice_levanta_s1` |
| 205 | `joice_semana_2` | `call joice_compartilhar_projeto from _joice_cafe_projeto` |
| 261 | `joice_semana_3` | `call joice_olhar_caderno from _joice_caderno_s3` |
| 292 | `joice_semana_4` | `call joice_compartilhar_projeto from _joice_prazos_projeto` |
| 328 | `joice_semana_4` | `call joice_levanta from _joice_levanta_s4` |
| 357 | `joice_semana_5` | `call joice_compartilhar_projeto from _joice_chuva_projeto` |
| 386 | `joice_semana_5` | `call joice_semana_5_noite from _jc_joice_semana_5_noite` |
| 406 | `joice_semana_6` | `call joice_olhar_caderno from _joice_caderno_s6` |
| 438 | `joice_semana_6` | `call joice_compartilhar_projeto from _joice_revisao_projeto` |
| 495 | `joice_semana_7` | `call joice_compartilhar_projeto from _joice_passeio_projeto` |
| 501 | `joice_semana_7` | `call namoro_palmeiras from _namoro_palmeiras` |
| 521 | `joice_semana_8` | `call joice_compartilhar_projeto from _joice_celebracao_projeto` |
| 545 | `joice_semana_8` | `call namoro_brinde from _namoro_brinde` |
| 556 | `joice_compartilhar_projeto` | `call screen joice_previa_projeto(joice_previa)` |
| 609 | `joice_olhar_caderno` | `call screen joice_caderno` |
| 611 | `joice_olhar_caderno` | `call pagina_joice_abrir from _pagina_joice_abrir_caderno` |

</details>

<!-- story-docs:end -->
### Semana 5 · Quando a luz acaba

Na visita da chuva, a noite pode terminar com o jogo opcional "Só a lanterna".

Fonte: [game/story/joice_noite.rpy](../../game/story/joice_noite.rpy).

<!-- story-docs:begin game/story/joice_noite.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `joice_semana_5_noite` · `if not (plano_nome() or "").endswith("_noite")` · linha 11 | Esperar a chuva aliviar aqui (usa o resto da tarde) | `cam25_sai(0)`; `jc_espera_a_noite()`; `joice_sentar()`; `joice_sentar("sofa")`; `joice_camera()` |
| `joice_semana_5_noite` · `if not (plano_nome() or "").endswith("_noite")` · linha 23 | Ir embora antes que piore | `return` |
| `joice_semana_5_noite` · linha 37 | Procurar uma vela com ela | `call jc_lanterna_jogo from _jc_joice_lanterna`; `jump joice_espera_a_luz` |
| `joice_semana_5_noite` · linha 46 | Esperar a luz voltar no sofá | `jc_passa_tempo(20)`; `return` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 4 | `joice_semana_5_noite` | `if im_semana_atual != 5 or joice_lugar != "sofa" or joice_roupa() != "chuva" or jc_feitos.get("lanterna")` |
| 7 | `joice_semana_5_noite` | `if not (plano_nome() or "").endswith("_noite")` |
| 41 | `joice_semana_5_noite` | `if not _return` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 8 | `show expression joice_sprite("neutral") as joice at joice_enquadramento()` |
| 18 | `scene bg joice_casa_chuva_noite` |
| 20 | `show expression joice_sprite("neutral") as joice at joice_enquadramento()` |
| 31 | `scene bg joice_sofa_apagao` |
| 32 | `show expression joice_sprite("thinking") as joice at joice_enquadramento(), jc_no_escuro` |
| 42 | `scene bg joice_sofa_apagao` |
| 43 | `show expression joice_sprite("thinking") as joice at joice_enquadramento(), jc_no_escuro` |
| 51 | `scene bg joice_sofa_chuva_noite` |
| 52 | `show expression joice_sprite("neutral") as joice at joice_enquadramento()` |
| 56 | `scene bg joice_sofa_vela` |
| 58 | `show joice desenha_neutral at joice_enquadramento(), jc_na_vela` |
| 72 | `scene bg joice_sofa_chuva_noite` |
| 73 | `show expression joice_sprite("positive") as joice at joice_enquadramento()` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 40 | `joice_semana_5_noite` | `call jc_lanterna_jogo from _jc_joice_lanterna` |
| 66 | `joice_semana_5_noite` | `call screen jc_desenho_tela(em_cena=True)` |

</details>

<!-- story-docs:end -->

### Semana 6 · Joice perto dos projetos

Um encontro opcional por rota: a sessão de teste na Startup, os pacientes inventados na Saúde e a etiqueta que só dizia "pronto" no Corporativo.

Fonte: [game/story/joice_projetos.rpy](../../game/story/joice_projetos.rpy).

<!-- story-docs:begin game/story/joice_projetos.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `joice_projeto_startup` · linha 36 | Combinar com ela na sexta de manhã | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `joice_projeto_startup` · linha 38 | Agradecer e deixar para outra vez | `return` |
| `joice_projeto_startup` · linha 58 | A conta de ensaio, de uma estudante inventada | `jp_conta = "ensaio"` |
| `joice_projeto_startup` · linha 62 | A do [NOME_ST_MOBILE], que já está aberta | `jp_conta = "davi"` |
| `joice_projeto_startup` · linha 70 | A de uma usuária do beta, com o nome escondido | `jp_conta = "usuaria"` |
| `joice_projeto_startup` · linha 98 | Segurar a ajuda e perguntar o que ela esperava encontrar | `jp_apoio = "perguntar"`; `cam25_foco(0.42, 0.24, z=1.20, t=1.8)` |
| `joice_projeto_startup` · linha 103 | Apontar a última opção da lista | `jp_apoio = "apontar"`; `cam25_foco(0.42, 0.24, z=1.20, t=1.8)` |
| `joice_projeto_startup` · linha 112 | Perguntar se ela está gostando do app | `jp_apoio = "opiniao"`; `cam25_foco(0.42, 0.24, z=1.20, t=1.8)` |
| `joice_projeto_saude` · linha 151 | Juntar os dois cafés num só | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `joice_projeto_saude` · linha 153 | Ficar em casa hoje | `return` |
| `joice_projeto_saude` · linha 182 | A idade, o bairro e a data ainda apontam para alguém | Resposta: developer_test "Isso! O nome sai, mas dá pra saber quem é." |
| `joice_projeto_saude` · linha 184 | Daria para trocar o bairro também | Resposta: developer_test "E aí eu troco a idade, o trabalho, a data da consulta... Se eu esquecer um, ainda dá pra achar a pessoa." |
| `joice_projeto_saude` · linha 203 | Alguém que trocou de telefone três vezes | Resposta: developer_test "E qual é o telefone atual? Ninguém me disse. Anotado!" |
| `joice_projeto_saude` · linha 206 | Alguém que veio com a neta e esqueceu o documento | Resposta: developer_test "Sem documento. E veio com a neta. Dois casos. Anotado!" |
| `joice_projeto_corporativo` · linha 236 | Descer para um café | Resposta: "{i}Você arruma a mochila e desce até o térreo.{/i}" |
| `joice_projeto_corporativo` · linha 238 | Deixar para outro dia | `return` |
| `joice_projeto_corporativo` · linha 269 | O que foi feito | Resposta: co_solicitante "Isso! Trocou o cabo, escreve ‘troquei o cabo’." |
| `joice_projeto_corporativo` · linha 272 | Quem mexeu e quando | Resposta: co_solicitante "Ajuda, porque eu já ligo pra pessoa certa. Mas eu ainda chego lá sem saber no que mexeram." |
| `joice_projeto_corporativo` · linha 274 | ‘Pode testar’ | Resposta: co_solicitante "Testar o quê? Aí eu tenho que ligar de novo!" |
| `joice_projeto_corporativo` · linha 290 | Quem veste | Resposta: co_solicitante "Quem veste. Se não ficou bom, eu quero poder devolver a peça." |
| `joice_projeto_corporativo` · linha 293 | Quem costurou | Resposta: co_solicitante "Quem costurou sempre acha que ficou bom. Só que quem tá na rua com a peça sou eu. Se não ficou, eu quero poder devolver." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 29 | `joice_projeto_startup` | `if not joice_projeto_pode("startup")` |
| 147 | `joice_projeto_saude` | `if not joice_projeto_pode("saude")` |
| 232 | `joice_projeto_corporativo` | `if not joice_projeto_pode("corporativo")` |
| 244 | `joice_projeto_corporativo` | `if game_hour < 17` |
| 250 | `joice_projeto_corporativo` | `if time_period() == "noite"` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 44 | `play music music_office_concentrated_2 fadein 1.0` |
| 46 | `scene bg startup_coworking_aberto` |
| 47 | `show joice campus_neutral at g1_vem(430, 0.30, 380, 0.48)` |
| 48 | `show st_mobile chegada at planos_posicao(right_zoom, x=690)` |
| 52 | `show joice campus_positive` |
| 54 | `show st_mobile neutral at planos_posicao(right_zoom, x=690)` |
| 65 | `show joice campus_laugh` |
| 67 | `show st_mobile serious at planos_posicao(right_zoom, x=690)` |
| 72 | `show st_mobile serious at planos_posicao(right_zoom, x=690)` |
| 75 | `show joice campus_thinking` |
| 81 | `scene bg startup_coworking_chegada` |
| 82 | `show joice campus_neutral at planos_posicao(left_zoom, x=800)` |
| 83 | `show st_mobile neutral at planos_posicao(right_zoom)` |
| 88 | `show joice campus_thinking` |
| 93 | `show st_mobile thinking at planos_posicao(right_zoom)` |
| 108 | `show st_mobile serious at planos_posicao(right_zoom)` |
| 116 | `show st_mobile thinking at planos_posicao(right_zoom)` |
| 120 | `show st_mobile neutral at planos_posicao(right_zoom)` |
| 123 | `show joice campus_neutral` |
| 128 | `show joice campus_thinking` |
| 130 | `show st_mobile serious at planos_posicao(right_zoom)` |
| 132 | `show joice campus_neutral` |
| 134 | `show st_mobile neutral at planos_posicao(right_zoom)` |
| 136 | `show joice campus_laugh` |
| 160 | `play music music_home_reflecting fadein 1.0` |
| 162 | `scene bg cafe_esquina_exterior_dia` |
| 163 | `show developer_test retorno_thinking at g1_pe(1320, 0.48)` |
| 170 | `show joice campus_neutral at g1_vem(300, 0.34, 700, 0.58)` |
| 175 | `show joice campus_laugh` |
| 186 | `show joice campus_thinking` |
| 190 | `show developer_test retorno at g1_pe(1320, 0.48)` |
| 193 | `show joice campus_positive` |
| 195 | `show developer_test retorno_positive at g1_pe(1320, 0.48)` |
| 198 | `show developer_test retorno_thinking at g1_pe(1320, 0.48)` |
| 200 | `show developer_test retorno at g1_pe(1320, 0.48)` |
| 204 | `show developer_test retorno_thinking at g1_pe(1320, 0.48)` |
| 207 | `show developer_test retorno_thinking at g1_pe(1320, 0.48)` |
| 209 | `show joice campus_neutral` |
| 213 | `show developer_test retorno at g1_pe(1320, 0.48)` |
| 217 | `show developer_test retorno_positive at g1_pe(1320, 0.48)` |
| 219 | `show joice campus_laugh` |
| 247 | `play music music_home_reflecting fadein 1.0` |
| 249 | `scene bg cafe_torre_terreo_dia` |
| 251 | `scene bg cafe_torre_terreo_noite` |
| 252 | `show joice campus_neutral at g1_pe(560, 0.60)` |
| 255 | `show co_solicitante retorno at g1_vem(860, 0.34, 1180, 0.62)` |
| 260 | `show co_solicitante retorno_positive at g1_pe(1180, 0.62)` |
| 264 | `show co_solicitante retorno_thinking at g1_pe(1180, 0.62)` |
| 270 | `show co_solicitante retorno_positive at g1_pe(1180, 0.62)` |
| 276 | `show joice campus_thinking` |
| 279 | `show co_solicitante retorno_positive at g1_pe(1180, 0.62)` |
| 281 | `show joice campus_laugh` |
| 283 | `show joice campus_neutral` |
| 285 | `show co_solicitante retorno at g1_pe(1180, 0.62)` |
| 291 | `show co_solicitante retorno_positive at g1_pe(1180, 0.62)` |
| 294 | `show co_solicitante retorno_thinking at g1_pe(1180, 0.62)` |
| 297 | `show joice campus_positive` |
| 301 | `show joice campus_neutral` |
| 303 | `show co_solicitante retorno_positive at g1_pe(1180, 0.62)` |
| 317 | `scene black` |

</details>

<!-- story-docs:end -->

### Durante o expediente · Joice no celular

Doze contatos curtos, quatro por rota. Ela conta um problema do ateliê, e quem está por perto comenta.

Fonte: [game/story/joice_celular.rpy](../../game/story/joice_celular.rpy).

<!-- story-docs:begin game/story/joice_celular.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `joice_cel_sa_s2` · linha 28 | Sugerir que ela pergunte quando a última saia atrapalhou | Resposta: joice "(mensagem) Perguntei. Ela pedala e a outra saia prendeu na corrente. E eu aqui pensando em botar quatro bolsos 😅" |
| `joice_cel_sa_s2` · linha 30 | Responder que é o tipo de palavra que vocês circulam em vermelho | Resposta: joice "(mensagem) Circulei. Ela viu e contou que pedala e que a outra saia prendeu na corrente. Viva a caneta vermelha." |
| `joice_cel_sa_s3` · linha 46 | Tem. Para quando o próximo ‘e se’ não muda nada | Resposta: joice "(áudio) Ah, então a falta de luz sai. Sem luz ninguém costura mesmo." |
| `joice_cel_sa_s3` · linha 48 | Não tem. Você só escolhe onde parar | Resposta: joice "(áudio) Escolhi: linha, agulha e dedo. O resto a caloura me pergunta na hora." |
| `joice_cel_sa_s5` · linha 70 | O que está escrito na tela? | Resposta: developer_coding "Isso. Lê pra gente: o que aparece na tela?" |
| `joice_cel_sa_s5` · linha 72 | Qual é o tamanho do papel? | Resposta: developer_coding "Pode ser, mas a impressora já deve estar reclamando de alguma coisa. O que aparece na tela?" |
| `joice_cel_sa_s6` · linha 97 | Votar no lençol velho | Resposta: joice "(mensagem) Ganhou o lençol. Ainda bem, pq a manga ficou curta 😅" |
| `joice_cel_sa_s6` · linha 99 | Votar em cortar logo | Resposta: joice "(mensagem) Desculpa, ignorei seu voto 😅 Testei no lençol e a manga ficou curta. A amizade continua, né?" |
| `joice_cel_st_s2` · linha 115 | Perguntar o que elas vestiram na última chuva | Resposta: joice "(mensagem) Três correram, uma usou sacola de mercado e a outra nem saiu. Ninguém falou em capa. Não gostei da resposta, mas valeu por perguntar 😅" |
| `joice_cel_st_s2` · linha 117 | Responder que amigas dizem sim para tudo | Resposta: joice "(mensagem) Dizem mesmo. Perguntei então o que elas vestiram na última chuva. Uma usou sacola de mercado. A sacola é a minha concorrente." |
| `joice_cel_st_s3` · linha 142 | Um alfinete | Resposta: st_mobile "Isso!" |
| `joice_cel_st_s3` · linha 144 | Um risco de giz | Resposta: st_mobile "Serve! Se errar, sai com a mão. Só não segura o pano. Pra segurar..." |
| `joice_cel_st_s4` · linha 166 | É de um dos três, e você anota de qual | Resposta: joice "(mensagem) Tá. Vou escolher um antes que eles briguem 😅" |
| `joice_cel_st_s4` · linha 168 | Divide o centímetro também | Resposta: joice "(mensagem) Em três de novo? Vc quer que eu não almoce hj 😅" |
| `joice_cel_st_s5` · linha 191 | Perguntar qual dos números paga o tecido | Resposta: joice "(mensagem) As duas perguntas. Adorei as 412 curtidas, mas vou responder à minha tia" |
| `joice_cel_st_s5` · linha 193 | Comemorar as curtidas e as duas perguntas | Resposta: joice "(mensagem) Comemorei as 412 curtidas e as duas perguntas tb. Aí fui responder. Vai que alguém encomenda a jaqueta" |
| `joice_cel_co_s2` · linha 210 | Descobrir antes por que começou | Resposta: joice "(mensagem) Tá, vc venceu. Vou perguntar pras mais antigas daqui" |
| `joice_cel_co_s2` · linha 212 | Testar numa manga só | Resposta: joice "(mensagem) Testei sem tirar nada. Ficou certinha! Agora quero saber por que mandaram tirar 😅" |
| `joice_cel_co_s3` · linha 240 | Fala para ela não usar | Resposta: co_dev "Obrigado! Alguém aqui tem juízo." |
| `joice_cel_co_s3` · linha 243 | É só uma festa | Resposta: joice "(mensagem) Foi o que ela disse! Com essas palavras." |
| `joice_cel_co_s4` · linha 262 | Mandar uma foto só da caixa | Resposta: joice "(áudio) Olha aí a minha faixa! Ficou meio quadrada no seu desenho, mas é ela." |
| `joice_cel_co_s4` · linha 264 | Perguntar se a faixa aguenta | Resposta: joice "(áudio) Aguenta, se eu cuidar das duas costuras, que é nelas que arrebenta. No meio ninguém puxa." |
| `joice_cel_co_s5` · linha 284 | Sempre que desse para voltar atrás | Resposta: co_legado "Então você já começa melhor do que eu, que costurei muita coisa direto." |
| `joice_cel_co_s5` · linha 286 | Só se a cliente fosse indecisa | Resposta: co_legado "Toda cliente é. Umas avisam." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 20 | `joice_cel_sa_s2` | `if not joice_celular_pode("sa_s2")` |
| 36 | `joice_cel_sa_s3` | `if not joice_celular_pode("sa_s3")` |
| 54 | `joice_cel_sa_s5` | `if not joice_celular_pode("sa_s5")` |
| 90 | `joice_cel_sa_s6` | `if not joice_celular_pode("sa_s6")` |
| 108 | `joice_cel_st_s2` | `if not joice_celular_pode("st_s2")` |
| 123 | `joice_cel_st_s3` | `if not joice_celular_pode("st_s3")` |
| 157 | `joice_cel_st_s4` | `if not joice_celular_pode("st_s4")` |
| 183 | `joice_cel_st_s5` | `if not joice_celular_pode("st_s5")` |
| 202 | `joice_cel_co_s2` | `if not joice_celular_pode("co_s2")` |
| 228 | `joice_cel_co_s3` | `if not joice_celular_pode("co_s3")` |
| 253 | `joice_cel_co_s4` | `if not joice_celular_pode("co_s4")` |
| 270 | `joice_cel_co_s5` | `if not joice_celular_pode("co_s5")` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 24 | `show joice portrait at retrato_remoto` |
| 40 | `show joice portrait at retrato_remoto` |
| 60 | `show joice portrait at retrato_remoto` |
| 63 | `show developer_coding thinking at sa_lugar(left_zoom)` |
| 78 | `show developer_coding neutral at sa_lugar(left_zoom)` |
| 94 | `show joice portrait at retrato_remoto` |
| 112 | `show joice portrait at retrato_remoto` |
| 128 | `show joice portrait at retrato_remoto` |
| 131 | `show st_mobile neutral at st_lugar("perto")` |
| 162 | `show joice portrait at retrato_remoto` |
| 170 | `show st_techlead neutral at st_lugar("vidro")` |
| 187 | `show joice portrait at retrato_remoto` |
| 206 | `show joice portrait at retrato_remoto` |
| 214 | `show co_legado thinking` |
| 218 | `show co_legado neutral` |
| 224 | `show co_legado serious` |
| 232 | `show joice portrait at retrato_remoto` |
| 235 | `show co_dev mesa_serious` |
| 257 | `show joice portrait at retrato_remoto` |
| 274 | `show joice portrait at retrato_remoto` |
| 278 | `show co_legado neutral at corp_pos(900, 0.62)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 23 | `joice_cel_sa_s2` | `call mensagem_recebida_entrada("joice") from _jc_sa_s2` |
| 39 | `joice_cel_sa_s3` | `call mensagem_recebida_entrada("joice") from _jc_sa_s3` |
| 57 | `joice_cel_sa_s5` | `call chamada_recebida_entrada("joice") from _jc_sa_s5` |
| 93 | `joice_cel_sa_s6` | `call mensagem_recebida_entrada("joice") from _jc_sa_s6` |
| 111 | `joice_cel_st_s2` | `call mensagem_recebida_entrada("joice") from _jc_st_s2` |
| 126 | `joice_cel_st_s3` | `call chamada_recebida_entrada("joice") from _jc_st_s3` |
| 161 | `joice_cel_st_s4` | `call mensagem_recebida_entrada("joice") from _jc_st_s4` |
| 186 | `joice_cel_st_s5` | `call mensagem_recebida_entrada("joice") from _jc_st_s5` |
| 205 | `joice_cel_co_s2` | `call mensagem_recebida_entrada("joice") from _jc_co_s2` |
| 231 | `joice_cel_co_s3` | `call mensagem_recebida_entrada("joice") from _jc_co_s3` |
| 256 | `joice_cel_co_s4` | `call mensagem_recebida_entrada("joice") from _jc_co_s4` |
| 273 | `joice_cel_co_s5` | `call mensagem_recebida_entrada("joice") from _jc_co_s5` |

</details>

<!-- story-docs:end -->

## Fontes de estado e agenda

- [game/data/joice.rpy](../../game/data/joice.rpy) · rotina, POIs e imagens.
- [game/logic/joice.rpy](../../game/logic/joice.rpy) · presença, convite, memória e chat.
- [game/logic/joice_previa.rpy](../../game/logic/joice_previa.rpy) · cópia da interface e comentários.
- [game/data/favores_mundo.rpy](../../game/data/favores_mundo.rpy) · jardim, retrato e objetos.
