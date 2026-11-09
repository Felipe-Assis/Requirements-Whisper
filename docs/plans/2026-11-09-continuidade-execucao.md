# Execução — continuidade visual

Plano: `docs/superpowers/plans/2026-11-09-continuidade-visual.md`.
Base: `76dda90`; destino exclusivo: `C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper`, main.
Workspace isolado: `X:/dev-tmp/requirements-whisper/continuidade-visual`.
TodoWrite indisponível; acompanhamento equivalente abaixo. As etapas desta rodada foram encerradas; limitações externas e bloqueios de limpeza estão documentados.

- [x] completed — Onda A: recuperação técnica do inglês e seis NPCs com cenas reais; revisão editorial inglesa continua parcial.
- [x] completed — Ondas B/C: atuação integrada e composições conferidas; interiores e figurinos verificados no motor.
- [x] completed — Onda D: publicação de revisão e resultados separados; 11 casos SDK e 28 asserções aprovados.
- [x] completed — Onda E: calendário e contexto factual; agenda 8 casos/20 asserções e chat 7 casos/37 asserções aprovados.
- [x] completed — Onda F: noites e protocolo implementados; percursos automatizados verificados. Serviço remoto e sessões humanas continuam sem validação externa.
- [x] completed — Revisão independente, testes, atlas e integração na main; worktree próprio removido e bloqueios automáticos de limpeza registrados.
- [x] completed — Ampliação: Joice nas três rotas, cinco figurinos, residência, aulas aplicadas e ícone integrados; atlas atualizado em cada ciclo.
- [x] completed — Interface mostrada à Joice com cópia por revisão: 12 casos/36 asserções e três composições revisadas.
- [x] completed — Bia e Lorena harmonizadas preservando identidades e roupas: 14 casos/32 asserções e sete composições revisadas.
- [x] completed — Corrigir as duas fixtures da suíte global: Universidade 6/21 e Trocado 9/49; saves antigos 4/46 e contatos 9/48 aprovados. Regressão global ciclo15: 318 casos e 1.364 asserções aprovados.
- [x] completed — Anexo na abertura, amostras separadas e casa conferidos; 38 capturas publicadas e seis refinamentos revisados independentemente.
- [x] completed — Resolver o prefixo oficial images/ no atlas, com precedência testada: zero aliases sem resolução.
- [x] completed — Primeiro pacote na base canônica: lint limpo, 12/12 IDs de fala preservados e abertura manual conferida até o campo de nome.
- [x] completed — Corrigir notebook e Agenda antes da vaga: 9 casos/44 asserções específicos e global canônica em 1709f7c com 323 casos/1.393 asserções aprovados.
- [x] completed — Três percursos pós-ajuste aprovados (36 asserções), runtime a52dd6d integrado e pacote reconstruído com lint limpo; 899 arquivos coincidem com o canônico e dois metadados oficiais do SDK foram conferidos.
- [x] completed — Gerador estável entre processos e quebras de linha; 23 testes de catálogo aprovados, fotografia final conferida e aberta no Firefox visível.

Nova janela solicitada: 20h38–23h38 UTC. Plano adicional em `docs/superpowers/plans/2026-11-09-joice-campus.md`.

## Fechamento

Runtime final `a52dd6d` na main canônica. Global anterior no canônico: 323 casos/1.393 asserções; após o último ajuste de relógio, três rotas completas/36 asserções. Os 202 testes Python passaram antes dos dois ajustes finais do gerador; depois deles, os 23 testes específicos de catálogo passaram. O inventário atual passou em conferências consecutivas e o contrato em 508 verificações sem desvios.

O pacote Windows final tem SHA-256 `4cc083b6d8d0e63e9bee9669022e5ba226329c250779187aac667c60e2d0faf0`: 899 arquivos coincidem com o canônico e dois metadados oficiais do SDK foram conferidos. O atlas offline foi validado em Firefox e Chromium e aberto no Firefox do autor, onde a página e a seção de Joice foram observadas. As 63 alterações anteriores permaneceram intactas. O worktree principal foi removido depois do merge; os temporários cuja remoção foi bloqueada constam em `docs/validacao/limpeza-continuidade.md`.

