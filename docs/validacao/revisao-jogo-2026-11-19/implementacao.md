# Implementação e verificação do plano de evolução

Execução local na versão 1.8.0-trilhas, com o SDK Ren’Py 8.5.3.26051504. A referência para comparar o comportamento é o commit `8cec0d4`. O [plano de evolução](../../superpowers/plans/2026-11-19-evolucao-jogabilidade-campus-e-transicoes.md) descreve as escolhas de design e os critérios de expansão.

## Responsáveis e modelos

O run local do Orca foi `run_ed14ae1a3bee`. Até três agentes trabalharam ao mesmo tempo. O coordenador integrou os resultados na `main` e repetiu as verificações na exportação do jogo.

| Frente | Modelo escolhido e registrado | Entrega |
|---|---|---|
| A | Claude Opus 5.5 | Currículo, teclado, escrita, textos opcionais e revisão do layout em tela pequena |
| B | GPT-6.2 Astra | Cronologia das oito semanas e retomada de partidas |
| C | GPT-6.2 Astra e Claude Opus 5.5 | Estado e evidências da universidade pelo Astra. Agenda e tela das aulas pelo Opus. |
| D | GPT-6.2 Astra | Ensaio de cancelamento, recibo e fala de Davi |
| E | Claude Opus 5.5 e GPT-6.2 Astra | Direção visual pelo Opus. Mixagem, amostras e ambiências pelo Astra. |
| F | GPT-6.2 Astra | Comparação das duas exportações, QA e correção da regressão de rotina |
| G e H | Claude Opus 5.5 e GPT-6.2 Astra | Protocolo e interface pelo Opus. Disponibilidade, histórico e condições de conquista pelo Astra. |

O GPT-6.2 Sol, confirmado no registro do provedor, preparou e conferiu os três slots do estudo do campus em `79205b24`. Os três retomaram a mesma fala na versão Windows, com o mesmo total e os mesmos gastos. A releitura apareceu somente com a folha preparada. As diretrizes globais de Codex e Claude registram GPT-6.2 Sol como opção para tarefas simples e Claude Fable 5.2 como consultor excepcional. Os diagnósticos desta execução foram resolvidos pelos responsáveis. A análise anterior à execução usou oito agentes GPT-6.2 Astra.

## Resultados por frente

