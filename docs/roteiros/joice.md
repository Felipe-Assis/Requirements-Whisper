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
| `joice_apresentacao` · linha 10 | Ouvir a mensagem de [NOME_JOICE] | Resposta: joice "(mensagem) Hoje é o dia das candidaturas, né? Estou torcendo por você. Escolhe uma coisa que dê vontade de conhecer, não só um título bonito." |
| `joice_apresentacao` · linha 18 | Responder depois e continuar procurando as vagas | Resposta: "{i}Você deixa o áudio separado para ouvir com calma. O campus continua sendo um lugar para conversar quando houver tempo.{/i}" |
| `joice_encontro` · `if not joice_convite_casa and not joice_prefere_fora and im_semana_atual in (1, 2, 4, 7)` · linha 86 | Aceitar combinar uma visita quando ela estiver em casa | `joice_convite_casa = True` |
| `joice_encontro` · `if not joice_convite_casa and not joice_prefere_fora and im_semana_atual in (1, 2, 4, 7)` · linha 89 | Preferir os encontros no campus e no café | `joice_prefere_fora = True` |
| `joice_semana_1` · linha 121 | Olhar os rascunhos e ouvir o que ela queria destacar | `joice_escolha = "ouvir"` |
| `joice_semana_1` · linha 126 | Comparar o desenho com uma tela cheia de botões | `joice_escolha = "estudar"` |
| `joice_semana_1` · linha 131 | Dizer que hoje você precisa de uma conversa mais leve | `joice_escolha = "pausa"` |
| `joice_semana_1` · `if item_caneta and not caneta_emprestada_para and "joice" not in caneta_gestos` · linha 139 | Emprestar a caneta | `caneta_evento("emprestada", "joice")` |
| `joice_semana_1` · `if item_caneta and not caneta_emprestada_para and "joice" not in caneta_gestos` · linha 144 | Ficar com a caneta para suas anotações | Resposta: joice "Claro. O lápis está aqui justamente para essas horas." |
| `joice_semana_2` · linha 165 | Contar uma experiência que você já viveu no estágio | `joice_escolha = "compartilhar"`; `call joice_compartilhar_projeto from _joice_cafe_projeto` |
| `joice_semana_2` · linha 168 | Ouvir o que está pesando no projeto dela | `joice_escolha = "ouvir"` |
| `joice_semana_2` · linha 174 | Ficar um pouco sem discutir trabalho | `joice_escolha = "pausa"`; `g1_escurece("j7_casual_preto")`; `g1_escurece()` |
| `joice_semana_2` · linha 193 | Ela pediu mais cinco minutos. | Resposta: joice "Vou respeitar. Raramente um móvel me entende." |
| `joice_semana_2` · linha 195 | Eu também precisava sentar. | Resposta: joice "Então fica. Não precisa inventar assunto." |
| `joice_semana_3` · linha 225 | Oferecer ajuda para anotar os movimentos | `joice_escolha = "estudar"`; `favor_aceitar("concurso_joice")` |
| `joice_semana_3` · linha 231 | Ouvir por que essa peça importa para ela | `joice_escolha = "ouvir"` |
| `joice_semana_4` · linha 251 | Compartilhar uma situação concreta do estágio | `joice_escolha = "compartilhar"`; `call joice_compartilhar_projeto from _joice_prazos_projeto` |
| `joice_semana_4` · linha 254 | Admitir que hoje precisa só de companhia | `joice_escolha = "pausa"`; `joice_de_pe = campus_na_mesa() and joice_roupa() == "campus"`; `campus_corte("quadro")`; `cam25_foco(0.51, 0.22, z=1.20, t=2.2, desfoque=5.0)`; `joice_aproxima()`; `joice_escolha = "abraco"`; `cam25_foco(0.51, 0.24, z=1.42, t=2.4, desfoque=8.0)`; `joice_escolha = "companhia"`; `campus_corte("mesa")` |
| `joice_semana_4` · linha 269 | Aceitar um abraço | `joice_escolha = "abraco"`; `cam25_foco(0.51, 0.24, z=1.42, t=2.4, desfoque=8.0)` |
| `joice_semana_4` · linha 274 | Preferir só a companhia | `joice_escolha = "companhia"` |
| `joice_semana_4` · linha 281 | Perguntar como ela escolheu o que adiar | `joice_escolha = "ouvir"` |
| `joice_semana_5` · linha 305 | Ouvir a frustração dela | `joice_escolha = "ouvir"` |
| `joice_semana_5` · linha 309 | Compartilhar uma preocupação, sem pedir que ela resolva | `joice_escolha = "compartilhar"`; `call joice_compartilhar_projeto from _joice_chuva_projeto` |
| `joice_semana_5` · linha 312 | Propor um intervalo sem assuntos de trabalho | `joice_escolha = "pausa"`; `joice_janela()`; `g1_escurece("j8_chuva")`; `joice_camera()`; `g1_escurece()` |
| `joice_semana_5` · linha 330 | Serve para guardar preocupação. | Resposta: joice "Só se tiver fundo. Hoje eu trouxe bastante." |
| `joice_semana_5` · linha 332 | Eu levaria um lanche. | Resposta: joice "Prioridade correta. A minha ia sair com fome e uma ideia ruim." |
| `joice_semana_6` · linha 359 | Pedir que ela conte a decisão que deu mais trabalho | `joice_escolha = "ouvir"`; `g1_escurece("j9_casa_noite" if time_period() == "noite" else "j9_casa")`; `g1_escurece()` |
| `joice_semana_6` · linha 374 | Guardar as duas lado a lado. | Resposta: joice "Sim. Não quero que pareça que comecei sabendo." |
| `joice_semana_6` · linha 376 | Pedir que conte o que mudou no teste. | Resposta: joice "A costura puxava. No papel eu só via a forma; com movimento, vi o problema." |
| `joice_semana_6` · linha 379 | Compartilhar uma revisão que você viveu no estágio | `joice_escolha = "compartilhar"`; `call joice_compartilhar_projeto from _joice_revisao_projeto` |
| `joice_semana_7` · linha 417 | Perguntar uma coisa que não tenha relação com trabalho | `joice_escolha = "passear"` |
| `joice_semana_7` · linha 421 | Dizer que você gosta da companhia mesmo sem novidades | `joice_escolha = "pausa"` |
| `joice_semana_7` · linha 425 | Contar uma experiência do estágio, depois perguntar se ela quer mudar de assunto | `joice_escolha = "compartilhar"`; `call joice_compartilhar_projeto from _joice_passeio_projeto` |
| `joice_semana_8` · linha 446 | Comemorar o trabalho dela e perguntar qual desenho ela vai guardar | `joice_escolha = "celebrar"` |
| `joice_semana_8` · linha 449 | Contar uma experiência que ficou com você | `joice_escolha = "compartilhar"`; `call joice_compartilhar_projeto from _joice_celebracao_projeto` |
| `joice_semana_8` · linha 452 | Dizer que ainda está organizando o que sente | `joice_escolha = "pausa"` |
| `joice_compartilhar_projeto` · `if joice_previa is not None` · linha 482 | Mostrar uma cópia da interface | `call screen joice_previa_projeto(joice_previa)`; `joice_comentario = joice_previa_comentario(joice_previa)`; `return` |
| `joice_compartilhar_projeto` · `if joice_previa is not None` · linha 495 | Contar uma experiência do estágio | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `joice_olhar_caderno` · linha 524 | Abrir o caderno de Joice | `joice_caderno_visto.add(im_semana_atual)`; `call screen joice_caderno` |
| `joice_olhar_caderno` · linha 529 | Continuar a conversa | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 3 | `joice_apresentacao` | `if joice_intro_vista` |
| 27 | `joice_convite_legado` | `if joice_era_sem_convite and semana < 8` |
| 33 | `joice_encontro` | `if not joice_encontro_disponivel()` |
| 39 | `joice_encontro` | `if campus_na_mesa()` |
| 45 | `joice_encontro` | `if not joice_conhecida` |
| 52 | `joice_encontro` | `if im_local == "joice_passeio"` |
| 57 | `joice_encontro` | `else` |
| 60 | `joice_encontro` | `if caneta_emprestada_para == "joice"` |
| 66 | `joice_encontro` | `if im_semana_atual == 1` |
| 68 | `joice_encontro` | `elif im_semana_atual == 2` |
| 70 | `joice_encontro` | `elif im_semana_atual == 3` |
| 72 | `joice_encontro` | `elif im_semana_atual == 4` |
| 74 | `joice_encontro` | `elif im_semana_atual == 5` |
| 76 | `joice_encontro` | `elif im_semana_atual == 6` |
| 78 | `joice_encontro` | `elif im_semana_atual == 7` |
| 80 | `joice_encontro` | `else` |
| 82 | `joice_encontro` | `if not joice_convite_casa and not joice_prefere_fora and im_semana_atual in (1, 2, 4, 7)` |
| 108 | `joice_semana_1` | `if im_semana_atual == 1 and im_local == "joice_campus" and joice_roupa() == "campus" and 6 <= game_hour < 18` |
| 135 | `joice_semana_1` | `if item_caneta and not caneta_emprestada_para and "joice" not in caneta_gestos` |
| 140 | `joice_semana_1` | `if joice_emprestar_caneta()` |
| 154 | `joice_semana_2` | `if im_local == "joice_cafe"` |
| 156 | `joice_semana_2` | `else` |
| 159 | `joice_semana_2` | `if joice_lugar` |
| 177 | `joice_semana_2` | `if im_local == "joice_cafe"` |
| 179 | `joice_semana_2` | `else` |
| 181 | `joice_semana_2` | `if im_semana_atual == 2 and im_local == "joice_cafe" and joice_roupa() == "casual_preto" and 6 <= game_hour < 18` |
| 198 | `joice_semana_2` | `if im_local == "joice_cafe"` |
| 199 | `joice_semana_2` | `if joice_escolha != "pausa"` |
| 203 | `joice_semana_2` | `else` |
| 209 | `joice_semana_3` | `if im_local == "joice_casa"` |
| 212 | `joice_semana_3` | `else` |
| 215 | `joice_semana_3` | `if im_local == "joice_casa"` |
| 244 | `joice_semana_4` | `if 2 in joice_encontros and joice_encontros[2]["escolha"] == "ouvir"` |
| 246 | `joice_semana_4` | `else` |
| 259 | `joice_semana_4` | `if joice_de_pe` |
| 265 | `joice_semana_4` | `else` |
| 271 | `joice_semana_4` | `if joice_de_pe` |
| 277 | `joice_semana_4` | `if joice_de_pe` |
| 287 | `joice_semana_4` | `if 2 in joice_encontros and joice_encontros[2]["escolha"] == "ouvir"` |
| 296 | `joice_semana_5` | `if im_local == "joice_casa"` |
| 299 | `joice_semana_5` | `else` |
| 317 | `joice_semana_5` | `if im_semana_atual == 5 and im_local == "joice_casa" and joice_roupa() == "chuva" and 6 <= game_hour < 18` |
| 341 | `joice_semana_6` | `if im_local == "joice_casa"` |
| 343 | `joice_semana_6` | `else` |
| 345 | `joice_semana_6` | `if im_local == "joice_casa" and joice_roupa() == "casa"` |
| 362 | `joice_semana_6` | `if im_semana_atual == 6 and im_local == "joice_casa" and joice_roupa() == "casa" and (game_hour >= 16 or game_hour < 6)` |
| 385 | `joice_semana_6` | `if joice_lugar == "escrivaninha"` |
| 397 | `joice_semana_7` | `if im_local == "joice_passeio"` |
| 399 | `joice_semana_7` | `else` |
| 403 | `joice_semana_7` | `if im_semana_atual == 7 and im_local == "joice_passeio" and joice_roupa() == "praia" and 6 <= game_hour < 18` |
| 430 | `joice_semana_7` | `if im_local == "joice_passeio"` |
| 437 | `joice_semana_8` | `if im_local == "joice_casa"` |
| 439 | `joice_semana_8` | `else` |
| 456 | `joice_semana_8` | `if favor_estado("versoes_joice")["concluido"]` |
| 459 | `joice_semana_8` | `if current_route() in joice_projetos` |
| 461 | `joice_semana_8` | `if current_route() == "saude"` |
| 463 | `joice_semana_8` | `elif current_route() == "startup"` |
| 465 | `joice_semana_8` | `else` |
| 480 | `joice_compartilhar_projeto` | `if joice_previa is not None` |
| 486 | `joice_compartilhar_projeto` | `if _return` |
| 492 | `joice_compartilhar_projeto` | `else` |
| 498 | `joice_compartilhar_projeto` | `if joice_fato is None` |
| 506 | `joice_compartilhar_projeto` | `if current_route() == "saude"` |
| 508 | `joice_compartilhar_projeto` | `elif current_route() == "startup"` |
| 510 | `joice_compartilhar_projeto` | `else` |
| 521 | `joice_olhar_caderno` | `if not renpy.loadable("images/evolucao/joice/caderno_colecao.png")` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 46 | `show expression joice_sprite("neutral") as joice at joice_enquadramento()` |
| 55 | `show expression joice_sprite("neutral") as joice at g1_vem(800, 0.30, 1010, 0.74)` |
| 58 | `show expression joice_sprite("neutral") as joice at joice_enquadramento()` |
| 83 | `show expression joice_sprite("positive") as joice` |
| 106 | `show expression joice_sprite("laugh") as joice` |
| 110 | `$ cg_mostrar("j6_campus")` |
| 123 | `show expression joice_sprite("thinking") as joice` |
| 128 | `show expression joice_sprite("thinking") as joice` |
| 133 | `show expression joice_sprite("caring") as joice` |
| 136 | `show expression joice_sprite("neutral") as joice` |
| 142 | `show expression joice_sprite("positive") as joice` |
| 145 | `show expression joice_sprite("positive") as joice` |
| 147 | `show expression joice_sprite("positive") as joice` |
| 158 | `show expression joice_sprite("thinking") as joice` |
| 170 | `show expression joice_sprite("neutral") as joice` |
| 176 | `show expression joice_sprite("positive") as joice` |
| 183 | `$ cg_mostrar("j7_casual_preto")` |
| 197 | `show expression joice_sprite("positive") as joice` |
| 218 | `show expression joice_sprite("neutral") as joice at joice_enquadramento()` |
| 221 | `show expression joice_sprite("thinking") as joice` |
| 233 | `show expression joice_sprite("neutral") as joice` |
| 236 | `show expression joice_sprite("positive") as joice` |
| 248 | `show expression joice_sprite("thinking") as joice` |
| 256 | `show expression joice_sprite("caring") as joice` |
| 262 | `show joice abraco_neutral at g1_pe(980, 0.70)` |
| 279 | `show expression joice_sprite("caring") as joice at joice_enquadramento()` |
| 284 | `show expression joice_sprite("laugh") as joice` |
| 286 | `show expression joice_sprite("neutral") as joice` |
| 289 | `show expression joice_sprite("positive") as joice` |
| 302 | `show expression joice_sprite("thinking") as joice` |
| 314 | `show expression joice_sprite("neutral") as joice` |
| 319 | `$ cg_mostrar("j8_chuva")` |
| 334 | `show expression joice_sprite("positive") as joice` |
| 349 | `show expression joice_sprite("thinking") as joice at joice_enquadramento()` |
| 353 | `show expression joice_sprite("thinking") as joice` |
| 364 | `$ cg_mostrar("j9_casa_noite" if time_period() == "noite" else "j9_casa")` |
| 382 | `show expression joice_sprite("neutral") as joice` |
| 388 | `show expression joice_sprite("positive") as joice at joice_enquadramento()` |
| 391 | `show expression joice_sprite("positive") as joice` |
| 405 | `$ cg_mostrar("j10_praia")` |
| 413 | `show expression joice_sprite("thinking") as joice` |
| 419 | `show expression joice_sprite("neutral") as joice` |
| 423 | `show expression joice_sprite("positive") as joice` |
| 429 | `show expression joice_sprite("positive") as joice` |
| 442 | `show expression joice_sprite("thinking") as joice` |
| 454 | `show expression joice_sprite("neutral") as joice` |
| 457 | `show expression joice_sprite("neutral") as joice` |
| 460 | `show expression joice_sprite("neutral") as joice` |
| 467 | `show expression joice_sprite("positive") as joice` |
| 469 | `$ cg_mostrar("j5_casa" if im_local == "joice_casa" else "j5_campus")` |
| 487 | `show expression joice_sprite("thinking") as joice` |
| 490 | `show expression joice_sprite("positive") as joice` |
| 499 | `show expression joice_sprite("neutral") as joice` |
| 505 | `show expression joice_sprite("thinking") as joice` |
| 512 | `show expression joice_sprite("neutral") as joice` |
| 515 | `show expression joice_sprite("positive") as joice` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 67 | `joice_encontro` | `call joice_semana_1 from _joice_semana_1` |
| 69 | `joice_encontro` | `call joice_semana_2 from _joice_semana_2` |
| 71 | `joice_encontro` | `call joice_semana_3 from _joice_semana_3` |
| 73 | `joice_encontro` | `call joice_semana_4 from _joice_semana_4` |
| 75 | `joice_encontro` | `call joice_semana_5 from _joice_semana_5` |
| 77 | `joice_encontro` | `call joice_semana_6 from _joice_semana_6` |
| 79 | `joice_encontro` | `call joice_semana_7 from _joice_semana_7` |
| 81 | `joice_encontro` | `call joice_semana_8 from _joice_semana_8` |
| 105 | `joice_semana_1` | `call joice_olhar_caderno from _joice_caderno_s1` |
| 167 | `joice_semana_2` | `call joice_compartilhar_projeto from _joice_cafe_projeto` |
| 223 | `joice_semana_3` | `call joice_olhar_caderno from _joice_caderno_s3` |
| 253 | `joice_semana_4` | `call joice_compartilhar_projeto from _joice_prazos_projeto` |
| 311 | `joice_semana_5` | `call joice_compartilhar_projeto from _joice_chuva_projeto` |
| 357 | `joice_semana_6` | `call joice_olhar_caderno from _joice_caderno_s6` |
| 381 | `joice_semana_6` | `call joice_compartilhar_projeto from _joice_revisao_projeto` |
| 427 | `joice_semana_7` | `call joice_compartilhar_projeto from _joice_passeio_projeto` |
| 451 | `joice_semana_8` | `call joice_compartilhar_projeto from _joice_celebracao_projeto` |
| 484 | `joice_compartilhar_projeto` | `call screen joice_previa_projeto(joice_previa)` |
| 527 | `joice_olhar_caderno` | `call screen joice_caderno` |

</details>

<!-- story-docs:end -->
## Fontes de estado e agenda

- [game/data/joice.rpy](../../game/data/joice.rpy) · rotina, POIs e imagens.
- [game/logic/joice.rpy](../../game/logic/joice.rpy) · presença, convite, memória e chat.
- [game/logic/joice_previa.rpy](../../game/logic/joice_previa.rpy) · cópia da interface e comentários.
- [game/data/favores_mundo.rpy](../../game/data/favores_mundo.rpy) · jardim, retrato e objetos.
