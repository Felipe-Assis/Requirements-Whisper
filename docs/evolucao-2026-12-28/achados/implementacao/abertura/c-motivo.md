# C. O motivo é de quem joga

## Duas ideias

**1. O campo em branco (escolhida).** Na praia, o Rafa pergunta por que você quer estágio, e você não sabe responder. No dia seguinte, o formulário da vaga faz a mesma pergunta. Você escreve um motivo e pode ter outro que prefere não mandar. É assim que os motivos se misturam: um para a empresa, um para casa. Nas entrevistas do jogo é igual: o porquê só aparece quando alguém pergunta.

**2. A linha grifada.** Ninguém pergunta nada. No portal, você marca a linha do anúncio que fez você parar: bolsa, equipe, produto ou o que se aprende. O motivo sai da marca. É discreta, mas receio não cabe num anúncio e a situação da pessoa continua sem explicação.

## Roteiro da ideia 1

### Parte 1. A praia: `scene_1_quarto.rpy`, entre as linhas 4 e 6

Fundo `bg praia_areia_tarde`, já existente, com a água animada pedida pelo dono. Só som de mar. Rafa fala fora do quadro, porque não tem roupa de praia.

> Rio de Janeiro, um domingo de janeiro, três da tarde. Você e o [Rafa], que divide a república com você, acharam sombra na praia de Botafogo.
> Ele volta do vendedor com um mate só, para os dois.
> **Rafa:** Faltam oito semanas pras aulas. Vai passar as férias todas aqui comigo?
> "Amanhã eu vou procurar estágio."
> **Rafa:** Boa! Por quê?
> "Ué. Todo mundo da Computação está procurando."
> **Rafa:** Tá, isso é todo mundo. E você?
> A água leva o chinelo dele. Rafa corre atrás, e você fica sem responder.

### Parte 2. O quarto: no lugar da linha 17

O alarme da linha 13 continua. A primeira fala mantém o `id scene_1_quarto_7db988bd`.

> Segunda, sete da manhã. As vagas novas entram no portal hoje cedo, e as boas somem até o almoço.
> Você terminou o quarto período de Computação na Universidade da Guanabara. Já fez prova de requisitos, de testes e de banco de dados. Trabalhar com isso, nunca.
> A bolsa que você recebia da universidade acabou em dezembro. A parte da casa é R$ 640 por mês. A de janeiro está paga.
> O estágio dura oito semanas e tem bolsa. Se der certo hoje, termina quando as aulas voltarem.

### Parte 3. O formulário: no lugar da linha 133

Vem depois de escolher a vaga. O som de digitação da linha 132 continua.

> Você preenche curso, período e telefone. Antes de enviar, o formulário faz mais uma pergunta: "Por que você quer este estágio?"
> Você escreve "Busco crescimento em uma empresa inovadora". Serve para qualquer vaga do Brasil. Você apaga.

**Menu 1: "O que você escreve?"**

| Motivo | Opção | Reação |
|---|---|---|
| `dinheiro` | Preciso da bolsa para pagar a minha parte da casa. | Você procura um jeito mais bonito de dizer. Não acha e deixa assim. |
| `receio` | Tenho medo de me formar sem nunca ter trabalhado na área. | Você troca "medo" por "preocupação". Lê de novo e volta para "medo". |
| `pratica` | Só usei o que aprendi em prova. Quero usar de verdade. | Você ia contar a nota da disciplina. Ninguém perguntou, e você apaga. |
| `curiosidade` | Quero ver como um sistema é feito, desde a primeira conversa. | Saem quatro linhas sobre o aplicativo do ônibus. Você corta três. |
| `gente` | Passei o semestre programando quase sem falar com ninguém. Quero uma equipe. | Você confere se ficou parecendo pedido de amizade. Ficou um pouco. Vai assim mesmo. |
| `ajudar` | Quero fazer alguma coisa que ajude quem mora perto de mim. | Você põe um exemplo: a fila do posto da sua rua, anotada num caderno. |

**Menu 2: "Tem algum motivo que você prefere não contar para a empresa?"** Aparecem as outras cinco frases e "Não, é só isso."

> *(se escolher uma)* Você digita, lê uma vez e apaga. Essa fica com você.
> Você clica em Enviar.

A cena segue na linha 134. **Cortar as linhas 116, 119, 122, 123, 126 e 127:** elas dizem o que a pessoa sente ou espera da vaga antes de ela responder. As linhas que explicam o projeto ficam.

**Tempo:** cerca de 95 segundos sem os menus, estimados a três palavras por segundo e um segundo por fala. Falta medir na tela. A partir da segunda partida, a praia pode ser pulada. O formulário fica, porque a resposta pode mudar.

## O retorno

**E** usa o motivo escrito. **C** usa o que ficou em casa; se não houver, usa o escrito. Com dois motivos, os dois voltam.

**Onde entra**

| Momento | Saúde | Startup | Corporativo |
|---|---|---|---|
| 1. Cozinha, semana 1 (C) | `scene_4_retorno_casa.rpy`, após 80 | `st_03_casa_sem1.rpy`, após 96 | `co_03_casa_sem1.rpy`, após 47 |
| 2. Quarto, semana 2 (E) | `scene_9_retorno_casa_sem2.rpy`, após 67 | `st_08_casa_sem2.rpy`, após 87 | `co_08_casa_sem2.rpy`, após 93 |
| 3. Primeira bolsa, semana 4 (C) | `intermissao_fluxo.rpy`, após 226, se `semana == 4` | igual | igual |
| 4. Devolver o crachá, epílogo (E) | `desfecho.rpy`, após 47 | igual | igual |

