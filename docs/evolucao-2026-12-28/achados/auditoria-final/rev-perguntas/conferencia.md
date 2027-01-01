# Conferência do Papo · 5adb457c

**Ainda há ajustes antes de juntar.** O roteiro respeita o tamanho original nos 908 percursos. Entre os dois commits desta revisão, 119 percursos ficaram mais curtos. Na conversa de abertura, Rafa já recuperou as palavras perdidas, mas pede que a pessoa não suma e ela sai sem explicar o susto. Joice, Rosângela e Davi também fazem perguntas que só recebem resposta se a pessoa continuar.

Li o diff de `a41bd5d8` a `5adb457c` em `game` e `tools` e comparei as três tabelas de [relatorio.md](relatorio.md) com o [relato da frente](../perguntas/relatorio.md). As linhas de roteiro abaixo são de **`game/data/chat_roteiros.rpy` em `5adb457c`**. Conferi as duas alternativas de cada assunto com a fala anterior e a seguinte. A revisão foi textual, sem abrir o jogo ou executar suítes.

## Tamanho dos diálogos

| Palavras por conjunto | Original 263ad525 | a41bd5d8 | 5adb457c | Abaixo do original | Abaixo de a41bd5d8 |
|---|---|---|---|---|---|
| Continuar | 16.872 | 22.376 | 22.626 | 0 | 10 |
| Encerrar | 13.996 | 18.704 | 18.846 | 0 | 109 |
| Seis falas somadas | 21.596 | 27.957 | 28.237 | 0 | 107 |

Contei palavras separadas por espaço em branco nas quatro falas de cada caminho. Os 47 contatos, 454 assuntos e os dois mínimos por assunto de `tools/chat_percursos.json` conferem com o original. Na linha 39, Rafa passou de 40 para 33 e depois 44 ao encerrar, de 49 para 49 e depois 60 ao continuar. A afirmação da frente vale para o original, a referência de `tools/test_chat_roteiro.py`, linhas 351–360. As reduções entre commits estão no fim.

## Resultado das três tabelas

**74 resolvidos e 27 parciais.** Mantive a ordem da primeira revisão. Parcial significa que ainda é preciso ajustar a troca indicada ou a saída que encerra aquela conversa. Quando o defeito antigo saiu e outra opção do mesmo rodízio precisa de ajuste, indico a opção separadamente. As tabelas de sugestões abaixo trazem o texto para cada pendência.

### Correções antes de juntar

| Item | Linha e contato | Situação | Conferência |
|---|---|---|---|
| 1 | 39, 750 · Rafa | Parcial | O caminho curto voltou a 44 palavras, mas Rafa pede uma explicação e ainda recebe só a promessa de um áudio. A panela desvia do pão. |
| 2 | 47 · Nara | Parcial | O peixe é de outra pessoa. Falta responder se tem nome ao sair. |
| 3 | 603 · Nara | Resolvido | O recibo volta sem antecipar o fim do estágio. |
| 4 | 353 · Davi | Resolvido | O livro cumpre a função do terceiro começo. |
| 5 | 414 · Kauã | Resolvido | Quem joga recebe o cavalo. |
| 6 | 135 · Nina | Resolvido | A resposta vale com ou sem repetição na prova. |
| 7 | 36 · Rosângela | Parcial | A pausa cabe em qualquer horário. Ao sair falta responder se comeu. |
| 8 | 281 · Mateus | Resolvido | O céu é de ontem. |
| 9 | 493 · Tainá | Resolvido | A estudante ainda não aparece pelo nome. |
| 10 | 505 · Lorena | Resolvido | O tempo medido é o da lista. Rever só a despedida compartilhada 740. |
| 11 | 575 · Robert | Resolvido | A última semana ainda está em curso. |
| 12 | 595 · Rafa | Parcial | A abertura respeita a semana. A luz da sala surge sem motivo ao sair. |
| 13 | 33 · Jorge | Resolvido | Jorge pega a caneca que já lavou. Manter essa saída só aqui. |
| 14 | 70 · Rafa | Resolvido | A divisão do queijo justifica a conta. |
| 15 | 289 · César | Resolvido | O dado combina com o jogo. |
| 16 | 350 · Davi | Resolvido | A pergunta agora é sobre a tela. |
| 17 | 38 · Joice | Parcial | A bolsa sustenta o papo. A cor só aparece ao continuar. |

### Ajustes de voz e continuidade

