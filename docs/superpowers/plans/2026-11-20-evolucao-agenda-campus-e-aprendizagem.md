# Evolução da agenda, do campus e da aprendizagem

**Objetivo.** Tornar o planejamento da semana útil, variar o que o jogador faz e tornar visível a consequência das escolhas no trabalho e na cidade.

**Base.** Revisão do código em `e1b183fd`, sobre a edição 1.8.0-trilhas. Este plano parte do piloto de critério já integrado na Startup. As etapas abaixo são propostas. [Revisão anterior](../../validacao/revisao-jogo-2026-11-19/implementacao.md) · [Guia de atividades](../../guia/minigames.md)

## O que já funciona e onde perde força

| Sistema | O que o jogo oferece agora | O que valeria mudar |
|---|---|---|
| Virada de semana | Ao fim de cada uma das semanas 1 a 7, o jogador pode revisar a próxima agenda ou seguir com a atual. Na conversa, o mentor confirma a combinação e pode autorizar o grupo na quinta. | Quando só houver consulta e nenhuma decisão real, tirar o menu obrigatório do caminho. Quando houver escolha, mostrar a próxima atividade de trabalho e o que mudou desde o último acordo. |
| Noites reserváveis | Nas semanas 2 a 4, há janelas de 90 minutos na terça e na quinta, com exceção da Saúde na semana 2. Aula na quinta, grupo na terça ou na quinta após autorização. Uma atividade reservada por noite. Reservar é gratuito. Participar da aula custa 60 minutos e 1 de energia. O grupo custa 45 minutos e 1 de energia. Faltar fica no histórico e o estágio segue. | Mostrar o que a pessoa poderá fazer com o tempo e a energia que vai gastar. A reserva de aula ainda anuncia “Vivência universitária”. O tema sugerido só aparece na entrada da noite. |
| Aula aberta | Três folhas com ações diferentes. Hierarquia reorganiza uma interface e confere o feedback. Critério compara duas respostas ao cancelar um lembrete. Capacidade compara 105 minutos de tarefas com uma janela de 90. Debater, experimentar e consultar um exemplo usam a mesma folha. | Manter os três conceitos e melhorar a sequência. Hoje mudar o modo muda a orientação mais do que muda a ação. Um reencontro vale mais se oferecer um caso diferente ou um resultado para discutir. |
| Caderno e laboratório | As folhas indicam se a ideia está guardada, preparada ou aplicada. A consulta gratuita permite preparar apoio. Nas noites das semanas 3 e 4, o laboratório pode mostrar antes o mesmo defeito do lembrete que aparece na aula de critério. | Se a pessoa já viu o defeito, abrir a comparação com a versão corrigida. Se o caderno já tem todas as folhas e a visita só oferece releitura, dar destaque à consulta gratuita antes da atividade de 60 minutos. |
| Grupo de estudos | O colega muda por rota. É possível escolher sala ou biblioteca, receber acompanhamento e combinar leitura de 30 minutos no próximo bloco livre. O grupo já reage a leitura realizada, convite pendente ou vencido, descoberta da bancada ou aplicação registrada. Assuntos já conversados ficam registrados. | Antecipar na agenda o motivo concreto do reencontro quando houver um assunto disponível. Quando for convivência, apresentar a opção como tal. |

