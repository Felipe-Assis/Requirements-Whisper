# Dois camisas 10

**História opcional implementada nas três rotas.** Identificador: `camisas`.

A costureira cortou oito camisas para um time de nove. Dois jogadores se chamam João, e a lista guardou um por cima do outro. A história separa quem é quem, sorteia a 10 e termina, para quem quiser, com a camisa que Danilo quer mandar ao irmão.

## Percurso e calendário

| Etapa | Semanas | Lugar do mapa | Atividade | Energia |
|---|---|---|---|---|
| `preparar` · Nove pessoas, oito camisas | 4–7 | `mercado` | 45 min | -1 |
| `retorno` · Quem fica com a 10 | 5–8 | `aterro` | 30 min | +0 |
| `continuidade` · A camisa que sobrou | 6–8, com a visita combinada | `mercado` | 15 min | +0 |

Custos são da atividade; o trajeto é separado. Janelas não dispensam ordem, presença, tempo e energia disponíveis. Em regra há espera de uma semana entre etapas. As exceções e o contrato comum estão no [guia dos favores](README.md).

## Acontecimentos, escolhas e desfecho

| Decisão | Adequada | Distratoras e o que acontece |
|---|---|---|
| Como separar uma camisa da outra | Um código que nunca muda | Número: há dois pedidos de 10, e número troca. Nome e sobrenome: os dois são João Silva |
| Téo sai e Caíque entra com a mesma camisa | Marcar a saída, a data e o sinal, e passar a A8 para Caíque | Escrever Caíque por cima: o sinal de quarenta muda de dono. Apagar a linha: a camisa pronta deixa de existir na lista |

As distratoras acontecem como ensaio, sem perda, e a revisão é feita em conjunto. Todos os caminhos chegam ao mesmo desfecho. Contar ao time ou deixar Bruno conduzir muda a abertura do retorno.

Exige Joice conhecida. Conclui `nove_camisas` no retorno; a visita final é opcional. As decisões ficam nas escolhas do favor e não entram em `aprendizagem` nem em `registros`.

**Conteúdo técnico.** Identificador não carrega significado e por isso não precisa mudar. Nome, número e tamanho são informação da camisa. Trocar o número da A6 não cria outra camisa, e registrar a saída preserva quem pagou.

**Gesto de interação.** No Aterro, dá para chamar "João!" e ver dois correrem, trocar a camisa de um deles e chamar de novo, e então chamar pelo código. São opções de menu; esperar o João que se atrasa leva ao mesmo ponto.

## Quem joga está na conversa

Não tem rosto, sprite nem mãos na arte. Os outros falam com a pessoa, pelo nome, e cada etapa diz por que ela está ali.

| Etapa | Por que está ali | Perguntas a quem joga |
|---|---|---|
| `preparar` | Você respondeu ao recado de Danilo no mural: "Preciso de alguém de fora que saiba ler uma lista" | Quantas camisas você conta? · Como a gente separa uma camisa da outra? · Você conhece alguém que costure? · Quem é o cliente? (Joice) · Conseguiu ler o nome? · O que você faria no meu lugar? · Tinha um número na escola? (Joice) |
| `retorno` | Danilo pediu que você viesse entregar as camisas | Quer arriscar quem ficou com a 10? · Como você deixaria isso na lista? · Você entrega? · Como ficou? |
| `continuidade` | Você combinou de dar uma opinião | Estou furando a minha própria regra? · Quem ficava na grade por você? |

Cada resposta tem reação própria e nenhuma tem punição.

**Joice entra por você.** A história abre só com Danilo. Quando falta quem corte a nona camisa e borde os códigos, você chama Joice e apresenta os dois. Nas etapas seguintes ela chega com você.

## Elenco, encenação e recursos

**Pessoas:** Danilo e Joice; os dois Joões do time atravessam o gramado, sem fala.

**Salas:** ateliê do Mercado (aberto e à mesa, com as oito camisas na arara) e abrigo do Aterro. O fundo efetivo depende da hora; consultar [game/data/favores_mundo.rpy](../../../game/data/favores_mundo.rpy) e [game/data/favores_joice_trio.rpy](../../../game/data/favores_joice_trio.rpy).

**CGs chamadas nesta história:** `favor_camisas` e `favor_camisas_noite`.

**Direção sonora:** tema `favor_campeonato`. [game/logic/audio_local.rpy](../../../game/logic/audio_local.rpy) seleciona o contexto. Aceite, conclusão e objetos têm feedback próprio.

