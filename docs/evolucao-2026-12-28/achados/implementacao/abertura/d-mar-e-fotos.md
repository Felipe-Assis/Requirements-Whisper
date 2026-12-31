# Mar e fotos

Proposta de 30/12/2026. Li o roteiro e olhei as imagens; não rodei o jogo. Caminhos sem indicação são da `main`, dentro de `game/`.

# Mar

## Onde ele está hoje

**Ninguém pisa na praia sem escolher, em nenhuma rota.** O jogo não mede visitas, então conto cenas.

| | Todo mundo vê | Só quem escolhe |
|---|---|---|
| Saúde | Uma faixa de água atrás das casas, pela janela do ônibus (`story/act5_implementacao/scene_21_avaliacao_final.rpy:39`) | Areia, orla, favores e encontro |
| Startup | A enseada pintada ao fundo do terraço, à noite (`story/rota_startup/st_14_comemoracao.rpy:13`) | O mesmo, mais o calçadão do ponto (`story/intermissoes/startup/s01.rpy:69`) e a Rayane na mureta |
| Corporativo | Nada na sequência principal | O mesmo, mais o Aterro a partir da semana 2 (`data/intermissoes_corporativo.rpy:47`) |

- **A areia já existe e quase não é usada.** Três imagens boas (manhã, tarde, noite), abertas da semana 2 em diante nas três rotas, até 20 h (`data/cenarios_novos.rpy:31`). A visita tem duas frases (`story/interiores/cenarios_novos.rpy:110` e `:118`).
- **O texto promete mar que a imagem não mostra.** No refeitório da Torre, "a baía inteira na janela" (`story/intermissoes/corporativo/s01.rpy:202`), mas a janela dá para árvores e prédios.
- **Ônibus com o Pão de Açúcar na janela** (`data/cidade_viva.rpy:71`): só em viagem à tarde. **Frescobol:** jogo de celular, opcional, da semana 4 em diante.
- **Já há brilho na água da mureta e do Aterro** na branch `evo/1a` (`data/movimento_ambientes.rpy:118` e `:125`). Não há onda, e a areia ficou de fora.

## A cena principal: domingo na areia, semana 2

**Lugar no jogo:** `momentos_da_semana` (`story/momentos_curtos.rpy:22`), por onde as três rotas passam mesmo com o tempo livre pulado. A semana 2 está vaga ali. A areia abre no mapa nessa mesma semana.

**Com quem:** Rafa. Ele existe nas três rotas, mora com quem joga e dá palco a um homem do elenco. Sem pontos nem resposta certa. Uns dois minutos.

**A ideia visual:** o dia vira noite na frente de quem joga. As imagens da tarde e da noite têm o mesmo enquadramento, então a luz pode passar de uma para a outra sem corte.

> *(Tela preta. Primeiro o som: onda pequena, uma, duas.)*
> *Domingo, cinco e meia da tarde. O ventilador da sala pifou na sexta, e a casa virou um forno.*
> *(A imagem abre na árvore e desce devagar até a água. Quatro segundos sem texto.)*
> **Rafa:** Falei que aqui tava melhor! E é de graça.
> *Ele larga o chinelo na areia e testa a água com um pé só.*
> **Rafa:** Tá gelada! Quer dizer, tá boa. Vem.
>
> **[Tirar o tênis e ir até a beira]** *(a câmera chega perto da espuma)*
> *A onda passa por cima dos seus pés e volta puxando a areia debaixo do calcanhar.*
> **Rafa:** Afundou, né? Fica mais um pouco que você vira coqueiro.
>
> **[Sentar na areia seca]** *(a câmera desce)*
> **Rafa:** Então toma conta do meu chinelo. Da última vez a onda levou um pé só.
>
> **[Ficar em pé, olhando]** *(plano aberto)*
> **Rafa:** Vai ficar aí de salva-vidas?
>
> *Com o dedão, ele escreve na areia molhada: HOJE A LOUÇA É DE. E deixa o resto para você.*
> **[Escrever RAFA]** · **[Escrever a sua inicial]** · **[Deixar em branco]**
> *(A palavra aparece na areia. A onda chega, cobre tudo e recua. A areia fica lisa e brilhando.)*
> **Rafa** *(nome dele)*: Apagou! Então não vale.
> **Rafa** *(sua inicial)*: Pô, você assumiu e a onda ainda te livrou.
> **Rafa** *(em branco)*: Ih, levou até a pergunta.
>
> *O sol já saiu da areia. Ficou só lá em cima, no morro.*
> *(Doze segundos sem texto. A luz sobe pelo morro e some. Os postes acendem, depois os prédios do outro lado. Um clique avança.)*
> **Rafa:** E o estágio, tá como?
> **[Cansa, mas estou gostando]** **Rafa:** Dá pra ver. Você chega em casa falando dele antes de tirar o tênis.
> **[Ainda não sei se levo jeito]** **Rafa:** Duas semanas, pô! Eu levei mais que isso pra acertar o arroz, e você come até hoje.
> **[Hoje eu não quero pensar nisso]** **Rafa:** Fechou. Pensa no mate, então. Quem paga?
>
> *Do outro lado, cada luz acesa ganha um risco comprido na água.*
> **Rafa:** Bora? Ônibus de domingo demora.
> *(Ele sai de quadro. Dois segundos só com o mar. Escurece.)*

