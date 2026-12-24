# Conversas de passagem e celular

O elenco pode aparecer fora da missão que o apresentou. Os reencontros são opcionais, usam lugares públicos e não cobram energia ou tempo de conversa adicionais; o trajeto mantém seu custo. Um compromisso de favor, retorno ou mentoria tem prioridade. A pessoa permanece no endereço da atividade depois de conversar, sem aparecer imediatamente em outro mapa.

As janelas abaixo são oportunidades, não cenas garantidas nem prova de participação. É preciso ter conhecido a pessoa numa cena ou possuir um registro que comprove a apresentação em save anterior. Um encontro tardio desloca a oportunidade para a semana seguinte, até o limite da campanha. As regras e a agenda ficam em [convivencia.rpy](../../game/logic/convivencia.rpy) e nos [dados dos encontros](../../game/data/convivencia.rpy).

| Pessoas | Ocasião e assunto | Janela inicial |
|---|---|---|
| Nina | Café, lanche e vontade de fazer uma peça para si; cineclube, escolha de filme e conversa depois da sessão | 5–6 / 7–8 |
| Aline | Galeria, escolha de presente; orla, descanso depois do relato do voluntariado | 6–7 / 8 |
| Guto | Praça, leitura e próxima receita; cineclube, preferências de filme e humor | 5–6 / 7–8 |
| Ademar | Galeria, uma gravura para sua própria casa, depois da sessão vivida | 7–8 |
| Antônio | Orla, lanche e descanso; café, música para o caminho de casa | 5–6 / 7–8 |
| Sérgio | Feira como visitante, marcas de uso e escolha de uma peça | 7–8 |
| Bento | Aterro, passeio sem pauta e interesses além dos animais | 7–8 |
| Nara | Aterro, desenho livre das sombras, sem obrigação de produzir uma vitrine | 5–7 |
| Dora / Iara | Dora visita a feira; Iara escolhe sessão no cineclube e repara na luz das cenas | 7–8 |
| Lia | Praça, caminhada e uma pausa longe da organização da cozinha | 5–8 |
| Helena | Café e leitura por prazer, sem prova ou tarefa escondida | 5–8 |
| Nair | Galeria, moldura para um desenho e um lugar da casa para olhar com calma | 8 |
| Celina | Praça, descanso longe da cabine e escuta dos sons do lugar | 7–8 |
| Tomás / Danilo / Renato | Orla, café e galeria: tempo fora da organização da Copa, com interesses próprios | 5–8 |
| Rafa | Praça, leitura e conversa antes de voltar à república | 4–8 |
| Sônia / Ivo / Célia | Café, praça e galeria, conforme a Saúde e seus compromissos | 4–8 |
| Joana / Rayane / Ítalo | Café e orla, conforme a Startup e os encontros do clube | 4–8 |
| Rosângela | Feira da praça, atrás de um disco na folga depois de conhecer o jogador na Central | 8 |

Há 29 ocasiões escritas. Nina só comenta a observação da peça se ela ocorreu; o segundo encontro não presume que o jogador foi a uma sessão. Aline não recruta o jogador durante a folga. Bento não conclui adoção por conversar. Passear com Sérgio não abre a bancada e visitar a galeria não entrega automaticamente uma obra. Esses encontros não alteram a etapa do favor.

## Troca de contato

O convite para trocar contatos aparece enquanto a pessoa está presente. Aceitar salva o número; recusar conserva a oportunidade para outra ocasião e não pune amizade. A primeira conversa de celular não pressupõe intimidade anterior. Os 24 cadastros novos incluem o elenco dos favores, a Copa, Rafa e as pessoas do ambulatório e do clube. Os profissionais das outras campanhas continuam sujeitos à rota e à apresentação.

No celular, cada assunto tem pergunta, resposta e opções de continuação. Apresentações, assuntos semanais, preferências pessoais, retomadas factuais e despedidas estão em [chat_roteiros.rpy](../../game/data/chat_roteiros.rpy). O histórico é salvo por contato. O modo padrão funciona sem rede e não exige resposta digitada. Assuntos datados não aparecem como se fossem atuais depois de sua janela; mencionar um evento exige seu registro real. As despedidas não lembram conversas opcionais que o jogador pode não ter escolhido.

Os reencontros usam os figurinos alternativos existentes. A [revisão do elenco de 14/11](../arte/convivencia-2026-11-14/README.md) conserva os prompts e a procedência das identidades atualizadas. O índice abaixo mostra as falas e escolhas literais das cenas presenciais; não inclui automaticamente as mensagens construídas a partir das tabelas do chat.

