# 1F, segunda entrega: sinais novos e lugar de cada um

Pedido do dono em 30/12/2026, depois de ver os nove sinais em cena:

> “Uma nova ideia de expressao é um coracao partido (💔), um brilho (✨), 💪 (pode deixar, confiança), 🙏 (rezando, alivio, agradecendo), 💤 (cansado ou com preguiça). Pode usar sua criatividade para elaborar outros tambem. Lembrando que esses sao os emotes que seram usados nas cenas por cima da cabeça do personagens e q podem tambem ficar alinhado (pequeno) por cima da foto no icone do smartphone nas conversas (se quiser expressar algum sentimento dos personagens). algum icone para indicar zangado ou irritado tambem. Ajustar tambem o posicionamento de alguns desses emotes como a nuvem de pensamento que tem as bolinhas alinhadas à esquerda mas q nao apontam para a cabeça do personagem, reduzir a distancia tambem. Talvez o posicionamento seja diferente para cada tipo de emote, alguns podem ficar mais perto da cabeça, à esquerda ou direita. Diferente da utilização de emojis nas conversas, q é livre de acordo com a personalidade de cada um.”

## Desenhos

Os nove aprovados continuam. Entram os seis dele e seis extras, no mesmo traço, papel e contorno, sem rosto, em 512 × 512 com fundo transparente.

| Nome | Desenho | Quando usar |
|---|---|---|
| `coracao_partido` | Coração vermelho rachado ao meio | Decepção, despedida, notícia triste |
| `brilho` | Três estrelinhas douradas de tamanhos diferentes | Encanto, orgulho, algo que ficou bonito |
| `forca` | Braço dobrado mostrando o muque | “Pode deixar”, confiança, coragem |
| `maos_juntas` | Duas mãos unidas | Agradecer, pedir por favor, alívio |
| `sono` | Três letras Z subindo e crescendo | Cansaço ou preguiça |
| `irritado` | Marca de veia saltada, em vermelho | Irritação que a pessoa tenta segurar |
| `bufando` | Dois jatos curtos de fumaça | Zangado de verdade |
| `suspiro` | Um sopro pequeno que se desfaz | Alívio depois do aperto, desânimo leve |
| `nota` | Nota musical | Bom humor, cantarolando |
| `chuvinha` | Nuvem pequena com três pingos | Desânimo, dia que deu errado |
| `foguinho` | Chama pequena | Determinação, competição |
| `confete` | Pedacinhos coloridos | Comemorar uma conquista |

- `forca` e `maos_juntas`: tom de papel neutro, como o da nuvem. O elenco tem peles diferentes, e a mão não pode parecer de outra pessoa.
- Cada um precisa ser reconhecido em 112 px e em 40 px, no claro e no escuro. `irritado` e `rabisco`, `bufando` e `suspiro`, `chuvinha` e `pensamento` não podem se confundir.
- Desenho que não ficar claro sai da lista. Diga qual e por quê.

## Lugar de cada um

Hoje todos usam a mesma conta: a base do desenho fica 8 px acima da cabeça e 35% do tamanho para o lado. A margem vazia do arquivo aumenta a distância, e nenhum desenho vira de lado. Por isso a nuvem de Kauã aponta para longe dele.

- Medir a distância pelo desenho visível, não pela caixa do arquivo.
- Guardar em `emotes.json`, por tipo: ponto de referência na cabeça, deslocamento, distância, inclinação, tamanho e se vira de lado. Valores em proporção da cabeça, para funcionar no plano aberto e no próximo.
- Encostar no cabelo é permitido. Cobrir olho, boca, mão, outra pessoa, relógio, caixa de fala ou folha, não.
- Quando o lugar preferido estiver ocupado, tentar o outro lado com o desenho virado, depois acima. Sem lugar, não mostrar.

| Sinal | Ponto de partida |
|---|---|
| `pensamento`, `reticencias` | Acima e ao lado, com a bolinha menor ou a ponta do balão quase tocando o cabelo e **apontando para a cabeça** dos dois lados |
| `lampada`, `confete` | Logo acima do meio da cabeça |
| `exclamacao`, `interrogacao` | Acima e um pouco ao lado, com leve inclinação para fora |
| `gota` | Junto da têmpora, na altura da testa, menor |
| `irritado` | No canto alto da testa, por cima do cabelo, menor |
| `tensao` | Colado ao alto da cabeça, do lado para onde o rosto não olha |
| `bufando`, `suspiro` | Ao lado do rosto, na altura da orelha, saindo para fora |
| `sono` | Nasce perto da cabeça e sobe na diagonal para fora |
| `coracao`, `coracao_partido`, `nota` | Acima e ao lado, perto do cabelo |
| `brilho`, `foguinho` | Ao lado da cabeça, na altura dos olhos ou acima |
| `forca`, `maos_juntas` | Ao lado da cabeça, na altura da orelha |
| `rabisco`, `chuvinha` | Bem em cima da cabeça, quase encostando |

