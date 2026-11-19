# Implementação e verificação do plano de evolução

Execução local na versão 1.8.0-trilhas, com o SDK Ren’Py 8.5.3.26051504. A referência para comparar o comportamento é o commit `8cec0d4`. O [plano de evolução](../../superpowers/plans/2026-11-19-evolucao-jogabilidade-campus-e-transicoes.md) descreve as escolhas de design e os critérios de expansão.

## Resultados por frente

| Frente | Entrega e verificação |
|---|---|
| A · Digitação | Em `bf3a858`, o currículo abre com o nome e o tratamento opcionais. O teclado tem letras acentuadas e controles para concluir ou cancelar. O botão “Texto maior” também amplia a escrita na tela pequena. Em `d080c6a`, o Farol ganhou “Nova linha”. A suíte de toque tem 11 casos. O navegador de computador mantém a entrada HTML do SDK. [Apelido do gato no SDK](teclado-apelido-sdk.png) |
| B · Continuidade | Em `0f1740b`, a entrevista da Startup distingue a sexta legada do sábado. A Saúde lembra a terça conforme a presença, recupera a fase e o compromisso pelo Histórico nas semanas 4 e 8 e situa a especificação na véspera. A revisão corporativa é apresentada na sexta às 15h. A montagem da Startup e o ônibus da tarde usam sinais coerentes. O agente confirmou 42 casos no motor e 31 testes Python. |
| C · Estado do campus | Em `f2e7d11`, a folha tem estado por tema e rota. Uma operação pode servir de evidência quando demonstra aquela ideia. O histórico do grupo permite retornar a uma conversa e a consulta do chamado mostra o resultado registrado. O agente confirmou 139 testes Python em nove módulos. |
| D · Da faculdade à oficina | Em `11aac65` e `9630e46`, o jogador pode recuperar a pergunta de critério antes da oficina da semana 6. O recibo e a fala de Davi mostram o gasto e o total antes e depois do primeiro cancelamento observado, inclusive quando o teste falha. Quem pulou a faculdade continua podendo usar a mesma bancada e testar o cancelamento. O agente confirmou os cinco percursos do plano, 17 casos do Trocado, seis de universidade e 70 testes Python. |
| E · Áudio | Em `5a2049c`, a voz no mudo conserva o ganho musical em 0,55. Com uma reação audível, o ganho medido foi de 0,55 a 0,242 e voltou a 0,55. As saídas do Instituto e da Torre trocam a ambiência interna pela externa. Preferências oferece amostras de voz e efeito. Foram 81 testes Python e 47 casos no SDK, com captura digital de áudio. A comparação em fones e no alto-falante de um celular depende de escuta em aparelho. |
| F · Retorno do chat | O teste passa pelo documento da cozinha antes de abrir os contatos e exige chegar à fala seguinte ao chat. Caso isolado aprovado no SDK. Commit `c76cd0b`. |
| H · Estado e reconhecimento | Em `0149118`, Bia tem o assunto da despedida na segunda da semana 8, e o histórico de um contato ausente pode ser relido sem enviar, avançar o relógio ou dar amizade. “Guardião dos dados” usa as duas decisões autônomas e preserva conquistas antigas. O agente confirmou 68 testes Python, 30 casos no SDK e retomada de save. O rollback também apagava a variável usada para comparar a afinidade no próprio teste. Em `1f23bd4`, essa referência sobrevive ao rollback. As suítes de chat passaram em sequência com 19 casos e 134 asserções. |

### O que a pessoa vê quando o tempo muda

| Corte | Antes da correção | O que acontece ao jogar |
|---|---|---|
| Entrevista da Startup | Toda partida chamava o lanche de sexta. | A entrevista recupera sábado para quem viveu o incidente no ônibus nesse dia. O save anterior ao sábado conserva sexta. |
| Saúde, quinta da semana 3 | A fala podia atribuir o grupo de terça a quem havia faltado. | A cena abre no escritório às 9h18. A lembrança do grupo só aparece para quem participou. Reservar e faltar também conta como ausência. |
| Saúde, semanas 4 e 8 | Pular uma noite deixava poucas indicações de qual etapa começava. | A cartela mostra “Semana 4 · Arquitetura” ou “Semana 8 · Implantação”. A primeira conversa identifica escritório e compromisso. O Histórico conserva esse trecho depois de carregar. |
| Corporativo, revisão da RFC | A narração já dizia sexta, mas o escritório e o relógio continuavam na quarta à noite. | A simulação da falha permanece na quarta às 22h30. Na devolutiva, cenário, relógio e fala chegam juntos à sexta às 15h. |
| Startup, semana do lançamento | O relógio atravessava uma montagem de vários dias e o ônibus da tarde podia parecer noturno. | O relógio se recolhe durante a montagem, reaparece na quarta ao meio-dia e indica 14h20 na viagem de quinta com luz da tarde. |

