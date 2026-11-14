# Energia nos percursos observados

Os percursos automatizados abaixo chegaram ao epílogo. Eles demonstram o comportamento da energia em escolhas concretas de favores e visitas; não representam política de gasto máximo, busca exaustiva de estados nem partida humana.

Os dados compactos estão em [energia-resumo.json](revisao-integral-2026-11-14/energia-resumo.json), com hashes SHA-256 dos JSONs originais, política, valores, entradas de blocos, descontos e agregados de eventos. A cobertura geral fica em [alcance.json](revisao-integral-2026-11-14/alcance.json) e no [relatório da revisão](revisao-integral-2026-11-14.md). O [guia de energia](../guia/energia.md) explica as regras e separa o teto calculado de uma política alcançada no motor.

## Amostra e interpretação dos campos

Foram lidos diretamente `saude-A.json`, `startup-B.json`, `corporativo-C.json`, `saude-D.json` e os três arquivos `*-visitas.json` na pasta de cobertura da execução `revisao-documental-20261114-01`. Arquivos da subpasta `historico/`, a execução intermediária `saude-jantar.json` e a prova matemática de orçamento não foram somados a esta amostra. Cada linha corresponde a uma execução distinta, sem contar reexecuções como novas partidas.

`relatorio.energia` é o `energia_fim` guardado por semana, conforme [_dados_tempo_livre](../../game/tests/autopiloto.rpy). Ele não é o mínimo da semana nem necessariamente a energia no fim de toda a campanha. `blocos` permite verificar entradas, saídas, minutos e descontos. `energia_eventos` só registra mudanças reais: se um bônus é solicitado quando a energia já está em 10, não aparece como ganho numérico.

Eventos com semana zero vêm de cenas fora de uma intermissão. O campo `bloco` pode conservar a etiqueta anterior; não se deve transformar, por exemplo, um gasto da especificação em uma atividade noturna só porque a última etiqueta era `terca`.

## Percursos com eventos e blocos

| Percurso | Política observada | Ações registradas | Blocos medidos | Energia nas entradas | Mínimo–máximo nos eventos | Último valor de evento |
|---|---|---:|---:|---|---|---:|
| Saúde A | Mostra, prova e jantar | 11 | 12: oito principais e quatro noites | 8–10 | 8–10 | 10 |
| Startup B | Portfólio, catálogo, academia, varal e feira | 14 | 14: oito principais e seis noites | 8–10 | 6–10 | 10 |
| Corporativo C | Voluntariado, animais e cineclube; inclui decisões de hora extra e madrugada | 10 | 14: oito principais e seis noites | 8–10 | 7–10 | 7 |
| Saúde D | Encontros de Joice, jardim, concurso e Campus pelo avesso | 19 | 12: oito principais e quatro noites | 8–10 | 7–10 | 10 |

Em todas as 52 entradas medidas, a energia ficou acima de 3. Não houve entrada em Cansaço (2–3) ou Exaustão (0–1), nem desconto de tempo por essas faixas. O Corporativo C teve outro desconto real: **30 minutos de hora extra na semana 5**, reduzindo o bloco principal de 180 para 150 minutos, com energia de entrada 8. Isso demonstra custo de tempo por prolongar o trabalho, sem demonstrar penalidade por energia baixa.

Nenhuma dessas quatro políticas registrou a ação padrão `descansar`. As noites adicionais também não registraram aula ou grupo nessa amostra. Portanto, os resultados não medem uma política de estudo noturno nem a necessidade de sacrificar conteúdo para recuperar energia.

## Gastos, recuperação e deslocamentos

| Percurso | Perdas reais acumuladas | Ganhos reais acumulados | Orçamento consumido | Parte de trajetos |
|---|---:|---:|---:|---:|
| Saúde A | 7 | 9 | 650 min | 300 min |
| Startup B | 8 | 10 | 670 min | 250 min |
| Corporativo C | 10 | 9 | 450 min | 110 min |
| Saúde D | 7 | 9 | 970 min | 445 min |

Ganhos e perdas são somas das variações efetivas dos eventos, não dos parâmetros pedidos pelo código. A identidade `8 + ganhos − perdas = último valor observado` confere nas quatro execuções. Orçamento consumido inclui os trajetos; não se deve somá-los novamente. Os valores são minutos ficcionais, não duração real de leitura.

Na Startup B, três preparações na semana 3 reduzem energia de 9 para 6; o encerramento leva a 9. Na semana 5, quatro ações de favor reduzem 10 para 6; o encerramento volta a 9. O bloco seguinte ainda começa acima da faixa de Cansaço. O percurso registrou três saídas antecipadas, mas só duas aumentaram o valor: a outra ocorreu no teto 10.

Na Saúde A, há uma saída antecipada marcada na semana 5, sem evento de ganho: a energia já estava em 10. Sem distinguir a marca da variação numérica, seria incorreto afirmar que o relatório deixou de aplicar a regra de +1.

O Corporativo C terminou o bloco principal da semana 8 com energia 10 e só depois registrou 10→7 pela janela de madrugada. Assim, o resumo semanal mostra oito valores 10, embora o último evento da campanha mostre 7. A mesma distinção explica por que os resumos semanais não bastam para medir os mínimos das demais execuções.

## Tours de cenários

| Tour | POIs distintos anotados | Ações padrão registradas | Energia de fim por semana | Eventos e entradas |
|---|---:|---:|---|---|
| Saúde | 33 | 0 | 10 nas oito semanas | Não exportados |
| Startup | 33 | 0 | 10 nas oito semanas | Não exportados |
| Corporativo | 34 | 0 | 10 nas oito semanas | Não exportados |

Esses tours conferem visita, aparência e navegação; não são políticas de consumo de energia. Sem eventos e blocos exportados, mínimo, máximo durante o percurso e descontos de entrada ficam **não medidos**, e não zero. A ausência de ações padrão não significa que o tour não navegou: os POIs e as chegadas foram anotados por outra camada do teste.

## Conclusão permitida pela amostra

As quatro campanhas com favores mantiveram energia suficiente sem recorrer à ação padrão de descanso. Em duas semanas da Startup, a recuperação de encerramento absorveu gastos de vários favores; em todas as entradas observadas, o desconto por cansaço ficou inativo. Esse resultado sustenta a percepção de pressão pequena nessas políticas concretas.

A amostra não demonstra que energia seja inalcançável ou irrelevante em todas as combinações. Permanecem sem medição de política: procurar o maior gasto elegível por bloco, acumular estudo nas noites, adiar recuperação e escolher os ramos mais custosos em sequência. O piso de 60 minutos, as faixas 2–3/0–1 e o efeito sobre falas precisam ser tratados como regras existentes, não como consequências demonstradas por estes percursos.

Nenhum parâmetro ou regra de energia foi alterado. Um rebalanceamento futuro pode usar estas execuções como referência e comparar novas políticas com os mesmos campos, preservando a separação entre orçamento, trajetória observada, bônus saturado e resultado técnico do projeto.
