# Propostas de evolução, segunda rodada

28/12/2026 · versão 1.8.2. Nada foi implementado. Texto das 17 propostas da página `index.html`, sem as imagens. Voz e tamanho estão em [medidas](achados/rodada-2/medidas-tamanho-e-voz.md) e [custo de voz](achados/rodada-2/custo-de-voz.md). As cenas são ilustrativas. As opiniões de personas são **simulações por IA**. Os tamanhos são estimativas em trabalho de uma pessoa. A primeira rodada, com a evidência de cada fato e os defeitos D1 a D12, está em [propostas.md](propostas.md).

## Ideias grandes

### O plantão da GranaGo
A versão do aplicativo que você montou vai para as mãos dos personagens, e você atende quem teve problema.

- **Onde:** Startup, semanas 6 a 8
- **Quem:** Bia, estudante que usa o aplicativo de gastos GranaGo. Davi, desenvolvedor. Otávio, diretor de tecnologia.
- **Hoje:** Você escolhe uma versão na bancada (a tela em que se testa o aplicativo), mas o lançamento da semana 8 acontece do mesmo jeito, qualquer que seja ela.
- **Quadro 1:** Você escolhe. Na semana 6, você testa o aplicativo e publica uma versão. Neste exemplo, a versão A, que tem um defeito. Na tela: Davi: Qual versão a gente publica? · opções: Versão A: o gasto some ao tocar em Excluir / Versão B: pergunta antes de apagar
- **Quadro 2:** O jogo responde com a sua versão. Na semana 8, a novidade é liberada primeiro para 1 em cada 10 usuários da história. Bia, uma personagem, liga. O total caiu de R$ 100 para R$ 80. Na tela: Bia, por telefone: Toquei em excluir, desisti e cancelei. O almoço sumiu mesmo assim! · Gastos da Bia Almoço R$ 20,00 Almoço R$ 20,00 Livros R$ 40,00 Transporte R$ 20,00 Total R$ 80,00
- **Quadro 3:** Você decide. Nenhuma opção encerra o jogo. Aqui, você decide corrigir, e cada resposta leva a uma conversa diferente. Na tela: Otávio: E agora? A maioria dos usuários ainda não recebeu essa versão. · opções: Desligar a novidade e avisar a Bia / Corrigir hoje e repetir os testes / Esperar mais relatos antes de mexer
- **Quadro 4:** À noite, você vê o efeito. Já com a correção, Bia repete o que fez de manhã. Desta vez o gasto continua lá. Na tela: Bia: Agora ele perguntou antes. Cancelei e o almoço ficou.
- **Por quê:** Teste, versão e lançamento deixam de ser assunto de conversa e viram algo que você causou. Três personas, uma de cada rota, pediram isso sem combinar.
- **Tamanho:** 3 a 5 semanas
- **Risco:** A versão com defeito virar a única história interessante. As duas precisam render uma boa cena. Com a B, Bia ligaria por outro motivo: ela lançou o mesmo almoço duas vezes, e o aplicativo pergunta se quer apagar, mas não diz qual dos dois.
- **Teste antes:** Mostrar as duas listas em papel a 5 pessoas. Se menos de 3 explicarem o que a versão causou, eu paro aqui.
- **Origem:** GPT-6.3-Astra (primeira escolha dele) e as personas Bia e Caio

### Uma manhã no balcão da clínica
Antes de falar em requisitos, você senta na recepção e atende pacientes usando o sistema.

- **Onde:** Saúde, semana 2
- **Quem:** Sônia, recepcionista. Seu Ivo, paciente. Emily, colega que cuida dos requisitos.
- **Hoje:** As pessoas contam os problemas em conversas e numa visita opcional à recepção. Você nunca atende ninguém.
- **Quadro 1:** Você está na recepção do ambulatório, ao lado da Sônia, com a fila começando. Na tela: Sônia: Senta aqui comigo. Hoje quem digita é você.
- **Quadro 2:** Você atende. Preenche a ficha com o que ele tem. O sistema não deixa salvar sem CPF. Na tela: Seu Ivo: Esqueci o CPF em casa, minha filha. Dá para fazer sem? · Cadastro Nome Ivo CPF obrigatório Não foi possível salvar
- **Quadro 3:** O problema acontece com você. O telefone toca, a tela perde o que você digitou e a fila cresce. Na tela: Sônia: Era o telefone. Voltou? Ih... apagou tudo. · Fila Esperando 6 pessoas A ficha voltou em branco
- **Quadro 4:** Depois, você usa isso. O que você apontar vira o primeiro requisito, escrito a partir do que viveu. Na tela: Emily: Me mostra onde a ficha te atrapalhou. · opções: No CPF obrigatório / Quando perdeu o que eu digitei / Na fila que eu não via
- **Por quê:** Quem nunca ouviu a palavra requisito entende o problema antes do termo. E o jogador age logo no começo.
- **Tamanho:** 3 a 4 semanas
- **Risco:** Virar um teste de digitação. São três pacientes, sem cronômetro e sem derrota.
- **Teste antes:** Fazer com fichas de papel e uma pessoa no papel da Sônia. A pessoa deve citar sozinha pelo menos um dos dois problemas.
- **Origem:** Persona Bia. Inspiração: Papers, Please, jogo em que se comparam documentos com regras.