### Objetos e documentos

| ID | Objeto | Regra de posse |
|---|---|---|
| `danilo_etiqueta_a0` | Etiqueta A0 do time | presente; só entra ao receber |

Nenhum presente é concedido por abrir o notebook.

## Fontes do roteiro

- [game/story/favores/19_camisas.rpy](../../../game/story/favores/19_camisas.rpy)
- [game/data/favores_historias.rpy](../../../game/data/favores_historias.rpy) · títulos, etapas, custos e objetos.
- [game/logic/favores.rpy](../../../game/logic/favores.rpy) · escolhas, etapas, posse e conclusão.
- [game/tests/favores_joice_trio.rpy](../../../game/tests/favores_joice_trio.rpy) · casos verificáveis; presença de teste não equivale a partida humana completa.

<!-- story-docs:begin game/story/favores/19_camisas.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `favor_camisas_procurar` · linha 104 | Oito. | `favor_escolher("camisas", "contagem", "oito")` |
| `favor_camisas_procurar` · linha 107 | Oito e um cabide vazio. | `favor_escolher("camisas", "contagem", "cabide")` |
| `favor_camisas_procurar` · linha 145 | Dar a cada camisa um código que nunca muda, e tratar nome, número e tamanho como informação dela | `favor_escolher("camisas", "identificar", "codigo")`; `trio_tela("lista_camisas", "codigo")` |
| `favor_camisas_procurar` · linha 149 | Usar o número da camisa, já que não se repete | `favor_escolher("camisas", "identificar", "numero")`; `trio_tela("lista_camisas", "numero")` |
| `favor_camisas_procurar` · linha 156 | Escrever nome e sobrenome | `favor_escolher("camisas", "identificar", "sobrenome")`; `trio_tela("lista_camisas", "sobrenome")` |
| `favor_camisas_procurar` · linha 177 | Consegui. É você. | `favor_escolher("camisas", "nome_lido", "direto")` |
| `favor_camisas_procurar` · linha 180 | Está escrito Danilo. Deve ser outro Danilo. | `favor_escolher("camisas", "nome_lido", "outro")` |
| `favor_camisas_procurar` · linha 183 | Não. Mas a letra é igual à da sua prancheta. | `favor_escolher("camisas", "nome_lido", "letra")` |
| `favor_camisas_procurar` · linha 204 | Eu diria ao time que também quero a 10. | `favor_escolher("camisas", "conversa", "contar")` |
| `favor_camisas_procurar` · linha 207 | Eu pediria para outra pessoa conduzir a escolha. | `favor_escolher("camisas", "conversa", "outra_pessoa")` |
| `favor_camisas_procurar` · linha 214 | Tinha. Defendia aquele número com a vida. | `favor_escolher("camisas", "escola", "numero")` |
| `favor_camisas_procurar` · linha 217 | Eu era do banco. Com muita dignidade. | `favor_escolher("camisas", "escola", "banco")` |
| `favor_camisas_procurar` · linha 220 | Fugia. Com atestado e tudo. | `favor_escolher("camisas", "escola", "fugia")` |
| `favor_camisas_quem_costura` · linha 236 | Joice. Ela gosta de costura que ninguém vê. | `favor_escolher("camisas", "chamou_joice", "costura")` |
| `favor_camisas_quem_costura` · linha 239 | Joice. Ela desmancha a mesma barra até acertar. | `favor_escolher("camisas", "chamou_joice", "barra")` |
| `favor_camisas_quem_costura` · linha 242 | Joice. Digo que é urgente? | `favor_escolher("camisas", "chamou_joice", "urgente")` |
| `favor_camisas_quem_costura` · linha 255 | Joice, este é o Danilo. Ele cuida da lista do time. | `favor_escolher("camisas", "apresentou", "danilo")` |
| `favor_camisas_quem_costura` · linha 258 | Danilo, esta é a Joice. Pode deixar a camisa com ela. | `favor_escolher("camisas", "apresentou", "joice")` |
| `favor_camisas_conferir` · linha 281 | O Ícaro. | `favor_escolher("camisas", "palpite", "icaro")` |
| `favor_camisas_conferir` · linha 284 | Você. Pela sua cara, não. Mas eu torci. | `favor_escolher("camisas", "palpite", "danilo")` |
| `favor_camisas_conferir` · linha 302 | Marcar que o Téo saiu, guardar a data e o sinal, e registrar a A8 com o Caíque daqui em diante | `favor_escolher("camisas", "saida", "historico")`; `trio_tela("lista_camisas", "historico", "direita")` |
| `favor_camisas_conferir` · linha 306 | Apagar o Téo e escrever Caíque no lugar | `favor_escolher("camisas", "saida", "por_cima")`; `trio_tela("lista_camisas", "por_cima", "direita")`; `trio_tela("lista_camisas", "historico", "direita")` |
| `favor_camisas_conferir` · linha 313 | Apagar a linha da A8 e criar uma A10 para o Caíque | `favor_escolher("camisas", "saida", "apagar")`; `trio_tela("lista_camisas", "apagar", "direita")`; `trio_tela("lista_camisas", "historico", "direita")` |
| `favor_camisas_conferir` · linha 342 | Com cara de titular. | `favor_escolher("camisas", "ficou", "titular")` |
| `favor_camisas_conferir` · linha 345 | A 23 combina mais com você do que a 10. | `favor_escolher("camisas", "ficou", "combina")` |
| `favor_camisas_conferir` · linha 348 | Está apertada no ombro. | `favor_escolher("camisas", "ficou", "ombro")` |
| `favor_camisas_chamar` · linha 368 | Chamar ‘João!’ para entregar a camisa | `favor_escolher("camisas", "chamou", "nome")`; `favor_escolher("camisas", "chamou", "camisa_nova")` |
| `favor_camisas_chamar` · linha 378 | Entregar a camisa do goleiro e chamar ‘João!’ outra vez | `favor_escolher("camisas", "chamou", "camisa_nova")` |
| `favor_camisas_chamar` · linha 389 | Chamar pelo código | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `favor_camisas_chamar` · linha 394 | Esperar o João que se atrasa | `favor_escolher("camisas", "chamou", "esperar")` |
| `favor_camisas_sobra` · linha 414 | Não. É outra camisa, com outro código e outro dono, fora do time. | `favor_escolher("camisas", "sobra", "codigo")` |
| `favor_camisas_sobra` · linha 417 | E o seu irmão, que número ele gostaria de ver na camisa? | `favor_escolher("camisas", "sobra", "perguntar")` |
| `favor_camisas_sobra` · linha 428 | Alguém da família, gritando sempre na hora errada. | `favor_escolher("camisas", "grade", "familia")` |
| `favor_camisas_sobra` · linha 431 | Ninguém. Eu contava tudo depois, com efeitos sonoros. | `favor_escolher("camisas", "grade", "contava")` |
| `favor_camisas_sobra` · linha 435 | Eu é que ficava na grade, por outra pessoa. | `favor_escolher("camisas", "grade", "eu")` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 22 | `` | `if estado == "oito"` |
| 24 | `` | `if estado == "sobrepos"` |
| 26 | `` | `if estado == "numero"` |
| 29 | `` | `if estado == "sobrenome"` |
| 31 | `` | `if estado == "codigo"` |
| 33 | `` | `if estado == "trocou"` |
| 35 | `` | `if estado == "por_cima"` |
| 37 | `` | `if estado == "apagar"` |
| 51 | `` | `if _codigo` |
| 54 | `` | `if estado != "numero"` |
| 57 | `` | `for _i, (_c, _n, _num, _tam) in enumerate(_linhas)` |
| 63 | `` | `if _codigo` |
| 68 | `` | `if _i in _marcadas` |
| 84 | `favor_historia_camisas_cena` | `if etapa == "preparar"` |
| 86 | `favor_historia_camisas_cena` | `elif etapa == "retorno"` |
| 88 | `favor_historia_camisas_cena` | `else` |
| 113 | `favor_camisas_procurar` | `if favor_aceito("copa_aterro")` |
| 115 | `favor_camisas_procurar` | `else` |
| 121 | `favor_camisas_procurar` | `if not _return` |
| 275 | `favor_camisas_conferir` | `if favor_historia_valor("camisas", "conversa") == "contar"` |
| 277 | `favor_camisas_conferir` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 96 | `show copa_danilo a_pendencia at g1_pe(760, 0.70)` |
| 112 | `show copa_danilo a_papel at g1_pe(760, 0.70)` |
| 127 | `show copa_danilo a_pendencia at g1_pe(1010, 0.76)` |
| 134 | `show copa_danilo a_escuta at g1_pe(1010, 0.76)` |
| 153 | `show copa_danilo a_pendencia at g1_pe(1010, 0.76)` |
| 165 | `show copa_danilo a_papel at g1_pe(1010, 0.76)` |
| 168 | `$ rw_audio_direct("climax")` |
| 173 | `show copa_danilo a_escuta at g1_pe(1010, 0.76)` |
| 187 | `$ rw_audio_direct("calma")` |
| 198 | `show joice fita_neutral at g1_pe(1330, 0.60)` |
| 199 | `show copa_danilo camisa_maos at g1_pe(640, 0.74)` |
| 231 | `show copa_danilo a_pendencia at g1_pe(1010, 0.76)` |
| 246 | `show joice portrait at retrato_remoto` |
| 249 | `show copa_danilo a_escuta at g1_pe(1010, 0.76)` |
| 250 | `show joice fita_neutral at g1_pe(1590, 0.72)` |
| 267 | `show joice campus_neutral at g1_pe(1080, 0.60)` |
| 268 | `show copa_danilo a_escuta at g1_pe(660, 0.71)` |
| 291 | `show copa_danilo a_papel at g1_pe(660, 0.71)` |
| 292 | `show joice campus_neutral at g1_pe(1080, 0.60)` |
| 296 | `show copa_danilo a_pendencia at g1_pe(660, 0.71)` |
| 298 | `show joice campus_thinking at g1_pe(1080, 0.60)` |
| 320 | `show joice campus_neutral at g1_pe(1080, 0.60)` |
| 321 | `show copa_danilo a_papel at g1_pe(660, 0.71)` |
| 327 | `show joice campus_laugh at g1_pe(1080, 0.60)` |
| 336 | `show joice campus_neutral at g1_pe(1290, 0.66)` |
| 337 | `show copa_danilo camisa23_neutral at g1_pe(780, 0.71)` |
| 354 | `show copa_danilo camisa23_positive at g1_pe(780, 0.71)` |
| 370 | `show joao_atrasado correndo at trio_corre(1180, 0.20, 1530, 0.50)` |
| 371 | `show joao_goleiro verde at trio_corre(860, 0.20, 270, 0.50)` |
| 373 | `show joice campus_laugh at g1_pe(1080, 0.60)` |
| 375 | `show joice campus_neutral at g1_pe(1080, 0.60)` |
| 383 | `show joao_atrasado correndo at trio_corre(1180, 0.20, 1530, 0.50)` |
| 384 | `show joao_goleiro vinho at trio_corre(860, 0.20, 270, 0.50)` |
| 386 | `show joice campus_laugh at g1_pe(1080, 0.60)` |
| 388 | `show joice campus_neutral at g1_pe(1080, 0.60)` |
| 396 | `show joao_atrasado correndo at trio_corre(1180, 0.20, 1530, 0.50)` |
| 404 | `show joice fita_neutral at g1_pe(1240, 0.66)` |
| 405 | `show copa_danilo a_escuta at g1_pe(700, 0.72)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 77 | `favor_historia_camisas` | `call favor_historia_camisas_cena(etapa) from _favor_historia_camisas_cena` |
| 85 | `favor_historia_camisas_cena` | `call favor_camisas_procurar from _favor_camisas_procurar` |
| 87 | `favor_historia_camisas_cena` | `call favor_camisas_conferir from _favor_camisas_conferir` |
| 89 | `favor_historia_camisas_cena` | `call favor_camisas_sobra from _favor_camisas_sobra` |
| 111 | `favor_camisas_procurar` | `call convivencia_trocar_contato("copa_danilo") from _favor_camisas_contato` |
| 120 | `favor_camisas_procurar` | `call favor_historia_convite("camisas") from _favor_camisas_convite` |
| 162 | `favor_camisas_procurar` | `call favor_camisas_quem_costura from _favor_camisas_quem_costura` |
| 245 | `favor_camisas_quem_costura` | `call mensagem_recebida_entrada("joice") from _favor_camisas_mensagem` |
| 325 | `favor_camisas_conferir` | `call favor_camisas_chamar from _favor_camisas_chamar` |
| 357 | `favor_camisas_conferir` | `call favor_historia_presente("camisas", "danilo_etiqueta_a0", _("Danilo entrega uma etiqueta de pano bordada com A0. Diz que não é vaga no time nem cargo. É só para constar quem ajudou a fechar a lista.")) from _favor_camisas_presente` |
| 358 | `favor_camisas_conferir` | `call favor_historia_acesso("camisas", _("Sobrou tecido para mais uma camisa, e Danilo quer uma opinião. As entregas do time já terminaram.")) from _favor_camisas_acesso` |

</details>

<!-- story-docs:end -->
