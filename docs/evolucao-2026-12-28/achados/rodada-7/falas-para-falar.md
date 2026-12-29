# Falas para falar, rodada 7

Proposta de texto. Nada foi mudado no jogo. As linhas são as dos arquivos de hoje, em `game/story/`. Nas tabelas, `%%` e `\%` aparecem como %.

|Cena|Falas de personagem|Mudam|Ficam iguais|
|---|---|---|---|
|`scene_6_entrevista_stakeholders.rpy`, doutoras|39|38|1|
|`st_05_entrevista.rpy`, Bia|49|34|15|
|`co_16b_incidente.rpy`, incidente|54|43|11|

A conta inclui falas de ramos que nunca aparecem na mesma partida e duas que não se gravam: o silêncio da Bia (st_05:164) e a mensagem escrita da Ingrid (co_16b:283).

## 1. O que faz uma fala soar escrita

### Doze sinais, com exemplo e conserto

|Sinal|Como está|Como a pessoa diria|
|---|---|---|
|**Forma de escrita em quem fala solto.** “Estava” e “para” inteiros.|Bia, `st_05_entrevista.rpy:82`: “eu estava no ônibus”|“eu tava no ônibus”|
|**Frases curtas cortadas por ponto.** A voz para em cada uma.|Edson, `co_05_entrevista.rpy:79`: “Liguei para a central de manhã. Disseram que estava com o grupo de rede. Liguei de tarde. Disseram que estava em análise.”|“Liguei pra central de manhã e me disseram que tava com o grupo de rede. Liguei de tarde, aí já tava em análise.”|
|**Substantivo no lugar da ação.**|Tainá, `st_05_entrevista.rpy:177`: “A vontade de não lançar tudo à mão é real”|“Digitar gasto por gasto cansa mesmo”|
|**“Nós” escondido no verbo.** Quase ninguém diz “precisamos” numa mesa de trabalho.|Emily, `scene_6_entrevista_stakeholders.rpy:86`: “Parece que precisamos atender bem os dois lados.”|“Pelo visto a gente vai ter que dar conta dos dois lados.”|
|**Pergunta de questionário.** Completa demais, sem mostrar o que a pessoa já sabe.|Kauã, `co_16b_incidente.rpy:77`: “Edson, confirma para eu anotar: você não ligou para a central esta madrugada?”|“você não ligou pra central essa madrugada, ligou?”|
|**Resposta que completa a pergunta.** Parece campo preenchido.|Vinícius, `st_05_entrevista.rpy:191`: “Retenção. É exatamente o que o fundo vai perguntar.”|“É, isso é a retenção. É bem o que o fundo vai perguntar.”|
|**Responder ao tema, e não à pessoa.**|Michelle, `scene_6_entrevista_stakeholders.rpy:102`: “Mas preciso dos relatórios para validar dados”|“Tá, mas eu continuo precisando dos relatórios”|
|**Nenhum apoio no começo.** Falta “olha”, “então”, “aí”, “né”.|Vinícius, `st_05_entrevista.rpy:186`: “Eu quero que os estudantes voltem.”|“E eu quero que os estudantes voltem, né?”|
|**Rótulo antes do conteúdo.** Título de relatório lido em voz alta.|Kauã, `co_16b_incidente.rpy:99`: “Recuperado: senha nova do Edson”|“Pronto, o Edson já tá de senha nova”|
|**Lista de nomes sem verbo.**|Emily, `scene_6_entrevista_stakeholders.rpy:132`: “dados reaproveitados, endereço pelo CEP, obrigatórios visíveis”|“aproveitar os dados que já existem, puxar o endereço pelo CEP, mostrar os campos obrigatórios”|
|**Frase que fecha com moral.**|Tainá, `st_05_entrevista.rpy:218`: “Viu? Duas vozes, um app.”|“Ufa, achei que aqueles dois iam brigar!”|
|**A mesma frase em pessoas diferentes.**|“Me tira o sono” é da Tainá (`st_01_chegada.rpy:126`), do Vinícius (`st_05_entrevista.rpy:194`), do Otávio (`st_17_testes_seguranca.rpy:91`) e do Jorge (`co_15_gestao.rpy:111`).|Fica com a Tainá, que diz primeiro. O Vinícius ganhou outra aqui; Otávio e Jorge ficam para a revisão das cenas deles.|

Três coisas que a fala tem e o texto quase não tinha:

- **Começar no meio.** “Já eu uso mais os relatórios”, da Michelle, só existe porque a Nathalia acabou de falar.
- **Repetir.** “Passei dois dias conferindo ficha de papel pra acertar os números. Dois dias.”
- **Mudar de rumo.** “Era 40! Eu tô assustado, gente.” A pessoa larga o número e diz o que sente.

### Quanto isso aparece

Contei por script **5.439 falas faladas de 48 personagens**, com 12.232 frases. Ficaram de fora narração, menus, telas, conversas do celular, minijogos, testes, tradução e 177 falas marcadas como mensagem ou enquete.

|Sinal|Falas|Parte do total|
|---|---|---|
|está, estou, estava|500|9,2%|
|tá, tô, tava|129|2,4%|
|para|826|15,2%|
|pra, pro|226|4,2%|
|três frases seguidas de até seis palavras, todas com ponto|241|4,4%|
|três frases ou mais sem vírgula nem dois-pontos|663|12,2%|
|dois ou mais substantivos em -ção, -mento, -dade e parecidos|184|3,4%|
|precisamos, temos, podemos, sabemos e parecidos|69|1,3%|
|a gente|475|8,7%|
|ponto e vírgula ou travessão|80|1,5%|
|algum apoio de conversa: né, olha, então, aí, ah, viu|805|14,8%|
|palavra repetida em seguida, como “girando, girando”|9|0,2%|

A frase do meio da lista tem 6 palavras. De cada 100 frases, 87 terminam em ponto final.

**Onde pesa mais.** Os substantivos abstratos estão nas cenas principais da Saúde (10,8% das falas, contra 3,7% no Corporativo). As frases cortadas estão nas intermissões (5,7%) e nos favores (5,4%); nas cenas principais da Saúde são 0,5%. Cada parte do jogo pede um conserto diferente.

|Pessoa|Falas|está × tá|para × pra|Com apoio de conversa|
|---|---|---|---|---|
|Bia|109|3 × 10|4 × 12|17%|
|Davi|249|10 × 28|21 × 28|22%|
|Vinícius|187|14 × 15|28 × 12|20%|
|Lorena|270|17 × 12|40 × 25|14%|
|Tainá|258|20 × 5|42 × 17|15%|
|Lucas|79|5 × 1|20 × 6|16%|
|Emily|204|15 × 5|40 × 14|9%|
|Kauã|266|30 × 15|43 × 17|17%|
|Edson|96|10 × 2|22 × 1|25%|
|Rosângela|139|13 × 0|28 × 7|10%|
|Nathalia|136|15 × 3|27 × 1|26%|
|Rafa|63|13 × 4|9 × 1|32%|
|Michelle|79|3 × 0|24 × 0|9%|
|Jorge|312|33 × 1|37 × 4|15%|
|Valéria|253|29 × 0|61 × 2|12%|
|Ingrid|255|32 × 2|49 × 4|9%|

Bia e Davi já falam. **Edson, Nathalia, Rafa e Lucas são os mais fora do lugar:** são soltos no jeito e escrevem “para” quase sempre.

### O que esses números não provam

- Uma fala com “está” não é ruim. O número mostra onde olhar.
- “Para” ainda inclui algum caso do verbo parar. “Então”, “aí” e “sabe” nem sempre são apoio de conversa.
- Frase curta pode ser susto ou graça. “Fecha a porta e deixa a luz acesa” é curta e está ótima.
- Falas de ramos diferentes somam, mesmo que ninguém ouça as duas na mesma partida.
- Mensagens sem a marca “(mensagem)” entraram como fala.
- O script não vê se a segunda pessoa responde à primeira. Pergunta de questionário, resposta perfeita e moral da história só apareceram na leitura.

### Para não trocar um tique por outro

O conserto não é pôr “né” em tudo. Nas três cenas, os sinais mudam assim (falas que têm cada um, antes → depois):

|Sinal|scene_6|st_05|co_16b|
|---|---|---|---|
|está, estou, estava|2 → 4|4 → 0|11 → 3|
|tá, tô, tava|0 → 3|2 → 8|0 → 9|
|para|12 → 0|5 → 0|10 → 2|
|pra, pro|1 → 15|2 → 8|2 → 11|
|três curtas seguidas|0 → 0|1 → 0|4 → 1|
|precisamos, temos, sabemos|5 → 0|1 → 0|0 → 0|
|a gente|1 → 12|9 → 9|7 → 9|
|né, olha, então, aí...|6 → 12|11 → 17|9 → 13|

Regras que usei:

