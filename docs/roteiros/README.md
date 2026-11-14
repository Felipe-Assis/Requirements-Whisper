# Roteiros do jogo

Este conjunto descreve a história e seus recursos na implementação atual. As fichas são guias de leitura e de expansão: resumem acontecimentos e mostram onde cada escolha, estado, imagem e chamada de som entra no roteiro. Contêm spoilers de campanha, histórias opcionais e desfechos.

| Ficha | O que permite consultar |
|---|---|
| [Abertura e epílogo](abertura-e-epilogo.md) | Identidade do protagonista, mochila, escolha da vaga, conexão das rotas e encerramento. |
| [Saúde — ByeByeFumo](saude.md) | Fluxo clínico, oito semanas, todas as cenas e ramo de revisão após descanso. |
| [Startup — GranaGo](startup.md) | Gasto duplicado, exclusão, sincronização, lojas, pico do semestre e demo day. |
| [Corporativo — Compasso](corporativo.md) | Legado SGC, chamados, permissões, histórico e implantação. |
| [Joice](joice.md) | Encontros das oito semanas, memória compartilhada, roupas, convite e prévia de projeto. |
| [Cidade, campus e apoio](atividades-comuns.md) | Entradas públicas, biblioteca, praia, laboratório, exploração, presença do elenco e encadeamento das campanhas. |
| [Convivência e celular](convivencia.md) | Reencontros públicos, interesses dos secundários, trocas de contato e conversas roteirizadas no telefone. |
| [Alcance e ramificações](alcance-e-ramificacoes.md) | Limites da agenda, prova de que as 15 conclusões não cabem numa campanha e regras de acesso às localidades. |
| [15 favores da cidade](favores/README.md) | Uma ficha por história, com agenda, escolhas, conclusão, objetos e retornos. |

## Como usar as fichas

Para atualizar os índices de fontes sem substituir a prosa editorial, execute `python tools/build_story_docs.py`. O comando com `--check` acusa índices desatualizados e arquivos narrativos novos que ainda não têm ficha com marcador de fonte. Depois confira `python tools/check_game_guide.py` para os links locais. A atualização automática não interpreta a intenção dramática de uma nova escolha.

Cada campanha apresenta a sequência obrigatória e as intermissões opcionais. Cada favor apresenta seu calendário, custos de atividade, pessoas, salas, conclusão e objetos possíveis. Os blocos expansíveis mostram menus, folhas interativas, condições e recursos literais, com label e linha da fonte. Eles incluem recusas, interrupções, escolhas inadequadas e revisões, não só o percurso favorável.

Uma lista de comandos demonstra a referência na fonte. Recursos resolvidos por helpers dependem de hora, roupa, estado e contexto: os links apontam para o seletor correspondente. A direção sonora também cruza lugar, rota, cena e atividade. Não é correto contar cada `play music` como uma faixa efetiva distinta, nem tratar todas as imagens alternativas como presentes ao mesmo tempo.

## Comparação de densidade

Compare primeiro histórias com a mesma função: abertura com abertura, oficina com oficina, retorno com retorno. Use quantidade de cenas, menus, alternativas, condições, tempo ficcional, itens, CGs e variações de som como indicadores. Leitura, repetição de feedback e tempo gasto em uma interface mudam a duração real. Mais comandos de recurso ou texto não provam mais qualidade.

A Saúde tem uma equipe maior e um ramo de finalização no dia seguinte; Startup e Corporativo concentram funções em quatro colegas. As semanas iniciais têm mais cenas de descoberta e especificação; semanas finais concentram decisões técnicas e a avaliação dentro de arquivos maiores. Essa assimetria precisa ser vista por trecho e atividade, não só pela contagem de arquivos. Os favores competem por janelas da semana 3 em diante: não há promessa de ver tudo numa única partida.

## Contrato para expandir ou criar uma variação

1. Defina necessidade, pessoas e conflito próprio da história.
2. Reserve entrada e retorno num calendário alcançável, considerando viagem e atividade.
3. Distingua convite, aceite, presença, tentativa, revisão, conclusão e consulta.
4. Registre qual escolha ocorreu; use-a nos retornos sem inventar fatos.
5. Liste fundo, luz, pessoa/roupa/gesto, objeto/posse, CG e direção sonora por situação.
6. Mantenha resultado técnico separado de amizade, distintivos e relato.
7. Preserve nomes de labels e defaults já salvos; acrescente dados e cenas sem renomear o estado existente.
8. Verifique caminhos favoráveis, falhas, recusa, adiamento, interrupção, prazo, save/load e rollback.

[Atlas visual](../catalogo/integral.html) · [Índice da documentação](../README.md)

## Manutenção dos índices

Após mudar um roteiro, execute `python tools/build_story_docs.py` na raiz. O comando atualiza apenas os blocos entre `<!-- story-docs:begin caminho/da/fonte.rpy -->` e `<!-- story-docs:end -->`; resumos, calendários e quadros editoriais continuam sob revisão humana. `python tools/build_story_docs.py --check` confere se os blocos estão atualizados sem escrever arquivos.

Para acrescentar uma cena, inclua seu resumo e um par de marcadores com o caminho real da fonte. Confira o resultado e revise também seus gates, interfaces e recursos dinâmicos: a extração estática não executa o jogo nem resolve todas as tabelas construídas em runtime. Os blocos de cada arquivo incluem opções de menu, opções literais das folhas, condições, composição visual e chamadas de outras cenas ou telas.