Letra, número, `nota` e `sono` nunca aparecem espelhados: mudam de lado sem virar o desenho.

## Falas

- Rever os 89 momentos com a lista completa e trocar só quando o sinal novo disser melhor o que a fala diz. Pode propor momentos novos, com no máximo dois sinais por cena curta e nunca em falas seguidas.
- O sinal e o rosto precisam combinar. Dois casos já vistos: Jorge agradece a festa com coração e cara fechada, e Davi sorri acenando com `rabisco`. Conferir se existe pose melhor ou trocar o sinal. Pose é da frente do encaixe, então só proponha.
- Os textos da 1C estão mudando. Entregar por ID, como antes.

## Celular

O mesmo desenho pode aparecer pequeno no canto da foto da pessoa, para mostrar como ela está se sentindo. A 2A cuida da tela. Aqui, entregar os arquivos e a prova de leitura em 40 px sobre foto clara e escura.

Os emojis escritos dentro das mensagens são outra coisa: seguem livres, conforme a personalidade de cada pessoa. Não mexer neles.

## Entrega

- Prancha com os 21 sinais em 112 e 40 px, no claro e no escuro.
- Para cada sinal, o antes e o depois do lugar em cena real, à esquerda e à direita da pessoa, no plano aberto e no próximo, com Texto normal e maior.
- Suíte que falha se o desenho visível ficar longe da cabeça, cobrir o rosto ou apontar para o lado errado.
- Lint limpo, `evo_emotes` e `emotes_personagens` passando, relatório curto em `provas/1f/relatorio-2.md`. Commit local, sem push.

## Movimento de cada sinal

Pedido do dono em 30/12/2026: “Em particular, nas cenas os emotes podem ate ser animados (por exemplo, girando, pulsando, etc). Veja se faz sentido”.

Faz sentido. Hoje todos entram iguais, crescendo de 85% a 100% em 0,18 s, e ficam parados. Cada tipo passa a ter um gesto curto que ajuda a entender o sentimento.

| Sinal | Gesto |
|---|---|
| `coracao` | Duas batidas |
| `coracao_partido` | Entra inteiro, racha, e as metades se afastam um pouco |
| `brilho` | As três estrelas acendem uma depois da outra, com um giro leve |
| `forca` | O braço contrai uma vez |
| `maos_juntas` | Uma inclinação curta, como quem agradece |
| `sono` | Os Z sobem um por um e se desfazem |
| `irritado` | Dois pulsos secos |
| `bufando` | Os dois jatos saem da cabeça para fora, duas vezes |
| `suspiro` | Desliza para fora e se desfaz |
| `nota` | Balança de um lado para o outro |
| `chuvinha` | Os pingos caem, a nuvem fica |
| `foguinho` | A chama tremula |
| `confete` | Estoura e cai devagar |
| `lampada` | Acende e os raios abrem |
| `exclamacao` | Um pulo curto |
| `interrogacao` | Inclina e volta |
| `reticencias` | Os três pontos aparecem um a um |
| `pensamento` | As bolinhas aparecem primeiro, da cabeça para fora, e depois a nuvem |
| `gota` | Escorre um pouco pela têmpora |
| `rabisco` | Gira devagar |
| `tensao` | Os riscos descem e tremem de leve uma vez |

- O gesto acontece uma vez e o sinal descansa parado até sumir. Nada em repetição sem fim, nada piscando mais de duas vezes por segundo.
- Cerca de 1,8 s a 2,4 s no total, conforme o gesto. A fala nunca espera por ele, e avançar a fala o encerra na hora.
- Movimento pequeno: até 8% do tamanho no pulso, 10 graus na inclinação e 15 px no deslocamento. O giro do `rabisco` e o confete podem passar disso. Em nenhum instante o desenho cobre olhos ou boca.
- O ponto de apoio do gesto é o lado preso à cabeça. A bolinha da nuvem e a ponta do balão não se soltam do cabelo.
- Com o movimento desligado nas Preferências, transições desligadas ou avanço rápido, mostrar o desenho pronto e parado.
- Peças separadas (estrelas, Z, pingos, metades do coração) saem da mesma arte aprovada. Se o gesto com peças ficar pior que o simples, fique com o simples.
- No celular o sinal fica parado, para não disputar com a leitura.
- Sem som próprio.
- Não gastar processamento quando o sinal estiver parado.

Na entrega, incluir uma tira de quadros por sinal e um vídeo curto com os 21, na cena clara e na escura, mais a captura com o movimento desligado. Olhe as tiras antes de entregar.
