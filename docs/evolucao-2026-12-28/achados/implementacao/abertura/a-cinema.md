# Abertura pela lente do lugar e da imagem

## As duas ideias
**1. A ponte às cinco e meia (escolhida).** Quem joga volta da casa da avó num ônibus de madrugada. O jogo abre só com água dourada, sem moldura. A câmera recua e a janela do ônibus aparece. A travessia conta quem é, quanto deve e por que é hoje.

**2. O sol chega tarde em Laranjeiras.** Quem joga está na cama desde as cinco, sem dormir, com o ventilador no três. A luz sai do mar de Botafogo, passa pela padaria, sobe a fachada da república e só então entra no quarto, porque o morro segura o sol. O alarme toca com a pessoa já de olho aberto. Usa quase só arte pronta, mas quem joga fica parado. É o plano B, se a imagem nova não sair.

## O trajeto fecha?
| Hora | Onde | Conferência |
|---|---|---|
| 3h30 | Sai da cidade da avó | Duas horas de estrada. Cidade sem nome, dentro do estado |
| 5h30 | Ponte Rio–Niterói | Em janeiro o sol nasce entre 5h10 e 5h30. Vindo de Niterói, o Pão de Açúcar e o Centro ficam à esquerda; a ilha da universidade, à direita |
| 5h45 | Rodoviária | O mapa dá 35 min de ônibus entre Caju, bairro vizinho, e Laranjeiras |
| 6h20 | República | Dorme 40 minutos |
| 7h00 | Alarme | É a hora em que o jogo já começa (`state_time.rpy`). O sono da linha 17 ganha motivo |

O portal abrir às 7h, com vagas para começar logo, explica o alarme, a resposta no mesmo dia e as oito semanas até as aulas.

## Roteiro
**Entrada:** `scene_1_quarto.rpy`, depois da linha 4 e antes de `scene bg quarto_manha` (linha 6): `call abertura_ponte from _scene_1_abertura_ponte`. Relógio da tela escondido; não chamar `set_time(5, 30)`, que faria o jogo contar um dia novo. Itálico é narração; sem itálico é pensamento.

**[Preto. Som: pneu nas emendas da ponte, tum-tum, tum-tum. A água ocupa a tela, com o sol rasteiro correndo nela. 5 s sem texto. A câmera recua: moldura da janela, cortina, reflexo do corredor. Letreiro por 3 s: "Ponte Rio–Niterói", e embaixo "Rio de Janeiro, Brasil".]**

> *Cinco e meia da manhã, primeira segunda-feira de janeiro. O ônibus entra na ponte, e fica só água dos dois lados.*
>
> *O ar-condicionado gelou o vidro. No letreiro do motorista, lá fora já faz 27 graus.*

**[A câmera desliza pela janela: Pão de Açúcar, depois o Centro. Um prédio de vidro pega o sol.]**

> Toda vez eu falo que não vou tirar foto. Toda vez eu tiro.
>
> *Do outro lado do corredor, no fundo da baía, aparece a ilha da Universidade da Guanabara.*
>
> Ciência da Computação. Cinco períodos feitos, faltam três. E nada do que eu fiz até hoje saiu do meu notebook. Eu entrego, o professor dá a nota e ninguém abre de novo.

**[Celular vibra. Foto torta da avó. A voz dela por cima da água.]**

> **Vó** "(mensagem de voz) Já tá na ponte? Avisa quando chegar. E não vai pegar qualquer serviço por causa de oitocentos reais, hein? Tem mais na gaveta."
>
> Não tem. Eu vi a gaveta.

**[Detalhe: bolso da mochila no colo, notas de vinte dobradas. A luz da água passa por cima.]**

> *São quarenta notas de vinte: a sua parte do aluguel de janeiro, na república.*
>
> A monitoria acabou em dezembro, e a bolsa foi junto. Ela falou que não era empréstimo. Depois anotou na caderneta.

**[Escolha. Guarda `abertura_motivo`; não muda rota nem pontos.]** *O que você responde?*
- "Quero um em que alguém use o que eu fizer, vó."
- "Quero aprender com quem já trabalha nisso."
- "Quero conhecer gente nova."
- "O primeiro que me chamar tá bom."

> **Vó** (texto) "Tá bom. Mas come antes."

**[Volta a janela. A ponte começa a descer. Guindastes do porto cortam a água.]**

> *O portal da faculdade abre as vagas de férias hoje, às sete. São oito semanas, com bolsa, até as aulas voltarem.*
>
> E se no primeiro dia me perguntarem uma coisa e eu não souber? Vou fazer que cara?
>
> Mas eu queria ver, uma vez que fosse, alguém abrindo um negócio que eu fiz.

