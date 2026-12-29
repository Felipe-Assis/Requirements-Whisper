# Propostas da nona rodada, 29/12/2026

Mesmo conteúdo da [página](index.html), em texto. Nada foi implementado no jogo.


## Cada pessoa com a sua voz, e dois jogos novos no celular

O que você aprovou na rodada passada já foi para o registro e para o plano. Esta aqui trata só do que faltava. **Nada foi mudado no jogo.**

|Você perguntou|Resposta|
|---|---|
|A voz é só para algumas partes do jogo?|Não. **É para o jogo inteiro**, as 5.572 falas de personagem. O que está nestas páginas é amostra, para você escolher antes de eu gravar tudo.|
|Os favores não têm falas?|Têm, **1.154**, e o texto novo delas já está nas falas que você aprovou. Faltava eu mostrar com voz. Gravei três cenas.|
|Por que o timbre do Edson mudava?|Cada fala partia de uma gravação diferente. Agora cada pessoa tem uma só, e toda fala sai dela.|
|Dá para gerar mais falas depois, com as mesmas vozes?|Dá. Está tudo guardado e documentado, com um programa que recusa a fala que destoa.|
|A Michelle pode ser mais calma e soar como médica?|Refiz de duas formas, para você comparar.|
|As pessoas mais velhas podem soar mais velhas?|Nove pessoas ganharam voz mais velha. Dá para ouvir o elenco inteiro.|
|As descrições das vozes batem com os personagens?|Sete não batiam. Refiz as sete e conferi as 69 fichas com a documentação.|
|Pode ter outro joguinho?|São dois, e dá para jogar aqui: um de bola, na linha do Pong, e um de atirar, na linha do Space Invaders.|
|E recordes de outras pessoas?|A tabela virou história: conta quem joga com quem, quem parou numa semana ruim e quem se esconde atrás de um apelido.|

## Uma voz por pessoa

O Edson mudava de voz porque eu errei no jeito de gravar.

Para cada fala, eu usava como referência outra gravação daquela mesma fala. Em duas falas, eram duas referências, e a voz saía parecida, não igual. **Agora cada pessoa tem uma gravação matriz, uma só**, e toda fala dela sai dali. O programa mede e joga fora a que se afasta. **Havia um segundo motivo:** eu pedia euforia no “Fechado!”, e a voz subia até parecer outra pessoa. Agora a emoção é menor.

As falas estão na página, com botão para ouvir. Os arquivos ficam em `vozes/rodada-9/`.

|Falas da mesma pessoa, comparadas entre si|Antes|Agora|
|---|---|---|
|Nathalia|0,94|0,96|
|Bia|0,89|0,90|
|Vinícius, na sala|0,90|0,93|
|Rosângela|0,92|0,93|
|Edson|0,91|0,94|
|Vinícius, sala e telefone|0,84|0,91|

O número vai de 0 a 1, e 1 é a mesma voz. São medidas do computador. **Eu não consigo ouvir; quem decide é você.**

### As mesmas cenas, com as vozes de agora

As falas estão na página, com botão para ouvir. Os arquivos ficam em `vozes/rodada-9/`.

## A Michelle, mais calma

Você preferiu a voz nova, mas ela soava humilde e pouco profissional.

Mudei a direção: menos queixa, mais pausa e firmeza. E, para comparar, criei uma segunda voz, pedida como médica e pesquisadora experiente.

As falas estão na página, com botão para ouvir. Os arquivos ficam em `vozes/rodada-9/`.

## O elenco inteiro

São as gravações matriz: a voz de cada pessoa no jogo todo sai daqui.

**Conferi cada voz com a ficha do personagem**, como você pediu. Sete das vozes novas não batiam: eu tinha feito da Dora uma professora de voz trêmula e do Seu Ivo um resmungão, e a história não diz nada disso. Refiz as sete. Depois, uma segunda conferência passou pelas 69 fichas, e corrigi também a documentação: o Vinícius, por exemplo, é de Campinas, e dois documentos ainda pediam sotaque carioca. Faltam só 19 figurantes, com 49 falas ao todo; eles entram antes da gravação. Um ponto para você ouvir: a Valéria tem 46 anos na ficha e soa mais nova. É a voz do elenco antigo, e não troquei.

As vozes novas são as nove mais velhas (Dona Nair, Neusa, Dora, Celina, Seu Ademar, Seu Ivo, Dona Célia, Otávio e Jorge), as três da Copa, que não tinham voz, e a do Heitor, porque a gravação antiga soava feminina na medida. Marque só quem não combinar.

Saúde (12)As falas estão na página, com botão para ouvir. Os arquivos ficam em `vozes/rodada-9/`.

Startup (9)As falas estão na página, com botão para ouvir. Os arquivos ficam em `vozes/rodada-9/`.

Corporativo (7)As falas estão na página, com botão para ouvir. Os arquivos ficam em `vozes/rodada-9/`.

Cidade e favores (21)As falas estão na página, com botão para ouvir. Os arquivos ficam em `vozes/rodada-9/`.