<!-- story-docs:begin game/story/intermissoes/convivencia.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `convivencia_trocar_contato` · linha 13 | Trocar contato com [cv_nome_contato!t] | `add_contact(cid)` |
| `convivencia_trocar_contato` · linha 16 | Deixar a troca de contato para outra ocasião | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `convivencia_nina_cafe` · linha 51 | Você também gosta de costurar para si? | Resposta: favor_nina "Gosto quando posso escolher uma coisa só porque quero usar. Estou pensando numa saia com bolsos enormes." |
| `convivencia_nina_cafe` · linha 54 | Eu escolheria um salgado e guardaria o retalho | Resposta: favor_nina "Finalmente uma orientação que cabe no meu intervalo. Vou seguir essa." |
| `convivencia_nina_cine` · linha 75 | Você prefere sair discutindo o final? | Resposta: favor_nina "Muito. Até quando eu e a outra pessoa vimos filmes completamente diferentes na mesma tela." |
| `convivencia_nina_cine` · linha 78 | Eu gosto de terminar a sessão em silêncio | Resposta: favor_nina "Também vale. A gente pode guardar a primeira impressão sem defender uma tese na porta." |
| `convivencia_aline_galeria` · linha 98 | Qual detalhe te fez parar nesta? | Resposta: favor_aline "Essa janela torta. Parece que alguém abriu para ouvir a rua, não para mostrar uma casa perfeita." |
| `convivencia_aline_galeria` · linha 101 | Você pode contar por que escolheu, junto do presente | Resposta: favor_aline "Uma dedicatória sem explicar como a pessoa deve gostar da imagem. Isso eu consigo fazer." |
| `convivencia_aline_orla` · linha 113 | Como está sendo? | Resposta: favor_aline "No começo eu fazia uma lista de coisas para descansar. Virou mais uma lista para cumprir." |
| `convivencia_aline_orla` · linha 116 | Podemos ficar um pouco olhando a água | Resposta: favor_aline "Boa proposta. E se aparecer uma ideia, ela pode esperar a água terminar o que estava fazendo." |
| `convivencia_guto_praca` · linha 129 | O que você está lendo? | Resposta: favor_guto "Um romance emprestado. Eu disse que devolvia logo, então tenho evitado a pessoa com muita educação." |
| `convivencia_guto_praca` · linha 132 | Qual vai ser a próxima invenção na cozinha? | Resposta: favor_guto "Quero aprender uma massa que eu possa fazer sem ocupar todas as panelas da casa." |
| `convivencia_guto_cine` · linha 154 | Tipo que situação? | Resposta: favor_guto "Mandar um áudio para o grupo errado. Esperar que ninguém ouça e receber uma resposta de seis minutos." |
| `convivencia_guto_cine` · linha 157 | Eu escolheria pelo cartaz | Resposta: favor_guto "Eu já fiz isso e saí de um filme muito diferente. O cartaz sabia guardar segredo." |
| `convivencia_ademar_galeria` · linha 178 | Qual das duas combina mais com a sua mesa? | Resposta: favor_ademar "A mais clara. De manhã bate um sol ali que muda tudo. Vou perguntar como fica a impressão naquela luz." |
| `convivencia_ademar_galeria` · linha 180 | Gosto da que parece uma conversa interrompida | Resposta: favor_ademar "Você viu isso também? Tem uma cadeira meio virada. Parece que a pessoa levantou só para atender a porta." |
| `convivencia_antonio_orla` · linha 192 | O que veio no pote? | Resposta: favor_malu "Uma sobra muito bem tratada. A parte boa de cozinhar demais é o eu de hoje agradecer ao eu de ontem." |
| `convivencia_antonio_orla` · linha 195 | Você costuma vir aqui? | Resposta: favor_malu "Quando consigo sair sem arrastar uma conversa de trabalho comigo. Gosto de ouvir os barcos e errar o nome deles." |
| `convivencia_antonio_cafe` · linha 213 | Uma música calma para desacelerar | Resposta: favor_malu "Boa. Se eu sair marcando tempo no ponto de ônibus, volto para o modo instrutor sem querer." |
| `convivencia_antonio_cafe` · linha 216 | Uma música para cantar junto | Resposta: favor_malu "A janela do ônibus vai conhecer minha carreira. Prometo cantar baixo no primeiro refrão." |
| `convivencia_sergio_feira` · linha 234 | O que te chamou atenção? | Resposta: favor_sergio "Essa emenda. A pessoa deixou a junção aparecendo. Não fingiu que o objeto nunca tinha quebrado." |
| `convivencia_sergio_feira` · linha 236 | Você consegue passear sem avaliar tudo? | Resposta: favor_sergio "Consigo. Às vezes demora uns cinco minutos. Depois encontro uma coisa de que gosto e perco o rigor." |
| `convivencia_bento_aterro` · linha 255 | Você também precisa passear sem organizar passeio? | Resposta: favor_bento "Muito. Gosto de conversar sobre os bichos, mas tenho outras qualidades. Sei escolher um banco excepcional, por exemplo." |
| `convivencia_bento_aterro` · linha 258 | Qual é a melhor parte deste caminho? | Resposta: favor_bento "O pedaço em que não preciso atravessar rua. Posso pensar numa coisa até o fim sem procurar sinal." |
| `convivencia_nara_aterro` · linha 278 | Você pode guardar só um pedaço dela | Resposta: favor_nara "É o que vou fazer. Uma curva que eu consiga reconhecer depois, sem precisar levar o parque inteiro." |
| `convivencia_nara_aterro` · linha 280 | Posso olhar o desenho? | Resposta: favor_nara "Pode. Mas sem procurar a árvore certa: eu já misturei três. Isso aqui não serve de mapa." |
| `convivencia_dora_feira` · linha 298 | O que ela tem de especial? | Resposta: favor_dora "Cabe bem na mão. Parece pouco até você ter uma que é linda e quase impossível de segurar." |
| `convivencia_dora_feira` · linha 300 | Se combinar com uma que você já tem, vira um par | Resposta: favor_dora "Gostei dessa ideia. Par que combina sem ser igual dá menos trabalho à minha cristaleira imaginária." |
| `convivencia_iara_cine` · linha 312 | Você prefere um filme curto? | Resposta: favor_iara "Curto se ele tiver o que dizer naquele tempo. Filme comprido também pode passar rápido. O trajeto depois é que não encurta." |
| `convivencia_iara_cine` · linha 314 | O que você gosta de reparar na tela? | Resposta: favor_iara "Na luz das janelas. Tenho uma distração muito específica. Às vezes preciso rever uma fala porque fiquei olhando a parede." |
| `convivencia_lia_praca` · linha 326 | Com o que você gosta de ocupar essa hora? | Resposta: favor_lia "Andar sem escolher o caminho mais curto. Descobri uma rua de que eu gosto porque uma vez errei a saída." |
| `convivencia_lia_praca` · linha 328 | A cozinha vai sobreviver sem você | Resposta: favor_lia "Espero que sim. E se ninguém achar uma tampa, é uma oportunidade de investigação independente." |
| `convivencia_helena_cafe` · linha 346 | O que faz você abandonar um livro? | Resposta: favor_helena "Quando percebo que estou lendo só para poder dizer que terminei. Já tenho compromisso suficiente sem transformar a estante em obrigação." |
| `convivencia_helena_cafe` · linha 348 | Você consegue ler com esse barulho? | Resposta: favor_helena "Consigo até alguém começar uma história interessante na mesa ao lado. Aí perco a concentração com muita dignidade." |
| `convivencia_nair_galeria` · linha 360 | Uma moldura clara deixaria o desenho aparecer | Resposta: favor_nair "Vou pôr do lado para comparar. Se eu escolher só pela moldura, acabo comprando um lugar para pendurar um lugar." |
| `convivencia_nair_galeria` · linha 362 | Onde ele vai ficar? | Resposta: favor_nair "Perto da cadeira em que tomo café. É onde tenho tempo de olhar. Não vou enfeitar só a passagem." |
| `convivencia_celina_praca` · linha 381 | Você consegue assistir a um filme sem trabalhar? | Resposta: favor_celina "Consigo, mas primeiro passo cinco minutos pensando no som. Depois uma cena me pega e eu lembro por que gosto disso." |
| `convivencia_celina_praca` · linha 383 | Hoje o som está vindo das árvores | Resposta: favor_celina "E não fui eu que precisei ligar. Essa parte é excelente." |
| `convivencia_tomas_orla` · linha 403 | O que você faz quando não está organizando jogo? | Resposta: copa_tomas "Gosto de caminhar ouvindo música. Só preciso não transformar a caminhada numa competição comigo mesmo." |
| `convivencia_tomas_orla` · linha 405 | Você também gosta de jogar sem organizar? | Resposta: copa_tomas "Gosto mais ainda. Quero aparecer, jogar e deixar outra pessoa decidir onde fica a garrafa d'água." |
| `convivencia_danilo_cafe` · linha 417 | Qual é o seu critério? | Resposta: copa_danilo "O que eu estiver com vontade de comer. Se eu começar a montar uma planilha, pode tomar a caneta." |
| `convivencia_danilo_cafe` · linha 419 | Podemos pedir dois pedaços e dividir | Resposta: copa_danilo "Essa é uma proposta forte. Só vamos conferir o tamanho antes de prometer metade de uma lasca." |
| `convivencia_renato_galeria` · linha 449 | Qual imagem te segurou aqui? | Resposta: copa_renato "Aquela porta entreaberta. Parece que alguma coisa aconteceu fora do quadro. Estou inventando uma história inteira." |
| `convivencia_renato_galeria` · linha 451 | Você pode guardar a impressão só para você | Resposta: copa_renato "É o plano. Se eu começar a falar 'pessoal, atualização rápida', você aponta outra parede." |
| `convivencia_rafa_praca` · linha 463 | Você está lendo alguma coisa boa? | Resposta: npc_roommate "Estou. O problema é que comprei no impulso e agora quero comentar com alguém que ainda nem começou." |
| `convivencia_rafa_praca` · linha 465 | Já decidiu o que vai jantar? | Resposta: npc_roommate "Ainda não. Se eu disser 'qualquer coisa', me lembra que essa frase sempre acaba numa ida ao mercado." |
| `convivencia_sonia_cafe` · linha 477 | Qual é a sua escolha aqui? | Resposta: saude_npc_recepcao "Café pequeno e um pedaço de bolo. Simples, mas só se eu puder comer sentada. Isso faz diferença." |
| `convivencia_sonia_cafe` · linha 479 | Está conseguindo descansar um pouco? | Resposta: saude_npc_recepcao "Agora estou. Não vou trocar uma fila por uma lista de coisas para resolver no intervalo." |
| `convivencia_ivo_praca` · linha 491 | Podemos procurar a plaquinha | Resposta: saude_npc_ivo "Boa. Mas sem perder o banco enquanto a gente resolve a curiosidade. A sombra também tem concorrência." |
| `convivencia_ivo_praca` · linha 493 | A da sombra boa já é um ótimo começo | Resposta: saude_npc_ivo "É um nome muito respeitável. Diz exatamente o que me trouxe até aqui." |
| `convivencia_celia_galeria` · linha 505 | Para alguém que gosta de receber cartas? | Resposta: saude_npc_celia "Para alguém que guarda os bilhetes dentro dos livros. Uma hora acha de novo e me telefona rindo." |
| `convivencia_celia_galeria` · linha 507 | O cartão mais simples deixa espaço para a sua mensagem | Resposta: saude_npc_celia "Esse aqui, então. A figura fica de um lado e eu ainda consigo contar uma novidade do outro." |
| `convivencia_joana_cafe` · linha 519 | Você prefere ler aqui ou em casa? | Resposta: st_npc_joana "Aqui eu consigo esquecer o monte de coisa que deixei sobre a mesa. Em casa elas ficam me olhando." |
| `convivencia_joana_cafe` · linha 521 | Você gosta de conversar sobre o que lê? | Resposta: st_npc_joana "Gosto. Só não me pede a moral da história antes de eu acabar. Eu também estou descobrindo." |
| `convivencia_rayane_orla` · linha 533 | Você ainda gosta de pedalar por passeio? | Resposta: st_npc_rayane "Gosto, se eu puder escolher parar. Agora mesmo achei uma paisagem excelente para não fazer nada." |
| `convivencia_rayane_orla` · linha 535 | Qual é seu caminho favorito por aqui? | Resposta: st_npc_rayane "O que tem menos disputa por espaço. Gosto de voltar com a perna cansada e a cabeça tranquila." |
| `convivencia_italo_cafe` · linha 547 | Conseguiu chegar a alguma conclusão? | Resposta: st_npc_italo "Que eu devia ter feito uma pergunta em vez de ensaiar cinco respostas na cabeça. Semana que vem eu tento de novo." |
| `convivencia_italo_cafe` · linha 550 | Escolheu um lanche ou continua discutindo as opções? | Resposta: st_npc_italo "Fui descoberto. Vou pegar o primeiro que eu estava com vontade de comer, antes de inventar outra reunião." |
| `convivencia_rosangela_praca` · linha 562 | Você lembra qual era a música? | Resposta: co_supervisora "Eu sei cantar até o ponto em que ela fala. Depois dali, alguém vai ter que me ensinar." |
| `convivencia_rosangela_praca` · linha 564 | E a fita, ainda toca? | Resposta: co_supervisora "Toca, mas o radinho agora mastiga a fita. Já tive que salvar minha irmã com uma caneta duas vezes." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 4 | `convivencia_trocar_contato` | `if cid not in CONTATOS_CIDADE` |
| 8 | `convivencia_trocar_contato` | `if not chat_contato_pode_trocar(cid)` |
| 25 | `convivencia_encontro` | `if cv_encontro is None or convivencia_encerrado(cv_id)` |
| 31 | `convivencia_encontro` | `if cv_id in convivencia_memoria and renpy.has_label(cv_encontro["label"] + "_reabertura")` |
| 33 | `convivencia_encontro` | `else` |
| 60 | `convivencia_nina_cafe` | `if cv_lembranca == "repetir"` |
| 62 | `convivencia_nina_cafe` | `elif cv_lembranca == "relato"` |
| 84 | `convivencia_nina_cine` | `if cv_lembranca == "repetir"` |
| 86 | `convivencia_nina_cine` | `elif cv_lembranca == "relato"` |
| 138 | `convivencia_guto_praca` | `if cv_lembranca == "prato"` |
| 140 | `convivencia_guto_praca` | `elif cv_lembranca == "partes"` |
| 142 | `convivencia_guto_praca` | `elif cv_lembranca == "turnos"` |
| 163 | `convivencia_guto_cine` | `if cv_lembranca == "prato"` |
| 165 | `convivencia_guto_cine` | `elif cv_lembranca == "partes"` |
| 167 | `convivencia_guto_cine` | `elif cv_lembranca == "turnos"` |
| 201 | `convivencia_antonio_orla` | `if cv_lembranca == "horarios"` |
| 203 | `convivencia_antonio_orla` | `elif cv_lembranca == "pedido"` |
| 222 | `convivencia_antonio_cafe` | `if cv_lembranca == "observar"` |
| 224 | `convivencia_antonio_cafe` | `elif cv_lembranca == "conversa"` |
| 241 | `convivencia_sergio_feira` | `if cv_lembranca == "catalogo"` |
| 243 | `convivencia_sergio_feira` | `elif cv_lembranca == "vitrine"` |
| 245 | `convivencia_sergio_feira` | `else` |
| 264 | `convivencia_bento_aterro` | `if cv_lembranca == "caminhar"` |
| 266 | `convivencia_bento_aterro` | `elif cv_lembranca == "curto"` |
| 268 | `convivencia_bento_aterro` | `elif cv_lembranca == "banco"` |
| 285 | `convivencia_nara_aterro` | `if cv_lembranca == "tema"` |
| 287 | `convivencia_nara_aterro` | `elif cv_lembranca == "processo"` |
| 333 | `convivencia_lia_praca` | `if cv_lembranca == "mesa"` |
| 335 | `convivencia_lia_praca` | `elif cv_lembranca == "lavar"` |
| 367 | `convivencia_nair_galeria` | `if cv_lembranca == "devolvida"` |
| 369 | `convivencia_nair_galeria` | `elif cv_lembranca == "pendente"` |
| 371 | `convivencia_nair_galeria` | `else` |
| 388 | `convivencia_celina_praca` | `if cv_lembranca == "curta"` |
| 390 | `convivencia_celina_praca` | `elif cv_lembranca == "comentada"` |
| 392 | `convivencia_celina_praca` | `elif cv_lembranca == "roda"` |
| 435 | `convivencia_danilo_cafe_lembranca` | `if cv_lembranca == "ordem_completos"` |
| 437 | `convivencia_danilo_cafe_lembranca` | `elif cv_lembranca == "janela_sorteio"` |
| 439 | `convivencia_danilo_cafe_lembranca` | `else` |

