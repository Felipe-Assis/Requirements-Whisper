# game/story/rota_corporativo/co_ensaio.rpy:246
translate english co_ensaio_registro_5ff36c98:

    # "{i}Na primeira rodada, a validação rejeita 2,7%% das descrições antigas. O registro do ensaio detalha os motivos.{/i}" id co_ensaio_registro_5ff36c98
    "{i}On the first run, validation rejects 2.7%% of the old descriptions. The rehearsal log details the reasons.{/i}" id co_ensaio_registro_5ff36c98

# game/story/rota_corporativo/co_ensaio.rpy:247
translate english co_ensaio_registro_c0e13322:

    # "{i}O script é corrigido ali mesmo e roda de novo. Zero registro corrompido. A equipe transforma o resultado no critério de parada da janela: um único registro corrompido, e a carga volta.{/i}"
    "{i}The team fixes the script on the spot and runs it again. Zero corrupted records. That becomes the stop criterion for the change window. A single corrupted record means rolling back the load.{/i}"

# game/story/rota_corporativo/co_ensaio.rpy:252
translate english co_ensaio_registro_8f239d40:

    # "{i}Em casa, você recebe a mensagem de [NOME_CO_QUALIDADE]: \"Carga ok na segunda rodada. Testamos a reversão de dois jeitos. Restaurar a tabela apagou 14 linhas da rotina das 72 h, que grava na mesma tabela. Apagar pela marca da carga não apagou nenhuma. O roteiro da janela fica com a marca.\"{/i}"
    "{i}At home, you get a message from [NOME_CO_QUALIDADE]. ‘Load passed on the second run. We tested rollback two ways. Restoring the table erased 14 rows from the 72-hour routine, which writes to the same table. Deleting by load tag erased none of them. We’ll use the tag in the runbook.’{/i}"

# game/story/rota_corporativo/co_ensaio.rpy:262
translate english co_ensaio_registro_a9931b85:

    # "{i}Na mesa de [NOME_CO_LEGADO], o registro do ensaio chega em tempo real no notebook. Ao lado, os dois scripts de reversão que ele escreveu.{/i}"
    "{i}At [NOME_CO_LEGADO]’s desk, the rehearsal log updates in real time on the laptop. Beside it, the two rollback scripts he wrote.{/i}"

# game/story/rota_corporativo/co_ensaio.rpy:263
translate english co_ensaio_registro_b1556eb4:

    # co_legado "Eu escrevi os dois e só confio em um. Não vou dizer qual, olha o registro e me fala."
    co_legado "I wrote both and I only trust one. I won't say which, look at the log and tell me."

# game/story/rota_corporativo/co_ensaio.rpy:269
translate english co_ensaio_registro_7b403ab2:

    # "{i}[NOME_CO_QUALIDADE] projeta o registro do ensaio. Logo abaixo da carga, você vê os dois testes de reversão.{/i}"
    "{i}[NOME_CO_QUALIDADE] projects the rehearsal log. Right below the load, you see both rollback tests.{/i}"

# game/story/rota_corporativo/co_ensaio.rpy:279
translate english co_ensaio_registro_abrir_51d7fecc:

    # "{i}Carga, rodada 1 · 200 mil descrições, só INSERT, nenhum UPDATE. Matriz de 2008 a 2012: 4.200 rejeitadas, acento de outro padrão. Matriz de 2013 a 2019: 1.200, aspas coladas do Word. Total: 5.400, os 2,7%%.{/i}"
    "{i}Load, run 1 · 200,000 descriptions, INSERT only, no UPDATE. Headquarters, 2008–2012, 4,200 rejected for a different accent encoding. Headquarters, 2013–2019, 1,200 for quotes pasted from Word. Total, 5,400. That’s the 2.7%%.{/i}"

# game/story/rota_corporativo/co_ensaio.rpy:280
translate english co_ensaio_registro_abrir_859f858b:

    # "{i}Linha das filiais: 0 rejeitadas em 2.000 lidas. Anotação ao lado: \"amostra; a cópia de produção não trouxe o servidor de Belém\".{/i}"
    "{i}Branch row. 0 rejected out of 2,000 read. A note beside it says, ‘Sample only. The production copy didn’t include the Belém server.’{/i}"

# game/story/rota_corporativo/co_ensaio.rpy:282
translate english co_ensaio_registro_abrir_ede30a11:

    # co_legado "Belém tinha servidor próprio em 2009, e eu devia ter lembrado de pedir a cópia."
    co_legado "Belém had its own server in 2009, and I should've remembered to ask for the copy."

