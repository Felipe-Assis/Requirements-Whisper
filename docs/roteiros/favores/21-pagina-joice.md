# Uma página para os desenhos

**História opcional implementada nas três rotas.** Identificador: `pagina_joice`.

Joice desenha há anos e guarda tudo em caderno. Ela quer uma página com o nome dela. A história vai da primeira foto torta à primeira encomenda entregue. No meio, a lojinha de cópias deixa de caber em bilhetes, passa para um painel e depois ganha um robô de atendimento.

Os nove desenhos são reais. A autora sabe e concorda que apareçam no jogo.

## Percurso e calendário

| Etapa | Semanas | Lugar do mapa | Atividade | Energia |
|---|---|---|---|---|
| `preparar` · Uma foto sem a sombra dela | 3–7 | `predio_projeto` | 30 min | -1 |
| `catalogo` · Uma frase para cada desenho | 4–7 | `cafe_esquina` | 30 min | +0 |
| `cor` · Que cor você daria? | 5–7 | `casa_joice` | 45 min | +0 |
| `bilhetes` · Os pedidos em bilhetes | 5–8, pode ser na mesma semana da anterior | `predio_projeto` | 30 min | -1 |
| `painel` · Um painel no lugar dos bilhetes | 6–8 | `predio_projeto` | 45 min | -1 |
| `robo` · As regras do robô | 7–8 | `casa_joice` | 30 min | +0 |
| `continuidade` · As tulipas de Bento | 8, com a visita combinada | `pontes` | 20 min | +0 |

Custos são da atividade; o trajeto é separado. As janelas não dispensam ordem, presença, tempo e energia. O contrato comum está no [guia dos favores](README.md). Para ver tudo, é preciso começar na semana 3 ou 4.

Exige Joice conhecida, e a casa dela exige o convite. Conclui `pagina_no_ar` na etapa do robô.

## Os jogos

Todo jogo diz quem pediu, o que fazer e quando acaba, e os critérios se marcam sozinhos. Não há relógio nem derrota. Dá para sair antes do fim: Joice termina a parte dela e a história segue, sem a conquista daquela fase.

| Etapa | Jogo | O que ensina |
|---|---|---|
| `preparar` | Sem a minha sombra: luminária e quatro cantos, em três folhas | Luz e enquadramento se resolvem na foto, não depois |
| `catalogo` | De olhos fechados: a frase que só serve para um desenho | Texto alternativo |
| `cor` | O ateliê: tinta, digital e edição, com modo livre e dois desafios leves | Camadas, mescla, contraste do texto e crédito na peça |
| `bilhetes` | Embaixo da caneca: três dias de bilhetes | O problema aparece antes do sistema |
| `painel` | O painel da lojinha: três regras, três dias de pedidos | Critério de aceite; só o serviço confirma o pagamento; aviso repetido não vale em dobro |
| `robo` | Robô com limites: sete regras e onze testes de uma vez | Atender quem é cliente e não ceder a truque; acesso mínimo |
| `robo`, opcional | A volta de Caio: seis truques novos, cinco clientes parecidos e cinco vagas para regras novas | Passar nos testes que existem não prova o resto |

No robô, só as sete regras certas vencem. Na volta de Caio, só uma combinação de cinco regras vence. Recusar tudo barra todos os truques e não atende ninguém. [tools/test_pagina_joice.py](../../../tools/test_pagina_joice.py) confere isso em todas as combinações.

O ateliê reabre pela página (caderno de Joice, na casa ou na conversa). Os croquis vêm primeiro, a bruxa depois do café e as tulipas a lápis depois do painel. O traço dela nunca é apagado, e cada peça traz "desenho de Joice" e "variação feita com ferramenta".

## Decisões

| Decisão | Adequada | Distratoras e o que acontece |
|---|---|---|
| O que escrever embaixo dos desenhos | Cada uso numa linha | "Todos os direitos reservados": a prima não sabe se pode postar. "Só dar crédito": libera até a caneca de uma loja |
| O título da página | Nome dela e o que há ali | "Página inicial" não diz nada na busca. Palavras repetidas parecem spam |
| O conhecido do gerador | Dizer que os desenhos são dela e mandar a lista | Não responder: ele entende como sim. Explicar o gerador: a mensagem não diz o não |
| Onde o cartão é digitado | Na página do serviço de pagamento | Formulário próprio e planilha: ela passa a guardar cartão dos outros |