Os limites da entrega, incluindo chat remoto, inglês integral e playtests humanos ainda não concluídos, permanecem explícitos em `docs/validacao/limites-entrega-campus.md`.

## Iteração de 22h55 UTC

O primeiro lote foi integrado na main canônica em `8625fd8`, preservando as 63 alterações anteriores do autor. A suíte global passou em 318 casos/1.364 asserções; a execução Python passou em 191 testes. O atlas passou em 508 verificações de preservação, sem erros ou desvio, e recebeu conferência offline em Firefox e Chromium.

O pacote foi construído na pasta canônica, conservando os compilados existentes. Os 12 identificadores de fala amostrados permaneceram iguais. A abertura manual confirmou o quarto, a coleta de notebook/celular e a mochila com os novos objetos. Ela revelou um título de projeto prematuro antes da vaga; o ajuste está sendo revisado e já passou em 9 casos/38 asserções no motor. A automação externa não conseguiu confirmar Enter no campo de nome; isso não foi contado como aprovação manual. Os testes `interface` cobrem o input real no motor.

## Iteração de 23h15 UTC

A execução global feita diretamente na pasta principal em `1709f7c` passou em 323 casos, 1.393 asserções e 572 hooks, em 919,279 segundos. O tempo é do runner, não duração de uma partida humana. O manifesto tem 42 capturas, incluindo os quatro estados do notebook conferidos no ciclo17.

A última leitura dos retornos confirmou que o quarto às 15h52 já estava protegido, mas encontrou outras cinco cenas com fundo/relógio incoerentes. O patch mantém falas, escolhas e recompensas; ajusta o relógio antes de transições já noturnas e usa o fundo do horário nos retornos sem noite explicitada. Seis testes diretos passaram; a revisão independente também conferiu o contrato, sem desvio. Os três percursos completos estão sendo repetidos após esse patch. O resultado global anterior não é atribuído automaticamente a ele.

## Iteração de 21h10 UTC

Joice recebeu cinco figurinos e 18 imagens; residência em quatro iluminações, ícone do mapa, caderno ilustrado e ícone do jogo gerados. O atlas foi regenerado durante o lote e recebe agora a apresentação da rotina comum às três rotas. Fotos pessoais não entram no projeto.

As três aulas passaram em seis casos SDK e 21 asserções. Atuação dos 23 personagens anteriores passou nos 46 encontros com escolhas e save/load (184 asserções). Foram produzidas 108 capturas de expressões para revisão visual. A comparação automática com capturas antigas de resolução diferente falhou por tamanho; as novas capturas são produzidas em pasta própria e serão inspecionadas, sem substituir uma referência automaticamente.

Revisão independente corrigiu três inconsistências na apresentação e memória de Joice. Os testes de interiores ainda apontam duas falhas de retomada e a suíte de Joice expôs uma fixture sem checkpoint narrativo; correções precisam da rodada seguinte antes de serem consideradas validadas.

## Iteração de 21h25 UTC

O atlas agora contém 443 mídias, 30 pessoas e 13 lugares. Joice tem ficha com 18 imagens, cinco figurinos e rotina de oito semanas nas três rotas. A casa tem quatro fundos e objetos de inspeção. O HTML foi conferido em desktop e celular; continua marcado como validação em curso.

Joice passou em 11 casos SDK e 38 asserções. Um percurso adicional passou pelas oito semanas nas três rotas, aceitando ou recusando visitas à casa: seis casos e 63 asserções, incluindo memória e save/load. A revisão independente encontrou e corrigiu três problemas de continuidade. As 62 composições de elenco inspecionadas não apresentaram defeitos materiais de recorte ou identidade.

O contrato histórico foi atualizado somente para os oito arquivos revisados, conferindo os hashes do relatório independente e conservando o histórico anterior. Resultado: 487 verificações, nenhum erro ou desvio. Isso não substitui o motor. A suíte ampla ainda expôs testes de navegação que precisavam interagir com a nova aula e o painel final; a rodada seguinte verifica essas atualizações e a conversa de água na casa.

## Iteração de 21h50 UTC

