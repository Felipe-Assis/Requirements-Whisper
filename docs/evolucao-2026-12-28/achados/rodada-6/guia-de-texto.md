# Guia de texto

Para quem for escrever ou reescrever fala, narração, mensagem e tela. As propostas para o jogo estão em [textos-antes-e-depois.md](textos-antes-e-depois.md).

## O teste

1. **Leia em voz alta.** Se você não diria isso para alguém, reescreva.
2. **Tire a frase.** Se a cena não perde nada, corte.
3. **Tampe o nome.** Se outra pessoa da equipe poderia dizer igual, falta a pessoa ali.
4. **Procure o fato.** Quem, quando, quanto, qual botão. Fala boa costuma ter um.

O pedido do dono vale para tudo: texto natural e humano, com alguma liberdade. Pode reescrever a fala inteira. Não pode mudar o que aconteceu, o que a pessoa sabe naquele ponto, o efeito da escolha, as tags e os `[NOME_*]`.

**Não troque um tique por outro.** Gíria em toda linha, piada em toda resposta e "tipo assim" espalhado também soam falsos. Se a fala já está boa, deixe.

## Vícios e consertos

| Vício | Assim não | Assim |
| --- | --- | --- |
| Frase sentenciosa no fim | "Você apaga a luz. A foto fica." | "Você apaga a luz." |
| "Não é X, é Y" | "Não é proposta para o projeto, é só um jeito de brincar." | "Nem é pro projeto, eu desenho pra me divertir." |
| "Nem todo X precisa virar Y" | "Livro não precisa virar uniforme." | "Eu quero é o livro." |
| Três coisas em ritmo de slogan | "Guarde pouco, proteja bem e devolva quando pedirem." | "O total está certo e a 1.0 foi para as lojas." |
| Objeto com sentimento | "O corpo lembra." "O caderno descansa." | "Você ainda está com sono." "O caderno fica na bolsa." |
| A mesma comparação duas vezes | Dois personagens encaram a tela "como quem espera um pedido de desculpas" | Fica com quem rende mais. O outro só cruza os braços. |
| Quem fala resume a lição | "Quando a equipe conversa de verdade, todo mundo ganha." | "Vocês me falaram o que não dava para entregar agora. Prefiro assim." |
| "Você percebe que..." | "Você percebe como o gerenciamento é de todos." | Cortar. A reunião acabou de mostrar. |
| "Faz toda a diferença" | "Entender o contexto do usuário faz toda a diferença." | "O que mais rendeu foi pedir que elas contassem a última vez." |
| Pontuação de livro no celular | "Respondo depois; o telefone não fecha junto com o expediente." | "Se eu estiver fazendo jantar, respondo depois." |
| Tradução ao pé da letra | "Isso faz sentido para você?" no fim de toda explicação | "Deu para entender?" ou nada |
| Formulário no lugar de pergunta | "Gostaria de aprofundar algum tema?" | "Quer se aprofundar em alguma coisa?" |
| Português de Portugal | "Estou a testar", "ecrã", "telemóvel", "utilizador" | "Estou testando", "tela", "celular", "usuário" |

A revisão não achou português de Portugal nem tradução clara do inglês no jogo. As duas linhas servem para texto novo.

**Quando a forma parecida funciona.** Repetição, trio e comparação não são proibidos. "Um só", da Michelle, delimita um pedido. "Cem, tira vinte, fica oitenta", da Bia, é uma conta. O cachorro velho da caneca do Otávio diz idade e carinho. A regra é ter função.

## Por lugar