O que cada voz tem de ser, e o que evitar, está em [fichas-de-voz.md](achados/rodada-9/fichas-de-voz.md). A conferência completa está em [auditoria-vozes.md](achados/rodada-9/auditoria-vozes.md).

## Os favores, com voz

Os favores entram na gravação como o resto do jogo. Estas três cenas usam o texto que você já aprovou.

As falas estão na página, com botão para ouvir. Os arquivos ficam em `vozes/rodada-9/`.

## A Vó e as ligações

A Vó é a primeira voz, que você escolheu, agora com mais carinho e com a pergunta subindo no final. As ligações saem das mesmas matrizes das cenas.

As falas estão na página, com botão para ouvir. Os arquivos ficam em `vozes/rodada-9/`.

## Como recriar as vozes

Para gravar falas novas daqui a um mês, ou em outro computador, basta esta pasta.

- **Uma gravação matriz por pessoa**, guardada sem perda de qualidade, com o texto que ela diz.
- **Uma ficha por pessoa**: de onde a voz veio, idade, altura, jeito de falar e o que evitar.
- **O programa e a versão exata do modelo.** A mesma fala, com a mesma ficha, dá o mesmo áudio.
- **Um conferente automático.** Ele ouve de volta, compara as palavras e a voz com a matriz, e recusa a fala que destoa.
- **Um recibo por fala**, que diz como ela foi feita.

**Testei.** Gerei três falas de novo, em outra execução, e o áudio saiu idêntico.

Está tudo em [vozes/blueprint](vozes/blueprint/README.md), com o passo a passo. A licença do Higgs é para pesquisa e uso sem fim comercial, com crédito visível à Boson AI.

## Dois jogos novos

Os dois usam um botão ou um dedo, têm modo Sem pressa e cabem numa espera de elevador.

### Frescobol

É a ideia do Pong, com uma diferença bem carioca: **no frescobol ninguém ganha do outro**. A dupla joga junta para a bola não cair. Do outro lado está gente do elenco, e cada pessoa bate de um jeito.

*Telas para clicar na página, protótipo `frescobol9`.*

### Xô, Pombo!

É a ideia do Space Invaders. Tem um pão na chapa, os pombos descem em fila e você espanta com água. **Nenhum pombo se machuca**: ele sacode a asa e vai embora.

*Telas para clicar na página, protótipo `pombo9`.*

### Como chegam até você

Ficam num ícone só, Joguinhos, junto do Cabe Mais Um. Cada um chega por mensagem de alguém que tem motivo para mandar. Quem recusa continua com o link e baixa quando quiser.

|Jogo|Quando|Quem manda|
|---|---|---|
|Cabe Mais Um|Fim da semana 3|Rafa, nas três rotas|
|Frescobol|Semana 4|Lucas na Saúde, Vinícius na Startup, Kauã no Corporativo|
|Xô, Pombo!|Semana 5|Joseph na Saúde, Bia na Startup, Edson no Corporativo|

Os pontos vieram de jogadores simulados. **Me conte quanto você fez**, como da outra vez.

## Os recordes contam história

A tabela mostra gente que você conhece e muda toda semana. Sem posição, sem seta e sem aviso de que alguém passou você.

|O que você vê|O que acontece|
|---|---|
|O 720 troca de dono|A tabela começa com “Rafa, 720”. Quando você descobre a verdade, muda para “Léo, 720” e “Rafa, 510”. No epílogo, o Rafa finalmente faz 730.|
|As duplas do Frescobol|Michelle e Nathalia discordam sobre os avisos do sistema e combinaram jogar sem tocar no assunto. Começam em 6 trocas e chegam a 50. Rosângela e Edson, que passam o projeto se cobrando, vão de 5 a 42.|
|O apelido que ninguém assume|No topo do Xô, Pombo! há um por rota: SOMBRA BOA, NO DOBRO e TIA NEIDE. A pista de quem é já está numa conversa do jogo.|
|Quem para numa semana ruim|O Davi não joga na semana em que cortam as medalhas dele. O número fica parado e a tabela não explica. Quem reparou, reparou.|
|O Pingo, 10 pontos|O Bento deixou o celular no banco e o cachorro abriu uma rodada com a pata. Molhou um pombo sem querer, e fica em 10 até o fim.|

*Telas para clicar na página, protótipo `jogos9`.*

São seis convites e dez conversas opcionais, com 15 pessoas. Um exemplo, com o Rafa na cozinha, se você passou do Léo:

O Léo voltou. Fez 1285. Passou você por pouquinho.
- **Quem nunca joga vê as mesmas conversas** e o mesmo fim. Ponto alto não abre cena nem dá amizade.
- **No trabalho, uma rodada gasta a pausa**, como você aprovou.
- **Quem jogou Frescobol com você comenta depois**, uma vez e sem falar de número. O Vinícius: “Meu, desculpa aquela bolada de ontem. Eu me empolgo.”
- **A Joana joga só de ouvido.** Ela usa leitor de tela, e no modo Sem pressa o jogo fala a coluna do pombo. É a melhor da Startup.

