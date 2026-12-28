# E se o estágio continuasse depois da entrega?

**Se só couber uma aposta, faça o plantão da GranaGo.** Quero que o jogador consiga contar a um amigo por que o almoço da Bia sumiu e o que ele fez a respeito. Dá para testar isso com duas listas de gastos em papel.

As cenas abaixo são propostas. Os trechos citados mostram o que já existe, com caminhos relativos a `game/`. Os esforços são estimativas em semanas de trabalho de uma pessoa para a primeira versão jogável descrita, com arte reaproveitada. Os limites para abandonar cada ideia são sugestões para testes curtos, ainda sem resultados.

## 1. Depois do lançamento, você assume o plantão

1. Você está no casarão. A exclusão nova chegou a 10% de quem atualizou a GranaGo.
2. Você atende Bia. Ela ia apagar um almoço de R$ 20, mas tocou em cancelar. Você pede para ver a lista dela.
3. O jogo executa a ação na versão publicada. Se AL-18 sumiu, o total caiu de R$ 100 para R$ 80. Se ficou, há dois almoços com o mesmo recibo. Qual deles Bia reconhece?
4. Mais tarde, você decide com Otávio se desliga a novidade ou avança para 50%. No ônibus, Bia tenta de novo. Você vê a lista que ela levou para casa.

**Base.** Lançamento gradual em `story/rota_startup/st_18_lancamento.rpy:71`, gastos e cancelamento em `logic/oficina_trocado.rpy:10–15,36–60`, cópia publicada em `logic/entrega_projeto.rpy:40–49`.

**Falta** publicar antes da ligação, reproduzir a versão, dar uma saída para cada caso e oferecer ensaio local se ninguém publicou. **3–5 semanas** para um plantão. Risco de a falha render a única história interessante. **Corte** se, vendo as duas listas em ordem alternada, menos de 3 de 5 pessoas explicarem o efeito da versão e propuserem uma ação em ambos os casos. Absorve **3** e a retomada de **2** se o jogador puder reler e corrigir seu critério durante a ligação.

## 2. Uma turma inteira investiga o mesmo chamado

1. Você está no Grupo Vértice. Edson quer saber quem resolveu o chamado 48215. Na sala de aula, metade das duplas recebe a tela dele. A outra metade acompanha Ingrid na auditoria.
2. Você escolhe uma pergunta e anota uma hipótese antes de procurar a outra dupla.
3. O jogo mostra a cada lado uma parte da resposta. Edson vê o encerramento. Ingrid vê o autor “sistema” e as 72 horas sem retorno.
4. Mais tarde, vocês juntam as pistas, defendem a explicação diante de Valéria e entregam uma folha com a hipótese inicial e a prova que a mudou.

**Base.** O chamado existe em `logic/oficina_farol.rpy:30` e a descoberta em `story/rota_corporativo/co_17_testes_seguranca.rpy:267`.

**Falta** entrada direta, duas perspectivas, pausa para troca oral e folha sem nome, amizade ou nota. **2–4 semanas** para uma aula de 50 minutos, sem servidor. Risco de uma dupla resolver tudo sozinha. **Corte** se duas de três mesas, com cartões de papel, justificarem autor e motivo antes da troca. Absorve **10** e a abertura por problema de **5** no modo turma.

## 3. O jogador vira autor de casos

1. Você está no laboratório com Kauã. O chamado 48215 fecha com 72 horas sem resposta.
2. Você cria um desafio para outra pessoa. Muda o relógio para 71 horas e escreve o que espera encontrar no histórico.
3. O jogo entrega o caso ao colega no mesmo computador, esconde sua previsão e deixa o colega testar quando a rotina deve agir.
4. Mais tarde, vocês comparam as duas previsões com o histórico de 71, 72 e 73 horas. Você escolhe qual caso guardar para a próxima turma.

**Base.** A regra e a amostra estão em `logic/oficina_farol.rpy:21–24,30`. Hoje a amostra já começa em 72 horas.

**Falta** fazer a rotina consultar o tempo escolhido, permitir combinações válidas, separar previsão de resultado e guardar desafios locais. **4–6 semanas** para uma regra. Risco de o editor virar uma lista de exercícios idênticos. **Corte** se, com cartões de hora e retorno do solicitante, três duplas só conseguirem produzir o mesmo desafio. Absorve os testes de limite de **6** e a segunda pergunta de **1** nesse exercício.

## 4. A semana acontece mesmo quando você falta

1. Você está no campus numa quinta. Combinou 45 minutos de estudo em grupo. Emily pede ajuda para entender o cadastro sem CPF na recepção.
2. Você escolhe onde passar a noite. Se ficar no campus, testa com o grupo o que acontece quando falta o nome da mãe.
3. O jogo encena também o compromisso que seguiu sem você. Se foi à recepção, recebe o rascunho do grupo. Se ficou, recebe de Emily o relato do balcão.
4. Mais tarde, você conduz a reunião com a prova que trouxe. Pode pedir a outra antes de decidir o que o cadastro aceita.

**Base.** Acordo de quinta e duração em `logic/agenda_semanal.rpy:314,377`, casos em `logic/oficina_saude.rpy:19–20`.

**Falta** escrever a visita noturna, conferir deslocamento e horário, simular a atividade ausente e mudar quem apresenta cada evidência. **3–5 semanas** para uma semana com dois caminhos. Risco de parecer castigo. **Corte** se 3 de 5 pessoas recarregarem a escolha por medo de perder conteúdo obrigatório. Absorve **8** como regra recorrente e **4/12** apenas para compromissos afetados.

## 5. Três estágios, uma defesa na universidade

1. Você está no quarto depois de oito semanas. Rafa pergunta o que vale levar para o próximo estágio. Você guarda um caso do ByeByeFumo em que faltava o CPF.
2. Você entra na GranaGo e mostra a Tainá o que aprendeu sobre dados incompletos. Ela pergunta se dois almoços de R$ 20 bastam para concluir que houve duplicação.
3. O jogo põe os recibos ao lado do caso anterior. Você decide o que precisa confirmar com Bia antes de apagar qualquer coisa.
4. Mais tarde, no campus, Valéria traz o chamado 48215. Você usa os três casos para defender quando o sistema pode agir sozinho. Pode mudar de opinião ao ouvir Edson.

**Base.** Rotas separadas em `script.rpy:7–14`, entregas por rota em `logic/entrega_projeto.rpy:40–49`. Isso ainda não transporta escolhas entre partidas.

**Falta** criar uma carreira opcional, importar só casos escolhidos, aceitar qualquer ordem e escrever a defesa com exemplos disponíveis para quem jogou uma rota. **8–12 semanas** para um caso por empresa. Risco de exigir três campanhas para chegar à melhor cena. **Corte** se, após uma montagem curta, 4 de 5 pessoas preferirem começar do zero a levar um caso. Absorve **11** e parte de **2**.

## Ordem de investimento

Seguiria a ordem acima. O plantão testa consequência. A turma testa troca de informação antes de investir no editor. A quinta testa continuidade dentro de uma partida antes de ligar três. Manteria **7** e **9** independentes, além dos trechos de **1, 2, 4, 5, 6 e 12** fora dessas cenas.

**Deixaria de fora desta rodada** a voz integral do elenco, pela revisão de cerca de 5.570 falas, 510 delas variáveis segundo o levantamento da equipe. Também adiaria celular e tradução das cerca de 135 mil palavras. Ambos ampliam o público potencial. Eu só financiaria essas edições depois de observar uma turma impedida de jogar pelo aparelho ou pelo idioma.