# game/story/rota_corporativo/co_ensaio.rpy:284
translate english co_ensaio_registro_abrir_8bc1a995:

    # co_qualidade "Se os dados dessa filial não vieram na cópia, a gente não testou esse caso. Vou deixar o risco em aberto na RFC."
    co_qualidade "If the copy didn’t include that branch’s data, we didn’t test that case. I’ll leave the risk open in the RFC."

# game/story/rota_corporativo/co_ensaio.rpy:289
translate english co_ensaio_registro_abrir_31114403:

    # "{i}Reversão A, restaurar a tabela de antes da carga · 6 minutos. A tabela volta idêntica ao que era. Só que a rotina das 72 h roda a cada hora cheia, na mesma tabela, e gravou 14 linhas enquanto a carga rodava. As 14 sumiram junto.{/i}"
    "{i}Rollback A, restore the table to its pre-load state · 6 minutes. The table goes back to exactly how it was. But the 72-hour routine runs every hour on the hour on that same table. It wrote 14 rows during the load. All 14 disappeared too.{/i}"

# game/story/rota_corporativo/co_ensaio.rpy:294
translate english co_ensaio_registro_abrir_7541267f:

    # "{i}Reversão B, apagar as linhas com a marca da carga (id_carga E-0618) · 4 minutos. A carga só insere. Ao tirar as linhas marcadas, as 14 da rotina das 72 h continuam lá, com autor \"sistema\".{/i}"
    "{i}Rollback B, delete rows with the load tag (id_carga E-0618) · 4 minutes. The load only inserts rows. Removing the tagged rows leaves all 14 rows from the 72-hour routine intact, with ‘system’ as the author.{/i}"

# game/story/rota_corporativo/co_ensaio.rpy:301
translate english co_ensaio_registro_abrir_8e973c28:

    # co_legado "Qual vai no roteiro da sexta à noite?"
    co_legado "Which one goes in Friday night’s runbook?"

# game/story/rota_corporativo/co_ensaio.rpy:303
translate english co_ensaio_registro_abrir_42338a66:

    # co_qualidade "Qual reversão entra no roteiro da janela?"
    co_qualidade "Which rollback method goes in the change window runbook?"

# game/story/rota_corporativo/co_ensaio.rpy:311
translate english co_ensaio_registro_abrir_4b582c69:

    # co_legado "É a mais simples. Foi a primeira que eu escrevi também."
    co_legado "It's the simplest one. It's the first one I wrote, too."

# game/story/rota_corporativo/co_ensaio.rpy:313
translate english co_ensaio_registro_abrir_0612e847:

    # co_qualidade "Registrado. Mas no ensaio ela apagou 14 linhas da rotina, e na janela esse número pode ser outro."
    co_qualidade "On record. But in the rehearsal it deleted 14 of the routine's rows, and in the window that number could be different."

# game/story/rota_corporativo/co_ensaio.rpy:318
translate english co_ensaio_registro_abrir_142b722a:

    # co_legado "Era esse que eu ia escolher. Mas ele só vale porque a carga só insere. Se um dia ela atualizar linha antiga, a marca não basta."
    co_legado "That's the one I'd choose. But it only works because the load only inserts. If one day it updates an old row, the mark isn't enough."

# game/story/rota_corporativo/co_ensaio.rpy:320
translate english co_ensaio_registro_abrir_2e635b19:

    # co_qualidade "Então entra no roteiro a reversão pela marca id_carga. Ela serve enquanto a carga só inserir linha."
    co_qualidade "Then the runbook gets the reversal by the id_carga mark. It works as long as the load only inserts rows."

# game/story/rota_corporativo/co_ensaio.rpy:325
translate english co_ensaio_registro_abrir_20aa366f:

    # co_legado "Funciona, mas alguém tem que lembrar de religar a rotina antes das quatro. Vou anotar como passo sete."
    co_legado "It works, but someone has to remember to turn the routine back on before four. I'll note it as step seven."

# game/story/rota_corporativo/co_ensaio.rpy:327
translate english co_ensaio_registro_abrir_eb21dcfe:

    # co_qualidade "Dá certo, mas é um passo a mais na RFC, e a central fica quatro horas sem o fechamento automático. Eu ajusto a RFC."
    co_qualidade "It works, but it's one more step in the RFC, and the service desk goes four hours without the automatic closing. I'll adjust the RFC."