</details>



<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 32 | `convivencia_encontro` | `call expression cv_encontro["label"] + "_reabertura"` |
| 34 | `convivencia_encontro` | `call expression cv_encontro["label"]` |
| 37 | `convivencia_encontro` | `call convivencia_trocar_contato(cv_encontro["cid"])` |
| 422 | `convivencia_danilo_cafe` | `call convivencia_danilo_cafe_lembranca` |
| 428 | `convivencia_danilo_cafe_reabertura` | `call convivencia_danilo_cafe_lembranca` |

</details>

<!-- story-docs:end -->

### Cinco momentos curtos

Três mangas (semana 1), mudei de número (2), o pudim (3), a fórmula (passagem para a 5) e o aviso (caminho da 6). Toda rota vê, sem resposta certa nem recompensa.

Fonte: [game/story/momentos_curtos.rpy](../../game/story/momentos_curtos.rpy).

<!-- story-docs:begin game/story/momentos_curtos.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `momento_tres_mangas` · linha 59 | Usaria, com orgulho | Resposta: joice "(mensagem) Kkkk então a próxima é sua. Me manda sua medida. Pera, das três mangas ou das duas?" |
| `momento_tres_mangas` · linha 61 | Só se der para guardar o celular na do meio | Resposta: joice "(mensagem) Testei agora, cabe! Cabe o carregador tb 😅" |
| `momento_mudei_de_numero` · linha 121 | Espera. Você ouviu a voz dele? | Resposta: npc_roommate "Não. Ele disse que está sem áudio. Pô, falando assim fica esquisito." |
| `momento_mudei_de_numero` · linha 123 | Liga para ele antes, só para ter certeza | Resposta: npc_roommate "Ele pediu para não ligar. Mas tá, eu ligo. Se for ele mesmo, eu escuto a bronca." |
| `momento_o_pudim` · linha 230 | Para dividir igual, usaria | Resposta: "Colega" "Então hoje ninguém pede sobremesa." |
| `momento_o_pudim` · linha 232 | Só depois que ele aprender o que é um pudim | Resposta: "Colega" "Eu ia ter que ensinar pudim, suco e metade de coxinha." |
| `momento_a_formula` · linha 333 | Blz! Como vc descobriu? | Resposta: npc_roommate "(mensagem) somei no papel pq achei caro. O papel ganhou 😂" |
| `momento_a_formula` · linha 335 | Valeu por devolver! Confere o mês q vem tb | Resposta: npc_roommate "(mensagem) pode deixar, agora eu olho linha por linha. São só nove kkk" |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 16 | `` | `if mid not in store.momentos_vistos` |
| 24 | `momentos_da_semana` | `if semana == 1 and momento_falta("mangas") and joice_conhece()` |
| 26 | `momentos_da_semana` | `elif semana == 3 and momento_falta("pudim")` |
| 28 | `momentos_da_semana` | `elif semana == 4 and momento_falta("formula")` |
| 30 | `momentos_da_semana` | `elif semana == 5 and momento_falta("aviso")` |
| 32 | `momentos_da_semana` | `elif semana == 6 and not cartaz_sopa_visto and joice_conhece()` |
| 85 | `momento_tres_mangas` | `if perto` |
| 87 | `momento_tres_mangas` | `else` |
| 108 | `momento_mudei_de_numero` | `if not momento_falta("numero")` |
| 164 | `momento_mudei_de_numero` | `for t in (__("Oi Rafinha, é o Léo! troquei de número, salva esse aqui"), __("Bati o carro 😭 preciso de R$ 400 pro guincho AGORA"), __("Não liga q to sem áudio. Te devolvo amanhã cedo"))` |
| 175 | `momento_mudei_de_numero` | `for cid, nome, extra in (("novo", __("Número da mensagem"), __("chegou hoje")), ("leo", __("Léo (primo)"), __("salvo há quatro anos")), ("vo", __("Vó Lúcia"), __("salva desde sempre")))` |
| 188 | `momento_mudei_de_numero` | `if dito == "novo"` |
| 190 | `momento_mudei_de_numero` | `elif dito == "vo"` |
| 202 | `momento_mudei_de_numero` | `if s["vez"] < 2` |
| 207 | `momento_mudei_de_numero` | `if pecas[0].drag_moved` |
| 208 | `momento_mudei_de_numero` | `if lugar` |
| 210 | `momento_mudei_de_numero` | `else` |
| 252 | `momento_o_pudim` | `for i, (p, nome) in enumerate(PUDIM_GENTE)` |
| 272 | `momento_o_pudim` | `if vez < 2 or s["quem"]` |
| 299 | `momento_o_pudim` | `if vez` |
| 300 | `momento_o_pudim` | `for p, nome in PUDIM_GENTE` |
| 302 | `momento_o_pudim` | `if vez == 2` |
| 306 | `momento_o_pudim` | `else` |
| 308 | `momento_o_pudim` | `if vez == 2` |
| 355 | `momento_o_aviso` | `if _return == "tirinha"` |
| 360 | `momento_o_aviso` | `else` |
| 389 | `momento_o_aviso` | `for pid, (x, y, l, a), nome, texto in pontos` |
| 414 | `momento_o_aviso` | `if visto` |
| 417 | `momento_o_aviso` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 43 | `scene bg quarto_noite` |
| 47 | `show joice portrait at retrato_remoto` |
| 66 | `scene black` |
| 112 | `scene bg quarto_noite` |
| 113 | `show npc_roommate base_thinking at planos_pessoa(1180, 1180, 0.76)` |
| 130 | `show npc_roommate celular at planos_pessoa(1180, 1180, 0.76)` |
| 137 | `show npc_roommate base_thinking at planos_pessoa(1180, 1180, 0.76)` |
| 218 | `scene bg bandejao_universitario_tarde_ocupado` |
| 236 | `scene black` |
| 323 | `scene bg quarto_noite` |
| 327 | `show npc_roommate portrait at retrato_remoto` |
| 338 | `scene black` |
| 348 | `scene bg campus_sala_dia` |
| 365 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 25 | `momentos_da_semana` | `call momento_tres_mangas from _momento_tres_mangas` |
| 27 | `momentos_da_semana` | `call momento_o_pudim from _momento_o_pudim` |
| 29 | `momentos_da_semana` | `call momento_a_formula from _momento_a_formula` |
| 31 | `momentos_da_semana` | `call momento_o_aviso from _momento_o_aviso` |
| 33 | `momentos_da_semana` | `call cartaz_sopa from _cartaz_sopa` |
| 46 | `momento_tres_mangas` | `call mensagem_recebida_entrada("joice") from _momento_mangas_mensagem` |
| 52 | `momento_tres_mangas` | `call screen momento_foto` |
| 128 | `momento_mudei_de_numero` | `call screen momento_contatos` |
| 224 | `momento_o_pudim` | `call screen momento_pudim_mesa` |
| 326 | `momento_a_formula` | `call mensagem_recebida_entrada("npc_roommate") from _momento_formula_mensagem` |
| 353 | `momento_o_aviso` | `call screen momento_aviso_papel` |

