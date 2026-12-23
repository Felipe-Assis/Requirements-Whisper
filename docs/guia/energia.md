# Energia: papel e diagnóstico de relevância

A energia é um recurso de tempo e encenação, com pressão moderada. Ela não bloqueia decisões de aprendizagem, não altera o gabarito, não concede nota técnica e não provoca game over. Seu efeito mecânico principal aparece ao abrir um bloco principal com energia baixa; há também falas alternativas e recomendação de descanso. Isso explica por que uma campanha social ou com poucos gastos pode terminar sem sentir falta do recurso.

## Regras que produzem o resultado

| Regra | Valor e efeito |
|---|---|
| Inicial | 8, com teto 10 e piso 0 |
| Energia 4–10 | Sem desconto de tempo |
| Energia 2–3 | −30 minutos ao abrir o próximo bloco principal |
| Energia 0–1 | −60 minutos ao abrir o próximo bloco principal |
| Piso do bloco principal | Pelo menos 60 minutos após os descontos |
| Fim do bloco principal/legado | +3 uma vez, inclusive se o tempo livre foi pulado |
| Encerrar o tempo livre (ir para casa ou voltar ao trabalho) com pelo menos 60 minutos sobrando | +1 uma vez; não vale nas noites de terça/quinta |
| Descansar | 60 minutos, +2; também pode ocorrer no bloco noturno |
| Pausa na praia | 30 minutos, +1, conforme disponibilidade |
| Noites de terça/quinta | 90 minutos fixos; retornam antes do cálculo de desconto de cansaço/hora extra; não dão +3 ao encerrar |

[energia.rpy](../../game/logic/energia.rpy) define faixas; [intermissao.rpy](../../game/logic/intermissao.rpy) define descontos, encerramento e recompensas. `energia_diaria` e `nivel_estresse` são estado legado, sem o papel do recurso visível atual. Não some essas três variáveis como três barras ativas.

As matrizes reproduzíveis separam [ações](energia-acoes.csv), [24 janelas-base](energia-blocos.csv) e [chamadas de gasto/ganho](energia-eventos.csv). Uma linha de chamada não comprova que a condição foi alcançada. Em favores, o custo vem da etapa; o custo zero da ação genérica `favor` não torna a história gratuita.

## Pressão por orçamento: limites calculados

O bloco padrão começa com 120 minutos. Depois, a Saúde declara 210 por semana; Startup usa 210, com 180 nas semanas 6 e 7; Corporativo usa 180 após a primeira semana. Janelas do mesmo dia podem ser reduzidas pela hora de chegada e pelo desconto, respeitando mínimos. Viagens gastam minutos, mas não têm um gasto próprio de energia no cálculo de deslocamento.

Há ações de 30 minutos por −1, como consultar a biblioteca e algumas etapas de favor. Outras custam 45/−1, 60/−1, 90/−1 ou 90/−2. A exceção mais rápida é o passeio acompanhado de Pingo, 20/−1, uma etapa única que exige a história anterior. O teto abaixo **relaxa repetição das outras ações, agenda, portas, presença e trajetos**: permite oportunidades ilimitadas de 30/−1 e, opcionalmente, uma etapa de 20/−1. Para os orçamentos da tabela, múltiplos de 30, os dois cenários dão o mesmo teto inteiro. Não afirma que o jogador consiga realizá-lo.

| Minutos disponíveis | Teto relaxado de gasto | Energia 8 após esse gasto e +3 de encerramento | Sem outros eventos, entra em cansaço no próximo bloco? |
|---|---:|---:|---|
| 60 | 2 | 9 | Não |
| 90 | 3 | 8 | Não |
| 120 | 4 | 7 | Não |
| 180 | 6 | 5 | Não |
| 210 | 7 | 4 | Não |

O ganho é limitado a 10. Para um bloco noturno não se aplica a coluna do +3. Esse cálculo mostra que, mesmo nesse teto muito permissivo, partir de 8 e encerrar **um** bloco principal não basta sozinho para cair a 3. Não prova que uma sequência de várias semanas permaneça acima do limiar: gastos sucessivos, noites, horas extras e acontecimentos da história podem se acumular.

Uma política de convivência que escolhe conversas de custo zero e sai cedo tende a recuperar até quatro pontos no principal (+1 e +3). Uma política com uma mentoria de −1 e uma ajuda de −2 gasta três pontos e recebe três no encerramento, ficando neutra antes de outros eventos; em 210 minutos, as duas atividades usam 180, deixando só 30 para trajetos ou outra ação. O descanso de +2 custa 60 minutos e concorre com conteúdo; recuperar energia não repõe os minutos já gastos.

Nas noites, aula custa 60/−1 e grupo 45/−1; biblioteca, presença e reserva limitam a combinação possível. Um trajeto extra pode impedir uma segunda ação. As noites não recuperam +3, portanto representam uma pressão diferente da janela principal. A Saúde não insere noites adicionais da semana 2; Startup e Corporativo podem ter as semanas 2–4, conforme a partida e a reserva.

## Eventos da campanha

| Rota | Gastos explícitos no roteiro |
|---|---|
| Saúde | Especificação até a noite −1; virar a noite na implementação −3; dia de testes −1; deploy −2 |
| Startup | Inspeção até tarde −1; ficar sozinho após testes −2; pico sem o ajuste −1 |
| Corporativo | Inspeção até tarde −1; ensaio prolongado −2 ou revisão após expediente −1; janela de madrugada −3 |

Os valores são chamados em condições e pontos diferentes da cadeia; não podem ser somados como gasto obrigatório de toda partida. Consulte [energia-eventos.csv](energia-eventos.csv) para fonte e linha. Hora extra também pode retirar até 60 minutos do próximo principal; o desconto pode coexistir com energia baixa, mas o piso de 60 limita a perda efetiva. Uma noite de 90 continua com 90 mesmo com energia zero, porque seu ramo sai antes do cálculo.

## O que a análise sustenta

A recuperação de +3, o ganho de saída antecipada, conversas gratuitas, viagens que consomem tempo em vez de energia e o piso de tempo atenuam a pressão. O jogador pode vivenciar todas as consequências técnicas centrais sem entrar em cansaço. A impressão de irrelevância é coerente com essas regras em políticas leves; não é prova de que a variável esteja sem consumidores.

Para medir o máximo **alcançável**, execute políticas no motor sobre o mesmo ponto inicial: convívio, gasto máximo elegível, estudo noturno e adiamento de descanso. Registre ações, minutos de viagem, energia antes/depois, bônus realmente aplicados, janela resultante e falas condicionais. Um teste que chama `energia_gastar` diretamente comprova faixas e descontos, mas não a possibilidade de gastar tudo naturalmente. O teto relaxado acima e evidências de percursos reais devem permanecer identificados separadamente.

Nenhum parâmetro foi alterado por este diagnóstico. Um eventual rebalanceamento precisa decidir primeiro se energia deve ser apenas lembrete de rotina ou uma escolha de escassez. A documentação preserva o comportamento atual para permitir essa decisão com dados.

As [evidências de percursos observados](../validacao/energia-percursos.md) apresentam políticas concretas de favores e tours, com mínimos, entradas, custos e recuperações. Elas complementam os limites calculados deste guia; não representam busca de gasto máximo.
