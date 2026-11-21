# Evolução da agenda, do campus e da aprendizagem

**Objetivo.** Tornar o planejamento da semana útil, variar o que o jogador faz e tornar visível a consequência das escolhas no trabalho e na cidade.

**Base.** Revisão do código em `e1b183fd`, sobre a edição 1.8.0-trilhas. Este plano parte do piloto de critério já integrado na Startup. As seções “O que já funciona” e as citações de código descrevem o jogo atual. Todo o resto é proposta, salvo quando o texto diz “já existe”. [Revisão anterior](../../validacao/revisao-jogo-2026-11-19/implementacao.md) · [Guia de atividades](../../guia/minigames.md)

## Diretriz de design

Toda atividade que pedir uma escolha relevante deve mostrar **o que aconteceu, por que importa e onde isso pode reaparecer**. Na missão técnica, a consequência pode ser uma lista que perdeu um registro, um acordo de escopo que mudou ou uma autorização que barrou uma operação. Num favor, pode ser a luminária que voltou para a dona, a foto que continua privada ou uma conversa diferente com a pessoa reencontrada. O fechamento usa a fala, o objeto ou o cenário mais natural para a cena.

Um favor social não precisa terminar em lição técnica. A mesa do jantar, a moldura de Joice ou o banco da praça podem ser a consequência inteira. A conexão com o estágio só entra quando a própria história já a sustenta, como na Prova, na Copa ou no Catálogo.

| Decisão | O que se vê logo depois | O que fica na partida |
|---|---|---|
| Reservar, combinar, remarcar, participar ou faltar | Horário, motivo, custo e situação daquele compromisso | Reserva atual, último acordo confirmado e presença ou ausência. A mentora pode lembrar a mudança uma vez e propor o próximo passo. |
| Ler, experimentar ou levar uma ideia da aula | Resultado da folha e opção de guardá-la | Observação no caderno. Ao aplicar no estágio, guardar a operação, seu resultado e a revisão que foi testada. |
| Investigar, escolher ou corrigir numa missão técnica | Evidência do antes e depois, inclusive quando o caso falha | Primeira tentativa, ajuda recebida, estado demonstrado e mudança autorizada. Uma revisão posterior acrescenta evidência ao histórico. |
| Aceitar, adiar, recusar ou concluir um favor | Resposta da pessoa e resultado possível naquela etapa | Etapa, acordo, posse, consentimento e escolha de destino. O próximo encontro só menciona o que a pessoa sabe e o que de fato ocorreu. |

Reusar os registros existentes de agenda, aprendizagem, universidade, favores, posse e convivência. Usar variáveis de partida para os fatos do roteiro e preferências persistentes para opções de interface. Conferir o mesmo resultado após save/load e rollback. Um save antigo com informação ausente recebe uma fala neutra ou recupera um fato documentado. O jogo continua completo sem aula, ajuda ou favor, e as escolhas fora da trilha técnica podem valer por convivência, tempo ou confiança.

As três campanhas somam 24 semanas. Cada consequência proposta precisa dizer em qual semana e rota ela nasce, onde volta e o que acontece quando o fato não existe naquela partida.

## O que já funciona e onde perde força

| Sistema | O que o jogo oferece agora | O que valeria mudar |
|---|---|---|
| Virada de semana | Ao fim de cada uma das semanas 1 a 7, o jogador pode revisar a próxima agenda ou seguir com a atual. Pelo celular, a mentora da rota (Emily, Tainá ou Valéria) confirma a combinação e pode liberar o grupo na quinta. As três dizem as mesmas frases. | Quando só houver consulta e nenhuma decisão real, tirar o menu obrigatório do caminho. Quando houver escolha, mostrar a próxima atividade de trabalho e o que mudou desde o último acordo. Dar a cada mentora a sua voz. |
| Noites reserváveis | Nas semanas 2 a 4, há janelas de 90 minutos na terça e na quinta, com exceção da Saúde na semana 2. A janela começa às 18h30, ou às 19h na quinta da semana 2 da Startup. Aula na quinta, grupo na terça ou na quinta após autorização. Uma atividade reservada por noite. Reservar é gratuito. Participar da aula custa 60 minutos e 1 de energia. O grupo custa 45 minutos e 1 de energia. Faltar fica no histórico e o estágio segue. | Mostrar o que a pessoa poderá fazer com o tempo e a energia que vai gastar. A reserva de aula ainda anuncia “Vivência universitária”. O tema sugerido só aparece na entrada da noite. |
| Aula aberta | Na agenda, a atividade se chama “Curso aberto”. No caderno, “Aula aberta da faculdade”. Três folhas, cada uma com título em forma de pergunta: “O que seus olhos procuram primeiro?” (hierarquia e feedback), “Como outra pessoa confere isso?” (critério ao cancelar um lembrete) e “Cabe tudo nessa tarde?” (105 minutos de cartões para uma mesa de 90). Debater, experimentar e ver um exemplo usam a mesma folha. | Manter os três conceitos e melhorar a sequência. Hoje mudar o modo muda a orientação mais do que muda a ação. Um reencontro vale mais se oferecer um caso diferente ou um resultado para discutir. |
| Caderno e laboratório | As folhas indicam se a ideia está guardada, preparada ou aplicada. A consulta gratuita permite preparar apoio. Nas noites das semanas 3 e 4, o laboratório didático pode mostrar antes o mesmo defeito do lembrete que aparece na aula de critério: “Cancelar deixou dois dos três lembretes.” | Se a pessoa já viu o defeito, abrir a comparação com a versão corrigida. Se o caderno já tem todas as folhas e a visita só oferece releitura, dar destaque à consulta gratuita antes da atividade de 60 minutos. |
| Grupo de estudos | O colega muda por rota. É possível escolher sala ou biblioteca, receber acompanhamento e combinar leitura de 30 minutos no próximo bloco livre. O grupo já reage a leitura realizada, convite pendente ou vencido, descoberta da bancada ou aplicação registrada. Assuntos já conversados ficam registrados. | Antecipar na agenda o motivo concreto do reencontro quando houver um assunto disponível. Quando for convivência, apresentar a opção como tal. |

