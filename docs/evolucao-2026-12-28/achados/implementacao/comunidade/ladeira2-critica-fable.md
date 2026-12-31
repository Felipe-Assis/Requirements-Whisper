# Rua da Ladeira, segunda passada: crítica cruzada (Fable)

Três achados: o Pontes abre na semana 4; o ponto de ônibus do jogo não serve para a cena de cima; quase toda pessoa conhecida já tem outro endereço no mapa.

## 1. O que ficou forçado

- **O ponto do ônibus, na laje. Corto.** Placa num lugar e fila em outro é a missão repetida, e "Aquela pessoa sou eu" entrega a moral.
- "…porque robô que acerta de primeira não tem graça": corto. "Atenção que vai ter repetição" já mostra.
- "…porque de baixo o giz fica achatado": corto. Aline diz "Deixa eu copiar antes que estacionem em cima."
- "As tampinhas são a prova visível": ficam as tampinhas, mas ninguém comenta a diferença. Samuel põe a segunda e solta "Ih."
- "Ninguém comenta a vista sai do contrato": não sai, muda. **Ninguém elogia a vista.** Fala-se dela como relógio.

## 2. A laje no meio

Segura, e é melhor no meio do que no fim, onde eu a tinha posto: esperar o Bento dá motivo para parar, e a chegada dele dá a saída. Cabe com **um motivo dito e uma escolha**.

- Motivo dito: o da Yasmin, ver o Bento chegar. O da Aline só aparece: ela sobe com o papel.
- Escolha: "mostrar onde você trabalha" ou "só segurar a folha". As duas da junção não cabem juntas: uma olha a cidade, a outra a rua de baixo.

## 3. O que se vê

A ordem da esquerda para a direita está certa.

- **Cais e ilha não ficam "à esquerda, longe".** Em `mapa_cidade.rpy`, Torre (1180,600), Cais (1590,470) e instituto (2390,520) estão quase na mesma linha vistos do Pontes (350,570). O guindaste aparece logo atrás da Torre. Na borda esquerda ficam as chaminés da Subestação do Caju (1380,270), que `images/mapa/cidade_base.png` desenha.
- **Pão de Açúcar:** o pico alto à esquerda e o morro menor à direita, como em `cidade/onibus_janela_tarde.webp`. O mapa mostra o inverso porque olha do sul.
- **Subida e descida:** em `r19/largo-b2.webp` e em `favores/bg/pontes_exterior.png` a rua sobe para a direita. Da laje, que olha de volta, a subida fica à esquerda e o telhado do Pontes embaixo, à direita. A estátua fica à esquerda, fora do quadro. No conserto, "o mar fica do outro lado" vira "às costas de quem olha o tabuleiro".

**Hora.** `sol_baixo()` vale das 17h30 às 19h (`state_time.rpy:35`). O sol fica atrás de quem olha, atrás do morro: sem disco no quadro, largo já na sombra, luz dourada na mureta e nos prédios do Centro. É leitura minha da posição do morro, não fato do jogo.

**O ponto.** `cidade/onibus_ponto_manha.webp` tem abrigo de metal, avenida plana e a padaria do outro lado da rua. Não tem placa em poste nem fila no toldo.

## 4. Samuel

Funciona como um só, com uma voz: locutor implicante, alto. O "narra baixinho" do Nico sai. Fala quando um robô para e quando pede a repetição, e tem uma discussão só, a do chão que muda.

Tira palco onde a junção não olhou: a laje é dele. Lá em cima, quem aponta e diz as falas de relógio é a Yasmin. Samuel fica com o "Sem graça." Ele não toca nos cartões, e a última palavra de cada troca é dela.

## 5. Visitantes

O Pontes abre na semana 4 (`favores_historias.rpy:95, 99, 123`): sobram cinco semanas. Hora fixa, como a da Astra, não serve: nas semanas 6, 7 e 8 nenhuma hora é comum às três rotas (`fatos.json`, `semanas`).

| Semana | Quem | Quando | Não vem se |
|---|---|---|---|
| 4 | Edson | até 15h30, almoço | nada; no Corporativo, o prédio o ocupa da 5 à 7 (`intermissoes_corporativo.rpy`) |
| 5 | Seu Ademar | tarde de chuva, mesa sob o toldo | etapa do cineclube aberta (5–6) |
| 6 | Rafa | qualquer hora, inclusive à noite | encontro da praça pendente (4–8) |
| 7 | Rayane | de dia | Startup: orla pendente (4–8) |
| 8 | ninguém | | |

**Saem Sérgio e Antônio.** A casa rosa agora é a do Samuel, sem caixa de puxadores. Antônio precisa de um ofício que o largo não tem, e a sexta às 14h45 esbarra no horário das 15h da página dele (`12_academia.rpy:45`).

Mantenho a regra da Astra: quem o mapa já mostra em outro lugar não vem. Por isso a cena tem de funcionar entre desconhecidos; a fala de reencontro é sobra.

## 6. As seis semanas

**A visita de cima cabe em qualquer bloco até as 19h, inclusive no dia da sala. O relógio escolhe a luz e a fala do Bento, não a missão.**

Com "a visita espera", perde a missão quem faz a sala na 7 da Saúde, na 6 da Startup ou na 8 do Corporativo. Antes das 17h, Bento chega dizendo "Tô no almoço. Tenho vinte minutos e um cachorro." Custo: a laje ganha uma versão de dia.

## 7. Falas

- Samuel: "Ontem tinha uma moto bem aqui. Chão muda, ué."
- Yasmin: "Quando o Pão de Açúcar some, a vizinha recolhe a roupa."
- Corporativo: "Naquela que pisca? É tu que acende?"
- Rafa: "Não espalha lá em casa, senão vira fila."
- Seu Ademar: "Ele disse que sai quando perder. Eu devia ter perguntado quando foi a última vez."
- Mãe do Samuel: "Terceiro degrau, hein."

As outras ficam.

## 8. Jogos do celular

Cabe como comentário, não como desafio. Placar a giz na parede é pontuação numa missão que prometeu não ter, e é mais um estado para guardar.

Uma troca só, no passeio, a partir da semana 5, quando o Pingo já tem os 10 pontos (`joguinhos.rpy:86`), e só para quem conhece o Bento e já jogou "Xô, Pombo!":

- Abaixo de 10. Samuel: "Tu perdeu pro Pingo?"
- Com 10 ou mais. Samuel: "Ganhou de um cachorro. Parabéns."
- Nos dois casos, Yasmin fecha: "Ele jogou com a pata. Com a pata vale o dobro."

Quem nunca jogou não ouve nada. Fora da sala, do largo e da laje, que já estão cheios. Se for para escolher, prefiro deixar de fora a ganhar um placar.
