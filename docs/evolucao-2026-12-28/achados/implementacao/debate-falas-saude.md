# Saúde | Quem faz a próxima pergunta?

**Manteria Emily à frente.** Na história, ela passa de 200 para 151 falas (20,4%). César fica com 108 (14,6%), a 5,8 pontos dela. Incluindo favores e outras cenas, **a diferença entre os dois cai de 101 para 30 falas**. Emily acompanha o primeiro telefonema, a escrita do requisito e o último bilhete. Essas 30 falas de vantagem cabem no papel dela. Nas outras cenas, César já fala mais (77 a 64).

## Presença por pessoa

“Hoje” é a versão que motivou a pergunta (`00b272d4`). A recomendada inclui as cenas de Heitor e Lucas e a participação proposta no favor 17. Além da Saúde, mostro os quatro nomes com mais falas em favores e o colega de casa.

| Pessoa | Hoje · história | Favores | Outras¹ | Total | Proposta · história | Favores | Outras¹ | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Emily | 200 | 0 | 70 | 270 | 151 | 0 | 64 | 215 |
| César | 92 | 0 | 77 | 169 | 108 | 0 | 77 | 185 |
| Joseph | 94 | 0 | 73 | 167 | 95 | 0 | 73 | 168 |
| Nathalia | 60 | 0 | 101 | 161 | 63 | 0 | 101 | 164 |
| Daiana | 73 | 0 | 29 | 102 | 83 | 0 | 29 | 112 |
| Mateus | 38 | 0 | 74 | 112 | 38 | 0 | 74 | 112 |
| Lucas | 57 | 0 | 26 | 83 | 78 | 0 | 32 | 110 |
| Robert | 35 | 0 | 50 | 85 | 37 | 0 | 50 | 87 |
| Michelle | 33 | 0 | 48 | 81 | 34 | 0 | 48 | 82 |
| Heitor | 22 | 0 | 28 | 50 | 34 | 2 | 28 | 64 |
| Sônia | 10 | 0 | 49 | 59 | 10 | 0 | 49 | 59 |
| Seu Ivo | 0 | 0 | 21 | 21 | 0 | 0 | 21 | 21 |
| Dona Célia | 0 | 0 | 18 | 18 | 0 | 0 | 18 | 18 |
| Joice | 5 | 423 | 258 | 686 | 5 | 423 | 258 | 686 |
| Guto | 0 | 134 | 18 | 152 | 0 | 134 | 18 | 152 |
| Danilo | 0 | 115 | 7 | 122 | 0 | 115 | 7 | 122 |
| Bento | 0 | 103 | 8 | 111 | 0 | 103 | 8 | 111 |
| Rafa | 5 | 32 | 55 | 92 | 5 | 32 | 60 | 97 |

¹ Outras cenas opcionais, segundo o arquivo. `presenca.py` soma falas escritas de todos os caminhos. Na história entram também Sônia (10) e Joice (5), levando a base anterior de 709 para 724. Na primeira troca (`0d92ffed`), Emily e César têm 167 e 103 na história, 237 e 180 no total. São 64 de diferença na história e 57 no total.

**O que entra na projeção.** A versão `bddbf602` traz “Apaga.” (Heitor, 6) e “Quarenta avisos.” com o retorno no café (Lucas, 11). São 741 falas de história. Das 11 trocas do J19, cinco estão na história e seis passam de Emily para Lucas no SMS. O contador classifica as cinco de Rafael na cozinha em “Outras”, por arquivo.

**O zero nos favores** vale para as falas diretas contadas. Há duas falas da mentora de cada rota na reação ao namoro (`22_um_convite.rpy`, 641–665), chamadas por código no escritório. A contagem por arquivo não mede tudo o que se ouve numa partida.

**Um só encontro.** No fim de “Final, agora vai”, Joice já pergunta pelo estágio. Cabem duas mensagens de Heitor sobre versões depois da decisão. Heitor ganha uma lembrança fora do escritório. Lucas já tem uma escolha que muda o café. Daiana ganha a revisão que pediu. Preservaria os outros favores para a cidade.

## As 50 falas, por grupo

Linhas de `00b272d4`. Emily cede 30 das 50 novas, mais 14 dos mesmos diálogos e cinco do J19.

| Cena | Saldo | Proposta |
|---|---:|---|
| 2, telefone | 6 | **Emily** passa a ligação e promete retomar o caso (14, 47). **Heitor**, já apresentado como responsável pelo banco, abre a foto e investiga quando sumiu a ficha (26, 35, 39, 42). |
| 3, reunião | 3 | **Emily** retoma o balcão e a observação (49, 52). **Daiana**, já falando de testes, fecha com o custo do retrabalho (57). Heitor explica arquitetura no J19. |
| 6, entrevista | 11 | **Emily** abre (45) e guia os dois exercícios de cinco falas (239–258, 271–290). As médicas desconhecem os palpites da equipe. |
| 10, pausa | 1 | **Emily** (107). Você conta a ela que viu a recepção anotar um paciente sem CPF no papel. Ela registra a exceção no UC1. |
| 12, inspeção | 24 | Quatro perguntas e quatro exercícios de cinco falas. Divisão abaixo. |
| Bilhete | 3 | **Emily** (104, 105, 114). Quem recebeu você no primeiro dia agora volta com você e ajeita a ponta do bilhete. |
| 20, improviso | 2 | **Robert** (193, 195) já coordena a implantação. Separa fato de hipótese. Joseph ainda vai investigar. Ainda não há sinal de falha de segurança para Mateus. |