# game/story/rota_corporativo/co_ensaio.rpy:331
translate english co_ensaio_registro_abrir_a7619662:

    # "{i}A reversão escolhida vai para a seção de plano de volta da RFC.{/i}"
    "{i}The chosen method goes into the rollback plan section of the RFC.{/i}"

# game/story/rota_corporativo/co_ensaio.rpy:341
translate english co_janela_reversao_35bf03b5:

    # "{i}Em quatro minutos, as linhas com a marca E-0618 saem da tabela. As nove que a rotina das 72 h gravou à 1h e às 2h continuam lá, com autor \"sistema\".{/i}"
    "{i}In four minutes, the rows tagged E-0618 are gone from the table. The nine rows the 72-hour routine wrote at 1 am and 2 am are still there, with ‘system’ as the author.{/i}"

# game/story/rota_corporativo/co_ensaio.rpy:342
translate english co_janela_reversao_f3464a3b:

    # co_qualidade "Conferi a trilha: nove linhas da rotina, nenhuma a menos."
    co_qualidade "I checked the audit trail. Nine rows from the routine, every one accounted for."

# game/story/rota_corporativo/co_ensaio.rpy:344
translate english co_janela_reversao_c5ecb7ac:

    # "{i}Em seis minutos, a tabela volta ao estado das 23h30. A rotina das 72 h tinha gravado nove linhas depois disso, à 1h e às 2h, e as nove saem junto.{/i}"
    "{i}In six minutes, the table is back to its state at 11:30 pm. The 72-hour routine had written nine rows since then, at 1 am and 2 am. All nine disappear too.{/i}"

# game/story/rota_corporativo/co_ensaio.rpy:345
translate english co_janela_reversao_b1d7122f:

    # co_qualidade "Conferi a trilha, e são nove fechamentos automáticos sem a linha de quem fechou. Os chamados continuam fechados, mas a trilha não diz por quê."
    co_qualidade "I checked the audit trail, and there are nine automatic closings without the row that says who closed them. The tickets are still closed, but the trail doesn't say why."

# game/story/rota_corporativo/co_ensaio.rpy:346
translate english co_janela_reversao_f4b814a3:

    # co_legado "Deixa comigo. Vou reaplicar a rotina nesses nove chamados e conferir a trilha." id co_janela_reversao_f4b814a3
    co_legado "Leave it to me. I'll run the routine again on those nine tickets and check the trail." id co_janela_reversao_f4b814a3

# game/story/rota_corporativo/co_ensaio.rpy:348
translate english co_janela_reversao_7ccab383:

    # "{i}A restauração levou seis minutos. Como a rotina estava parada, nenhum fechamento automático sumiu.{/i}"
    "{i}The restore took six minutes. Since the routine was stopped, no automatic closing was lost.{/i}"

# game/story/rota_corporativo/co_ensaio.rpy:349
translate english co_janela_reversao_26531264:

    # co_qualidade "A pausa funcionou. Só que os chamados de senha vão se acumular na fila da central até a rotina rodar às quatro."
    co_qualidade "The pause worked. But password tickets will pile up in the service desk queue until the routine runs at four."

# game/story/rota_corporativo/co_ensaio.rpy:351
translate english co_janela_reversao_acd72933:

    # "{i}Em seis minutos, a tabela de histórico volta ao estado de antes da carga. O resto do Compasso continua no lugar.{/i}"
    "{i}In six minutes, the history table is back to its pre-load state. The rest of Compasso stays in place.{/i}"

# game/story/rota_corporativo/co_ensaio.rpy:358
translate english co_acompanhamento_cena_802d65af:

    # co_supervisora "Conferi a trilha de sábado e tá tudo lá, cada linha da madrugada com \"sistema\" e a hora. Dessa vez eu não vou ter que explicar nada em planilha."
    co_supervisora "I checked Saturday's audit trail and it's all there, every row from that night with \"system\" and the time. This time I won't have to explain anything in a spreadsheet."

# game/story/rota_corporativo/co_ensaio.rpy:360
translate english co_acompanhamento_cena_f27acfa2:

    # co_supervisora "A trilha de sábado tem um buraco entre 1h e 2h: nove senhas fechadas sem dizer por quem. Em 2021 isso me custou uma semana de planilha. Dessa vez o [NOME_CO_LEGADO] já me mandou a lista."
    co_supervisora "Saturday's audit trail has a gap between 1 and 2 am: nine passwords closed without saying by whom. In 2021 that cost me a week of spreadsheets. This time [NOME_CO_LEGADO] has already sent me the list."