### O aplicativo do trabalho no seu celular
O GranaGo passa a funcionar de verdade no celular do jogo, e a turma da República usa.

- **Onde:** Startup, a partir da semana 6
- **Quem:** Rafa, com quem você divide a República. Davi, desenvolvedor.
- **Hoje:** Na história, o aplicativo já está no seu celular. Mas você só mexe nele de verdade na bancada de testes.
- **Quadro 1:** Você está em casa, à noite. O aplicativo que você ajudou a fazer está no seu celular. Na tela: Rafa: Fiz o mercado. Lança aí no teu aplicativo para a gente dividir?
- **Quadro 2:** Você usa. O celular ocupa a tela, como um aplicativo comum. Você lança, exclui e cancela à vontade. Na tela: GranaGo Mercado · Rafa R$ 62,00 Gás R$ 38,00 Total R$ 100,00 Lançar gasto
- **Quadro 3:** O defeito aparece em casa. Você toca em Marcar problema, e o jogo guarda os passos que você fez. Na tela: Rafa: Ué, cadê o meu mercado? · GranaGo Mercado · Rafa R$ 62,00 Gás R$ 38,00 Total R$ 38,00 Marcar problema
- **Quadro 4:** No dia seguinte, você leva o registro ao Davi, corrige e testa de novo na cozinha. Na tela: Davi: Com os passos eu consigo repetir. Bora consertar?
- **Por quê:** Aprende-se mexendo, não respondendo sobre uma tela. É também o jeito natural de jogar no celular.
- **Tamanho:** 4 a 6 semanas
- **Risco:** Construir um aplicativo dentro do jogo. A primeira versão só lança, exclui e cancela.
- **Teste antes:** Um protótipo só da tela do celular, sem história. Se a pessoa não achar o defeito em 3 minutos, precisa de pista.
- **Origem:** Personas Bia e Caio, sem combinar. Vem depois do plantão, porque reaproveita a mesma ligação com a versão publicada.

### A semana acontece mesmo quando você não está
Duas pessoas precisam de você na mesma hora. Você escolhe uma, e a outra conta depois como foi.

- **Onde:** Qualquer rota, em alguns sábados
- **Quem:** Danilo, amigo do futebol. Guto e Lia, colegas da República.
- **Hoje:** Poucas escolhas fecham outra. Danilo e Guto só aparecem em histórias opcionais.
- **Quadro 1:** Dois pedidos, um horário. O jogo avisa que você só consegue ir a um. Na tela: Sábado, 14h Danilo Falta um no time. Aterro, às 15h? Guto Jantar para sete hoje. Me ajuda na cozinha às 15h?
- **Quadro 2:** Você escolhe o futebol. Joga a cena com o Danilo e ganha a foto do time. Na tela: Danilo: Você veio! Entra no segundo tempo.
- **Quadro 3:** O jantar aconteceu sem você. Lia e Guto se viram sem você. Para jogar esta cena, escolha o Guto em outra partida. Na tela: Enquanto isso, na República
- **Quadro 4:** No dia seguinte, Guto conta como foi, sem mágoa. No fim do jogo, cada um lembra quem apareceu. Na tela: Guto: A Lia salvou o arroz. Guardei um prato para você.
- **Por quê:** A cidade parece viva, e surge um motivo real para jogar de novo. Dá mais palco a Danilo e Guto, como você já pediu para os personagens homens.
- **Tamanho:** 2 semanas para um sábado; 3 a 5 para virar regra
- **Risco:** Parecer castigo. O outro lado sempre conta algo bom.
- **Teste antes:** Se 3 de 5 pessoas recarregarem o jogo por medo de perder conteúdo, a ideia não serve.
- **Origem:** Persona Ravi e GPT-6.3-Astra