- No máximo um apoio de conversa por frase. A maior parte das falas fica sem nenhum.
- “Aí” serve para contar um caso, não para abrir opinião.
- “Viu?” no fim da frase é da Nathalia. A repetição curta é da Michelle. “Menino” é do Jorge, uma ou duas vezes por cena.
- “Pronto” fecha uma tarefa, uma vez por pessoa em cada cena.
- Exclamação só com emoção.

### O que é da pessoa

|Quem|Como fala|O que não fazer|
|---|---|---|
|Jorge|Frase curta por escolha, seca e com graça. Diz “está” e “pra”.|Cortar todas as frases até virar provérbio.|
|Ingrid|Precisa, completa, um pouco mais lenta. Diz “se houver”.|Pôr “tá” e “né”. O humano dela está em admitir dúvida.|
|Valéria|Organiza a conversa e passa a vez. Diz “está” e “pra”.|Transformar cada fala em tópico.|
|Michelle|Direta, meio impaciente, vocabulário de médica.|Deixar a frase com cara de relatório. Ela também se cansa.|
|Nathalia|Rápida, emenda, brinca, pede desculpa rindo.|Falar igual à Michelle.|
|Davi e Lucas|Pensam enquanto falam. “Pô”, “tipo”, frase aberta.|Três gírias na mesma fala.|

Formal também se fala. “Se houver prazo na lei, conta daí” é formal e cabe na boca. “A gente controla quem usa as nossas credenciais” é simples e não responde ao Kauã.

## 2. As três cenas para gravar primeiro

“(baixinho)” e “(telefone)” são direção, não texto dito. “(risos)” também. **Evidência** marca fala que ajuda a responder uma pergunta do exercício: a informação e a dúvida dela foram mantidas.

### Entrevista com as doutoras, `act2_levantamento/scene_6_entrevista_stakeholders.rpy`

|Linha|Quem|Como está|Como fica|Direção|
|---|---|---|---|---|
|25|Emily|Doutoras, quero apresentar `[player_name]`, que acabou de entrar na nossa equipe de desenvolvimento. Hoje a ideia é ouvir vocês.|Doutoras, `[player_name]` acabou de entrar na nossa equipe de desenvolvimento. Hoje a gente veio mais pra ouvir vocês.|Para as duas. Apresenta com simpatia e já passa a palavra.|
|28|Michelle|Prazer, `[player_name]`. Espero que estejam prontos para ouvir, porque já passamos por muitos sistemas problemáticos...|Prazer! Olha, se preparem pra ouvir, porque a gente já passou por muito sistema problemático aqui...|Educada, meio cansada do assunto. Deixa o fim no ar.|
|29|Nathalia|Se servir café eu fico mais calma, viu? (risos) Mas falando sério, a rotina aqui é puxada. Precisamos de algo que ajude de verdade.|Se tiver café eu fico mais calma, viu? (risos) Mas, falando sério, a rotina aqui é puxada. A gente precisa de alguma coisa que ajude de verdade.|Brinca com a Michelle ainda na mesa e fica séria em “falando sério”.|
|40|Emily|(baixinho) Uma lista de funções ajuda, mas cada pedido chega sem o motivo. Sem saber o problema por trás, a gente pode construir a função errada.|(baixinho) Elas até vão dar a lista, mas a gente fica sem saber que problema tem por trás de cada pedido. Aí corre o risco de construir a função errada.|Só para quem joga, quase sussurro. Explica, não dá bronca.|
|47|Emily|(baixinho) Essa pergunta já traz a solução pronta. Elas podem escolher uma das opções sem contar o que realmente atrapalha.|(baixinho) Essa pergunta já leva a solução pronta. Elas escolhem uma das duas, e a gente continua sem saber o que atrapalha de verdade.|Só para quem joga, sem parar no ponto.|
|55|Nathalia|Tenho uma bem fresca. Semana passada, no meio do plantão, o sistema travou enquanto eu preenchia o histórico de saúde de um paciente.|Ih, semana passada mesmo! Eu tava no meio do plantão, preenchendo o histórico de saúde de um paciente, e o sistema travou.|Responde na hora, quase rindo de raiva. Corre até “e o sistema travou”.|
|58|Nathalia|Perdi tudo. Tive que refazer a entrevista com ele, com a sala de espera cheia. E nem dava para saber quais campos eram obrigatórios antes de salvar.|Perdi tudo. Aí tive que perguntar tudo de novo pra ele, coitado, com a sala de espera cheia. E o sistema nem mostra quais campos são obrigatórios, você só descobre na hora de salvar.|“Perdi tudo” baixo. Pena do paciente em “coitado”. Acelera na reclamação do fim.|
|61|Michelle|O meu caso é outro. Um dado de consumo saiu errado no relatório da diretoria, e ninguém conseguiu descobrir quem tinha mudado o registro, nem quando.|Comigo foi outra coisa. Saiu um dado de consumo errado no relatório da diretoria, e ninguém conseguiu me dizer quem tinha mexido no registro, nem quando.|Para a Emily. Controlada, ainda incomodada. Peso em “ninguém”.|
|62|Michelle|Passei dois dias conferindo fichas de papel para corrigir os números.|Passei dois dias conferindo ficha de papel pra acertar os números. Dois dias.|A repetição sai mais baixa que a primeira. Sem gritar.|
|69|Emily|Viu como um caso real rende? Já sabemos quem sofre, o que acontece e o que se perde.|Viu só como um caso rende? A gente já sabe com quem acontece, o que acontece e o que se perde.|Para quem joga, contente, de lado. Os três itens saem ligados.|
|71|Emily|Agora sim. Com um caso real, sabemos quem sofre, o que acontece e o que se perde.|Agora sim! Com um caso de verdade, a gente já sabe com quem acontece, o que acontece e o que se perde.|Alívio, sem lembrar o tropeço.|
|76|Nathalia|Começo cadastrando quem chega. Às vezes a pessoa já veio e eu digito tudo de novo. Nome, data de nascimento, tudo.|Eu começo cadastrando quem chega. Às vezes a pessoa já veio antes e eu tenho que digitar tudo de novo: nome, data de nascimento, tudo.|Conta a rotina no automático. Irrita-se em “tudo de novo”.|
|77|Nathalia|Depois registro evoluções, incluo exames, confiro pendências e acompanho as tentativas de parar de fumar.|Aí vou registrando a evolução, coloco os exames, vejo o que ficou pendente... E acompanho as tentativas de parar de fumar.|Vai lembrando enquanto fala. A última parte é a que importa para ela.|
|79|Michelle|Eu uso os relatórios clínicos nas reuniões com a diretoria e nas pesquisas. Preciso de filtros por estágio motivacional e por carga tabágica, e de exportar em PDF ou Excel. Hoje, exportar é um sofrimento.|Já eu uso mais os relatórios clínicos, nas reuniões com a diretoria e nas pesquisas. Preciso filtrar por estágio motivacional e por carga tabágica, e exportar em PDF ou Excel. Hoje, pra exportar, é um sofrimento.|Pega a vez da Nathalia. Objetiva até “Excel”; o cansaço vem no fim.|
|83|Michelle|`[NOME_DOUTORA_2]`, você acha mesmo que notificações são prioridade? Para mim, relatórios e painéis vêm primeiro, por causa dos indicadores e da prestação de contas.|Mas, `[NOME_DOUTORA_2]`, você acha mesmo que notificação é prioridade? Pra mim, relatório e painel vêm primeiro. Sem os indicadores, como é que eu presto contas?|Para a colega. Discordância de quem trabalha junto há anos.|
|84|Nathalia|Relatórios são importantes, doutora, mas sem avisos eu deixo passar coisa urgente no plantão! Preciso saber rápido de exames, retornos e situações de risco.|Relatório é importante, doutora, eu sei. Mas sem aviso eu deixo passar coisa urgente no plantão! Exame, retorno, situação de risco, isso eu preciso saber rápido.|Cede no começo e atropela no “mas”. A lista sai de uma vez.|
|86|Emily|Parece que precisamos atender bem os dois lados. O que você acha, `[player_name]`?|Pelo visto a gente vai ter que dar conta dos dois lados. O que você acha?|Meio sorriso para as duas, depois vira para quem joga.|
|94|Emily|Boa. Vou anotar os avisos que fazem falta no plantão e os relatórios que a doutora leva pra diretoria.|igual|Rápida, já anotando.|
|97|Michelle|Finalmente alguém me entende! Um sistema sem indicadores clínicos e relatórios personalizáveis perde o sentido, inclusive para prestação de contas e publicações científicas.|Finalmente alguém me entende! Sem indicador clínico e sem relatório que eu possa personalizar, o sistema perde o sentido pra mim. Eu tenho que prestar contas e publicar pesquisa.|Vitória brincalhona na primeira frase. Depois argumenta.|
|98|Nathalia|Só não me deixe de fora, hein? Preciso dos avisos de rotina!|Só não me deixa de fora, hein? Eu preciso dos avisos de rotina!|Por cima do fim da Michelle, brincando com um fundo de verdade.|
|101|Nathalia|Obrigada! Sem avisos a rotina não funciona — esqueço retornos e exames pendentes.|Obrigada! Sem aviso a rotina não anda. Eu esqueço retorno, esqueço exame pendente...|Grata e franca. Vai baixando no fim.|
|102|Michelle|Mas preciso dos relatórios para validar dados, principalmente nas pesquisas.|Tá, mas eu continuo precisando dos relatórios pra validar os dados. Principalmente nas pesquisas.|Não se dá por vencida. Sem mágoa.|
|108|Nathalia|No fim das contas, o que eu queria mesmo é um cadastro mais prático.|No fim das contas, o que eu queria mesmo era um cadastro mais prático, sabe?|Como se fosse óbvio. **Evidência:** “prático” precisa continuar vago.|
|115|Emily|(baixinho) Cada pessoa da equipe vai entender "prático" de um jeito, e a doutora de outro. Melhor descobrir agora o que ela espera.|(baixinho) Se a gente anota só "prático", cada um da equipe entende de um jeito, e a doutora, de outro. Melhor descobrir agora o que ela espera.|Só para quem joga. Destaca “prático” como palavra dos outros.|
|119|Emily|(baixinho) Isso já é uma solução, e pode cortar campos que o atendimento exige. E "moderno" é tão vago quanto "prático".|(baixinho) Assim a gente já tá dando a solução, e pode cortar campo que o atendimento exige. E "moderno" é tão vago quanto "prático".|Só para quem joga. Leve, sem ironia.|
|129|Nathalia|Digitar de novo o que o sistema já tem das visitas anteriores. O endereço podia completar pelo CEP. E quero ver os campos obrigatórios marcados antes de clicar em salvar, não depois.|Eu queria parar de digitar de novo o que o sistema já tem das outras visitas. O endereço podia vir pelo CEP. E os campos obrigatórios eu quero ver marcados antes de clicar em salvar, não depois!|Vai se animando. “Não depois” lembra o plantão perdido. **Evidência** da resposta.|
|130|Michelle|E o sistema avisar quando o CPF já estiver cadastrado. Hoje temos paciente duplicado, com o histórico dividido em duas fichas.|E o sistema tinha que avisar quando o CPF já está cadastrado. Hoje tem paciente duplicado, com o histórico dividido em duas fichas.|Emenda na colega. Firme.|
|132|Emily|Agora "prático" virou coisas que dá para conferir: dados reaproveitados, endereço pelo CEP, obrigatórios visíveis e aviso de CPF duplicado.|Pronto, agora "prático" virou coisa que dá pra conferir: aproveitar os dados que já existem, puxar o endereço pelo CEP, mostrar os campos obrigatórios e avisar do CPF duplicado.|Lê o que anotou, olhando para as duas e pedindo confirmação.|
|140|Michelle|É difícil manter tudo atualizado. O sistema podia sugerir o preenchimento com base nas consultas passadas e aceitar exames digitalizados. A parte de comorbidades psiquiátricas e das escalas HAD e AUDIT ainda é muito manual.|É difícil manter tudo em dia. O sistema podia sugerir o preenchimento com base nas consultas passadas, e aceitar exame digitalizado. E a parte das comorbidades psiquiátricas, das escalas HAD e AUDIT, ainda é quase toda na mão.|Pensa alto no começo. Suspira antes de “ainda é quase toda na mão”.|
|141|Nathalia|Muita coisa ainda é anotada no papel e depois preciso digitar. Seria ótimo anexar arquivos e ver a data da última atualização do histórico.|É, muita coisa a gente ainda anota no papel, e depois eu tenho que digitar. Ia ser ótimo poder anexar arquivo e ver a data da última atualização do histórico.|Concorda com a Michelle e completa.|
|143|Nathalia|Preciso de alertas para pacientes em risco por uso de álcool ou outras drogas, com campos para frequência, quantidade e tentativas de parar.|Tem, sim. Eu preciso de um alerta quando o paciente está em risco por álcool ou outras drogas. E de campo pra anotar a frequência, a quantidade e as tentativas de parar.|Séria, mais devagar. É cuidado, não bronca.|
|144|Michelle|Seria útil um gráfico da evolução do consumo, para ver quem está conseguindo reduzir ou parou de fumar.|E pra mim seria útil um gráfico da evolução do consumo, pra ver quem está conseguindo reduzir e quem já parou de fumar.|Mais leve. Gosta de imaginar quem parou.|
|149|Nathalia|A escala HAD é essencial para o acompanhamento. Se puder ser aplicada e calculada direto no sistema, economiza muito tempo!|A escala HAD é essencial no acompanhamento. Se desse pra aplicar e já calcular direto no sistema, ia economizar um tempão!|Animada, acelera em “ia economizar”.|
|150|Michelle|O cálculo automático da carga tabágica também é prioridade. E queria integração com o Adeus Cigarro, um app que muitos pacientes já usam, para puxar os dados de recaídas e consumo.|O cálculo da carga tabágica também é prioridade, tinha que ser automático. Outra coisa: muito paciente já usa um app, o Adeus Cigarro. Eu queria uma integração, pra puxar os dados de recaída e de consumo.|Lembra do aplicativo no meio. Pede como quem já pensou nisso há tempos.|
|151|Nathalia|E backup frequente, porque ninguém merece perder tudo no meio do plantão de novo!|E backup frequente, pelo amor de Deus! Perder tudo no meio do plantão de novo, ninguém merece.|Corta a lista da colega. Ri do próprio azar.|
|152|Michelle|No acompanhamento, um painel mostrando a evolução dos principais indicadores de cada paciente facilitaria muito.|E, no acompanhamento, um painel com a evolução dos principais indicadores de cada paciente. Isso ia facilitar muito.|Fecha o pedido com calma.|
|155|Emily|Muito bom, `[player_name]`. Saímos daqui com casos reais, não só com uma lista de desejos. Agora é organizar tudo para a próxima etapa.|Muito bom! A gente podia ter saído daqui só com uma lista de pedidos, e saiu com casos de verdade. Agora é organizar isso tudo pra próxima etapa.|Para quem joga, juntando os papéis. Contente.|
|164|Michelle|Se surgir qualquer dúvida, pode me chamar pelo app, viu? Prefiro resolver as coisas direto com quem está na linha de frente do sistema.|Qualquer dúvida, me chama pelo app. Prefiro resolver direto com quem está fazendo o sistema.|De pé, com pressa e simpática.|
|166|Nathalia|Exatamente! Pode contar comigo também, `[player_name]`. Ah, e se der, deixa a tela inicial verdinha? Combina com saúde. (risos)|Pode contar comigo também, viu? Ah, e se der, deixa a tela inicial verdinha? Combina com saúde. (risos)|Pedido de quem já está indo embora. O riso vem depois da fala.|

