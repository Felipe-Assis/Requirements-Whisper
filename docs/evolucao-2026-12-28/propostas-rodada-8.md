# Propostas da oitava rodada, 29/12/2026

Mesmo conteúdo da [página](index.html), em texto. Nada foi implementado no jogo.


## Voz com mais força, gente ligando e um celular com vida

Esta rodada refaz as vozes com o que você apontou, leva as falas novas para o jogo inteiro e abre três coisas no celular: câmera, joguinho e ligações. **Nada foi mudado no jogo.**

|Você perguntou|Resposta|
|---|---|
|Dá para ter mais força no “Égua!”, nas perguntas e no “né”?|Dá. Achei onde a força se perdia e refiz as 17 falas.|
|Michelle e Nathalia ficaram parecidas?|Ficaram, e a medida confirma. Fiz uma voz nova para a Michelle, mais madura.|
|Pode expandir as falas para o jogo todo?|Já fiz: passei pelas 5.572 falas, com revisão.|
|A história justifica outros aplicativos?|Alguns, sim. Veja quais entram e quais ficariam forçados.|
|Uma câmera que tira foto da cena faz sentido?|Faz. Dá para usar aqui na página, com filtro e legenda.|
|E um joguinho, com alguém que goste dele?|Dá para jogar aqui. As conversas mudam com o seu nível.|
|O quadro de novidades pode sumir?|Some depois que você vê.|
|Outras pessoas podem ligar?|São onze ligações, até cinco por partida, uma diferente da outra.|
|A voz da Vó pode ser de idosa?|Refiz do zero. As antigas soavam como 27 a 45 anos. O texto também é novo.|

## As vozes, com mais força

A H continua sendo a base. Mudei só o que você apontou.

A força se perdia porque uma direção só valia para a frase inteira. Agora cada pedaço tem a sua: “Égua!” sai alto, o resto volta ao normal, e o “né?” é dito como pergunta. São duas versões:

- **J** é a mais equilibrada.
- **K** é a mais viva, com a palavra de impacto um pouco mais alta ainda.

|O que medi|H de antes|J|K|
|---|---|---|---|
|“Égua”, “Ué”, “Ih”, “Perdi tudo” e “Então”: quanto a voz sobe|4,6 semitons|8,6 semitons|8,5 semitons|
|As mesmas: quanto ficam mais fortes que o resto|1,0 dB|1,8 dB|3,3 dB|
|Final com “né?”: quanto a voz sobe|2,0 semitons|2,3 semitons|3,2 semitons|
|Todas as falas: variação da entonação|4,2 semitons|4,6 semitons|4,8 semitons|

São medidas do computador. **Eu não consigo ouvir; quem decide é você.**

### Michelle e Nathalia

Você tinha razão: a semelhança medida entre as duas era de 89%. Deixar a voz da Michelle mais grave muda pouco: 86%. Uma voz nova, mais madura, separa de verdade: 70%. **Eu ficaria com a voz nova**, que está na K. A Nathalia continua a mesma.

As falas estão na página, com botão para ouvir. Os arquivos ficam em `vozes/rodada-8/`, e a H de antes em `vozes/rodada-7/`.

### As vozes das pessoas mais velhas

Medi também a idade que cada voz aparenta. As pessoas mais velhas do elenco soam com cerca de 30 anos: Dona Nair, Neusa, Dora e Celina. O Jorge, que está para se aposentar, soa com menos de 40. Fiz um teste com ele, na ligação do bolso:

Jorge como estáJorge mais velho

Os detalhes e as fontes estão em [voz.md](achados/rodada-8/voz.md). A licença do Higgs é para pesquisa e uso sem fim comercial, com crédito visível à Boson AI.

## As falas do jogo inteiro

Como você quer voz em tudo, passei por todas as cenas.