**Entrevista.** Quatro substituições além das 11. Mostre as médicas ouvindo as perguntas. Nathalia dá a queixa geral (48) e reage a cortar campos ou embelezar a tela (154, 157). Michelle pede um relatório (51). Enquanto separam fichas, Emily propõe em voz baixa outro exemplo, o do travamento. Preserve a pausa da confissão de Nathalia.

**Inspeção.** Na 10, Emily prometeu passar as exceções para César revisar. Na 11, convidou a equipe para depois do almoço. César e Lucas voltam juntos. Daiana vem revisar os casos que pediu por mensagem.

| Assunto | Pergunta e exercício | Outras falas que acompanham |
|---|---|---|
| HAD | Emily pergunta (67). César simula duas telas com a mesma ficha inventada (293–311). | Emily mantém 71, 76, 80 e retoma o UC5. |
| Lista | Lucas (101, 323–341) testa a ideia de relatório que trouxe na 10. Por que a cerveja ficou de fora? | Lucas assume 105, 109, 114. Propõe testar. Emily fecha a lista. |
| Fronteiras | César (138, 353–371) procura o erro que passa despercebido. | César assume 143, 147, 151, 160. Emily escreve o critério. |
| Medição | Daiana (177, 383–401) pede condições comparáveis e distingue cem acessos de cem pessoas. | Daiana assume 181, 186, 190. Antecipar 208 e 211. Emily confirma a carga com o Instituto. |

**Da primeira troca**, manteria a pergunta sobre Salvar, o fecho de Daiana e os testes de César. Cortaria as três apresentações. “No banco não chegou nada” e “Esse pesa no banco” antecipam diagnósticos. Lucas experimenta uma ideia. Emily continua escrevendo a regra, conferindo com as médicas e revisando seu rascunho. Preservaria a arte e os quatro pontos de amizade com ela.

**Mais contida.** Emily conserva telefone, cochichos e simulação da HAD. Fica em 164/741 (22,1%), 8,2 pontos acima de César (103). **Mais ousada.** Joseph assume a pergunta e as três respostas da HAD. Heitor recebe as cinco da carga. Emily fica em 147/741 (19,8%), 5,3 pontos acima de César (108). Evitaria trazer mais dois colegas à mesa.

**Nas outras rotas**, a vantagem nos totais é de 7 falas na Startup (Lorena 306, Davi 299, Tainá 295) e 53 no Corporativo antes das trocas (Jorge 366, Ingrid 313, Kauã 310). Manteria as 16 trocas de `a13b2fcf` a `a945a6d0`. Jorge reconstrói a auditoria das 10h03. Kauã responde pelos perfis e pela regressão. Ingrid cobra evidências e fecha a RFC. Ela fica com 204/852 (23,9%) na história e 297 no total, atrás de Jorge (371) e Kauã (321).

## Trechos para leitura

Os quatro primeiros comparam o texto de `00b272d4` com a proposta.

### 1. Telefone, caminho de Salvar

**Antes**

**Emily** É da recepção do Instituto. Atende pra mim? Eu tô procurando uma coisa aqui.  
**Recepção** Alô, é do pessoal que vai fazer o sistema? Perdi tudo de novo!  
**Você** O que apareceu na tela?  
**Recepção** Que a minha sessão expirou. Entrei de novo, e a ficha tava em branco. Eu só levantei pra atender uma senhora!  
**Emily** Achei. É uma foto da tela que eles usam. Aponta pra mim: onde foi que o cadastro sumiu?  
*Você aponta Salvar.*  
**Recepção** No Salvar? Nele eu nem cheguei. Sumiu antes, com tudo digitado.  
**Emily** Antes do Salvar, então. Vou anotar assim.  
**Recepção** Bom, vou digitar tudo de novo, que tem gente esperando. Tchau, tchau!

**Depois**

**Emily** É da recepção. Atende no viva-voz pra mim? Heitor, abre aquela foto do cadastro.  
**Recepção** Alô, é do pessoal que vai fazer o sistema? Perdi tudo de novo!  
**Você** O que apareceu na tela?  
**Recepção** Que a minha sessão expirou. Entrei de novo, e a ficha tava em branco. Eu só levantei pra atender uma senhora!  
**Heitor** Olha a foto. Me mostra onde sumiu.  
*Você aponta Salvar e pergunta se foi ali.*  
**Recepção** No Salvar? Nele eu nem cheguei. Sumiu antes, com tudo digitado.  
**Heitor** Chegou a aparecer um número de ficha?  
**Recepção** Nem deu pra ver direito. Vou digitar tudo de novo, que tem gente esperando. Tchau, tchau!

A despedida substitui a fala 44 comum aos três caminhos. A pergunta sobre o número deixa a gravação em aberto.