[Agenda no roteiro e na tela](../../../game/scripts/mechanics/agenda_semanal.rpy) · [Regras de reserva e presença](../../../game/logic/agenda_semanal.rpy) · [Aulas e aplicação](../../design/aulas-universidade.md) · [Histórico do grupo](../../../game/logic/mundo_rotina.rpy#L37)

**Diagnóstico.** A agenda é útil como calendário e como negociação de compromisso. Seu valor como planejamento depende de saber o que virá naquela semana. A aula tem variedade suficiente para uma primeira passagem pelos três temas. Seu retorno fica mais forte quando a operação no estágio recupera o que a pessoa escolheu investigar. O custo de uma nova visita precisa ser proporcional à novidade apresentada.

## Como ficaria uma semana jogável

Na virada para a **semana 3 da Startup**, a agenda informa que a equipe vai inspecionar histórias e que existe uma aula de critério na quinta. Mostra a duração, o custo de energia e uma descrição concreta, como “Compare duas versões de Cancelar e veja se a lista foi preservada”. A pessoa pode guardar a noite, trocar pelo grupo quando houver autorização ou reservar a aula e escolher outra folha quando chegar. Uma alteração relevante pode aparecer na conversa de mentoria. O horário e a conversa respeitam o que a história já confirmou.

Na aula, quem viu a bancada com defeito começa comparando a versão corrigida. Ao sair, o caderno pode guardar a observação “o botão disse Cancelado, mas um item sumiu”. Na semana 6, a oficina já oferece o cancelamento de um gasto e o recibo com os dois totais. Davi usa o resultado observado. A próxima interação opcional usa outro contexto: cancelar uma troca de horário depois que uma reserva já existe. A pessoa prevê o que deve permanecer, experimenta e compara o horário e o estado da reserva. Uma resposta aceita pode ser “continua no mesmo horário e confirmada”. Se a interface disser “Cancelado” mas perder o horário, isso é uma falha que o jogador pode apontar. A comparação usa uma amostra fictícia sem alterar a agenda real.

Quem faltou à aula pode fazer a oficina e o caso novo, com a mesma ajuda disponível. O caminho com aula acrescenta a possibilidade de reconhecer e explicar a relação. Descansar ou passar tempo com alguém também pode ser uma boa escolha para aquela partida.

## Entregas em ordem

### 1. Fazer a agenda orientar uma decisão

- [ ] Em `game/scripts/mechanics/agenda_semanal.rpy`, mostrar na abertura **próximo compromisso conhecido, noites disponíveis e o que mudou**, com acesso à agenda inteira pelo notebook.
- [ ] Usar horários e estados existentes em `game/logic/agenda_semanal.rpy`. Onde não há noite reservável, mostrar o contexto no resumo ou no notebook e seguir com um avanço. Abrir a conversa da mentoria quando houver pedido, mudança de combinação ou escolha de conversar.
- [ ] Trocar a descrição genérica de aula por tema, ação e custo. Indicar quando for sugestão e manter a livre escolha de folha. No grupo, mostrar se é primeiro encontro, se há retorno novo autorizado pelos fatos da partida ou se é convivência.
- [ ] Verificar semana 2 da Saúde, quinta às 19h na Startup, semanas 5 a 8 sem noite inserida, reserva sem acordo, renegociação, falta e retomada de save legado. Conferir toque, teclado e texto maior. Reusar `agenda_semanal`, `cronologia_semanal` e `retomada_interface`.

### 2. Fazer repetição no campus mudar de conteúdo

- [ ] Em `game/scripts/mechanics/universidade.rpy` e `game/logic/universidade.rpy`, ligar a observação do laboratório à versão de comparação da folha de critério. Guardar a primeira observação como hoje. Identificar claramente exemplo assistido, ação executada e observação própria.
- [ ] Manter a revisão gratuita no notebook e na noite do campus. Dar prioridade a folhas novas ou a uma pergunta ligada a uma aplicação já registrada. Deixar a confirmação de custo antes da entrada. Distinguir sair da noite antes de participar de adiar a folha depois de entrar.
- [ ] Em `game/scripts/mechanics/mundo_rotina.rpy`, aproveitar os assuntos de retorno existentes. Quando só houver companhia, oferecer encerramento curto e, como piloto, uma conversa ou leitura breve com custo visível. Calibrar tempo e energia pelo que cabe no mesmo bloco, sem conceder a mesma recompensa de um estudo completo por abrir a tela.
- [ ] Testar primeira visita, discussão, exemplo, experimento, laboratório já visto, três folhas guardadas, grupo com e sem novidade e carga no meio da folha. Conferir cobrança única, presença e registros na suíte `universidade`.

### 3. Mostrar o que a pessoa aprendeu ao agir

- [ ] Na Startup, escrever o caso de reserva fictícia e integrá-lo ao retorno da oficina. Reusar as telas de comparar estado e ação. Registrar a primeira observação e o uso de ajuda nos mecanismos de aprendizagem existentes. Exibir a diferença entre escolher uma evidência correta e repetir uma solução mostrada.
- [ ] Nas três campanhas, mapear para cada missão de trabalho um conceito, uma ação observável e uma frase de fechamento. Priorizar os trechos onde hoje há muita explicação e pouca ação. No resumo semanal, reutilizar um feito real da partida, como um teste, uma revisão ou uma negociação, quando houver. Nas semanas sem evidência, usar somente a síntese do capítulo.
- [ ] Expandir em duas direções após validar o piloto. Na **Saúde**, trocar uma pergunta abstrata por comparar duas fichas, achar o obrigatório ausente e verificar se a recusa deixou o cadastro intacto. No **Corporativo**, alternar o perfil de quem consulta um chamado e comparar consulta pública, estado interno e histórico. As escolhas e o acesso ao fim da história continuam disponíveis aos jogadores que pedem ajuda.
- [ ] No resumo final, acrescentar uma ou duas evidências concretas à distinção já existente entre resposta autônoma, revisão guiada e operação verificada. Rascunho e autoavaliação podem aparecer como parte da trajetória.
- [ ] Cobrir falha e acerto que têm efeitos distintos, ajuda, caso opcional ignorado, salvamento e reentrada. Usar `oficina_trocado`, `oficina_saude`, `oficina_farol` e `ponta_a_ponta`. Conferir que o caso de treino não altera o projeto real.

### 4. Variar os favores pelo que muda no mundo

- [ ] Auditar os quinze favores com três perguntas. O que a pessoa faz? O que muda? Onde ela percebe a mudança? Todos devem ter um fechamento reconhecível, seja técnico, criativo ou de convivência. Reusar as fichas existentes para evitar novas telas e múltiplos avisos ao final.
- [ ] Reaproveitar os exemplos da **Prova de consulta** e da **Copa**. Helena já comenta uma suposição específica. Na Copa, os times veem a regra e recebem a atualização. Pilotar **Catálogo** como outra forma de retorno: antecipar quem vai manter cada formato e pedir ao jogador conferir a primeira atualização feita pela pessoa responsável.
- [ ] Usar outras formas de consequência nas histórias sociais. Joice pode reconhecer onde a foto ficou. A Feira pode mostrar a consequência de devolver ou conservar uma pendência. O Varal pode mostrar a montagem e o que ficou reservado para outro dia. A conclusão tem a forma própria de cada história.
- [ ] Comparar duração, etapas que precisam de nova viagem, efeito dos prazos e número de avanços até a consequência. A campanha permite percursos diferentes. Os 15 favores já excedem a agenda de uma única partida. Conferir save/load, cancelamento e final sem favores pela suíte `favores_historias`. [Roteiros](../../roteiros/favores/README.md) · [Alcance do calendário](../../roteiros/alcance-e-ramificacoes.md)

### 5. Medir e decidir o que expandir

- [ ] Usar o kit atual para a oficina da Startup nos três estados de ausência, folha guardada e folha preparada. Usar também pelo menos um percurso que começa antes da reserva, para observar a escolha espontânea e se a pessoa percebe o custo.
- [ ] No começo e após a experiência, oferecer dois casos curtos e equivalentes, em contextos diferentes, sem revelar a solução no primeiro. Alternar os contextos entre participantes. Registrar ação, justificativa, ajuda e leitura do resultado. Separar lembrança imediata da capacidade de aplicar a ideia em outro caso.
- [ ] Perguntar antes da noite “o que você espera conseguir fazer?” e depois “o que você faria diferente no projeto?”. Para a agenda, observar se a pessoa sabe informar compromisso, horário e consequência de faltar ou remarcar. Para a aula, observar se ela escolhe voltar sem instrução e que motivo dá.
- [ ] Como referência inicial, usar a meta exploratória do piloto anterior de pelo menos quatro de seis pessoas explicando a consequência sem ajuda. Registrar denominadores, familiaridade prévia, plataforma e casos sem resposta. Comparar com a versão de referência antes de generalizar. Se a pessoa reconhece a regra mas evita a noite, investigar custo, horário e alternativas sociais. Se ela não consegue demonstrar a regra, corrigir a devolutiva antes de multiplicar casos.
- [ ] Concluir a integração com lint, percursos completos de cada rota com e sem opcionais, saves de versões anteriores e smoke no candidato web em toque. Usar sessões humanas para ritmo, descoberta, transferência e conforto em aparelho. [Kit do piloto](../../validacao/revisao-jogo-2026-11-19/partidas-piloto.md) · [Protocolo](../../validacao/revisao-jogo-2026-11-19/playtest.md)

## Divisão do trabalho

| Frente | Modelo proposto | Integração |
|---|---|---|
| Agenda e apresentação da noite | Claude Opus 5.5 na interface e GPT-6.2 Astra em estado e compatibilidade | Começa primeiro. Um responsável por `agenda_semanal.rpy` em cada rodada. |
| Campus e aplicação na Startup | GPT-6.2 Astra em regras e evidências. Claude Opus 5.5 em interação e revisão visual. | Campus e oficina compartilham apenas o que o caderno já comprova. Integrar a oficina antes de expandir o retorno às outras rotas. |
| Roteiro das campanhas e favores | Claude Sonnet para revisão e redação por cena. GPT-6.2 Sol para conferências de referências e execução de testes definidos. | A matriz editorial pode avançar junto com a agenda. Integrar mudanças por rota para facilitar revisão de ritmo e saves. |
| Pesquisa e verificação | Claude Opus 5.5 na observação da interface e GPT-6.2 Astra no desenho de testes e na integração. | A expansão técnica depende de percursos verificados. A afirmação de aprendizagem depende de resultados com pessoas. |

Os modelos acima são escolhas de despacho. Na execução, registrar o identificador confirmado por tarefa. Reservar Claude Fable 5.2 para uma dúvida excepcional que sobreviva à investigação do responsável.
