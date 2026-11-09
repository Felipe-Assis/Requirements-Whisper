# Revisão da edição integrada 1.3

Base: `d76f97b`, cópia completa em `GitHub/Renpy Projects/Requirements-Whisper`. A matriz de decisões está em [integração adaptada](../recuperacao/integracao-adaptada.md). Esta revisão mantém abertura, três rotas, contatos, mochila, mapa, deslocamentos e finais. O doador não foi aplicado como substituição da campanha.

## Mudanças intencionais no contrato

- `items.rpy`: aliases dos objetos pessoais passam a usar artes detalhadas em caminhos novos. Nenhum PNG antigo foi apagado. Enquadramento próprio corrige o uso de transform de NPC sobre notebook.
- `intermissao.rpy`: integra aula/grupo no motor de custos e registro semanal existente; usa hora atual para interiores. Sem calendário independente nem cobrança por troca de sala no mesmo prédio.
- Reset do chat: o callback de carregamento continua registrado, delegando o cancelamento a `chat_fechar`, em `chat_contexto.rpy`. O contrato passa a verificar os dois pontos; histórico permanente e requisição transitória têm ciclos distintos. Não remover a sentinela de reset para fazer o teste passar.
- O contrato incorpora hashes das novas artes e declarações de integração. Os manifestos históricos permanecem byte-idênticos; revisões de fontes guardam hash original, hash revisado e justificativa.

## Revisão cruzada

Três agentes trabalharam em documentos, mundo/chat e figurinos. Houve revisão independente dos fluxos de circulação e do enquadramento de objetos. Foram encontrados e tratados: perda de rascunho ao carregar; disputa de atalhos entre painéis; visita que consumia o saldo e encerrava antes de mostrar o destino; janela de campus anterior ao início real; recorte opaco do caderno; nome/moldura, escolhas e artefatos sem reserva de espaço; histórico de chat zerado e retorno tardio de outro contato.

Resultados detalhados: [documentos](evolucao-documentos.md), [mundo e relógio](mundo-rotina-relogio.md), [chat](chat-contextual.md), [figurinos](../arte/evolucao-figurinos.md), [visual novel](revisao-visual-novel.md), [objetos e moldura](../arte/objetos-mapa-dialogo.md).

## Estado da verificação

As execuções abaixo usam Ren’Py 8.5.3, renderizador ANGLE2 e saves isolados no X:. As capturas finais aprovadas ficam em `docs/catalogo/capturas/evolucao13` e aparecem no atlas. Capturas são cenas reais de inspeção do motor; não provam todos os caminhos de uma partida.

| Verificação | Resultado |
| --- | --- |
| Documentos: atividades / documentos / mecânicas | 5 casos / 26 asserções; 4 / 21; 10 / 62, aprovados |
| Mundo e rotina | 20 casos / 89 asserções, aprovados |
| Chat contextual local | 5 casos / 28 asserções, aprovados |
| Intermissões | 28 casos / 162 asserções, aprovados |
| Figurinos | 24 casos / 25 asserções; quatro capturas de encontros, aprovados |
| Objetos, moldura e mapa | 12 casos / quatro asserções e capturas com fonte normal/maior, aprovados |
| Testes Python: mundo, chat, figurinos e catálogo | 37 testes aprovados, incluindo a fronteira de iluminação |
| Testes do verificador de preservação | 13 testes aprovados |
| Contrato estático de preservação | 446 verificações; zero falhas e zero alterações sem revisão |
| Reações visuais | Seis casos / 48 asserções; seis capturas / 12 asserções aprovadas após corrigir a escala |
| Percursos completos | Saúde, Startup e Corporativo chegaram ao epílogo; também passaram as três rotas sem tempo livre, virar a noite e retorno do chat à cena |
| Save original | Fixture da abertura `d6b9403` carregada e seguida até a chegada à Startup; caso opt-in aprovado |
| Ren’Py lint com compilação do conteúdo versionado | Exit 0, sem problemas relatados; 5.392 blocos de diálogo, 89.928 palavras, 276 menus e 79 telas |

A rodada global inicial executou 219 casos: 218 passaram e um falhou porque esperava `central_atendimento_tarde` às 6h. O seletor atual retorna `central_atendimento_manha`; ambos já usam o mesmo PNG e geometria. A fixture foi corrigida para conferir o alias de cada período e ampliada com 11h/12h. A suíte inteira de interiores foi repetida: **36 casos e 111 asserções passaram**. Não houve mudança no runtime para contornar a falha. Os 93 casos desativados/opt-in da rodada global não são contados como aprovados; figurinos e inspeções tiveram execuções explícitas próprias.

A primeira captura da camada VN revelou redução acumulada dos personagens. Os helpers agora trocam somente a expressão e preservam o posicionamento da cena. A repetição acrescentou asserções de altura e aprovou seis composições, com fonte normal e ampliada. Essa correção foi verificada separadamente após o percurso global.

O atlas foi conferido em navegador com largura de 390 e 1.480 px, sem transbordamento horizontal ou imagens carregadas quebradas. As capturas duráveis permitem comparar esta entrega com a base anterior.

## Conferência na pasta principal

O commit de implementação `acdb025` foi integrado por fast-forward na `main` local. O lançador confirmou a pasta canônica e o SDK 8.5.3. O contrato estático continuou passando. O teste do save original também foi repetido na pasta principal: um caso e oito asserções aprovados. O patch das alterações preexistentes do autor permaneceu byte-idêntico; nenhuma dessas alterações foi incluída no commit.

A cópia principal contém também `game/tl/english`, ignorado por `game/.gitignore:245`, com arquivos anteriores a esta integração (o arquivo apontado abaixo tem data de 06/06/2026). Esse material não aparece no checkout Git limpo. O lint na pasta principal termina com exit 0, mas relata traduções órfãs e dois atributos antigos ausentes em `game/tl/english/story/act5_implementacao/scene_18_2_codificacao_final.rpy`: `developer_coding enthusiastic`, linha 109, e `developer_test neutral`, linha 127. Portanto, **não se afirma lint sem avisos para a tradução inglesa local**. Os arquivos foram preservados; exigem revisão de localização própria antes de validar uma partida em inglês. A edição em português e o conteúdo versionado são o escopo dos percursos desta revisão.

O servidor temporário foi encerrado e o worktree limpo, já contido na main, foi removido com sua branch. A revisão automática de aprovação bloqueou a remoção dos temporários de QA em `X:/dev-tmp/Requirements-Whisper/evolucao-mundo` com o motivo `blocked by policy`. Esse diretório permanece para limpeza posterior pelo responsável; não foi usado outro meio para contornar a restrição. Não foi utilizado Docker. O doador e os originais do gerador de imagens foram preservados.

## Limites da entrega

- Vinte roupas novas possuem uma pose cada. Os sprites e as expressões originais continuam disponíveis; cada nova roupa está ligada a um encontro concreto. Os seis personagens que só têm voz/contato ainda não têm sprite.
- As três luzes do mapa seguem o relógio. Não foi criado um simulador de clima ou um calendário independente.
- O chat local foi testado, inclusive histórico por contato, save/load e resposta tardia. A disponibilidade e a qualidade do serviço remoto não foram testadas; o contrato externo permanece o anterior.
- A revisão de escrita continua sendo autoavaliação. Não há correção automática do significado do texto livre.
- A camada VN acrescenta três demonstrações pontuais e lembranças com registros reais. Não é uma reescrita integral de todos os diálogos.
- Os worktrees doadores mantêm ideias ainda não integradas; a matriz documenta escolhas e rejeições. Preservá-los evita perder mudanças que só existem ali.