|Quem|Hoje|Proposta|
|---|---|---|
|Joseph|Esse código tá rodando, mas falta clareza. Se eu não entender, ninguém mais vai!|Rodar, roda. Mas não dá pra entender. E se eu não entendo, quem é que vai?|
|Robert|Temos um time competente, mas recomendo cautela para não sermos reativos demais.|O time é bom, eu confio. Só não quero a gente vivendo de apagar incêndio.|
|Daiana|Testes de integração pegam erros na comunicação entre módulos, como falhas na exportação de relatórios ou notificações não entregues. Boa escolha!|Boa escolha! Aqui a gente pega o erro na conversa entre os módulos: o relatório que não exporta, a notificação que não chega.|
|Seu Ademar|Tiraram a placa para pintar o muro. Fiquei segurando. Um moço perguntou se eu era o endereço.|Tiraram a placa pra pintar o muro e eu fiquei segurando. Aí passou um moço e perguntou se eu era o endereço!|
|Joice|Um homem discutia com um saco de pão que não abria. Eu estava torcendo pelo pão.|Eu vi um homem brigando com um saco de pão que não abria. E eu torcendo pelo pão!|
|Bia|Tipo assim, ela mandou eu cortar o ônibus. Égua, e eu vou como?|Égua, ela mandou eu cortar o ônibus! E eu vou como?|

Das 5.572 falas de personagem, **4.554 ganharam texto novo**. Boa parte das mudanças é pequena, como “estou” que vira “tô”. As outras 1.018 já estavam boas. [Veja todas lado a lado](achados/rodada-8/falas/falas-lado-a-lado.html), com busca por pessoa ou palavra.

|O que mudou|Hoje|Proposta|
|---|---|---|
|Falas com “tá”, “tô” ou “tava”|150|683|
|Falas com “pra” ou “pro”|232|mais de 1.000|
|Três frases curtas seguidas, que travam a voz|38|9|
|Falas com exclamação|497|quase 1.200|
|Falas com “né”|44|74|
|Falas com o nome de quem joga, que a voz não sabe dizer|273|11, em mensagem escrita ou apresentação|

**Quem escreveu não foi quem revisou.** A revisão leu tudo de novo e corrigiu 103 falas. O erro mais comum era soltar a frase e perder o que a cena ensina, como o termo “especificação” ou “métrica certa”. Li as 103 uma por uma e mudei três.

**Meu receio é a exclamação.** Mais que dobrou, porque você pediu força. No papel está bom, mas só ouvindo dá para saber se cansa. Se cansar, é o primeiro lugar em que eu corto.

## O que não fechava na história

Ler tudo de uma vez mostrou contradições pequenas. São 31, e já escrevi um conserto para cada uma.

|O que não fecha|Conserto|
|---|---|
|Calouros testam o app na semana 6, mas só chegam na 8.|São “estudantes do primeiro ano”.|
|A central fecha de madrugada e também atende sempre.|Atende sempre. De madrugada fica mais vazia.|
|A Neusa tem doze anos de casa e já trabalhava lá por volta de 2008.|“Há quase vinte anos.”|
|A Lorena separa 37 mensagens, e os grupos somam 32.|“E cinco são elogio, que eu guardei.”|
|O Vinícius pergunta “se recebesse bolsa”, e o estágio tem bolsa.|“E você, com a sua bolsa do estágio, ia usar?”|

A lista completa, com as linhas, está em [incoerencias.md](achados/rodada-8/incoerencias.md). Descobri também que o jogo diz de onde é a Lorena: Campina Grande. Isso passa a valer para o sotaque dela.

## O celular

As três ideias que você marcou entram: câmera, tempo e chamadas recentes. Para o resto, procurei no jogo cenas que justificassem cada aplicativo. Foram vinte ideias.

