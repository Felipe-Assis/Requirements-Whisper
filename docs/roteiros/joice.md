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
| `joice_encontro` · `if not joice_convite_casa and not joice_prefere_fora and im_semana_atual in (1, 2, 4, 7)` · linha 73 | Aceitar combinar uma visita quando ela estiver em casa | `joice_convite_casa = True` |
| `joice_encontro` · `if not joice_convite_casa and not joice_prefere_fora and im_semana_atual in (1, 2, 4, 7)` · linha 76 | Preferir os encontros no campus e no café | `joice_prefere_fora = True` |
| `joice_semana_1` · linha 102 | Olhar os rascunhos e ouvir o que ela queria destacar | `joice_escolha = "ouvir"` |
| `joice_semana_1` · linha 107 | Comparar o desenho com uma tela cheia de botões | `joice_escolha = "estudar"` |
| `joice_semana_1` · linha 112 | Dizer que hoje você precisa de uma conversa mais leve | `joice_escolha = "pausa"` |
| `joice_semana_1` · `if item_caneta and not caneta_emprestada_para and "joice" not in caneta_gestos` · linha 120 | Emprestar a caneta | `caneta_evento("emprestada", "joice")` |
| `joice_semana_1` · `if item_caneta and not caneta_emprestada_para and "joice" not in caneta_gestos` · linha 125 | Ficar com a caneta para suas anotações | Resposta: joice "Claro. O lápis está aqui justamente para essas horas." |
| `joice_semana_2` · linha 142 | Contar uma experiência que você já viveu no estágio | `joice_escolha = "compartilhar"`; `call joice_compartilhar_projeto from _joice_cafe_projeto` |
| `joice_semana_2` · linha 145 | Ouvir o que está pesando no projeto dela | `joice_escolha = "ouvir"` |
| `joice_semana_2` · linha 151 | Ficar um pouco sem discutir trabalho | `joice_escolha = "pausa"` |
| `joice_semana_2` · linha 168 | Ela pediu mais cinco minutos. | Resposta: joice "Vou respeitar. Raramente um móvel me entende." |
| `joice_semana_2` · linha 170 | Eu também precisava sentar. | Resposta: joice "Então fica. Não precisa inventar assunto." |
| `joice_semana_3` · linha 193 | Oferecer ajuda para anotar os movimentos | `joice_escolha = "estudar"`; `favor_aceitar("concurso_joice")` |
| `joice_semana_3` · linha 199 | Ouvir por que essa peça importa para ela | `joice_escolha = "ouvir"` |
| `joice_semana_4` · linha 218 | Compartilhar uma situação concreta do estágio | `joice_escolha = "compartilhar"`; `call joice_compartilhar_projeto from _joice_prazos_projeto` |
| `joice_semana_4` · linha 221 | Admitir que hoje precisa só de companhia | `joice_escolha = "pausa"`; `joice_escolha = "abraco"`; `joice_escolha = "companhia"` |
| `joice_semana_4` · linha 226 | Aceitar um abraço | `joice_escolha = "abraco"` |
| `joice_semana_4` · linha 229 | Preferir só a companhia | `joice_escolha = "companhia"` |
| `joice_semana_4` · linha 232 | Perguntar como ela escolheu o que adiar | `joice_escolha = "ouvir"` |
| `joice_semana_5` · linha 255 | Ouvir a frustração dela | `joice_escolha = "ouvir"` |
| `joice_semana_5` · linha 259 | Compartilhar uma preocupação, sem pedir que ela resolva | `joice_escolha = "compartilhar"`; `call joice_compartilhar_projeto from _joice_chuva_projeto` |
| `joice_semana_5` · linha 262 | Propor um intervalo sem assuntos de trabalho | `joice_escolha = "pausa"` |
| `joice_semana_5` · linha 276 | Serve para guardar preocupação. | Resposta: joice "Só se tiver fundo. Hoje eu trouxe bastante." |
| `joice_semana_5` · linha 278 | Eu levaria um lanche. | Resposta: joice "Prioridade correta. A minha ia sair com fome e uma ideia ruim." |
| `joice_semana_6` · linha 295 | Pedir que ela conte a decisão que deu mais trabalho | `joice_escolha = "ouvir"` |
| `joice_semana_6` · linha 308 | Guardar as duas lado a lado. | Resposta: joice "Sim. Não quero que pareça que comecei sabendo." |
| `joice_semana_6` · linha 310 | Pedir que conte o que mudou no teste. | Resposta: joice "A costura puxava. No papel eu só via a forma; com movimento, vi o problema." |
| `joice_semana_6` · linha 313 | Compartilhar uma revisão que você viveu no estágio | `joice_escolha = "compartilhar"`; `call joice_compartilhar_projeto from _joice_revisao_projeto` |
| `joice_semana_7` · linha 341 | Perguntar uma coisa que não tenha relação com trabalho | `joice_escolha = "passear"` |
| `joice_semana_7` · linha 345 | Dizer que você gosta da companhia mesmo sem novidades | `joice_escolha = "pausa"` |
| `joice_semana_7` · linha 349 | Contar uma experiência do estágio, depois perguntar se ela quer mudar de assunto | `joice_escolha = "compartilhar"`; `call joice_compartilhar_projeto from _joice_passeio_projeto` |
| `joice_semana_8` · linha 367 | Comemorar o trabalho dela e perguntar qual desenho ela vai guardar | `joice_escolha = "celebrar"` |
| `joice_semana_8` · linha 370 | Contar uma experiência que ficou com você | `joice_escolha = "compartilhar"`; `call joice_compartilhar_projeto from _joice_celebracao_projeto` |
| `joice_semana_8` · linha 373 | Dizer que ainda está organizando o que sente | `joice_escolha = "pausa"` |
| `joice_compartilhar_projeto` · `if joice_previa is not None` · linha 390 | Mostrar uma cópia da interface | `call screen joice_previa_projeto(joice_previa)`; `joice_comentario = joice_previa_comentario(joice_previa)`; `return` |
| `joice_compartilhar_projeto` · `if joice_previa is not None` · linha 403 | Contar uma experiência do estágio | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `joice_olhar_caderno` · linha 432 | Abrir o caderno de Joice | `joice_caderno_visto.add(im_semana_atual)`; `call screen joice_caderno` |
| `joice_olhar_caderno` · linha 437 | Continuar a conversa | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 3 | `joice_apresentacao` | `if joice_intro_vista` |
| 27 | `joice_convite_legado` | `if joice_era_sem_convite and semana < 8` |
| 33 | `joice_encontro` | `if not joice_encontro_disponivel()` |
| 39 | `joice_encontro` | `if not joice_conhecida` |
| 48 | `joice_encontro` | `if caneta_emprestada_para == "joice"` |
| 53 | `joice_encontro` | `if im_semana_atual == 1` |
| 55 | `joice_encontro` | `elif im_semana_atual == 2` |
| 57 | `joice_encontro` | `elif im_semana_atual == 3` |
| 59 | `joice_encontro` | `elif im_semana_atual == 4` |
| 61 | `joice_encontro` | `elif im_semana_atual == 5` |
| 63 | `joice_encontro` | `elif im_semana_atual == 6` |
| 65 | `joice_encontro` | `elif im_semana_atual == 7` |
| 67 | `joice_encontro` | `else` |
| 69 | `joice_encontro` | `if not joice_convite_casa and not joice_prefere_fora and im_semana_atual in (1, 2, 4, 7)` |
| 92 | `joice_semana_1` | `if im_semana_atual == 1 and im_local == "joice_campus" and joice_roupa() == "campus" and 6 <= game_hour < 18` |
| 116 | `joice_semana_1` | `if item_caneta and not caneta_emprestada_para and "joice" not in caneta_gestos` |
| 121 | `joice_semana_1` | `if joice_emprestar_caneta()` |
| 134 | `joice_semana_2` | `if im_local == "joice_cafe"` |
| 136 | `joice_semana_2` | `else` |
| 154 | `joice_semana_2` | `if im_local == "joice_cafe"` |
| 156 | `joice_semana_2` | `else` |
| 158 | `joice_semana_2` | `if im_semana_atual == 2 and im_local == "joice_cafe" and joice_roupa() == "casual_preto" and 6 <= game_hour < 18` |
| 173 | `joice_semana_2` | `if im_local == "joice_cafe"` |
| 174 | `joice_semana_2` | `if joice_escolha != "pausa"` |
| 177 | `joice_semana_2` | `else` |
| 183 | `joice_semana_3` | `if im_local == "joice_casa"` |
| 186 | `joice_semana_3` | `else` |
| 211 | `joice_semana_4` | `if 2 in joice_encontros and joice_encontros[2]["escolha"] == "ouvir"` |
| 213 | `joice_semana_4` | `else` |
| 238 | `joice_semana_4` | `if 2 in joice_encontros and joice_encontros[2]["escolha"] == "ouvir"` |
| 246 | `joice_semana_5` | `if im_local == "joice_casa"` |
| 249 | `joice_semana_5` | `else` |
| 266 | `joice_semana_5` | `if im_semana_atual == 5 and im_local == "joice_casa" and joice_roupa() == "chuva" and 6 <= game_hour < 18` |
| 286 | `joice_semana_6` | `if im_local == "joice_casa"` |
| 288 | `joice_semana_6` | `else` |
| 298 | `joice_semana_6` | `if im_semana_atual == 6 and im_local == "joice_casa" and joice_roupa() == "casa" and (game_hour >= 16 or game_hour < 6)` |
| 324 | `joice_semana_7` | `if im_local == "joice_passeio"` |
| 326 | `joice_semana_7` | `else` |
| 330 | `joice_semana_7` | `if im_semana_atual == 7 and im_local == "joice_passeio" and joice_roupa() == "praia" and 6 <= game_hour < 18` |
| 359 | `joice_semana_8` | `if im_local == "joice_casa"` |
| 361 | `joice_semana_8` | `else` |
| 388 | `joice_compartilhar_projeto` | `if joice_previa is not None` |
| 394 | `joice_compartilhar_projeto` | `if _return` |
| 400 | `joice_compartilhar_projeto` | `else` |
| 406 | `joice_compartilhar_projeto` | `if joice_fato is None` |
| 414 | `joice_compartilhar_projeto` | `if current_route() == "saude"` |
| 416 | `joice_compartilhar_projeto` | `elif current_route() == "startup"` |
| 418 | `joice_compartilhar_projeto` | `else` |
| 429 | `joice_olhar_caderno` | `if not renpy.loadable("images/evolucao/joice/caderno_colecao.png")` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 40 | `show joice campus_neutral at campus_enquadramento()` |
| 46 | `show expression joice_sprite("neutral") as joice at campus_enquadramento()` |
| 70 | `show expression joice_sprite("positive") as joice` |
| 90 | `show joice campus_laugh` |
| 93 | `$ cg_mostrar("j6_campus")` |
| 104 | `show joice campus_thinking` |
| 109 | `show joice campus_thinking` |
| 114 | `show joice campus_caring` |
| 117 | `show joice campus_neutral` |
| 123 | `show joice campus_positive` |
| 126 | `show joice campus_positive` |
| 128 | `show joice campus_positive` |
| 138 | `show expression joice_sprite("thinking") as joice` |
| 147 | `show expression joice_sprite("neutral") as joice` |
| 153 | `show expression joice_sprite("positive") as joice` |
| 159 | `$ cg_mostrar("j7_casual_preto")` |
| 172 | `show expression joice_sprite("positive") as joice` |
| 189 | `show expression joice_sprite("thinking") as joice` |
| 201 | `show expression joice_sprite("neutral") as joice` |
| 204 | `show expression joice_sprite("positive") as joice` |
| 215 | `show joice campus_thinking` |
| 223 | `show joice campus_caring` |
| 235 | `show joice campus_laugh` |
| 237 | `show joice campus_neutral` |
| 240 | `show joice campus_positive` |
| 252 | `show expression joice_sprite("thinking") as joice` |
| 264 | `show expression joice_sprite("neutral") as joice` |
| 267 | `$ cg_mostrar("j8_chuva")` |
| 280 | `show expression joice_sprite("positive") as joice` |
| 290 | `show expression joice_sprite("thinking") as joice` |
| 299 | `$ cg_mostrar("j9_casa_noite" if time_period() == "noite" else "j9_casa")` |
| 316 | `show expression joice_sprite("neutral") as joice` |
| 318 | `show expression joice_sprite("positive") as joice` |
| 331 | `$ cg_mostrar("j10_praia")` |
| 338 | `show expression joice_sprite("thinking") as joice` |
| 343 | `show expression joice_sprite("neutral") as joice` |
| 347 | `show expression joice_sprite("positive") as joice` |
| 353 | `show expression joice_sprite("positive") as joice` |
| 364 | `show expression joice_sprite("thinking") as joice` |
| 375 | `show expression joice_sprite("neutral") as joice` |
| 377 | `show expression joice_sprite("positive") as joice` |
| 378 | `$ cg_mostrar("j5_casa" if im_local == "joice_casa" else "j5_campus")` |
| 395 | `show expression joice_sprite("thinking") as joice` |
| 398 | `show expression joice_sprite("positive") as joice` |
| 407 | `show expression joice_sprite("neutral") as joice` |
| 413 | `show expression joice_sprite("thinking") as joice` |
| 420 | `show expression joice_sprite("neutral") as joice` |
| 423 | `show expression joice_sprite("positive") as joice` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 54 | `joice_encontro` | `call joice_semana_1 from _joice_semana_1` |
| 56 | `joice_encontro` | `call joice_semana_2 from _joice_semana_2` |
| 58 | `joice_encontro` | `call joice_semana_3 from _joice_semana_3` |
| 60 | `joice_encontro` | `call joice_semana_4 from _joice_semana_4` |
| 62 | `joice_encontro` | `call joice_semana_5 from _joice_semana_5` |
| 64 | `joice_encontro` | `call joice_semana_6 from _joice_semana_6` |
| 66 | `joice_encontro` | `call joice_semana_7 from _joice_semana_7` |
| 68 | `joice_encontro` | `call joice_semana_8 from _joice_semana_8` |
| 89 | `joice_semana_1` | `call joice_olhar_caderno from _joice_caderno_s1` |
| 144 | `joice_semana_2` | `call joice_compartilhar_projeto from _joice_cafe_projeto` |
| 191 | `joice_semana_3` | `call joice_olhar_caderno from _joice_caderno_s3` |
| 220 | `joice_semana_4` | `call joice_compartilhar_projeto from _joice_prazos_projeto` |
| 261 | `joice_semana_5` | `call joice_compartilhar_projeto from _joice_chuva_projeto` |
| 293 | `joice_semana_6` | `call joice_olhar_caderno from _joice_caderno_s6` |
| 315 | `joice_semana_6` | `call joice_compartilhar_projeto from _joice_revisao_projeto` |
| 351 | `joice_semana_7` | `call joice_compartilhar_projeto from _joice_passeio_projeto` |
| 372 | `joice_semana_8` | `call joice_compartilhar_projeto from _joice_celebracao_projeto` |
| 392 | `joice_compartilhar_projeto` | `call screen joice_previa_projeto(joice_previa)` |
| 435 | `joice_olhar_caderno` | `call screen joice_caderno` |

</details>

<!-- story-docs:end -->
## Fontes de estado e agenda

- [game/data/joice.rpy](../../game/data/joice.rpy) · rotina, POIs e imagens.
- [game/logic/joice.rpy](../../game/logic/joice.rpy) · presença, convite, memória e chat.
- [game/logic/joice_previa.rpy](../../game/logic/joice_previa.rpy) · cópia da interface e comentários.
- [game/data/favores_mundo.rpy](../../game/data/favores_mundo.rpy) · jardim, retrato e objetos.