### Três empresas, um problema só
Depois de terminar duas rotas, aparece um caso final que precisa das equipes que você conheceu.

- **Onde:** Depois do fim, com pelo menos duas rotas concluídas
- **Quem:** Bia, usuária do GranaGo. Emily (Saúde), Otávio (Startup) e Valéria (Corporativo), que você conheceu nas rotas.
- **Hoje:** Cada rota é uma história isolada. Terminar uma não abre nada novo nas outras.
- **Quadro 1:** Você está no quarto, depois do estágio, e chega uma mensagem estranha. Na tela: Bia O GranaGo me mostrou um lembrete de consulta médica. Eu nunca contei isso para o aplicativo!
- **Quadro 2:** Você escolhe quem chamar pelo celular. Cada pessoa conhece um pedaço da história. Quem você ainda não conhece ganha uma apresentação curta. Na tela: Quem você chama primeiro? Emily conhece o cadastro da clínica Otávio conhece o aplicativo de gastos Valéria sabe investigar registros
- **Quadro 3:** Você investiga os registros com a Valéria e descobre que a clínica mandou o dado sem a Bia autorizar. Na tela: Valéria: Olhe os registros. Ninguém perguntou à Bia se podia. · Registros 08:02 clínica envia lembrete 08:03 GranaGo recebe Autorização não encontrada
- **Quadro 4:** Você decide a regra que vale dali em diante. A conversa final muda conforme a regra e quem você chamou. Na tela: Otávio: O que a gente muda para isso não se repetir? · opções: Só trocar dados se a pessoa autorizar / Desligar a troca entre os dois sistemas / Avisar as pessoas e manter como está
- **Por quê:** Dá um grande final ao jogo e um motivo para jogar outra rota.
- **Tamanho:** 8 a 12 semanas
- **Risco:** Só quem termina duas rotas vê. É a mais cara para o menor público, por isso não é a primeira.
- **Teste antes:** Escrever só a primeira cena e perguntar a quem terminou uma rota se começaria outra por causa dela.
- **Origem:** Persona Hugo e GPT-6.3-Astra

### Modo turma
A sala inteira investiga o mesmo chamado, mas cada metade vê só um lado.

- **Onde:** Fora da campanha: uma aula de 50 minutos
- **Quem:** Edson, que abriu o chamado. Ingrid, que confere os registros. Valéria, que conduz a conversa final.
- **Hoje:** Não há como usar um trecho do jogo em aula nem entregar o que o aluno fez.
- **Quadro 1:** Metade da turma abre o grupo A e vê a história pelo Edson: o chamado 48215 fechou e ele não sabe por quê. Na tela: Edson: Meu chamado aparece como resolvido. Mas ninguém resolveu! · Grupo A
- **Quadro 2:** A outra metade abre o grupo B e vê os registros com a Ingrid: quem fechou foi uma regra automática. Na tela: Ingrid: Autor do encerramento: sistema. Motivo: 72 horas sem resposta. · Grupo B
- **Quadro 3:** Cada dupla escreve um palpite. Depois os grupos conversam. Só juntando os dois lados a história fecha. Na tela: Antes de conversar, anote Quem fechou o chamado?   Que prova você tem?
- **Quadro 4:** No fim, cada dupla tem uma folha para entregar ao professor. O jogo não dá nota. Na tela: Valéria: Qual informação mudou a sua ideia? · Folha da dupla Palpite inicial Prova que mudou O que ainda falta saber
- **Por quê:** Leva o jogo para dentro da disciplina onde ele nasceu. Não precisa de servidor.
- **Tamanho:** 2 a 4 semanas
- **Risco:** Uma dupla resolver tudo sozinha. É o que o teste em papel precisa mostrar.
- **Teste antes:** Uma aula com cartões de papel, antes de programar qualquer coisa.
- **Origem:** Persona Marina e GPT-6.3-Astra

### Crie um caso para alguém resolver
O jogador ou o professor monta um desafio com as peças do jogo e passa adiante.

