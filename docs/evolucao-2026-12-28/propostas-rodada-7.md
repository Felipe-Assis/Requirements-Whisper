# Propostas da sétima rodada, 29/12/2026

Mesmo conteúdo da [página](index.html), em texto. Nada foi implementado no jogo.


## As falas ficaram estranhas porque foram escritas para ler

Esta rodada refaz as vozes com as instruções do fabricante e reescreve as falas para alguém dizer em voz alta. Também responde a tudo o que você perguntou. **Nada foi mudado no jogo.**

|Você perguntou|Resposta|
|---|---|
|Vai precisar redesenhar os fundos?|Não. As telas entram por cima dos aparelhos que já existem.|
|Dá para ter mais telas, com sentido?|São 24 tipos, em quatro lugares e quatro momentos da história.|
|Dá para controlar a direção do brilho?|Dá. Agora ele sai só para a frente da tela.|
|O teste animado entra no jogo?|Entra, e você também mexe sozinho. Dois por rota.|
|Dá para mudar a ordem dos aplicativos?|Dá, e também guardar, trocar a barra e o papel de parede.|
|São só aqueles aplicativos?|Não. Aqueles são os da história. Ao todo são 13 ou 14, conforme a rota.|
|Por que a foto da avó é um mamão?|Era uma piada que não funcionou. São três fotos novas para escolher.|
|Por que algumas vozes ficaram lentas?|Eu pedia pausa demais, e o texto tinha frases cortadas. Refiz os dois.|
|As falas do jogo ficam estranhas faladas?|Muitas, sim. Reescrevi três cenas inteiras e mais vinte falas.|

## As vozes, de novo

Escolhi o Higgs, o F de que você gostou, e mudei o jeito de pedir.

Você tinha razão nas duas coisas: a F parava demais, e parte da culpa era do texto. Li as instruções do fabricante do Higgs e refiz os dois.

|Versão|O que é|Sílabas por segundo|Maior silêncio dentro da fala|Entonação (maior varia mais)|
|---|---|---|---|---|
|F de antes|A que você preferiu, com pausa escrita entre as frases|4,3|0,69 s|3,4|
|G|Texto novo, frases ligadas, sem pausa escrita, com a gravação de referência do elenco|4,8|0,39 s|3,9|
|H|Igual à G, mas a referência é a melhor frase que a própria pessoa disse nesta rodada|4,9|0,34 s|3,9|

Média das 11 falas que existem nas três versões. São medidas do computador: mostram que ficou mais rápido e com menos silêncio, mas não dizem se soa humano. **Eu não consigo ouvir; quem decide é você.**

**Ouça estas com mais atenção:**

- A segunda fala da Dra. Nathalia e a primeira da Dra. Michelle ficaram mais rápidas, mas a entonação medida caiu.
- Na fala dos 22%, do Vinícius, e na da descrição, da Rosângela, o programa que transcreve ficou em dúvida em uma palavra.
- Na primeira da Dra. Michelle e na primeira do Edson você tinha preferido a C. Ela está ali do lado para comparar.

Amostras em `vozes/rodada-7/`, com a letra da versão no fim do nome. A F de antes está em `vozes/rodada-6/`.

### O que as instruções do Higgs dizem, e o que mudou

- **A pausa escrita é longa.** Cada marca de pausa vale de 0,4 a 0,7 segundo, e a longa chega a 1,5. Eu tinha posto uma entre quase todas as frases. Tirei todas.
- **A direção vale até a próxima.** Uma marca nova apaga a anterior inteira, com a emoção, a velocidade e a energia. Isso pode explicar falas que começavam vivas e perdiam energia no meio. Agora repito o conjunto quando a emoção muda no meio.
- **Mais entonação.** Todas as falas usam a marca de fala expressiva, que é a mesma ideia do “égua” da Bia. As da Saúde também usam a de falar mais rápido.
- **Uma fala por vez, inteira.** O modelo recebe a frase completa e decide onde respirar. Vírgula e “aí” ligam as ideias; ponto, só onde a pessoa mudaria de assunto.
- **Número e sigla por extenso**, só para a gravação. A tela continua com 22% e VPN.
- **Cinco tentativas por fala.** Um programa transcreveu todas e eu escolhi pela medida: palavras certas, voz parecida com a do elenco, ritmo e variação de tom.

