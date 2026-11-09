# Continuidade do celular — 9 de novembro de 2026

O chat agora guarda a conversa de cada contato em `chat_historicos`. Abrir outra pessoa seleciona outra lista; voltar à primeira pessoa conserva as mensagens anteriores. `chat_history` continua sendo a lista da conversa visível, para manter as telas e o autopiloto existentes. Saves antigos migram a lista que ainda tinham para o contato selecionado. O bônus de amizade continua com a mesma regra de uma vez por contato desde o último `set_available`.

As respostas locais agora usam a rota, o marco explícito do registro e uma lista de participantes que conhecem o fato. A descoberta do jogador não libera o conteúdo para todos os contatos. Elas retomam um resumo permitido da conversa, sem copiar soluções do notebook. Perguntas sobre faculdade ou descanso recebem orientação geral, sem presumir que o NPC conhece a energia do jogador. Só a mentoria vê o acordo de agenda já confirmado; uma reserva posterior não vira acordo conhecido. O cabeçalho usa a mesma fonte. O [contrato factual](../design/contrato-chat-contextual.md) registra os 24 marcos, participantes, formato, testes novos e limites remotos.

## Rede e retornos tardios

O desktop conserva o endpoint, timeout de 60 segundos e os três campos do POST: `user_id`, `assistant_id` e `message`. O identificador do jogador continua sendo o valor gerado pelo jogo. Perfil, histórico, idade, nome do jogador, registros e contexto narrativo não são acrescentados ao payload. O texto que a pessoa escreve segue o contrato existente; não foi introduzido um filtro heurístico de conteúdo.

O destinatário e o payload são capturados antes de iniciar a thread. A thread publica numa fila transitória e não altera o save ou a interface. O timer da tela aceita o resultado somente se o token da requisição e o contato ainda forem os mesmos. Fechar, mudar de contato ou carregar um save invalida a pendência. Isso também impede uma resposta antiga de entrar ao reabrir a mesma pessoa. Os prints com a resposta crua e detalhes da exceção foram removidos.

O navegador usa resposta local. No desktop, falha de rede, HTTP inválido, JSON inválido ou resposta vazia deixam o modo local explícito e usam uma resposta preparada com o contexto do envio. Uma requisição em curso não é restaurada nem reenviada automaticamente após load. Se foi fechada antes da resposta, a pergunta enviada permanece no histórico, mas a resposta tardia é descartada.

Durante a espera, “Usar resposta local” permite continuar sem aguardar o timeout. O botão cancela o token antes de mostrar o fallback capturado, mantém a pergunta e não a duplica. Um retorno posterior da rede é ignorado. Mensagens e respostas são apresentadas como texto literal: colchetes não fazem interpolação e chaves não abrem tags de formatação, mesmo quando o texto contém uma tag incompleta.

## Evidência e limites

A execução factual atual passou 49 testes Python de chat, mundo e agenda, sendo 21 de chat, conforme o contrato acima. Os resultados do SDK descritos abaixo pertencem à implementação anterior; os dois casos factuais novos ainda dependem da rodada integrada no motor.

`python -B -m unittest tools.test_chat_contextual tools.test_world_routine` passou 21 testes, doze deles de chat. Os casos de chat cobrem históricos separados, contexto e pergunta, navegador sem rede, payload capturado, retorno ao contato correto, erro sem resposta crua, aplicação somente pela thread principal, reabertura da mesma pessoa, load com pendência antiga, migração de save, rejeição de envio vazio ou duplicado, tags literais e escolha de resposta local antes de um callback tardio. O transporte HTTP foi substituído por mock; nenhuma mensagem foi enviada ao serviço real. `git diff --check` passou.

A suíte `game/tests/chat_contextual.rpy` passou no Ren'Py 8.5.3: cinco casos e 28 assertions, incluindo as duas variantes de texto no save/load com o celular aberto. Também passaram reabertura de contatos, separação do histórico, tags completas/incompletas e botão de fallback. Ela usa somente contatos locais; a pendência do teste do botão é simulada sem HTTP. O save/load passou com a fila transitória presente no init, sem tentar serializar a fila ou restaurar uma requisição antiga. Log: `X:/dev-tmp/Requirements-Whisper/evolucao-mundo/qa-root/chat_contextual.log`.

O sintetizador de teclas do SDK não tem keysym para `{`; esse caso preenche o `InputValue` real do campo e envia por Enter. O valor esperado do teste de load fica fora do save, para não desaparecer ao restaurar o início do `call screen`.

O modo local é roteirizado e usa palavras da pergunta e marcos da partida; ele não interpreta livremente qualquer assunto. O serviço remoto real, sua disponibilidade e a qualidade de suas respostas não foram verificados. O histórico completo é salvo na partida, sem serviço de sincronização ou política nova de exclusão. Nenhuma dependência, container ou temporário de teste foi criado.
