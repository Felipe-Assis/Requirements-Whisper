# Revisão das 222 escolhas de quem joga

Orca `ctx_21fed208de59` · GPT-6.3-Astra High · `evo/junta` em `19756bdb` · 01/01/2027

Li as 222 opções da tabela nas cenas, incluindo as respostas condicionadas à amizade. A linha extra da tabela é a resposta de Bento em `intermissoes/convivencia.rpy:273`, que acompanha bem a pergunta nova. Os caminhos abaixo partem de `game/story/`. As sugestões mudam só o texto da escolha.

**Eu corrigiria primeiro a revisão de código no café e a prioridade na reunião.** Na primeira, o jogo dá dois pontos de amizade por uma combinação que a opção já não propõe com clareza. Na segunda, a pessoa pode escolher por esforço e o jogo registrar impacto.

## Saúde · O que a escolha ensina

| Local | O que quebra na cena | Troca sugerida |
|---|---|---|
| `act2_levantamento/scene_8_cafe_informal.rpy:81` | “Dependendo do dia” sugere alternar entre revisar e passar para outra pessoa. A opção anterior combinava as duas práticas. Joseph concorda e descreve fazer as duas na mesma revisão (85). César e Joseph ganham um ponto cada. | “Faço os dois. Reviso meu código e depois peço uma segunda opinião.” |
| `act4_arquitetura/scene_16_reuniao_gerenciamento.rpy:104` | “O que pesa mais” pode ser a tarefa mais trabalhosa. O jogo grava `flag_prioridade = "impacto"` e a resposta fala de entregar o que mais importa (105–110). | “Eu começaria pelo que faz mais diferença pra quem usa, mesmo que dê trabalho.” |
| `act1_descoberta/scene_3_reuniao_inicial.rpy:96` | “Sprint ou é tudo de uma vez?” dá a entender que, sem sprint, tudo se faz de uma vez. A equipe acabou de apresentar fases e vai explicar como adapta o método (98–99). | “Como vocês organizam essas fases? Trabalham com sprint?” |
| `act2_levantamento/scene_6_entrevista_stakeholders.rpy:193` | Logo depois de desfazer a ambiguidade de “prático”, a pergunta perde a referência ao questionário. “Com álcool, cigarro e outras drogas, tem alguma coisa dando problema?” pode soar como uma pergunta sobre o consumo das próprias médicas. Elas respondem sobre dados e alertas do paciente (194–195). | “Na hora de registrar o consumo de álcool, cigarro e outras drogas do paciente, falta alguma coisa?” |

## Saúde · A resposta vai para outro assunto

| Local | O que ficou sem resposta | Troca sugerida |
|---|---|---|
| `act2_levantamento/scene_8_cafe_informal.rpy:31` | A pergunta é sobre a correria nos outros projetos. Joseph fala da experiência em equipes e César conta por que entrou na área (34–36). Nenhum conta se o ritmo era parecido. | “Como vocês entraram nessa área? Já trabalharam em outros projetos?” |
| `act3_especificacao/scene_11_almoco_equipe.rpy:139` | “Essa IA já ajuda mesmo em hospital?” Com amizade a partir de 4, Lucas promete mandar um artigo. Abaixo disso, oferece separar alguns. Nenhuma resposta confirma o uso em hospital (141–146). | “Curti essa ideia. Tem alguma coisa pra eu ler sobre IA na saúde?” |
| `act3_especificacao/scene_11_almoco_equipe.rpy:199` | “Qual ataque vocês mais veem por aí?” pede o mais frequente. Mateus oferece uma simulação ou enumera exemplos sem indicar frequência (201–206). | “Você me mostra como reconhecer os ataques mais comuns?” |

## Outras cenas · Informação e continuidade

| Local | O que quebra na cena | Troca sugerida |
|---|---|---|
| `rota_corporativo/co_10_almoco.rpy:71` | “Esse tal de post-mortem” aponta para um termo que Ingrid só usa na resposta a **outra opção** (62). O que se ouviu até aqui foi a piada do estrogonofe e dos incidentes (51–52). A resposta desta opção explica a reunião e a busca de causas sem culpar ninguém. | “E depois de um incidente, como é a reunião pra descobrir o que deu errado?” |
| `intermissoes/convivencia.rpy:253` | Sérgio fala em olhar uma peça sem pensar em consertá-la (248). “Sem pôr preço” troca a avaliação do acabamento por uma estimativa de valor. Ele responde que perde o rigor quando gosta da peça (254). | “Duvido que você consiga olhar sem procurar defeito.” |
| `intermissoes/convivencia.rpy:494` | Sônia já está sentada e diz que o café **veio** numa xícara de verdade (490–491). “E hoje vai ser o quê?” parece colher o pedido depois de servido. | “O que você pediu hoje?” |

## Pressupostos que já vinham do texto anterior

| Local | O que ainda não se sabe | Troca sugerida |
|---|---|---|
| `intermissoes/saude/comum.rpy:675` | Nathalia explica por que escolheu trabalhar com tabagismo (670–673). “Virou médica por isso” atribui ao avô a escolha da profissão inteira. A resposta fala da formatura (676). | “Seu avô chegou a saber que a senhora virou médica?” |
| `rota_startup/st_07_social.rpy:71` | O chat opcional de Lorena menciona as aulas (`game/data/chat_roteiros.rpy:362`). Sem ele, a revelação de que foi professora só aparece em outro ramo do menu (69) ou depois da pergunta (74). | “[NOME_ST_QUALIDADE], o que você fazia antes de trabalhar com testes?” |
| `intermissoes/presenca_elenco.rpy:56` | “Eu também fico com medo” pressupõe uma confidência. César só disse que volta ao caderno para perguntar “funciona como?” (53). É depois da escolha que ele admite o receio (58). | “às vezes eu fico com medo de perguntar o óbvio. vc ainda fica?” |

Na última opção, trocar também a cópia da mensagem em `papo_responder` (57). Não encontrei tratamento trocado, gênero imposto a quem joga ou repetição de “E…”, “né?” ou “tá” que atrapalhasse a conversa. Revisão de leitura, sem alterar o produto nem repetir as suítes da frente.