# game/story/rota_corporativo/co_ensaio.rpy:362
translate english co_acompanhamento_cena_2b58dd0b:

    # co_supervisora "Doze chamados de senha passaram das 72 h durante a pausa. Meu pessoal fechou dois na mão, e os outros dez esperaram a rodada das quatro. Foi combinado, eu sei, mas tem custo."
    co_supervisora "Twelve password tickets went past 72 hours during the pause. My people closed two by hand, and the other ten waited for the four o'clock run. It was agreed, I know, but it has a cost."

# game/story/rota_corporativo/co_ensaio.rpy:365
translate english co_acompanhamento_cena_e2dc671a:

    # co_qualidade "Vou deixar essas pendências em aberto e anotar quem ficou de resolver cada uma."
    co_qualidade "I’ll leave these items open and note who agreed to handle each one."

# game/story/rota_corporativo/co_ensaio.rpy:378
translate english co_retrospectiva_fila_6b29894c:

    # co_supervisora "Antes de vocês saírem, eu trouxe a fila de sábado de manhã. Quer olhar comigo? É coisa de dez minutos."
    co_supervisora "Before you two go, I brought Saturday morning's queue. Want to look at it with me? It'll take ten minutes."

# game/story/rota_corporativo/co_ensaio.rpy:384
translate english co_retrospectiva_fila_32185940:

    # co_supervisora "Fica anotado. A fila não foge."
    co_supervisora "I’ll make a note. The queue’s not going anywhere."

# game/story/rota_corporativo/co_ensaio.rpy:391
translate english co_retrospectiva_fila_b3863d86:

    # "{i}Sábado, 8h15. Na amostra da fila, quatro chamados e um atendente livre, trinta minutos para cada um.{/i}"
    "{i}Saturday, 8:15 am. The sample queue has four tickets and one available agent. Thirty minutes per ticket.{/i}"

# game/story/rota_corporativo/co_ensaio.rpy:398
translate english co_retrospectiva_fila_c5610c0c:

    # "[_co_quadro]"
    "[_co_quadro]"

# game/story/rota_corporativo/co_ensaio.rpy:418
translate english co_retrospectiva_fila_regra_cfb8f7a3:

    # co_supervisora "[_co_resultado]"
    co_supervisora "[_co_resultado]"

# game/story/rota_corporativo/co_ensaio.rpy:420
translate english co_retrospectiva_fila_regra_d095f6bd:

    # co_solicitante "Quer dizer que a VPN da subestação ficou esperando a impressora? O Wellington ia ficar sem VPN até as 9h45!"
    co_solicitante "You mean the substation's VPN was waiting on the printer? Wellington would've been without a VPN until 9:45 am!"

# game/story/rota_corporativo/co_ensaio.rpy:427
translate english co_retrospectiva_fila_tv_1b91d5d1:

    # co_supervisora "São quatro chamados e um atendente só. Monta a manhã aí: toca num cartão e depois em outro pra trocar os dois de lugar."
    co_supervisora "It's four tickets and just one agent. Set up the morning here: tap one card and then another to swap the two of them."

# game/story/rota_corporativo/co_ensaio.rpy:438
translate english co_retrospectiva_fila_tv_laco_c5610c0c:

    # "[_co_quadro]"
    "[_co_quadro]"

# game/story/rota_corporativo/co_ensaio.rpy:445
translate english co_retrospectiva_fila_tv_laco_4d1e64f3:

    # co_supervisora "Agora cabe todo mundo! E repara que a regra é a mesma, só mudou o desempate."
    co_supervisora "Now everybody fits! And notice the rule's the same, only the tiebreaker changed."

# game/story/rota_corporativo/co_ensaio.rpy:447
translate english co_retrospectiva_fila_tv_laco_4e8c34a3:

    # co_supervisora "Agora cabe todo mundo."
    co_supervisora "Now everybody fits."

# game/story/rota_corporativo/co_ensaio.rpy:462
translate english co_retrospectiva_fila_tv_laco_f785efa5:

    # co_solicitante "[_co_fala]"
    co_solicitante "[_co_fala]"