### 2. Entrevista, duas escolhas possíveis

**Antes**

**Você** Que função ajudaria mais no atendimento?  
**Emily** (baixinho) Aí elas já respondem com a solução. E o problema, fica sendo qual?

**Você** Com menos campos na tela já resolveria?  
**Emily** (baixinho) Ela ia dizer que sim por educação. E algum campo que o atendimento exige ia embora junto.

**Depois**

**Você** Que função ajudaria mais no atendimento?  
**Michelle** Exportar o relatório em PDF. Eu uso nas reuniões com a diretoria.

**Você** Com menos campos na tela já resolveria?  
**Nathalia** Qual você tiraria? O telefone eu uso quando alguém falta.

Em `scene_6_entrevista_stakeholders.rpy`, linhas 112 e 116, Michelle diz que leva relatórios à diretoria e tem dificuldade para exportar em PDF ou Excel. Tirei a periodicidade mensal, que ela não menciona.

### 3. Escala inventada, com 2, uma lacuna e 1

**Antes**

**Emily** Pra uma pessoa, branco vale zero. Pra outra, o sistema só soma depois de tudo respondido. O que aparece nas telas?  
**Você** Uma mostra 3, a outra espera.  
**Emily** Mesma ficha, dois resultados, e ninguém errou. Faltou a regra. É isso que a gente chama de informação ausente.  
**Emily** Lembra do UC5? A gente combinou salvar mesmo com pergunta em branco. Agora falta dizer quando sai o escore e o que aparece se faltar resposta.

**Depois**

*César vira a folha e desenha duas telas.*  
**César** Uma conta o branco como zero, a outra espera. O que aparece em cada tela?  
**Você** Uma mostra 3, a outra espera.  
**César** E qual eu aprovo? Do jeito que tá escrito, as duas passam.  
**Emily** Lembra do UC5? A gente combinou que dá pra salvar pela metade. E quando sai a pontuação? É essa a informação que falta.

**Como a conversa passa de um para outro na mesma mesa**

*Emily ainda lê o RF06 quando Lucas aponta para o formulário.*  
**Lucas** Peraí. E se a pessoa usa uma substância que não tá nessa lista? O que eu marco?  
*Mais tarde, Emily abre a tabela de pontuação.*  
**Emily** Aqui já tem as faixas. Como é que a gente confere a conta?  
**César** Troca “até dois” por “antes de dois”. Qual teste pega isso?  
*Daiana chega com os casos de uso que tinha pedido.*  
**Daiana** Vocês já chegaram na parte do tempo de resposta?  
**Emily** Bem na hora. Puxa uma cadeira.  
**Daiana** Faz de conta que pra mim deu 1,4 segundo. Pra Emily, 2,6. O que o texto deixou a gente escolher na hora de medir?

### 4. Medição, uma pessoa abre o prontuário cem vezes

**Antes**

**Emily** O requisito pede 95% em menos de 2 segundos, com 100 pessoas. O que esse resultado diz?  
**Você** Em aberto: havia uma pessoa usando.  
**Emily** Mediram o sistema vazio. Falta escrever a carga, a ferramenta e quem faz o quê na hora de medir.  
**Emily** E o que é "carga normal" a gente acerta com o Instituto, pra medir do jeito que elas vão usar.

**Depois**

**Daiana** Um segundo em cada tentativa. Dá pra aprovar?  
**Você** Ainda não. Só tinha uma pessoa usando.  
**Daiana** Pois é. E se entrarem cem de uma vez? Vamos combinar o que cada uma faz e qual ferramenta a gente usa pra medir.  
**Emily** Vou perguntar como é no horário de pico lá no Instituto.

### 5. Final, agora vai | Heitor por mensagem

Em `17_versoes_joice.rpy`, 193–204, substituir só a narração da Saúde. Joice já recuperou o desenho, conferiu a cópia e escolheu a legenda com você. As mensagens aparecem como lembrança, sem chamar ninguém à casa dela.

**Joice** E lá no seu estágio, vocês fazem isso também?  
*Você explica o que é uma mensagem de commit e lembra de um exemplo do Heitor.*  
**Heitor** Se eu escrever “corrigi a busca”, amanhã nem eu lembro o que fiz.  
**Heitor** Vou escrever “Mostrar fichas inativas na busca pra poder restaurar um cadastro”.  
**Joice** Commit... Parece passo de dança!  
*Ela aponta para os croquis na parede.*  
**Joice** A primeira de todas também ganhou recado: ‘aqui eu ainda não sabia’. Essa eu não quero perder.

### 6. Corporativo | Jorge na janela de implantação

**Antes, em `a945a6d0`**

**Você** Desfazer tudo e marcar uma outra janela.  
**Jorge** Os passos um a três passaram, eu conferi. O plano deixa voltar só a carga.

**Depois**

**Você** Desfazer tudo e marcar uma outra janela.  
**Jorge** O backup eu conferi. O Kauã testou a leitura. Pelo plano, só a carga volta.

Na cena 18, Jorge restaurou a cópia (64) e Kauã conferiu a leitura (76). A fala conserva a divisão do trabalho.