| Item | Linha e contato | Situação | Conferência |
|---|---|---|---|
| 18 | 17 · Emily | Resolvido | O convite justifica “Adorei!”. |
| 19 | 21 · Heitor | Resolvido | Saiu a entrevista. |
| 20 | 24 · Dra. Michelle | Parcial | O forró funciona. Falta responder se dançavam bem ao sair. |
| 21 | 26 · Tainá | Resolvido | Saiu a personificação da garrafa. Ainda há cobrança no rodízio da 737. |
| 22 | 28 · Davi | Parcial | A continuação deixou de justificar um trocadilho. Falta o “voltou” ao sair. |
| 23 | 32 · Valéria | Resolvido | O primeiro oi funciona. Ver a repetição na 588. |
| 24 | 35 · Ingrid | Parcial | O café funciona. A pergunta antes de “Peço para esperar” ainda é vaga. |
| 25 | 37 · Edson | Resolvido | Edson já respondeu da sombra. |
| 26 | 43 · Joana | Resolvido | Velocidade de áudio esclarecida. O livro na saída é outra pendência. |
| 27 | 45 · Ítalo | Resolvido | A última resposta já fecha o assunto. |
| 28 | 48 · Sérgio | Resolvido | O armário sustenta a conversa. |
| 29 | 55 · Guto | Resolvido | O arroz dá contexto ao convite. Rever a despedida 766. |
| 30 | 61 · Danilo Moura | Resolvido | Danilo deixa claro que vai avisar. |
| 31 | 90 · Joana | Resolvido | Joana responde sobre o livro. |
| 32 | 92 · Joana | Resolvido | A camisa é do mesmo clube. |
| 33 | 101 · Ítalo | Resolvido | A lista entra nas anotações. |
| 34 | 105 · Helena Duarte | Resolvido | A obra tem descrição no histórico. |
| 35 | 120 · Antônio | Parcial | A recepção responde à dúvida. A saída ainda sugere sentar antes de se falar no banco. |
| 36 | 155 · Celina | Resolvido | Há motivo para levantar durante a sessão. |
| 37 | 165 · Dora | Parcial | O varal aproxima a conversa de casa. “Depois de pronta” ficou ambíguo. |
| 38 | 171 · Iara | Resolvido | A rua dá motivo para abrir a janela. |
| 39 | 177 · Tomás Azevedo | Resolvido | A bolada tem alvo claro. |
| 40 | 180 · Danilo Moura | Parcial | O pedido justifica a resposta. Falta uma pergunta para o “pô, claro!”. |
| 41 | 187 · Renato Nakamura | Resolvido | O campo vazio dá sentido ao silêncio. Rever a saída 773. |
| 42 | 215 · Lucas | Resolvido | O aplicativo já não é tratado como inútil. |
| 43 | 269 · Heitor | Resolvido | O trajeto funciona sem autoria de desenho. |
| 44 | 302 · Dra. Michelle | Resolvido | A história do corredor tem sujeito claro. |
| 45 | 312 · Dra. Nathalia | Parcial | “Quero!” funciona. Ao encerrar ainda falta combinar o envio do endereço. |
| 46 | 318 · Joice | Resolvido | “Foi nada” explica a quinta pendência. |
| 47 | 322 · Joice | Resolvido | A comemoração da meia combina com a resposta. |
| 48 | 368 · Vinícius | Resolvido | O gráfico substitui o comentário sobre mercado. |
| 49 | 385 · Bia | Resolvido | Bia é ouvida sem deboche. |
| 50 | 390 · Valéria | Resolvido | “Na central também” liga o papagaio ao chamado. |
| 51 | 392 · Valéria | Resolvido | A caminhada não depende de adivinhar uma habilidade. |
| 52 | 442 · Edson | Resolvido | A hora remete a ontem. |
| 53 | 461 · Emily | Resolvido | Emily entende onde a pessoa travou. |
| 54 | 479 · Heitor | Resolvido | O movimento da clínica dá sentido ao servidor. |
| 55 | 480 · Joseph | Parcial | Saiu a raiva inventada. Joseph ainda desvia da pergunta sobre o que sobrou para ele. |
| 56 | 482 · Lucas | Resolvido | O lembrete de monitoramento condiz com a cena. |
| 57 | 499 · Tainá | Resolvido | O gasto da Bia fica na equipe. |
| 58 | 509 · Davi | Resolvido | Cancelar uma exclusão combina com a analogia. |
| 59 | 521 · Lorena | Resolvido | Está claro que se trata do aplicativo. |
| 60 | 558 · Kauã | Resolvido | A conversa chega ao adaptador sem outra galinha. |
| 61 | 562 · Kauã | Resolvido | A pergunta dá motivo para falar do histórico. |
| 62 | 574 · Joseph | Parcial | “vc” cabe na voz. A última resposta repete a colher e a demora. |
| 63 | 579 · César | Resolvido | Há convite para jogar. |
| 64 | 582 · Tainá | Parcial | A continuação independe da apresentação. A saída ignora o convite. |
| 65 | 588 · Valéria | Parcial | O café de sábado funciona. Ainda há protocolo na primeira resposta e ata na última. |
| 66 | 593 · Edson | Resolvido | A padaria mantém o convite e a parada segura. |
| 67 | 600 · Rayane | Parcial | Saiu a comparação. Rayane ainda diz “Se for ideia pra camisa” logo após saber que é e repete a parada. |
| 68 | 601 · Ítalo | Resolvido | O campus explica a companhia. |
| 69 | 615 · Iara | Parcial | A janela dá motivo ao convite. “Ela” perdeu a referência imediata. |
| 70 | 617 · Danilo Moura | Resolvido | As inscrições são do campeonato. |
| 71 | 695 · Jorge | Resolvido | A peça está descrita e “Nenhuma ideia” responde à pergunta. |
| 72 | 699 · Kauã | Resolvido | Quem joga recebe o mapa. |
| 73 | 716 · Joice | Resolvido | Os palpites ligam cabelo e roupa. |

### Despedidas usadas em vários assuntos

