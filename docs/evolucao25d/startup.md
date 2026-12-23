# Rota Startup em profundidade (st_02 a st_18 e tempo livre)

Escolhas feitas antes de produzir, em 23/12/2026. A `st_01` já estava aprovada e não muda. Quarto, cozinha e
rua são do grupo da Saúde.

Regra do grupo: o plano aberto é a arte original, com gente em distâncias diferentes; o plano próximo só entra
quando a conversa se junta em volta de alguma coisa. Duas cenas seguidas no mesmo lugar não repetem o plano de
abertura nem a posição de quem fala.

## Planos

| Plano | Lugar | Horários | Arte |
|---|---|---|---|
| Aberto | coworking, aquário, café, copa, terraço, auditório | os originais | original |
| Mesa | coworking, o plano aprovado na `st_01` | manhã, tarde, noite | tarde e noite novas |
| Parede | coworking, ao longo do vidro com post-its | manhã, tarde | nova |
| Bancada | coworking, mesa de trabalho junto à janela | manhã, tarde, noite | nova |
| Quadro | aquário, da ponta da mesa para o quadro branco | dia | nova |
| Mesa do aquário | sentado à mesa, de frente para a janela | dia | nova |
| Mesinha | café do térreo, junto à janela | tarde | nova |
| Mesa da copa | sentado à mesa comprida | almoço | nova |
| Mureta | terraço, junto ao guarda-corpo | noite | nova |
| Coxia | auditório, ao lado do palco | dia | nova |

## Cena a cena

**st_02, reunião do ciclo.** (a) todos sentados, de frente; (b) três momentos: Vinícius entra pela porta e vem
até perto, Tainá escreve no quadro ao fundo, a equipe à mesa; (c) tudo visto de fora, pelo vidro. Escolhida: b.
A distância conta a cena: ele ocupa a tela e some, e quem conduz é quem está no quadro.

**st_04, preparação.** (a) as duas de pé diante da mesa; (b) Lorena pequena, colando papéis lá no fundo, corte para
a parede e depois para a mesa; (c) só detalhes dos montinhos. Escolhida: b.

**st_05, entrevista.** (a) mesa vista de cima; (b) sentado à mesa: Bia do outro lado, Tainá ao lado, grande, e
Vinícius de pé perto da janela até se debruçar no desacordo; (c) alternar rosto de um e de outro. Escolhida: b. A
câmera se aproxima da Bia só no relato.

**st_06, classificação.** (a) manter o aberto, com a parede pequena; (b) plano da parede, com as quatro colunas do
quadro da cena desenhadas em tamanho de gente, e à tarde Lorena sentada ao lado; (c) mesa com os papéis. Escolhida: b.

**st_07, café.** (a) balcão; (b) aberto na descida e mesinha da janela, com a cesta entre os dois; (c) calçada.
Escolhida: b. O balcão fica de fora porque é a solução do café da Saúde.

**st_09, histórias.** (a) tudo na mesa; (b) começa na parede, com o cartão coral, vai à bancada para o protótipo do
Davi e volta à parede quando o cartão anda; (c) os três em pé no aberto. Escolhida: b.

**st_10, almoço.** (a) bufê de frente; (b) aberto na chegada, depois sentado na roda escolhida, com Vinícius de pé lá
atrás, de passagem; (c) uma roda em cada canto do aberto. Escolhida: b.

**st_11, inspeção.** (a) parede outra vez; (b) mesa à tarde, Lorena sentada com o tablet e Tainá de pé atrás; à noite,
aberto com Lorena sozinha sob a luminária; (c) sofá. Escolhida: b. A sala vazia à noite é o que a cena tem de novo.

**st_13, arquitetura.** (a) diagrama e três em fila; (b) parede com Otávio ao lado do desenho; à tarde Vinícius
aparece longe, de braços abertos, e a negociação é à mesa; fim com Otávio sentado; (c) tudo à mesa. Escolhida: b.

**st_14, comemoração.** (a) só o aberto; (b) festa no aberto, com cada um numa distância, e as duas conversas baixas na
mureta; (c) roda nos puffs. Escolhida: b. Festa é longe e larga; conversa séria é perto e contra a cidade.