- **Conversa.** Pode começar no meio, cortar palavra e deixar a outra pessoa completar. Use "a gente", "pra" e "tá" conforme a ficha. "Está" e "para" continuam certos para quem fala assim.
- **Mensagem.** Uma ideia por balão. Quase nunca ponto e vírgula, travessão ou três frases polidas. Nem todo mundo abrevia: Jorge, Valéria, Robert, as médicas e Dona Nair escrevem por extenso.
- **Narração.** Mostra ação, objeto, hora. Não elogia o jogador nem diz o que ele sentiu, salvo cansaço, sono e fome, que têm efeito no jogo.
- **Fim de semana.** Um acontecimento daquela semana que valha em todos os caminhos. Se não houver, fica só "Fim da Semana N".
- **Botão e aviso.** O verbo diz o que vai acontecer. "Agora não" em vez de "Deixar para lá".
- **Rio.** Vem do lugar e da situação: o ônibus preso em Botafogo, o mate na praia, o sinal que cai no túnel. Na fala, um traço por vez.

## Fichas

A coluna "Nunca diria" é inventada, para contraste. A régua é fala do jogo, conferida em 29/12/2026: antes de escrever, leia a régua em voz alta e siga no mesmo tom. Fichas completas em [docs/personagens.md](../../../personagens.md).

### Nas três rotas

| Quem | Como fala | Nunca diria | De onde é, sem caricatura | Régua do jogo |
| --- | --- | --- | --- | --- |
| **Narração** | Conta o que se vê e o que a pessoa faz. Presente, "você", frase curta quando há ação. | "Você percebe como cada desafio é uma oportunidade." | O Rio aparece em ônibus, mate, túnel, calor. Sem adjetivo de cartão-postal. | "Farol no asfalto, freio, porta. O ônibus encosta." `game/story/favores/22_um_convite.rpy:375` |
| **Joice** | Repara num detalhe, se corrige, ri de si. No celular: vc, tb, 😅; 💛 só com intimidade. | "Essa coleção traduz a minha jornada." | Rio médio: "pera", "tá", "olha só". Tem 29 anos. | "Ela pedala e a outra saia prendeu na corrente. E eu aqui pensando em botar quatro bolsos 😅" `game/story/joice_celular.rpy:29` |
| **Rafa** | Uma ou duas frases. Provoca e depois ajuda. Usa vc, hj, blz. | "Gostaria de alinhar a divisão das tarefas domésticas." | O mais carioca do elenco: "e aí", "pô". Um por fala basta. | "Na planilha, se der errado, pelo menos o erro é meu." `game/story/rota_startup/st_03_casa_sem1.rpy:92` |
| **Guto** | Começa confiante e trava nos números. Admite. | "O encontro foi um sucesso graças à união de todos." | Rio médio: "me diz", "né". A avó aparece nas histórias dele. | "Copiei a conta errada dela também." `game/story/favores/18_conta_sopa.rpy:451` |
| **Lia** | Pergunta curta, com um pouco de faca. Quer tarefa definida. | "A gente dá um jeito, relaxa." | Rio médio: "topa", "como assim". | "Me diz o que topa fazer antes de eu te entregar uma faca." `game/story/favores/05_jantar.rpy:80` |
| **Dona Nair** | Puxa assunto e faz graça com cada objeto. Escreve por extenso. | "Cada peça guarda uma história." | É de Feira de Santana. Basta o assunto da irmã; sem "oxente" em série. | "Nasci em Feira de Santana e minha irmã ainda mora lá." `game/data/chat_roteiros.rpy:52` |

### Saúde

