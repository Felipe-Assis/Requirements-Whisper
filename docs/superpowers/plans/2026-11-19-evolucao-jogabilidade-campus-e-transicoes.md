# Plano de evolução de The Requirements Whisperer

**Objetivo.** Quem joga pela primeira vez deve conseguir entrar nas três campanhas por toque, acompanhar a semana e reconhecer, no estágio, o efeito de pelo menos uma experiência opcional que escolheu viver. A conclusão da história também precisa fazer sentido para quem recusou todos os convites.

**Ponto de partida.** Versão 1.8.0-trilhas, Ren'Py 8.5.3, código da revisão consolidada em `c719e7c`. Este plano dá continuidade às entregas de novembro. A agenda, o caderno, as oficinas, as reações visuais, o mapa e a cartela de dia já existem. O primeiro trabalho é corrigir os pontos em que dizem coisas incompatíveis ou escondem uma consequência. [Plano anterior](2026-11-14-evolucao-jogabilidade.md)

[Acompanhar a implementação e os testes do candidato](../../validacao/revisao-jogo-2026-11-19/implementacao.md)

## O que sustenta as prioridades

| Pergunta | Evidência disponível | O que falta descobrir |
|---|---|---|
| É possível começar no celular? | No iframe público em Chromium com toque emulado, tocar no centro de “Outro” escreveu `>` no nome. O editor de requisito também ficou coberto na exportação local. [Relatório e duas capturas](../../validacao/revisao-jogo-2026-11-19/README.md) | Repetir o fluxo completo em iPhone e Android físicos, com seus teclados, rotação e acentos. |
| As oito semanas são legíveis? | Rastreamento das três rotas, incluindo as 21 passagens entre semanas. Startup e Corporativo têm sete cartelas cada nessas passagens. Na Saúde há uma, condicional. Há dias narrados dentro de uma única cena e lembranças que contradizem a partida. [Matriz por rota e semana](../../validacao/revisao-jogo-2026-11-19/transicoes.md) | Em quais cortes uma pessoa perde o fio e se o recupera sozinha? Contar cartelas não responde. |
| A faculdade muda alguma coisa? | Há três temas, uso posterior em oficinas ou planejamento e registros por rota. Também há atribuição ambígua, repetição sem folha nova e evidência que não aparece no caderno. O grupo tem retornos sociais próprios. [Rastreamento de aula e grupo](../../validacao/revisao-jogo-2026-11-19/universidade.md) | Alguém reconhece essa relação sem abrir o caderno por instrução? Vale a noite que decidiu gastar? |
| Já há bons modelos na história? | Se Joice recebe a caneta, depois agradece e a devolve. Uma pista da Startup permite ensaiar uma resposta que muda a conversa com o investidor. O mural do quarto usa registros obtidos. [Joice](../../../game/story/joice.rpy#L48) · [Ensaio](../../../game/story/rota_startup/st_18_lancamento.rpy#L201) · [Mural](../../../game/scripts/mechanics/quarto_objetos.rpy#L21) | Qual desses formatos permite reconhecer uma contribuição universitária com menos interrupção? |
| O que já foi jogado? | A revisão anterior percorreu as três rotas até o epílogo usando e pulando o tempo livre. O playtest anterior da Saúde examinou um trecho em maior detalhe. A medição de energia acompanhou quatro políticas de escolha com 52 observações e sem visitas às aulas ou grupos noturnos padrão. [Percursos e exceções](../../validacao/revisao-jogo-2026-11-19/README.md) · [Playtest anterior](../../reviews/2026-11-14-playtest-jogabilidade.md) · [Medição de energia](../../validacao/energia-percursos.md) | As políticas automatizadas não medem interesse dos jogadores. Investigar espontaneamente tanto quem entra no campus quanto quem segue outro caminho. |

Na verificação deste plano, o SDK passou nos seis casos de `universidade` (21 asserções), no caso `intermissoes::saude_sem_noite_nao_inventa_dia` (duas asserções) e nos seis percursos de `narracao_continuidade` (três entradas de cena em dois tamanhos de texto). O último grupo esperou pelas falas no motor. Uma fala aparecer no momento esperado ainda deixa em aberto se o público entendeu o corte. [Universidade](../../../game/tests/universidade.rpy) · [Intermissões](../../../game/tests/intermissoes.rpy) · [Narração](../../../game/tests/narracao_continuidade.rpy)

## Execução com múltiplos agentes

O coordenador mantém um quadro com tarefa, responsável, arquivos, dependências, evidência e aceite. Até três agentes executam em paralelo. Cada pacote abaixo pode ser entregue a um agente em um checkout isolado. A integração acontece na ordem indicada. O coordenador roda as verificações no código integrado e registra o commit testado. Arquivos de rota, telas e testes compartilhados têm um único responsável por rodada.

| Rodada | Agente 1 | Agente 2 | Agente 3 | Condição para seguir |
|---|---|---|---|---|
| 1. Desbloquear e estabelecer a referência | **A** UX mobile e escrita | **B** roteiro, datas e direção de cena | **C** universidade, agenda e registro | A comprova o avanço por toque. B entrega trechos antes/depois. C demonstra presença, ausência, retorno e repetição. Integrar separadamente. |
| 2. Fazer a consequência aparecer | **D** narrativa e aprendizagem, piloto sobre C | **E** arte e áudio sobre os cortes de B | **F** QA, compatibilidade e edição web | D entrega um ciclo completo de uma rota. E confere o corte no jogo. F identifica o build e as limitações de cada resultado. |
| 3. Decidir a extensão | **G** pesquisa com jogadores | **H** UX de mapa, chat e epílogo | **F** regressão das três campanhas | O coordenador decide quais pilotos expandir com base na rodada humana e nos testes integrados. |

Em A, `learning_activities.rpy` fica com a pessoa responsável pela escrita. C usa o ponto de registro já disponível nesse arquivo. Se precisar mudá-lo, entrega a alteração depois da integração de A. Na segunda rodada, D trabalha na oficina e na cena de uso acordada. E recebe as cenas finais da Startup e da Saúde e os arquivos de áudio. O coordenador reserva ao H qualquer edição posterior de `screens.rpy`. Cada agente devolve caminho de reprodução, diferença visível, testes executados, limites e risco de save. Para executar o plano numa sessão futura, usar `superpowers:subagent-driven-development` ou `superpowers:executing-plans`.

### Modelos por tarefa

Os registros das duas rodadas de análise confirmam que os oito agentes usaram `gpt-6.2-astra` com esforço `high`, inclusive nas revisões visual e de UX. A distribuição abaixo vale para a execução do plano. O coordenador usa GPT-6.2 Astra e registra, por tarefa, o modelo solicitado e o confirmado pelo provedor.

| Tarefa | Modelo responsável | Divisão do trabalho |
|---|---|---|
| A · Primeiro acesso em celular | Claude Opus 5.5 | Implementa e revisa currículo, foco do teclado, edição por toque e texto ampliado. F verifica o percurso no build. |
| B · Transições e cronologia | GPT-6.2 Astra | Confere datas, ramos, relógio e continuidade do roteiro. Opus assume a apresentação da cartela quando o ajuste envolver interface. |
| C · Universidade e agenda | GPT-6.2 Astra | Corrige atribuição, custos, presença e persistência. Opus cuida das ações visíveis de adiar, rever e sair da noite. |
| D · Piloto de retorno da aula | GPT-6.2 Astra | Liga a escolha da aula à operação real e à fala de retorno. Se a evidência pedir uma mudança na tela da oficina, Opus faz essa parte. |
| E · Direção de cena e som | Claude Opus 5.5 no visual e GPT-6.2 Astra no áudio | Opus revisa composição, telão, efeitos e legibilidade. GPT cuida de disparos de som, ambiência, volume e sincronização. |
| F · QA, saves e desempenho web | GPT-6.2 Astra | Reproduz falhas, testa compatibilidade e compara os builds. |
| G · Playtest com estreantes | Claude Opus 5.5 | Prepara o protocolo de UX e analisa observações reais. Pessoas jogam os trechos e respondem às perguntas. |
| H · Mapa, chat e epílogo | Claude Opus 5.5 na interface e GPT-6.2 Astra na lógica | Opus cuida da navegação, dos controles e dos textos de interface. GPT cuida das regras de disponibilidade, histórico e conquistas. |

O coordenador pode escolher **GPT-6.2 Sol** (`gpt-6.2-sol`) para subtarefas gerais simples, como conferir as referências de cenas em B ou executar uma suíte de regressão já definida em F. O diagnóstico de falhas complexas em F cabe ao Astra.

Ao despachar, usar o ID do modelo escolhido (`gpt-6.2-astra`, `gpt-6.2-sol` ou `claude-opus-5-5`). Em pacotes mistos, os dois agentes contam para o limite de três simultâneos. Se a rodada estiver cheia, encaminhar a parte complementar quando abrir uma vaga. Para Claude a partir de um coordenador Codex, usar um worker Claude pelo Orca com o modelo explícito.

**Claude Fable 5.2 (`claude-fable-5-2`) fica reservado para parecer excepcional.** Por exemplo, F poderia consultá-lo caso uma incompatibilidade entre saves e o retorno de cenas continuasse sem explicação depois de reproduzida e de testadas as hipóteses do responsável. O coordenador envia a evidência e uma pergunta delimitada. O responsável testa a hipótese devolvida. Uma falha isolada de teste ou indisponibilidade de aparelho é tratada pela própria frente.

### A · Primeiro acesso em celular

- [x] Reproduzir pelo caminho quarto → currículo → vagas. Corrigir o foco inicial em `game/scripts/mechanics/portal_vagas.rpy`. O nome padrão permite avançar. Editar, concluir ou cancelar devolve o foco ao formulário. Escolher como implementar a edição depois de verificar teclado Ren'Py e teclado do aparelho.
- [x] Aplicar o comportamento verificado aos campos de requisito, critério e evidência em `game/scripts/mechanics/learning_activities.rpy`. Conferir também a justificativa de reabertura em `oficina_farol.rpy` e o apelido do gato. Testar “João” e “A ação é válida”, voltar, girar e confirmar. Guardar o texto exato e aplicar a ação uma única vez.
- [x] Em `game/screens.rpy` e nas telas atingidas, fazer “Texto maior” produzir diferença observável no celular. Testar todos os tratamentos no currículo e a fala seguinte. Ajustar a redação de abertura e epílogo à decisão sobre tratamento.
- [ ] Aceite da release em Safari/iPhone e Chrome/Android, nas duas orientações, desde “Começar”, sem teclado físico. Registrar capturas, versão, resolução e resultado. Até lá, registrar somente a cobertura obtida na emulação.

### B · Fazer o tempo e o lugar concordarem com a partida

- [x] Usar a matriz anexa para marcar, em cada corte crítico, último sinal antes da saída, primeiro sinal na chegada, relógio, fundo, áudio, ações disponíveis e o que a pessoa realmente viveu. Descrever os ramos de quem pulou, estava presente ou virou a noite. Começar por três erros que se podem provar sem interpretação.
- [x] Na Startup, corrigir a entrevista que chama de sexta o lanche registrado no sábado, preservando a variante de partidas antigas quando aplicável. Na Saúde, condicionar a lembrança da terça ao fato que a fala descreve. No Corporativo, fazer a revisão de sexta deixar o escritório noturno e o relógio de quarta se a ação já mudou de dia. [Entrevista](../../../game/story/rota_startup/st_05_entrevista.rpy) · [Saúde](../../../game/script.rpy) · [Revisão corporativa](../../../game/story/rota_corporativo/co_15_gestao.rpy)
- [x] Aplicar a regra editorial abaixo a um corte de cada tipo. Na montagem da semana do lançamento, conferir quarta às 8h e quinta às 14h20, inclusive nos dois ramos da aprovação. Prototipar na Saúde a chegada às semanas 4 (arquitetura) e 8 (implantação) com a cartela existente, usando fase e semana se o dia for desconhecido. Guardar o percurso que dispensa a noite opcional. Preservar o suspense da implantação corporativa que atravessa a meia-noite. Mostrar lado a lado última fala, primeiro quadro e primeira ação disponível. [Lançamento](../../../game/story/rota_startup/st_18_lancamento.rpy) · [Noites oficiais](../../design/cronologia-semanal.md)

| O que mudou para quem joga | Tratamento proposto | Critério de aceite |
|---|---|---|
| Outro dia abre um compromisso, muda disponibilidade ou exige que se tome uma decisão | Reutilizar a cartela `im_indicador_dia` quando a chegada ainda estiver ambígua. Informar dia, lugar e compromisso na chegada ou em uma consulta já disponível. Verificar os nomes de quinta e domingo antes de usá-los. | Depois de dispensar a cartela, acelerar o texto ou carregar um save naquele ponto, a pessoa consegue recuperar a informação antes de decidir. |
| Passaram algumas horas, houve um deslocamento, ou a primeira fala já situa bem o corte | Um fundo correspondente e uma indicação curta quando necessária. Se o grupo saiu do palco, também sai a ação “Ler painel”. | Texto, pessoas, área tocável, som e hora pertencem ao destino. Nenhum clique extra para confirmar uma viagem já concluída. |
| Uma montagem condensa vários dias, ou o roteiro só informa “na semana seguinte” | Marcar os saltos que importam na narração. Ocultar o relógio até a próxima hora conhecida ou sincronizá-lo em cada marco. Conservar a precisão temporal que a história sustenta. | Uma única manhã não permanece visível por três dias. A interface não inventa o dia de um encontro, nem atribui presença a quem pulou. |

A cartela existente dura 2,8 s, ou 1,4 s com movimento reduzido, aceita dispensa e pode ser pulada no avanço rápido. O mapa já apresenta dia, período, localização e tempo disponível durante o tempo livre. A hipótese a testar é que uma âncora na chegada e a possibilidade de consultar o compromisso resolvem os cortes ambíguos. Só vale prototipar uma nova tela se jogadores continuarem se perdendo no mesmo corte. [Cartela](../../../game/scripts/mechanics/intermissao_fluxo.rpy#L235) · [Mapa](../../../game/scripts/mechanics/mapa_screen.rpy#L515)

### C · Dar significado à ida e à volta da faculdade

- [x] Em `game/scripts/mechanics/agenda_semanal.rpy`, separar abrir/fechar o menu de encerrar a noite. Reservar → abrir menu → voltar deve conservar minutos e reserva. Sair pelo controle explícito deve informar a consequência. Atualizar o teste que hoje exige o encerramento com Esc. Conferir nas três rotas com texto normal e ampliado.
- [x] Em `game/logic/universidade.rpy` e `game/scripts/mechanics/universidade.rpy`, distinguir nova folha, releitura e preparação de folha existente. Ao completar os três temas, oferecer consulta ou retorno ao projeto e explicar o que ainda é possível fazer. Comparar caderno e minutos antes e depois. Uma revisita só custa a atividade que o jogador aceitou realizar.
- [x] Se a bancada já revelou que *Cancelar* perde um de três lembretes, começar a folha pela comparação com a versão corrigida. Explicitar que “Deixar para depois” durante a atividade adia a folha, mas a aula já consumiu tempo e energia. Verificar o custo desde a entrada na noite e distinguir essa escolha de sair antes de entrar na aula.
- [x] Para Saúde e Corporativo, registrar em cada tema a operação que demonstra a ideia escolhida. Testar dois apoios preparados, uma única operação, duas operações distintas e a ordem inversa. Se uma operação realmente comprovar duas ideias, tornar as duas evidências identificáveis. No chamado corporativo, apresentar identificador e resultado que o jogo já guardou.
- [x] No grupo, usar o histórico para devolver uma conversa já iniciada, um convite ou uma leitura por quem esteve presente. Testar primeira visita, revisita com e sem novidade, recusa e retorno. Informar antes da decisão quando se trata de uma sessão de acompanhamento. Preservar o custo normal de 60 minutos para aula e 45 para grupo, a janela especial da Startup e a possibilidade de passar a noite de outro jeito. [Regras das aulas](../../design/aulas-universidade.md) · [Matriz de provas e contraprovas](../../validacao/revisao-jogo-2026-11-19/universidade.md)

### D · Piloto de retorno reconhecível

- [x] **Primeiro piloto proposto — a aula de critério na Startup.** Na quinta da semana 3, a pessoa experimenta na faculdade por que uma mensagem de sucesso, sozinha, não comprova que a lista ficou correta. Na oficina da terça da semana 6, pode recuperar a pergunta e conferir um gasto e o total antes e depois de cancelar a exclusão. Na devolutiva, a equipe comenta o resultado real da amostra e o artefato que o comprova. Se o ensaio encontrou um problema, esse também é um retorno válido. [Conteúdo](../../../game/data/universidade.rpy) · [Cena da oficina](../../../game/story/rota_startup/st_16_codificacao.rpy#L94) · [Resultado do ensaio](../../../game/logic/oficina_trocado.rpy#L137)
- [x] Testar cinco trajetórias antes de escrever variantes para outras rotas: não ir, só ler, preparar sem aplicar, aplicar e encontrar falha, aplicar e obter o resultado esperado. Vincular o reconhecimento à operação registrada e ao resultado. Quem seguiu outra trajetória continua conseguindo resolver a mesma tarefa e terminar o estágio. Guardar/carregar antes e depois não duplica tempo ou crédito.
- [x] Inserir a devolutiva na conversa de Davi e no recibo da oficina.
- [ ] Comparar com a versão atual, em que o retorno fica no caderno. Medir se o jogador explica o que trouxe da faculdade. Se o retorno continuar imperceptível, rever essa cena antes de criar outras aulas. Se funcionar, priorizar no Corporativo a comparação de um chamado e, na Saúde, um caso de ensaio cujo resultado possa ser mostrado.

### E · Direção de cena e som

- [x] Em `st_18_lancamento.rpy`, alinhar chegada, ensaio, projeção e despedida do Demo Day. O telão recebe o gráfico na hora da apresentação. Conferir se a plateia corresponde à descrição e se o painel deixa de responder no corredor. Na Saúde, trocar o consultório pelo ônibus na avaliação e identificar a doutora como autora da chamada no deploy. Corrigir o título no fundo compartilhado de epílogo e créditos. [Cenas, imagens e pontos de corte](../../validacao/revisao-jogo-2026-11-19/README.md#3-arte-identidade-visual-e-continuidade)
- [x] Em `game/logic/audio_local.rpy` e nas duas saídas de edifício identificadas, testar a passagem de ambiente interno para a rua. Com volume de voz zero a reação deve conservar o ganho da música. Com voz audível, ouvir a atenuação e o retorno. Configurar amostras de voz e efeito nas preferências.
- [ ] Comparar escuta em fone e alto-falante do celular, avanço normal e rápido. [Medições e cenas](../../validacao/revisao-jogo-2026-11-19/README.md#4-música-efeitos-e-carregamento)
- [x] Experimentar um efeito por cena. Na ligação da Saúde, testar nome da doutora + “brr” com som, em mudo e com movimento reduzido. No ônibus da Startup, o segundo toque após “sem sinal” pode produzir dois lançamentos de R$ 7 que a pessoa consegue apontar. Manter esse segundo piloto para depois da correção de data em B. Evitar acrescentar uma espera obrigatória só para tocar a animação.

### F · Confiabilidade, desempenho web e saves

- [x] Corrigir a preparação do teste de chat em `game/tests/ponta_a_ponta.rpy`: avançar o documento da cozinha, abrir o contato e exigir a volta à cena de origem. Investigar `joice_percurso` isolada e depois de agenda/favores. Registrar a primeira exceção e ordem das suítes se reaparecer. Para o save legado da Saúde, repetir `compatibilidade_continuidade::atual_fala_paga` com a base identificada no relatório. Verificar retorno, custo e recompensa uma só vez. Resultado inconclusivo permanece aberto.
- [x] Comparar duas exportações de uma mesma revisão em `tools/build-itch-web.py`. O ponto de partida medido é 94.453.029 bytes no ZIP inicial, dos quais 44.528.916 correspondem a WAV comprimidos dentro do ZIP. Medir transferência e tempo até “Começar” e primeira fala com cache frio, no mesmo aparelho e perfil de rede, em pelo menos três pares de execuções. Registrar mediana e variação. Adotar a alteração somente com ganho repetível e fala, sincronismo, loop e retomada aprovados.
- [x] Rodar lint e os testes de cada pacote em uma cópia isolada da revisão integrada. Usar o Python do SDK e a forma `renpy.py <copia-do-projeto> test <suite-ou-suite::caso> --savedir <saves-exclusivos>`. Para `compatibilidade_continuidade`, seguir a preparação da base descrita na [validação de saves](../../validacao/compatibilidade-saves.md). Usar o mesmo procedimento de limpeza da revisão. Não usar partidas pessoais como fixture.

### G · Playtest de orientação e valor da universidade

- [x] Preparar o [protocolo de sessões](../../validacao/revisao-jogo-2026-11-19/playtest.md) e as fichas para separar escolha livre, tarefa dirigida e explicação espontânea. A rodada técnica usou perfis móveis emulados.

- [ ] Recrutar cinco pessoas que ainda não conheçam o jogo para a primeira rodada exploratória. Incluir quem joga pelo celular. Alternar a ordem dos trechos entre participantes e registrar plataforma, rota, estado inicial, som e movimento. Primeiro observar uma escolha livre de noite, incluindo quem prefere ir embora. Depois usar saves equivalentes para comparar os ramos de presença e ausência. Distinguir escolha livre de tarefa solicitada.
- [ ] Parar após um corte ambíguo, uma mudança clara e uma retomada, antes de abrir o mapa. Perguntar “Conte o que acabou de acontecer e o que você espera fazer agora”. Registrar resposta espontânea e, separadamente, dia/período, lugar e próximo compromisso após pergunta direta. Aceitar “na semana seguinte” quando isso é tudo o que a história informa. Registrar abertura do mapa como forma de recuperação.
- [ ] Após a oficina, perguntar “O que ajudou você a chegar a essa conclusão?” e “Você gastaria outra noite nessa atividade? Por quê?”. Registrar se lembra da aula, qual ação relaciona ao trabalho, se consegue apontar o resultado e o que teria feito com o tempo. Perguntar a quem pulou o campus como chegou à solução. Anotar falas literais anonimizadas.
- [ ] Para orientação, propor como referência quatro de cinco novatos situando o corte e o compromisso, por corte crítico, e zero bloqueios por toque. Para o campus, conduzir a comparação do anexo com seis estreantes na versão atual e seis no piloto, a partir de estados equivalentes. Propor expansão se ao menos quatro dos seis no piloto mostrarem e explicarem o resultado sem ajuda, com melhora sobre a versão atual e acesso preservado para quem faltou. Registrar denominadores por condição, inclusive quantos escolheram espontaneamente o ciclo completo. Se houver poucas visitas livres, observar o ciclo em tarefa dirigida e identificar essa diferença. São referências para a decisão editorial. [Roteiro de comparação](../../validacao/revisao-jogo-2026-11-19/universidade.md#piloto-jogável-e-critério-para-expandir)

### H · Outras melhorias com critério de entrada

| Entrega | Onde começar | Como decidir se entra |
|---|---|---|
| Chat da Bia na semana 8 e histórico de contatos ausentes | Rota Startup, tela de contatos e suíte `chat_contextual` | Na segunda da semana 8 aparece o assunto correto. É possível reler a conversa de alguém indisponível. Enviar continua seguindo a disponibilidade daquela pessoa. |
| Mapa, saves e reconhecimento final | `mapa_screen.rpy`, `game/screens.rpy`, epílogo e regra da conquista “Guardião dos dados” | A lista de destinos conserva a preferência da pessoa. Um jogador encontra e retoma seu slot em português. Conquista e resumo concordam diante de decisão assistida e independente. |
| Um ensaio que se vê no telão, uma linha original/importada no Corporativo, uma decisão lembrada no epílogo | Demo Day, carga histórica e registro de aprendizagem | Expandir um piloto de cada vez, depois de D/G. Usar valores da partida, comparar os dois ramos, manter acesso em tela pequena, permitir fechar por toque e mostrar apenas o que o save prova. [Cinco pilotos com cenas e aceites](../../validacao/revisao-jogo-2026-11-19/README.md#5-ideias-para-experimentar-em-cena) |

## Entrega e decisão de expansão

1. **Candidato jogável.** Corrigir o bloqueio de entrada e a perda acidental da noite. Lint limpo. Rodar `agenda_semanal`, `universidade`, `narracao_continuidade`, `intermissoes` e `ponta_a_ponta` conforme o pacote. Percorrer até o epílogo em Saúde, Startup e Corporativo, com o tempo livre usado e pulado. Comparar saves antigos nos pontos alterados. Registrar falhas reais e testes desatualizados separadamente.
2. **Coerência demonstrada.** Para cada correção temporal, guardar o par antes/depois e a variante de ausência. Para a universidade, guardar o trio folha → operação → devolutiva e o controle de quem não fez a aula. Para música, anexar medição e conferência por escuta. Para touch, identificar onde foi emulação e onde foi aparelho físico.
3. **Decisão editorial.** Se as pessoas se orientam pelos sinais já existentes, estender os ajustes de texto e cenário aos próximos cortes da matriz. Se continuam perdidas, prototipar uma informação consultável antes de cobrar mais um clique. Se entendem a aula mas preferem outra atividade, registrar o motivo antes de mudar custos ou oferecer recompensa. Se uma segunda visita só repete a primeira, encurtá-la ou substituí-la por uma devolutiva. Só então multiplicar a solução pelas demais semanas e rotas.
