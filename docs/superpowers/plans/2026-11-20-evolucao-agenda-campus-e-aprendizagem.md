# Evolução da agenda, do campus e da aprendizagem

**Objetivo.** Tornar o planejamento da semana útil, variar o que o jogador faz e tornar visível a consequência das escolhas no trabalho e na cidade.

**Base.** Revisão do código em `e1b183fd`, sobre a edição 1.8.0-trilhas. Este plano parte do piloto de critério já integrado na Startup. As etapas abaixo são propostas. [Revisão anterior](../../validacao/revisao-jogo-2026-11-19/implementacao.md) · [Guia de atividades](../../guia/minigames.md)

## Diretriz de design

Toda atividade que pedir uma escolha relevante deve mostrar **o que aconteceu, por que importa e onde isso pode reaparecer**. Na missão técnica, a consequência pode ser uma lista que perdeu um registro, um acordo de escopo que mudou ou uma autorização que barrou uma operação. Num favor, pode ser a luminária que voltou para a dona, a foto que continua privada ou uma conversa diferente com a pessoa reencontrada. O fechamento usa a fala, o objeto ou o cenário mais natural para a cena.

| Decisão | O que se vê logo depois | O que fica na partida |
|---|---|---|
| Reservar, combinar, remarcar, participar ou faltar | Horário, motivo, custo e situação daquele compromisso | Reserva atual, último acordo confirmado e presença ou ausência. A mentoria pode lembrar a mudança uma vez e propor o próximo passo. |
| Ler, experimentar ou levar uma ideia da aula | Resultado da folha e opção de guardá-la | Observação no caderno. Ao aplicar no estágio, guardar a operação, seu resultado e a revisão que foi testada. |
| Investigar, escolher ou corrigir numa missão técnica | Evidência do antes e depois, inclusive quando o caso falha | Primeira tentativa, ajuda recebida, estado demonstrado e mudança autorizada. Uma revisão posterior acrescenta evidência ao histórico. |
| Aceitar, adiar, recusar ou concluir um favor | Resposta da pessoa e resultado possível naquela etapa | Etapa, acordo, posse, consentimento e escolha de destino. O próximo encontro só menciona o que a pessoa sabe e o que de fato ocorreu. |

Reusar os registros existentes de agenda, aprendizagem, universidade, favores, posse e convivência. Usar variáveis de partida para os fatos do roteiro e preferências persistentes para opções de interface. Conferir o mesmo resultado após save/load e rollback. Um save antigo com informação ausente recebe uma fala neutra ou recupera um fato documentado. O jogo continua completo sem aula, ajuda ou favor, e as escolhas fora da trilha técnica podem valer por convivência, tempo ou confiança.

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

## A disciplina e as oficinas do campus