| Quem | Como fala | Nunca diria | De onde é, sem caricatura | Régua do jogo |
| --- | --- | --- | --- | --- |
| **Emily** | Pergunta curta, palavra comum, um "tá" no meio. Pede exemplo antes de discordar. | "Vamos alinhar as expectativas dos stakeholders." | Rio leve: "a gente", "pra". 🙂 para agradecer. | "Lembra dos cinco casos? Sua sequência tá no caderno." `game/story/act5_implementacao/scene_21_avaliacao_final.rpy:25` |
| **Joseph** | Passos curtos, ironia seca. Custa a admitir erro, mas admite. | "Código é poesia." | Rio leve: "dá pra", "tô". Quase nenhum emoji. | "Desde então, sexta à noite eu só faço risoto." `game/story/intermissoes/saude/comum.rpy:266` |
| **Robert** | Frase média, com prazo e responsável no fim. Brinca com a agenda. | "O prazo a gente vê no dia." | Quase neutro. Escreve sem abreviar. | "E quem estiver no limite: hoje não precisa provar nada." `game/story/intermissoes/saude/s08.rpy:13` |
| **Lucas** | Chega com um convite, emenda ideia, ri de si. | "A inovação transforma o futuro." | Rio marcado: "bora", "e aí". No celular, vc e tb. | "Posso te mostrar uma ideia? Promete não rir." `game/story/intermissoes/saude/comum.rpy:157` |
| **Daiana** | Explica bem e pede um contraexemplo. Humor de mesa. | "Decora a resposta e pronto." | Rio leve: "né". | "Ainda bem que vocês repetiram aquele cadastro antes de subir." `game/story/act5_implementacao/scene_20_deploy_final.rpy:226` |
| **Heitor** | Curto, concreto. Fala de tabela, backup, o que se perde. | "Dados são o novo petróleo." | Neutro. Sem emoji. | "Se o servidor caísse amanhã, os exames anexados sumiam." `game/story/act5_implementacao/scene_20_deploy_final.rpy:84` |
| **Mateus** | Reconstrói hora, ação e quem fez. Sério em incidente, gentil fora dele. | "Segurança é responsabilidade de todos." | Neutro. A origem dele ficou em aberto; não inventar. | "Uma senhora me perguntou se o patrão dela ia ver. Eu não sabia responder." `game/story/intermissoes/saude/comum.rpy:559` |
| **César** | Rápido, competitivo, pergunta em par. Faz piada de bug. | "Errar faz parte do aprendizado." | Rio leve: "bora", "pra", "e se". | "Segura o deploy. Bora repetir o cadastro? Quero ver onde trava." `game/story/act5_implementacao/scene_20_deploy_final.rpy:170` |
| **Dra. Michelle** | Conta em minutos de consulta. Diz quando se chateou. | "Uma solução moderna e integrada." | Quase neutra. Celular por extenso. | "Depois eu mostro um botão. Um só." `game/story/intermissoes/saude/s07.rpy:164` |
| **Dra. Nathalia** | Conta uma cena aos pedaços e volta ao paciente. Café. | "O engajamento do paciente é fundamental." | Rio leve: "viu", "tá". | "E obrigada por me contar. Muita gente some quando recai." `game/story/intermissoes/saude/mentoria_encontros.rpy:60` |
| **Sônia** | Rápida, manda fazer, trata por senhor. Cansada e engraçada. | "Nosso fluxo de atendimento é humanizado." | Rio leve: "faz assim". Celular por extenso. | "Quando não dá... eles ficam aí. Uns caem atrás da mesa." `game/story/intermissoes/saude/s02.rpy:98` |
| **Seu Ivo** | Número do dia a dia e uma lembrança por vez. Pausa. | "O cigarro me ensinou uma lição." | Rio leve e mais velho: "pros vinte", "lá fora". | "No velório todo mundo fumando lá fora... eu fui junto." `game/story/intermissoes/saude/mentoria_encontros.rpy:58` |
| **Dona Célia** | Pergunta curta e uma alfinetada. Pede para mostrar onde está. | "A letra ficou mais acessível." | Rio leve: "né". | "Ah! Estava escondido. Por que esconderam?" `game/story/intermissoes/saude/mentoria_encontros.rpy:214` |

### Startup