# game/story/rota_corporativo/co_ensaio.rpy:470
translate english co_retrospectiva_fila_fim_fila_04a886d6:

    # co_supervisora "Você já tinha mexido com desempate na aula. Olha como ele muda a espera nessa fila."
    co_supervisora "You’ve already worked with tiebreakers in class. Look how they change the wait in this queue."

# game/story/rota_corporativo/co_ensaio.rpy:471
translate english co_retrospectiva_fila_fim_fila_619704da:

    # co_supervisora "Quando dois chamados empatam, qual deles fica esperando? Mesmo que você nem pense nisso, a regra que você escolheu pra fila já decide o desempate."
    co_supervisora "When two tickets tie, which one has to wait? Even if you never think about it, the rule you pick for the queue already breaks the tie."

# game/story/rota_corporativo/co_ensaio.rpy:476
translate english co_retrospectiva_fila_fim_fila_183eaa15:

    # "{i}Você anota como o desempate mudou a espera na amostra.{/i}"
    "{i}You note how the tiebreaker changed wait times in the sample.{/i}"

# game/story/rota_corporativo/co_ensaio.rpy:479
translate english co_retrospectiva_fila_fim_fila_4a5d6d2f:

    # co_supervisora "Tem outra história. A central testou duas sugestões automáticas de triagem numa amostra de oito chamados, e três deles eram urgentes."
    co_supervisora "There's another story. The service desk tested two automatic triage suggestions on a sample of eight tickets, and three of them were urgent."

# game/story/rota_corporativo/co_ensaio.rpy:480
translate english co_retrospectiva_fila_fim_fila_36156d6f:

    # "{i}A sugestão A marcou como urgente só o servidor da diretoria. A sugestão B marcou os três urgentes e mais dois: a newsletter com URGENTE no assunto e o pedido com \"crítico\" na descrição.{/i}"
    "{i}Suggestion A flagged only the board’s server as urgent. Suggestion B flagged all three urgent tickets plus two more. The newsletter with URGENT in the subject line and the request with ‘critical’ in the description.{/i}"

# game/story/rota_corporativo/co_ensaio.rpy:481
translate english co_retrospectiva_fila_fim_fila_c90d6108:

    # co_supervisora "As duas acertaram seis de oito. Só que a A deixou a folha e a VPN na fila normal, e a B deu dois alarmes falsos."
    co_supervisora "Both got six out of eight. But A left the payroll and the VPN in the normal queue, and B raised two false alarms."

# game/story/rota_corporativo/co_ensaio.rpy:488
translate english co_retrospectiva_fila_fim_fila_0e9be048:

    # co_supervisora "A fila fica limpa, mas a folha e a VPN esperam até alguém abrir. Só serve se tiver gente pra abrir todo chamado."
    co_supervisora "The queue stays clean, but the payroll and the VPN wait until someone opens them. It only works if there are people to open every ticket."

# game/story/rota_corporativo/co_ensaio.rpy:491
translate english co_retrospectiva_fila_fim_fila_8d7df7fc:

    # co_supervisora "São cinco conferências curtas: dois alarmes falsos descem e três urgentes sobem na hora. A sugestão ajuda a ordenar a fila, mas quem fecha chamado continua sendo gente."
    co_supervisora "It's five short checks: two false alarms go down and three urgent ones go up right away. The suggestion helps sort the queue, but the ones closing tickets are still people."

# game/story/rota_corporativo/co_ensaio.rpy:494
translate english co_retrospectiva_fila_fim_fila_6500f688:

    # co_supervisora "Assim nada escapa. Em compensação são oito conferências, e a sugestão nem poupou trabalho. Com oito dá certo, com oitocentos não dá."
    co_supervisora "That way nothing slips by. On the other hand it's eight checks, and the suggestion didn't even save any work. With eight it's fine, with eight hundred it isn't."

# game/story/rota_corporativo/co_ensaio.rpy:497
translate english co_retrospectiva_fila_fim_fila_4918404f:

    # co_supervisora "Você já tinha comparado os erros na aula. Nessa amostra dá pra ver quem ia ficar esperando."
    co_supervisora "You'd already compared the errors in class. In this sample you can see who'd be left waiting."

# game/story/rota_corporativo/co_ensaio.rpy:501
translate english co_retrospectiva_fila_fim_fila_c68bd4c0:

    # co_supervisora "Essa escolha também entrou no seu caderno, com os dois tipos de erro da amostra."
    co_supervisora "That choice went into your notebook too, along with both types of errors in the sample."