**Ramos conferidos**

- **55 a 62** respondem a quem pediu a última vez e a quem perguntou primeiro outra coisa. “Semana passada mesmo” cabe nos dois.
- **58 e 61 são evidência:** o rascunho perdido, os campos obrigatórios avisados tarde e a falta de registro de quem mexeu. As três informações continuam na fala, sem nome técnico.
- **129 estava quebrada em um ramo.** Se a pergunta é “o que ela precisa conseguir fazer e hoje não consegue”, a resposta “Digitar de novo o que o sistema já tem” diz o contrário. “Eu queria parar de digitar de novo” serve às duas perguntas.
- **97 e 98, 101 e 102** só aparecem juntas em cada escolha. As duas doutoras discutem, mas uma escuta a outra.

**Respostas do jogador que soam a relatório**

- 95, “Concordo com a `[NOME_DOUTORA_1]`, relatórios bem feitos são essenciais.” → “Acho que a `[NOME_DOUTORA_1]` tem razão, os relatórios não podem faltar.”
- 99, “Concordo com a `[NOME_DOUTORA_2]`, notificações são urgentes para o dia a dia.” → “Acho que a `[NOME_DOUTORA_2]` tem razão, os avisos fazem falta todo dia.”

### Entrevista com a Bia, `rota_startup/st_05_entrevista.rpy`