**Falta de arte:** Rafa só tem pijama ou moletom com calça, e nenhum serve para a praia em janeiro. Precisa de uma pose nova, de bermuda, camiseta e chinelo, com duas expressões. O resto usa o que existe, com a espuma separada da areia nas três imagens.

## O que se move

É enseada, não mar aberto: onda baixa e lenta. Ninguém mergulha.

| Hora | Água e areia | Luz | Ao longe |
|---|---|---|---|
| Manhã | Onda a cada 7 a 9 s, avança pouco e recua mais devagar do que chegou. A espuma se desfaz em renda | Faíscas pequenas à direita | Um veleiro, uma vez por visita |
| Tarde | A mesma onda. A areia molhada brilha uns 3 s e vai secando | Brilho quente e baixo | Nuvem bem lenta |
| Fim de tarde | Onda um pouco mais espaçada | A sombra cobre a areia e a última luz sobe pelo morro | Postes e prédios acendem em grupos |
| Noite | Só a espuma clara aparece | Riscos das luzes tremem na água e na areia molhada | Uma luz de barco |

- **A barca fica no Aterro**, de onde se vê Niterói. Da praia de Botafogo, dentro da enseada, passam veleiro e barco pequeno.
- **Sem exagero:** uma onda por vez. Prédio, morro, areia seca e pessoas não ondulam. Em escolha, a onda termina e o fundo para, como na regra M06.
- **Movimento desligado:** imagem parada, com a onda no meio do caminho. A noite entra em três quadros parados, e a palavra na areia some de um quadro para o outro. O texto é o mesmo.
- **Som e navegador:** o ambiente da orla já foi encomendado com ondas pequenas (`tools/audio/build_jobs.py:65`); só a onda da palavra pede som próprio. A versão leve fica com espuma e brilho da areia.

## Opcionais que ganham a água

1. **Areia, 15 e 30 minutos.** Mesma arte da cena principal, então sai quase de graça. Trocar "não precisa registrar nada" por algo visto: *"Um menino cava um buraco. A onda enche, ele cava de novo. Já está na quarta vez."*
2. **Fim de tarde na orla com a Joice** (`story/favores/22_um_convite.rpy:269` e a ilustração `encontro_orla`). O sol já tem reflexo pintado na água.
3. **Aterro, no Corporativo** (`s05.rpy:281` e `s08.rpy:170`). Aqui passa a barca.

No refeitório, tirar a baía do texto é mais barato que mudar a janela.

# Fotos

## Respostas diretas

**Os personagens podem reagir de modos diferentes? Já reagem, mas pouco.** Na `evo/2f`, cinco pessoas comentam (`story/fotos_retorno.rpy`): Joice (linha 9), Rafa (34), Davi (52), Joseph (79) e Kauã (89).

- Elas notam se o rosto entrou, se é preto e branco e, em dois casos, o lugar (orla e cozinha). A hora e os outros quatro filtros não mudam nada.
- Três falas dependem de um objeto marcado na cena. Só o bolo está marcado (`story/rota_startup/st_10_almoco.rpy:7`). As falas do muro e do pijama hoje nunca aparecem.
- **O limite maior:** só dá para mostrar a foto a quem estava na cena quando ela foi tirada (`logic/fotos.rpy:272`). Uma foto do mar vazio não pode ser mostrada a ninguém.

**Existe favor com foto? Cinco, e nenhum usa a câmera de verdade.**

| Favor | Como a foto acontece hoje |
|---|---|
| O campus pelo avesso (`08_campus_avesso.rpy:43` e `:84`) | Menu. A série já vem pronta conforme a direção escolhida. A `evo/2f` só bloqueia a câmera quando alguém pede para não aparecer |
| Uma foto só minha, da Joice (`09_foto_joice.rpy:67` a `:87`) | Menu e ilustração fixa. "Vocês fazem duas composições" é narrado |
| A página da Joice (`21_pagina_joice.rpy:78`) | Atividade de luz e sombra. É outra coisa, e está boa assim |
| Varal e cineclube (`07_varal.rpy:37`, `06_cineclube.rpy:133`) | As fotos são da Iara e da Celina, não suas |