| Item | Linha e contato | Saída anterior | Situação | Conferência |
|---|---|---|---|---|
| 74 | 727 · Lucas | fui! depois vc me mostra mais | Resolvido | Saiu o pedido para mostrar mais. Ver duplicata na 5ª opção. |
| 75 | 730 · Robert | Meu horário também acabou. Até mais! | Resolvido | Saiu a suposição de expediente. Rever as opções 4 e 5. |
| 76 | 733 · Mateus | Vou lá. Boa leitura no caminho! | Resolvido | Saiu a leitura presumida. Rever 3 e 4. |
| 77 | 734 · César | Fui, antes que vc peça mais uma | Resolvido | Saiu o pedido de outra partida. Ver 4. |
| 78 | 736 · Dra. Nathalia | Vou indo, doutora. Tome esse café sentada. | Resolvido | Saiu a ordem de tomar café sentada. Rever 4. |
| 79 | 737 · Tainá | Fui! Essa garrafa ainda tá cheia, né? | Parcial | A pergunta sobre a garrafa virou outra cobrança na opção 1. |
| 80 | 738 · Otávio | Deixo você com a caneca. Até! | Resolvido | Saiu a caneca. Rever 2 e 4. |
| 81 | 739 · Davi | fui, antes que venha outro trocadilho | Parcial | Saiu o trocadilho. O novo tchau ignora a pergunta da 28. |
| 82 | 741 · Vinícius | Tenho que ir, meu. Peguei de vc | Resolvido | “Deixa eu ir” elimina a imitação de “meu”. |
| 83 | 743 · Valéria | Encerro por aqui. Bom café! | Resolvido | Saiu o tom de expediente. O café ainda aparece fora de hora na opção 5. |
| 84 | 743 · Valéria | Vou lá. Pode arquivar a conversa | Resolvido | Saiu o arquivamento. |
| 85 | 744 · Jorge | Preciso ir. Guarda esse causo para mim | Resolvido | Jorge já não precisa guardar um causo. |
| 86 | 745 · Kauã | vou tomar um ar tb. até! | Resolvido | Saiu o “tb” sem referente. |
| 87 | 746 · Ingrid | Vou indo. Pode registrar a saída | Resolvido | A despedida não pede registro. |
| 88 | 746 · Ingrid | Conversa encerrada sem pendências. Até! | Parcial | Saiu o jargão, mas a 3ª opção repete a 1ª com outras palavras. |
| 89 | 747 · Rosângela | Vou deixar você almoçar. Até! | Parcial | Saiu o almoço. Na 36 ainda falta dizer se comeu. |
| 90 | 747 · Rosângela | Preciso ir. Almoça sentada, hein? | Resolvido | A pausa não depende da hora de almoço. |
| 91 | 749 · Joice | vou nessa. bjo, bom desenho aí! | Parcial | Saiu a suposição do desenho. A opção 1 ignora a cor e o pedido para cantar. |
| 92 | 749 · Joice | preciso comer. depois me mostra, hein | Resolvido | Comer é decisão de quem escreve. Não promete mostrar algo inexistente. |
| 93 | 749 · Joice | fui, vai lá que o lápis te chama | Resolvido | Saiu a ordem do lápis. Concentrar o áudio na 715. |
| 94 | 753 · Dona Célia | Até mais, Dona Célia. Boa leitura. | Parcial | Saiu a leitura. As opções 2 e 3 ainda terminam quase iguais. |
| 95 | 754 · Joana | Preciso ir. Serei breve: tchau | Resolvido | Saiu a piada da brevidade. Rever a leitura na opção 1. |
| 96 | 756 · Ítalo | vou lá. não cai em atalho, hein | Resolvido | Saiu o atalho. Rever a sala na opção 1. |
| 97 | 758 · Nara | Vou te soltar pro desenho. Até! | Parcial | Saiu a ordem para desenhar. Falta responder à 47. |
| 98 | 764 · Dona Nair | Preciso ir agora. Bom rádio para a senhora. | Resolvido | Saiu “bom rádio”. |
| 99 | 766 · Guto | vou lá, antes que chegue mais gente | Resolvido | Saiu a chegada de gente. Rever a leitura na opção 1. |
| 100 | 769 · Dora | Deixo você olhar a parede. Até! | Parcial | A parede deu lugar a uma folga sem apoio nas duas conversas. |
| 101 | 770 · Iara | Fui, aproveita essa janela | Parcial | A janela saiu da despedida. Na 615 falta reconhecer o convite. |

### Versões que a frente adaptou

Em 94 dos 101 itens encontrei todos os trechos sugeridos literalmente. Também conferi as respostas ao redor deles. Na 24, Michelle agradece o relato e pergunta pelo forró. Na 312, Nathalia aceita o endereço. Na 33, Jorge vai buscar a caneca em vez de lavá-la de novo. Na 695, “Nenhuma ideia” responde à foto. Na 588, “Pode chamar” aceita o sábado. Manteria essas escolhas. As saídas curtas e a primeira resposta de Valéria ainda pedem os ajustes abaixo.

Nos sete itens com redação diferente, manteria “foi nada” de Joice (318), a ligação com a central de Valéria (390), “vc” de Joseph (480 e 574), “Deixa eu ir” no tchau de Vinícius (741, opção 3) e o lanche de Joice (749, opção 2). “falou!” para Rafa (750, opção 1) evita dois “fui” seguidos. Na 39 vale aproveitar a mesma saída para explicar o pão antes de desligar.

### Convites de jogos

Resolvidos os três itens de `game/data/recados_semanais.rpy`. Na 66, a resposta a Vinícius propõe chegar à quarta troca, com a mesma fala em `game/tests/evo_mensagens.rpy`, linha 398. Na 80, o pedido para tentar salvar o pão combina com a entrega de Joseph. Na 95, o teste sem sinal retoma a fala de Edson. Mantidas 62, 71, 75 e 90. As sete mensagens passaram de 31 para 50 e depois 52 palavras. A mensagem da linha 95 passou de quatro para sete e depois seis.

## Textos sugeridos

### Falas dentro do assunto