**[A água some atrás de um galpão. Freio, porta. Corte seco: fachada da república (`republica_manha_gente.webp`), chave.]**

> *Rodoviária, outro ônibus, Laranjeiras. Às seis e vinte você cai na cama de roupa e tudo.*
>
> Quarenta minutos. Só vou fechar o olho.

**[Preto. O tum-tum da ponte continua baixinho, vira o ventilador e para. Um segundo de silêncio. BIP: linha 10. Os quadrados de sol no lençol da `t1` repetem a luz do banco do ônibus.]**

São cerca de 260 palavras. Estimo de 90 a 100 segundos com os cortes; falta cronometrar. Da segunda partida em diante, "Pular abertura" vai direto ao alarme.

## O que muda nas linhas de hoje (`scene_1_quarto.rpy`)
| Linha | Hoje | Fica |
|---|---|---|
| 13 | O alarme "ecoa pelo quarto iluminado" | "BIP BIP BIP... Sete horas." |
| 17 | "hoje é dia de buscar um estágio!" | "Você dormiu quarenta minutos. A alça da mochila deixou uma marca no seu braço." |
| 34 | "respira fundo e decide começar o dia" | "O notebook ficou na escrivaninha desde antes do Natal. Tem poeira na tampa." |
| 37, 47, 62 | Peso da responsabilidade, tecnologia aliada, ideias sem avisar | Saem |
| 44 | Notificação de oportunidades | "O celular vibra no criado-mudo. O portal abriu." |
| 54 | "essenciais para anotar qualquer insight" | "No bolso da mochila, atrás das notas de vinte, estão o bloco e a caneta azul." |
| 71, 75 | "Tudo à mão", internet, currículo | Uma só: "Antes das vagas, o currículo. O último ainda diz segundo período." |
| 109 | "principais sites de recrutamento" | "No portal, três vagas para começar já chamam sua atenção:" |
| 119 | "aprendizado técnico e impacto social" | Sai |
| 157 | Troca de roupa e espelho | Continua, e ganha: "Na cozinha, você deixa os oitocentos no pote do aluguel." |

A mensagem da Joice (`joice.rpy:13`) fica igual e confirma que é hoje. A tradução em inglês das linhas mudadas precisa de revisão.

## Onde esse começo volta
- **Saúde.** `scene_2_escritorio.rpy:8`: o trajeto passa a dizer que você vai para a ilha que viu da ponte de manhã. Na linha 119, Emily pede ideias logo no primeiro dia: é a pergunta temida. `scene_21_avaliacao_final.rpy:182`: a lembrança do primeiro dia inclui a água.
- **Startup.** `st_01_chegada.rpy:149`: Tainá faz a pergunta temida. Linha 174: ao lançar o café de R$ 5, você lembra da caderneta. `st_14_comemoracao.rpy:23`: o Pão de Açúcar, do terraço. `st_18_lancamento.rpy:311`: Bia conta que usou o que vocês fizeram.
- **Corporativo.** `co_01_chegada.rpy:12`: a torre é o vidro que pegou sol. Linha 72: "Se não está registrado, não aconteceu." Você pensa na caderneta. Linha 90: Valéria pergunta "O que você vê aí?". `co_18_implantacao_avaliacao.rpy:262`: Edson usou, e ninguém precisou ligar.
- **Epílogo.** `desfecho.rpy:107`: "Hoje dá para ir à janela" já existe e fecha a imagem, mas só no final "trabalho". Para todos, em `epilogo_vivo.rpy:243`, o celular do quarto oferece "Mandar os oitocentos" ou "Levar no domingo". A Vó responde com a foto da caderneta, janeiro riscado, e uma frase conforme `abertura_motivo`.

## Produção
- **Imagem nova:** a vista da ponte em camadas (céu, morros, água, moldura do ônibus), o detalhe das notas e a foto da caderneta. `transito_ponte_manha.webp` é a via do campus com sol alto e não serve.
- **Água e som:** a animação pode ir também para `praia_areia_*`; com movimento reduzido, fica parada. Gravar as emendas da ponte e uma fala da Vó, na voz já aprovada.
- **Para o dono decidir (fatos novos):** curso e período, a monitoria, os R$ 800, a avó a duas horas do Rio e quem joga ter vindo de lá.
- **Ligação com a H04:** a avó aparece antes do áudio da semana 2, que não achei na versão principal. A caderneta e a gaveta já estão nos textos aprovados. Em um recado da semana 8 ela pergunta "Pagam, né?"; com esta abertura, ela já sabe que há bolsa, e a frase pede ajuste.

## Ponto mais fraco
O começo depende da avó. Se a voz ou a foto dela não agradar, a abertura perde a graça e a dívida vira informação. E a melhor imagem ainda não existe: sem a água bem feita, são 90 segundos de texto numa janela.
