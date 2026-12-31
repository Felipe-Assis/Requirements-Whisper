# Rua da Ladeira · A segunda passada

**J17 · Proposta para as três rotas**

Largo B2, Yasmin A. A vista entra na segunda visita, enquanto se espera o outro robô. As visitas do elenco ficam pro passeio.

## Quem bate a tampinha

Yasmin, dez anos, mora com a avó na casa da janela azul. Usa dois coques, camiseta amarela de planeta e vive enfiando a mão suja de giz no bolso. A menina da plaquinha é outra. Nico, nove, mora depois da curva. Os dois se conhecem da amarelinha. Foi ele quem pintou um nove tão grande que acabou o chão pro dez. Ainda discutem se o dez pode ficar na tampa do bueiro.

Nico adora o replay de gol. Quer fazer uma transmissão pra janela da avó, com direito à repetição. Yasmin quer chegar logo à birosca antes que o giz vire um toquinho. Ela corta frase, inventa desculpa e já vai emendando o cartão. Ele bate uma tampinha por passada. Narra baixinho, com suspense.

Na sala, Nico marca onde o pote foi parar. Nas duas passadas finais no largo, deixa uma tampinha junto ao balcão na altura de E2 (Pingo deitado) e outra em E3 (de pé). Ficam na margem do 6 × 5, numeradas, com posição na leitura em voz. Só entram depois da chegada. Yasmin escreve e conserta as ordens. O que você adivinha ainda funciona com você e trava com Bento.

Se você põe o pote no chão…

> **Yasmin** — Bota! Ih, no chão não, criatura!  
> **Nico** — E o pote… ficou no chão.  
> **Yasmin** — Me dá isso aqui. Cabe “na mesa” se eu apertar.  
> **Nico** — Atenção, vai ter repetição.  
> **Yasmin** — Do X de novo? Eu vou gastar meu robô!  
> **Nico** — Começa o segundo tempo. Troca de perna, robô.

## O ponto mudou de lugar

Na visita de cima, por volta das 17h30, Aline leva vocês à primeira curva com mureta da rua que sobe à direita da birosca. Dali dá pra ver Bento dobrar a esquina do Pontes. Yasmin quer pegar o instante em que o Pingo reconhece a voz dela.

**Quarenta segundos.** Aline segura a caixa de giz. Yasmin aponta lá embaixo. “Depois daquela árvore. Aí, ó. Hoje o ponto tá na padaria.”

A placa continua no mesmo poste. De cima dá pra ver uma fila comprida de gente na sombra do toldo, bem longe da placa, e uma pessoa só plantada no sol. Um ônibus azul vira a esquina. A fila inteira sai de trás da árvore de uma vez.

- **“Eu sou aquela pessoa no sol.”** Você ergue a mão junto com ela, por hábito. Nico bate a tampinha na mureta. “Parou! Pode baixar o braço.”
- **“E de manhã, onde é o ponto?”** Yasmin aponta pro outro lado do tronco. “Ali. De manhã dá pra sentar.”

Um instante só com o barulho de baixo. Entre dois telhados, a água pega luz. Lá vem Bento. Yasmin chama “Pingo!” e quem olha pra cima é Bento. “Ô, Bento, chama o Pingo pra mim!” Todos voltam ao X. A guia fica na mão de Bento. Ninguém toca na pata esquerda.

Proponho a padaria e a fila do lado de cá da rua, abaixo da curva. O ônibus azul, a árvore, o abrigo e o toldo amarelo vêm de `cidade/onibus_ponto_manha.webp`. Você vê por fora a corrida pra chegar ao estágio.

## O que cabe entre os telhados

Uso a cidade desenhada pelo jogo. Em `mapa_cidade.rpy` e `favores_mundo.rpy`, o Pontes fica em (350,570), a República em (620,800) e a orla em (1440,1260). São posições de ilustração, sem endereço real. Proponho a altura e a abertura pra orla no vão à direita de B2.

- **Embaixo**, telha cerâmica e reboco verde-água do Pontes, copa rosa, curva e varal do outro lado da rua, como em `pontes_exterior` e `pontes_rua_fundo`. Depois, os sobrados de Laranjeiras. A República fica nessa direção, perdida nas copas.
- **Mais longe**, prédios de Botafogo, uma lasca da enseada e a corcova alta do Pão de Açúcar atrás do morro menor. Uso o perfil de `onibus_janela_tarde` e `aterro_parque_tarde`. O Casarão amarelo fica antes da água, baixo demais pra se distinguir. É do terraço dele que se vê o Pão entre prédios (`startup/s01.rpy`, `st_14_comemoracao.rpy`).
- **Fora à esquerda**, atrás das casas que fecham a curva, ficam o Aterro, o Centro e a Torre Vértice. A Torre fica pra trás no trajeto ao parque (`corporativo/s03.rpy`). Mais além, o guindaste do Cais da Maré e, depois da ponte, o campus da Cidade Universitária na ilha também ficam fora. Atrás de quem olha, a encosta continua subindo.

**Onde as referências divergem.** A base do mapa põe o pico maior à direita da dupla de pedras. Na janela do ônibus e no terraço ele está à esquerda. Já `orla_tarde` mostra um morro redondo. O ângulo pode explicar a diferença. Em B2 a rua da direita sobe, embora no tabuleiro direita seja “lado do mar” e em cima, “morro”. A água fica nessa direção, além da curva, sem transformar a rua em descida. Os três varais continuam legíveis no largo.

## Gente de passagem