| Frente | Entrega e verificação |
|---|---|
| A · Digitação | Em `bf3a858`, o currículo abre com o nome e o tratamento opcionais. O teclado tem letras acentuadas e controles para concluir ou cancelar. O botão “Texto maior” também amplia a escrita na tela pequena. Em `d080c6a`, o Farol ganhou “Nova linha”. A suíte de toque tem 11 casos. O navegador de computador mantém a entrada HTML do SDK. [Apelido do gato no SDK](teclado-apelido-sdk.png) |
| B · Continuidade | Em `0f1740b`, a entrevista da Startup distingue a sexta legada do sábado. A Saúde lembra a terça conforme a presença, recupera a fase e o compromisso pelo Histórico nas semanas 4 e 8 e situa a especificação na véspera. A revisão corporativa é apresentada na sexta às 15h. A montagem da Startup e o ônibus da tarde usam sinais coerentes. O agente confirmou 42 casos no motor e 31 testes Python. |
| C · Estado do campus | Em `f2e7d11`, a folha tem estado por tema e rota. Uma operação pode servir de evidência quando demonstra aquela ideia. O histórico do grupo permite retornar a uma conversa e a consulta do chamado mostra o resultado registrado. O agente confirmou 139 testes Python em nove módulos. |
| C · Agenda e releitura | Em `24178b7`, o menu da noite e da aula tem um botão por toque. Esc e Voltar mantêm a reserva. Se há reserva pendente, “Encerrar a noite” mostra a falta e permite continuar. A pessoa pode consultar as folhas gratuitamente antes de aceitar uma revisita de 60 minutos e 1 de energia. A suíte da agenda passou com 44 casos e 184 asserções, e a da universidade com 15 casos e 71 asserções. |
| D · Da faculdade à oficina | Em `11aac65` e `9630e46`, o jogador pode recuperar a pergunta de critério antes da oficina da semana 6. O recibo e a fala de Davi mostram o gasto e o total antes e depois do primeiro cancelamento observado, inclusive quando o teste falha. Quem pulou a faculdade continua podendo usar a mesma bancada e testar o cancelamento. O agente confirmou os cinco percursos do plano, 17 casos do Trocado, seis de universidade e 70 testes Python. |
| E · Áudio | Em `5a2049c`, a voz no mudo conserva o ganho musical em 0,55. Com uma reação audível, o ganho medido foi de 0,55 a 0,242 e voltou a 0,55. As saídas do Instituto e da Torre trocam a ambiência interna pela externa. Preferências oferece amostras de voz e efeito. Foram 81 testes Python e 47 casos no SDK, com captura digital de áudio. A comparação em fones e no alto-falante de um celular depende de escuta em aparelho. |
| E · Direção visual | Em `f176523c`, o telão do Demo Day acompanha a chegada, a apresentação e o fim da projeção. Na apresentação, a luz baixa sobre o público e “Ler painel” fica acessível entre os avisos e o slide. Na saída, o painel deixa de responder. Na Saúde, o ônibus acompanha a volta da avaliação e a ligação identifica a doutora, inclusive no mudo. Na Startup, tocar outra vez depois da perda de sinal mostra duas cobranças de R$ 7. O avanço normal segue disponível. O fundo de epílogo e créditos identifica o jogo pelo título correto. [Seis momentos capturados no motor](direcao-cena.jpg) · [Casos de direção de cena](../../../game/tests/direcao_cena.rpy) |
| F · Tamanho e áudio do Web | Em três pares de visitas com cache frio, comprimir 303 WAVs reduziu o arquivo inicial em 9.543.654 bytes e a mediana até a primeira fala passou de 52,85 s a 51,52 s. O Chromium perdeu a voz e o efeito testados nas três sessões experimentais. A exportação padrão continua em PCM. [Medição, amplitudes e método](desempenho-web.md) |
| F · Retorno do chat | O teste passa pelo documento da cozinha antes de abrir os contatos e exige chegar à fala seguinte ao chat. Caso isolado aprovado no SDK. Commit `c76cd0b`. |
| H · Estado e reconhecimento | Em `0149118`, Bia tem o assunto da despedida na segunda da semana 8, e o histórico de um contato ausente pode ser relido sem enviar, avançar o relógio ou dar amizade. “Guardião dos dados” usa as duas decisões autônomas e preserva conquistas antigas. O agente confirmou 68 testes Python, 30 casos no SDK e retomada de save. O rollback também apagava a variável usada para comparar a afinidade no próprio teste. Em `1f23bd4`, essa referência sobrevive ao rollback. As suítes de chat passaram em sequência com 19 casos e 134 asserções. |
| H · Interface | Em `1c5a60ba` e `fc50cac0`, o mapa conserva a escolha de lista entre semanas. O telefone permite reler conversas de contatos ausentes. A tela de partidas mostra página, espaço vazio, data e confirmações em português. O teste tocou no slot, cancelou e depois confirmou para voltar à fala salva. |
| G · Pesquisa | O protocolo de `e3e1815c` contém estados de partida, perguntas, condições de comparação e fichas para registrar respostas. O roteiro compara aula ausente, folha guardada e folha preparada na mesma oficina. Foram feitos ensaios técnicos, com zero participantes humanos. [Protocolo de playtest](playtest.md) · [Guia dos três slots](partidas-piloto.md) |

### Onde a aula aparece no estágio

Na quinta da semana 3 da Startup, a folha de critério propõe conferir o que sobrou da lista depois de cancelar. Na terça da semana 6, a bancada permite recuperar a pergunta. Na amostra defeituosa, o almoço desaparece e o total cai de R$ 100 para R$ 80. Na versão corrigida, o almoço continua na lista e o total permanece em R$ 100. Davi aponta o primeiro resultado realmente obtido. O teste também usa uma amostra de outro valor para verificar que o recibo acompanha o gasto da partida. Quem só leu ou deixou de ir à aula mantém a mesma oficina e pode descobrir o defeito por conta própria. [Cena da oficina](../../../game/story/rota_startup/st_16_codificacao.rpy) · [Cinco percursos e amostras](../../../game/tests/oficina_trocado.rpy)