</details>

<!-- story-docs:end -->

### Semana 6 · O cartaz da sopa

Guto pediu à IA flores iguais às do desenho que você tem na geladeira. O desenho é de Joice. A cena começa só com vocês dois; ele pede ajuda, e você chama Joice. A conversa sobre a cópia fica entre os três. Cena opcional sobre autoria.

Na hora de cortar e colar, pode chegar mais gente. Rafa vem se fez o convite (quando você ainda não conhece Guto) ou se já fez a segunda visita de "A conta que não fecha". Lia vem se você concluiu o favor do jantar. Os dois ajudam no recorte e não assinam o cartaz.

As falas lembram do que você fez. Rafa entra falando do convite que mandou ou da planilha em que se enrolou; Lia, da louça que você lavou ou da mesa que você pôs no jantar; com os dois, Rafa compara a folha dele com o caule dela; sem ninguém, Guto diz que hoje são só vocês três. Se você chamou Joice "com urgência" para a conta da sopa, a mensagem dela lembra disso, e Guto também, se os dois ainda não se conhecem. Se ela já esteve na sopa, chega "de chinelo e sem pão".

| Quem ajuda | Ilustração |
|---|---|
| Ninguém | `j11` |
| Rafa | `j11_rafa` |
| Lia | `j11_lia` |
| Rafa e Lia | `j11_rafa_lia` |