| Linha | Quem fala | Texto sugerido | Motivo |
|---|---|---|---|
| 35 | Quem continua | Aqui basta eu pegar um café bom que alguém chama pra reunião. Como você escapa dessa? | “E aí?” deixa em aberto se a pergunta é sobre o café ou a reunião. |
| 39 | Contato, ao continuar | sobrou uma ponta dura kkk traz dois da padaria do ponto? Se tiver aquele pão de queijo baratinho, traz também que eu faço o café | A panela muda de assunto pela segunda vez. Dá para ficar no lanche. |
| 127 | Quem continua | Nem reparei na cor! Daqui a pouco vira oficina | Aline pergunta pela cor do caderno também no caminho longo. |
| 165 | Quem continua | E se alguém mudar de ideia com a foto já pendurada, você troca de lugar? | “Depois de pronta” pode ser a exposição ou a foto. |
| 180 | Quem continua | era da pilha aqui de casa kkk posso só reclamar um pouco? | Dá uma pergunta para o “pô, claro!” de Danilo. |
| 272 | Contato, ao encerrar | Depois eu te conto por onde andei. Até! | O contato repete “vou dar uma volta” após já ter anunciado a caminhada. |
| 480 | Contato, ao continuar | Já perdi muita sexta com isso. Hoje eu prefiro o simples que dá pra consertar sem virar a noite | Joseph agora responde se já sobrou para ele. |
| 574 | Contato, ao continuar | Acertou. Se sair bom dessa vez, te mando a receita. Mas tem que mexer sem parar, hein | A demora e a colher já estão nas duas falas anteriores. |
| 588 | Contato, primeira resposta | Me chame quando quiser. Com você eu até esqueço de olhar a hora e o café esfria. | Retirar o bordão do protocolo. Manter o plano de levar café na fala seguinte. |
| 600 | Contato, primeira resposta | manda! Assim que eu parar a bike, olho com calma. Tô torcendo pra essa camisa ter bolso 😅 | A abertura já diz que é ideia para a camisa. |
| 600 | Quem continua | kkk cabe um celular ou tem que caber a mochila? | Sai a segunda espera pela bicicleta. |
| 600 | Contato, ao continuar | o celular já tá ótimo! A mochila eu quero é deixar em casa 😄 | A conversa avança sem repetir que ela vai encostar. |
| 615 | Contato, ao continuar | Me avisa! Se o céu ficar bonito eu me distraio olhando pela janela e esqueço até de terminar a frase 😅 | “Ela” apontava para a luz. A fala anterior agora menciona o céu. |

### Saídas específicas por assunto

Aplicar estas 40 saídas **somente** ao assunto indicado pela primeira coluna, antes de recorrer ao rodízio. A segunda coluna identifica a origem atual da frase pela linha do catálogo e pela posição a partir de 1. Se a mesma posição reaparecer na tabela seguinte, a mudança compartilhada vale apenas para os demais assuntos. Preservar os identificadores.