**Nome proposto para o curso aberto: Laboratório de Computação Aplicada.** O protagonista já cursa Engenharia de Software e consulta material da disciplina em várias cenas. O curso aberto seria um complemento de extensão dentro da história, com uma ementa curta no notebook e uma apresentação na primeira visita. A optativa **Projeto e Sociedade** e a prova de Helena têm um papel próprio. O curso aberto apresenta o que se pode experimentar e onde aquilo pode ser útil, usando as janelas atuais. [Disciplina na rota Saúde](../../../game/story/act3_especificacao/scene_13_retorno_casa_sem3.rpy#L46) · [Disciplina na Startup](../../../game/story/rota_startup/st_08_casa_sem2.rpy#L60) · [Prova da optativa](../../roteiros/favores/02-prova.md)

| Aula | O que a pessoa faz | Aprendizado e retorno possível |
|---|---|---|
| **Interface e acessibilidade** · tema atual | Reorganiza título, lista e resposta e procura o próximo passo. Compara também a leitura com fonte maior. | Hierarquia ajuda a encontrar uma ação. Feedback comunica o resultado. A ordem escolhida pode ser recuperada no organizador da Startup ou numa revisão de tela. |
| **Critério e teste de estado** · tema atual | Cancela em duas versões da mesma folha e compara o que ficou na lista. Se já viu o defeito no laboratório, começa pela versão corrigida. | Um critério precisa de situação, ação e resultado verificável. A hipótese reaparece na oficina do gasto já implementada e, depois, no caso novo da reserva. |
| **Capacidade e escopo** · tema atual | Organiza cartões de 45, 30 e 30 minutos numa janela de 90. Decide o que entregar, adiar ou renegociar, com motivo. | A capacidade limita a promessa. O item que ficou de fora reaparece como pendência na conversa com a mentoria ou no planejamento da rota. |
| **Algoritmos e estruturas de dados** · primeira aula nova | Processa uma lista de solicitações com ordem de chegada, prioridade e empate. Ordena os cartões, executa a regra e confere o rastro. Compara dois pedidos de mesma descrição e IDs distintos para decidir se são duplicados. | A regra de ordenação e o desempate mudam quem espera. A identidade de um item é diferente de sua descrição. No Corporativo, comparar uma fila de chamados; na Startup, identificar o mesmo gasto reenviado sem reunir compras diferentes. |
| **IA aplicada e avaliação de erros** · primeira aula nova | Compara duas sugestões de triagem em oito chamados fictícios, dos quais três são urgentes. Uma reconhece só um dos urgentes e gera zero alarmes falsos. A outra encontra os três e produz dois alarmes falsos. Ambas acertam seis de oito. O jogador escolhe quais revisar e justifica onde manter a confirmação humana. | A mesma taxa de acerto esconde erros com custos diferentes. A sugestão pode orientar uma fila sem concluir o chamado. A equipe do Corporativo pode retomar a distinção no projeto. Se o debate tocar a Saúde, usar tarefas administrativas fictícias. |
| **Redes e consistência** · expansão posterior | Repete um envio após perder a resposta e compara recibo, lista e identificador. | Uma falha de comunicação deixa dúvidas sobre o estado. Repetir a mesma solicitação pode gerar duplicidade. A Startup recupera o incidente do ônibus e compara com a correção. |
| **Dados e privacidade** · expansão posterior | Compara quem pode ler, publicar ou retirar uma informação fictícia e verifica o que permanece no histórico autorizado. | Consentimento e permissão têm alcance. A Saúde e o Corporativo já têm casos que podem recuperar essa distinção. |

As sugestões de IA serão respostas locais e reproduzíveis, com dados fictícios. Cada aula pode ser experimentada sem escrever código. Quem quiser pode consultar o rastro ou uma explicação de um passo. A agenda apresenta um tema recomendado pelo próximo problema conhecido e a pessoa mantém a escolha. As primeiras cinco folhas formam o catálogo inicial proposto. Conforme as janelas e as escolhas, cada partida pode ver um subconjunto. Atualizar descrições e testes que hoje presumem três folhas.

Para variar o ritmo, **debater** serve para comparar duas justificativas defensáveis, **experimentar** permite executar uma previsão e observar o resultado, e **ver um exemplo** mostra o rastro e oferece uma pequena variante. No caderno, guardar o que a pessoa observou, com indicação de exemplo, tentativa própria ou revisão. A oficina do estágio registra uma aplicação à parte. Em um retorno, reaproveitar a nota ou apresentar uma variante que justifique a visita.

## Como ficaria uma semana jogável

Na virada para a **semana 3 da Startup**, a agenda informa que a equipe vai inspecionar histórias e que existe uma aula de critério na quinta. Mostra a duração, o custo de energia e uma descrição concreta, como “Compare duas versões de Cancelar e veja se a lista foi preservada”. A pessoa pode guardar a noite, trocar pelo grupo quando houver autorização ou reservar a aula e escolher outra folha quando chegar. Uma alteração relevante pode aparecer na conversa de mentoria. O horário e a conversa respeitam o que a história já confirmou.

Na aula, quem viu a bancada com defeito começa comparando a versão corrigida. Ao sair, o caderno pode guardar a observação “o botão disse Cancelado, mas um item sumiu”. Na semana 6, a oficina já oferece o cancelamento de um gasto e o recibo com os dois totais. Davi usa o resultado observado. A próxima interação opcional usa outro contexto: cancelar uma troca de horário depois que uma reserva já existe. A pessoa prevê o que deve permanecer, experimenta e compara o horário e o estado da reserva. Uma resposta aceita pode ser “continua no mesmo horário e confirmada”. Se a interface disser “Cancelado” mas perder o horário, isso é uma falha que o jogador pode apontar. A comparação usa uma amostra fictícia sem alterar a agenda real.

Quem faltou à aula pode fazer a oficina e o caso novo, com a mesma ajuda disponível. O caminho com aula acrescenta a possibilidade de reconhecer e explicar a relação. Descansar ou passar tempo com alguém também pode ser uma boa escolha para aquela partida.

## Fechamento com a mentoria

As passagens das semanas 1 a 7 usam a mesma entrada. O resumo pode abrir com uma fala curta sobre algo que a pessoa fez, um resultado do trabalho que a mentoria conhece e o próximo compromisso anunciado. Se houve uma mudança, a pessoa vê **o que estava combinado, o que propôs e o que ficou decidido**. A opção direta “Seguir para a próxima semana” fica disponível. “Rever as próximas noites” e “Conversar com a mentoria” aparecem conforme as ações que podem ser feitas. Se a pessoa marcou uma aula e depois faltou, a conversa pode oferecer outra data quando houver janela. Faltar não altera automaticamente o acordo e não tira acesso à história. O fim da semana 8 passa ao balanço do estágio.

Exemplos de texto em cena:

- **Aula:** “Quinta, 18h30 · Quando cancelar apaga um item” e, abaixo, “60 min · 1 de energia ao participar”.
- **Renegociação:** “Você queria trocar a aula pelo grupo. Na quinta dá para fazer os dois, mas o seu horário só comporta um. Qual você quer reservar?” Depois de confirmar, “Quinta · estudo em grupo combinado”.
- **Falta e retorno:** “Na terça você não pôde vir. Se ainda quiser estudar com a turma, a gente pode ver a próxima terça.” Só mencionar a data se o calendário comportar a opção.
- **Semana sem encontro:** “A próxima conversa é no escritório, com a equipe de implantação.” Usar dia e hora somente se a cena estabelecer esses dados.

O caderno deve mostrar primeiro o que está valendo agora e permitir reler o acordo anterior. Manter o mesmo sentido no mapa, no chat e no resumo. Evitar mensagens em cascata. Uma fala contextual ou uma linha no calendário basta.

Continuar usando a cartela atual nos cortes que mudam fase ou objetivo e a luz, o áudio e a primeira fala para marcar deslocamentos. Conferir leitura em toque, teclado, texto ampliado e movimento reduzido. Respeitar o autosave opcional e sua confirmação discreta. Guardar a escolha na hora em que ela é confirmada, de modo que a consequência esteja presente ao carregar e possa ser revertida quando a pessoa voltar pelo histórico. [Cronologia e transições](../../validacao/revisao-jogo-2026-11-19/transicoes.md) · [Autosave](../../../game/logic/autosave_marcos.rpy)

## Missões principais nas oito semanas

Cada linha indica um candidato a momento interativo e o lugar onde seu resultado volta a aparecer. Nem toda cena precisa de uma atividade. O primeiro ciclo usa uma prova de conceito por rota, aproveitando as bancadas e os artefatos atuais. [Saúde](../../roteiros/saude.md) · [Startup](../../roteiros/startup.md) · [Corporativo](../../roteiros/corporativo.md)

| Semana | Saúde | Startup | Corporativo |
|---|---|---|---|
| **1. Entender o problema** | Comparar um relato e um registro de atendimento. Guardar uma pergunta para a entrevista. | No ônibus, reproduzir o gasto duplicado. Levar a anotação de dois toques à entrevista. | Inspecionar um chamado antigo e anotar uma regra cujo motivo se perdeu. A dúvida volta na especificação. |
| **2. Escutar e classificar** | Escolher que detalhe pedir à médica e separar requisito, restrição e desejo. A resposta muda a nota de entrevista. | Pedir o último caso real de gasto duplicado. A resposta vira uma história que a equipe pode conferir. | Comparar relato do atendimento e tela usada. Guardar a diferença entre como o serviço funciona e como deveria funcionar. |
| **3. Tornar verificável** | Marcar uma condição que falta no fluxo. A lacuna volta na revisão do caso de uso. | Completar situação, ação e resultado do cancelamento. O critério volta na oficina. | Confrontar a descrição vaga do chamado com um exemplo. A regra escolhida fica na especificação. |
| **4. Escolher escopo e estrutura** | Comparar caminhos para a integração e guardar o que foi adiado no acordo. Recuperar a escolha quando a equipe voltar à entrega. | Organizar os elementos da primeira interface e testar o que a estudante encontra primeiro. A posição escolhida reaparece na prévia do produto. | Vincular uma regra do legado à pessoa ou ao documento que a explica. A equipe recupera a fonte quando discute a mudança. |
| **5. Planejar com limites** | Escolher o que entra no plano e o que precisa de confirmação. Mostrar o risco que restou. | Escolher o que cabe no prazo. A mentoria volta ao item adiado e ao motivo. | Abrir o registro do ensaio antes de aprovar uma janela. O resultado define o critério de parada da RFC. |
| **6. Implementar e revisar** | Comparar duas fichas e verificar se uma recusa deixou o cadastro intacto. Guardar o antes e depois. | Reaproveitar o teste de cancelamento e inserir o caso curto de reserva. Guardar a primeira observação sem repetir o resultado de Davi. | Trocar o alvo ou o perfil na bancada. Guardar o que mudou na consulta e no histórico. |
| **7. Testar limites** | Executar uma tentativa negada com dados fictícios e conferir o que aparece na trilha. O painel retoma a evidência. | Escolher um ensaio de carga ou de privacidade. A implantação retoma o que foi realmente testado. | Comparar uma operação autorizada e outra recusada pelo mesmo caminho. A evidência permanece anexa à RFC. |
| **8. Entregar e aprender** | Mostrar um caso aprovado, uma pendência real e a próxima verificação que a equipe combinou. | Contrastar o incidente do ônibus com a lista corrigida e a evidência do lançamento. | Mostrar a decisão de prosseguir ou recuar, a evidência usada e o que a próxima equipe precisa acompanhar. |

O fechamento técnico cabe em uma fala, um trecho de recibo, uma linha do relatório ou um estado visível do produto. Deixar perguntas opcionais e linguagem da própria equipe. “Você leu”, “Você testou com ajuda” e “Você verificou” contam experiências diferentes no resumo.

## Favores que deixam pistas na cidade

A circulação já existe. Nina pode aparecer no café ou no cineclube. Sérgio visita a feira, Bento vai ao parque e Danilo passa pelo café. O sistema verifica apresentação, semana e compromissos concorrentes. Algumas conversas públicas já são independentes do trabalho. A evolução liga certos reencontros ao que aconteceu no favor, mantendo espaço para esses momentos de convivência. [Agenda pública existente](../../../game/data/convivencia.rpy) · [Regra de presença](../../../game/logic/convivencia.rpy#L49) · [Cenas atuais de convivência](../../../game/story/intermissoes/convivencia.rpy)

| Favor | Resultado a tornar visível | Onde pode voltar |
|---|---|---|
| **Mostra dos três minutos** | O formato escolhido muda o que as pessoas conseguem acompanhar. O crédito usa a escolha realmente confirmada. | Mural e conversa com Helena no café. Antes do evento, Helena pode falar só do que foi combinado. |
| **Prova de consulta** | Helena aponta uma observação verificável ou uma suposição sem fonte. O original e a revisão aparecem juntos. | Folha devolvida e conversa posterior sobre um caso novo. A nota fica entre as pessoas autorizadas. |
| **Bonita quando se move** | A apresentação mostra o que pôde ser observado em movimento. Quem só recebeu relato é tratado como quem ouviu o relato. | Reencontro com Nina no café ou no cineclube, ou com Joice em janela já disponível. |
| **Feira das coisas que ainda servem** | A luminária está emprestada, devolvida ou com pendência. A troca remove o objeto oferecido. | Nair, mais tarde, na galeria. O objeto pode aparecer na mesa somente se tiver voltado. |
| **Jantar para sete, panelas para três** | O cardápio e a divisão das tarefas deixam uma mesa e uma pia diferentes. A panela conserva a posse correta. | Cozinha e encontro com Guto na praça. Quem faltou pode ouvir o que houve sem receber agradecimento pela tarefa. |
| **O filme que termina antes da hora** | A roda ou o trecho autorizado muda o programa e a lembrança. Uma sessão anunciada e uma sessão assistida têm registros distintos. | Programação do cineclube e reencontros com Celina ou Ademar em locais públicos. |
| **O varal depois da chuva** | A montagem mostra a composição confirmada. A segunda etapa aparece como pendente enquanto estiver só prevista. | Abrigo do parque e reencontro com Dora na feira ou Iara no cineclube. |
| **Campus pelo avesso** | A sequência que a pessoa confirmou aparece só no destino autorizado. Descartar muda o que pode ser consultado depois. | Mural se autorizado, caderno privado ou conversa com Joice. |
| **Uma foto só minha** | O retrato pode ficar privado, ser entregue na forma combinada ou ser descartado. O jardim continua sendo outro convite. | Joice pode lembrar o passeio e falar do destino da foto em conversa privada. Uma foto descartada deixa espaço para a lembrança do passeio. |
| **Uma vitrine, duas histórias** | Fica claro o que a revisão mudou na leitura da legenda e o que Nara aprovou. | Parede da galeria e reencontro com Nara no Aterro. |
| **O catálogo que ficou grande demais** | A pessoa responsável tenta fazer a primeira atualização do formato escolhido. A cena mostra o que ela conseguiu manter. | Balcão e reencontro com Sérgio na feira. Se só houve proposta, ele pode lembrar da ideia como pendente. |
| **Tem lugar para mim nessa aula?** | A página e o quadro comunicam a mesma condição. Pedido, visita combinada e presença aparecem como estados distintos. | Recepção e encontro com Antônio na orla ou no café. |
| **Sábado não tem gente infinita** | A sala, a escala e o aviso mostram o que coube e o que ficou adiado. | Alinhar o quadro da sede com o comentário de Aline na galeria ou na orla. |
| **Conhecer antes de levar** | A ficha de Pingo informa o que a equipe sabe e o que ainda precisa confirmar. O passeio respeita a ação escolhida. | Entrada da sede e reencontro com Bento no Aterro. |
| **A tabela também joga** | Os horários e a mensagem correspondem à versão publicada. Quem ficou em espera consegue entender qual regra foi aplicada. | Quadro, caderno e encontros com Danilo no café, Tomás na orla ou Renato na galeria. |

**Piloto de circulação.** Começar por Sérgio na feira, Nair na galeria e Danilo no café. Cada encontro tem uma abertura sobre o que a pessoa está fazendo naquele lugar. Acrescentar no máximo uma reação ao favor. Para Sérgio, mudança testada, proposta ainda pendente ou conversa comum. Para Nair, devolução registrada, prazo ou pendência real, ou só uma conversa se não houve empréstimo. Para Danilo, versão publicada, ensaio em curso ou café sem conversa de trabalho. Usar os estados reais de publicação e posse. Recusar o favor conserva a possibilidade de uma conversa neutra quando já houve apresentação e a pessoa está disponível.

Priorizar o compromisso de roteiro sobre o passeio público. Oferecer no máximo um local por NPC no mesmo bloco e manter o endereço ao sair e voltar. O mapa só indica uma presença disponível e sem spoilers. Ao conversar, registrar o assunto visto para impedir que se torne obrigatório ou se repita sem novidade. A lembrança pode aparecer na despedida se a pessoa já conhece o fato. Caso a janela feche antes do reencontro, o favor não perde sua consequência.

## Entregas em ordem

### 1. Fazer a agenda orientar uma decisão

- [ ] Em `game/scripts/mechanics/agenda_semanal.rpy`, mostrar na abertura **próximo compromisso conhecido, noites disponíveis e o que mudou**, com acesso à agenda inteira pelo notebook.
- [ ] Usar horários e estados existentes em `game/logic/agenda_semanal.rpy`. Onde não há noite reservável, mostrar o contexto no resumo ou no notebook e seguir com um avanço. Abrir a conversa da mentoria quando houver pedido, mudança de combinação ou escolha de conversar.
- [ ] Trocar a descrição genérica de aula por tema, ação e custo. Indicar quando for sugestão e manter a livre escolha de folha. No grupo, mostrar se é primeiro encontro, se há retorno novo autorizado pelos fatos da partida ou se é convivência.
- [ ] Verificar semana 2 da Saúde, quinta às 19h na Startup, semanas 5 a 8 sem noite inserida, reserva sem acordo, renegociação, falta e retomada de save legado. Conferir toque, teclado e texto maior. Reusar `agenda_semanal`, `cronologia_semanal` e `retomada_interface`.

### 2. Fazer repetição no campus mudar de conteúdo

- [ ] Introduzir a ementa do Laboratório de Computação Aplicada no notebook. Adaptar o seletor para cinco temas sem depender de número fixo. Implementar primeiro fila e desempate em algoritmos e comparação de erros em IA. Cada exercício precisa de ação, comparação, observação guardável e ao menos um retorno definido na campanha.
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
- [ ] Em `game/data/convivencia.rpy` e `game/logic/convivencia.rpy`, preservar a agenda pública existente. Inserir as variantes de fala do piloto em `game/story/intermissoes/convivencia.rpy`, lendo o estado do favor e da posse. Reusar os avisos e as pistas de presença existentes. Testar prioridade de compromisso, NPC em um só lugar, fala após recusa, pausa ou conclusão, consentimento e resultado após save/load e rollback.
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
| Revisão do plano e dos textos para jogadores | Claude Opus 5.5 na primeira leitura. GPT-6.2 Astra na segunda, com foco em títulos, falas e rótulos. | A segunda revisão recebe a versão produzida pela primeira. Conferir o que depende de fato confirmado e testar a leitura em tela pequena na implementação. |
| Pesquisa e verificação | Claude Opus 5.5 na observação da interface e GPT-6.2 Astra no desenho de testes e na integração. | A expansão técnica depende de percursos verificados. A afirmação de aprendizagem depende de resultados com pessoas. |

Os modelos acima são escolhas de despacho. Na execução, registrar o identificador confirmado por tarefa. Reservar Claude Fable 5.2 para uma dúvida excepcional que sobreviva à investigação do responsável.