Se Joice não foi à cozinha na conta da sopa, é aqui que você apresenta Guto a ela.

Fonte: [game/story/cartaz_sopa.rpy](../../game/story/cartaz_sopa.rpy).

<!-- story-docs:begin game/story/cartaz_sopa.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `cartaz_sopa` · linha 44 | Ir até a cozinha ver o cartaz | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `cartaz_sopa` · linha 46 | Responder que hoje você vai dormir cedo | `return` |
| `cartaz_sopa` · linha 67 | Está bonito. E essa folha torta é da Joice. | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `cartaz_sopa` · linha 69 | Você perguntou para a Joice antes? | Resposta: favor_guto "Não perguntei para ninguém. Perguntei para a máquina." |
| `cartaz_sopa` · linha 84 | Chamar Joice para ver o cartaz de perto | `cartaz_foto = False` |
| `cartaz_sopa` · linha 87 | Mandar uma foto e deixar que ela decida se vem | `cartaz_foto = True` |
| `cartaz_sopa` · `else` · linha 118 | Joice, esse é o Guto. O cartaz é dele. | Resposta: favor_guto "Prazer! Eu fiz o cartaz, mas pelo visto a folha eu peguei de você." |
| `cartaz_sopa` · `else` · linha 120 | Guto, essa é a Joice. A folha é dela. | Resposta: favor_guto "Prazer, Joice. Então era com você que eu tinha que ter falado." |
| `cartaz_sopa` · linha 135 | Que me perguntassem antes | Resposta: joice "É. Uma mensagem já bastava. Eu ia dizer que sim e ainda ia mandar foto." |
| `cartaz_sopa` · linha 139 | Com o meu nome no canto, eu já ficaria feliz | Resposta: favor_guto "Isso eu resolvo já. Cadê a caneta?" |
| `cartaz_sopa_convite_rafa` · linha 245 | Ir até a cozinha ver o cartaz | `return True` |
| `cartaz_sopa_convite_rafa` · linha 248 | Responder que hoje você vai dormir cedo | `return False` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 34 | `cartaz_sopa` | `if not cartaz_conhece_guto` |
| 36 | `cartaz_sopa` | `if not _return` |
| 60 | `cartaz_sopa` | `if not cartaz_conhece_guto` |
| 72 | `cartaz_sopa` | `if cartaz_ja_se_conhecem` |
| 74 | `cartaz_sopa` | `elif favor_historia_valor("conta_sopa", "convite_joice") == "vago"` |
| 76 | `cartaz_sopa` | `else` |
| 94 | `cartaz_sopa` | `if favor_historia_valor("conta_sopa", "convite_joice") != "vago"` |
| 96 | `cartaz_sopa` | `elif cartaz_foto` |
| 98 | `cartaz_sopa` | `else` |
| 113 | `cartaz_sopa` | `if cartaz_ja_se_conhecem` |
| 115 | `cartaz_sopa` | `else` |
| 146 | `cartaz_sopa` | `if cartaz_ajuda` |
| 148 | `cartaz_sopa` | `else` |
| 154 | `cartaz_sopa` | `if cartaz_ajuda` |
| 157 | `cartaz_sopa` | `if cartaz_ajuda == ["rafa", "lia"]` |
| 159 | `cartaz_sopa` | `elif cartaz_ajuda == ["rafa"]` |
| 161 | `cartaz_sopa` | `elif cartaz_ajuda == ["lia"]` |
| 163 | `cartaz_sopa` | `else` |
| 167 | `cartaz_sopa` | `if "rafa" in cartaz_ajuda` |
| 169 | `cartaz_sopa` | `if "lia" in cartaz_ajuda` |
| 171 | `cartaz_sopa` | `if len(cartaz_ajuda) == 2` |
| 176 | `cartaz_sopa` | `if "rafa" in cartaz_ajuda` |
| 178 | `cartaz_sopa` | `if "lia" in cartaz_ajuda` |
| 183 | `cartaz_sopa` | `if cartaz_sopa_pronto` |
| 186 | `cartaz_sopa` | `else` |
| 188 | `cartaz_sopa` | `if "rafa" in cartaz_ajuda` |
| 190 | `cartaz_sopa` | `if "lia" in cartaz_ajuda` |
| 195 | `cartaz_sopa` | `if cartaz_ajuda == ["rafa", "lia"]` |
| 197 | `cartaz_sopa` | `elif cartaz_ajuda == ["rafa"]` |
| 199 | `cartaz_sopa` | `elif cartaz_ajuda == ["lia"]` |
| 201 | `cartaz_sopa` | `else` |
| 215 | `cartaz_sopa_ajuda` | `if "rafa" in cartaz_ajuda` |
| 218 | `cartaz_sopa_ajuda` | `if cartaz_conhece_guto` |
| 221 | `cartaz_sopa_ajuda` | `else` |
| 224 | `cartaz_sopa_ajuda` | `if "lia" in cartaz_ajuda` |
| 229 | `cartaz_sopa_ajuda` | `if favor_historia_valor("jantar", "tarefa") == "lavar"` |
| 231 | `cartaz_sopa_ajuda` | `else` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 25 | `scene bg quarto_noite` |
| 40 | `show favor_guto portrait at retrato_remoto` |
| 49 | `scene black` |
| 56 | `scene bg favor_republica_cozinha_noite` |
| 57 | `show favor_guto neutral at planos_pessoa(1130, 1190, 0.76)` |
| 63 | `show favor_guto explicando at planos_pessoa(1130, 1190, 0.76)` |
| 68 | `show favor_guto reacao at planos_pessoa(1130, 1190, 0.76)` |
| 70 | `show favor_guto reacao at planos_pessoa(1130, 1190, 0.76)` |
| 81 | `show favor_guto neutral at planos_pessoa(1130, 1190, 0.76)` |
| 91 | `show joice portrait at retrato_remoto` |
| 109 | `show favor_guto neutral at planos_pessoa(1310, 1190, 0.76)` |
| 110 | `show joice casa_neutral at planos_pessoa(640, 1190, 0.76)` |
| 127 | `show favor_guto reacao at planos_pessoa(1310, 1190, 0.76)` |
| 137 | `show favor_guto neutral at planos_pessoa(1310, 1190, 0.76)` |
| 140 | `show favor_guto neutral at planos_pessoa(1310, 1190, 0.76)` |
| 144 | `show favor_guto explicando at planos_pessoa(1310, 1190, 0.76)` |
| 156 | `$ cg_mostrar("_".join(["j11"] + cartaz_ajuda))` |
| 175 | `scene bg favor_republica_cozinha_noite` |
| 177 | `show npc_roommate neutral at planos_pessoa(980, 960, 0.60)` |
| 179 | `show favor_lia neutral at planos_pessoa(1640, 960, 0.58)` |
| 180 | `show joice casa_neutral at planos_pessoa(640, 1190, 0.76)` |
| 181 | `show favor_guto neutral at planos_pessoa(1310, 1190, 0.76)` |
| 207 | `scene black` |
| 216 | `show npc_roommate neutral at planos_pessoa(980, 960, 0.60)` |
| 225 | `show favor_lia neutral at planos_pessoa(1640, 960, 0.58)` |
| 240 | `show npc_roommate portrait at retrato_remoto` |
| 251 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 35 | `cartaz_sopa` | `call cartaz_sopa_convite_rafa from _cartaz_sopa_convite_rafa` |
| 39 | `cartaz_sopa` | `call mensagem_recebida_entrada("favor_guto") from _cartaz_sopa_mensagem` |
| 90 | `cartaz_sopa` | `call mensagem_recebida_entrada("joice") from _cartaz_sopa_mensagem_joice_chega` |
| 147 | `cartaz_sopa` | `call cartaz_sopa_ajuda from _cartaz_sopa_ajuda` |
| 174 | `cartaz_sopa` | `call minijogo("cartaz") from _cartaz_sopa_minijogo` |
| 233 | `cartaz_sopa_ajuda` | `call sopa_apresenta_lia from _cartaz_sopa_apresenta_lia` |
| 239 | `cartaz_sopa_convite_rafa` | `call mensagem_recebida_entrada("npc_roommate") from _cartaz_sopa_mensagem_rafa` |

