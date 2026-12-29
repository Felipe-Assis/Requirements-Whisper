# Propostas da décima rodada, 29/12/2026

Mesmo conteúdo da [página](index.html), em texto. Nada foi implementado no jogo.


## Falas que terminam como gente termina

Esta rodada trata do que você marcou na nona: entonação, sete vozes e os dois joguinhos. O resto já está aprovado e no plano. **Nada foi mudado no jogo.**

|Você apontou|O que fiz|
|---|---|
|Frases que terminam no mesmo tom do meio|Medi as falas que você marcou como ruins: a voz quase não desce no ponto final. Agora o programa confere como cada frase termina e grava de novo quando termina reto.|
|Vírgulas demais|**Na tela, a vírgula fica.** Só o texto enviado para a voz muda, com a pontuação de quem fala. Veja como.|
|Perguntas e exclamações fracas|Refiz as gravações de referência com perguntas e exclamações de verdade. A voz de cada fala copia o jeito dessa gravação.|
|Finais cortados|Havia um erro meu: o programa aparava até um quarto de segundo do fim da última sílaba. Era parte do “termina de forma abrupta”. Corrigido.|
|Renato, Danilo, Bento, Rafa, Joseph, Robert e Davi|Vozes novas ou ajustadas, para você ouvir ao lado das antigas.|
|Garotos da copa formais|Reescrevi as 301 falas de Danilo, Bento, Renato e Tomás, mais soltas, e gravei a cena de novo.|
|Frescobol com mais eventos|Cinco momentos, do começo da manhã ao pôr do sol.|
|Os pães do Xô, Pombo!|Tinham três funções e confundiam. Agora têm uma, e há mesas com e sem pão.|
|Joice e os jogos|Quatro interações opcionais.|
|Jorge descobre quem é a TIA NEIDE|Na semana 8, às 4h15.|

## A entonação

Três causas, três consertos.

- **A vírgula virava pausa e subida de tom.** A tela continua escrita do mesmo jeito. O programa recebe outra pontuação, sem trocar nenhuma palavra.
- **As marcas de emoção achatavam a voz.** Eu pedia “contente” ou “surpresa” a cada frase. Tirei as marcas: nas mesmas falas, a melodia abriu mais e o final desceu mais.
- **A escolha da gravação não olhava o final.** Agora ela dá nota para a queda no ponto, a força na exclamação e a subida na pergunta. Fala com nota baixa volta para a fila até três vezes.

|Na tela|Para a voz|
|---|---|
|Ih, semana passada mesmo!|Ih semana passada mesmo!|
|Só que o Pingo, coitado, sumiu.|Só que o Pingo coitado sumiu.|
|Preenchendo o histórico, e o sistema travou!|Preenchendo o histórico. E o sistema travou!|
|São paciente, consulta, exame e retorno.|Fica igual: aqui a vírgula separa uma lista.|

As falas estão na página, com botão para ouvir. Os arquivos ficam em `vozes/rodada-10/`.

Nas sete falas das doutoras e da Bia, a nota média de entonação foi de 0,68 para 0,90, numa escala de 0 a 1. A s1 e a s3 ficaram praticamente iguais. **Eu não ouço áudio: isto é medida, não opinião.**

## As vozes trocadas

Cada botão toca a apresentação da pessoa.

As falas estão na página, com botão para ouvir. Os arquivos ficam em `vozes/rodada-10/`.

### Em cena

As falas estão na página, com botão para ouvir. Os arquivos ficam em `vozes/rodada-10/`.

## Os garotos da copa

Texto e voz novos: três amigos num campo, não três fiscais.

As falas estão na página, com botão para ouvir. Os arquivos ficam em `vozes/rodada-10/`.

|Antes|Agora|
|---|---|
|O campo, infelizmente, não veio junto.|Pior que o campo não veio junto!|
|Eu chamaria de teste.|Isso aí tem nome, pô. É teste!|
|Aí você está cortando quase todo meu material.|Pô, aí acabou a transmissão!|