Uma vez cada, só no passeio, por iniciativa de quem joga. Sem se conhecer, vocês trocam duas palavras sem nomes. O reencontro exige a cena vivida. Janelas do bloco principal, conferidas com `fatos.json`, `intermissoes_*.rpy`, `favores_historias.rpy` e `convivencia.rpy`. Respeitar relógio e viagem. Se `favor_locais`, `convivencia_ocupados` ou `convivencia_agenda` já puserem a pessoa em outro lugar, ela não vem. Sem reposição.

**Antônio · semana 4, sexta, 14h45–15h15.** Saiu da Passo Livre, a dez minutos a pé, pra buscar uma cadeira de praia que deixou pra trocar o tecido. Abre e senta de uma vez. “Essa parte da vistoria eu faço questão de acompanhar.” Você diz “Faz o teste da soneca” ou “E pra levantar?”. Ele reclina ou tenta levantar sem fechar a cadeira junto. Depois da academia, afasta a mochila. “Hoje quem senta sou eu, mochila.” Na Saúde, só até 15h. A orla dele começa na semana 5.

**Sérgio · semana 5, 16h45–17h25.** Veio do Centro buscar uma caixa de peças usadas na casa rosa. Experimenta formar pares. “Puxador de gaveta. Tem vinte e três. Agora, dois iguais…” Você diz “Vale de longe?” ou “Mistura de propósito”. Ele estica os braços ou junta um de cada tipo. Se você viu a luminária verde na loja, ele já chega avisando “Essa caixa é minha. Não tá reservada pra ninguém.” A visita dele à feira só começa na 7.

**Seu Ademar · semana 6, 16h45–17h30, Saúde e Corporativo.** Veio render o homem de chapéu no dominó. Mais uma vitória do chapéu. “Ele disse que saía quando perdesse. Eu devia ter perguntado desde quando ele joga.” Você escolhe “Quer sentar aqui?” ou “Pra quem a gente torce?”. Ele puxa uma cadeira ou aponta discretamente pro adversário. Depois da conversa no cineclube, cochicha “Hoje eu ensaiei o que dizer. Perde, homem.” A sessão tem prioridade. Galeria a partir da 7.

**Iara · semana 6, terça, 18h20–18h45, Startup.** O bloco abre às 18h em Botafogo. Iara veio acertar o corte curto na nuca com a vizinha que faz tranças na porta. Segura dois espelhos, tentando ver a nuca. “Tô vendo a minha orelha umas nove vezes.” Você sugere “Baixa o da frente” ou “Vira o de trás”. Aparece a ponta da trança ou o próprio olho. Se você ouviu a história das três janelas no Aterro, ela ri. “Pronto. Achei a quarta janela.” Sem câmera. Cinema só a partir da 7.

Deixaria Joice entregar as tulipas no portão, como combinou. Não puxaria o trio da Copa da mesa nem Rayane da cena dos dois sucos pra justificar a bicicleta encostada ali.

## O largo em seis cortes

Do fundo pra frente, céu, crista verde, casas em degraus, muro rosa com escada e fios, chão, gente, galho e folha azul da janela. Como em `planos_g2` e `planos_startup`, pés e sombras no mesmo piso. Aproximação curta com `cam25_foco`. Fundo recua, elenco no plano da tela. Pra evitar que Pingo deslize, usar `g2_cam25_animal`. Sair da câmera antes de abrir o tabuleiro.

1. **Geral alto.** Na chegada, a pipa puxa a linha uma vez. O tronco enquadra a subida.
2. **Contracampo aberto.** Na curva, cotovelos na mureta, fila embaixo e água no vão. O ônibus e a fila se movem.
3. **Médio baixo.** De volta, Nico agachado perto do X. Yasmin em pé, Aline atrás. O giz bate no piso.
4. **Próximo à esquerda.** No tchau em A3, só a mão da avó entre as cortinas. O pano mexe. A janela fica fixa.
5. **Rente ao chão.** Em C3, tênis parado e orelha do Pingo em D3. Mostrar a guia até a mão de Bento.
6. **Junto ao balcão.** Duas tampinhas embaixo, coques em primeiro plano. Ao fundo um dos jogadores baixa a pedra.

Mesma luz nos cortes. Dia, sol baixo a partir das 17h30 e versão noturna sem crianças. Sem caixa sobre os pés. Com movimento desligado, cortes fixos com a posição final. Casas, fios, degraus e linhas de giz não flutuam.

## Dez minutos

Quatro na sala com Aline, incluindo escolher contar ou não do aplicativo da louça. Cinco no largo com a curva. Um no mural. Cortaria a narração passo a passo e qualquer rodada extra. Ficam as duas passadas, o tchau cobrado pela avó e o bilhete do varal assinado só por Yasmin. No mural, “Ler pra Aline” ou “Ouvir a Aline ler”. Fecho gratuito. Sem cronômetro, pontos, prêmio ou efeito no final. Pode sair e voltar.

O passeio abre com o Pontes na semana 3, mesmo recusando a missão. Birosca funcionando e duas observações por período. De manhã, bomba de bicicleta e pente. À tarde, pipa e dominó. À noite, luz do freezer e janelas acesas. Aline acompanha toda cena com as crianças e faz o convite. Se ela ou Bento já tiverem compromisso em outro local, a oficina espera. Câmera fechada, sem contato delas no celular.

O pedido de 30/12 amplia a exceção à G03 com Nico e permite a conversa na vista, antes excluída por `final.md`.

**Ponto fraco.** A quinta do convite original quase nunca serve. Na quinta livre do Corporativo, semana 7, o bloco acaba justamente às 17h. Eu trocaria por “Da próxima vez eu levo o giz lá pra cima. A vó dela quer ver esse robô. Vem?” e mostraria o próximo fim de tarde possível antes de aceitar. Por exemplo, sala na 3 e largo na 5 às 17h30 cabem nas três rotas. Quem começa tarde ainda corre o risco de perder a prova com Bento.