| Linha | Origem | Saída atual | Texto sugerido | Motivo |
|---|---|---|---|---|
| 19 | 730 nº 1 | Vou liberar a sua agenda. Até! | Cheguei na hora, sim! Até depois, Robert! | Responde ao sonho antes de sair. |
| 20 | 731 nº 1 | Tenho que ir. Depois pergunto o resto! | Ele quis saber quem come o bolo que dá errado kkk depois te conto | Daiana pergunta o que o amigo achou. |
| 24 | 735 nº 1 | Não tomo mais o seu tempo, doutora. Até logo. | Dançavam bem demais, doutora! Vou indo, um abraço. | Michelle perguntou como dançavam. A resposta da continuação não aparece neste caminho. |
| 28 | 739 nº 1 | fui, Davi! depois te mando um oi | voltou sim! vou aproveitar e pôr pra carregar. fui | Davi perguntou se o telefone voltou. |
| 29 | 740 nº 1 | Vou lá. Boa leitura pra vc! | Comi a evidência kkk boa leitura, Lorena! | Aqui o livro foi anunciado e a piada recebe resposta. |
| 30 | 741 nº 1 | Vou lá, Vinícius. Até mais! | Começou pedindo desculpa pelo incômodo. Depois te conto o resto! | Vinícius pede o começo, que também aparece no outro caminho. |
| 33 | 744 nº 1 | Vou indo, Jorge. Cuida da caneca! | Cuida dessa caneca, Jorge! Até mais | Aqui a caneca está na pia e funciona como despedida. |
| 36 | 747 nº 1 | Vou te deixar em paz. Até! | Comi sim! Bom descanso pra você, Rosângela | Ela acabou de perguntar se quem joga comeu. |
| 38 | 749 nº 1 | vou nessa. bjo, Joice! até mais | vermelha! depois me conta se conseguiu fazer a sua. bjo | A pergunta de Joice sobre a cor fica sem resposta no caminho de encerrar. |
| 39 | 750 nº 1 | minha bateria tá acabando. depois te mando um áudio, falou! | era só pra saber do pão kkk tô sem bateria, te falo depois | Rafa pede que a pessoa não suma. O novo tamanho passa, mas prometer um áudio sem explicar o susto repete o problema. |
| 46 | 757 nº 1 | Deixo você em paz. Até mais! | Foi um quadro pequenininho, professora. Depois eu conto melhor! | Responde ao que prendeu a atenção na exposição. |
| 47 | 758 nº 1 | Vou nessa, Nara. Até mais tarde! | Não vi nome nenhum kkk vou nessa, Nara! | Responde à pergunta sobre o peixe sem assumir o desenho. |
| 49 | 760 nº 1 | Vou nessa. Bom descanso, Antônio! | Acredito! Guarda meu lugar, Antônio. Até mais! | Antônio acabou de perguntar se a pessoa acredita nele. |
| 51 | 762 nº 1 | Fui! Um carinho no Pingo por mim | Olhou sim kkk faz um carinho no Pingo por mim | Bento quer saber se o cachorro olhou. |
| 53 | 764 nº 1 | Vou indo, Dona Nair. Um abraço. | Vou tentar tirar uma boa, Dona Nair. Um abraço! | Reconhece o pedido da foto da panela. |
| 56 | 767 nº 1 | Até mais, Celina. Bom descanso! | Os dois se encontravam na estação. Depois te conto o resto, Celina! | Ela pediu o final inventado. Não precisa deixá-la esperando a resposta. |
| 57 | 768 nº 1 | Vou indo, Seu Ademar. Bom passeio. | Lá vem meu ônibus, Seu Ademar. Até a próxima! | A deixa é o ônibus que passou, sem precisar antecipar a caminhada. |
| 59 | 770 nº 1 | Vou lá. Boa luz pra vc! | Não deu tempo! Se aparecer de novo te mando. Beijo! | Responde sobre a foto do arco-íris. |
| 80 | 752 nº 2 | Até logo, Seu Ivo. Bom jogo para o senhor. | Então fica só o meu oi de hoje, Seu Ivo. Até mais! | Ele acabou de pedir exatamente isso. |
| 127 | 761 nº 1 | Vou lá. Larga esse material um pouco! | Não reparei na cor! Na volta eu olho, Aline | Ela pergunta se o caderno era amarelo. |
| 146 | 765 nº 3 | Preciso ir. Aproveita essa folga! | Ficou esquisito demais kkk vou nessa, Lia | Responde sobre o feijão em vez de adivinhar a folga. |
| 162 | 768 nº 1 | Vou indo, Seu Ademar. Bom passeio. | Era uma comédia nova, Seu Ademar. Depois conto qual! | Ele perguntou se conhecia o filme. |
| 175 | 771 nº 2 | Fui. Nada de organizar, hein! | Pera que eu vou avisar o pessoal que ainda não tá garantido. Valeu! | A reserva não foi feita. Evita concluir com uma ordem para não organizar. |
| 237 | 729 nº 4 | Vou nessa. A gente se fala! | Pra mim kkk era uma palavra só. Te mostro depois! | Joseph pergunta para quem a mudança é pequena. |
| 248 | 730 nº 5 | Fico por aqui. A gente se fala! | Avisei umas duas horas antes. Valeu, Robert, até mais! | Responde se avisou cedo. |
| 305 | 736 nº 2 | Preciso ir agora, doutora. Até logo. | Te passo o endereço quando achar aqui, doutora. Até! | Reconhece o pedido de Nathalia. |
| 312 | 736 nº 4 | Vou deixar a senhora em paz, doutora. Até mais. | Mando sim! Até mais, doutora. | A própria pessoa ofereceu o endereço e Nathalia pediu. |
| 319 | 749 nº 1 | vou nessa. bjo, Joice! até mais | vou aproveitar a chuva pra fazer um café. bjo! | Ela se distrai com a chuva. Não há pedido de áudio. |
| 363 | 740 nº 2 | Preciso ir, mas quero o resto depois | Era tudo um sonho kkk agora vou nessa, beijo! | Lorena quer saber o final. Quem está contando é quem joga. |
| 490 | 731 nº 2 | Vou lá. Um beijo, Daiana! | Primeiro vou anotar o que tem que aparecer ali. Até, Daiana! | Reconhece que a equipe ainda precisa definir a conferência. |
| 496 | 740 nº 5 | Já vou. A gente se fala depois! | Pra mim piorou. Vou lá tentar acertar esse botão de novo kkk | Lorena pergunta para quem melhorou. |
| 505 | 740 nº 1 | Vou lá. Boa leitura pra vc! | Pra mim é que não foi kkk vou voltar pra estante | Responde sem presumir que Lorena está lendo. |
| 508 | 737 nº 3 | Fui! Te mando notícia depois, tá? | Comecei pelo meio 😅 vou tentar de novo, valeu! | Tainá pergunta como começou a explicação. |
| 582 | 737 nº 2 | Preciso ir, depois te conto mais | Bora! Já vai buscar sua água que eu vou pegar a minha. Beijo! | Aceita o convite do café. |
| 587 | 742 nº 2 | fui! come alguma coisa, hein | vou chamar sim, Bia. bjs e boa aula! | Ela diz explicitamente que aceita mensagens mesmo depois do estágio. |
| 610 | 765 nº 2 | Fui, que tem louça me chamando | Bora! Te mando umas opções de lugar mais tarde | Lia fez um convite para sair e recebeu uma frase sobre louça. |
| 615 | 770 nº 2 | Fui, Iara! A gente se fala mais tarde | Se a luz ficar bonita eu te aviso. Até, Iara! | Evita que o tchau apenas repita “A gente se fala” depois de um convite. |
| 616 | 771 nº 2 | Fui. Nada de organizar, hein! | Fechado, vou ver quando tem jogo e te chamo! | Aceita o convite. Tomás já prometeu largar a prancheta. |
| 618 | 773 nº 2 | Fui! Pode apitar o fim | Bora! Depois a gente combina no privado. Valeu, Renato! | Responde ao convite da resenha. |
| 636 | 729 nº 3 | Deixa eu ir. Até mais, Joseph! | Anotei sim! Agora vou terminar meu banho kkk | Joseph pergunta se a pessoa anotou. |

### Saídas compartilhadas

As 182 frases distintas ocupam 187 posições nas linhas 727–773. São 23 contatos com cinco opções e 24 com três. Das 182, 101 já existiam na versão intermediária e 81 são inéditas em relação a ela. A frase atribuída mudou em 364 de 454 assuntos. O rodízio depende da posição do assunto, sem considerar a ordem de leitura.