</details>

<!-- story-docs:end -->

### Semana 7 · Um encontro por rota

Saúde: a receita de Sônia testada por Joice. Startup: o texto da loja, com Vinícius. Corporativo: o campo errado, com Kauã.

Fonte: [game/story/encontros_semana7.rpy](../../game/story/encontros_semana7.rpy).

<!-- story-docs:begin game/story/encontros_semana7.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `almoco_sonia` · linha 78 | Avisar que você quase não cozinha | Resposta: saude_npc_recepcao "Então é a receita certa para começar. Eu faço isso de olho fechado." |
| `almoco_sonia` · linha 80 | Dizer que o papel vai direto para a porta da geladeira | Resposta: saude_npc_recepcao "É o melhor lugar. Na minha casa, papel que não está na geladeira some." |
| `encontro_sonia` · linha 105 | Dizer que pode e ir para lá | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `encontro_sonia` · linha 107 | Dizer que hoje não dá | `return` |
| `encontro_sonia` · linha 135 | [NOME_JOICE] segue a receita de novo, em voz alta, e [NOME_SAUDE_NPC_RECEPCAO] só observa, sem ajudar | `encontros_semana7["saude"] = "observar"` |
| `encontro_sonia` · linha 139 | [NOME_SAUDE_NPC_RECEPCAO] cozinha desta vez | `encontros_semana7["saude"] = "ela_faz"` |
| `encontro_sonia` · linha 146 | Pôr mais caldo e mais queijo até melhorar | `encontros_semana7["saude"] = "remendo"` |
| `encontro_sonia` · linha 193 | ‘Antes de começar, confira se você tem’, com o arroz, o caldo quente e a medida | Resposta: saude_npc_recepcao "Isso. É igual documento: melhor saber antes de entrar na fila." |
| `encontro_sonia` · linha 195 | ‘Testada por alguém que nunca tinha feito’, com o nome de [NOME_JOICE] | Resposta: joice "Meu nome numa receita! Minha avó vai pedir para ver a panela antes de acreditar." |
| `encontro_vinicius` · linha 220 | Voltar e ver a briga de perto | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `encontro_vinicius` · linha 222 | Dizer que hoje não dá | `return` |
| `encontro_vinicius` · linha 254 | Dizer o que a pessoa faz: ‘Anote um gasto em segundos. Errou? Exclua e veja o total corrigido.’ | `encontros_semana7["startup"] = "acao"` |
| `encontro_vinicius` · linha 258 | Prometer o resultado: ‘Nunca mais termine o mês no vermelho.’ | `encontros_semana7["startup"] = "promessa"` |
| `encontro_vinicius` · linha 266 | Listar tudo: ‘Gastos, categorias, metas, gráficos, avisos, modo offline e mais.’ | `encontros_semana7["startup"] = "lista"` |
| `encontro_vinicius` · linha 283 | Pedir que ele diga de novo, para gravar | Resposta: st_ceo "‘Um total que está certo.’ Não cabe na loja, mas gostei de dizer isso. Me manda a gravação depois?" |
| `encontro_vinicius` · linha 285 | Perguntar quem mais podia ler antes de publicar | Resposta: st_ceo "Minha mãe. Se ela perguntar ‘e para que serve?’, eu reescrevo. Ela não tem dó. É a melhor revisora que existe." |
| `encontro_kaua` · linha 304 | Descer para o café | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `encontro_kaua` · linha 306 | Mandar um abraço para o pato e ir para casa | `return` |
| `encontro_kaua` · linha 340 | Descobrir por que ela escreve ali e criar um lugar para isso, antes de mexer | `encontros_semana7["corporativo"] = "perguntar"` |
| `encontro_kaua` · linha 343 | Rodar o script e avisar a madrinha para não escrever mais ali | `encontros_semana7["corporativo"] = "limpar"` |
| `encontro_kaua` · linha 350 | Deixar como está, porque sempre funcionou | `encontros_semana7["corporativo"] = "deixar"` |
| `encontro_kaua` · linha 374 | Perguntar quando ele vai mostrar a tela nova para a madrinha | Resposta: co_dev "Segunda, com o salão fechado. Eu levo um desenho no papel. Se eu levar pronto, ela diz que está ótimo só para me agradar." |
| `encontro_kaua` · linha 376 | Perguntar o que ele diria ao garoto de dezesseis anos | Resposta: co_dev "Que ficou feio e que funcionou oito anos. E que da próxima vez ele assine e escreva o porquê. E que durma." |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 24 | `` | `for c in antes` |
| 29 | `` | `for c, valor in (antes or {}).items()` |
| 31 | `` | `if musica` |
| 33 | `` | `else` |
| 97 | `encontro_sonia` | `if not joice_conhecida` |
| 213 | `encontro_vinicius` | `if game_hour >= 20` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 45 | `play music music_coffee_break_friendly fadein 1.0` |
| 48 | `scene bg refeitorio_tarde_perto` |
| 50 | `show saude_npc_recepcao neutral at refeitorio_meio` |
| 55 | `scene bg refeitorio_almoco_sonia` |
| 56 | `show saude_npc_recepcao neutral at sa_lugar(right_zoom)` |
| 59 | `show saude_npc_recepcao thinking` |
| 62 | `show saude_npc_recepcao positive` |
| 66 | `show saude_npc_recepcao neutral` |
| 71 | `show saude_npc_recepcao positive` |
| 82 | `show saude_npc_recepcao neutral` |
| 100 | `show joice portrait at retrato_remoto` |
| 108 | `show joice portrait at retrato_remoto` |
| 115 | `play music music_home_reflecting fadein 1.0` |
| 118 | `scene bg favor_republica_cozinha_noite` |
| 119 | `show joice colher_thinking at visita_cozinha(620, 0.52)` |
| 124 | `show saude_npc_recepcao retorno_neutral at visita_entra(1390, 1395, 0.86)` |
| 128 | `show saude_npc_recepcao retorno_thinking` |
| 142 | `show joice casa_thinking` |
| 152 | `show joice colher_thinking` |
| 153 | `show saude_npc_recepcao retorno_neutral at visita_desfocado(1390, 0.86)` |
| 156 | `show saude_npc_recepcao retorno_thinking at visita_nitido(1390, 0.86)` |
| 161 | `show saude_npc_recepcao retorno_neutral at visita_desfocado(1390, 0.86)` |
| 164 | `show saude_npc_recepcao retorno_thinking at visita_nitido(1390, 0.86)` |
| 167 | `$ cg_mostrar("encontro_sonia")` |
| 177 | `scene bg cozinha_risoto_noite` |
| 178 | `show joice casa_thinking at planos_pessoa(640, 1235, 0.78)` |
| 179 | `show saude_npc_recepcao retorno_positive at planos_pessoa(1290, 1235, 0.78)` |
| 182 | `show joice casa_positive` |
| 184 | `show saude_npc_recepcao retorno_neutral` |
| 187 | `show joice casa_neutral` |
| 196 | `show joice casa_positive` |
| 199 | `show saude_npc_recepcao retorno_positive` |
| 201 | `show joice casa_positive` |
| 216 | `show st_ceo portrait at retrato_remoto` |
| 223 | `show st_ceo portrait at retrato_remoto` |
| 230 | `play music music_home_reflecting fadein 1.0` |
| 233 | `scene bg startup_coworking_noite` |
| 234 | `show st_ceo thinking at st_lugar("longe")` |
| 240 | `show st_ceo neutral at st_lugar("longe")` |
| 246 | `scene bg startup_mesa_visita_noite` |
| 247 | `show st_ceo mesa at st_lugar("sentada")` |
| 300 | `show co_dev portrait at retrato_remoto` |
| 307 | `show co_dev portrait at retrato_remoto` |
| 314 | `play music music_home_reflecting fadein 1.0` |
| 316 | `scene bg cafe_torre_terreo_noite` |
| 320 | `scene bg cafe_torre_mesa_noite` |
| 321 | `show co_dev mesa_neutral at visita_mesa_espelho(470, 120, 0.58)` |
| 334 | `show co_dev mesa_serious at visita_mesa_espelho(470, 120, 0.58)` |
| 355 | `show co_dev mesa_thinking at visita_mesa_espelho(470, 120, 0.58)` |
| 363 | `show co_dev mesa_serious at visita_mesa_espelho(470, 120, 0.58)` |
| 378 | `show co_dev mesa_neutral at visita_mesa_espelho(470, 120, 0.58)` |
| 389 | `scene black` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 89 | `almoco_sonia` | `call encontro_terminar from _almoco_sonia_fim` |
| 99 | `encontro_sonia` | `call mensagem_recebida_entrada("joice") from _encontro_sonia_msg` |
| 203 | `encontro_sonia` | `call encontro_terminar from _encontro_sonia_fim` |
| 215 | `encontro_vinicius` | `call mensagem_recebida_entrada("st_ceo") from _encontro_vinicius_msg` |
| 290 | `encontro_vinicius` | `call encontro_terminar from _encontro_vinicius_fim` |
| 299 | `encontro_kaua` | `call mensagem_recebida_entrada("co_dev") from _encontro_kaua_msg` |
| 382 | `encontro_kaua` | `call encontro_terminar from _encontro_kaua_fim` |