|Linha|Quem|Como está|Como fica|Direção|
|---|---|---|---|---|
|16|Tainá|Lembra: a gente pergunta mais e fala menos. Se der silêncio, deixa o silêncio trabalhar.|Lembra: a gente pergunta mais e fala menos. Se ela parar pra pensar, segura a ansiedade e espera.|Baixo, antes de a porta abrir. Texto da rodada 6; só “para” virou “pra”.|
|24|Bia|Oi, gente. Desculpa a correria, saí agora da aula de Cálculo. Tenho até umas três e meia.|igual|Chega sem fôlego. Tudo numa respirada.|
|26|Tainá|Imagina, `[NOME_ST_ESTUDANTE]`! Obrigada por vir. `[player_name]` chegou na equipe semana passada e vai conduzir a conversa comigo.|Imagina, `[NOME_ST_ESTUDANTE]`! Obrigada por vir. `[player_name]` chegou na equipe semana passada e hoje vai puxar a conversa junto comigo.|Acolhe a Bia e vira para quem joga.|
|27|Bia|Prazer. Já aviso: eu sou chata com esse app. Uso todo dia.|Prazer! Já vou avisando que eu sou chata com esse app, porque eu uso todo dia.|Sorri. Meio desafio, meio carinho.|
|29|Tainá|Melhor ainda. É de gente assim que a gente precisa.|Melhor ainda! Era você que a gente queria ouvir.|Rápida e sincera.|
|42|Vinícius|Fechado, falamos quinta! ... Pronto, desculpa. Fundo de investimento não dorme.|igual|“Falamos quinta” é para o telefone, alto. Depois vira para a mesa, em tom normal.|
|44|Vinícius|Olha, vou direto: precisamos de um jeito fácil de controlar os gastos. E que impressione no demo day!|Olha, vou direto: a gente precisa de um jeito fácil de controlar os gastos. E tem que impressionar no demo day!|Fala para a sala. Cresce em “impressionar”. **Evidência:** “fácil” fica vago.|
|57|Bia|Posso. Foi semana passada, inclusive.|igual|Topa na hora.|
|61|Bia|Hum... modo escuro, acho?|igual|Procura a resposta que a pessoa quer ouvir. Incerta.|
|63|Tainá|(baixinho) Essa pergunta oferece duas soluções prontas. A `[NOME_ST_ESTUDANTE]` escolhe uma e a gente não descobre o que dói.|(baixinho) Assim você já dá as duas respostas prontas. A `[NOME_ST_ESTUDANTE]` escolhe uma e a gente não descobre o que tá incomodando de verdade.|Só para quem joga. Cúmplice.|
|67|Bia|Ah, isso eu conto. Foi semana passada.|igual|Alívio: agora ela tem o que dizer.|
|71|Bia|Acho que sim, né?|igual|Educada, sem vontade. **Evidência** do “sim” por educação.|
|73|Tainá|(baixinho) Ela pode dizer sim por educação. Menos botões é uma hipótese nossa, não um relato dela.|(baixinho) Ela pode ter dito sim só por educação. Menos botão é hipótese nossa, ela não reclamou disso.|Só para quem joga.|
|77|Bia|Tá. Então deixa eu contar o que aconteceu semana passada.|igual|Ajeita-se na cadeira para contar.|
|82|Bia|Tipo assim: eu estava no ônibus, voltando do campus. Lancei o almoço, R$ 20, que foi o prato feito do restaurante perto do bloco.|Eu tava no ônibus, voltando do campus, e fui lançar o almoço. R$ 20, do prato feito lá perto do bloco.|Conversa solta. O valor sai de memória, sem peso.|
|83|Bia|A internet caiu. Ficou aquela rodinha girando. Eu toquei em Salvar de novo.|Aí a internet caiu, ficou aquela rodinha girando, girando, e eu toquei em Salvar de novo.|Uma frase só. O segundo “girando” é mais lento. **Evidência** do toque repetido.|
|84|Bia|Quando o sinal voltou, o almoço estava lá duas vezes. O total ficou R$ 20 acima.|Quando o sinal voltou, o almoço tava lá duas vezes. E o total, com R$ 20 a mais.|Indignação crescendo. **Evidência** do total errado.|
|88|Bia|Égua, eu achei que tinha perdido dinheiro. Fui procurar como apagar e não achei. Desinstalei e fiquei três dias sem usar.|Égua, eu achei que tinha perdido dinheiro! Fui procurar onde apagava e não achei. Aí desinstalei e fiquei três dias sem usar.|Susto no “Égua”, ri de si no meio, dá de ombros no fim.|
|92|Tainá|(baixinho) Agora a gente sabe quem, o quê e qual consequência.|(baixinho) Viu? Ela almoçou uma vez, o app contou duas, e ela passou três dias sem usar.|Só para quem joga. Conta nos dedos, sem voz de aula.|
|98|Bia|Se fosse fácil, isso não acontecia.|Se fosse fácil, isso não acontecia, né?|Desabafo curto. **Evidência:** “fácil” fica sem explicação.|
|105|Bia|Naquela hora? Apagar o almoço repetido, sem medo de apagar o certo. E ver o total voltar ao normal.|igual|Pensa em “Naquela hora?” e responde com certeza.|
|107|Tainá|Isso já dá para escrever e para testar. "Fácil" sozinho, não.|Boa, isso já dá pra escrever e pra testar. Só "fácil" não dava.|Animada, já escrevendo.|
|112|Tainá|(baixinho) `[NOME_ST_MOBILE]` vai entender uma coisa, `[NOME_ST_QUALIDADE]` outra e a `[NOME_ST_ESTUDANTE]` uma terceira. Ninguém consegue testar "fácil".|(baixinho) O `[NOME_ST_MOBILE]` vai entender uma coisa, a `[NOME_ST_QUALIDADE]`, outra, e a `[NOME_ST_ESTUDANTE]` tá pensando numa terceira. Como é que a gente testa "fácil"?|Só para quem joga. Pergunta de verdade no fim.|
|116|Bia|Eu preciso conseguir apagar o gasto que lancei errado. Com uma pergunta antes, para não apagar o certo sem querer. E o total tem que mudar na hora.|Eu preciso conseguir apagar o gasto que eu lancei errado. Mas com uma pergunta antes, pra eu não apagar o certo sem querer. E o total tem que mudar na hora.|Monta a regra enquanto fala. “Na hora” é exigência.|
|118|Tainá|Boa. Essa regra resolve uma parte. Se o botão vai ser fácil de achar, a gente só confirma vendo gente de verdade usando.|Boa. Essa regra já resolve uma parte. Agora, se o botão vai ser fácil de achar, só vendo gente de verdade usando.|Para a mesa. Contente, com ressalva.|
|123|Tainá|(baixinho) Tá, e o que a Bia tem que conseguir fazer no aplicativo pra gente dizer que ficou fácil?|igual|Só para quem joga. Curiosa, sem deboche.|
|127|Bia|igual à linha 116|o mesmo texto da linha 116|a mesma da linha 116|
|129|Tainá|igual à linha 118|o mesmo texto da linha 118|a mesma da linha 118|
|135|Bia|É isso. Simples assim.|É isso! Se tivesse isso aí, eu nem tinha desinstalado.|Surpresa boa.|
|141|Vinícius|Concordo que tem que funcionar. Mas, pra mim, fácil de verdade é nem precisar lançar nada!|igual|Entra com o corpo todo. Vendedor simpático.|
|143|Vinícius|A gente importa os gastos direto do banco, via Open Finance. E coloca medalhas para engajar. Investidor ama engajamento.|A gente puxa os gastos direto do banco, pelo Open Finance, e põe umas medalhas pra engajar. Investidor ama engajamento!|Acelera, encantado com a própria ideia.|
|146|Bia|Com todo respeito, eu não dou acesso ao meu banco para um app que erra o total.|Olha, com todo o respeito, eu não vou dar acesso ao meu banco pra um app que erra o total.|Educada e firme. Olha para ele.|
|147|Bia|E medalha não paga almoço.|igual|Seca, logo em seguida.|
|148|Vinícius|Mas pensa na praticidade...|Mas pensa na praticidade, você não ia precisar digitar mais nada...|Perde força no fim.|
|164|Bia|...|igual|Silêncio. Não se grava.|
|166|Tainá|Espera. Se a gente não ouvir a `[NOME_ST_ESTUDANTE]`, quem mais vai largar o app pelo mesmo motivo? E a retenção, `[NOME_ST_CEO]`?|Espera aí. Se a gente não ouvir a `[NOME_ST_ESTUDANTE]`, quantos mais vão largar o app pelo mesmo motivo? E como é que fica a retenção, `[NOME_ST_CEO]`?|Freia a conversa. A segunda pergunta é para ele.|
|175|Vinícius|Descartar? Assim, sem conversar?|igual|Pego de surpresa, um pouco magoado.|
|177|Tainá|A vontade de não lançar tudo à mão é real, e o `[NOME_ST_CEO]` vai trazer o pedido de volta mais forte. Descartar não resolve.|Calma. Digitar gasto por gasto cansa mesmo, nisso o `[NOME_ST_CEO]` tem razão. Se a gente só descartar, ele vai voltar com esse pedido, e mais forte.|Defende o Vinícius na frente dele, com uma provocação no fim.|
|185|Bia|Eu quero abrir o app e confiar no número. Saber quanto sobra até a bolsa cair.|igual|Simples, sem pressa. A frase volta no palco, na semana 8.|
|186|Vinícius|Eu quero que os estudantes voltem. Que usem no segundo mês, no terceiro...|E eu quero que os estudantes voltem, né? Que usem no segundo mês, no terceiro...|Larga o tom de palco. O fim fica no ar.|
|189|Tainá|Então os dois querem a mesma coisa: estudante que confia no total e volta a usar.|Ué, então vocês dois querem a mesma coisa: estudante que confia no total e volta a usar.|Faz de conta que descobriu agora. Olha de um para o outro.|
|191|Vinícius|Retenção. É exatamente o que o fundo vai perguntar.|É, isso é a retenção. É bem o que o fundo vai perguntar.|Cai a ficha. Mais baixo.|
|194|Vinícius|Vou abrir o jogo: a retenção de 30 dias está em 22%. Era 40. É isso que me tira o sono.|Vou abrir o jogo: a retenção de 30 dias tá em 22%. Era 40! Eu tô assustado, gente.|Confissão. Rápido nos números, devagar na última frase.|
|195|Bia|Égua. Então não sou só eu.|Ah, então não fui só eu que larguei.|Alívio e pena dele ao mesmo tempo.|
|200|Tainá|Ninguém perdeu nada aqui. Um pedido virou prioridade e o outro virou pergunta que a gente vai responder com calma.|Pronto, ninguém saiu perdendo. O total a gente resolve primeiro, e o banco a gente investiga com calma.|Prática. Fecha o acordo.|
|204|Bia|Preciso ir, que a monitoria começa às quatro. Mas olha, foi a primeira vez que alguém do app me perguntou o que aconteceu, e não o que eu queria.|Gente, eu preciso ir, que a monitoria começa às quatro. Mas olha, gostei. Nunca ninguém do app tinha me perguntado o que aconteceu, só o que eu queria.|Levanta falando. A última frase é para quem joga.|
|205|Bia|Anota meu número. Se precisar conferir alguma coisa, me chama.|igual|Já na saída.|
|208|Vinícius|O meu também, `[player_name]`! Se eu estiver pedindo coisa demais, me diz o que vai atrasar. Eu escuto.|O meu também! E se eu estiver pedindo coisa demais, me diz o que vai atrasar. Eu escuto.|Promete olhando nos olhos. “Eu escuto” volta na st_13.|
|218|Tainá|Viu? Duas vozes, um app. Bora passar isso a limpo enquanto está fresco.|Ufa, achei que aqueles dois iam brigar! Bora passar isso a limpo enquanto tá fresco.|Solta o ar depois que a porta fecha.|