**Decisões:** C14 pede "mostrar a quem aparece". Mostrar a outras pessoas amplia essa decisão e precisa do sim do dono. H05 já prevê que quem recebe uma imagem responda sobre ela, então as duas podem usar a mesma tabela de falas. J11 não muda: foto não entra na avaliação.

## Recomendação: ligar a câmera à "Uma foto só minha"

Não criar favor novo. O jogo já tem muitos, e este está pedindo a câmera: é na orla, a Joice quer um retrato, e a pose dela no banco já é reconhecida (`("joice", "banco")` em `logic/fotos.rpy`). E junta mar e foto.

- **Começo:** igual. Ela não quer segurar nada "pra provar que fiz alguma coisa".
- **Escolha:** depois da conversa do pão ou do silêncio, a câmera abre duas vezes. Quem joga enquadra, vira, aproxima e põe filtro. Ela olha cada uma:
  - Rosto dentro, de perto: *"Pera, eu faço essa cara? Gostei dessa cara."*
  - Plano aberto: *"Fiquei pequenininha, e a água ficou enorme. Tá certo, é assim mesmo."*
  - Rosto fora: a fala que já existe, *"Cadê minha cabeça?"*, e pode tirar outra.
  - As duas fotos vão para a tela, e ela diz qual quer guardar. Descartar as duas continua valendo.
- **Retorno:** a foto tirada por quem joga aparece no porta-retrato, perto do copo de lápis (`:127`). *"Todo mundo pergunta quem tirou. Eu falo que foi uma pessoa muito paciente."*
- **O combinado vale de verdade:** se ela pedir para apagar, ou se você entregar sem guardar cópia, a foto sai do álbum.
- **Sem câmera:** quem não quiser abrir usa "Deixar que ela escolha o ângulo" e segue pela versão atual.

## Reações por pessoa

Regra: cada um repara numa coisa. A ordem é quem aparece, lugar, hora, filtro. Uma reação por foto e por pessoa, sem pontos. Objeto só entra quando a cena marca o que está à vista; o jogo não reconhece imagem.

| Pessoa | Assunto | Fala |
|---|---|---|
| Rafa | Praia, tirada na cena principal | "Ficou boa! Nem parece que eu tinha areia até na orelha." |
| Rafa | Filtro Noite fria numa foto de dia | "Ué, tava um sol danado nesse dia." |
| Joice | Mar, sem ninguém | "Olha esse verde aqui na beirinha. Eu misturo, misturo e nunca sai igual." |
| Joice | Filtro Mais cor | "Exagerou, né? Tá parecendo suco." |
| Iara, depois do varal | Fim de tarde | "Olha o tamanho dessa sombra. Dez minutos depois já era outra foto." |
| Iara | Mesmo lugar em duas horas | "Você voltou no mesmo lugar! Agora falta a da noite." |
| Emily (Saúde) | Joseph na foto | "O Joseph parado numa foto? Como você conseguiu?" |
| Joseph (Saúde) | Fim de tarde | "Seis da tarde. Nessa hora eu tava procurando uma vírgula." |
| Lorena (Startup) | Mar | "Oxe, que mar quietinho! Parece o Açude Velho." |
| Kauã (Corporativo) | Noite | "Pô, saiu nítida! A minha de noite vira um borrão com uma lâmpada no meio." |
| Jorge (Corporativo) | Lugar da cidade | "O morro está igual. Já os prédios embaixo, eu não garanto." |
| Antônio, depois da mureta | Barco ao longe (marcado na cena) | "Esse eu conheço. É o Aquele Ali." |

O barco do Antônio retoma a piada dele em `story/intermissoes/convivencia.rpy:197`. O Açude Velho é de Campina Grande, terra da Lorena.

**Para começar:** Rafa, Joice, Iara e uma pessoa por rota (Joseph, Lorena, Jorge).

# Pontos fracos

- **Cena principal:** Rafa já tem a cena do golpe do número logo antes, na mesma semana. Se pesar, a semana 7 também está vaga, mas aí o mar chega tarde. E o relógio não anda nesses momentos (`momentos_curtos.rpy:5`): sem passar a hora certa para a câmera, a foto sairia com data e hora da noite anterior.
- **Água:** a beleza depende de separar bem a espuma da areia. Mal feita, vira uma tira branca deslizando. Fazer primeiro um teste curto com a imagem da tarde e mostrar ao dono antes das outras horas.
- **Opcionais:** sozinhos, não resolvem a falta de mar.
- **Favor da Joice:** só aparece entre as semanas 4 e 7, para quem aceita. Se chover, vai para o café, e o mar some.
- **Reações:** sem mudar a regra de mostrar só a quem aparece, só parte da tabela funciona. E o botão "Mostrar a" precisa aparecer na conversa, ou quase ninguém descobre.