</details>

<!-- story-docs:end -->

### Semana 7 · A rede da universidade

Rafa digitou a senha num cartaz falso do bandejão. A noite vira um jogo sobre proteger a rede do campus.

Fonte: [game/story/interiores/rede.rpy](../../game/story/interiores/rede.rpy).

<!-- story-docs:begin game/story/interiores/rede.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `rede_convite_semana7` · linha 34 | Vou agora | `rede_convite = "aceito"`; `cam25_sai(0)`; `call rede_abertura from _rede_abertura_convite`; `call rede_jogar from _rede_jogar_convite`; `call rede_despedida from _rede_despedida_convite` |
| `rede_convite_semana7` · linha 44 | Mais tarde | `cam25_sai()` |
| `rede_convite_semana7` · linha 47 | Só me conta como foi | `rede_convite = "contado"`; `cam25_sai(0)`; `im_registrar_extra(rede_registro_id())` |

</details>


<details>
<summary>Condições que abrem variantes</summary>

Este índice permite localizar as ramificações condicionais além dos menus. A interpretação e os pré-requisitos principais estão no corpo da ficha.

| Linha | Label | Condição da fonte |
|---|---|---|
| 25 | `rede_convite_semana7` | `if "aviso" in momentos_vistos` |
| 29 | `rede_convite_semana7` | `else` |
| 77 | `rede_abertura` | `if current_route() == "corporativo"` |
| 79 | `rede_abertura` | `else` |
| 98 | `rede_despedida` | `if rede_concluida` |
| 101 | `rede_despedida` | `else` |
| 114 | `cenario_laboratorio_rede` | `if rede_convite is None` |
| 116 | `cenario_laboratorio_rede` | `if rede_concluida` |
| 118 | `cenario_laboratorio_rede` | `else` |
| 136 | `rede_jogar` | `if _return == "sair"` |
| 138 | `rede_jogar` | `if _return == "continuar"` |
| 141 | `rede_jogar` | `else` |
| 147 | `rede_laco` | `if isinstance(_return, tuple) and _return[0] == "sair"` |
| 150 | `rede_laco` | `if rede["fim"] and not rede_concluida` |
| 157 | `rede_sair` | `if rede["fase"] == "fim"` |

</details>