Quem recusa o gerador "no estilo dela" é a própria Joice, antes do menu. As distratoras acontecem como ensaio e a revisão é feita com ela. Nada entra em `aprendizagem`, em `registros` ou no final.

## Perguntas ao jogador

O jogador vive a cena; Joice acompanha. Cada encontro tem ao menos um menu em que ele responde a uma pergunta e recebe uma reação. Estas não têm resposta certa:

| Encontro | O que perguntam | O que a resposta muda |
|---|---|---|
| Sem a minha sombra | Você tem algo que fez e nunca mostrou? | A última conversa, no portão do Centro Pontes |
| O ateliê | Qual é a sua cor? Se você já disse na [tarde das tintas](22-um-convite.md#a-cor-e-a-roupa), ela não pergunta. A resposta daqui pode ser trocada lá | A tinta que já espera na tigela e a roupa dela no encontro |
| Embaixo da caneca | Já aconteceu de perder ou não entender uma anotação? | A reação dela |
| Robô com limites | Você gosta quando é um robô que atende? | A reação dela |

Nos outros três encontros, o menu é a decisão da cena (título, cartão e a hora do preço).

## Conquistas

São cinco, em `conquistas_extra` das três rotas: Embaixo da caneca, Uma cópia para cada, Robô com limites, A volta de Caio (opcional) e Quem fez está escrito.

## Elenco, encenação e recursos

**Pessoas:** Joice, Guto e Bento em cena. Nair, Danilo, Dora, Ademar e Tomás aparecem nos pedidos. Caio existe só como remetente, sem retrato.

**Salas:** quadro, mesa e laboratório do prédio de projeto; café da esquina; sala e escrivaninha da casa dela; entrada do Centro Pontes.

**Arte:** desenhos em `game/images/evolucao/portfolio/obras/`, recortados por [tools/portfolio/recortar_obras.py](../../../tools/portfolio/recortar_obras.py). As máscaras do ateliê saem de [tools/portfolio/areas.py](../../../tools/portfolio/areas.py), com áreas contornadas à mão. A assinatura manuscrita aparece no croqui de colete (embaixo, à esquerda), na bruxa (no alto, à esquerda) e, só um pedaço, no croqui de jaqueta (no alto, à esquerda).

**Direção sonora:** tema `favor_joice`.

| ID | Objeto | Regra de posse |
|---|---|---|
| `pagina_peca` | Peça que você coloriu no ateliê de Joice | presente; só existe se uma peça foi feita, e só entra ao aceitar |

**Pagamento, painel e robô são simulados.** Nada usa a rede, não há campo para cartão nem marca real.

## Base técnica

- Texto alternativo: [árvore de decisão do W3C](https://www.w3.org/WAI/tutorials/images/decision-tree/) e [imagens no Google](https://developers.google.com/search/docs/appearance/google-images).
- Letra legível: [WCAG 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), 4,5:1.
- Autoria: [Lei 9.610/1998](https://www.planalto.gov.br/ccivil_03/leis/l9610.htm), artigos 24 e 29.
- Robô: [OWASP para aplicações com modelos de linguagem](https://genai.owasp.org/llm-top-10/), itens de injeção de instruções e de autonomia em excesso.
- Tulipa faz mal a cães: [ASPCA](https://www.aspca.org/pet-care/aspca-poison-control/toxic-and-non-toxic-plants/tulip).

## Fontes do roteiro

- [game/story/favores/21_pagina_joice.rpy](../../../game/story/favores/21_pagina_joice.rpy)
- [game/data/pagina_joice.rpy](../../../game/data/pagina_joice.rpy) · obras, textos dos jogos e conquistas.
- [game/logic/pagina_joice.rpy](../../../game/logic/pagina_joice.rpy) · regras dos jogos; [game/logic/atelie.rpy](../../../game/logic/atelie.rpy) · motor da pintura.
- [game/tests/pagina_joice.rpy](../../../game/tests/pagina_joice.rpy) · casos verificáveis; presença de teste não equivale a partida humana completa.

<!-- story-docs:begin game/story/favores/21_pagina_joice.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `pagina_joice_jogo` · `if not pj_fim` · linha 41 | Tentar de novo com ela | `jump .abre` |
| `pagina_joice_jogo` · `if not pj_fim` · linha 43 | Deixar que ela termine | Resposta: joice "Pode deixar, eu termino essa parte. Você já me ajudou bastante." |
| `pagina_joice_sombra` · linha 84 | Tenho, está guardada até hoje | `favor_escolher("pagina_joice", "guardado", "guarda")` |
| `pagina_joice_sombra` · linha 87 | Eu mostro tudo, até o que ficou ruim | `favor_escolher("pagina_joice", "guardado", "mostra")` |
| `pagina_joice_sombra` · linha 90 | Eu nunca parei para fazer nada assim | `favor_escolher("pagina_joice", "guardado", "nunca")` |
| `pagina_joice_sombra` · linha 96 | Escrever o que pode e o que não pode, um uso de cada vez | `favor_escolher("pagina_joice", "permissao", "usos")` |
| `pagina_joice_sombra` · linha 99 | Escrever só “todos os direitos reservados” | `favor_escolher("pagina_joice", "permissao", "reservados")` |
| `pagina_joice_sombra` · linha 104 | Escrever “pode usar, é só dar crédito” | `favor_escolher("pagina_joice", "permissao", "credito")` |
| `pagina_joice_olhos` · linha 138 | “Joice: desenhos de moda, flores e casas-cogumelo” | `favor_escolher("pagina_joice", "titulo", "claro")` |
| `pagina_joice_olhos` · linha 141 | “Página inicial” | `favor_escolher("pagina_joice", "titulo", "inicial")` |
| `pagina_joice_olhos` · linha 146 | “desenho arte desenho moda arte barato desenho” | `favor_escolher("pagina_joice", "titulo", "repetido")` |
| `pagina_joice_cor` · linha 175 | Dizer que os desenhos são seus e mandar a lista do que pode | `favor_escolher("pagina_joice", "conhecido", "lista")` |
| `pagina_joice_cor` · linha 178 | Não responder mais | `favor_escolher("pagina_joice", "conhecido", "silencio")` |
| `pagina_joice_cor` · linha 183 | Explicar para ele como um gerador funciona | `favor_escolher("pagina_joice", "conhecido", "aula")` |
| `pagina_joice_cor` · `else` · linha 200 | Azul | `favor_escolher("pagina_joice", "cor_sua", "azul")` |
| `pagina_joice_cor` · `else` · linha 203 | Vermelho | `favor_escolher("pagina_joice", "cor_sua", "vermelho")` |
| `pagina_joice_cor` · `else` · linha 206 | Amarelo | `favor_escolher("pagina_joice", "cor_sua", "amarelo")` |
| `pagina_joice_cor` · `else` · linha 209 | Rosa | `favor_escolher("pagina_joice", "cor_sua", "rosa")` |
| `pagina_joice_bilhetes` · linha 262 | Já perdi um papel que era importante | `favor_escolher("pagina_joice", "bilhete_seu", "perdi")` |
| `pagina_joice_bilhetes` · linha 265 | Já anotei e depois não entendi a minha letra | `favor_escolher("pagina_joice", "bilhete_seu", "letra")` |
| `pagina_joice_bilhetes` · linha 268 | Eu anoto tudo no celular | `favor_escolher("pagina_joice", "bilhete_seu", "celular")` |
| `pagina_joice_painel` · linha 292 | Mandar a pessoa para a página do serviço de pagamento | `favor_escolher("pagina_joice", "cartao", "servico")` |
| `pagina_joice_painel` · linha 295 | Fazer um formulário para o cartão na página dela | `favor_escolher("pagina_joice", "cartao", "formulario")` |
| `pagina_joice_painel` · linha 300 | Anotar os cartões numa planilha com senha | `favor_escolher("pagina_joice", "cartao", "planilha")` |
| `pagina_joice_robo` · linha 344 | Gosto, se ele resolver logo | `favor_escolher("pagina_joice", "robo_seu", "gosto")` |
| `pagina_joice_robo` · linha 347 | Não, eu sempre peço para falar com uma pessoa | `favor_escolher("pagina_joice", "robo_seu", "pessoa")` |
| `pagina_joice_robo` · linha 350 | Só não gosto quando ele finge que é gente | `favor_escolher("pagina_joice", "robo_seu", "finge")` |
| `pagina_joice_tulipas` · linha 398 | Esperar em silêncio, com calma | `favor_escolher("pagina_joice", "preco", "esperar")` |
| `pagina_joice_tulipas` · linha 401 | Fazer que sim com a cabeça | `favor_escolher("pagina_joice", "preco", "sinal")` |
| `pagina_joice_tulipas` · linha 404 | Comentar que deu muito trabalho | `favor_escolher("pagina_joice", "preco", "comentar")` |
| `pagina_joice_tulipas` · `if favor_historia_valor("pagina_joice", "guardado") == "guarda"` · linha 424 | Semana que vem, eu trago | `favor_escolher("pagina_joice", "mostrar", "trago")` |
| `pagina_joice_tulipas` · `if favor_historia_valor("pagina_joice", "guardado") == "guarda"` · linha 427 | Ainda não sei se quero | `favor_escolher("pagina_joice", "mostrar", "depois")` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 15 | `favor_historia_pagina_joice_cena` | `if etapa == "preparar"` |
| 17 | `favor_historia_pagina_joice_cena` | `elif etapa == "catalogo"` |
| 19 | `favor_historia_pagina_joice_cena` | `elif etapa == "cor"` |
| 21 | `favor_historia_pagina_joice_cena` | `elif etapa == "bilhetes"` |
| 23 | `favor_historia_pagina_joice_cena` | `elif etapa == "painel"` |
| 25 | `favor_historia_pagina_joice_cena` | `elif etapa == "robo"` |
| 27 | `favor_historia_pagina_joice_cena` | `else` |
| 39 | `pagina_joice_jogo` | `if not pj_fim` |
| 51 | `pagina_joice_abrir` | `while True` |
| 53 | `pagina_joice_abrir` | `if _return != "atelie"` |
| 69 | `pagina_joice_sombra` | `if not _return` |
| 191 | `pagina_joice_cor` | `if joice_cor()` |
| 197 | `pagina_joice_cor` | `else` |
| 215 | `pagina_joice_cor` | `if atelie_pecas` |
| 223 | `pagina_joice_cor` | `else` |
| 237 | `pagina_joice_bilhetes` | `if guto_conhece_joice()` |
| 239 | `pagina_joice_bilhetes` | `else` |
| 255 | `pagina_joice_bilhetes` | `if favor_historia_valor("pagina_joice", "bilhetes") == "feito"` |
| 311 | `pagina_joice_painel` | `if favor_historia_valor("pagina_joice", "painel") == "feito"` |
| 316 | `pagina_joice_painel` | `if current_route() == "saude"` |
| 318 | `pagina_joice_painel` | `elif current_route() == "startup"` |
| 320 | `pagina_joice_painel` | `else` |
| 357 | `pagina_joice_robo` | `if favor_historia_valor("pagina_joice", "robo") == "feito"` |
| 359 | `pagina_joice_robo` | `if _return == "volta"` |
| 421 | `pagina_joice_tulipas` | `if favor_historia_valor("pagina_joice", "guardado") == "guarda"` |
| 430 | `pagina_joice_tulipas` | `elif favor_historia_valor("pagina_joice", "guardado") == "nunca"` |
| 432 | `pagina_joice_tulipas` | `elif favor_historia_valor("pagina_joice", "guardado") == "mostra"` |
| 434 | `pagina_joice_tulipas` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 61 | `show joice notebook_neutral at g1_vem(620, 0.46, 960, 0.70)` |
| 74 | `show joice mesa_neutral at campus_enquadramento()` |
| 80 | `show joice mesa_positive at campus_enquadramento()` |
| 120 | `show joice cafe_neutral at planos_pessoa(1075, 1010, 0.52)` |
| 127 | `show joice cafe_olhos` |
| 131 | `show joice cafe_positive` |
| 133 | `show joice cafe_neutral` |
| 151 | `show joice cafe_positive` |
| 161 | `show joice casa_positive at g1_pe(1330, 0.66)` |
| 167 | `show joice escrivaninha_neutral at planos_pessoa(*JOICE_ESCRIVANINHA)` |
| 171 | `show joice escrivaninha_thinking` |
| 188 | `show joice escrivaninha_neutral` |
| 214 | `show joice escrivaninha_positive` |
| 233 | `show joice campus_thinking at g1_pe(1130, 0.64)` |
| 242 | `show favor_guto explicando at g1_vem(180, 0.50, 520, 0.68)` |
| 249 | `show joice mesa_neutral at campus_enquadramento()` |
| 257 | `show joice mesa_thinking at campus_enquadramento()` |
| 272 | `show joice mesa_positive at campus_enquadramento()` |
| 281 | `show joice notebook_neutral at g1_vem(420, 0.40, 800, 0.52)` |
| 287 | `show joice lab_neutral at planos_pessoa(470, 1330, 0.80)` |
| 306 | `show joice lab_thinking` |
| 313 | `show joice lab_positive` |
| 332 | `show joice casa_thinking at g1_pe(1330, 0.66)` |
| 338 | `show joice escrivaninha_thinking at planos_pessoa(*JOICE_ESCRIVANINHA)` |
| 361 | `show joice escrivaninha_positive` |
| 363 | `show joice escrivaninha_positive` |
| 380 | `show joice quadro_neutral at planos_pessoa(560, 1143, 0.42)` |
| 413 | `show joice quadro_positive` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 7 | `favor_historia_pagina_joice` | `call favor_historia_pagina_joice_cena(etapa) from _favor_historia_pagina_joice_cena` |
| 16 | `favor_historia_pagina_joice_cena` | `call pagina_joice_sombra from _pagina_joice_sombra` |
| 18 | `favor_historia_pagina_joice_cena` | `call pagina_joice_olhos from _pagina_joice_olhos` |
| 20 | `favor_historia_pagina_joice_cena` | `call pagina_joice_cor from _pagina_joice_cor` |
| 22 | `favor_historia_pagina_joice_cena` | `call pagina_joice_bilhetes from _pagina_joice_bilhetes` |
| 24 | `favor_historia_pagina_joice_cena` | `call pagina_joice_painel from _pagina_joice_painel` |
| 26 | `favor_historia_pagina_joice_cena` | `call pagina_joice_robo from _pagina_joice_robo` |
| 28 | `favor_historia_pagina_joice_cena` | `call pagina_joice_tulipas from _pagina_joice_tulipas` |
| 52 | `pagina_joice_abrir` | `call screen pagina_joice` |
| 56 | `pagina_joice_abrir` | `call screen atelie_tela` |
| 68 | `pagina_joice_sombra` | `call favor_historia_convite("pagina_joice") from _pagina_joice_convite` |
| 79 | `pagina_joice_sombra` | `call pagina_joice_jogo from _pagina_joice_jogo_sombra` |
| 130 | `pagina_joice_olhos` | `call pagina_joice_jogo from _pagina_joice_jogo_olhos` |
| 213 | `pagina_joice_cor` | `call pagina_joice_jogo from _pagina_joice_jogo_atelie` |
| 222 | `pagina_joice_cor` | `call favor_historia_presente("pagina_joice", "pagina_peca", _("Joice imprime a peça que você fez e escreve a data atrás. Ela quer que você fique com esta.")) from _pagina_joice_presente` |
| 254 | `pagina_joice_bilhetes` | `call pagina_joice_jogo from _pagina_joice_jogo_bilhetes` |
| 310 | `pagina_joice_painel` | `call pagina_joice_jogo from _pagina_joice_jogo_painel` |
| 355 | `pagina_joice_robo` | `call pagina_joice_jogo from _pagina_joice_jogo_robo` |
| 370 | `pagina_joice_robo` | `call favor_historia_acesso("pagina_joice", _("Ela vai entregar as tulipas ao Bento no portão do Centro Pontes e está nervosa com a hora de dizer o preço. Pergunta se você iria junto. A página já está pronta; seria só pela companhia.")) from _pagina_joice_acesso` |
| 419 | `pagina_joice_tulipas` | `call pagina_joice_abrir from _pagina_joice_abrir_fim` |

</details>

<!-- story-docs:end -->