**Ramos conferidos**

- **82 a 88 são evidência.** Ficam o ônibus, os R$ 20, o segundo toque, o almoço em dobro, o total errado, a busca por onde apagar e os três dias sem usar. Bia não diz que o aplicativo devia “ter um botão”: isso continua para quem joga descobrir.
- **82 usa “lá perto do bloco”.** Ela conta sentada no coworking, então “ali” estaria errado.
- **92** troca o resumo de aula pelo caso contado de novo. Ninguém cobrou a Bia: o aplicativo contou duas vezes.
- **191 e 194** continuam duas falas. A câmera se move entre elas, e a confissão pede esse tempo.
- **195** perdeu o “Égua”. O da linha 88 vale mais sozinho.
- **116 e 118** se repetem em 127 e 129. Uma gravação serve às duas.
- **123** escreve “Bia” em vez de `[NOME_ST_ESTUDANTE]`. A fala está boa; só o nome deve ser corrigido na implementação.

**Resposta do jogador que soa a formulário**

- 115 e 126, “O que precisa acontecer para o problema que você contou não se repetir?” → “O que precisava acontecer pra isso que você contou não se repetir?”

A linha 133 é a regra escrita no caderno e lida em voz alta. Pode continuar com cara de texto.

### Incidente, `rota_corporativo/co_16b_incidente.rpy`