### O que a pessoa vê quando o tempo muda

| Corte | Antes da correção | O que acontece ao jogar |
|---|---|---|
| Entrevista da Startup | Toda partida chamava o lanche de sexta. | A entrevista recupera sábado para quem viveu o incidente no ônibus nesse dia. O save anterior ao sábado conserva sexta. |
| Saúde, quinta da semana 3 | A fala podia atribuir o grupo de terça a quem havia faltado. | A cena abre no escritório às 9h18. A lembrança do grupo só aparece para quem participou. Reservar e faltar também conta como ausência. |
| Saúde, semanas 4 e 8 | Pular uma noite deixava poucas indicações de qual etapa começava. | A cartela mostra “Semana 4 · Arquitetura” ou “Semana 8 · Implantação”. A primeira conversa identifica escritório e compromisso. O Histórico conserva esse trecho depois de carregar. |
| Corporativo, revisão da RFC | A narração já dizia sexta, mas o escritório e o relógio continuavam na quarta à noite. | A simulação da falha permanece na quarta às 22h30. Na devolutiva, cenário, relógio e fala chegam juntos à sexta às 15h. |
| Startup, semana do lançamento | O relógio atravessava uma montagem de vários dias e o ônibus da tarde podia parecer noturno. | O relógio se recolhe durante a montagem, reaparece na quarta ao meio-dia e indica 14h20 na viagem de quinta com luz da tarde. |

Os casos no SDK cobrem quem participou, reservou e faltou, pulou a noite ou carregou uma partida anterior. O efeito sobre a orientação de um estreante depende da observação descrita no plano. [Casos de cronologia](../../../game/tests/cronologia_semanal.rpy) · [Matriz das 24 semanas de campanha](transicoes.md)

#### Do último sinal à primeira ação

| Corte | Último sinal antes da saída | Primeiro quadro e som | O que se pode fazer na chegada |
|---|---|---|---|
| Saúde, semanas 4 e 8 | A semana anterior se encerra na parada de retomada, inclusive com as noites puladas. | A cartela identifica escritório e fase às 9h. A conversa começa no escritório ocupado, às 9h10 na arquitetura e às 9h09 na implantação. Há som de reunião nas duas cenas. | Dispensar a cartela e seguir a reunião. O Histórico recupera o compromisso se a pessoa avançou rápido ou carregou a partida. |
| Startup, lançamento | Com a exclusão pronta ou atrasada, o texto chega à quarta às 8h e o relógio fica recolhido durante a montagem. | Às 12h, o relógio volta, o coworking aparece à luz da tarde e entra a música de trabalho concentrado. | Acompanhar os cadastros e ver no painel o efeito do pico. O histórico de testes da equipe determina o resultado. |
| Startup, Demo Day | O teste do túnel deixa um único café de R$ 5 no aplicativo às 14h20 de quinta. | Às 15h, as cadeiras do auditório começam a encher e o telão mostra a marca da aceleradora. | Escolher quem ajudar antes da apresentação. Durante a fala, tocar em “Ler painel”. Na despedida, a projeção se apaga. |
| Corporativo, revisão | Na quarta às 22h30, o segundo ensaio zera os registros corrompidos. Os dois ramos chegam a esse resultado, com preparos diferentes. | O escritório iluminado e o relógio das 15h acompanham a devolutiva de sexta. O corte respeita a preferência de movimento. | Ler os comentários da RFC e entrar no tempo livre de sexta se ele estiver habilitado. |

### Retomada de saves e percurso de Joice

O teste da fala de estudo parava antes de entrar na cena. Em um perfil novo, a tela visível era a confirmação do SDK sobre a origem do save. Para testar a partida, conferimos o SHA-256 do arquivo sintético e registramos a chave pública de verificação desse emissor somente no perfil descartável da execução. O SDK verificou a assinatura normalmente. A partida chegou à fala, voltou à sala após o estudo e conservou o custo e a recompensa ao carregar outra vez. O caso passou com 13 asserções. [Origem, hash e estado esperado da fixture](../compatibilidade-saves.md)

Na sequência agenda → favores → Joice, em processos do mesmo SDK e com o mesmo diretório de saves sintéticos, passaram 38, 13 e 6 casos, respectivamente. O último efetuou 63 asserções. A exceção observada na revisão anterior não reapareceu nessa sequência. Uma execução sem falha não identifica a causa da ocorrência anterior.