**Falas que abrem cada momento**

1. **Rafa:** E aquilo da praia? Já sabe por que você quis estágio? / *Você conta.*
2. Você abre a sua candidatura e faz a pergunta da entrevista para si: quando foi a última vez que você sentiu isso?
3. A primeira bolsa caiu.
4. **Emily:** Achei isso na sua pasta. É a sua candidatura, quer levar? / **Tainá:** Ó, imprimi no seu primeiro dia e esqueci na gaveta. É a sua candidatura. / **Valéria:** Isto também é seu: a folha da candidatura.

**O que muda com o motivo**

| Motivo | 1. Rafa na cozinha | 2. A última vez | 3. A bolsa caiu | 4. A folha de volta |
|---|---|---|---|---|
| `dinheiro` | Pô, eu divido a conta com você. Essa eu já sabia! Quando a bolsa cair, o mate é seu. | Em dezembro, no mercado. Você tirou o queijo da cesta antes de chegar ao caixa. | Você paga a sua parte da casa e leva mate para o Rafa. Desta vez, um para cada um. | A parte da casa está paga, e o Rafa não precisou cobrar. |
| `receio` | Medo de não conseguir? Você já começou! Arruma outro, que esse venceu. | Na festa de fim de período. Perguntaram onde você estagiava, e você foi buscar gelo. | No extrato, ao lado do valor, está o nome da empresa. Você tira um print. | O campo "Experiência" do seu currículo ainda está vazio. Hoje você preenche. |
| `pratica` | Então, quando usar uma coisa de prova lá, me conta. Quero ver pra crer. | Na apresentação do trabalho final. O cliente era o professor, lendo um papel. | Você compra usado o livro da disciplina. No capítulo de entrevista, escreve na margem: "pedir a última vez". | Você procura uma coisa da prova que tenha servido igualzinho. Não acha nenhuma. |
| `curiosidade` | Eu sabia! Você abriu o meu ventilador só pra ver. E sobrou parafuso! | Semana passada, no ponto. O aplicativo disse "3 minutos" durante vinte, e você quis saber quem escolheu mostrar aquilo. | Você toma café na padaria. O caixa trava, e você pergunta o que apareceu na tela. | A pergunta do formulário cabia numa linha. No seu caderno, as suas ocupam onze páginas. |
| `gente` | Conhecer gente? E eu sou o quê, um móvel? Chama o pessoal aqui um dia, pô. | Num trabalho em grupo, às duas da manhã. Você nunca tinha visto o rosto de dois colegas. | Você compra pastel para dividir no trabalho. Sobra um, e ninguém quer ser quem pega o último. | Em janeiro, você não sabia o nome de ninguém aqui. Hoje já se despediu de quatro pessoas antes de chegar a esta mesa. |
| `ajudar` | Quer ajudar? Começa pela louça, que hoje é sua. Depois você salva o bairro. | Em novembro, no posto. A moça da recepção perdeu a página da fila, e todo mundo teve que dizer de novo quem chegou primeiro. | No caminho de casa, você passa no posto. A fila ainda está no caderno. Você pergunta à moça como ela faz quando perde a página. | Você lê "quem mora perto de mim" e pensa em [Dra. Nathalia / Bia / Edson], que usa o que vocês fizeram. |

**Se houver um motivo guardado, o momento 4 continua:** "Na folha só tem um motivo. O outro você apagou antes de enviar."

- **Contar o outro.** Emily: "Ué, e por que não escreveu? Esse eu queria ter lido!" / Tainá: "Olha só! Oito semanas, e você me conta no último dia?" / Valéria: "Faltou no formulário, então. Me empresta a caneta, que eu anoto."
- **Dobrar a folha e guardar.** Sem fala.

**Última linha, para todos:** `scene_epilogo_conquistas_final.rpy`, após 93. "Embaixo da vaga, a mesma pergunta de janeiro. O campo está em branco."

## Custo

- **Com voz: 16 falas.** Rafa tem 10 (3 na praia, 1 pergunta, 6 respostas). Emily, Tainá e Valéria têm 2 cada.
- **Sem voz: cerca de 40 textos novos**, mais 11 de menu, e 2 linhas atuais reescritas. Saem 6 linhas. Tudo precisa de tradução.
- **Imagem nova: nenhuma.** Falta só a água animada.
- **Estado salvo: dois textos**, `motivo_escrito` e `motivo_guardado`, vazios por padrão. Save antigo, sem motivo, pula os retornos. Nenhum ponto, amizade, final ou conquista lê esses valores.

## Para o dono confirmar

São fatos novos: quarto período de Computação, bolsa da universidade até dezembro, R$ 640 por mês, bolsa paga no fim da semana 4 e o posto com a fila no caderno.

## Pontos fracos

1. **O momento 3 é o mais frágil.** Mostra um hábito e não conversa com o projeto. Se for preciso cortar, é o primeiro a sair.
2. **A escolha chega tarde.** Entre a praia e o formulário há mochila, currículo, Joice e portal. Se esse trecho continuar comprido, a pergunta do Rafa esfria. Encurtar as linhas 34 a 71 ajuda.
3. **O menu 1 tem seis frases.** É muita leitura de uma vez, principalmente no celular. É preciso ver na tela com Texto maior.