|Linha|Quem|Como está|Como fica|Direção|
|---|---|---|---|---|
|47|Kauã|Chegou cedo. Que bom. Olha isso e me diz que eu estou lendo errado.|Que bom que você chegou cedo. Olha isso aqui e me diz que eu tô lendo errado.|Tenso, sem tirar o olho da tela.|
|49|Kauã|O Edson está em campo desde ontem. Esse homem não baixa nem a foto da festa junina.|O Edson tá em campo desde ontem. E esse homem não baixa nem a foto da festa junina!|A graça sai de nervoso.|
|55|Kauã|Meu dedo está no botão de desligar o servidor. Fala alguma coisa antes que eu aperte.|Eu tô com o dedo no botão de desligar o servidor. Fala alguma coisa antes que eu aperte.|Para o Jorge, no viva-voz. Segura a respiração.|
|56|Jorge|(telefone) Tira o dedo, menino. O registro de hoje ainda não foi copiado. Se você desligar o servidor de acesso agora, a central para e a gente perde o rastro.|(telefone) Tira o dedo daí, menino. Ninguém copiou o registro de hoje ainda. Se você desligar o servidor de acesso agora, a central para e a gente perde o rastro.|Calmo de propósito. Primeiro a ordem, depois o motivo. **Evidência** da ordem certa.|
|57|Kauã|Então eu fico olhando ele levar tudo?|E eu fico aqui olhando ele levar tudo?|Quase grita. É raiva de não poder fazer nada.|
|58|Jorge|(telefone) Não. Fecha a porta e deixa a luz acesa.|igual|Pausa curta antes. Devagar, sem solenidade.|
|72|Kauã|O Edson desceu da escada e está ligando de volta. É o número do cadastro. Eu conferi.|É o Edson. Ele desceu da escada e tá ligando de volta. O número é o do cadastro, eu conferi.|Mais solto. “Eu conferi” é firme. **Evidência** da regra da tarde.|
|74|Kauã|Agora o dono da conta. Eu ligo para o número do cadastro dele, não para o que está no chamado.|Agora falta o dono da conta. Eu vou ligar pro número do cadastro dele, não pro que tá no chamado.|Já discando. Mesma **evidência** da linha 72.|
|76|Edson|(telefone) Fala! Disseram que eu estou roubando a empresa. Eu estou numa subestação, com um sanduíche na mão.|(telefone) Fala! Como assim, eu tô roubando a empresa? Eu tô numa subestação, com um sanduíche na mão!|Alto por causa do vento. Mais espanto que raiva.|
|77|Kauã|Edson, confirma para eu anotar: você não ligou para a central esta madrugada?|Edson, só confirma pra eu anotar: você não ligou pra central essa madrugada, ligou?|Já sabe a resposta. Precisa ouvir.|
|78|Edson|(telefone) De madrugada eu estava trocando um disjuntor. Pedi café, e nem isso veio.|(telefone) Eu? De madrugada eu tava trocando um disjuntor. A única coisa que eu pedi foi café, e nem isso veio.|Ainda brinca. É a última graça dele na ligação.|
|80|Kauã|Alguém ligou dizendo que era você. Saiu com a senha em dois minutos e levou a agenda da empresa.|Então alguém ligou dizendo que era você. Saiu com a senha em dois minutos e levou a agenda da empresa.|Conta sem enfeitar, um pouco mais devagar.|
|82|Edson|(telefone) A agenda tem o telefone da minha equipe inteira. O que eu digo para eles?|(telefone) Mas na agenda tem o telefone da minha equipe inteira. O que é que eu digo pra eles?|A brincadeira acaba aqui. Voz mais baixa.|
|83|Kauã|Me dá uma hora. Quando você souber, vai ser por mim, e não pelo corredor.|Me dá uma hora. Quem vai te contar sou eu, você não vai ficar sabendo pelo corredor.|Compromisso. Sem herói.|
|99|Kauã|Recuperado: senha nova do Edson, com ele do outro lado da linha. E o alerta agora toca no celular do plantão, não numa caixa vazia.|Pronto, o Edson já tá de senha nova, trocada com ele do outro lado da linha. E o alerta agora toca no celular do plantão, não mais numa caixa de e-mail que ninguém abre.|Cansado e aliviado.|
|102|Jorge|O servidor caiu, voltou e já esqueceu. A Tia Neide nem piscou. Mulher forte.|igual|Seco. Ele se diverte com a Tia Neide.|
|104|Jorge|A central não parou um minuto.|igual|Orgulho discreto.|
|106|Jorge|O começo do registro a gente perdeu. O que sobrou está guardado, e na próxima a cópia vem primeiro.|O começo do registro a gente perdeu, paciência. O que sobrou está guardado, e na próxima a cópia vem primeiro.|Sem culpar ninguém. O recado está em “na próxima”.|
|108|Jorge|E o registro está guardado, inteiro.|E o registro está guardado, inteirinho.|Satisfeito.|
|112|Kauã|De manhã a gente desligou tudo, e eu me senti ótimo por uns dez segundos.|igual|Ri de si.|
|114|Jorge|Depois arrumou, menino. Agora você sabe a ordem certa.|igual|Carinho de quem já fez igual.|
|116|Kauã|De manhã eu ia ser rápido. Ia desligar tudo e me sentir ótimo.|De manhã eu queria ser rápido. Eu ia desligar tudo e me sentir ótimo.|Ri de si, com vergonha.|
|118|Jorge|Você foi rápido, menino. Só que na ordem certa.|E foi rápido, menino. Só que sem desligar nada.|Elogio seco, com meio sorriso.|
|122|Kauã|O Edson mandou uma foto. É o sanduíche. Legenda: "este sou eu mesmo".|Ó, o Edson mandou uma foto. É o sanduíche, com a legenda: "esse sou eu mesmo".|Segura o riso até a legenda.|
|138|Kauã|São sete e quinze e somos dois. Primeiro a luz: você copia o registro da noite, antes que ele se apague sozinho.|São sete e quinze e só tem a gente aqui. Primeiro a luz: você copia o registro da noite, antes que ele se apague sozinho.|Divide a tarefa depressa, sem atropelar.|
|140|Kauã|Agora a porta. Troquei a senha... e a lista continua descendo. Como assim?|igual|Confiante até as reticências; depois, susto.|
|143|Kauã|Ah. Quem já entrou não precisa da senha de novo. Tem que encerrar a sessão também.|igual|A ideia chega no “Ah”.|
|146|Kauã|Parou. Porta fechada, luz acesa. Entendi o que ele quis dizer.|Parou! Porta fechada, luz acesa... Agora eu entendi o que ele quis dizer.|Solta o ar. Repete a frase do Jorge para si.|
|167|Rosângela|O chamado foi resolvido em dois minutos. A descrição tem três espaços. Ontem eu elogiei esse tempo na reunião.|O chamado foi resolvido em dois minutos, e na descrição só tem três espaços. E eu ontem, na reunião, elogiando justo esse tempo.|Lê o papel e se incrimina. Sem drama.|
|170|Jorge|Então ninguém sabe como a central conferiu quem era. Nem a gente, nem quem atendeu vai lembrar direito.|Então ninguém sabe como foi que a central conferiu quem era. A gente não sabe, e quem atendeu não vai lembrar direito.|Pensativo. Não acusa.|
|172|Kauã|O alerta tocou às 4h20. Foi para uma caixa de e-mail que ninguém abre de madrugada. E já procurei: teve outra senha trocada por telefone esta noite. Bloqueei também.|O alerta tocou às 4h20, só que foi pra uma caixa de e-mail que ninguém abre de madrugada. E eu já procurei: teve outra senha trocada por telefone essa noite. Bloqueei também.|Relato rápido. “Bloqueei também” mais calmo.|
|173|Kauã|Quem atendeu a ligação de quem fingiu ser o Edson?|E a ligação do Edson falso, quem foi que atendeu?|Pergunta seca. Depois vem a pausa aprovada (H03).|
|176|Rosângela|Quem atendeu fez o que eu cobro: rápido. Então a pergunta é para mim.|Quem atendeu fez o que eu cobro, que é ser rápido. Então essa pergunta é pra mim.|Quebra o silêncio. Baixo, olhando para ele.|
|179|Kauã|Justo. E o provedor da nuvem, não viu milhares de nomes saindo?|É, justo. E o provedor da nuvem? Não viu milhares de nomes saindo?|Aceita e procura outro culpado.|
|182|Ingrid|O provedor cuida da infraestrutura. A gente controla quem usa as nossas credenciais.|O provedor cuida da infraestrutura. Controlar quem usa as nossas credenciais é com a gente.|Corrige sem levantar a voz. “É com a gente” encerra o assunto.|
|200|Valéria|A conta está fechada, mas a agenda saiu. O que eu digo, e para quem?|Então a conta está fechada, mas a agenda saiu. O que é que eu digo, e pra quem?|Organiza e passa a decisão. Calma.|
|216|Kauã|Ele ficou dez minutos conversando. Se alguém tivesse avisado, desligava no "bom dia".|Ele ficou dez minutos conversando! Se a gente tivesse avisado, ele desligava no "bom dia".|Inconformado com a própria equipe.|
|226|Kauã|Ele virou assunto sem ter feito nada. E a diretoria soube pelo grupo, junto com todo mundo.|Ele virou assunto sem ter feito nada, coitado. E a diretoria ficou sabendo pelo grupo, junto com todo mundo.|Pena do Edson; depois, o tamanho do problema.|
|230|Ingrid|Dá para arrumar. Quem precisa decidir alguma coisa com essa notícia? E o que essa pessoa tem que fazer depois de ler?|igual|Prática. Pergunta para a pessoa pensar. **Evidência** da resposta.|
|238|Valéria|Quatro linhas. O que aconteceu e o que já fizemos. O que falta saber. O que cada um faz agora. A hora da próxima notícia.|Então são quatro linhas: o que aconteceu e o que já fizemos, o que falta saber, o que cada um faz agora e a hora da próxima notícia.|Escreve enquanto fala. Lista ligada, sem parar.|
|242|Ingrid|Anotei: a equipe soube às sete e dez. Se houver prazo na lei, ele conta daí. Se é preciso avisar a autoridade e as pessoas, quem decide é a encarregada, com o jurídico.|Anotei: a equipe soube às sete e dez. Se houver prazo na lei, conta daí. E se for preciso avisar a autoridade e as pessoas, quem decide é a encarregada, junto com o jurídico.|Lê a própria nota. Precisa, sem pressa.|
|246|Kauã|Prometi ligar pro Edson e já passou da hora. Vou pedir desculpa. Se ligarem pra equipe dele de novo, é pra desligar e confirmar pelo contato que já têm.|Prometi ligar pro Edson e já passou da hora. Vou pedir desculpa. E se alguém ligar pra equipe dele, é pra desligar e confirmar pelo contato que já têm.|Culpa no começo; depois, instrução clara.|
|248|Kauã|E eu ligo pro Edson, como prometi. Se ligarem pra equipe dele de novo, é pra desligar e confirmar pelo contato que já têm.|E eu ligo pro Edson, como prometi. Se alguém ligar pra equipe dele, é pra desligar e confirmar pelo contato que já têm.|Já pegando o telefone.|
|265|Rosângela|Já conversei com quem estava aqui. Ninguém sai por causa disso. A meta era minha, e a regra não existia.|Já falei com quem tava aqui, e ninguém vai ser mandado embora por causa disso. A meta era minha, e regra pra isso nem existia.|Protege a equipe com firmeza. Baixa a voz em “a meta era minha”.|
|268|Kauã|A gente desligou a central inteira hoje cedo. Então não vim dar bronca em ninguém.|A gente desligou a central inteira hoje cedo, então eu não vim dar bronca em ninguém.|Sem graça. Coça a nuca.|
|270|Kauã|Eu quase desliguei a central inteira hoje cedo. Então não vim dar bronca em ninguém.|Eu quase desliguei a central inteira hoje cedo, então eu não vim dar bronca em ninguém.|Confessa. “Quase” tem peso.|
|273|Rosângela|Quero uma regra que funcione às três da manhã, com gente cansada.|igual|Pedido direto, de quem conhece o turno.|
|283|Ingrid|(mensagem) Esses dados estão em muitos cadastros por aí. Saber a resposta não prova que é a pessoa.|igual|Mensagem escrita. Não se grava.|
|288|Rosângela|Treinamento ajuda, e eu vou fazer. Mas na semana que vem a meta é a mesma e a fila também.|igual|Concorda antes de discordar.|
|289|Kauã|Sem mudar a regra, a pressa ganha de novo. Eu sei bem como é.|Se a regra não muda, a pressa ganha de novo. Eu sei bem como é.|Fala dele mesmo.|
|295|Rosângela|Essa funciona com sono. Dá para seguir sem ter que adivinhar.|Essa funciona até com sono. Dá pra seguir sem ter que adivinhar nada.|Alívio. Primeiro quase sorriso dela na cena.|
|300|Kauã|Hoje de manhã eu falei com o Edson de verdade. Como eu tinha certeza de que era ele?|Hoje de manhã eu falei com o Edson de verdade. Como é que eu tinha certeza de que era ele?|Pergunta de verdade, para quem joga. **Evidência:** não entrega a resposta.|
|317|Rosângela|E esse tempo aparece separado no relatório. A meta não castiga quem confere, e ninguém esconde chamado parado ali.|E esse tempo aparece separado no relatório. Aí a meta não castiga quem confere, e ninguém esconde chamado parado ali.|Pensa como quem vai ler o relatório na segunda.|
|319|Kauã|E a descrição com três espaços já não passa. Essa a gente resolveu ontem, sem saber para quê.|E descrição com três espaços já não passa mais. Isso a gente resolveu ontem, sem nem saber pra quê.|Balança a cabeça. Ri pelo nariz.|

**Ramos conferidos**

- **76:** quem pula o minijogo não avisou o Edson antes. “Disseram que eu estou roubando” não cabia nesse caminho. “Como assim, eu tô roubando a empresa?” serve aos dois.
- **246 e 248:** “de novo” só era verdade para quem escolheu esperar. Nos outros caminhos ninguém tinha ligado para a equipe.
- **106 e 118:** dá para perder o começo do registro sem derrubar a central. Nesse caso, o Jorge dizia que a cópia devia vir primeiro e, logo depois, que tudo foi “na ordem certa”. “Sem desligar nada” é verdade nos dois casos.
- **173 é a pergunta da pausa aprovada.** A Rosângela responde “essa pergunta é pra mim”, e não um nome.
- **74 e 300 são evidência** da regra da tarde: ligar para o número do cadastro. A 300 continua sem dar a resposta.
- **265:** “ninguém sai” podia ser entendido como sair do turno.