Os três mapas antigos, um por rota, também chegaram ao destino. O teste esperava o resumo enquanto o jogo mostrava a chegada à república com o botão de continuar. Em `1094718`, o teste confere o endereço e avança por esse controle. Os quatro hashes coincidiram com a documentação histórica. A suíte completa passou com quatro casos e 49 asserções.

### Da tela inicial às vagas por toque

No Chromium em um iframe local do tamanho da tela, a partida começou em “Começar”, passou pela coleta de objetos no quarto e chegou ao currículo. Os testes tocaram os três tratamentos, digitaram “João” tecla a tecla, giraram o aparelho emulado com o editor aberto, confirmaram, tentaram outro nome e cancelaram. A partida preservou “João” e “Outro”. Três execuções confirmaram as candidaturas de Startup, Saúde e Corporativo pelo portal e devolveram o controle à história. A ponte de automação localizou os controles no canvas e leu o estado do jogo. Os comandos de edição e avanço vieram de toques no navegador.

No retrato de 390 × 844, também tocamos perto de duas extremidades opostas do botão “Outro”, alternando a seleção sem escrever no nome. A área útil continua limitada pela proporção horizontal do jogo. A imagem em paisagem mostra a escrita e os controles de conclusão na mesma tela. [Currículo em retrato](curriculo-retrato.png) · [Editor em paisagem](escrita-paisagem.png)

Três testes complementares abriram diretamente o contexto da atividade para verificar o que o formulário guardava. Foi possível digitar “A ação é válida”, associar esse trecho a uma evidência e reabrir o chamado no Farol com uma justificativa em duas linhas. O ponto de partida por atividade dispensa repetir várias semanas de campanha para chegar a cada editor.

Na versão com a nova agenda, o teste reservou o grupo pelo notebook, entrou pela cena da noite e abriu o menu com um toque. Ao voltar, tentou encerrar a noite, leu a consequência e escolheu ficar. Os 90 minutos e a reserva permaneceram. Consultar uma folha obtida na semana anterior e preparar hierarquia também conservou os 90 minutos e as oito unidades de energia. [Aviso de falta na sala do campus](campus-aviso-de-falta.png)

No Windows, o WebKit disponível para emulação de iPhone parou ao carregar até mesmo a versão publicada, com `ReferenceError: Can't find variable: AudioContext`. O perfil de iPhone no Chromium cobre dimensões, toque e rotação. A execução em Safari/iOS continua pendente. A rotação emulada e os resultados do SDK também não medem o conforto de leitura nem a precisão dos toques de uma pessoa.

### Como repetir o teste de navegador

Sirva a pasta extraída do ZIP HTML5 em HTTP local. O teste abre um iframe e perfis descartáveis para as três candidaturas. Ele usa Node.js, Playwright e Chromium. Quando a instalação está fora do caminho padrão, `RW_PLAYWRIGHT` aponta para o módulo e `RW_CHROMIUM` para o executável. O último argumento é opcional e recebe as capturas. [Teste de toque](../../../tools/verificar-toque-web.cjs)

```powershell
node tools/verificar-toque-web.cjs http://127.0.0.1:8000/index.html X:/dev-tmp/requirements-whisper/minha-verificacao/capturas
```

### O menu antigo de vagas

O SDK gerou uma partida sintética na revisão `983d1df`, recolhendo os objetos do quarto, usando o nome padrão, selecionando “Feminino” e salvando no menu antigo de vagas. O mesmo perfil descartável carregou o slot em `d080c6a`. A história retornou à apresentação das três oportunidades às 7h20 com nome, tratamento e inventário preservados. O portal abriu às 7h24 sem candidatura antecipada. O caso de compatibilidade passou com sete asserções.

A suíte de documentos por vezes voltava à fala do despertador após carregar. Seu cenário de teste entrava na janela diretamente, sem passar pela fala de origem. Em `7ac5559`, as consultas têm um ponto de retorno no roteiro do teste. Nas mesmas condições locais a suíte passou de 57/61 para 61/61 casos, com 132 asserções. A validação de localização também confere os três IDs históricos das falas substituídas no currículo e no epílogo.