- **Onde:** Menu inicial, liberado depois da rota Corporativo
- **Quem:** Kauã, desenvolvedor da Compasso.
- **Hoje:** Os casos são fixos. Quem terminou não tem o que fazer de novo.
- **Quadro 1:** Você está no laboratório com Kauã e abre Criar caso. Na tela: Kauã: Faz um caso que me pegue. Duvido.
- **Quadro 2:** Você monta escolhendo a pessoa, o número de horas e o resultado esperado. O jogo confere se o resultado esperado combina com a regra das 72 horas. Na tela: Novo caso Pessoa Edson Horas sem resposta 71 O que deve acontecer continua aberto Testar o caso
- **Quadro 3:** Outra pessoa joga. Você manda um arquivo pequeno, ela abre o seu caso e dá um palpite antes de ver o resultado. Na tela: Kauã: 71 horas... a regra é 72. Vai fechar ou não? · opções: Fecha sozinho / Continua aberto
- **Quadro 4:** No fim, o jogo mostra o seu caso ao lado dos vizinhos, de 72 e 73 horas, para vocês verem onde a regra vira. Na tela: 71 h, 72 h e 73 h 71 h aberto 72 h fechado 73 h fechado
- **Por quê:** Criar um bom caso de teste ensina mais do que responder um. E dá vida longa ao jogo sem você escrever tudo.
- **Tamanho:** 4 a 6 semanas para uma única regra
- **Risco:** Todos os casos ficarem iguais. Se isso acontecer com cartões, não vale programar.
- **Teste antes:** Três duplas criam casos com cartões. Se saírem iguais, paro.
- **Origem:** Personas Hugo e Marina e GPT-6.3-Astra. Só depois do modo turma.

### O curta do seu estágio
No fim, três lembranças suas viram um vídeo curto, com movimento.

- **Onde:** Epílogo de qualquer rota
- **Quem:** As pessoas com quem você passou mais tempo.
- **Hoje:** O epílogo tem finais escritos, uma retrospectiva e um quarto com a sua foto no mural. As ilustrações são paradas.
- **Quadro 1:** Você está no quarto, na última noite, e escolhe três momentos que viveu. Na tela: Que lembranças você leva? · opções: O jantar na República / A exposição na chuva / A despedida da equipe
- **Quadro 2:** A ilustração ganha vida: vapor na panela, gente se mexendo, luz tremendo. Dura uns 5 segundos. Na tela: 
- **Quadro 3:** A próxima lembrança entra em seguida, com a sua música. Os rostos quase não se movem, para não deformar. Na tela: 
- **Quadro 4:** O vídeo fica guardado no menu. Dá para pausar ou pular. Cada partida gera um diferente. Na tela: Seu estágio na GranaGo
- **Por quê:** É a ideia que melhor usa ComfyUI e geradores de vídeo: poucas cenas, muito efeito e fáceis de revisar.
- **Tamanho:** 1 semana para 3 cenas; 3 a 4 para todas
- **Risco:** Mãos e rostos que mudam entre um quadro e outro. Só entra o que você aprovar.
- **Teste antes:** Animar uma única ilustração e você dizer se gosta. Cada 5 segundos em 1080p pesa cerca de 1 a 2,5 MB (estimativa).
- **Origem:** Persona Ravi e a pesquisa de ferramentas

## Melhorias

### Acertar precisa exigir leitura
Embaralhar as respostas, deixá-las do mesmo tamanho e, para quem erra, fazer outra pergunta, com um exemplo concreto.

- **Onde:** Startup, semana 3
- **Quem:** Lorena, que cuida da qualidade. Vocês revisam o RF05, a regra que diz “Ao excluir um gasto, ele é removido da lista”.
- **Hoje:** A resposta certa é a primeira e a mais longa. Quem erra só precisa clicar em um botão único para seguir. (RF04 é o número de outra regra.) Na tela: Qual é o defeito do RF05? · opções: Ausente: falta a confirmação, o cancelamento e o recálculo do total que combinamos com a Bia. / Redundante com o RF04, que fala de editar gasto. / Está completo e dá para testar.
- **Com a proposta:** Mesma pergunta, respostas parecidas em tamanho e em outra ordem. Se errar, Lorena pergunta: “A Bia tocou em excluir sem querer. O que a regra manda fazer?” Na tela: Qual é o defeito do RF05? · opções: Repete a regra que fala de editar um gasto. / Não diz o que acontece se a pessoa cancelar. / Mistura duas ações na mesma frase.
- **Por quê:** Em 67 perguntas com uma só resposta certa, ela é a mais longa em 56. Na Startup, é a primeira em 22 de 26. Um robô que clica sempre na primeira acertou 28 de 36 decisões dessa rota.
- **Tamanho:** Pequeno para uma rota, médio para as três
- **Risco:** Embaralhar por código quebraria perguntas em que a ordem importa. É para fazer à mão.
- **Origem:** Personas Nando e Ivo, e medições