|Ideia|Onde fica|A cena que pede|
|---|---|---|
|Joguinho|Ícone novo|O Rafa manda o link na semana 3|
|Câmera e leitor de código|Dentro de Fotos|A foto da equipe; a plaquinha do Pingo|
|Tempo de hoje|Embaixo da hora|A previsão que a Joice comenta|
|Receitas e lista de compras|Dentro de Notas|A sopa, a feira e o jantar|
|Lembrete, cineclube e feira|Dentro da Agenda|O varal e os favores com dia marcado|
|Quanto demora o ônibus|Dentro do Mapa|O ponto, na semana 2|
|Banco, academia, biblioteca, bandejão, tradutor, passos e outros|Ficam fora|Não têm cena que peça, ou estragariam a graça de uma que já existe|

**Em ícones, é quase tudo o que cabe:** com o joguinho, a tela inicial chega a 14, ou 15 no Corporativo. O resto cresce por dentro dos que já existem.

*Telas para clicar na página, protótipo `celular8`.*

- **O quadro de novidades some** quando você toca em “Já vi”, abre o aviso ou guarda o celular. Avisos guarda tudo, e um aviso com dia e hora vai também para a Agenda.
- **O tempo passa a ter uma tabela só.** Hoje cada cena chove por conta própria. Com ela, o celular avisa “chuva à noite” no dia em que ficar até tarde faz você se molhar.
- **O ByeByeFumo está lá desde a semana 1**, como página do projeto. No começo ela diz “Pronto para usar: nada ainda”.

## A câmera

Aponte, escolha o filtro e tire. A foto sai sem caixa de diálogo, sem menu e sem relógio.

*Telas para clicar na página, protótipo `camera8`.*

- **Seis filtros**, que dá para trocar depois, e legenda, se quiser.
- **Você pode mostrar a foto a quem está nela.** A pessoa comenta o que vê, e a foto volta mais tarde: o Davi põe a dele no perfil.
- **Alguns lugares não deixam.** No consultório com ficha aberta, o botão diz por quê.

O álbum guarda 24 fotos. Falta testar no Ren’Py se dá para gravar em um formato leve. Se não der, são 12.

## O joguinho: Cabe Mais Um

Empilhe a louça da república antes que a visita chegue. Dá para jogar aqui.

*Telas para clicar na página, protótipo `joguinho8`.*

- **Uma rodada dura 75 segundos**, com um botão só. No modo Sem pressa não há relógio.
- **São cinco níveis**, de “Deixa de molho” a “Lenda do escorredor”. O nível nunca desce.
- **Quem gosta é o Rafa**, que aparece nas três rotas e já vive às voltas com a pia. Cada nível abre uma conversa, inclusive para quem joga mal e para quem nunca jogou.
- **Ele diz que fez 720 pontos.** Passe disso e ele conta uma coisa.

Porque acaba. A louça daqui não acaba nunca, já reparou?Os pontos de cada nível vieram de jogadores simulados. Ninguém de verdade jogou ainda: **me conte até onde você chegou.**

## As ligações

Cada ligação existe porque, naquela hora, mensagem não servia.

*Telas para clicar na página, protótipo `ligacoes8`.*

|Rota|Quem|Semana|O que é|
|---|---|---|---|
|Todas|Rafa|5|Saiu sem chave e sem celular e liga da padaria, de um número desconhecido.|
|Startup|Lorena|4|Pede gelo, com música alta. Dura segundos.|
|Startup|Davi|6|Sábado, 7h20, no ônibus. Cai no túnel, e você liga de volta.|
|Startup|Vinícius|7|Acha que está falando com a mãe.|
|Saúde|Heitor|4|Quer saber se o guarda-chuva é seu. Catorze segundos.|
|Saúde|César|6|Um trote de trabalho: ensaia o paciente em você.|
|Saúde|Sônia|7|Você liga para ela no viva-voz, com o risoto no fogo.|
|Corporativo|Jorge|4|O celular discou no bolso, enquanto ele dava boa noite ao servidor.|
|Corporativo|Edson|7|Atende no meio do saguão, em silêncio, com ele gritando de alegria.|
|Corporativo|Ingrid|8|Liga na véspera para ver se você está dormindo. O certo é não atender.|

