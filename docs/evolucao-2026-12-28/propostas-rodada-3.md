# Propostas de evolução, terceira rodada

28/12/2026 · versão 1.8.2. Nada foi implementado. Texto da página `index.html`, onde as telas podem ser experimentadas. Os levantamentos no código estão em [achados/rodada-3](achados/rodada-3). Os dias são estimativas para uma pessoa.

## Ideias grandes

### O plantão da GranaGo
A versão que você publicou chega ao celular da Bia, e você atende o problema que ela trouxe.

- **Onde e quem:** Startup. Você escolhe a versão na semana 6; a loja aprova na semana 8, e a Bia liga na quarta, véspera da apresentação. Bia é estudante e usa o aplicativo. Davi programa. Otávio decide a parte técnica.
- **Hoje:** O aplicativo já é usado na história, mas a versão que você escolheu só aparece na demonstração de quinta.
- **Como a tela se comporta:** Quem publicou a versão B também tem plantão, com outro problema: dois almoços iguais e a pergunta não diz qual. Quem não fez a bancada atende com a versão A. Se você mexer em outro gasto ou confirmar, a tela avisa que não foi isso que a Bia fez. Nenhuma decisão encerra o jogo nem tira amizade.
- **Já existe:** A bancada, os gastos de exemplo, os três testes, os cenários e os personagens.
- **Precisa ser criado:** A ligação, a tela de repetir os passos, a cópia publicada e as falas de cada decisão.
- **Tamanho:** 15 a 24 dias
- **Preocupação:** São vários caminhos para escrever. Hoje metade das pessoas recebe na terça e todas na quarta de manhã; na proposta, a liberação fica em 1 a cada 10 até o plantão. As falas da semana 8 que já citam o aplicativo precisam combinar com eles.
- **Protótipo:** `prototipos/plantao.js`
- **Voto na rodada 2:** Quero

### Uma tarde no balcão da clínica
Você senta no lugar da Sônia, preenche a ficha do Seu Ivo e descobre na prática onde a tela atrapalha.

- **Onde e quem:** Saúde, sexta-feira da semana 2, no tempo livre que começa às 16h. Sônia é a recepcionista. Seu Ivo é paciente. Emily cuida dos requisitos.
- **Hoje:** Essa visita é uma conversa: você observa a Sônia atender. **Mudei de manhã para tarde** porque a visita já existe nesse horário e uma manhã nova mexeria na agenda da semana.
- **Como a tela se comporta:** Você copia dados do cartão tocando neles. Quase não há digitação, nem relógio correndo. Salvar com campo vazio diz qual campo falta. Quem prefere só observar fica com a cena de hoje. A ficha perdida faz parte da história. Salvar o jogo continua funcionando a qualquer momento.
- **Já existe:** A recepção, a Sônia, o Seu Ivo e a regra do CPF.
- **Precisa ser criado:** A ficha para preencher, o número da fila e a conversa com a Emily.
- **Tamanho:** 12 a 17 dias
- **Preocupação:** Na semana 2 de hoje, o que some são papéis; a ficha digital só some na semana 3. Aquela conversa precisa mudar para tratar o caso como repetido.
- **Protótipo:** `prototipos/balcao.js`
- **Voto na rodada 2:** Quero

### O aplicativo do trabalho no seu celular
O GranaGo vira um aplicativo que você abre no celular do jogo e usa para dividir as contas de casa.

- **Onde e quem:** Startup, terça-feira da semana 6, à noite, depois da bancada. Rafa divide a República com você e prefere planilha.
- **Hoje:** O celular da mochila abre direto nos Contatos. Você mexe no GranaGo em testes guiados, nunca como um aplicativo seu.
- **Como a tela se comporta:** O valor é digitado em centavos: 6200 vira R$ 62,00. Zero ou valor diferente do recibo não passa, e a tela explica. Os passos são guardados sozinhos. Você só diz o que esperava. Dá para recusar o Rafa ou sair sem registrar. Se você escolheu a versão boa na bancada, nada some. O Rafa reclama de não saber quem pagou, e isso vira um pedido em vez de um defeito.
- **Já existe:** As cores e as ações do GranaGo, a cozinha, o Rafa e a bancada.
- **Precisa ser criado:** A tela inicial do celular, o formulário, a lista de gastos de casa e o registro do problema.
- **Tamanho:** 20 a 30 dias
- **Preocupação:** É a mais trabalhosa das que você marcou como Quero. Fica bem mais barata depois do plantão, porque os dois usam a mesma escolha de versão. Precisa de uma cena nova na quarta de manhã para o conserto. Quem consertar o defeito em casa atende o plantão com a versão B.
- **Protótipo:** `prototipos/celular.js`
- **Voto na rodada 2:** Quero