As 301 falas, lado a lado, estão em [copa-e-periferia.md](achados/rodada-10/copa-e-periferia.md). A periferia aparece no ritmo e em gírias comuns, como “pô” e “tu”. Ninguém erra português por piada.

## Como gerar mais falas

Você pediu uma pasta em docs. É a [docs/vozes](../vozes/README.md).

- **Uma gravação e uma ficha por pessoa**: como soa, o que evitar e de onde a voz veio.
- **O programa**, com a nova regra de pontuação e de final de frase.
- **O passo a passo** para gravar uma fala nova, trocar uma voz ou criar outra.

## Frescobol, com cinco momentos

A rodada continua com 75 segundos. Agora ela atravessa um dia de praia.

|Momento|O que muda|
|---|---|
|Manhã calma|A bola cai perto. Serve para pegar o jeito.|
|Vento|Entorta a bola e vira de lado no meio do momento.|
|Maré alta|A água sobe, o espaço encurta e a bola chega antes.|
|Praia cheia|Passam o caramelo, o vendedor de mate e a boia. A bola que toca neles muda de rumo e vale 25.|
|Pôr do sol|Bola alta e lenta. Cada troca vale o dobro.|

Os três do meio trocam de ordem a cada rodada. Na tela 3 você escolhe um momento e começa por ele, só para testar.

*Telas para clicar na página, protótipo `frescobol10`.*

## Xô, Pombo!, com e sem pão

O pão era alvo, escudo e ponto ao mesmo tempo. Agora é só o que os pombos querem.

|Mesa|O que os pombos querem|
|---|---|
|1. Pão na chapa|Quatro pães. Ensina a regra.|
|2. Mesa sem pão|Colher, chave, óculos e açúcar.|
|3. Revoada|Nada. Três bandos atravessam a tela, sem nada a perder.|
|4. O Síndico|Dois pães. O pombo-chefe vem de guarda-chuva.|
|5. O último pão|Um pão só, e todos atrás dele.|

Uma seta mostra o que eles querem, e o pombo sobe com o pedaço no bico. **Molhou no caminho, ele devolve.** Se levarem tudo, a rodada não acaba: vem outra mesa.

*Telas para clicar na página, protótipo `pombo10`.*

## A Joice e os jogos

Tudo opcional, com escolha de resposta. Quem não joga não perde nada.

|Quando|O que acontece|
|---|---|
|Semana 4, no campus|Ela pega o Cabe Mais Um, faz uma pilha e para no meio, porque ficou bonita.|
|Semana 5, na chuva|Um pombo de verdade pousa na janela. Quem joga ganha uma resposta a mais.|
|Semana 7, por mensagem|Ela chama para uma partida de Frescobol enquanto a cola seca.|
|Num encontro|Confessa que parou a pilha porque ia cair.|

As falas estão na página, com botão para ouvir. Os arquivos ficam em `vozes/rodada-10/`.

*Telas para clicar na página, protótipo `jogos10`.*

Ela não tem recorde. As conversas completas estão em [joice-e-jogos.md](achados/rodada-10/joice-e-jogos.md).

## O Jorge descobre a TIA NEIDE

Quem entrega a Ingrid é o rigor dela mesma: ela registra tudo, até o visto que deu dois minutos depois do recorde.

As falas estão na página, com botão para ouvir. Os arquivos ficam em `vozes/rodada-10/`.

Logo depois vem a fala que você já aprovou: “Vão para casa, que eu e a Tia Neide cuidamos do resto”. Ela passa a ter dois sentidos sem mudar uma palavra.

## Dúvidas para você

São quatro, rápidas.

### Quem vê a cena da TIA NEIDE?

Ela explica o jogo na primeira fala, então funciona para todo mundo do Corporativo.

### As gírias da copa e do Bento

Usei “os cara”, “foi vinte minutos” e “tu”, com cuidado para não virar caricatura.

### O Bento

Para soar mais jovem, usei de 25 a 32 anos. A história não diz a idade nem o bairro.