Há cinco pares idênticos. As linhas 727 e 739 repetem “vou nessa. a gente se fala!”, e 729 e 734 repetem a mesma frase com iniciais maiúsculas. As linhas 730 e 748 repetem “Fico por aqui. A gente se fala!”, 733 e 738 repetem “Vou lá. Um abraço!” e 744 e 746 repetem “Deixa eu ir. Bom descanso!”. Em 117 de 187 posições, a frase começa com “vou lá”, “vou nessa”, “preciso ir”, “tenho que ir”, “deixa eu ir”, “vou indo”, “já vou” ou “fui”. Isso afeta 277 conversas. O problema fica mais perceptível quando a fórmula substitui uma resposta ou anuncia algo que o contato ainda não contou.

Manteria as demais opções nas colocações que sobraram. As linhas de assunto nesta tabela já excluem as saídas específicas. Nos casos em que sobrou só um assunto, a nova frase pode aproveitar essa conversa.

| Linha e posição | Assuntos restantes | Saída atual | Texto sugerido | Motivo |
|---|---|---|---|---|
| 727 nº 5 | 218, 482 | vou nessa. a gente se fala! | valeu pelo papo, Lucas. já tô de saída | Também aparece com Davi, Joseph e César, só muda a caixa. Lucas acabou de falar de perguntas ou da reunião. |
| 728 nº 2 | 225, 230, 469, 632 | Me chamaram aqui. Bom café pra vc! | Me chamaram aqui. Valeu por me ouvir, Emily! | Na 225 ela fala de medo de perguntar, na 632 de um bilhete. O café só aparece depois. |
| 729 nº 1 | 18, 239, 574 | Vou lá. Bom jantar pra vc! | Joseph, tô saindo. Depois a gente se fala com calma! | Na 239 quem joga acabou de almoçar. Joseph só diz que vai cuidar do jantar depois. |
| 729 nº 4 | 242 | Vou nessa. A gente se fala! | Vou tentar dormir cedo hoje. Boa janta, Joseph! | Na 242 quem joga pensa em dormir e Joseph, na janta. A 237 tem saída própria. |
| 730 nº 4 | 247, 252 | Preciso ir agora. Boa pausa! | Deixa eu voltar pras minhas coisas, Robert. Até! | Nem a festa (247) nem a sexta depois da entrega (252) indicam que ele está em pausa. |
| 730 nº 5 | 489 | Fico por aqui. A gente se fala! | Também vou conferir item por item. Valeu, Robert! | Edson usa a mesma saída. Depois de separar a 248, fica só o checklist da 489. |
| 732 nº 4 | 267, 272 | Vou lá, Heitor. Até depois! | Tá na minha hora, Heitor. Um abraço! | O fecho com o nome entre duas despedidas é quase igual ao de Vinícius. |
| 733 nº 3 | 276, 281, 652 | Vou desligar aqui. Depois a gente continua | Me distraí aqui, Mateus. A gente se fala depois! | “Vou desligar” parece uma ligação de voz no chat. |
| 733 nº 4 | 277, 282 | Vou lá. Um abraço! | Valeu pelo papo, Mateus. Até mais tarde | Idêntico ao de Otávio. Serve tanto para a demora em digitar quanto para o arquivo. |
| 734 nº 4 | 287, 292 | Vou nessa. A gente se fala! | César, tenho que correr aqui. Falou! | Quarta ocorrência da mesma saída de Lucas, Davi e Joseph. |
| 735 nº 3 | 296, 301, 660 | Vou me despedindo por aqui, doutora. Até logo. | Foi bom falar com a senhora. Até mais! | “Vou me despedindo por aqui” parece fecho de carta ou locução. |
| 736 nº 4 | 307 | Vou deixar a senhora em paz, doutora. Até mais. | A gente continua na próxima pausa, doutora. Até! | Na 312 dar o endereço em vez de “deixar em paz”. O tchau da pausa cabe com a bolsa na 307. |
| 737 nº 1 | 26, 332, 499, 520 | Vou lá. Bebe água, hein! | Vou encher minha garrafa antes que eu esqueça. Beijo! | Na 332 ainda cobra água no meio da história da praia. A iniciativa passa para quem joga e combina com a resposta dela. |
| 738 nº 2 | 338, 343, 583 | Preciso ir agora. Boa semana! | Já tô de saída. Se cuida, Otávio! | “Boa semana” pode cair na sexta (338) ou na última semana (583). |
| 739 nº 4 | 350, 355, 676 | vou nessa. a gente se fala! | blz, Davi. vou dar uma folga pro celular | Repete Lucas. Funciona tanto com a bateria (350) quanto com os trocadilhos por telefone (355) e o convite (676). |
| 740 nº 1 | 362, 679 | Vou lá. Boa leitura pra vc! | Valeu, Lorena! Agora vou largar o celular um pouco | A leitura da 29 não vale para todas as estantes e aplicativos. Manter a referência só no caso explícito. |
| 740 nº 2 | 358, 513, 680 | Preciso ir, mas quero o resto depois | Ih, Lorena, já deu minha hora. Beijo! | Na 363 o resto da história cabe a quem joga. Em 680 não ficou uma história por contar. |
| 742 nº 1 | 31, 382, 526 | vai lá, não perde a aula | bjs, Bia! te chamo outra hora | Na 382 o chuveiro queimou, na 526 a aula é de contrato. A aula que vai começar só surge na resposta. |
| 742 nº 2 | 378, 383 | fui! come alguma coisa, hein | vou pôr o celular pra carregar. até já, Bia! | A mochila na 378 e o bolo na 383 não justificam mandar Bia comer. |
| 743 nº 2 | 388, 393, 539, 588 | Preciso ir, Valéria. Boa semana! | Valeu, Valéria. Um abraço pra você! | A conversa de sexta na 388 e a saída da 588 ganham o mesmo “boa semana” de Otávio. |
| 743 nº 5 | 391, 529, 552 | Já vou. Bom café para você! | Ih, olha a hora! Até mais, Valéria | O café só aparece na 391, não no SGC (529) ou no documento (552). |
| 744 nº 1 | 402, 536 | Vou indo, Jorge. Cuida da caneca! | Deixa eu ir, Jorge. Mais tarde a gente se fala | Na 536 a caneca volta no meio do manual do SGC e do código. Na 33, veja a saída específica. |
| 744 nº 3 | 399, 404, 589 | Até mais, Jorge. Bom café! | Um dia desses eu te pago um café, Jorge. Até lá! | Na 404 ele escolhe entre sopa e nada, na 399 fala de cabos. “Bom café” antecipa a caneca. |
| 745 nº 4 | 410, 415, 590 | vou nessa, Kauã. até mais! | vou sair da frente da tela um pouco. fui, Kauã! | É o mesmo “vou nessa, [nome]. até mais!” de Bia, Daiana e Ingrid. Combina com a 590. |
| 746 nº 2 | 418, 423, 553 | Preciso ir, Ingrid. Bom café! | Valeu, Ingrid! Vou voltar pro que eu tava fazendo | Nas 423 e 553 não houve café. A personagem só o anuncia depois. |
| 746 nº 3 | 419, 424, 561 | Vou nessa, Ingrid. Até mais! | Deixa eu guardar o celular, Ingrid. Até depois! | A terceira saída de Ingrid e a primeira diferem praticamente só por “já vou” e “vou nessa”. |
| 746 nº 5 | 421, 532, 703 | Deixa eu ir. Bom descanso! | Já volto, Ingrid. Me chamaram aqui | Cópia literal do quinto tchau de Jorge. |
| 747 nº 3 | 429, 434, 708 | Já te segurei demais. Até mais! | Ih, me distraí aqui com a conversa. Já vou indo! | “Já te segurei demais” após uma troca tende a soar como pedido de desculpa automático. |
| 748 nº 2 | 438, 443, 711 | Preciso ir. Bom descanso! | Um abraço, Edson. Se cuida por aí! | A fala de descanso antecipa uma parada que não foi mencionada em 438, 443 ou 711. |
| 748 nº 5 | 441, 541 | Fico por aqui. A gente se fala! | Se cuida na estrada, Edson. Até outra hora! | A mesma despedida está com Robert. As duas respostas de Edson combinam com a estrada. |
| 749 nº 1 | 715 | vou nessa. bjo, Joice! até mais | pera que eu vou gravar esse tururu kkk bjo! | Na 715 ela pede um trecho cantado. As linhas 38 e 319 têm saídas próprias. |
| 749 nº 3 | 316, 321 | fui, depois te mando um áudio. bjo | fui, Joice! se cuida aí | Evita prometer o áudio em duas saídas do mesmo contato. |
| 749 nº 4 | 317, 322 | deixa eu ir, Joice. até depois! | me chamaram aqui, Joice. até daqui a pouco! | “Deixa eu ir, Joice. Até depois!” repete a construção usada com Robert, César e Lucas. |
| 750 nº 2 | 70, 595 | vou largar o celular. apaga a luz da sala! | vou largar o celular. se precisar de mim, me chama lá em casa | Na 595 Rafa fala de continuar o papo. Nada indica que esteja na sala para apagar a luz. |
| 751 nº 2 | 75, 596 | Vou lá. Depois eu passo no balcão | Pode deixar, Sônia. Na próxima eu te dou um oi! | Na 596 ela pede um oi fora do balcão e recebe a promessa de outra ida ao balcão. |
| 751 nº 3 | 76 | Preciso ir, Sônia. Bom intervalo! | Sônia, já vou indo. Um abraço pra você! | Na 76 ela está falando da feira. O intervalo não foi anunciado. |
| 752 nº 2 | 597 | Até logo, Seu Ivo. Bom jogo para o senhor. | Combinado, Seu Ivo. Quando eu passar por aí dou um oi. | Na 597 ele quer um oi, sem jogo marcado. Para a 80, usar a saída específica. |
| 753 nº 3 | 86 | Preciso ir, Dona Célia. Um abraço. | Vou indo que já escrevi demais. Até, Dona Célia! | Na 86 o assunto é o tamanho da mensagem. Antes, duas das três saídas terminavam em “Dona Célia. Um abraço”. |
| 754 nº 1 | 43, 92 | Vou lá. Boa leitura, Joana! | Já falei demais por hoje kkk até, Joana! | No primeiro papo (43), ela só reclamou da duração do áudio. O livro entra depois. |
| 754 nº 3 | 91 | Fui. Depois eu volto pra discordar | Agora fiquei com vontade de reler. Fui! | Na 91 as duas pessoas concordam sobre o conto. Discordar vem de outro assunto. |
| 756 nº 1 | 45, 102 | fui! boa sorte pra achar a sala | fui! se passar pelo campus me dá um toque | Na 102 Ítalo fala dos primos e da partida. Ele só anuncia a procura da sala em seguida. |
| 759 nº 2 | 115, 604 | Vou lá. Tem cliente te esperando, aposto | Depois eu passo aí pra ver as peças. Até, Sérgio! | O cliente é adivinhado antes de Sérgio dizer que vai atender. As duas conversas são sobre peças da loja. |
| 760 nº 2 | 120, 605 | Fui. Senta um pouco por mim! | Qualquer hora eu apareço aí, Antônio. Até! | Na 120 o assunto é recepção e vaga. O banco só apareceria se a pessoa continuasse. |
| 761 nº 1 | 50 | Vou lá. Larga esse material um pouco! | Beijo, Aline. Mais tarde a gente conversa direito! | Na 50 ela diz que precisava conversar. Mandar largar o material e sumir não acolhe o pedido. |
| 762 nº 3 | 131, 607 | Preciso ir. Bom passeio pra vcs! | Bom descanso pra vocês dois, Bento. Até mais! | Na 131 e na 607 a resposta fala do sofá. Na 206, em que Bento vai sair, o rodízio já é outro. |
| 763 nº 2 | 135, 608 | Fui, que a fome chegou aqui | Nina, me chamaram aqui. Um beijo pra vc! | A fome é uma repetição do tchau de Joseph e aqui interrompe a conversa sobre a prova de roupa. |
| 765 nº 1 | 54, 147 | Vou lá. Nada de cozinhar hoje, hein! | Lia, vou deixar você aproveitar seu sossego. Beijo! | Na 54 ela já esteve na cozinha e saiu. “Nada de cozinhar hoje” não vale para o dia todo. |
| 766 nº 1 | 55, 152 | fui! boa leitura aí | preciso sair um minutinho. a gente se fala, Guto! | Na 55 há um convite para comer arroz e na 152 um filme. O livro aparece só na resposta. |
| 767 nº 3 | 156 | Preciso ir. Bom filme, Celina! | Outro dia a gente troca umas indicações. Até, Celina! | Na 156 ela fala de rever filmes, sem sessão marcada. A seguir vai guardar os cabos. |
| 769 nº 2 | 165, 614 | Te deixo aproveitar a folga. Até! | Na próxima eu te mostro como ficou aqui. Até, Dora! | As duas conversas envolvem a parede de casa. Estar de folga na apresentação não vale para as semanas seguintes. |
| 770 nº 1 | 172 | Vou lá. Boa luz pra vc! | Um beijo, Iara! Até qualquer hora | “Boa luz” parece bordão. Na 172 os dois acabaram de falar de aproveitar sem fotografar. |
| 771 nº 3 | 176 | Preciso ir. Aproveita a sombra! | Agora eu vou descansar as pernas, Tomás. Valeu! | Na 176 a sombra só aparece depois. Quem joga está dolorido após a partida. |
| 772 nº 1 | 61, 182 | fui! larga esses papéis um pouco | vou te deixar sossegado, Danilo. falou! | Na 182 Danilo descansa com uma gaveta e um livro. Não há papéis para largar. |
| 773 nº 1 | 62, 187 | Vou nessa. Não precisa narrar a saída! | Valeu pela conversa, Renato. Até a próxima! | Na 187 o assunto é o campo vazio. A piada de narrar a saída é mais uma frase pronta. |
| 773 nº 2 | 185 | Fui! Pode apitar o fim | Te chamo no privado depois, Renato. Valeu! | Na 185 estão falando de um recado ao grupo errado, sem apito. A 618 pede uma combinação em particular. |