### A semana acontece mesmo quando você não está
Dois convites na mesma hora. Você vai a um, vê um trecho do outro e ouve a história no dia seguinte.

- **Onde e quem:** Sábado da semana 4, 15h. É um dia novo, pensado primeiro para a Startup, onde o horário encaixa melhor. Danilo organiza uma copa entre amigos. Guto e Lia cozinham na República.
- **Hoje:** As duas histórias já existem, em janelas soltas da semana. A Copa já conta depois como foi sem você, mas nada mostra a cena.
- **Como a tela se comporta:** A tela diz antes o que acontece com quem ficou sem você. Ficar em casa também é uma escolha. Se só um dos convites estiver disponível, a cena segue como hoje, sem disputa. Ninguém perde amizade. Quem ficou sem você sempre volta com algo bom.
- **Já existe:** As duas cenas completas, os cenários e a agenda.
- **Precisa ser criado:** A escolha entre os dois, o trecho “enquanto isso” e as conversas de domingo.
- **Tamanho:** 7 a 10 dias, para este sábado
- **Preocupação:** Se a pessoa sentir medo de perder algo, vai recarregar o jogo. Por isso os dois lados são contados.
- **Protótipo:** `prototipos/sabado.js`
- **Voto na rodada 2:** Quero

### Três empresas, um problema só
Depois de terminar duas rotas, a Bia pede ajuda com um problema que envolve as três empresas.

- **Onde e quem:** No quarto, na última noite, com duas rotas concluídas. O caso envolve a clínica e a GranaGo; o Grupo Vértice ajuda a ler os registros. Emily é da clínica, Otávio é da GranaGo e Valéria é do Grupo Vértice.
- **Hoje:** Terminar uma rota guarda o final no álbum, mas não abre nada nas outras.
- **Como a tela se comporta:** Você chama duas das três pessoas. A dupla muda quem explica os registros e quem aparece no fim. Quem você ainda não conhece se apresenta. A regra é montada em duas partes, e o celular da Bia mostra o efeito antes de você confirmar. O jogo sabe quais rotas você terminou, mas não lembra as amizades da outra partida. A cena não finge que lembra.
- **Já existe:** O quarto do final, o celular, os personagens e os cenários.
- **Precisa ser criado:** O caso inteiro, os registros, a montagem da regra e a marca de rota concluída.
- **Tamanho:** 12 a 17 dias, neste tamanho
- **Preocupação:** É para quem já terminou duas rotas, um público pequeno. Na rodada passada falei em 8 a 12 semanas; esta versão é bem mais curta, com um caso só.
- **Protótipo:** `prototipos/empresas.js`
- **Voto na rodada 2:** Quero

## Melhorias que você quer

### Voz nas cenas importantes
As falas de quatro cenas da Startup ganham voz, com volume próprio e um botão para ouvir de novo.

- **Onde e quem:** Startup: a entrevista com a Bia (semana 2), a escrita da regra e a revisão (semana 3) e o lançamento (semana 8).
- **Hoje:** Já existem reações curtas de voz e o ajuste “Volume da voz”. Nenhuma fala inteira é falada.
- **Como a tela se comporta:** O texto continua sempre na tela. Avançar corta a voz. Pular não toca nada. Com o avanço automático ligado, o jogo espera a fala terminar. As 9 falas que mudam conforme a partida ficam só em texto.
- **Já existe:** O volume da voz, o canal de som e as vozes de amostra.
- **Precisa ser criado:** até 204 falas (cerca de 26 minutos), o botão Repetir fala e o liga e desliga.
- **Tamanho:** 6 dias para o botão, os ajustes e a ligação das falas, mais 2 a 4 para gerar e ouvir os áudios
- **Preocupação:** As vozes são geradas no seu computador e precisam de escuta. Uma entonação errada numa cena séria chama mais atenção do que o silêncio.
- **Protótipo:** `prototipos/voz.js`
- **Voto na rodada 2:** Quero

