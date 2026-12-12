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
| `convivencia_nina_cafe` · linha 48 | Você também gosta de costurar para si? | Resposta: favor_nina "Gosto quando posso escolher uma coisa só porque quero usar. Estou pensando numa saia com bolsos enormes." |
| `convivencia_nina_cafe` · linha 51 | Eu escolheria um salgado e guardaria o retalho | Resposta: favor_nina "Finalmente uma orientação que cabe no meu intervalo. Vou seguir essa." |
| `convivencia_nina_cine` · linha 70 | Você prefere sair discutindo o final? | Resposta: favor_nina "Muito. Até quando eu e a outra pessoa vimos filmes completamente diferentes na mesma tela." |
| `convivencia_nina_cine` · linha 73 | Eu gosto de terminar a sessão em silêncio | Resposta: favor_nina "Também vale. A gente pode guardar a primeira impressão sem defender uma tese na porta." |
| `convivencia_aline_galeria` · linha 91 | Qual detalhe te fez parar nesta? | Resposta: favor_aline "Essa janela torta. Parece que alguém abriu para ouvir a rua, não para mostrar uma casa perfeita." |
| `convivencia_aline_galeria` · linha 94 | Você pode contar por que escolheu, junto do presente | Resposta: favor_aline "Uma dedicatória sem explicar como a pessoa deve gostar da imagem. Isso eu consigo fazer." |
| `convivencia_aline_orla` · linha 105 | Como está sendo? | Resposta: favor_aline "No começo eu fazia uma lista de coisas para descansar. Virou mais uma lista para cumprir." |
| `convivencia_aline_orla` · linha 108 | Podemos ficar um pouco olhando a água | Resposta: favor_aline "Boa proposta. E se aparecer uma ideia, ela pode esperar a água terminar o que estava fazendo." |
| `convivencia_guto_praca` · linha 119 | O que você está lendo? | Resposta: favor_guto "Um romance emprestado. Eu disse que devolvia logo, então tenho evitado a pessoa com muita educação." |
| `convivencia_guto_praca` · linha 122 | Qual vai ser a próxima invenção na cozinha? | Resposta: favor_guto "Quero aprender uma massa que eu possa fazer sem ocupar todas as panelas da casa." |
| `convivencia_guto_cine` · linha 141 | Tipo que situação? | Resposta: favor_guto "Mandar um áudio para o grupo errado. Esperar que ninguém ouça e receber uma resposta de seis minutos." |
| `convivencia_guto_cine` · linha 144 | Eu escolheria pelo cartaz | Resposta: favor_guto "Eu já fiz isso e saí de um filme muito diferente. O cartaz sabia guardar segredo." |
| `convivencia_ademar_galeria` · linha 163 | Qual das duas combina mais com a sua mesa? | Resposta: favor_ademar "A mais clara. De manhã bate um sol ali que muda tudo. Vou perguntar como fica a impressão naquela luz." |
| `convivencia_ademar_galeria` · linha 165 | Gosto da que parece uma conversa interrompida | Resposta: favor_ademar "Você viu isso também? Tem uma cadeira meio virada. Parece que a pessoa levantou só para atender a porta." |
| `convivencia_antonio_orla` · linha 175 | O que veio no pote? | Resposta: favor_malu "Uma sobra muito bem tratada. A parte boa de cozinhar demais é o eu de hoje agradecer ao eu de ontem." |
| `convivencia_antonio_orla` · linha 178 | Você costuma vir aqui? | Resposta: favor_malu "Quando consigo sair sem arrastar uma conversa de trabalho comigo. Gosto de ouvir os barcos e errar o nome deles." |
| `convivencia_antonio_cafe` · linha 193 | Uma música calma para desacelerar | Resposta: favor_malu "Boa. Se eu sair marcando tempo no ponto de ônibus, volto para o modo instrutor sem querer." |
| `convivencia_antonio_cafe` · linha 196 | Uma música para cantar junto | Resposta: favor_malu "A janela do ônibus vai conhecer minha carreira. Prometo cantar baixo no primeiro refrão." |
| `convivencia_sergio_feira` · linha 212 | O que te chamou atenção? | Resposta: favor_sergio "Essa emenda. A pessoa deixou a junção aparecendo. Não fingiu que o objeto nunca tinha quebrado." |
| `convivencia_sergio_feira` · linha 214 | Você consegue passear sem avaliar tudo? | Resposta: favor_sergio "Consigo. Às vezes demora uns cinco minutos. Depois encontro uma coisa de que gosto e perco o rigor." |
| `convivencia_bento_aterro` · linha 230 | Você também precisa passear sem organizar passeio? | Resposta: favor_bento "Muito. Gosto de conversar sobre os bichos, mas tenho outras qualidades. Sei escolher um banco excepcional, por exemplo." |
| `convivencia_bento_aterro` · linha 233 | Qual é a melhor parte deste caminho? | Resposta: favor_bento "O pedaço em que não preciso atravessar rua. Posso pensar numa coisa até o fim sem procurar sinal." |
| `convivencia_nara_aterro` · linha 251 | Você pode guardar só um pedaço dela | Resposta: favor_nara "É o que vou fazer. Uma curva que eu consiga reconhecer depois, sem precisar levar o parque inteiro." |
| `convivencia_nara_aterro` · linha 253 | Posso olhar o desenho? | Resposta: favor_nara "Pode. Mas sem procurar a árvore certa: eu já misturei três. Isso aqui não serve de mapa." |
| `convivencia_dora_feira` · linha 268 | O que ela tem de especial? | Resposta: favor_dora "Cabe bem na mão. Parece pouco até você ter uma que é linda e quase impossível de segurar." |
| `convivencia_dora_feira` · linha 270 | Se combinar com uma que você já tem, vira um par | Resposta: favor_dora "Gostei dessa ideia. Par que combina sem ser igual dá menos trabalho à minha cristaleira imaginária." |
| `convivencia_iara_cine` · linha 279 | Você prefere um filme curto? | Resposta: favor_iara "Curto se ele tiver o que dizer naquele tempo. Filme comprido também pode passar rápido. O trajeto depois é que não encurta." |
| `convivencia_iara_cine` · linha 281 | O que você gosta de reparar na tela? | Resposta: favor_iara "Na luz das janelas. Tenho uma distração muito específica. Às vezes preciso rever uma fala porque fiquei olhando a parede." |
| `convivencia_lia_praca` · linha 291 | Com o que você gosta de ocupar essa hora? | Resposta: favor_lia "Andar sem escolher o caminho mais curto. Descobri uma rua de que eu gosto porque uma vez errei a saída." |
| `convivencia_lia_praca` · linha 293 | A cozinha vai sobreviver sem você | Resposta: favor_lia "Espero que sim. E se ninguém achar uma tampa, é uma oportunidade de investigação independente." |
| `convivencia_helena_cafe` · linha 308 | O que faz você abandonar um livro? | Resposta: favor_helena "Quando percebo que estou lendo só para poder dizer que terminei. Já tenho compromisso suficiente sem transformar a estante em obrigação." |
| `convivencia_helena_cafe` · linha 310 | Você consegue ler com esse barulho? | Resposta: favor_helena "Consigo até alguém começar uma história interessante na mesa ao lado. Aí perco a concentração com muita dignidade." |
| `convivencia_nair_galeria` · linha 319 | Uma moldura clara deixaria o desenho aparecer | Resposta: favor_nair "Vou pôr do lado para comparar. Se eu escolher só pela moldura, acabo comprando um lugar para pendurar um lugar." |
| `convivencia_nair_galeria` · linha 321 | Onde ele vai ficar? | Resposta: favor_nair "Perto da cadeira em que tomo café. É onde tenho tempo de olhar. Não vou enfeitar só a passagem." |
| `convivencia_celina_praca` · linha 337 | Você consegue assistir a um filme sem trabalhar? | Resposta: favor_celina "Consigo, mas primeiro passo cinco minutos pensando no som. Depois uma cena me pega e eu lembro por que gosto disso." |
| `convivencia_celina_praca` · linha 339 | Hoje o som está vindo das árvores | Resposta: favor_celina "E não fui eu que precisei ligar. Essa parte é excelente." |
| `convivencia_tomas_orla` · linha 356 | O que você faz quando não está organizando jogo? | Resposta: copa_tomas "Gosto de caminhar ouvindo música. Só preciso não transformar a caminhada numa competição comigo mesmo." |
| `convivencia_tomas_orla` · linha 358 | Você também gosta de jogar sem organizar? | Resposta: copa_tomas "Gosto mais ainda. Quero aparecer, jogar e deixar outra pessoa decidir onde fica a garrafa d'água." |
| `convivencia_danilo_cafe` · linha 367 | Qual é o seu critério? | Resposta: copa_danilo "O que eu estiver com vontade de comer. Se eu começar a montar uma planilha, pode tomar a caneta." |
| `convivencia_danilo_cafe` · linha 369 | Podemos pedir dois pedaços e dividir | Resposta: copa_danilo "Essa é uma proposta forte. Só vamos conferir o tamanho antes de prometer metade de uma lasca." |
| `convivencia_renato_galeria` · linha 396 | Qual imagem te segurou aqui? | Resposta: copa_renato "Aquela porta entreaberta. Parece que alguma coisa aconteceu fora do quadro. Estou inventando uma história inteira." |
| `convivencia_renato_galeria` · linha 398 | Você pode guardar a impressão só para você | Resposta: copa_renato "É o plano. Se eu começar a falar 'pessoal, atualização rápida', você aponta outra parede." |
| `convivencia_rafa_praca` · linha 407 | Você está lendo alguma coisa boa? | Resposta: npc_roommate "Estou. O problema é que comprei no impulso e agora quero comentar com alguém que ainda nem começou." |
| `convivencia_rafa_praca` · linha 409 | Já decidiu o que vai jantar? | Resposta: npc_roommate "Ainda não. Se eu disser 'qualquer coisa', me lembra que essa frase sempre acaba numa ida ao mercado." |
| `convivencia_sonia_cafe` · linha 418 | Qual é a sua escolha aqui? | Resposta: saude_npc_recepcao "Café pequeno e um pedaço de bolo. Simples, mas só se eu puder comer sentada. Isso faz diferença." |
| `convivencia_sonia_cafe` · linha 420 | Está conseguindo descansar um pouco? | Resposta: saude_npc_recepcao "Agora estou. Não vou trocar uma fila por uma lista de coisas para resolver no intervalo." |
| `convivencia_ivo_praca` · linha 429 | Podemos procurar a plaquinha | Resposta: saude_npc_ivo "Boa. Mas sem perder o banco enquanto a gente resolve a curiosidade. A sombra também tem concorrência." |
| `convivencia_ivo_praca` · linha 431 | A da sombra boa já é um ótimo começo | Resposta: saude_npc_ivo "É um nome muito respeitável. Diz exatamente o que me trouxe até aqui." |
| `convivencia_celia_galeria` · linha 440 | Para alguém que gosta de receber cartas? | Resposta: saude_npc_celia "Para alguém que guarda os bilhetes dentro dos livros. Uma hora acha de novo e me telefona rindo." |
| `convivencia_celia_galeria` · linha 442 | O cartão mais simples deixa espaço para a sua mensagem | Resposta: saude_npc_celia "Esse aqui, então. A figura fica de um lado e eu ainda consigo contar uma novidade do outro." |
| `convivencia_joana_cafe` · linha 451 | Você prefere ler aqui ou em casa? | Resposta: st_npc_joana "Aqui eu consigo esquecer o monte de coisa que deixei sobre a mesa. Em casa elas ficam me olhando." |
| `convivencia_joana_cafe` · linha 453 | Você gosta de conversar sobre o que lê? | Resposta: st_npc_joana "Gosto. Só não me pede a moral da história antes de eu acabar. Eu também estou descobrindo." |
| `convivencia_rayane_orla` · linha 462 | Você ainda gosta de pedalar por passeio? | Resposta: st_npc_rayane "Gosto, se eu puder escolher parar. Agora mesmo achei uma paisagem excelente para não fazer nada." |
| `convivencia_rayane_orla` · linha 464 | Qual é seu caminho favorito por aqui? | Resposta: st_npc_rayane "O que tem menos disputa por espaço. Gosto de voltar com a perna cansada e a cabeça tranquila." |
| `convivencia_italo_cafe` · linha 473 | Conseguiu chegar a alguma conclusão? | Resposta: st_npc_italo "Que eu devia ter feito uma pergunta em vez de ensaiar cinco respostas na cabeça. Semana que vem eu tento de novo." |
| `convivencia_italo_cafe` · linha 475 | Escolheu um lanche ou continua discutindo as opções? | Resposta: st_npc_italo "Fui descoberto. Vou pegar o primeiro que eu estava com vontade de comer, antes de inventar outra reunião." |
| `convivencia_rosangela_praca` · linha 485 | Você lembra qual era a música? | Resposta: co_supervisora "Eu sei cantar até o ponto em que ela fala. Depois dali, alguém vai ter que me ensinar." |
| `convivencia_rosangela_praca` · linha 487 | E a fita, ainda toca? | Resposta: co_supervisora "Toca, mas o radinho agora mastiga a fita. Já tive que salvar minha irmã com uma caneta duas vezes." |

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
| 56 | `convivencia_nina_cafe` | `if cv_lembranca == "repetir"` |
| 58 | `convivencia_nina_cafe` | `elif cv_lembranca == "relato"` |
| 78 | `convivencia_nina_cine` | `if cv_lembranca == "repetir"` |
| 80 | `convivencia_nina_cine` | `elif cv_lembranca == "relato"` |
| 127 | `convivencia_guto_praca` | `if cv_lembranca == "prato"` |
| 129 | `convivencia_guto_praca` | `elif cv_lembranca == "partes"` |
| 131 | `convivencia_guto_praca` | `elif cv_lembranca == "turnos"` |
| 149 | `convivencia_guto_cine` | `if cv_lembranca == "prato"` |
| 151 | `convivencia_guto_cine` | `elif cv_lembranca == "partes"` |
| 153 | `convivencia_guto_cine` | `elif cv_lembranca == "turnos"` |
| 183 | `convivencia_antonio_orla` | `if cv_lembranca == "horarios"` |
| 185 | `convivencia_antonio_orla` | `elif cv_lembranca == "pedido"` |
| 201 | `convivencia_antonio_cafe` | `if cv_lembranca == "observar"` |
| 203 | `convivencia_antonio_cafe` | `elif cv_lembranca == "conversa"` |
| 218 | `convivencia_sergio_feira` | `if cv_lembranca == "catalogo"` |
| 220 | `convivencia_sergio_feira` | `elif cv_lembranca == "vitrine"` |
| 222 | `convivencia_sergio_feira` | `else` |
| 238 | `convivencia_bento_aterro` | `if cv_lembranca == "caminhar"` |
| 240 | `convivencia_bento_aterro` | `elif cv_lembranca == "curto"` |
| 242 | `convivencia_bento_aterro` | `elif cv_lembranca == "banco"` |
| 257 | `convivencia_nara_aterro` | `if cv_lembranca == "tema"` |
| 259 | `convivencia_nara_aterro` | `elif cv_lembranca == "processo"` |
| 297 | `convivencia_lia_praca` | `if cv_lembranca == "mesa"` |
| 299 | `convivencia_lia_praca` | `elif cv_lembranca == "lavar"` |
| 325 | `convivencia_nair_galeria` | `if cv_lembranca == "devolvida"` |
| 327 | `convivencia_nair_galeria` | `elif cv_lembranca == "pendente"` |
| 329 | `convivencia_nair_galeria` | `else` |
| 343 | `convivencia_celina_praca` | `if cv_lembranca == "curta"` |
| 345 | `convivencia_celina_praca` | `elif cv_lembranca == "comentada"` |
| 347 | `convivencia_celina_praca` | `elif cv_lembranca == "roda"` |
| 384 | `convivencia_danilo_cafe_lembranca` | `if cv_lembranca == "ordem_completos"` |
| 386 | `convivencia_danilo_cafe_lembranca` | `elif cv_lembranca == "janela_sorteio"` |
| 388 | `convivencia_danilo_cafe_lembranca` | `else` |

</details>



<details>
<summary>Interfaces e cenas auxiliares chamadas</summary>

Estas chamadas indicam telas e interações cujas escolhas são definidas fora do menu da cena. Escrita, planejamento e oficinas conservam seus próprios estados e regras; o efeito não pode ser inferido só da fala ao redor.

| Linha | Label de origem | Chamada |
|---|---|---|
| 32 | `convivencia_encontro` | `call expression cv_encontro["label"] + "_reabertura"` |
| 34 | `convivencia_encontro` | `call expression cv_encontro["label"]` |
| 37 | `convivencia_encontro` | `call convivencia_trocar_contato(cv_encontro["cid"])` |
| 371 | `convivencia_danilo_cafe` | `call convivencia_danilo_cafe_lembranca` |
| 377 | `convivencia_danilo_cafe_reabertura` | `call convivencia_danilo_cafe_lembranca` |

</details>

<!-- story-docs:end -->