- **São até cinco por partida**, contando a da Vó, e nunca duas no mesmo dia.
- **“Agora não” sempre pode.** Ninguém cobra, não tem contagem de tempo e a história anda igual.
- **Quase todas voltam depois.** Quem ouve o Davi no sábado reconhece o defeito que a Lorena acha na semana seguinte.
- **Chamadas recentes** fica dentro de Contatos, com recebida, feita ou perdida escrito.

Os roteiros completos estão em [ligacoes.md](achados/rodada-8/ligacoes.md). Gravei um trecho de quatro delas:

As falas estão na página, com botão para ouvir. Os arquivos ficam em `vozes/rodada-8/`, e a H de antes em `vozes/rodada-7/`.

## A Vó

A foto é a que você escolheu, o autorretrato torto. A voz e o áudio são novos.

### O áudio, reescrito

Ela grava no quintal e se corrige porque acha outra folha enquanto fala:

Oi, é a vó. Tô aqui no quintal. Sabe o mamoeiro que o vento quebrou? Soltou folha! Uma só. Não, duas, tem outra aqui atrás! Bom, vou entrar que tá ventando. Um beijo.Na ligação, a situação e as respostas são as que você aprovou. Mudou o jeito de ela falar. E, quando a vizinha pergunta se te pagam, agora dá para responder: “Pagam, vó. Tem bolsa todo mês.”

### As vozes

Um programa que estima idade dizia que as três de antes soavam como 27, 40 e 45 anos. Pedi vozes de mulher idosa, gerei trinta e fiquei com as três que melhor soam assim. É uma estimativa: serve para comparar, não para provar.

As falas estão na página, com botão para ouvir. Os arquivos ficam em `vozes/rodada-8/`, e a H de antes em `vozes/rodada-7/`.

## Dúvidas para você

São três. As outras estão junto de cada assunto.

### O telefone vibra ou toca?

Hoje ele só vibra. Eu manteria assim, com a opção de tocar em Preferências. 

### Escutar o Jorge sem ele saber

Na ligação do bolso, dá para ouvir ele dando boa noite ao servidor. Desligar é a primeira opção, e a conversa não fica guardada. 

### Joguinho no trabalho

Ele pode abrir lá também, gastando o tempo de uma pausa. 

## O que resolvi sem perguntar

Se discordar de algum, escreva em qualquer comentário.

|O ponto|Como fica|
|---|---|
|A luz das telas|Fica em 150%, como você pediu. Vale para as telas aprovadas na sétima rodada.|
|HAD e AUDIT|Ditas como palavra. Na tela continuam em maiúsculas.|
|A bolsa|Entra uma linha na vaga, “Estágio com bolsa”, nas três rotas, e na conversa com a Vó.|
|O nome de quem joga|Sai das falas gravadas. Fica nas mensagens escritas e em seis apresentações, em que só o texto aparece.|
|O que as pessoas mais velhas dizem|Continua igual. O que muda é a voz: medi que quase todas soam mais jovens do que são. Veja no fim da parte de voz.|

### As telas com a luz em 150%

É a mesma prévia da rodada passada, agora com a força que você escolheu.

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