### Comece fazendo, não ouvindo
Na chegada à Startup, você mexe no aplicativo antes das apresentações.

- **Onde e quem:** Startup, primeira segunda-feira, 9h05, só com a Tainá. Davi programa o aplicativo e Otávio cuida da parte técnica.
- **Hoje:** São 43 falas e narrações entre a chegada ao casarão e a primeira escolha ali.
- **Como a tela se comporta:** O celular é um rascunho interno. Assim não contradiz a fala do Davi de que o aplicativo ainda não apaga gastos. Nenhuma resposta é errada, e dá para tentar de novo. Quem prefere conhecer as pessoas primeiro segue pela chegada de hoje. A pergunta atual, que aproxima você de um dos três, continua igual.
- **Já existe:** O casarão, a Tainá, o aplicativo e as apresentações.
- **Precisa ser criado:** A tela de experimentar e a primeira pergunta.
- **Tamanho:** 4 a 8 dias
- **Preocupação:** As apresentações precisam ficar mais curtas. Só colocar isso na frente deixaria a chegada mais longa.
- **Protótipo:** `prototipos/comece.js`
- **Voto na rodada 2:** Quero

### Acertar precisa exigir leitura
Respostas do mesmo tamanho, a certa em lugares variados e um caso concreto para quem erra.

- **Onde e quem:** Startup, seis perguntas em que a resposta certa mais se destaca, mais a do desenho: a revisão da semana 3, com a Lorena.
- **Hoje:** A certa é a primeira em 22 das 26 perguntas da rota. Quem erra ouve uma explicação e segue por um botão só.
- **Como a tela se comporta:** A regra em discussão fica na tela durante a pergunta. Cada engano recebe uma resposta própria antes do caso. A segunda pergunta também pode ser errada; a Lorena corrige e você tenta outra vez. O registro da primeira tentativa continua como hoje.
- **Já existe:** As perguntas, as falas e o registro de aprendizagem.
- **Precisa ser criado:** Seis perguntas reescritas e seis casos de apoio.
- **Tamanho:** 5 a 9 dias
- **Preocupação:** Reescrever à mão dá trabalho, mas misturar por sorteio estragaria perguntas em que a ordem importa.
- **Protótipo:** `prototipos/leitura.js`
- **Voto na rodada 2:** Quero

### A Bia responde ao que você escreveu
O seu texto volta duas semanas depois, ao lado de um caso novo, e você decide se ele ainda serve.

- **Onde e quem:** Startup. Você escreve na semana 3; a Bia responde na segunda-feira da semana 5, com a Tainá ao seu lado.
- **Hoje:** A Tainá promete levar o texto à Bia. Ela responde ao seu plano na semana 5, mas não a este texto.
- **Como a tela se comporta:** O jogo mostra o seu texto de verdade, dividido em frases para marcar. O jogo não corrige nem dá nota. Quem compara o texto com o caso é você. A versão da semana 3 não é apagada; o acréscimo fica junto. Quem não escreveu recebe outra fala e pode escrever ali.
- **Já existe:** O editor de texto, a Tainá, a Bia e a página de Documentos.
- **Precisa ser criado:** A tela que compara texto e caso, o acréscimo e as respostas da Bia.
- **Tamanho:** 8 a 13 dias
- **Preocupação:** O jogo não entende o texto. As falas da Bia reagem ao que você marcou, então precisam servir para qualquer frase.
- **Protótipo:** `prototipos/bia.js`
- **Voto na rodada 2:** Quero

### Testar os números de perto, com o desafio do Kauã
Você escolhe as horas, dá um palpite e vê onde a regra vira. Depois, o Kauã esconde um defeito para você achar.