## 3. Mais vinte falas

### Saúde

|Onde|Quem|Como está|Como fica|Por quê|
|---|---|---|---|---|
|`scene_3_reuniao_inicial.rpy:69`|Robert|Costumamos adaptar. Seguimos princípios ágeis, mas documentamos bem para facilitar revisões e auditorias. Nosso `{i}`plano de gestão`{/i}` prevê sprints quinzenais e muita transparência com os stakeholders.|A gente adapta. O jeito é ágil, com sprint a cada quinze dias, está lá no `{i}`plano de gestão`{/i}`. Mas a gente documenta bem, porque tem revisão e auditoria, e os stakeholders acompanham tudo.|Robert respondia como folheto. Prazo, documento e gente ficam.|
|`scene_5_preparacao_entrevista.rpy:83`|Emily|Perguntas abertas ajudam a extrair mais detalhes. Peça exemplos de situações reais, anote pontos-chave e não tenha medo de perguntar sobre o cotidiano — muitas vezes surgem requisitos importantes fora do roteiro!|Faz pergunta aberta, que rende mais. Pede um caso que aconteceu mesmo, anota o principal e pode perguntar do dia a dia delas. Às vezes o requisito mais importante nem tá no roteiro!|Emily dando dica a caminho da entrevista. A anterior já começa com “Pede pra elas contarem”.|
|`scene_10_criacao_casos_uso.rpy:71`|Lucas|Vocês já pensaram em usar esses dados para automatizar alertas? Se a gente coletar padrões de evolução clínica, podemos sugerir intervenções com IA ou gerar relatórios inteligentes no futuro!|E se a gente usasse esses dados pra disparar alerta sozinho? Dá pra ir juntando como cada paciente evolui, e lá na frente a IA sugere uma intervenção, monta um relatório...|Lucas pensa em voz alta e deixa a ideia aberta. Sai “padrões de evolução clínica”.|
|`scene_10_criacao_casos_uso.rpy:94`|Emily|Já vi sistemas em que ignoraram fluxos alternativos — resultado: quando o paciente esquecia o CPF, travava todo cadastro! Aprendi a revisar sempre com usuários reais antes de finalizar os casos de uso.|Já vi sistema em que ninguém pensou no fluxo alternativo. O paciente esquecia o CPF e o cadastro travava inteiro! Desde então eu reviso com quem usa antes de fechar caso de uso.|“Resultado:” com travessão ninguém fala. Agora é um caso contado.|
|`scene_14_discussao_arquitetura.rpy:26`|Heitor|Hoje vamos definir a arquitetura base do sistema. Toda escolha agora impacta o futuro do projeto — então nada de pressa.|Hoje a gente define a arquitetura base do sistema. O que a gente escolher agora fica difícil de mudar depois, então nada de pressa.|“Impacta o futuro do projeto” vira a consequência que o Heitor teme.|
|`scene_18_codificacao_implementacao.rpy:90`|Joseph|Inovação é legal, mas aqui precisamos de previsibilidade. Vai ter que explicar essa abordagem para o time todo!|Ideia nova é legal, mas aqui eu preciso saber o que vai acontecer. Essa aí você vai ter que explicar pro time todo!|“Inovação” e “previsibilidade” são de slide. O recado do Joseph é o mesmo.|
|`scene_20_deploy_final.rpy:177`|Joseph|Mandou bem! Resolver esse tipo de problema rápido é sinal de experiência. Já documenta a solução para evitar recorrência.|Mandou bem, e foi rápido! Agora documenta como você resolveu, pra gente não cair nessa de novo.|Sai o elogio de avaliação. “Evitar recorrência” vira o que o Joseph quer evitar.|

### Startup

|Onde|Quem|Como está|Como fica|Por quê|
|---|---|---|---|---|
|`st_04_preparacao.rpy:43`|Lorena|Cada fonte mostra um pedaço. A avaliação diz o que irritou. A métrica diz quantos foram embora. A conversa diz por quê.|Cada uma mostra um pedaço, né? A avaliação diz o que irritou, a métrica diz quantos foram embora, e a conversa é que diz por quê.|Quatro frases com ponto viram uma. Valéria abre igual em `co_04_preparacao.rpy:61`; agora só ela.|
|`st_04_preparacao.rpy:77`|Tainá|Isso. Os dados dizem onde cavar; a conversa diz por quê.|Isso! Pelos dados a gente já sabe onde cavar. Falta ouvir deles por quê.|Repetia a Lorena palavra por palavra (linha 43). “Deles” são a Bia e o Vinícius.|
|`st_07_social.rpy:70`|Davi|Isso me lembra meu primeiro app, aos 17: uma calculadora de nota. Três usuários. A primeira reclamação virou a primeira correção.|Pô, isso me lembra meu primeiro app, uma calculadora de nota que eu fiz aos 17. Tinha três usuários. Um reclamou, e foi a primeira correção que eu fiz na vida.|“A primeira reclamação virou a primeira correção” é frase de palestra.|
|`st_13_arquitetura.rpy:229`|Tainá|A necessidade continua lá: seis avaliações pedem pra digitar menos. Precisamos decidir quando investigar, não se ela existe.|Mas o pedido não some, gente. Tem seis avaliações pedindo pra digitar menos. O que a gente precisa decidir é quando investigar.|“A necessidade continua lá” e “não se ela existe” soam a ata.|
|`st_15_gestao.rpy:91`|Tainá|Viu? Cada vaga que foi para um extra tirou uma parte do que a Bia confirmou como necessidade. O extra não é ruim; só não é para agora.|Viu? Cada extra que entrou tirou o lugar de uma coisa que a Bia confirmou que precisa. Pode até ser bom, só não é pra agora.|Uma conta de vagas que se entende ouvindo.|
|`evolucao_vinicius.rpy:58`|Vinícius|Era isso que ela fazia aqui. Não era a conta do que a gente tinha. Era a escolha do que vinha primeiro.|Era isso que ela fazia aqui, ó. Ela não contava só o que a gente tinha, ela escolhia o que vinha primeiro.|“Não era a conta. Era a escolha” é sentença. Agora ele mostra a página da mãe.|
|`st_18_lancamento.rpy:310`|Bia|Uns dois meses atrás, lancei o almoço de R$ 20 no ônibus. A internet caiu, toquei de novo, e o almoço apareceu duas vezes. Achei que tinha perdido dinheiro. Desinstalei por três dias.|Uns dois meses atrás, eu tava no ônibus e fui lançar o almoço, R$ 20. A internet caiu, eu toquei de novo, e o almoço apareceu duas vezes. Achei que tinha perdido dinheiro! Desinstalei e fiquei três dias sem usar.|No palco, a Tainá pediu que ela contasse como na entrevista. As duas versões agora combinam.|

### Corporativo

|Onde|Quem|Como está|Como fica|Por quê|
|---|---|---|---|---|
|`co_05_entrevista.rpy:79`|Edson|Liguei para a central de manhã. Disseram que estava com o grupo de rede. Liguei de tarde. Disseram que estava em análise.|Liguei pra central de manhã e me disseram que tava com o grupo de rede. Liguei de tarde, aí já tava em análise.|Quatro pontos seguidos. **Evidência:** as duas ligações e as duas respostas ficam.|
|`co_05_entrevista.rpy:81`|Edson|Liguei no outro dia cedo. A terceira pessoa disse que tinha sido resolvido na véspera. Ninguém tinha escrito nada.|No outro dia cedo eu liguei de novo, e a terceira pessoa me disse que tinha sido resolvido na véspera. Na véspera! E ninguém tinha escrito nada.|A irritação cabe na repetição. **Evidência:** terceira ligação e nada escrito.|
|`co_05_entrevista.rpy:192`|Edson|E eu na estrada. Foi a primeira vez que alguém da TI me perguntou o que aconteceu, em vez do que eu quero.|E eu na estrada. Olha, gostei. O pessoal da TI sempre me pergunta o que eu quero. Hoje quiseram saber o que aconteceu.|Edson e Bia se despediam com a mesma frase (`st_05_entrevista.rpy:204`).|
|`co_05_entrevista.rpy:229`|Valéria|Um episódio, uma palavra vaga trocada por tarefa e um conflito que virou acordo com um número. Bela manhã.|Olha o que a gente leva daqui: um caso de verdade, o que ele quer dizer com "fácil" e os dois de acordo por causa de um número. Bela manhã.|“Palavra vaga trocada por tarefa” é título de capítulo.|
|`co_13_arquitetura.rpy:186`|Kauã|Precisa de contrato com um provedor oficial da API. Precisa de parecer do jurídico, porque é telefone pessoal do funcionário, dado pessoal na LGPD. E precisa de teste de segurança.|Tem que ter contrato com um provedor oficial da API e teste de segurança. E o jurídico precisa dar um parecer, porque é telefone pessoal do funcionário, e isso é dado pessoal na LGPD.|Três “Precisa de” seguidos. Os três requisitos ficam.|
|`co_15_gestao.rpy:61`|Valéria|A consulta entrou, mas o bloqueio ficou de fora. A `[NOME_CO_SUPERVISORA]` diria que, sem ele, o `[NOME_CO_SOLICITANTE]` consulta e encontra "Resolvido" com a Solução vazia, igual a hoje.|A consulta entrou, mas o bloqueio ficou de fora. Aí o `[NOME_CO_SOLICITANTE]` consulta e encontra "Resolvido" com a Solução vazia, igual a hoje. A `[NOME_CO_SUPERVISORA]` ia reclamar disso na hora.|“Diria que, sem ele, o Edson consulta e encontra” se perde no ouvido.|

