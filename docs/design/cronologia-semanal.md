# Cronologia das noites e compatibilidade

O calendário usa o relógio existente. Não atribui presença a uma reserva. A
passagem de dia é mostrada antes de acertar o relógio da próxima noite.

A história se passa em janeiro e fevereiro, e no Rio escurece perto das 19h. Até as
17h30 vale a luz do dia; daí até as 18h45, a tarde dourada; das 18h45 às 19h05, o
anoitecer; depois, a noite. Se a cena e o fundo discordam, muda a hora da cena, e não
a arte. Fora das cenas, `time_period()` passa a noite às 19h e `sol_baixo()` cobre a
tarde dourada. As noites no campus começam às 19h10 (`AGENDA_INICIO`).

| Rota / semana | Antes da terça (19h10) | Entre terça e quinta | Depois da quinta (20h40) |
| --- | --- | --- | --- |
| Saúde 2 | Sem noites novas | `scene_5`–`scene_9` são o mesmo dia da entrevista; a volta para casa o confirma | Planejamento apenas; preservar o fluxo |
| Saúde 3 | Passagem da semana 2; terça ainda sem cena de expediente | Casos de uso e almoço (`scene_10`–`scene_11`), depois especificação na quinta (`scene_12`, véspera da sexta já indicada no roteiro) | Sexta, tempo livre e casa (`scene_13`) |
| Saúde 4 | Discussão de arquitetura (`scene_14`), preservada integralmente | Terça é o dia seguinte à discussão; quinta sem outro evento | Sexta, tempo livre, festa (`scene_15`) |
| Startup 2 | Classificação na terça (`st_06`, fim 16h) | Social na quinta (`st_07`, 17h30–19h15) | Noite da quinta começa **19h45**, até 21h15; sexta livre/casa |
| Startup 3 | Almoço de terça (`st_10`, fim 13h30) | Inspeção na quarta (`st_11`, fim 19h30) | Quinta 19h10–20h40; sexta livre/casa |
| Startup 4 | Arquitetura segunda (`st_13`, fim 17h50) | Terça/quinta sem evento fixo | Sexta livre e festa |
| Corporativo 2 | Preparação segunda (`co_04`) | Entrevista quarta (`co_05`) e avaliação quinta (`co_06`, fim 19h10) | Quinta 19h40–21h10; sexta café/livre/casa |
| Corporativo 3 | Almoço terça (`co_10`, fim 13h30) | Inspeção quinta (`co_11`, fim 19h25) | Quinta 19h55–21h25; sexta livre/casa |
| Corporativo 4 | Arquitetura terça (`co_13`, fim 17h45) | Quinta sem evento fixo | Sexta livre/festa/casa |

As semanas 1 e 5–8 mantêm o fluxo anterior: onboarding, resumos de vários dias,
codificação com possível madrugada, testes/CAB e implantação já incluem noites
ou saltos de dia dentro de uma única cena. O calendário identifica o planejamento
nessas semanas e não promete duas noites executáveis. Não se dividem essas cenas
em novos eventos para forçar o calendário.

Na Saúde 4, a arquitetura termina às 19h10: a terça jogável é explicitamente o
dia seguinte, nunca a mesma noite às 19h10. A Saúde não tinha dias fixados para
esses trechos; as cartelas novas estabelecem apenas os intervalos livres acima.

## Estado e migração

`im_blocos[rota][semana][bloco]` conserva `terca`, `quinta`, `principal` e
`legado`. `im_feitas[rota][semana]` continua sendo o agregado público. Resultados
são escritos no bloco e agregados por uma única função; os tetos +1/pessoa e
+2/semana consultam esse agregado. Recuperação de fim de semana só ocorre no
bloco principal; reabrir bloco concluído não recupera nem cobra outra vez.

`im_noites_inicio[rota]` só é gravado na passagem de semana, antes do autosave.
Uma partida antiga sem esse marcador continua a semana atual. Só a próxima
semana completa pode receber noites. Saves da semana 8 não recebem noites.
Registros anteriores viram cópias do bloco `legado`, sem aplicar efeito algum.
Uma partida salva dentro da intermissão antiga continua escrevendo no mesmo
bloco legado até encerrá-lo.

Cada noite tem 90 minutos, incluindo as ações no campus (curso 60, grupo 45).
O jogador começa no campus, portanto o transporte de chegada é uma passagem
narrativa, sem custo oculto. Só o campus abre nesse bloco: NPCs da agenda do
expediente não aparecem numa noite por inferência. Não há recuperação adicional
de fim de semana por noite. Descanso no campus custa 60 min e recupera 2 energia;
encerrar a noite não cria bônus de saída antecipada. Aula/grupo só aparecem em
seu dia e com reserva correspondente; não participar permanece permitido.

Agenda confirmada é cópia simples, não referência às reservas. Solicitar estudo
na quinta pede autorização ao mentor; recusar conserva reservas, acordo e todos
os registros anteriores. Reserva alterada exige nova confirmação e noite
concluída não admite edição. Uma falta fica escrita no calendário e pode ser
retomada no próximo encontro, sem bloquear a história.