### A Bia responde ao que você escreveu
Um texto seu volta semanas depois, diante de um caso novo, e você decide se ele ainda serve.

- **Onde:** Startup: você escreve na semana 3, ela volta na semana 5
- **Quem:** Bia pediu para corrigir um gasto lançado como R$ 45 em vez de R$ 4,50. Você escreveu a regra.
- **Hoje:** Semana 3: Tainá promete levar o texto. Depois disso a Bia nunca responde, e ele fica guardado no notebook. Na tela: Tainá: Na próxima conversa com a Bia, eu levo o seu texto e a gente vê se ela se reconhece nele.
- **Com a proposta:** Semana 5: a Bia volta, e o seu texto aparece ao lado do caso novo. Quem julga é você, e dá para reescrever na hora. O jogo não dá nota. Na tela: Bia: Corrigi o valor, mas o total não mudou. A sua regra fala disso? · O que você escreveu “Se o gasto foi lançado com valor errado, a pessoa pode corrigir de R$ 45 para R$ 4,50.” · opções: Sim, cobre este caso / Não fala do total. Vou completar / Diz o contrário
- **Por quê:** É o momento em que você cria algo próprio. Hoje ele vale pontos e você pode relê-lo em casa, mas ninguém diz se serviu.
- **Tamanho:** Médio
- **Risco:** Alongar a história. Basta uma volta dessas por rota.
- **Origem:** Personas Nando e Marina, e GPT-6.3-Astra

### Onde a gente estava?
Quem fica dias sem jogar entende em segundos onde parou.

- **Onde:** Tela de carregar, em qualquer rota
- **Quem:** Kauã, seu colega no Corporativo, neste exemplo.
- **Hoje:** Cada partida salva mostra uma miniatura e a data. Algumas trazem a semana concluída, mas nenhuma diz o que estava acontecendo. Na tela: Carregar 22/12/2026, 21:14 20/12/2026, 08:02 17/12/2026, 23:40
- **Com a proposta:** Cada partida diz a semana, o assunto e o que ficou em aberto. Se passaram dias, um colega da rota retoma o assunto em uma fala, que dá para pular. Na tela: Kauã: Você voltou! A gente parou na dúvida do chamado reaberto. · Carregar Semana 3 · Histórias Falta decidir quando um chamado conta como reaberto Com Kauã · 22/12, 21:14
- **Por quê:** Uma semana do jogo leva de 12 a 23 minutos só de leitura (estimativa). Muita gente vai parar no meio.
- **Tamanho:** Pequeno para os nomes, médio para o recado
- **Risco:** Contar algo que a pessoa ainda não viu. Usa só dados daquela partida.
- **Origem:** Persona Caio

### Comece fazendo, não ouvindo
Na chegada à Startup, você mexe no aplicativo antes das apresentações.

- **Onde:** Startup, semana 1, primeira manhã
- **Quem:** Tainá, sua mentora, recebe você no casarão, a sede da empresa.
- **Hoje:** São 40 falas seguidas sem nenhuma escolha sua e, logo depois, mais 30. Na tela: Tainá: A gente é sete pessoas. Aqui todo mundo faz um pouco de tudo.
- **Com a proposta:** Em um minuto você já fez algo. Cada colega que se apresenta explica a sua parte daquele problema. Na tela: Tainá: Antes das apresentações: apaga um gasto aí e me diz o que achou estranho. · GranaGo Almoço R$ 20,00 Livros R$ 40,00 Total R$ 40,00 · opções: O total não mudou / O gasto sumiu sem perguntar
- **Por quê:** Quem chega precisa saber logo que é um jogo em que se decide.
- **Tamanho:** Médio
- **Risco:** Adiantar a oficina da semana 6. Aqui é só reparar, sem consertar.
- **Origem:** Persona Bia

### Testar os números de perto
Na tela de testes do Corporativo, você escolhe quantas horas o chamado ficou parado.

- **Onde:** Corporativo, oficina do Compasso (o sistema de chamados)
- **Quem:** A regra: chamado de troca de senha sem resposta de quem pediu fecha sozinho em 72 horas. “Bancada” é a tela em que você testa o sistema.
- **Hoje:** O caso vem fixo em 72 horas. Você confirma a regra, mas não testa onde ela começa a valer. Na tela: Chamado 48215 Sem resposta há 72 h Resultado fechado Executar regra
- **Com a proposta:** Você escolhe 71, 72 ou 73 horas, dá um palpite e só então vê o que acontece. Na tela: Chamado 48215 71 h 72 h 73 h Seu palpite continua aberto Resultado aberto, você acertou
- **Por quê:** Testar bem perto do limite é uma das técnicas mais úteis de teste, e hoje o jogo só a menciona.
- **Tamanho:** Pequeno a médio
- **Risco:** Encher uma tela que já tem muitos botões.
- **Origem:** Personas Denise, Talita e Ivo

