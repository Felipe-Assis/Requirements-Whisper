translate english strings:

    # game/data/rastreabilidade_dados.rpy:17
    old "RF02: O sistema salva o histórico de saúde durante o preenchimento e recupera o rascunho se a conexão cair."
    new "RF02: The system saves the health history as it’s entered and recovers the draft if the connection drops."

    # game/data/rastreabilidade_dados.rpy:17
    old "RF05A: O sistema calcula os escores da escala HAD e, quando falta resposta, avisa e salva o preenchimento parcial."
    new "RF05A: The system calculates HAD scores. If any answers are missing, it alerts the user and saves the partial responses."

    # game/data/rastreabilidade_dados.rpy:17
    old "SEG01: Cada perfil vê só o que precisa: a recepção cuida de agenda e cadastro; o histórico de saúde é da equipe clínica. Toda alteração no histórico registra quem, quando e o valor anterior."
    new "SEG01: Each profile sees only what it needs. The front desk handles appointments and registration. The clinical team handles health history. Every change to the history logs who made it, when and the previous value."

    # game/data/rastreabilidade_dados.rpy:17
    old "Dado um histórico com três campos preenchidos, quando a conexão cai e volta, então os três campos continuam lá."
    new "Given a health history with three fields filled in, when the connection drops and returns, then all three fields still contain their values."

    # game/data/rastreabilidade_dados.rpy:17
    old "Dadas as 14 respostas da HAD, quando a médica conclui, então o sistema mostra os escores de ansiedade e de depressão, de 0 a 21 cada."
    new "Given all 14 HAD answers, when the doctor finishes, then the system displays anxiety and depression scores, each from 0 to 21."

    # game/data/rastreabilidade_dados.rpy:17
    old "Dado o perfil recepção, quando abre o histórico de saúde de um paciente, então o acesso é negado."
    new "Given a front desk user, when they try to open a patient’s health history, then access is denied."

    # game/data/rastreabilidade_dados.rpy:17
    old "Dadas 12 das 14 respostas, quando a médica tenta concluir, então o sistema mostra quais faltam e salva como parcial."
    new "Given 12 of 14 answers, when the doctor tries to finish, then the system shows what’s missing and saves the form as partial."

    # game/data/rastreabilidade_dados.rpy:17
    old "Dada uma médica que altera a carga tabágica, então a trilha registra quem alterou, a hora e o valor anterior."
    new "Given a doctor updating pack-years, then the audit trail records who made the change, the time and the previous value."

    # game/data/rastreabilidade_dados.rpy:17
    old "teste_autosave_queda_conexao"
    new "teste_autosave_queda_conexao"

    # game/data/rastreabilidade_dados.rpy:17
    old "teste_had_escore_completo"
    new "teste_had_escore_completo"

    # game/data/rastreabilidade_dados.rpy:17
    old "teste_had_resposta_faltando"
    new "teste_had_resposta_faltando"

    # game/data/rastreabilidade_dados.rpy:17
    old "teste_trilha_alteracao_historico"
    new "teste_trilha_alteracao_historico"

    # game/data/rastreabilidade_dados.rpy:17
    old "Nenhum teste confere que a recepção não abre o histórico de saúde. O teste da trilha registra quem alterou; não impede quem não devia ver."
    new "No test checks that front desk staff can’t open a patient’s health history. The audit trail test checks who made a change. It doesn’t prevent unauthorized viewing."

    # game/data/rastreabilidade_dados.rpy:42
    old "A pessoa exclui um gasto lançado por engano, com confirmação."
    new "The user confirms and deletes an expense logged by mistake."

    # game/data/rastreabilidade_dados.rpy:42
    old "O total do mês reflete todos os gastos sincronizados."
    new "The monthly total includes all synced expenses."

    # game/data/rastreabilidade_dados.rpy:42
    old "Um gasto reenviado não é gravado duas vezes."
    new "Resending an expense doesn’t save it twice."

    # game/data/rastreabilidade_dados.rpy:42
    old "Dado um total de R$ 100 com um almoço de R$ 20, quando a pessoa confirma a exclusão, então o almoço sai da lista e o total passa a R$ 80."
    new "Given a total of R$ 100 including a R$ 20 lunch, when the user confirms deletion, then the lunch disappears from the list and the total drops to R$ 80."

    # game/data/rastreabilidade_dados.rpy:42
    old "Confirmar a exclusão: veio do pedido de excluir com confirmação, e um teste confere a exclusão confirmada."
    new "Confirming deletion comes from the request to delete with confirmation. A test checks what happens when the user confirms."

    # game/data/rastreabilidade_dados.rpy:42
    old "Dado o mesmo total, quando a pessoa toca em Excluir e depois em Cancelar, então o almoço continua na lista e o total continua R$ 100."
    new "Given the same total, when the user taps Delete and then Cancel, then lunch stays on the list and the total stays at R$ 100."

    # game/data/rastreabilidade_dados.rpy:42
    old "Cancelar também é parte da exclusão com confirmação. Procure o teste do caminho de cancelar."
    new "Canceling is part of deletion with confirmation too. Find the test for the cancel path."

    # game/data/rastreabilidade_dados.rpy:42
    old "Dado um café de R$ 5 com o id A1, quando o mesmo pedido chega duas vezes ao servidor, então só um café é gravado."
    new "Given a R$ 5 coffee with ID A1, when the same request reaches the server twice, then only one coffee is saved."

    # game/data/rastreabilidade_dados.rpy:42
    old "É o caso do túnel: reenvio. O teste é o que o Davi acrescentou depois do review."
    new "That’s the retry in the tunnel. Look for the test Davi added after the review."

    # game/data/rastreabilidade_dados.rpy:42
    old "Dado um bandejão de R$ 4,50 lançado sem internet, quando a sincronização termina, então o total mostra o novo valor sem reabrir a tela."
    new "Given a R$ 4.50 campus cafeteria meal logged offline, when sync finishes, then the total updates without reopening the screen."

    # game/data/rastreabilidade_dados.rpy:42
    old "Dado R$ 100 no mês, quando a pessoa lança R$ 5 com internet, então o total vai para R$ 105."
    new "Given a monthly total of R$ 100, when the user logs R$ 5 online, then the total rises to R$ 105."

    # game/data/rastreabilidade_dados.rpy:42
    old "Fala do total, com internet. Qual teste confere o total online?"
    new "This is about the total while connected. Which test checks the online total?"

    # game/data/rastreabilidade_dados.rpy:42
    old "teste_excluir_confirmado"
    new "teste_excluir_confirmado"

    # game/data/rastreabilidade_dados.rpy:42
    old "teste_excluir_cancelado"
    new "teste_excluir_cancelado"

    # game/data/rastreabilidade_dados.rpy:42
    old "teste_sync_idempotente"
    new "teste_sync_idempotente"

    # game/data/rastreabilidade_dados.rpy:42
    old "teste_total_online"
    new "teste_total_online"

    # game/data/rastreabilidade_dados.rpy:42
    old "Nenhum teste cobre o total depois da sincronização offline."
    new "No test covers the total after syncing offline entries."

    # game/data/rastreabilidade_dados.rpy:76
    old "O solicitante consulta o próprio chamado pelo número e vê estado, atendente e solução."
    new "Requesters look up their own tickets by number and see the status, agent and resolution."

    # game/data/rastreabilidade_dados.rpy:76
    old "O chamado só vai para Resolvido com a solução descrita."
    new "A ticket can only move to Resolved with a written resolution."

    # game/data/rastreabilidade_dados.rpy:76
    old "Chamados de Reset de senha sem retorno em 72 h são resolvidos pela rotina com a descrição padrão, e a trilha registra 'sistema'."
    new "The job resolves Password reset tickets after 72 hours without a response, using the default description. The audit trail records ‘system’."

    # game/data/rastreabilidade_dados.rpy:76
    old "O solicitante reabre um chamado resolvido informando o motivo; a solução anterior fica no histórico."
    new "The requester gives a reason to reopen a resolved ticket. The previous resolution stays in the history."

    # game/data/rastreabilidade_dados.rpy:76
    old "Cada perfil só faz o que a matriz de permissões permite; toda tentativa negada vai para a trilha."
    new "Each profile can only perform actions allowed by the permissions matrix. Every denied attempt goes into the audit trail."

    # game/data/rastreabilidade_dados.rpy:76
    old "Dado o chamado 48213 Resolvido com solução registrada, quando o solicitante o consulta pelo número, então vê Resolvido, o nome do atendente e o texto da solução."
    new "Given Resolved ticket 48213 with a recorded resolution, when the requester looks it up by number, then they see Resolved, the agent’s name and the resolution text."

    # game/data/rastreabilidade_dados.rpy:76
    old "C1 descreve o que a consulta mostra: vem do RF-01. O T1 abre o 48213 e confere os três campos."
    new "C1 describes what the lookup shows. It comes from RF-01. T1 opens 48213 and checks all three fields."

    # game/data/rastreabilidade_dados.rpy:76
    old "Dado um chamado Em atendimento, quando o atendente tenta resolver com a descrição só com espaços, então o chamado continua Em atendimento e a tela orienta o preenchimento."
    new "Given a ticket marked In progress, when an agent tries to resolve it with only spaces in the description, then it stays In progress and the screen explains what to enter."

    # game/data/rastreabilidade_dados.rpy:76
    old "C2 é o bloqueio da descrição vazia (RF-03), no caso que o Jorge apontou. O T2 tem o nome desse comportamento."
    new "C2 blocks a blank description (RF-03) in the case Jorge pointed out. T2 is named for that behavior."

    # game/data/rastreabilidade_dados.rpy:76
    old "Dado um chamado de Reset de senha sem retorno há 72 h, quando a rotina roda, então ele vai para Resolvido com a descrição padrão e a trilha registra o autor 'sistema'."
    new "Given a Password reset ticket with no response for 72 hours, when the job runs, then the status changes to Resolved with the default description and the audit trail lists ‘system’ as the author."

    # game/data/rastreabilidade_dados.rpy:76
    old "C3 é a regra herdada da rotina (RN-07), não o bloqueio. O T3 é o teste de caracterização da rotina."
    new "C3 covers the job’s legacy rule (RN-07). The blank description check is separate. T3 is the characterization test for the job."

    # game/data/rastreabilidade_dados.rpy:76
    old "Dado um chamado Resolvido, quando o solicitante reabre informando o motivo, então o chamado volta a Em atendimento e a solução anterior fica no histórico."
    new "Given a Resolved ticket, when the requester reopens it with a reason, then it returns to In progress and the previous resolution stays in the history."

    # game/data/rastreabilidade_dados.rpy:76
    old "C4 é a reabertura (RF-05). O T4 confere o estado e o histórico."
    new "C4 covers reopening (RF-05). T4 checks the status and history."

    # game/data/rastreabilidade_dados.rpy:76
    old "Dado um solicitante, quando tenta consultar o chamado de outra pessoa, então recebe acesso negado e a tentativa vai para a trilha."
    new "Given a requester, when they try to look up someone else’s ticket, then access is denied and the attempt goes into the audit trail."

    # game/data/rastreabilidade_dados.rpy:76
    old "C5 fala de quem é impedido, não do que a consulta mostra: vem dos perfis (RF-06). O T5 tenta e espera a negativa."
    new "C5 covers who gets blocked. That comes from profiles (RF-06). T5 tries the lookup and expects access to be denied."

    # game/data/rastreabilidade_dados.rpy:76
    old "Dado um atendente, quando abre pela URL a reabertura de chamado de outro setor, então recebe acesso negado e a tentativa vai para a trilha."
    new "Given an agent, when they use a URL to reopen another department’s ticket, then access is denied and the attempt goes into the audit trail."

    # game/data/rastreabilidade_dados.rpy:76
    old "C6 vem dos perfis (RF-06)."
    new "C6 comes from profiles (RF-06)."

    # game/data/rastreabilidade_dados.rpy:76
    old "teste_consulta_mostra_estado_atendente_e_solucao"
    new "teste_consulta_mostra_estado_atendente_e_solucao"

    # game/data/rastreabilidade_dados.rpy:76
    old "teste_resolver_so_com_espacos_mantem_em_atendimento"
    new "teste_resolver_so_com_espacos_mantem_em_atendimento"

    # game/data/rastreabilidade_dados.rpy:76
    old "teste_rotina_72h_grava_descricao_padrao_e_autor_sistema"
    new "teste_rotina_72h_grava_descricao_padrao_e_autor_sistema"

    # game/data/rastreabilidade_dados.rpy:76
    old "teste_reabrir_com_motivo_preserva_solucao_anterior"
    new "teste_reabrir_com_motivo_preserva_solucao_anterior"

    # game/data/rastreabilidade_dados.rpy:76
    old "teste_solicitante_chamado_de_outro_acesso_negado"
    new "teste_solicitante_chamado_de_outro_acesso_negado"

    # game/data/rastreabilidade_dados.rpy:76
    old "teste_atendente_nao_ve_botao_reabrir_de_outro_setor"
    new "teste_atendente_nao_ve_botao_reabrir_de_outro_setor"

    # game/data/rastreabilidade_dados.rpy:76
    old "Nenhum teste tenta a reabertura pela URL com o perfil atendente. O T6 só confere que o botão some da tela."
    new "No test tries reopening via URL with the agent profile. T6 only checks that the button disappears."

    # game/data/rastreabilidade_dados.rpy:76
    old "No quadro da semana passada, o critério do atendente que abre pela URL a reabertura de outro setor estava sem teste. Você marcou, e o Kauã escreveu o teste."
    new "On last week’s board, the criterion for an agent reopening another department’s ticket via URL had no test. You flagged it and Kauã wrote the test."