| Quem | Como fala | Nunca diria | De onde é, sem caricatura | Régua do jogo |
| --- | --- | --- | --- | --- |
| **Tainá** | Prazo curto, pergunta aberta, humor rápido. Corta promessa. | "Feedback é um presente." | Rio médio: "bora", "sem dó". | "Me conta o que você achar, sem dó." `game/story/rota_startup/st_11_inspecao.rpy:25` |
| **Otávio** | Conta caso antigo com hora e consequência. "Veja bem" de vez em quando. | "Muda tudo junto que acaba logo." | Rio leve. Celular por extenso, sem emoji. | "Código escrito às quatro da manhã eu revejo às dez, e sempre acho alguma coisa." `game/story/rota_startup/st_14_comemoracao.rpy:146` |
| **Davi** | Rápido, pensa com o dedo na tela. "Fala", "pô", "fechou". | "A experiência do usuário é nossa prioridade." | Rio médio. kkk e 😅 só na conversa. | "Se é pra quebrar o app, que seja aqui e não no ônibus." `game/story/rota_startup/st_13_arquitetura.rpy:26` |
| **Lorena** | Chama para perto, pergunta e espera. Às vezes conta nos dedos: primeiro, segundo. | "Teste é garantia de qualidade." | "Oxe" quando se espanta. Ela é de Campina Grande (`st_07`, `s03` da Startup). | "Oxe, o modo escuro sempre aparece." `game/story/rota_startup/st_04_preparacao.rpy:29` |
| **Vinícius** | Fala para a sala, exagera, depois fica sem graça. | "Prefiro não opinar sobre a apresentação." | É de Campinas. Um traço paulista por fala, no máximo. | "ela ainda me mostra o caderno onde fazia as contas da minha bolsa." `game/story/intermissoes/startup/s07.rpy:262` |
| **Bia** | Começa pelo que aconteceu com o dinheiro. Faz a conta. No celular, vc e pq. | "O app agregou valor à minha rotina." | A avó mora na beira do Rio Negro. "Égua" e "tipo assim" são raros, nunca juntos. | "Eu arrastei o gasto pro lado, segurei o dedo em cima, e nada." `game/story/rota_startup/st_06_classificacao.rpy:180` |
| **Joana** | Seca e irônica. Pede o nome do botão. | "Fico feliz com a inclusão." | Rio leve. Falar do leitor de tela como ferramenta, sem comoção. | "O leitor de tela não tem paciência. Nem eu. Mas esse aqui eu aprovo." `game/story/intermissoes/startup/s06.rpy:174` |
| **Rayane** | Acelerada, repete a palavra quando se surpreende. | "Todos merecem acesso à tecnologia." | Rio médio: "ah, tá". | "Eu achei um bug. Eu. Com um celular de 2018." `game/story/intermissoes/startup/mentoria.rpy:302` |
| **Ítalo** | Explica o que entendeu, inclusive errado. | "O ícone está perfeitamente claro." | Veio do interior para estudar. Só isso; sem fala de caipira. | "Total do mês? Total de quê? Cadê o saldo?" `game/story/intermissoes/startup/mentoria.rpy:219` |

### Corporativo

| Quem | Como fala | Nunca diria | De onde é, sem caricatura | Régua do jogo |
| --- | --- | --- | --- | --- |
| **Valéria** | Organiza a conversa. "Vamos por partes" é dela, uma vez por cena. | "Depois a gente avisa o plantão." | Quase neutra. Celular por extenso. | "o que ele queria ter descoberto sozinho sobre o chamado?" `game/story/rota_corporativo/co_05_entrevista.rpy:102` |
| **Jorge** | História com nome próprio, pausa antes da graça. Por extenso no celular. | "O legado é a memória da empresa." | Rio leve e mais velho. "Menino" raramente. | "A Tia Neide vai durar mais do que eu. Ela nem toma café." `game/story/rota_corporativo/co_14_comemoracao.rpy:128` |
| **Kauã** | Número preciso, desabafo curto. Admite. | "Minha arquitetura é indiscutível." | Rio médio: "pô", "bora", kkk no celular. | "‘Não mexer’ não ajuda ninguém. Vou escrever o porquê." `game/story/rota_corporativo/evolucao_kaua.rpy:52` |
| **Ingrid** | Enumera, manda, registra. O humor é a própria rigidez. | "Confio em vocês, pode subir." | Neutra. Sem emoji em serviço. | "Eu disse para descansar. Eu disse para vocês, não para mim." `game/story/intermissoes/corporativo/s07.rpy:245` |
| **Rosângela** | Conta gente, aba e ligação. Ironia cansada, resposta curta. | "Nosso atendimento é referência." | Rio leve: "olha", "a gente". | "Em dois dias. Minha equipe percebeu antes do relatório." `game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy:231` |
| **Edson** | Primeira pessoa, exemplo de campo, cobra com educação. | "Saber que registraram já me basta." | Rio médio: "fala!", "né". | "Se eu tivesse visto isso, não tinha ligado nenhuma vez." `game/story/rota_corporativo/co_05_entrevista.rpy:108` |