Nenhuma destas estava na lista da rodada 6.

## 4. Como levar para a gravação

### O texto da tela é o texto dito

Quem lê e ouve ao mesmo tempo percebe qualquer diferença. As palavras são as mesmas; só número, sigla e símbolo vão por extenso para a voz.

|Na tela|Na gravação|
|---|---|
|R$ 20|vinte reais|
|22% e 40|vinte e dois por cento, quarenta|
|4h20|quatro e vinte|
|CEP, CPF|cépi, cê pê éfe|
|VPN, PDF, SGC|vê pê ene, pê dê éfe, ésse gê cê|
|Excel, app, backup|como se fala no Brasil: ecsél, épi, becápi|
|HAD e AUDIT|a confirmar com quem usa as escalas|
|(risos), (baixinho), (telefone)|não se diz; vira direção ou efeito de som|

A grafia para a voz deve ser testada em cada modelo. Se a tela tem “pra” e “tá”, a gravação também tem. Se a voz disser outra palavra, refaça a fala; não mude a tela para combinar com o erro.

### Pontuação para a voz não parar

- **Vírgula ou “e” e “aí”** onde a pessoa emenda.
- **Ponto** só onde ela respira ou muda de assunto.
- **Dois-pontos** antes de lista curta. Os itens vão com vírgula.
- **Reticências** quando a frase fica aberta. Não servem para pedir pausa em qualquer lugar.
- **Palavra sozinha entre pontos**, como “Retenção.”, sai errada com facilidade. Na rodada anterior virou “Atenção”.
- **A pausa longa** se faz na montagem. São as já aprovadas: a Bia pensando, o silêncio depois de “quem foi que atendeu?” e uma na entrevista das doutoras. Essa última fica depois de “com a sala de espera cheia”, na linha 58, como em [historia.md](historia.md). A amostra de voz `s2` junta as duas partes e será gravada em duas.

### Antes de gravar

1. Gravar a cena inteira ou nenhuma fala dela.
2. Sobraram duas falas com `[player_name]`: scene_6:25 e st_05:26. Ficam só em texto. Tirei o nome de scene_6:28, 86, 155 e 166 e de st_05:208.
3. Na st_05:26, dá para gravar o começo se a fala for dividida: “Imagina, `[NOME_ST_ESTUDANTE]`! Obrigada por vir.” e, em outra caixa, “`[player_name]` chegou na equipe semana passada e hoje vai puxar a conversa junto comigo.”
4. Dizer as falas em sequência, com outra pessoa lendo a resposta. Se a segunda não reage à primeira, o texto volta.
5. Ouvir as falas vizinhas juntas. Volume, energia e ritmo precisam continuar de uma para a outra.

### Sotaque pelo texto

|Quem|De onde vem|O que o texto pode ter|Limite|
|---|---|---|---|
|Bia|A avó mora na beira do Rio Negro (`intermissoes/startup/s02.rpy:164`)|“Égua” no susto. Um “tipo assim” quando ela procura a palavra.|Um “Égua” por cena, nunca junto de “tipo assim”. Hoje ele está em 14 das 109 falas dela, e os dois aparecem juntos em `mentoria.rpy:53` da Startup e em `temas_opcionais.rpy:69`.|
|Vinícius|Nasceu em Campinas (`intermissoes/startup/s07.rpy:262`)|“Meu” quando se empolga, “puxar os gastos”, “né?”.|Um traço por fala. Sem “ô loco” e sem “r” escrito.|
|Dona Nair|Nasceu em Feira de Santana (`chat_roteiros.rpy:52`)|“Meu bem”, “chega mais”, “tá só de olho”. A `04_feira.rpy:36` já é um bom modelo.|Sem “oxente” em série e sem “painho”. O jeito está no ritmo e no convite para sentar.|
|Lorena|O jogo não diz|“Oxe” de surpresa ou de bronca carinhosa|Está em 29 das 270 falas. Um por cena basta. Não inventar cidade.|
|Rafa e Lucas|Cariocas|“Pô”, “mermão” muito raro, frase que termina aberta|Não escrever o chiado.|

O sotaque fica na voz escolhida e na ordem das palavras. Nada de escrever som (“nóis”, “oxi”, “muié”). A pessoa de fora do Rio não precisa provar de onde é em toda fala.

### Ao levar para o jogo

- `game/data/audio_voice_cues.json` e `game/data/emotes_cenas.json` casam pela frase exata. Atualizar as falas de scene_6, st_05 e co_16b que estão lá, senão a risada e a reação somem.
- `game/tl/english/` já tem tradução de parte das falas mudadas: seis da scene_6 e cinco da parte 3 (scene_3, scene_10, scene_14 e scene_18). Manter o identificador da fala com `id` e revisar a tradução.
- `game/tests/prof_reuniao_capturas.rpy:71` espera o texto “Liguei para a central de manhã” e precisa mudar junto com a co_05:79. Procurar os textos antigos também em `tools/guia/`.
- O nome das variáveis, os efeitos das escolhas e os `questao=` não mudam.

## Falas da prova de voz corrigidas

|Id|Texto final|Por quê|
|---|---|---|
|s1|Ih, semana passada mesmo! Eu tava no meio do plantão, preenchendo o histórico de saúde de um paciente, e o sistema travou.|“Tenho uma fresquinha” soa a fofoca e não responde a “a última vez”.|
|s2|Perdi tudo. Aí tive que perguntar tudo de novo pra ele, coitado, com a sala de espera cheia. E o sistema nem mostra quais campos são obrigatórios, você só descobre na hora de salvar.|O “viu?” fica para a linha 166.|
|s3|Comigo foi outra coisa. Saiu um dado de consumo errado no relatório da diretoria, e ninguém conseguiu me dizer quem tinha mexido no registro, nem quando.|“Um número errado” apagava que era dado de consumo.|
|s4|Passei dois dias conferindo ficha de papel pra acertar os números. Dois dias.|“Acertar a conta” parece pagar.|
|t1|Eu tava no ônibus, voltando do campus, e fui lançar o almoço. R$ 20, do prato feito lá perto do bloco.|“Lá”: ela conta no coworking.|
|t4|E eu quero que os estudantes voltem, né? Que usem no segundo mês, no terceiro...|“O pessoal” podia ser a equipe.|
|t5|Ué, então vocês dois querem a mesma coisa: estudante que confia no total e volta a usar.|“Peraí” repetiria o “Espera aí” da linha 166.|
|t6|191: “É, isso é a retenção. É bem o que o fundo vai perguntar.” 194: “Vou abrir o jogo: a retenção de 30 dias tá em 22%. Era 40! Eu tô assustado, gente.”|São duas falas. “De 30 dias” volta, e “me tira o sono” sai.|
|c1|167: “Cobrança de andamento... 18%. É quase uma em cada cinco ligações.” 170: “Isso é fila, é retrabalho... Olha, eu nunca tinha visto por esse lado.”|São duas falas: há uma narração entre elas quando a pista foi achada.|
|c3|Tá, descrição obrigatória eu aceito, se for curta e se já tiver modelo pronto pros casos de sempre: senha, VPN, notebook.|O modelo pronto era condição, não um pedido a mais.|
|c5|Já falei com quem tava aqui, e ninguém vai ser mandado embora por causa disso. A meta era minha, e regra pra isso nem existia.|“Ninguém vai sair” podia ser do turno.|

t2, t3, c2 e c4 ficam como estavam na prova.

## O que falta decidir

1. **HAD e AUDIT:** como as médicas dizem? Pela sigla letra por letra ou como palavra?
2. **Nome de quem joga:** posso tirar `[player_name]` das cinco falas acima para que elas tenham voz?
3. **“Pra” na boca de Jorge, Valéria, Ingrid e Michelle:** proponho “pra” na tela também para eles, mantendo “está”.
4. **“Tá” e “tava” na tela** para as outras pessoas: proponho valer no jogo inteiro, e não só nas cenas com voz.