- **Onde e quem:** Corporativo, semana 6. A regra: chamado de troca de senha sem resposta fecha sozinho com 72 horas. Edson é quem pediu.
- **Hoje:** O teste vem fixo em 72 horas. **O desafio é novo** e fica no lugar de “Crie um caso para alguém resolver”: a mesma ideia, sem precisar de outra pessoa.
- **Como a tela se comporta:** O botão Executar abre depois do palpite. A régua guarda os testes feitos, então dá para comparar. No desafio, são três cópias: uma fecha cedo, uma na hora e uma tarde. Setas mudam a hora de uma em uma. Não há tempo nem pontos.
- **Já existe:** A bancada, o cálculo da regra e o Kauã.
- **Precisa ser criado:** A escolha de horas, o palpite, a régua e o desafio.
- **Tamanho:** 4 a 6 dias a tela; mais 3 a 4 o desafio (estimativa minha)
- **Preocupação:** A bancada já tem muitos botões. O controle de horas entra no lugar do botão atual de 72 horas, não ao lado.
- **Protótipo:** `prototipos/limite.js`
- **Voto na rodada 2:** Quero

### Onde a gente estava?
A tela Carregar diz em que semana você parou, com quem estava e o que faltava fazer.

- **Onde e quem:** Todas as rotas, na tela de carregar. No exemplo, a semana 3 da Startup.
- **Hoje:** Cada partida salva mostra miniatura, data e, às vezes, a semana concluída. Os automáticos têm uma página própria.
- **Como a tela se comporta:** Os automáticos viram uma aba e deixam de gastar espaço a cada escolha (defeito D4). O recado do colega aparece depois de três dias ou mais, tem uma fala e pode ser pulado. Partida antiga mostra só a data e a imagem. Apagar pede confirmação.
- **Já existe:** As miniaturas, a agenda e as frases de cada semana.
- **Precisa ser criado:** A lista, o resumo salvo com a partida e o recado.
- **Tamanho:** 6 a 7 dias
- **Preocupação:** O assunto pendente precisa ser escrito para cada cena. Sem isso, o resumo seria um palpite.
- **Protótipo:** `prototipos/volta.js`
- **Voto na rodada 2:** Quero

### Corrigir os 12 defeitos
Quatro deles aparecem na tela. Os outros são textos, contas e salvamento.

- **Onde e quem:** Todas as rotas.
- **Hoje:** Dez estão confirmados no código. O D3 foi visto só numa captura de teste, e o D7 já está resolvido em parte.
- **Como a tela se comporta:** Cada correção vem com um teste do próprio defeito. Antes de mexer no D3, falta ver se ele aparece numa partida. A Startup normal usa outro quadro.
- **Já existe:** Tudo já existe.
- **Precisa ser criado:** Só o desenho do aplicativo do D12 é refeito.
- **Tamanho:** cerca de 3 dias (20 a 22 horas)
- **Preocupação:** Pouco. São correções pequenas, e a única que ainda precisa ser vista numa partida é a D3.
- **Protótipo:** `prototipos/defeitos.js`
- **Voto na rodada 2:** Quero

## O que ficou em dúvida

### Todas as telas com a mesma cara
Preferências, Carregar e bancadas passam a usar o painel que o notebook já tem.

- **Onde e quem:** Todas as rotas, telas de sistema.
- **Hoje:** Preferências e Carregar usam o visual que vem com o motor; o notebook e as bancadas usam o do jogo. **A proposta é uniformizar o visual**; na bancada, os mesmos botões também passam a aparecer em três passos. O texto normal é o padrão e o maior continua opcional. Meu desenho anterior mostrava o maior ligado, e foi isso que confundiu.
- **Como a tela se comporta:** Preferências vira quatro páginas curtas, sem rolagem. A opção marcada ganha cor e um ✓, em vez de só mudar de cinza para branco. Quem ligar Texto maior passa a ver estes menus maiores também; hoje eles não mudam. GranaGo, Compasso e ByeByeFumo mantêm as cores próprias.
- **Já existe:** O painel, os botões e as cores do notebook.
- **Precisa ser criado:** O desenho de cinco telas.
- **Tamanho:** cerca de 6 dias
- **Preocupação:** Mexe em telas que todos usam. É para fazer uma por vez, começando por Carregar, que já muda em “Onde a gente estava?”.
- **Protótipo:** `prototipos/cara.js`
- **Voto na rodada 2:** Talvez

### O curta do seu estágio, sem vídeo gerado
Três lembranças da sua partida ganham movimento feito em camadas pelo próprio jogo.