<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 21 | `scene bg quarto_noite` |
| 22 | `show npc_roommate preocupado at rede_lugar(1130, 214, 0.72)` |
| 39 | `scene black` |
| 53 | `scene black` |
| 56 | `scene bg quarto_noite` |
| 59 | `show npc_roommate preocupado at rede_lugar(960, 214, 0.72)` |
| 67 | `scene black` |
| 73 | `scene bg laboratorio_noite_ativo` |
| 75 | `show npc_roommate preocupado at rede_lugar(1190, 190, 0.76)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 41 | `rede_convite_semana7` | `call rede_abertura from _rede_abertura_convite` |
| 42 | `rede_convite_semana7` | `call rede_jogar from _rede_jogar_convite` |
| 43 | `rede_convite_semana7` | `call rede_despedida from _rede_despedida_convite` |
| 123 | `cenario_laboratorio_rede` | `call rede_jogar from _rede_jogar_laboratorio` |
| 135 | `rede_jogar` | `call screen rede_escolha` |
| 146 | `rede_laco` | `call screen rede_tela` |

</details>

<!-- story-docs:end -->

### Conversas opcionais ligadas aos temas novos

Trinta testes que passam com o cadastro quebrado (César), o robô da fila (Rosângela e Edson) e a linha inventada (Kauã e Jorge).

Fonte: [game/story/intermissoes/temas_opcionais.rpy](../../game/story/intermissoes/temas_opcionais.rpy).

<!-- story-docs:begin game/story/intermissoes/temas_opcionais.rpy -->

<details>
<summary>Escolhas de conversa e efeitos no roteiro</summary>

Cada linha corresponde a uma opção declarada na fonte. Efeitos listados dentro de uma opção incluem suas condições internas; não significam que todos ocorram juntos. Folhas interativas têm seu próprio quadro abaixo.

| Contexto | Opção | Efeito / continuação |
|---|---|---|
| `im_saude_s5_trinta_testes` · linha 20 | Pedir para ver os trinta testes | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `im_saude_s5_trinta_testes` · linha 22 | Deixar para depois | `return` |
| `im_saude_s5_trinta_testes` · linha 37 | Jogaria fora e começaria de novo | Resposta: developer_test "Eu pensei nisso! Mas os nomes estavam bons. Quem nomeia bem já me adiantou metade, não acha?" |
| `im_saude_s5_trinta_testes` · linha 39 | Aproveitaria os que desse para consertar | Resposta: developer_test "Foi o que eu fiz. E sabe quantos deu?" |
| `im_startup_s7_conselho` · linha 59 | Sentar com os dois para ver | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `im_startup_s7_conselho` · linha 61 | Deixar os dois conversando | `return` |
| `im_startup_s7_conselho` · linha 80 | Ia, se fosse eu que pedisse | Resposta: st_estudante "Pois é. Aí eu também ia. Chato é ele se meter sem ninguém chamar." |
| `im_startup_s7_conselho` · linha 82 | Não. Eu também só quero o total certo | Resposta: st_mobile "Dois a zero. Tá bom, eu sei perder." |
| `im_corporativo_s5_robo_da_fila` · linha 99 | Perguntar que história é essa | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `im_corporativo_s5_robo_da_fila` · linha 101 | Voltar para os modelos de descrição | `return` |
| `im_corporativo_s5_robo_da_fila` · linha 114 | Com o robô, se fosse só trocar a senha | Resposta: co_solicitante "É, para senha eu também falo com ele. Só não me deixa preso lá." |
| `im_corporativo_s5_robo_da_fila` · linha 116 | Com uma pessoa | Resposta: co_solicitante "Fala para eles, então! Comigo eles acham que é implicância." |
| `im_corporativo_s6_explica_a_linha` · linha 140 | Ficar para ouvir a explicação | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `im_corporativo_s6_explica_a_linha` · linha 142 | Deixar os dois com a rotina | `return` |
| `im_corporativo_s6_explica_a_linha` · linha 161 | Ia. O texto dela é convincente | Resposta: co_dev "Obrigado! 213 linhas certas e uma inventada. Como é que eu ia desconfiar?" |
| `im_corporativo_s6_explica_a_linha` · linha 163 | Eu teria procurado a tabela antes | Resposta: co_dev "É. São dez segundos no banco. Eu nem pensei nisso." |
| `biblioteca_livro_que_nao_existe` · linha 182 | Prestar atenção na conversa | Varia a conversa ou retorna à atividade; sem gravação explícita neste bloco. |
| `biblioteca_livro_que_nao_existe` · linha 184 | Procurar um livro para ler | `return` |
| `biblioteca_livro_que_nao_existe` · linha 195 | Já. Agora eu procuro o título antes de citar | Resposta: "Aluna" "Vou fazer isso hoje mesmo. Tenho mais seis para conferir." |
| `biblioteca_livro_que_nao_existe` · linha 197 | Ainda não, mas eu também teria acreditado | Resposta: "Aluna" "Tinha até número de página! Quem inventa número de página?" |

</details>



<details>
<summary>Recursos e composição declarados nesta cena</summary>

Comandos literais identificam a composição prevista. Expressões, figurinos, camadas de localidade e áudio contextual são resolvidos pelos helpers durante a execução. Um arquivo citado pode ter variantes; não se deve assumir que todos aparecem no mesmo percurso.

| Linha | Recurso ou chamada |
|---|---|
| 15 | `show developer_test thinking at sa_lugar(center_zoom)` |
| 32 | `show developer_test serious at sa_lugar(center_zoom)` |
| 41 | `show developer_test confident at sa_lugar(center_zoom)` |
| 53 | `show st_mobile neutral at planos_posicao(right_zoom)` |
| 54 | `show st_estudante neutral at planos_posicao(left_zoom)` |
| 67 | `show st_estudante thinking at planos_posicao(left_zoom)` |
| 72 | `show st_mobile thinking at planos_posicao(right_zoom)` |
| 75 | `show st_estudante neutral at planos_posicao(left_zoom)` |
| 93 | `show co_solicitante neutral at corp_pos(1420, 0.58) behind co_neusa` |
| 106 | `show co_supervisora neutral at corp_pos(1070, 0.60) behind co_neusa` |
| 109 | `show co_solicitante thinking at corp_pos(1420, 0.58) behind co_neusa` |
| 120 | `show co_supervisora thinking at corp_pos(1070, 0.60) behind co_neusa` |
| 123 | `show co_solicitante neutral at corp_pos(1420, 0.58) behind co_neusa` |
| 133 | `show co_legado neutral at corp_pos(690, 0.60)` |
| 147 | `show co_dev mesa_neutral at corp_mesa(1215, 225, 0.33)` |
| 150 | `show co_legado thinking at corp_pos(690, 0.60)` |
| 155 | `show co_dev mesa_thinking at corp_mesa(1215, 225, 0.33)` |
| 166 | `show co_dev mesa_neutral at corp_mesa(1215, 225, 0.33)` |

</details>


<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 10 | `im_saude_s5_conversar_developer_test` | `call im_saude_conversar_developer_test from _im_saude_s5_fio_test` |
| 11 | `im_saude_s5_conversar_developer_test` | `call im_saude_s5_trinta_testes from _im_saude_s5_trinta_testes` |

</details>

<!-- story-docs:end -->