**st_15, gestão.** (a) repetir a `st_02`; (b) quadro com Otávio sentado em primeiro plano, mesa quando Vinícius traz
a métrica, bancada no fim da tarde; (c) aberto. Escolhida: b.

**st_16, codificação.** (a) mesa comprida; (b) bancada da janela: Davi sentado digitando e Otávio de pé, atrás; à noite,
os três na mesa sob as luminárias; (c) tela em primeiro plano. Escolhida: b.

**st_17, testes e segurança.** (a) bancada de novo; (b) mesa de manhã, com Lorena sentada perto e Otávio na ponta,
longe; à tarde, bancada; à noite, a sala vazia; (c) parede. Escolhida: b.

**st_18, lançamento.** (a) auditório só de frente; (b) aberto com três distâncias, mesa com as lojas, aberto no pico;
no demo day, plateia, coxia para ajudar alguém antes do pitch, palco no plano atual e coxia na despedida; (c) palco
em close. Escolhida: b.

**st_03, st_08 e st_12** se passam no quarto, na cozinha e na rua, que são de outro grupo. Não mudam aqui.

**Tempo livre (s01 a s08 e mentoria).** As conversas usam a escala do lugar onde acontecem, sem plano novo. Os rótulos
continuam dizendo esquerda, centro e direita; `planos_posicao` troca isso pelos pontos de cada lugar. Na sala de vidro,
na copa e no auditório, a mesa ou as cadeiras pintadas foram recortadas, para a pessoa ficar atrás delas.

O pitch da `st_18` ficou na coxia, com o palco escuro, e volta à plateia só quando os números aparecem no telão. O
enquadramento que já existia para esse momento foi mantido.

## Como usar

`game/data/planos_startup.rpy` guarda os planos. A cena diz só o nome do lugar:

```
scene bg startup_coworking_janela
show st_techlead neutral at st_lugar("atras")
show st_mobile sentado at st_lugar("digitando")
with corte_de_plano
```

- `st_anda("porta", "perto")`: a pessoa entra andando entre dois pontos. Com transições desligadas, já aparece no fim.
- `st_montinhos`, `st_vidro_triagem`, `st_vidro_desenho` e `st_quadro_ciclo`: o que está escrito na parede ou no quadro.
- `st_demoday_luz`: escurece o fundo e as cadeiras da frente juntos.
- Quem fala não usa lugar com escala menor que 0,48: o rosto ficaria com menos de 110 px.
- As poses sentadas acabam na coxa e só servem atrás de uma mesa. Numa cena à mesa a pose não troca a cada fala;
  a boca e os olhos continuam vivos.

- A ordem é `show`, `with`, `cam25_foco` ou `cam25_sai`. Câmera que anda durante um `dissolve` mostra a pessoa duas
  vezes. Mudou a pose de quem já está na tela: `with None`, e o `dissolve` fica para quem entra, para o fundo e o plano.

Para gravar as transições de uma cena, `game/tests/fotos_startup.rpy` com `RW_FOTOS_ANIMA=1`.

Para ver um plano com pessoas sem abrir o jogo:

`python tools/cenarios/planos_startup.py <staging> --previa saida.jpg casarao_reuniao_mesa frente=st_estudante/sentada`

## Poses novas

Tainá escrevendo no quadro e sentada; Davi sentado e digitando de lado; Lorena sentada com o tablet e colando um
papel; Otávio sentado e apoiado na mureta; Vinícius debruçado na mesa; Bia sentada com o celular.

Escala do corpo antes de caber em 1024x1536, para o rosto sair do tamanho do elenco: Tainá sentada 0,56 e no quadro
0,985; Davi sentado 0,54 e digitando 0,53; Lorena sentada 0,51 e com o papel 0,94; Otávio sentado 0,55 e na mureta
0,98; Vinícius na mesa 0,53; Bia sentada 0,55. As sardas da Lorena foram postas por script, porque a geração as perdeu.

Foram 30 imagens no Codex: 18 de cenário (fundos, móveis e horários), 10 de pose e 2 folhas de rosto.