- **Onde e quem:** No quarto, no final de qualquer rota.
- **Hoje:** As ilustrações são imagens paradas. Você desconfiou do modelo de vídeo, e com razão: o Wan 2.2 é de julho de 2025. Pesquisei os atuais e **mudei a proposta**: chuva, papel picado e luz em camadas, sem vídeo de IA.
- **Como a tela se comporta:** Os rostos não mudam, porque o desenho é o original. Na página, você avança no botão; no jogo, avança sozinho. Parar o movimento mostra a imagem que o jogo tem hoje. Só entram ilustrações que você viu. Quem desligou o movimento em Preferências vê as imagens paradas.
- **Já existe:** As ilustrações e a câmera que o jogo já tem.
- **Precisa ser criado:** A escolha das três lembranças e as camadas de cada ilustração.
- **Tamanho:** 5 a 8 dias para seis ilustrações (estimativa minha)
- **Preocupação:** O efeito é mais discreto que um vídeo: ninguém anda nem vira o rosto.
- **Protótipo:** `prototipos/curta.js`
- **Voto na rodada 2:** Talvez

### Compactar o jogo antes da próxima publicação
Versão Windows: de cerca de 2,09 GB para cerca de 490 MB (estimativa), sem mudar telas. Recortes reais comparados na página.

### Aonde eu vou agora?
O favor aceito mostra lugar, pessoas, prazo e um botão que abre o mapa ali.

- **Onde e quem:** Aba Favores do notebook. No exemplo, o jantar da Lia e do Guto.
- **Hoje:** O cartão diz a etapa que falta e a semana. O lugar você procura no mapa.
- **Como a tela se comporta:** Ver no mapa não viaja nem gasta energia. Se faltar energia ou o prazo tiver passado, o cartão diz isso. Convites surpresa não ganham dica.
- **Já existe:** O cartão, o mapa e as regras de cada favor.
- **Precisa ser criado:** A linha com lugar e pessoas e o botão.
- **Tamanho:** cerca de 4 dias
- **Preocupação:** Quase nada. É a que mais ajuda pelo que custa entre as que você marcou como Talvez.
- **Protótipo:** `prototipos/aonde.js`
- **Voto na rodada 2:** Talvez

### Toque na palavra difícil
Um termo técnico ganha explicação na própria fala, com a voz de quem falou.

- **Onde e quem:** Saúde, primeira reunião. Lucas é um dos programadores.
- **Hoje:** “CI/CD” não é explicado, e “deploy” só fica claro pelo contexto.
- **Como a tela se comporta:** No máximo dois termos por fala. A explicação não avança a conversa. As palavras tocadas ficam no notebook, sem valer ponto. Dá para desligar as marcas.
- **Já existe:** A caixa de diálogo, que já aceita palavras destacadas, e o notebook.
- **Precisa ser criado:** As explicações e a janela.
- **Tamanho:** cerca de 3 dias para poucos termos
- **Preocupação:** Marcas demais atrapalham a leitura. Eu começaria com cinco termos, só na primeira semana.
- **Protótipo:** `prototipos/toque.js`
- **Voto na rodada 2:** Talvez

### Por que terminou assim?
Ao escolher uma área da nota, você vê os momentos da sua partida ligados a ela.

- **Onde e quem:** No fim de qualquer rota.
- **Hoje:** A tela mostra pontos por área e três passos para melhorar, sem dizer de que momento eles vieram.
- **Como a tela se comporta:** Só aparece o que o jogo guardou. Para as decisões, ele sabe se você acertou de primeira ou com ajuda, mas não qual resposta escolheu. A tela respeita isso. A nota não muda.
- **Já existe:** A tela final, os pontos e os registros.
- **Precisa ser criado:** Uma frase para cada momento registrado.
- **Tamanho:** cerca de 4 dias
- **Preocupação:** O ganho é pequeno, porque a tela atual já ajuda. Eu deixaria para depois.
- **Protótipo:** `prototipos/porque.js`
- **Voto na rodada 2:** Talvez

## Retiradas

- **Modo turma:** dependia de uma aula. O jogo é para uma pessoa sozinha.
- **Crie um caso para alguém resolver:** virou o desafio do Kauã, dentro de Testar os números de perto.