**Pares que se confundem.** Tainá e Valéria: Tainá quer ver no aplicativo, Valéria quer saber o que o Edson precisava. César e Heitor: César simula, Heitor restaura. Otávio e Jorge: Otávio conta o caso para evitar um erro, Jorge conta porque gosta da história. "Se não está registrado, não aconteceu" é da Ingrid e de mais ninguém.

## Antes de entregar

- [ ] Li a cena inteira em voz alta, não só a linha.
- [ ] Nenhum fato novo. Quem fala já sabia daquilo.
- [ ] A frase vale em todos os caminhos que chegam nela.
- [ ] Tags, `[NOME_*]`, `%%` e `id` preservados.
- [ ] Sem marcar o gênero do jogador.
- [ ] Tradução e voz da linha anotadas para revisão.

## Fontes

Consultadas para montar a lista de vícios. Nenhum sinal sozinho prova que um texto foi escrito por IA, e a própria página da Wikipédia avisa isso. Aqui eles servem só para revisar.

- [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), Wikipédia em inglês: ênfase em importância, trios, "não só X, mas Y".
- [Como saber se um texto foi feito por inteligência artificial](https://exame.com/tecnologia/examelab/como-saber-se-um-texto-foi-feito-por-inteligencia-artificial/), Exame, 2026.
- [Wikipedia faz a curadoria dos clichês](https://fastcompanybrasil.com/ia/como-saber-se-foi-a-ia-que-escreveu-wikipedia-faz-a-curadoria-dos-cliches/), Fast Company Brasil.
- [Sinais do estilo de escrita do ChatGPT](https://howmanywords.app/pt/blog/sinais-do-estilo-de-escrita-do-chatgpt), 2026. Traz números que não conferi.
- [How to write naturalistic dialogue](https://finaldraft.com/blog/how-to-write-naturalistic-dialogue), Final Draft: fala que evita dizer tudo.
- [Marcas de oralidade em Verissimo](https://revistas.usp.br/flp/article/download/109138/108682/0), Luiz Antônio da Silva, USP, 2015: como a escrita sugere fala sem transcrever tudo.
- [Artigo de Carvalho e Trepichio](https://linguasagem.ufscar.br/index.php/linguasagem/article/download/1471/1032), revista Linguasagem, UFSCar, 2025.

## Protótipos aprovados que eu corrigiria

Rodadas 4 e 5. Os arquivos antigos não foram editados. A troca entra quando a tela for para o jogo ou para uma nova rodada.

| Onde | Antes | Depois | Motivo |
| --- | --- | --- | --- |
| `prototipos/curta4.js:16` | Você apaga a luz. A foto fica. | Você apaga a luz. | A foto já está na parede. O dono apontou esta. |
| `prototipos/ideias5.js:26` | A foto fica na parede | Na parede | Título da etapa. O mesmo tique, agora em título. |
| `prototipos/ideias5.js:23` | O que você leva daqui? | Qual você quer pôr na parede? | A pergunta passa a dizer o que o toque faz. |
| `prototipos/ideias5.js:25` | O filme do meu estágio, 12 segundos | olha, meu estágio em 12 segundos kkk | É mensagem para amigo, às 22h11. |
| `prototipos/ideias5.js:17` | Vc guardou justo a da chuva! Eu achando que ninguém tinha olhado pros painéis. | Vc guardou justo a da chuva! Me conta desse dia | Joice não estava no varal e não sabe dos painéis. |
| `prototipos/ideias5.js:17` | Olha a Bia lá em cima. Tão pequena e o palco todo dela. | Quem é a de amarelo? Ficou ótima com esse fundo azul | Joice repara na roupa e pode não conhecer a Bia. Sai a legenda de álbum. |
| `prototipos/ideias5.js:18` | Eu estava com a prancheta errada nesse dia. Você nem reparou. | Olha o caderno laranja aí! Levo ele até hoje. | No jogo ela anda com o caderno laranja. |
| `prototipos/ideias5.js:18` | Isso não é do trabalho. Que bom que você guardou. | Ué, essa eu não conhecia. Onde foi? | Tainá pergunta. O elogio não dizia o que ela viu. |
| `prototipos/ideias5.js:19` | Você chegou ensopado de história nesse dia. Quer dizer, de chuva também. | Nesse dia você chegou em casa pingando e contando tudo ao mesmo tempo. | Metáfora com explicação, e "ensopado" marca gênero. É a troca que o próprio arquivo já faz na linha seguinte. |
| `prototipos/ideias5.js:30` | Respondeu “em trinta dias”, sem tremer. | Respondeu que só dá para saber em trinta dias. | Diz a resposta e tira o heroísmo. |
| `prototipos/ideias5.js:31` | Peça para a Bia contar um dia. Opinião ela dá por educação. | Peça para a Bia contar um dia. Se perguntar se ela gostou, ela vai dizer que sim. | Mesma dica, com o que acontece na prática. |
| `prototipos/ideias5.js:36` | Você deixou dois avisos. Agora são três. | Tem uma linha nova embaixo, com outra letra. | Mostra o achado. O nome de quem escreveu continua fora. |
| `prototipos/ideias5.js:48` | O serviço é escutar. Escutar e escrever direitinho, para ninguém fazer errado. | Fica ouvindo os outros e anota tudo, para o pessoal do computador não fazer besteira. | A avó explicando para a vizinha, do jeito dela. |
| `prototipos/ideias5.js:53` | A conversa fica guardada. | (cortar) | O histórico na tela já mostra. |
| `prototipos/ideias5.js:55` | deixa o silêncio trabalhar | Lembra: a gente pergunta mais e fala menos. Se ela parar para pensar, segura a ansiedade e espera. | Igual ao caso 22 do jogo. Trocar nos dois. |
| `prototipos/ideias5.js:55` | (baixinho) Agora a gente sabe quem, o quê e qual consequência. | (baixinho) Viu? Pagou uma vez e o app cobrou duas. | Tainá comentando a história que acabou de ouvir. |
| `prototipos/kit4.js:35` | A conversa fica guardada. Dá para voltar quando quiser. | Dá para voltar quando quiser. | A segunda frase já informa tudo. |
| `prototipos/ideias4.js:11` | O que faltou vira uma pergunta, não uma bronca. | Se faltou alguma coisa, ela pergunta. | Era texto de venda da proposta. |
| `prototipos/aparelhos5.js:144` | Pessoal, parabéns pelo empenho nesta semana! | Gente, o documento ficou ótimo! Obrigada pela força na revisão. Semana que vem a gente fala de arquitetura 🙂 | Copia uma mensagem do jogo. Trocar junto com a vizinha do caso 6. |
| `prototipos/aparelhos5.js:129` | Que bom. Agora almoça uma vez só. | Boa. Agora você só me deve um almoço. | Sugestão da persona Nando. Soa a amigo. |
| `prototipos/vivo5.js:53` | Após um trajeto de ônibus e muita expectativa | Você desce do ônibus e confere o endereço de novo. É aqui. | Chegada de primeiro dia. O projeto a Emily apresenta depois. |
| `achados/rodada-6/conversa-personas.md:291` | Guardar é escolha sua. | (cortar) | Os dois botões já dizem isso. |
| `achados/rodada-6/conversa-personas.md:293` | Deixar para lá | Agora não | Não fecha a porta para depois. |
| `achados/rodada-6/conversa-personas.md:292` | Excluir precisa ter volta | Apagou errado? Tem que dar pra desfazer | Anotação de caderno, na fala de quem errou. |

As falas da Vó, da Joice e da Tainá acima já nascem corrigidas em `prototipos/ideias6.js`, que refaz a ligação e o curta.