Fontes: [marcas de direção](https://docs.boson.ai/models/higgs-tts/tags), [página do modelo](https://huggingface.co/bosonai/higgs-tts-3-4b) e [guia de uso](https://www.lmsys.org/blog/2026-06-04-higgs-audio-v3-tts/). O resumo está em [voz.md](achados/rodada-7/voz.md). Existe uma versão 3.1 mais nova, mas ela só funciona pelo serviço pago da empresa. Usei a 3, que roda no seu computador.

A licença continua como expliquei: serve para pesquisa e uso sem fim comercial, com crédito bem visível à Boson AI. Se um dia o jogo for vendido, é preciso confirmar com eles.

## Falas feitas para serem ditas

Você acertou: parte do problema estava no texto do jogo.

|Quem|Hoje|Proposta|
|---|---|---|
|Edson|Liguei para a central de manhã. Disseram que estava com o grupo de rede. Liguei de tarde. Disseram que estava em análise.|Liguei pra central de manhã e me disseram que tava com o grupo de rede. Liguei de tarde, aí já tava em análise.|
|Dra. Michelle|Passei dois dias conferindo fichas de papel para corrigir os números.|Passei dois dias conferindo ficha de papel pra acertar os números. Dois dias.|
|Vinícius|Retenção. É exatamente o que o fundo vai perguntar.|É, isso é a retenção. É bem o que o fundo vai perguntar.|
|Emily|Parece que precisamos atender bem os dois lados.|Pelo visto a gente vai ter que dar conta dos dois lados.|
|Joseph|Inovação é legal, mas aqui precisamos de previsibilidade. Vai ter que explicar essa abordagem para o time todo!|Ideia nova é legal, mas aqui eu preciso saber o que vai acontecer. Essa aí você vai ter que explicar pro time todo!|
|Kauã|Edson, confirma para eu anotar: você não ligou para a central esta madrugada?|Edson, confirma pra eu anotar: você não ligou pra central essa madrugada, ligou?|
|Davi|Isso me lembra meu primeiro app, aos 17: uma calculadora de nota. Três usuários. A primeira reclamação virou a primeira correção.|Pô, isso me lembra meu primeiro app, uma calculadora de nota que eu fiz aos 17. Tinha três usuários. Um reclamou, e foi a primeira correção que eu fiz na vida.|

Contei as cerca de 5.400 falas de personagem. “Está” ou “estava” aparece em quase 500, e “tá” ou “tava”, em menos de 130. “Para” aparece em mais de 800, e “pra” ou “pro”, em pouco mais de 200. E 241 falas têm três frases curtas seguidas, cada uma com seu ponto: é aí que a voz para e recomeça.

### O conserto não é pôr “né” em tudo

- **Quem é informal** agora também é informal no texto. Edson, Nathalia, Rafa e Lucas eram os mais fora do lugar. A Bia já estava boa.
- **Quem é formal** continua formal. A Ingrid diz “se houver prazo na lei, conta daí”, e o Jorge fala pouco e seco.
- **O sotaque** fica na voz e na ordem das palavras. A Bia diz “égua” no susto, uma vez por cena, porque a família dela é do Rio Negro. O Vinícius, de Campinas, já diz “meu” em algumas cenas, e só quando se empolga. Ninguém escreve “nóis”.
- **O que a cena ensina** não sai: as pistas e os números continuam em cada fala.

Reescrevi três cenas inteiras, a entrevista das doutoras, a da Bia e o incidente do Corporativo, e mais vinte falas espalhadas. Está tudo em [falas para falar](achados/rodada-7/falas-para-falar.md), lado a lado. O resto do jogo passa pelo mesmo cuidado durante a implementação, cena por cena. O que está na tela será sempre igual ao que a voz diz.

## As telas acesas

Não vou redesenhar nenhum fundo. As telas entram por cima dos aparelhos que já estão na arte.

Sua impressão tinha motivo. O desenho da sala era o mesmo, mas a versão que você viu estava escurecida e a luz pintava até a parede. Agora a arte não é escurecida: fora das telas e da luz, nenhum ponto da imagem muda. Usei salas vazias, para as telas aparecerem bem; no jogo quase sempre há gente nelas. O botão “Ver a arte do jogo, sem nada por cima” deixa comparar.

**O escritório da Saúde.** Emily no documento, César na planilha, Daiana na conferência, uma tela bloqueada de quem saiu para o café. Troque o momento e veja o cadastro travar na semana 8.

**O casarão do GranaGo.** O teste fica vermelho, a função nasce, o teste passa. No dia de teste, cada celular da mesa está em um ponto do envio.

**A central de atendimento.** A TV da parede mostra as filas de que a cena fala. Na sexta da VPN, fica vermelha.

**A sala do Compasso.** O SGC e o Compasso lado a lado, e a madrugada em que a carga do histórico para em um registro quebrado.

### A direção da luz

Dá para controlar, sim. Antes ela se espalhava em volta da tela, até atrás dela. Agora sai pela frente: teclado, mesa, cadeira e um pouco do chão. A parede atrás dos monitores deixou de receber luz. A força continua parecida, e a barra vai de 0 a 200% se quiser testar.

### O que muda de um lugar para o outro

São 24 tipos de tela, em quatro momentos por lugar. Seguem a semana, a hora e o trabalho da equipe. Algumas ficam paradas, e tudo para quando aparece uma escolha.

No jogo, 53 fundos têm tela virada para você. Eu começaria pelos 27 mais usados. O trabalho maior é transformar o conteúdo das telas em imagens para o Ren’Py e marcar quem está sentado na frente. **Ainda não testei isso dentro do jogo.** O [relatório das telas](achados/rodada-7/telas-vivas.md) tem a lista.

## O celular do seu jeito

Faz sentido, sim. Dá para mudar a ordem, escolher os quatro da barra, guardar o que não usa e trocar o papel de parede.

*Telas para clicar na página, protótipo `celular7`.*

**Não são só aqueles sete.** Eles são os da história. Com os do aparelho e o da empresa, são 13 na Startup e na Saúde e 14 no Corporativo. A última tela mostra todos, semana a semana.

- **Ninguém é obrigado a arrumar.** Não dá ponto e a história não espera por isso.
- **Guardar não apaga.** Se a cena precisa de um app guardado, o botão da cena abre ele direto.
- **Os papéis de parede** são cenas e desenhos que você já viu naquela partida.
- **Vagas** fica o jogo inteiro, como você pediu: mostra a vaga que você escolheu e as outras duas. No fim, cada uma traz a pergunta que ela responderia.

Move com mouse, teclado, controle ou toque. As regras estão em [celular.md](achados/rodada-7/celular.md).

## O teste animado no jogo

Sim, entra. Primeiro alguém da equipe mostra, depois você faz.

*Telas para clicar na página, protótipo `teste7`.*

Antes de rodar, quem está mostrando pergunta o que você acha que vai acontecer. O palpite não vale nota: só aparece ao lado do resultado. Dá para parar, repetir, mudar a velocidade, pular ou ver sem movimento.

|Rota|Primeiro|Segundo|
|---|---|---|
|Startup|Semana 4: o café que entra duas vezes|Semana 6: excluir e cancelar|
|Saúde|Semana 6: a ficha com o nome em branco|Semana 7: a ficha que se perde e a que volta|
|Corporativo|Semana 6: três espaços no lugar da descrição|Semana 8: o Edson reabre pelo celular|

São dois por rota, para não virar rotina. Ele não aparece onde quem descobre o problema é você, como no plantão. Na prévia, desenhei um de cada rota.

## A Vó

O mamão saiu. Era uma piada com o mamoeiro dela, e só funcionava para quem já conhecia a história.

*Telas para clicar na página, protótipo `vo7`.*

São três fotos para escolher na primeira tela. Eu ficaria com a selfie torta: tem graça e parece foto que uma avó tiraria. Ela continua sendo só voz e foto no celular, sem entrar em cena.

- **Semana 2, sexta:** o áudio do mamoeiro, com a transcrição embaixo. Chega depois do trabalho.
- **Semana 3:** a ligação que você aprovou, com a foto nova.
- **Semana 8:** o recado, e agora dá para responder com uma de duas frases ou só um coração. Ela responde de volta. Não vale ponto.

### A voz dela

Fiz três, para você escolher.

Três amostras em `vozes/rodada-7/`: `wah`, `wbh` e `wch` são o áudio do mamoeiro; `xah`, `xbh` e `xch`, a ligação.

## A ficha que volta

A cena que faltava: na semana 7, você tira o cabo da rede no meio de uma consulta de teste.

*Telas para clicar na página, protótipo `ficha7`.*

O César faz o paciente, com respostas inventadas. A Dra. Nathalia digita. Você escolhe a hora de tirar o cabo. Quando a tela abre de novo, quase tudo está lá, e a última resposta voltou cortada. Ela pergunta só aquela de novo. O teste termina com uma folha dizendo o que o rascunho guarda e o que não guarda.

É a continuação do teste da manhã: na mesa da equipe tudo passou, e com uma pessoa falando apareceu o que faltava. Dura uns dois minutos e entra na sequência da Saúde. Se fosse opcional, parte das pessoas nunca veria cumprida a promessa da semana 2.

## A pausa das doutoras

Quando a Dra. Nathalia conta que perdeu tudo, dá para esperar em vez de perguntar.

*Telas para clicar na página, protótipo `pausa7`.*

Quem espera ouve a Dra. Nathalia contar que completou três respostas de cabeça. Quem pergunta segue a entrevista e não perde nenhum requisito. Com a Dra. Michelle, a mesma espera não rende nada: nem todo silêncio esconde alguma coisa. O sinal de continuar fica na tela o tempo todo.

## Onde eu parei

Uma tela só, como você escolheu, com a fala dentro.

*Telas para clicar na página, protótipo `parei7`.*

Quem volta no mesmo dia vê só o resumo. Quem volta depois de três dias vê também uma fala de alguém da equipe: a Emily, a Tainá ou a Valéria. Os textos já existem no jogo, no começo de cada semana. Dá para desligar ali mesmo.

## Dúvidas para você

O que eu não consigo decidir pela história.

### O estágio é pago?

Num dos recados a Vó pergunta “Pagam, né?”. Não achei a resposta no jogo, então por enquanto quem joga desconversa. 

### HAD e AUDIT em voz alta

As médicas citam as duas escalas. Como se fala? Eu diria HAD letra por letra e AUDIT como palavra, mas não tenho como confirmar.

### Quem senta onde na Saúde

O roteiro não diz. Nas telas, pus Emily e César à esquerda, Daiana, Mateus e Heitor ao fundo, Joseph, Robert e Lucas do lado da janela, e você no notebook. Os números dos painéis e os trechos de código também são invenção minha.

### O ByeByeFumo no celular

O GranaGo e o Compasso aparecem no celular desde a semana 1. O sistema da clínica é usado no computador. Eu poria desde a semana 1, como página do projeto, para as três rotas terem o mesmo começo.

### Três ideias para o celular

Nenhuma precisa de ícone novo e nenhuma é necessária. 

## O que resolvi sem perguntar

Se discordar de algum, escreva em qualquer comentário.

|O ponto|Como fica|
|---|---|
|O nome de quem joga nas falas gravadas|A voz não tem como dizer um nome que ela não conhece. Tirei de cinco falas das três cenas. Duas ficam só em texto.|
|O recado da Vó no Corporativo|Passa de quinta para segunda. O Compasso só entra no ar no sábado, então na quinta ela ainda não teria o que contar.|
|App com novidade sobe na tela|Não sobe mais. O aviso sobe e o app fica onde você deixou.|
|O Tocador chegava como “Recompensa disponível”|Chega como qualquer outro app: “Tocador, novo no celular”.|
|A arrumação do celular entre partidas|Continua a sua. Os apps e o papel de parede recomeçam com a história.|
|A mesma expressão em quatro pessoas|“Me tira o sono” era de Tainá, Vinícius, Otávio e Jorge. Vai ficar só com a Tainá. Já troquei a do Vinícius; as outras duas mudam na revisão das cenas deles.|

## Tudo o que já está aprovado

Nada das rodadas anteriores se perdeu. Cada item abre a página em que você votou. O texto do que vale hoje está no [registro de decisões](decisoes.md), e seus votos, com as suas palavras, em [votos.md](votos.md).

Jogar e aprender (15)
- [Plantão da GranaGo](rodada-3.html#plantao) J01, aprovado, R2 e R3
- [Uma tarde no balcão da clínica](rodada-3.html#balcao) J02, aprovado, R2 e R3
- [A semana acontece mesmo sem você](rodada-3.html#sabado) J03, aprovado, R2 a R4
- [Três empresas, um problema só](rodada-3.html#empresas) J04, aprovado, R2 e R3
- [Acertar precisa exigir leitura](rodada-3.html#leitura) J05, aprovado, R2 e R3
- [A Bia responde ao que você escreveu](rodada-3.html#bia) J06, aprovado, R2 a R4
- [Testar os números de perto](rodada-3.html#limite) J07, aprovado, R2 a R4
- [Desafio do Kauã](rodada-3.html#limite) J08, aprovado, R3
- [Comece fazendo, não ouvindo](rodada-3.html#comece) J09, aprovado, R2 a R4
- [Toque na palavra difícil](rodada-3.html#toque) J10, aprovado, R3
- [Por que terminou assim?](rodada-3.html#porque) J11, aprovado, R3 e R4
- [Ao pé da letra](rodada-4.html#letra4) J12, aprovado, R4
- [Por que isso está aqui?](rodada-4.html#porque4) J13, aprovado, R4
- [Passagem de bastão](rodada-5.html#bastao) J14, aprovado, R4 e R5
- [Bancada do GranaGo sem "Ideias da aula"](rodada-4.html#ajustes) J15, aprovado, R4

Celular, notebook e aplicativos (13)
- [Celular com ícones nas três rotas](rodada-4.html#celular4) C01, aprovado, R3 e R4
- [Mensagens familiares, com grupo da equipe](rodada-4.html#celular4) C02, aprovado, R3 e R4
- [Uma conversa só nos dois aparelhos](rodada-5.html#papo) C03, aprovado, R5
- [Mensagens que chegam sozinhas](rodada-5.html#papo) C04, aprovado, R4 e R5
- [Mapa em tela cheia](rodada-5.html#mapa) C05, aprovado, R4 e R5
- [O GranaGo no seu celular, com o Rafa](rodada-3.html#celular) C06, aprovado, R2 e R3
- Aplicativo que evolui C07, em ajuste, nesta página
- [O aplicativo da outra rota](rodada-5.html#vizinho) C08, aprovado, R4 e R5
- Outros aplicativos da história C09, em ajuste, nesta página
- [Notebook como mesa](rodada-4.html#notebook4) C10, aprovado, R4
- [O que vive em cada aparelho](rodada-5.html#perguntas) C11, decidido, R6
- [No lugar de uma rede social](rodada-5.html#rede) C12, aprovado, R5
- [Aonde eu vou agora?](rodada-3.html#aonde) C13, aprovado, R3

Telas e identidade (5)
- [Uma cara por empresa](rodada-4.html#marca4) T01, aprovado, R3 e R4
- [Telas do sistema com a cara do jogo](rodada-3.html#cara) T02, aprovado, R3
- [Desligar voz e movimento](rodada-4.html#prefs4) T03, aprovado, R4
- [Carregar que explica](rodada-3.html#volta) T04, aprovado, R2 e R3
- Onde eu parei T05, em ajuste, nesta página

Movimento (7)
- [Oito cenas vivas](rodada-4.html#vivas) M01, aprovado, R4
- [Seis chegadas](rodada-6.html#chegadas) M02, aprovado, R5 e R6
- [Doze momentos da história](rodada-4.html#momentos) M03, aprovado, R4
- [Próximos lugares](rodada-5.html#onde) M04, direção pedida na R4; a lista não foi votada
- Sinais que ele quer ver M05, em ajuste, nesta página
- [Quando para](rodada-5.html#onde) M06, aprovado, R4
- [O que não fazer](rodada-5.html#onde) M07, aprovado, R4

Voz (4)
- [Voz em cenas importantes das três rotas](rodada-3.html#voz) V01, aprovado, R2 a R4
- Programa de voz V02, em ajuste, nesta página
- [A ligação inteira](rodada-4.html#ligacao4) V03, aprovado, R4
- [Ordem de gravação](rodada-4.html#voz) V04, decidido por mim a pedido dele, R4

História e texto (11)
- [A blusa no lugar da terceira manga](rodada-5.html#blusa) H01, aprovado, R5
- [Onze falas com IA](rodada-5.html#ias) H02, aprovado, R5
- Pausas H03, em ajuste, nesta página
- Ligação para casa H04, em ajuste, nesta página
- [Curta do estágio](rodada-6.html#curta) H05, aprovado, R6
- [Livro do estágio](rodada-5.html#frases) H06, aprovado, R4 e R5
- [Tem exceção?](rodada-5.html#volta) H07, aprovado, R5
- [Tocar nas coisas do quarto](rodada-5.html#volta) H08, aprovado, R5
- [Print com o dedo](rodada-5.html#volta) H09, aprovado, R5
- Revisão de chavões e localização H10, em ajuste, nesta página
- A ficha que volta H11, em ajuste, nesta página

Defeitos (1)
- [Doze defeitos, D1 a D12](rodada-3.html#defeitos) D00, aprovado, R2 e R3

Entrega (4)
- [Versão leve e versão completa](rodada-4.html#versoes) E01, aprovado, R4 ("Depois" na R3)
- [Créditos com a origem de arte e voz](rodada-5.html#fechado) E02, aprovado, R4
- [Guias dos agentes](rodada-4.html#kit) E03, feito, R4
- [Voz em inglês](rodada-5.html#fechado) E04, guardado, R4

## O plano da implementação

Cinco etapas. No fim de cada uma, o jogo continua inteiro e você pode jogar.

|Etapa|O que entra|O que você vai ver|
|---|---|---|
|0. Base e defeitos|O que o jogo precisa guardar a mais e os 12 defeitos.|Quase nada muda, só deixa de falhar.|
|1. O que se vê e se lê|Movimento, telas do sistema, falas e bancadas.|As chegadas, a cara de cada empresa e o texto novo.|
|2. Celular e notebook|Mensagens nos dois, mapa e aplicativos.|O celular novo, usado durante a história.|
|3. O que se joga|Plantão, balcão, bastão, ligação, curta e o resto.|As cenas novas das três rotas.|
|4. Voz e entrega|Gravação, versão leve e completa, créditos.|O jogo pronto para publicar.|

Cada parte tem quem faz, quem revisa, quais arquivos pode mexer, quais testes rodam e como voltar atrás. A voz fica por último porque precisa do texto fechado. O documento está em [evolucao-implementacao.md](../plans/2026-12-29-evolucao-implementacao.md), com o [mapa técnico](achados/rodada-6/mapa-tecnico.md) de onde cada coisa entra no código.

## Posso começar?

Se quiser, a implementação pode começar com o que já está aprovado, e o que você ajustar aqui entra na etapa certa.