As falas completas e a tabela, semana por semana, estão em [jogos-na-historia.md](achados/rodada-9/jogos-na-historia.md).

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
- Ligação para casa H04, para votar nesta página
- [Curta do estágio](rodada-6.html#curta) H05, aprovado, R6
- [Livro do estágio](rodada-5.html#frases) H06, aprovado, R4 e R5
- [Tem exceção?](rodada-5.html#volta) H07, aprovado, R5
- [Tocar nas coisas do quarto](rodada-5.html#volta) H08, aprovado, R5
- [Print com o dedo](rodada-5.html#volta) H09, aprovado, R5
- [Revisão de chavões e localização](rodada-8.html#falas) H10, aprovado, R5 a R8, com as falas do jogo inteiro; a quantidade de exclamações está boa
- [A ficha que volta](rodada-7.html#ficha) H11, aprovado, R7
- Ligações de outras pessoas H12, para votar nesta página
- [O que não fechava na história](rodada-8.html#historia) H13, aprovado, R8 ("Pode usar todos")

Defeitos (1)
- [Doze defeitos, D1 a D12](rodada-3.html#defeitos) D00, aprovado, R2 e R3

Entrega (4)
- [Versão leve e versão completa](rodada-4.html#versoes) E01, aprovado, R4 ("Depois" na R3)
- [Créditos com a origem de arte e voz](rodada-5.html#fechado) E02, aprovado, R4
- [Guias dos agentes](rodada-4.html#kit) E03, feito, R4
- [Voz em inglês](rodada-5.html#fechado) E04, guardado, R4

## Dúvidas para você

São quatro, todas rápidas.

### A narração tem voz?

A narração e as respostas que você escolhe ficariam só em texto. A personagem principal é você, e uma voz pronta tiraria isso. Vozes, só dos outros. 

### O primo Léo

Se você passar do recorde dele, ele volta uma vez, na semana 7, com o seu número mais 10. Quem fizer a conta percebe que é provocação. 

### A TIA NEIDE do placar

É a Ingrid, que joga no subsolo enquanto a cópia termina. O Jorge procura quem é e nunca descobre. Só você sabe. 

### A idade de três pessoas

A história não diz a idade de Neusa, Dora e Celina. Para a voz, usei perto de 60 anos. 

### Fatos novos

Dez coisas pequenas que não estavam na história:

- O Seu Ivo joga e gosta dos pombos de verdade.
- A Joana joga de ouvido.
- A Ingrid joga no subsolo e não conta.
- Michelle e Nathalia jogam juntas.
- Rosângela convidou o Edson.
- A filha do Otávio joga com ele na ligação de sexta.
- O Mateus guarda o recorde num papel.
- O Léo volta uma vez, e a tia manda foto dele lavando louça.
- O Rafa faz 730 no epílogo.
- E quem manda cada convite, como na tabela acima.

## O que resolvi sem perguntar

Se discordar de algum, escreva em qualquer comentário.

|O ponto|Como fica|
|---|---|
|Onde ficam os jogos|Num ícone só, Joguinhos, para a tela inicial não encher.|
|Ninguém perde por jogar mal|Os jogos não mexem em amizade, registro nem final.|
|O Mateus e a agenda|O joguinho da louça pede acesso à agenda sem precisar. É de propósito: vira assunto do Mateus, que joga sem dar o acesso.|
|Os recordes ficam por partida|Como as fotos. Uma partida nova começa do zero.|
|A idade do Kauã|Fica 24. É a conta que a fala dele dá: tinha 16 quando fez a agenda, há oito anos.|

## O plano da implementação

As cinco etapas continuam. No fim de cada uma, o jogo está inteiro e você pode jogar.

|Etapa|O que entra|O que mudou com seus votos|
|---|---|---|
|0. Base e defeitos|O que o jogo precisa guardar a mais e os 12 defeitos.|As fotos ficam no salvamento da partida.|
|1. O que se vê e se lê|Movimento, telas do sistema, falas e bancadas.|As falas do jogo inteiro e os 31 consertos da história, aprovados.|
|2. Celular e notebook|Mensagens nos dois, mapa e aplicativos.|Câmera e Cabe Mais Um aprovados. Os dois jogos novos entram se você quiser.|
|3. O que se joga|Plantão, balcão, bastão, curta e o resto.|As cinco ligações, com o telefone vibrando.|
|4. Voz e entrega|Gravação, versão leve e completa, créditos.|Cada pessoa sai da sua gravação matriz. Os favores entram junto.|

O documento está em [evolucao-implementacao.md](../plans/2026-12-29-evolucao-implementacao.md). **Nada desta página segura o começo:** as etapas 0 e 1 só usam o que você já aprovou, e a voz é a última.

## Posso começar?

Na rodada passada esta pergunta ficou em branco, então não comecei.