O agente da regressão de rotina reproduziu cinco falhas ao testar grupo e deslocamento. Os testes saltavam as escolhas do grupo e as fachadas do Polo e da República. Em `0ba8668`, percorrem esses controles e cobram os mesmos valores esperados de tempo, energia e afinidade. Os 20 casos passaram, com 100 asserções.

### Candidato local

O ZIP HTML5 foi gerado a partir de `f176523c732d47670e7e6cf86f579ddb1247a4d9` e preservado em `X:/Releases/Requirements-Whisper/candidatos/f176523c/TheRequirementsWhisperer-1.8.0-trilhas-web.zip`. O pacote tem 394.907.049 bytes, dos quais 94.606.408 bytes correspondem ao tamanho do arquivo inicial `game.zip` após extrair a distribuição. O SHA-256 da cópia preservada é `19833cc040481b8a26f7002b0d57740d25cf7ea7ff2f64bb9500363856fe841b`. A página pública do itch.io continua na versão anterior.

### Verificação da revisão distribuída

Os testes abaixo usaram cópias isoladas da revisão do ZIP. O lint passou tanto no projeto com testes quanto no que entrou na distribuição. O SDK executou 296 casos selecionados, com 1.272 asserções aprovadas. Os seis percursos de campanha chegaram ao epílogo nas três rotas, usando o tempo livre e pulando-o. Os outros dois casos de ponta a ponta verificaram a noite virada na Saúde e o retorno do chat à cozinha.

| Suítes do SDK 8.5.3 | Casos aprovados | Asserções aprovadas |
|---|---:|---:|
| Campanhas e retorno do chat (`ponta_a_ponta`) | 8 | 58 |
| Agenda, universidade, intermissões e oficina do Trocado | 122 | 593 |
| Direção de cena, cronologia, narração, teclado, saídas com áudio e interface de retomada | 61 | 199 |
| Rotina, documentos, chat contextual e roteiro do chat | 100 | 366 |
| Quatro saves históricos assinados e um quinto criado no menu de vagas de `983d1df` | 5 | 56 |

No Python, os 600 testes passaram com as ilustrações finais obrigatórias (`RW_CGS_FINAL=1`) e FFmpeg 6.0 disponível para o teste do codificador. No Chromium, a mesma exportação passou pelas três candidaturas com toque e rotação, e pelos editores e pela agenda. O perfil Pixel 7 foi usado para Startup e Corporativo e o perfil iPhone 13 para Saúde. As dimensões de teste foram 390 × 844 e 844 × 390 nas três sessões.

### Resíduos identificados

A revisão automática bloqueou a remoção de três pastas temporárias desta execução com a mensagem `blocked by policy`. O coordenador conferiu o conteúdo em 19/11/2026. A primeira contém a cópia isolada e os dados sintéticos de um teste encerrado. A segunda contém as 11 capturas reproduzíveis do agente de digitação. A captura do apelido usada neste relatório está no repositório. A terceira pasta pertence ao agente da regressão de rotina e contém a cópia de teste, perfis e logs. Os processos que os usavam terminaram.

- `X:\dev-tmp\requirements-whisper\evolucao-1911-qa-ma7xf7w_` — 1.618.547.318 bytes.
- `X:\dev-tmp\Requirements-Whisper\pacote-a` — 3.865.852 bytes.
- `X:\dev-tmp\Requirements-Whisper\task-13bcda835a17` — 1.630.484.297 bytes.

O diretório `X:/dev-tmp/Requirements-Whisper/partidas-piloto` ficou vazio. A revisão automática também bloqueou sua remoção. Esses quatro caminhos ficam registrados para Felipe e o coordenador local. O worktree temporário da frente de toque foi removido. Os cinco worktrees preexistentes de outras frentes foram preservados com suas branches. O candidato HTML5 e o kit Windows com os três saves são entregas para Felipe. Os SHA-256 foram conferidos após a cópia. Os testes usaram o SDK local, sem criar recursos Docker. A listagem final de containers e imagens encontrou o serviço Docker Desktop indisponível. Espaço livre ao encerrar, em GiB: C 87,4 · D 603,1 · E 241,3 · X 350,2.