Celular, notebook e aplicativos (16)
- [Celular com ícones nas três rotas](rodada-4.html#celular4) C01, aprovado, R3 e R4
- [Mensagens familiares, com grupo da equipe](rodada-4.html#celular4) C02, aprovado, R3 e R4
- [Uma conversa só nos dois aparelhos](rodada-5.html#papo) C03, aprovado, R5
- [Mensagens que chegam sozinhas](rodada-5.html#papo) C04, aprovado, R4 e R5
- [Mapa em tela cheia](rodada-5.html#mapa) C05, aprovado, R4 e R5
- [O GranaGo no seu celular, com o Rafa](rodada-3.html#celular) C06, aprovado, R2 e R3
- [Aplicativo que evolui](rodada-7.html#teste) C07, aprovado, R6 e R7
- [O aplicativo da outra rota](rodada-5.html#vizinho) C08, aprovado, R4 e R5
- Outros aplicativos da história C09, para votar nesta página
- [Notebook como mesa](rodada-4.html#notebook4) C10, aprovado, R4
- [O que vive em cada aparelho](rodada-5.html#perguntas) C11, decidido, R6
- [No lugar de uma rede social](rodada-5.html#rede) C12, aprovado, R5
- [Aonde eu vou agora?](rodada-3.html#aonde) C13, aprovado, R3
- Câmera em Fotos C14, para votar nesta página
- Joguinho Cabe Mais Um C15, para votar nesta página
- Tempo do jogo em uma tabela C16, para votar nesta página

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

Voz (4)
- [Voz em cenas importantes das três rotas](rodada-3.html#voz) V01, aprovado, R2 a R4
- Programa de voz V02, para votar nesta página
- [A ligação inteira](rodada-4.html#ligacao4) V03, aprovado, R4
- [Ordem de gravação](rodada-4.html#voz) V04, decidido por mim a pedido dele, R4

História e texto (13)
- [A blusa no lugar da terceira manga](rodada-5.html#blusa) H01, aprovado, R5
- [Onze falas com IA](rodada-5.html#ias) H02, aprovado, R5
- [Pausas](rodada-7.html#pausa) H03, aprovado, R4 a R7
- Ligação para casa H04, para votar nesta página
- [Curta do estágio](rodada-6.html#curta) H05, aprovado, R6
- [Livro do estágio](rodada-5.html#frases) H06, aprovado, R4 e R5
- [Tem exceção?](rodada-5.html#volta) H07, aprovado, R5
- [Tocar nas coisas do quarto](rodada-5.html#volta) H08, aprovado, R5
- [Print com o dedo](rodada-5.html#volta) H09, aprovado, R5
- Revisão de chavões e localização H10, para votar nesta página
- [A ficha que volta](rodada-7.html#ficha) H11, aprovado, R7
- Ligações de outras pessoas H12, para votar nesta página
- O que não fechava na história H13, para votar nesta página

Defeitos (1)
- [Doze defeitos, D1 a D12](rodada-3.html#defeitos) D00, aprovado, R2 e R3

Entrega (4)
- [Versão leve e versão completa](rodada-4.html#versoes) E01, aprovado, R4 ("Depois" na R3)
- [Créditos com a origem de arte e voz](rodada-5.html#fechado) E02, aprovado, R4
- [Guias dos agentes](rodada-4.html#kit) E03, feito, R4
- [Voz em inglês](rodada-5.html#fechado) E04, guardado, R4

## O plano da implementação

As cinco etapas continuam. No fim de cada uma, o jogo está inteiro e você pode jogar.

|Etapa|O que entra|O que esta rodada acrescenta|
|---|---|---|
|0. Base e defeitos|O que o jogo precisa guardar a mais e os 12 defeitos.|Os testes da câmera e a tabela do tempo.|
|1. O que se vê e se lê|Movimento, telas do sistema, falas e bancadas.|As falas do jogo inteiro e os consertos da história.|
|2. Celular e notebook|Mensagens nos dois, mapa e aplicativos.|Câmera, joguinho e o quadro que some.|
|3. O que se joga|Plantão, balcão, bastão, ligação, curta e o resto.|As ligações das outras pessoas.|
|4. Voz e entrega|Gravação, versão leve e completa, créditos.|Voz no jogo todo: pela minha conta, de 9 a 10 horas de áudio.|

O documento está em [evolucao-implementacao.md](../plans/2026-12-29-evolucao-implementacao.md). A voz fica por último porque precisa do texto fechado.

## Posso começar?

Nada começa sem o seu sim.