## Conferência das sugestões e reduções entre commits

Simulei as trocas acima em memória nos 908 percursos, com prioridade para a saída específica. Nenhum fica abaixo da contagem original. A soma das leituras passa a 22.663 palavras para continuar e 19.237 para encerrar. Não apliquei as mudanças ao projeto.

Se o compromisso for preservar também a versão intermediária, estas são todas as linhas que perderam palavras de `a41bd5d8` a `5adb457c`. O número entre parênteses mede a diferença no caminho inteiro, antes das sugestões deste relatório.

**Continuar (10)** — 24 (−11), 28 (−1), 48 (−2), 55 (−4), 155 (−1), 165 (−1), 461 (−1), 574 (−1), 601 (−1), 699 (−1).

**Encerrar (109)** — 17 (−1), 24 (−11), 55 (−4), 76 (−2), 81 (−3), 95 (−1), 106 (−1), 116 (−2), 130 (−1), 140 (−2), 146 (−1), 151 (−1), 155 (−1), 161 (−1), 165 (−4), 166 (−1), 206 (−1), 220 (−1), 227 (−2), 228 (−2), 231 (−2), 236 (−2), 239 (−2), 242 (−2), 247 (−1), 250 (−1), 252 (−1), 260 (−2), 267 (−1), 270 (−1), 277 (−1), 279 (−2), 282 (−3), 286 (−1), 292 (−1), 297 (−1), 300 (−4), 308 (−1), 309 (−1), 319 (−1), 322 (−1), 329 (−1), 332 (−2), 335 (−2), 340 (−1), 342 (−1), 345 (−2), 353 (−1), 360 (−1), 364 (−1), 365 (−1), 370 (−1), 371 (−1), 372 (−2), 375 (−3), 380 (−1), 383 (−1), 392 (−1), 400 (−1), 401 (−2), 404 (−2), 423 (−1), 435 (−1), 438 (−1), 443 (−1), 445 (−2), 461 (−3), 464 (−1), 465 (−3), 466 (−1), 470 (−2), 473 (−2), 476 (−2), 490 (−2), 495 (−1), 501 (−1), 504 (−1), 512 (−1), 516 (−1), 525 (−2), 530 (−1), 532 (−1), 536 (−1), 539 (−1), 561 (−1), 578 (−1), 583 (−1), 586 (−2), 589 (−1), 590 (−1), 605 (−1), 609 (−2), 628 (−1), 631 (−1), 635 (−2), 639 (−1), 644 (−2), 648 (−1), 651 (−1), 655 (−2), 659 (−3), 660 (−1), 663 (−1), 667 (−1), 672 (−1), 675 (−1), 684 (−1), 687 (−1), 711 (−3).

Revisão independente no Orca, configurada com `gpt-6.3-astra`, esforço `high`. Só escrevi este relatório externo.