### Arquivos de outras sessões

Há mudanças que não fiz, como docs/restricoes-e-decisoes.md, que o CLAUDE.md cita, e imagens soltas na raiz. Não mexi nelas. O arquivo citado precisa estar no Git para os agentes lerem.

### Detalhes novos na história

- O visto da Ingrid às 23h12, dois minutos depois do recorde.
- A Joice baixa o Frescobol e vira uma das duplas possíveis.

O Robert ficou como “Quase”, sem motivo escrito. Deixei a voz mais viva e com final firme. Se não era isso, me diga na lista das vozes. A Vó e as ligações ficaram sem resposta; mantive como estavam.

## O que resolvi sem perguntar

Se discordar de algum, escreva em qualquer comentário.

|O ponto|Como fica|
|---|---|
|Michelle|A voz nova de médica virou a oficial. A antiga ficou guardada.|
|Renato|Mesmo jeito de falar dos amigos, sem sotaque e sem piada com o sobrenome.|
|Recordes dos jogos|Não mudaram. Simulei 300 partidas de cada jeito, e os números continuam justos.|
|Começar por uma fase|Só existe nesta prévia, e não conta no recorde.|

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

Celular, notebook e aplicativos (17)
- [Celular com ícones nas três rotas](rodada-4.html#celular4) C01, aprovado, R3 e R4
- [Mensagens familiares, com grupo da equipe](rodada-4.html#celular4) C02, aprovado, R3 e R4
- [Uma conversa só nos dois aparelhos](rodada-5.html#papo) C03, aprovado, R5
- [Mensagens que chegam sozinhas](rodada-5.html#papo) C04, aprovado, R4 e R5
- [Mapa em tela cheia](rodada-5.html#mapa) C05, aprovado, R4 e R5
- [O GranaGo no seu celular, com o Rafa](rodada-3.html#celular) C06, aprovado, R2 e R3
- [Aplicativo que evolui](rodada-7.html#teste) C07, aprovado, R6 e R7
- [O aplicativo da outra rota](rodada-5.html#vizinho) C08, aprovado, R4 e R5
- [Outros aplicativos da história](rodada-8.html#celular) C09, aprovado, R7 e R8
- [Notebook como mesa](rodada-4.html#notebook4) C10, aprovado, R4
- [O que vive em cada aparelho](rodada-5.html#perguntas) C11, decidido, R6
- [No lugar de uma rede social](rodada-5.html#rede) C12, aprovado, R5
- [Aonde eu vou agora?](rodada-3.html#aonde) C13, aprovado, R3
- [Câmera em Fotos](rodada-8.html#camera) C14, aprovada, R7 e R8
- [Joguinho Cabe Mais Um](rodada-8.html#joguinho) C15, aprovado, R8 ("Gostei muito mesmo")
- [Tempo do jogo em uma tabela](rodada-8.html#celular) C16, aprovado, R7 e R8
- Joguinhos: Frescobol, Xô, Pombo! e recordes dos outros C17, para votar nesta página

Telas e identidade (5)
- [Uma cara por empresa](rodada-4.html#marca4) T01, aprovado, R3 e R4
- [Telas do sistema com a cara do jogo](rodada-3.html#cara) T02, aprovado, R3
- [Desligar voz e movimento](rodada-4.html#prefs4) T03, aprovado, R4
- [Carregar que explica](rodada-3.html#volta) T04, aprovado, R2 e R3
- [Onde eu parei](rodada-7.html#parei) T05, aprovado, R5, R6 e R7

Movimento (7)
- [Oito cenas vivas](rodada-4.html#vivas) M01, aprovado, R4
- [Seis chegadas](rodada-6.html#chegadas) M02, aprovado, R5 e R6
- [Doze momentos da história](rodada-4.html#momentos) M03, aprovado, R4
- [Próximos lugares](rodada-5.html#onde) M04, direção pedida na R4; a lista não foi votada
- [Sinais que ele quer ver](rodada-7.html#telas) M05, aprovado, R6 e R7
- [Quando para](rodada-5.html#onde) M06, aprovado, R4
- [O que não fazer](rodada-5.html#onde) M07, aprovado, R4

Voz (5)
- [Voz no jogo inteiro, começando pelas cenas importantes](rodada-3.html#voz) V01, aprovado, R2 a R8
- Programa de voz V02, para votar nesta página
- [A ligação inteira](rodada-4.html#ligacao4) V03, aprovado, R4
- [Ordem de gravação](rodada-4.html#voz) V04, decidido por mim a pedido dele, R4
- Uma gravação matriz por pessoa e o jeito de recriar as vozes V05, para votar nesta página

História e texto (13)
- [A blusa no lugar da terceira manga](rodada-5.html#blusa) H01, aprovado, R5
- [Onze falas com IA](rodada-5.html#ias) H02, aprovado, R5
- [Pausas](rodada-7.html#pausa) H03, aprovado, R4 a R7
- [Ligação para casa](rodada-9.html#vo) H04, aprovado, R7 e R8; a voz com mais afeto foi mostrada na R9 e ficou sem comentário
- [Curta do estágio](rodada-6.html#curta) H05, aprovado, R6
- [Livro do estágio](rodada-5.html#frases) H06, aprovado, R4 e R5
- [Tem exceção?](rodada-5.html#volta) H07, aprovado, R5
- [Tocar nas coisas do quarto](rodada-5.html#volta) H08, aprovado, R5
- [Print com o dedo](rodada-5.html#volta) H09, aprovado, R5
- [Revisão de chavões e localização](rodada-8.html#falas) H10, aprovado, R5 a R8, com as falas do jogo inteiro; a quantidade de exclamações está boa
- [A ficha que volta](rodada-7.html#ficha) H11, aprovado, R7
- [Ligações de outras pessoas](rodada-9.html#vo) H12, aprovadas, R8; as vozes refeitas foram mostradas na R9 e ficaram sem comentário
- [O que não fechava na história](rodada-8.html#historia) H13, aprovado, R8 ("Pode usar todos")

Defeitos (1)
- [Doze defeitos, D1 a D12](rodada-3.html#defeitos) D00, aprovado, R2 e R3

Entrega (4)
- [Versão leve e versão completa](rodada-4.html#versoes) E01, aprovado, R4 ("Depois" na R3)
- [Créditos com a origem de arte e voz](rodada-5.html#fechado) E02, aprovado, R4
- [Guias dos agentes](rodada-4.html#kit) E03, feito, R4
- [Voz em inglês](rodada-5.html#fechado) E04, guardado, R4

## O plano da execução

Está pronto para ser executado com GPT-6.3-Astra e Claude, quando você mandar.

|Onda|O que entra|
|---|---|
|0. Base|O que o jogo precisa guardar a mais, os 12 defeitos e o quadro das bancadas.|
|1. O que se vê e se lê|Movimento, telas do sistema e as falas novas.|
|2. Celular e notebook|Mensagens, mapa, aplicativos e os três joguinhos.|
|3. O que se joga|Plantão, balcão, bastão, curta e ligações.|
|4. Voz e entrega|Gravação do elenco, versão leve e completa, créditos.|

- **O Astra abre a execução**, com o diagnóstico da base, e cuida do que cruza várias partes. O Claude cuida de telas, texto e jornada. Quem revisa nunca é quem fez.
- **O Astra já leu o plano contra o código** e achou problemas de verdade: testes que o plano citava e não existiam e um passo no arquivo errado. Estão corrigidos.
- **O primeiro lote são três frentes**, com arquivos separados e uma cópia de segurança antes.

O documento: [evolucao-implementacao.md](../plans/2026-12-29-evolucao-implementacao.md). A conferência: [revisao-do-plano.md](achados/rodada-10/revisao-do-plano.md).

## Posso começar?

Nada nesta página segura as duas primeiras ondas. A voz é a última.