translate english strings:

    # game/story/rota_corporativo/co_ensaio.rpy:38
    old "Consulta do solicitante com estado, atendente e solução"
    new "Requester lookup with status, agent and resolution"

    # game/story/rota_corporativo/co_ensaio.rpy:38
    old "Bloquear resolução sem descrição, com a exceção registrada da rotina das 72 h"
    new "Block resolutions without a description, with a documented exception for the 72-hour routine"

    # game/story/rota_corporativo/co_ensaio.rpy:38
    old "Tema de cores personalizável no painel da supervisão"
    new "Custom color theme for the supervisor dashboard"

    # game/story/rota_corporativo/co_ensaio.rpy:38
    old "Relatório mensal de chamados em PDF"
    new "Monthly ticket report in PDF"

    # game/story/rota_corporativo/co_ensaio.rpy:46
    old "Impressora do 3º andar sem toner"
    new "Third-floor printer out of toner"

    # game/story/rota_corporativo/co_ensaio.rpy:46
    old "Folha sem acesso ao fechamento"
    new "Payroll can’t access the closing process"

    # game/story/rota_corporativo/co_ensaio.rpy:46
    old "VPN caiu na subestação"
    new "VPN down at the substation"

    # game/story/rota_corporativo/co_ensaio.rpy:46
    old "Senha bloqueada na contabilidade"
    new "Password locked in Accounting"

    # game/story/rota_corporativo/co_ensaio.rpy:52
    old "Média"
    new "Medium"

    # game/story/rota_corporativo/co_ensaio.rpy:52
    old "Baixa"
    new "Low"

    # game/story/rota_corporativo/co_ensaio.rpy:55
    old "Servidor de arquivos da diretoria fora do ar"
    new "Board’s file server down"

    # game/story/rota_corporativo/co_ensaio.rpy:55
    old "Newsletter com URGENTE no assunto"
    new "Newsletter with URGENT in the subject line"

    # game/story/rota_corporativo/co_ensaio.rpy:55
    old "Pedido com \"crítico\" na descrição"
    new "Request with ‘critical’ in the description"

    # game/story/rota_corporativo/co_ensaio.rpy:55
    old "Troca de monitor"
    new "Monitor replacement"

    # game/story/rota_corporativo/co_ensaio.rpy:55
    old "Senha expirada de quem está de férias"
    new "Expired password for someone on vacation"

    # game/story/rota_corporativo/co_ensaio.rpy:55
    old "Ramal do 2º andar mudo"
    new "Dead phone extension on the second floor"

    # game/story/rota_corporativo/co_ensaio.rpy:82
    old "Vou reaplicar a rotina das 72 h nos nove chamados da madrugada e conferir a trilha. Eles estão fechados, mas falta a linha que diz quem fechou."
    new "I’ll rerun the 72-hour routine on the nine overnight tickets and check the audit trail. They’re closed, but the row showing who closed them is missing."

    # game/story/rota_corporativo/co_ensaio.rpy:85
    old "Com a rotina parada, a central fechou duas senhas à mão e dez esperaram a rodada das quatro. No próximo ensaio vamos testar a reversão pela marca para ver se ainda precisamos pausar."
    new "While the routine was paused, the service desk closed two password tickets manually and ten waited for the 4 am run. Next rehearsal we’ll test rolling back by tag to see if we still need to pause."

    # game/story/rota_corporativo/co_ensaio.rpy:87
    old "A marca id_carga entra em toda carga futura. Ela só desfaz inserção: se a carga um dia atualizar linha antiga, a marca não basta."
    new "Every future load gets an id_carga tag. It only undoes inserts. If a load ever updates an existing row, the tag alone won’t be enough."

    # game/story/rota_corporativo/co_ensaio.rpy:138
    old "A VPN da subestação ficou esperando a impressora! O Wellington ia ficar sem VPN até as {h}."
    new "The substation's VPN was waiting on the printer! Wellington would've been without a VPN until {h}."

    # game/story/rota_corporativo/co_ensaio.rpy:139
    old "A VPN da subestação ainda passa do prazo. O Wellington ia ficar sem VPN até as {h}."
    new "The substation's VPN is still past its deadline. Wellington would've been without a VPN until {h}."

    # game/story/rota_corporativo/co_ensaio.rpy:146
    old "{id} · {prio} · chegou {h} · {limite} · {titulo}"
    new "{id} · {prio} · arrived {h} · {limite} · {titulo}"

    # game/story/rota_corporativo/co_ensaio.rpy:155
    old "A ordem fica {ordem}. Todos saem dentro do prazo."
    new "The order is {ordem}. They're all done within the deadline."

    # game/story/rota_corporativo/co_ensaio.rpy:157
    old "A ordem fica {ordem}. O {id} ({titulo}) termina {m} minutos depois do prazo."
    new "The order is {ordem}. {id} ({titulo}) ends {m} minutes after the deadline."

    # game/story/rota_corporativo/co_ensaio.rpy:187
    old "Na amostra da fila de sábado, comparei dois desempates. Pela hora de chegada, o {id} terminou {m} min depois do prazo. Pelo prazo mais curto, todo mundo ficou a tempo."
    new "I compared two ways to break ties in Saturday’s queue sample. By arrival time, {id} finished {m} min late. With the earliest deadline first, everyone finished on time."

    # game/story/rota_corporativo/co_ensaio.rpy:189
    old "Na amostra da fila de sábado, comparei os dois desempates e a ordem mudou de {a} para {b}."
    new "I compared both ways to break ties in Saturday’s queue sample. The order changed from {a} to {b}."

    # game/story/rota_corporativo/co_ensaio.rpy:196
    old "Na amostra de {n} chamados, as duas sugestões acertaram {k}. A A deixou passar {pa} urgentes sem alarme falso; a B achou os {u} urgentes e deu {fb} alarmes falsos."
    new "In a sample of {n} tickets, both suggestions got {k} right. A missed {pa} urgent tickets with no false alarms. B caught all {u} urgent tickets and raised {fb} false alarms."

    # game/story/rota_corporativo/co_ensaio.rpy:199
    old "Escolhi a A."
    new "I picked A."

    # game/story/rota_corporativo/co_ensaio.rpy:199
    old "Escolhi a B e conferi à mão os cinco que ela marcou."
    new "I picked B and checked the five tickets it flagged by hand."

    # game/story/rota_corporativo/co_ensaio.rpy:199
    old "Abri os oito à mão."
    new "I opened all eight by hand."

    # game/story/rota_corporativo/co_ensaio.rpy:202
    old "Usei a sugestão A só para ordenar a conferência da amostra, sem fechar chamado. Dois urgentes ficaram esperando até alguém abrir."
    new "I used suggestion A only to decide the review order for the sample. No tickets were closed. Two urgent ones had to wait until someone opened them."

    # game/story/rota_corporativo/co_ensaio.rpy:204
    old "Usei a sugestão B só para ordenar a conferência da amostra, sem fechar chamado. Foram cinco conferências curtas: três urgentes subiram e dois alarmes falsos desceram."
    new "I used suggestion B only to decide the review order for the sample. No tickets were closed. Five quick checks moved three urgent tickets up and two false alarms down."

    # game/story/rota_corporativo/co_ensaio.rpy:221
    old "A carga do histórico volta com o script corrigido e outro ensaio. Já sabemos que o problema é Belém, então a cópia leva o servidor deles."
    new "We’ll retry the history load with a corrected script and another rehearsal. We know the problem is in Belém, so we’ll include their server in the copy."

    # game/story/rota_corporativo/co_ensaio.rpy:223
    old "A carga do histórico volta com o script corrigido e outro ensaio. Os registros que falharam vão separados por causa: acento, aspas do Word e texto cortado."
    new "We’ll retry the history load with a corrected script and another rehearsal. We’ll group the failed records by cause. Accent marks, quotes from Word and truncated text."

    # game/story/rota_corporativo/co_ensaio.rpy:229
    old "Os sete casos passaram numa cópia, não na produção inteira. Falta ver o relatório mensal da diretoria com a rotina nova. Eu confiro na primeira virada de mês."
    new "All seven cases passed on a copy. We haven’t tested all of production. We still need to check the board’s monthly report with the new routine. I’ll do it at the first month-end."

    # game/story/rota_corporativo/co_ensaio.rpy:231
    old "A bancada deixou casos sem comprovar: {casos}. Eu conferiria isso antes de pedir a próxima janela."
    new "These cases are still unverified on the workbench: {casos}. I’d check them before asking for another change window."

    # game/story/rota_corporativo/co_ensaio.rpy:234
    old "A bancada registrou uma falha crítica. A correção vem antes de qualquer pedido de nova janela."
    new "The workbench logged a critical failure. We need a fix before requesting another change window."

    # game/story/rota_corporativo/co_ensaio.rpy:236
    old "A gente não mostrou a bancada na demonstração. Eu tenho o relato da janela, mas como é que eu vou comprovar o que aconteceria na cópia só com isso?"
    new "We didn’t show the workbench in the demo. I have the change window report, but how can that alone prove what would’ve happened on the copy?"

    # game/story/rota_corporativo/co_ensaio.rpy:274
    old "O que você abre no registro do ensaio?"
    new "What do you open in the rehearsal log?"

    # game/story/rota_corporativo/co_ensaio.rpy:277
    old "A carga: o que foi rejeitado e por quê."
    new "The load. What got rejected and why."

    # game/story/rota_corporativo/co_ensaio.rpy:287
    old "A reversão A: restaurar a tabela de antes da carga."
    new "Rollback A. Restore the table to its pre-load state."

    # game/story/rota_corporativo/co_ensaio.rpy:292
    old "A reversão B: apagar só as linhas com a marca da carga."
    new "Rollback B. Delete only the rows with the load tag."

    # game/story/rota_corporativo/co_ensaio.rpy:297
    old "Já vi o bastante: escolher a reversão da janela."
    new "I’ve seen enough. Choose the rollback method for the change window."

    # game/story/rota_corporativo/co_ensaio.rpy:305
    old "Qual reversão vai no roteiro?"
    new "Which rollback method goes in the runbook?"

    # game/story/rota_corporativo/co_ensaio.rpy:308
    old "Restaurar a tabela como estava antes da carga."
    new "Restore the table to its pre-load state."

    # game/story/rota_corporativo/co_ensaio.rpy:315
    old "Apagar só as linhas com a marca da carga."
    new "Delete only the rows with the load tag."

    # game/story/rota_corporativo/co_ensaio.rpy:322
    old "Pausar a rotina das 72 h durante a janela e restaurar a tabela."
    new "Pause the 72-hour routine during the change window and restore the table."

    # game/story/rota_corporativo/co_ensaio.rpy:381
    old "Olhar a fila com [NOME_CO_SUPERVISORA]."
    new "Look at the queue with [NOME_CO_SUPERVISORA]."

    # game/story/rota_corporativo/co_ensaio.rpy:383
    old "Deixar para outro dia."
    new "Save it for another day."

    # game/story/rota_corporativo/co_ensaio.rpy:386
    old "Montar a manhã na TV da central, trocando os quatro de lugar."
    new "Plan the morning on the service desk TV by rearranging the four tickets."

    # game/story/rota_corporativo/co_ensaio.rpy:392
    old "Qual regra você usaria para chamar o próximo?"
    new "Which rule would you use to pick the next ticket?"

    # game/story/rota_corporativo/co_ensaio.rpy:401
    old "[_co_pergunta]"
    new "[_co_pergunta]"

    # game/story/rota_corporativo/co_ensaio.rpy:404
    old "Ordem de chegada: quem chegou primeiro é chamado primeiro."
    new "Arrival order. First come, first served."

    # game/story/rota_corporativo/co_ensaio.rpy:406
    old "Prioridade, e no empate quem chegou primeiro."
    new "Priority, and in a tie whoever came first."

    # game/story/rota_corporativo/co_ensaio.rpy:408
    old "Prioridade, e no empate quem tem o prazo mais curto."
    new "Priority, and in a tie whoever has the shortest deadline."

    # game/story/rota_corporativo/co_ensaio.rpy:410
    old "Ficar com esta regra."
    new "Stick with this rule."

    # game/story/rota_corporativo/co_ensaio.rpy:422
    old "Quer testar outra regra com os mesmos quatro chamados?"
    new "Want to try a different rule on the same four tickets?"

    # game/story/rota_corporativo/co_ensaio.rpy:483
    old "Qual sugestão orienta a fila de segunda?"
    new "Which suggestion do you use for Monday’s queue?"

    # game/story/rota_corporativo/co_ensaio.rpy:486
    old "A: não dá alarme falso, mesmo deixando dois urgentes passarem."
    new "A. No false alarms, though it misses two urgent tickets."

    # game/story/rota_corporativo/co_ensaio.rpy:489
    old "B: pega os três urgentes, e alguém confere os cinco que ela marcou."
    new "B. It catches all three urgent tickets, and someone checks all five it flagged."

    # game/story/rota_corporativo/co_ensaio.rpy:492
    old "Nenhuma: abrir os oito à mão."
    new "Neither. Open all eight by hand."