[Agenda no roteiro e na tela](../../../game/scripts/mechanics/agenda_semanal.rpy) · [Regras de reserva e presença](../../../game/logic/agenda_semanal.rpy) · [Folhas da aula](../../../game/data/universidade.rpy) · [Aulas e aplicação](../../design/aulas-universidade.md) · [Histórico do grupo](../../../game/logic/mundo_rotina.rpy#L37)

**Diagnóstico.** A agenda é útil como calendário e como negociação de compromisso. Seu valor como planejamento depende de saber o que virá naquela semana. A aula tem variedade suficiente para uma primeira passagem pelos três temas. Seu retorno fica mais forte quando a operação no estágio recupera o que a pessoa escolheu investigar. O custo de uma nova visita precisa ser proporcional à novidade apresentada.

## A disciplina e as oficinas do campus

**Nome proposto: Curso aberto de Computação Aplicada.** A agenda já chama a atividade de “Curso aberto”, e o jogo já tem um “Laboratório didático” com a bancada do lembrete. Um curso chamado “Laboratório” confundiria os dois lugares. O protagonista já cursa Engenharia de Software e consulta material da disciplina em várias cenas. O curso aberto seria uma extensão dentro da história, com uma ementa curta no notebook e uma apresentação na primeira visita. A optativa **Projeto e Sociedade** e a prova de Helena têm um papel próprio. O curso aberto mostra o que se pode experimentar fora da Engenharia de Software e onde aquilo pode ser útil, usando as janelas atuais. [Disciplina na rota Saúde](../../../game/story/act3_especificacao/scene_13_retorno_casa_sem3.rpy#L46) · [Disciplina na Startup](../../../game/story/rota_startup/st_08_casa_sem2.rpy#L60) · [Prova da optativa](../../roteiros/favores/02-prova.md)

Os títulos das folhas novas seguem o formato das atuais: uma pergunta que a pessoa consegue responder fazendo algo. O tema técnico fica no resumo.

| Folha | O que a pessoa faz | Aprendizado e retorno possível |
|---|---|---|
| **“O que seus olhos procuram primeiro?”** · hierarquia e feedback · já existe | Reorganiza título, lista e resposta e procura o próximo passo. Proposta: comparar também a leitura com texto maior. | Hierarquia ajuda a encontrar uma ação. Feedback comunica o resultado. A ordem escolhida já pode ser recuperada no organizador da Startup. Proposta: levar a mesma recuperação a uma revisão de tela nas outras rotas. |
| **“Como outra pessoa confere isso?”** · critério e teste de estado · já existe | Cancela em duas versões da mesma folha e compara o que ficou na lista. Se já viu o defeito no laboratório, começa pela versão corrigida. | Um critério precisa de situação, ação e resultado verificável. A hipótese reaparece na oficina do gasto já implementada e, depois, no caso novo da reserva. |
| **“Cabe tudo nessa tarde?”** · capacidade e escopo · já existe | Organiza cartões de 45, 30 e 30 minutos numa mesa de 90. Decide o que entregar, adiar ou renegociar, com motivo. | A capacidade limita a promessa. O item que ficou de fora já pode virar conversa com a mentora (“Vamos levar … para a próxima revisão de prioridades”). Proposta: fazê-lo reaparecer no planejamento da semana 5 de cada rota. |
| **“Quem é atendido primeiro?”** · algoritmos e estruturas de dados · primeira folha nova | Processa uma lista de pedidos com ordem de chegada, prioridade e empate. Ordena os cartões, executa a regra e confere o rastro. Compara dois pedidos de mesma descrição e números diferentes para decidir se são o mesmo. | A regra de ordenação e o desempate mudam quem espera. A identidade de um item é diferente da sua descrição. No Corporativo, comparar uma fila de chamados. Na Startup, a oficina já distingue o almoço lançado duas vezes com o mesmo recibo de outra compra de mesmo valor, e, numa das escolhas de arquitetura, Davi explica que valores guardados como texto põem “R$ 100” antes de “R$ 20”. A folha pode preparar esses dois momentos. |
| **“Seis acertos em oito bastam?”** · IA aplicada e avaliação de erros · primeira folha nova | Compara duas sugestões de triagem em oito chamados fictícios, dos quais três são urgentes. Uma reconhece só um dos urgentes e não dá nenhum alarme falso. A outra encontra os três e dá dois alarmes falsos. As duas acertam seis de oito. O jogador escolhe quais casos revisar e justifica onde manter a confirmação de uma pessoa. | A mesma taxa de acerto esconde erros com custos diferentes. A sugestão pode orientar uma fila sem fechar o chamado. A equipe do Corporativo pode retomar a distinção na triagem do Farol. Se o debate tocar a Saúde, usar tarefas administrativas fictícias, nunca decisão clínica. |
| **“Chegou ou não chegou?”** · redes e consistência · expansão posterior | Repete um envio depois de perder a resposta e compara recibo, lista e identificador. | Uma falha de comunicação deixa dúvidas sobre o estado. Repetir a mesma solicitação pode gerar duplicidade. A Startup recupera o incidente do ônibus e compara com a correção. |
| **“Quem pode ver isso?”** · dados e privacidade · expansão posterior | Compara quem pode ler, publicar ou retirar uma informação fictícia e verifica o que permanece no histórico autorizado. | Consentimento e permissão têm alcance. A Saúde e o Corporativo já têm casos que podem recuperar essa distinção. |

As sugestões de IA serão respostas locais e reproduzíveis, com dados fictícios. Cada aula pode ser experimentada sem escrever código. Quem quiser pode consultar o rastro ou uma explicação de um passo. A agenda apresenta um tema recomendado pelo próximo problema conhecido e a pessoa mantém a escolha. As cinco primeiras folhas formam o catálogo inicial proposto. Conforme as janelas e as escolhas, cada partida pode ver só parte delas. Atualizar descrições e testes que hoje presumem três folhas, como o aviso “Você já guardou as três folhas” em `agenda_efeito`.

Para variar o ritmo, **debater** serve para comparar duas justificativas defensáveis, **experimentar** permite executar uma previsão e observar o resultado, e **ver um exemplo** mostra o rastro e oferece uma pequena variante. No caderno, guardar o que a pessoa observou, com indicação de exemplo, tentativa própria ou revisão. A oficina do estágio registra uma aplicação à parte. Em um retorno, reaproveitar a nota ou apresentar uma variante que justifique a visita.

## Como ficaria uma semana jogável

Na virada para a **semana 3 da Startup**, a agenda informa que a equipe vai inspecionar histórias e que há aula de critério na quinta. Mostra a duração, o custo de energia e uma descrição concreta, como “Compare duas versões de Cancelar e veja se a lista continua igual”. A pessoa pode deixar a noite livre, trocar pelo grupo quando Tainá liberar ou reservar a aula e escolher outra folha quando chegar. Uma mudança relevante pode aparecer na conversa com a mentora. O horário e a conversa respeitam o que a história já confirmou.

Na aula, quem viu a bancada com defeito começa comparando a versão corrigida. Ao sair, o caderno pode guardar a observação “A tela disse Cancelado, mas um lembrete sumiu”. Na semana 6, a oficina já oferece o cancelamento de um gasto e o recibo com os dois totais. Davi usa o resultado observado. A próxima interação opcional usa outro contexto: cancelar uma troca de horário depois que uma reserva já existe. A pessoa prevê o que deve permanecer, experimenta e compara o horário e o estado da reserva. Uma resposta aceita pode ser “continua no mesmo horário e confirmada”. Se a interface disser “Cancelado” mas perder o horário, isso é uma falha que o jogador pode apontar. A comparação usa uma amostra fictícia sem alterar a agenda real.

Quem faltou à aula pode fazer a oficina e o caso novo, com a mesma ajuda disponível. O caminho com aula acrescenta a possibilidade de reconhecer e explicar a relação. Descansar ou passar tempo com alguém também pode ser uma boa escolha para aquela partida.

## Conversa de fim de semana com a mentora

As passagens das semanas 1 a 7 usam a mesma entrada. A conversa pode abrir com uma fala curta sobre algo que a pessoa fez, um resultado do trabalho que a mentora conhece e o próximo compromisso anunciado. Se houve uma mudança, a pessoa vê **o que estava combinado, o que propôs e o que ficou decidido**. A opção direta “Seguir para a próxima semana” fica disponível. “Rever as próximas noites” e “Conversar com a mentora” aparecem só quando há algo a fazer. Se a pessoa marcou uma aula e depois faltou, a conversa pode oferecer outra data quando houver janela. Faltar não altera automaticamente o acordo e não tira acesso à história. O fim da semana 8 passa ao balanço do estágio.

Hoje o texto da conversa é igual nas três rotas e soa como aviso do sistema (“isso não impede você de terminar o estágio”). A garantia continua valendo, mas pode ir para uma linha do calendário. A fala fica com a mentora, no jeito de cada uma. A narração atual diz “seu mentor”, e as três mentoras são mulheres: usar o nome ou “sua mentora”.

Abertura do fim de semana, com fatos que a partida já confirmou:

- **Emily, Saúde, fim da semana 3:** “Você achou a condição que faltava no fluxo! Isso vai pesar na revisão do caso de uso. Quer dar uma olhada nas noites da semana que vem?”
- **Tainá, Startup, fim da semana 2:** “Boa, o duplicado virou história. Semana que vem a gente inspeciona as histórias. Mexe na quinta ou deixa como está?”
- **Valéria, Corporativo, fim da semana 3:** “Vamos por partes. A regra que você tirou do exemplo já está na especificação. Na semana 4 a gente procura quem explica cada regra do legado. Quer rever as noites?”

Outros textos em cena:

- **Aula na agenda:** “Quinta, 18h30 · Quando cancelar apaga um item” e, abaixo, “60 min · 1 de energia ao participar”.
- **Pedido de troca:** hoje o jogador vê “Autorizar estudo na quinta”, como se a decisão fosse dele. Proposta: a mentora pergunta “Você quer trocar a aula pelo grupo na quinta? Só cabe uma coisa nessa noite.” e o jogador responde “Quero o grupo” ou “Deixa a aula”. Depois de confirmar: “Quinta · estudo em grupo combinado”.
- **Confirmação:** Tainá, “Fechado. Se mudar, me avisa antes.” Emily, “Combinado! Qualquer mudança, me conta.” Valéria, “Fica registrado assim. Se precisar mudar, fale comigo antes.” A linha do calendário diz o resto: “Faltar fica no histórico. O estágio continua.”
- **Falta e retorno, pelo colega do grupo:** “Você não apareceu na terça. Se ainda quiser estudar com a turma, a próxima está de pé.” Só mencionar a data se o calendário comportar a opção.
- **Semana sem noite no campus:** “A próxima conversa é no escritório, com a equipe de implantação.” Usar dia e hora somente se a cena estabelecer esses dados. Nas semanas 5 a 8, não perguntar sobre noites.

O caderno deve mostrar primeiro o que está valendo agora e permitir reler o acordo anterior. Manter o mesmo sentido no mapa, no chat e no resumo. Evitar mensagens em cascata. Uma fala contextual ou uma linha no calendário basta.

Continuar usando a cartela atual nos cortes que mudam fase ou objetivo e a luz, o áudio e a primeira fala para marcar deslocamentos. Conferir leitura em toque, teclado, texto ampliado e movimento reduzido. Respeitar o autosave opcional e sua confirmação discreta. Guardar a escolha na hora em que ela é confirmada, de modo que a consequência esteja presente ao carregar e possa ser revertida quando a pessoa voltar pelo histórico. [Cronologia e transições](../../validacao/revisao-jogo-2026-11-19/transicoes.md) · [Autosave](../../../game/logic/autosave_marcos.rpy)

## Missões principais nas oito semanas

Cada linha indica um candidato a momento interativo e o lugar onde seu resultado volta a aparecer. Nem toda cena precisa de uma atividade. O primeiro ciclo usa uma prova de conceito por rota, aproveitando as bancadas e os artefatos atuais. [Saúde](../../roteiros/saude.md) · [Startup](../../roteiros/startup.md) · [Corporativo](../../roteiros/corporativo.md)

| Semana | Saúde | Startup | Corporativo |
|---|---|---|---|
| **1. Entender o problema** | Comparar um relato e um registro de atendimento. Guardar uma pergunta para a entrevista. | No ônibus, reproduzir o gasto duplicado. Levar a anotação de dois toques à entrevista. | Inspecionar um chamado antigo e anotar uma regra cujo motivo se perdeu. A dúvida volta na especificação. |
| **2. Escutar e classificar** | Escolher que detalhe pedir às médicas e separar requisito, restrição e desejo. A resposta muda a nota de entrevista. | Pedir o último caso real de gasto duplicado. A resposta vira uma história que a equipe pode conferir. | Comparar o relato da central e a tela usada. Guardar a diferença entre como o serviço funciona e como deveria funcionar. |
| **3. Tornar verificável** | Marcar uma condição que falta no fluxo. A lacuna volta na revisão do caso de uso. | Completar situação, ação e resultado do cancelamento. O critério volta na oficina. | Confrontar a descrição vaga do chamado com um exemplo. A regra escolhida fica na especificação. |
| **4. Escolher escopo e estrutura** | Comparar caminhos para a integração e guardar o que foi adiado no acordo. Recuperar a escolha quando a equipe voltar à entrega. | Organizar os elementos da primeira interface e testar o que a estudante encontra primeiro. A posição escolhida reaparece na prévia do produto. | Ligar uma regra do legado à pessoa ou ao documento que a explica. A equipe recupera a fonte quando discute a mudança. |
| **5. Planejar com limites** | Escolher o que entra no plano e o que precisa de confirmação. Mostrar o risco que restou. | Escolher o que cabe no prazo. A mentora volta ao item adiado e ao motivo. | Abrir o registro do ensaio antes de aprovar uma janela. O resultado define o critério de parada da RFC. |
| **6. Implementar e revisar** | Comparar duas fichas e verificar se uma recusa deixou o cadastro intacto. Guardar o antes e depois. | Reaproveitar o teste de cancelamento e inserir o caso curto de reserva. Guardar a primeira observação sem repetir o resultado de Davi. | Trocar o alvo ou o perfil na bancada. Guardar o que mudou na consulta e no histórico. |
| **7. Testar limites** | Executar uma tentativa negada com dados fictícios e conferir o que aparece na trilha. O painel retoma a evidência. | Escolher um ensaio de carga ou de privacidade. A implantação retoma o que foi realmente testado. | Comparar uma operação autorizada e outra recusada pelo mesmo caminho. A evidência permanece anexa à RFC. |
| **8. Entregar e aprender** | Mostrar um caso aprovado, uma pendência real e a próxima verificação que a equipe combinou. | Contrastar o incidente do ônibus com a lista corrigida e a evidência do lançamento. | Mostrar a decisão de prosseguir ou recuar, a evidência usada e o que a próxima equipe precisa acompanhar. |

O fechamento técnico cabe em uma fala, um trecho de recibo, uma linha do relatório ou um estado visível do produto. Deixar perguntas opcionais e manter o vocabulário de cada equipe: a Startup fala em história e app, o Corporativo em chamado, RFC e janela, a Saúde em ficha e caso de uso. “Você leu”, “Você testou com ajuda” e “Você verificou” contam experiências diferentes no resumo.

## Favores que deixam pistas na cidade

A circulação já existe. Nina pode aparecer no café ou no cineclube. Sérgio visita a feira da praça, Bento passeia no Aterro e Danilo passa pelo café. O sistema verifica apresentação, semana e compromissos concorrentes. As conversas públicas atuais são de propósito sobre outra coisa: Sérgio olha sem consertar, Helena lê por gosto, Danilo compara bolos “sem precisar conferir uma tabela”. A evolução liga certos reencontros ao que aconteceu no favor sem tirar esse respiro. [Agenda pública existente](../../../game/data/convivencia.rpy) · [Regra de presença](../../../game/logic/convivencia.rpy#L49) · [Cenas atuais de convivência](../../../game/story/intermissoes/convivencia.rpy)

O resultado de cada favor já é escrito no fechamento da história (`favor_historia_recordacao` em `game/data/favores_historias.rpy`), e a coluna do meio resume esse texto. O que falta é a volta no mundo, na coluna da direita, que é proposta salvo indicação. Joice não está na agenda pública. Seus retornos passam pelas cenas próprias dela.

| Favor | Resultado a tornar visível | Onde pode voltar |
|---|---|---|
| **Mostra dos três minutos** | O formato escolhido muda o que as pessoas conseguem acompanhar. O crédito usa a escolha realmente confirmada. | Mural da Maré e conversa com Helena no café. Antes do evento, Helena só fala do que foi combinado. |
| **Prova de consulta** | Helena aponta uma observação verificável ou uma suposição sem fonte. O original e a revisão aparecem juntos. | Folha devolvida e conversa posterior sobre um caso novo. A nota fica entre as pessoas autorizadas. |
| **Bonita quando se move** | A apresentação mostra o que pôde ser observado em movimento. Quem só recebeu relato é tratado como quem ouviu o relato. | Reencontro com Nina no café ou no cineclube, ou com Joice numa janela que já existe para ela. |
| **Feira das coisas que ainda servem** | A luminária de Nair está emprestada, devolvida ou com devolução pendente. A troca remove o objeto oferecido. | Nair, na semana 8, na galeria. O objeto só aparece na mesa dela se tiver voltado. |
| **Jantar para sete, panelas para três** | O cardápio e a divisão das tarefas deixam uma mesa e uma pia diferentes. A panela emprestada continua pendente até voltar ao dono. | Cozinha, Lia na praça e Guto na praça ou no cineclube. Quem faltou pode ouvir o que houve sem receber agradecimento pela tarefa. |
| **O filme que termina antes da hora** | A roda ou o trecho autorizado muda o programa e a lembrança. Uma sessão anunciada e uma sessão assistida têm registros distintos. | Programação do cineclube, Celina na praça e Ademar na galeria. |
| **O varal depois da chuva** | A montagem mostra a composição confirmada. A segunda etapa aparece como pendente enquanto estiver só prevista, sem data inventada. | Abrigo do parque, Dora na feira e Iara no cineclube. |
| **Campus pelo avesso** | A sequência que a pessoa confirmou aparece só no destino autorizado. Descartar muda o que pode ser consultado depois. | Mural se autorizado, álbum privado ou conversa com Joice. |
| **Uma foto só minha** | O retrato pode ficar privado, ser entregue na forma combinada ou ser descartado. O jardim continua sendo outro convite. | Joice pode lembrar o passeio e falar do destino da foto em conversa privada. Uma foto descartada deixa espaço para a lembrança do passeio. |
| **Uma vitrine, duas histórias** | Fica claro o que a revisão mudou na leitura da legenda e o que Nara aprovou. | Parede da galeria e reencontro com Nara no Aterro. |
| **O catálogo que ficou grande demais** | Já existe: Sérgio faz sozinho a primeira atualização (“Foi embora. E olha: troquei sozinho.”). O balcão e a página contam a mesma história. | Balcão e reencontro com Sérgio na feira. Se só houve proposta, ele pode lembrar da ideia como pendente. |
| **Tem lugar para mim nessa aula?** | A página e o quadro comunicam a mesma condição. Pedido, visita combinada e presença aparecem como estados distintos. | Recepção da Passo Livre e encontro com Antônio na orla ou no café. |
| **Sábado não tem gente infinita** | A sala, a escala e o aviso mostram o que coube e o que ficou adiado. Ouvir o relato não vira presença na oficina. | O mural do sábado e um comentário de Aline na galeria ou na orla dizem a mesma coisa. |
| **Conhecer antes de levar** | A ficha de Jujuba diz o que a equipe sabe e o que ainda precisa conversar. Pingo continua sendo o cão de Bento. O passeio respeita a ação escolhida. | Plantão do Pátio Animal e reencontro com Bento no Aterro. |
| **A tabela também joga** | Os horários e a mensagem correspondem à versão publicada. Quem ficou em espera consegue entender qual regra foi aplicada. | Quadro, caderno e encontros com Danilo no café, Tomás na orla ou Renato na galeria. |

**Piloto de circulação.** Começar por Sérgio na feira, Nair na galeria e Danilo no café. Cada encontro mantém a abertura atual sobre o que a pessoa está fazendo naquele lugar. Acrescentar no máximo uma fala sobre o favor, de preferência na despedida, sem transformar o passeio em revisão. Usar os estados reais de publicação e posse. Recusar o favor conserva a conversa atual quando já houve apresentação e a pessoa está disponível. Exemplos, a validar com o roteiro de cada favor:

- **Sérgio, catálogo concluído:** “A página continua do tamanho que a gente combinou. Até agora não precisei te chamar para trocar uma palavra.” Proposta sem teste: “Aquela ideia da página menor está no meu caderno. Não esqueci, só não testei ainda.”
- **Nair, luminária devolvida:** “A luminária já voltou para a mesa. Por isso hoje vim só atrás da moldura.” Devolução pendente: “E a luminária? Sem pressa, mas ela faz falta na hora do café.” Sem empréstimo: a cena atual, sem acréscimo.
- **Danilo, copa publicada:** “A tabela saiu e ninguém reclamou do horário. Hoje é só bolo.” Ensaio em curso: “A tabela ainda está em teste. Hoje me recuso a falar dela.” Sem favor: a cena atual.

Priorizar o compromisso de roteiro sobre o passeio público. Oferecer no máximo um local por NPC no mesmo bloco e manter o endereço ao sair e voltar. O mapa só indica uma presença disponível e sem spoilers. Ao conversar, registrar o assunto visto para impedir que se torne obrigatório ou se repita sem novidade. A lembrança pode aparecer na despedida se a pessoa já conhece o fato. Caso a janela feche antes do reencontro, o favor não perde sua consequência.

## Entregas em ordem

### 1. Fazer a agenda orientar uma decisão

- [ ] Em `game/scripts/mechanics/agenda_semanal.rpy`, mostrar na abertura **próximo compromisso conhecido, noites disponíveis e o que mudou**, com acesso à agenda inteira pelo notebook.
- [ ] Usar horários e estados existentes em `game/logic/agenda_semanal.rpy`. Onde não há noite reservável, mostrar o contexto no resumo ou no notebook e seguir com um avanço. Abrir a conversa com a mentora quando houver pedido, mudança de combinação ou escolha de conversar.
- [ ] Trocar a descrição genérica de aula (“Vivência universitária”) por título da folha, ação e custo. Indicar quando for sugestão e manter a livre escolha de folha. No grupo, mostrar se é primeiro encontro, se há retorno novo autorizado pelos fatos da partida ou se é convivência.
- [ ] Escrever as falas de abertura e confirmação de Emily, Tainá e Valéria. Trocar “seu mentor” por “sua mentora” ou pelo nome. Reescrever “Autorizar estudo na quinta” como resposta do jogador a uma pergunta da mentora. Levar a garantia de que faltar não impede o fim do estágio para uma linha do calendário.
- [ ] Verificar semana 2 da Saúde, a quinta das 19h na semana 2 da Startup, semanas 5 a 8 sem noite inserida, reserva sem acordo, renegociação, falta e retomada de save legado. Conferir toque, teclado e texto maior. Reusar `agenda_semanal`, `cronologia_semanal` e `retomada_interface`.

### 2. Fazer repetição no campus mudar de conteúdo

- [ ] Introduzir a ementa do Curso aberto de Computação Aplicada no notebook. Adaptar o seletor para cinco temas sem depender de número fixo. Implementar primeiro “Quem é atendido primeiro?” (fila e desempate) e “Seis acertos em oito bastam?” (comparação de erros). Cada exercício precisa de título em forma de pergunta, ação, comparação, observação guardável e ao menos um retorno definido na campanha.
- [ ] Em `game/scripts/mechanics/universidade.rpy` e `game/logic/universidade.rpy`, ligar a observação do laboratório à versão de comparação da folha de critério. Guardar a primeira observação como hoje. Identificar claramente exemplo assistido, ação executada e observação própria.
- [ ] Manter a revisão gratuita no notebook e na noite do campus. Dar prioridade a folhas novas ou a uma pergunta ligada a uma aplicação já registrada. Deixar a confirmação de custo antes da entrada. Distinguir sair da noite antes de participar de adiar a folha depois de entrar.
- [ ] Em `game/scripts/mechanics/mundo_rotina.rpy`, aproveitar os assuntos de retorno existentes. Quando só houver companhia, oferecer encerramento curto e, como piloto, uma conversa ou leitura breve com custo visível. Calibrar tempo e energia pelo que cabe no mesmo bloco, sem dar a mesma recompensa de um estudo completo só por abrir a tela.
- [ ] Testar primeira visita, discussão, exemplo, experimento, laboratório já visto, três e cinco folhas guardadas, grupo com e sem novidade e carga no meio da folha. Conferir cobrança única, presença e registros na suíte `universidade`.

### 3. Mostrar o que a pessoa aprendeu ao agir

- [ ] Na Startup, escrever o caso de reserva fictícia e integrá-lo ao retorno da oficina. Reusar as telas de comparar estado e ação. Registrar a primeira observação e o uso de ajuda nos mecanismos de aprendizagem existentes. Exibir a diferença entre escolher uma evidência correta e repetir uma solução mostrada.
- [ ] Nas três campanhas, mapear para cada missão de trabalho um conceito, uma ação observável e uma frase de fechamento. Priorizar os trechos onde hoje há muita explicação e pouca ação. Na conversa de fim de semana, reutilizar um feito real da partida, como um teste, uma revisão ou uma negociação, quando houver. Nas semanas sem evidência, usar somente a síntese do capítulo.
- [ ] Expandir em duas direções após validar o piloto. Na **Saúde**, trocar uma pergunta abstrata por comparar duas fichas, achar o obrigatório ausente e verificar se a recusa deixou o cadastro intacto. No **Corporativo**, alternar o perfil de quem consulta um chamado e comparar consulta pública, estado interno e histórico. As escolhas e o acesso ao fim da história continuam disponíveis aos jogadores que pedem ajuda.
- [ ] No resumo final, acrescentar uma ou duas evidências concretas à distinção já existente entre resposta autônoma, revisão guiada e operação verificada. Rascunho e autoavaliação podem aparecer como parte da trajetória.
- [ ] Cobrir falha e acerto que têm efeitos distintos, ajuda, caso opcional ignorado, salvamento e reentrada. Usar `oficina_trocado`, `oficina_saude`, `oficina_farol` e `ponta_a_ponta`. Conferir que o caso de treino não altera o projeto real.

### 4. Variar os favores pelo que muda no mundo

- [ ] Auditar os quinze favores com três perguntas. O que a pessoa faz? O que muda? Onde ela percebe a mudança? Todos devem ter um fechamento reconhecível, seja técnico, criativo ou de convivência. Reusar as fichas existentes para evitar novas telas e múltiplos avisos ao final.
- [ ] Reaproveitar os exemplos que já funcionam: na **Prova de consulta**, Helena comenta uma suposição específica (“De onde vieram as seis? Pode fazer sentido como hipótese. Faltou dizer que era uma.”); na **Copa**, os times veem a regra e recebem a atualização; no **Catálogo**, Sérgio já troca sozinho a primeira peça. Usar o Catálogo como modelo de retorno e levá-lo ao reencontro na feira.
- [ ] Usar outras formas de consequência nas histórias sociais, sem lição técnica. Joice pode reconhecer onde a foto ficou. A Feira pode mostrar a consequência de devolver ou conservar uma pendência. O Varal pode mostrar a montagem e o que ficou reservado para outro dia. A conclusão tem a forma própria de cada história.
- [ ] Em `game/data/convivencia.rpy` e `game/logic/convivencia.rpy`, preservar a agenda pública existente. Inserir as variantes de fala do piloto em `game/story/intermissoes/convivencia.rpy`, lendo o estado do favor e da posse. Reusar os avisos e as pistas de presença existentes. Testar prioridade de compromisso, NPC em um só lugar, fala após recusa, pausa ou conclusão, consentimento e resultado após save/load e rollback.
- [ ] Comparar duração, etapas que precisam de nova viagem, efeito dos prazos e número de avanços até a consequência. A campanha permite percursos diferentes. Os 15 favores já excedem a agenda de uma única partida. Conferir save/load, cancelamento e final sem favores pela suíte `favores_historias`. [Roteiros](../../roteiros/favores/README.md) · [Alcance do calendário](../../roteiros/alcance-e-ramificacoes.md)

### 5. Medir e decidir o que expandir

- [ ] Usar o kit atual para a oficina da Startup nos três estados de ausência, folha guardada e folha preparada. Usar também pelo menos um percurso que começa antes da reserva, para observar a escolha espontânea e se a pessoa percebe o custo.
- [ ] No começo e após a experiência, oferecer dois casos curtos e equivalentes, em contextos diferentes, sem revelar a solução no primeiro. Alternar os contextos entre participantes. Registrar ação, justificativa, ajuda e leitura do resultado. Separar lembrança imediata da capacidade de aplicar a ideia em outro caso.
- [ ] Perguntar antes da noite “O que você espera conseguir fazer?” e depois “O que você faria diferente no projeto?”. Para a agenda, observar se a pessoa sabe informar compromisso, horário e consequência de faltar ou remarcar. Para a aula, observar se ela escolhe voltar sem instrução e que motivo dá.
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

## Registro de revisões

**Primeira revisão editorial · 2026-11-20 · Claude Opus 5.5 (`claude-opus-5-5`, identificador confirmado nos metadados da sessão do worker Orca).** Só este arquivo foi alterado.

- **Nome do curso:** “Laboratório de Computação Aplicada” passou a “Curso aberto de Computação Aplicada”. O jogo já tem um “Laboratório didático” com a bancada do lembrete, e a agenda já usa “Curso aberto”.
- **Folhas:** os títulos atuais em forma de pergunta (`game/data/universidade.rpy`) foram citados, e as quatro folhas novas ganharam títulos no mesmo formato. Algoritmos agora aponta para dois casos que já existem na Startup: o recibo C-071 lançado duas vezes em `oficina_trocado` e a ordenação de valores como texto em `st_13_arquitetura`. A comparação com texto maior foi marcada como proposta.
- **Mentoria:** “mentor” passou a “mentora”. A seção virou “Conversa de fim de semana com a mentora”, registra que hoje as três rotas dizem as mesmas frases e traz exemplos de fala para Emily, Tainá e Valéria, no tom de cada uma. A opção “Autorizar estudo na quinta” foi identificada como ambígua. A fala de renegociação, que se contradizia, foi reescrita.
- **Correções de fato:** o horário das 19h vale só na quinta da semana 2 da Startup. A observação do caderno agora usa o texto do jogo (“A tela disse Cancelado, mas um lembrete sumiu”). A ficha do favor dos animais é de Jujuba, e Pingo é o cão de Bento. O Catálogo já mostra Sérgio fazendo a primeira atualização sozinho, então deixou de ser piloto e virou modelo. A Feira e a Nair ficam na semana 8. Lia e o cineclube de Guto entraram no Jantar.
- **Existente e proposta:** o texto agora diz que o resultado dos 15 favores já está em `favor_historia_recordacao` e que a volta no mundo é proposta. Joice não está na agenda pública.
- **Tom dos favores sociais:** entrou a regra de que favor social não precisa terminar em lição técnica. O piloto preserva o respiro das cenas atuais de convivência e traz exemplos de fala para Sérgio, Nair e Danilo.
- **Conferido sem mudança:** as três rotas, os 15 favores e seus títulos (`game/data/favores.rpy`), os critérios de save/load, rollback e avaliação, a aritmética da folha de IA (6 de 8 nas duas sugestões) e dos cartões (45 + 30 + 30 = 105), os custos e janelas da agenda e os locais e semanas de cada encontro em `game/data/convivencia.rpy`.
- **Para a segunda revisão (GPT-6.2 Astra):** conferir as falas propostas contra o roteiro de cada favor e de cada semana, em especial a semana em que cada fato citado pela mentora acontece, e testar os rótulos em tela pequena.