Os casos no SDK cobrem quem participou, reservou e faltou, pulou a noite ou carregou uma partida anterior. O efeito sobre a orientação de um estreante depende da observação descrita no plano. [Casos de cronologia](../../../game/tests/cronologia_semanal.rpy) · [Matriz das 24 semanas de campanha](transicoes.md)

### Retomada de saves e percurso de Joice

O teste da fala de estudo parava antes de entrar na cena. Em um perfil novo, a tela visível era a confirmação do SDK sobre a origem do save. Para testar a partida, conferimos o SHA-256 do arquivo sintético e registramos a chave pública de verificação desse emissor somente no perfil descartável da execução. O SDK verificou a assinatura normalmente. A partida chegou à fala, voltou à sala após o estudo e conservou o custo e a recompensa ao carregar outra vez. O caso passou com 13 asserções. [Origem, hash e estado esperado da fixture](../compatibilidade-saves.md)

Na sequência agenda → favores → Joice, em processos do mesmo SDK e com o mesmo diretório de saves sintéticos, passaram 38, 13 e 6 casos, respectivamente. O último efetuou 63 asserções. A exceção observada na revisão anterior não reapareceu nessa sequência. Uma execução sem falha não identifica a causa da ocorrência anterior.

Os três mapas antigos, um por rota, também chegaram ao destino. O teste esperava o resumo enquanto o jogo mostrava a chegada à república com o botão de continuar. Em `1094718`, o teste confere o endereço e avança por esse controle. Os quatro hashes coincidiram com a documentação histórica. A suíte completa passou com quatro casos e 49 asserções.

### Da tela inicial às vagas por toque

No Chromium em um iframe local do tamanho da tela, a partida começou em “Começar”, passou pela coleta de objetos no quarto e chegou ao currículo. Os testes tocaram os três tratamentos, digitaram “João” tecla a tecla, giraram o aparelho emulado com o editor aberto, confirmaram, tentaram outro nome e cancelaram. A partida preservou “João” e “Outro” e abriu o portal de vagas. A ponte de automação localizou os controles no canvas e leu o estado do jogo. Os comandos de edição e avanço vieram de toques no navegador.

Três testes complementares abriram diretamente o contexto da atividade para verificar o que o formulário guardava. Foi possível digitar “A ação é válida”, associar esse trecho a uma evidência e reabrir o chamado no Farol com uma justificativa em duas linhas. O ponto de partida por atividade dispensa repetir várias semanas de campanha para chegar a cada editor.

No Windows, o WebKit disponível para emulação de iPhone parou ao carregar até mesmo a versão publicada, com `ReferenceError: Can't find variable: AudioContext`. O perfil de iPhone no Chromium cobre dimensões, toque e rotação. A execução em Safari/iOS continua pendente. A rotação emulada e os resultados do SDK também não medem o conforto de leitura nem a precisão dos toques de uma pessoa.

### O menu antigo de vagas

O SDK gerou uma partida sintética na revisão `983d1df`, recolhendo os objetos do quarto, usando o nome padrão, selecionando “Feminino” e salvando no menu antigo de vagas. O mesmo perfil descartável carregou o slot em `d080c6a`. A história retornou à apresentação das três oportunidades às 7h20 com nome, tratamento e inventário preservados. O portal abriu às 7h24 sem candidatura antecipada. O caso de compatibilidade passou com sete asserções.

### Resíduos identificados

A revisão automática bloqueou a remoção de duas pastas temporárias desta execução com a mensagem `blocked by policy`. O coordenador conferiu o conteúdo em 19/11/2026. A primeira contém a cópia isolada e os dados sintéticos de um teste encerrado. A segunda contém as 11 capturas reproduzíveis do agente de digitação. A captura do apelido usada neste relatório está no repositório.

- `X:\dev-tmp\requirements-whisper\evolucao-1911-qa-ma7xf7w_` — 1.618.547.318 bytes.
- `X:\dev-tmp\Requirements-Whisper\pacote-a` — 3.865.852 bytes.