### Todas as telas com a mesma cara
Preferências, carregar e bancadas passam a parecer parte do mesmo jogo.

- **Onde:** Telas de sistema
- **Quem:** Principalmente quem usa teclado ou letra maior.
- **Hoje:** As Preferências usam o visual padrão do motor. “Texto maior” não aumenta estes menus.
- **Com a proposta:** Papel e cores do notebook do jogo, letra maior em todos os menus e uma moldura verde na opção em que você está. As outras opções continuam, em páginas. Na tela: Preferências Tamanho do texto Normal · Maior Texto instantâneo Ligado · Desligado Transições Ligadas · Desligadas
- **Por quê:** Há 455 cores e 31 tamanhos de letra escritos direto nas telas. E a marca da opção selecionada quase não aparece.
- **Tamanho:** Grande no todo, médio por etapa
- **Risco:** Mexe em muitas telas. É para fazer uma por vez.
- **Origem:** Personas Lúcia, Talita e Ivo

### Toque na palavra difícil
Termos técnicos ganham uma explicação curta na própria fala.

- **Onde:** Saúde, semana 1, primeira reunião
- **Quem:** Lucas, um dos desenvolvedores.
- **Hoje:** Quem não conhece o termo segue sem entender ou procura no glossário depois. Na tela: Lucas: Falando nisso, alguém já trabalhou com deploy automatizado? Queria testar umas integrações CI/CD (...)
- **Com a proposta:** A palavra fica marcada. Um toque, ou uma tecla, mostra a explicação do próprio Lucas e guarda no notebook. Na tela: Lucas: Falando nisso, alguém já trabalhou com deploy automatizado? Queria testar umas integrações CI/CD (...) · CI/CD “É um robô que testa e publica o programa para mim.”
- **Por quê:** Quem joga pela primeira vez não se sente de fora na primeira reunião.
- **Tamanho:** Pequeno para poucas palavras, médio para as três rotas
- **Risco:** Poluir o texto. No máximo dois termos por fala, com opção de desligar.
- **Origem:** Persona Bia

### Por que terminou assim?
A tela final passa a citar os momentos da história que mais pesaram.

- **Onde:** Fim de qualquer rota
- **Quem:** Só você e a tela final, que dá uma letra de S+ a D.
- **Hoje:** A tela já mostra os pontos por área e três passos para melhorar. Só não lembra que momento da história levou àqueles pontos. Na tela: B, 62 de 100 pontos Entrega do projeto 18 / 30 Decisões 19 / 25 Amizades na equipe 11 / 15 Três passos para a próxima letra
- **Com a proposta:** Junto dos pontos, três momentos da sua partida e o que cada um causou. Só entra o que o jogo realmente calcula. Na tela: B, 62 de 100 pontos Semana 7: você entregou com um caso sem testar −12 na entrega Semana 3: revisou a regra com a Lorena conta como apoio Semana 5: ajudou o Davi a testar + amizade
- **Por quê:** Hoje a tela ensina a pontuar mais, mas não liga o resultado às escolhas que você lembra de ter feito.
- **Tamanho:** Médio
- **Risco:** Inventar causa. E o ganho é menor que o das outras, porque a tela atual já ajuda bastante.
- **Origem:** Persona Hugo

### Aonde eu vou agora?
O favor aceito diz o lugar, a pessoa e a partir de quando.

- **Onde:** Aba Favores do notebook
- **Quem:** Lia e Guto, que preparam o jantar da República.
- **Hoje:** Diz a etapa e o período, mas não onde nem com quem. É preciso procurar no mapa. Na tela: Jantar para sete, panelas para três Preparar e dividir a refeição pendente · semanas 3 a 4
- **Com a proposta:** Uma linha responde aonde ir, com quem falar e quando. Favores surpresa continuam sem dica. Na tela: Jantar para sete, panelas para três Preparar e dividir a refeição Cozinha da República, com Lia e Guto, nas semanas 3 e 4 Ver no mapa
- **Por quê:** Hoje é preciso abrir até três telas para descobrir isso.
- **Tamanho:** Pequeno
- **Risco:** Estragar surpresa. Os favores surpresa ficam de fora.
- **Origem:** Persona Ravi