A prévia compartilhada passou em 12 casos SDK e 36 asserções, incluindo as três rotas, teclado, cancelamento e save/load. O jogador escolhe mostrar a versão disponível; a memória guarda uma cópia separada da bancada. A apresentação está sendo refinada como ficha, portal ou aplicativo, e precisa de novas capturas antes de fechar a revisão visual.

Interiores passaram em 13 casos e 68 asserções após os ajustes de retomada. O novo layout reduz o painel quando nenhum objeto está selecionado. A tradução recuperada tem 554 blocos ativos conferidos contra os IDs e textos reais do motor, e 174 arquivados com origem preservada. A cobertura em inglês continua parcial.

Foram geradas sete imagens de Bia e oito de Lorena para aproximar o acabamento do elenco novo, conservando rosto, acessórios e os dois figurinos de cada uma. A integração dos aliases e a comparação em cena ainda estão em curso.

## Conferência antes da execução

### Iteração de 22h10 UTC

O atlas recebeu 28 novas capturas conferidas no motor, incluindo as três prévias, aulas, mapas de manhã/tarde/noite e encontros dos seis NPCs. A regressão ampla terminou com 311 casos aprovados e dois reprovados. As três rotas completas chegaram ao final; as falhas estão sendo investigadas nas fixtures de layout Trocado e critério da universidade, antes das etapas de save/load. A rodada ainda não está aprovada.

Foram preparadas quatro partidas salvas pela base anterior para testar a atualização real. Uma verificação separada abre todos os contatos das três rotas em fonte normal e maior. O próximo refinamento visual substitui um recorte de tecido por objeto próprio e mostra o caderno anexado à primeira mensagem de Joice.

### Iteração de 22h35 UTC

O atlas reúne 38 capturas conferidas. A aula de capacidade agora mostra cartões e uma linha de 90 minutos, incluindo o excedente de 105 minutos. Joice apresenta o caderno junto da primeira mensagem, e as referências de tecido são um objeto separado na mesa. A abertura passou em 5 casos/9 asserções; as seis composições finais foram revisadas sem problema P2 observado.

A lista de contatos tinha recorte externo e ignorava fonte maior. A correção usa grade alinhada, rolagem e fechamento fixo; 9 casos/48 asserções incluem abrir Joice no fim da grade. Saves gerados em 76dda90 passaram nos quatro pontos escolhidos. Uma retomada repetiu duas falas devido aos IDs compilados: o build final será feito no canônico preservando seus compilados, sem copiar os do worktree por cima. Doze falas têm IDs anteriores registrados para comparação.

A verificação Python ampla passou em 189 testes. A segunda suíte global ainda está rodando. Foi identificado um limite do atlas: 25 declarações antigas usam o prefixo images/ aceito pelo carregador do Ren’Py; o gerador precisa representar essa resolução oficial, sem tratar nomes parecidos como equivalentes.

| Tarefas | Dependência / decisão |
| --- | --- |
| 1 | Inglês local ignorado precisa de cópia recuperável antes de qualquer alteração; não remover material original. |
| 2–3 | Compartilham characters/figurinos: um único responsável; arte precisa de referência e cena alcançável. |
| 2–6–7 | Compartilham encontros e agendas: implementar elenco primeiro, agenda depois, sem concorrência nesses arquivos. |
| 4–5 | Publicação guarda revisão e evidências; avaliação consome snapshot, nunca o ensaio mutável. |
| 4–6–8 | Notebook/correspondência têm um integrador por vez; helpers separados. |
| 6–7 | Planejamento não altera relógio; noites dependem de histórico por bloco e migração explícita. |
| 8 | POST atual preservado até contrato externo comprovado. Mocks não validam servidor. |
| 9 | Sem participantes não há duração humana medida; entregar protocolo e deixar validação pendente. |
| 10 | Atlas precisa distinguir planejado, implementado e validado; testes não substituem revisão visual. |

Decisão: usar worktree no X: e ledger versionado, conforme instruções de disco do usuário, em vez de artefatos descartáveis no C:. Nenhuma cópia antiga será usada como destino.
Decisão: executar em paralelo somente arquivos independentes; coordenador controla SDK e integração Git.
