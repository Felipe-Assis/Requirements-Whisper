translate english strings:

    # game/story/rota_corporativo/estado_corporativo.rpy:104
    old "Manutenção corretiva conserta defeito; adaptativa acompanha mudança de ambiente; evolutiva acrescenta ou melhora uma função; preventiva reduz risco futuro. O Compasso é evolutiva. Em produção, toda mudança segue um caminho: RFC, avaliação do CAB, janela combinada, plano de volta e revisão depois da implantação. Incidente restaura o serviço; problema investiga a causa."
    new "Corrective maintenance fixes defects. Adaptive maintenance keeps up with changes in the environment. Perfective maintenance adds or improves features. Preventive maintenance reduces future risks. Compasso is perfective. Every production change goes through an RFC, CAB review, an agreed change window, a rollback plan and a post-implementation review. Incident management restores service. Problem management investigates the cause."

    # game/story/rota_corporativo/estado_corporativo.rpy:104
    old "Documentação antiga mostra o que alguém planejou, não o que roda hoje. Cruze três fontes: dados reais, código (inclusive rotinas do banco) e quem usa. Quando duas fontes discordam, há uma pergunta para a entrevista. Achado: a rotina das 72 h resolve chamados de senha sem descrição."
    new "Old documentation tells you what someone planned. To see what runs today, cross-check real data, code (including database routines) and what users tell you. When two sources disagree, you have an interview question. One finding was that the 72-hour routine resolves password tickets without a description."

    # game/story/rota_corporativo/estado_corporativo.rpy:104
    old "Comece pedindo a última vez que o problema aconteceu. Troque \"fácil\" pelo que a pessoa precisa conseguir fazer. Em conflito entre stakeholders, pergunte o que cada um quer evitar e procure um dado que os dois aceitem: 18% das ligações da central eram cobrança de andamento."
    new "Start by asking about the last time the problem happened. Replace ‘easy’ with what the person needs to be able to do. When stakeholders disagree, ask what each wants to avoid and find a figure both accept. At the service desk, 18% of calls were requests for updates."

    # game/story/rota_corporativo/estado_corporativo.rpy:104
    old "Funcional: o que o sistema faz (consultar estado e solução). Não funcional: como ele deve se comportar, com número (3 s para 95% das consultas com 1.500 usuários no pico). Restrição: limite imposto à solução (não alterar tabelas do SGC sem CAB). Desejo: ideia sem necessidade confirmada (tema escuro com mascote). Cada tipo é verificado de um jeito."
    new "A functional requirement says what the system does (look up status and resolution). A nonfunctional one sets measurable targets (3 seconds for 95% of lookups with 1,500 users at peak time). A constraint limits the solution (no changes to SGC tables without CAB approval). A wish is an idea without a confirmed need (dark theme with a mascot). Each type calls for a different check."

    # game/story/rota_corporativo/estado_corporativo.rpy:104
    old "Como solicitante, quero consultar o estado e a solução do meu chamado, para não precisar ligar para a central. Critério: dado um chamado Em atendimento, quando o suporte registra a solução e muda para Resolvido, a consulta mostra Resolvido e o texto registrado. Caso limite: descrição vazia mantém Em atendimento e orienta o preenchimento."
    new "As a requester, I want to look up my ticket’s status and resolution so I don’t have to call the service desk. Acceptance criterion: Given a ticket marked In progress, when support records the resolution and marks it Resolved, lookup shows Resolved and the recorded text. Edge case: A blank description keeps the ticket In progress and prompts the agent to fill it in."

    # game/story/rota_corporativo/estado_corporativo.rpy:104
    old "Procure o que falta (quem, quando, condição), o que tem duas leituras (\"rápida\") e o que briga com outra regra (bloqueio sem descrição x rotina das 72 h). Conflito se resolve com quem é dono da regra. Autoavaliação: quem age e sob qual condição; dados iniciais e resultado observável; o que não pode mudar ou deve ser recusado."
    new "Look for missing details (who, when, under what conditions), ambiguous wording (‘fast’) and conflicting rules (blocking empty descriptions vs. the 72-hour routine). Resolve conflicts with the rule owner. For your self-assessment, check who acts and under what conditions, the initial data and observable result, and what must stay the same or be rejected."

    # game/story/rota_corporativo/estado_corporativo.rpy:104
    old "Trocar o motor com o avião voando"
    new "Changing the Engine in Midair"

    # game/story/rota_corporativo/estado_corporativo.rpy:104
    old "O Compasso cresce ao lado do SGC, atrás de uma camada que traduz os dados, e assume uma função por vez. A trilha de auditoria é uma tabela só de inclusão: quem, perfil, quando, ação, valor anterior e novo. Pedido novo no meio do caminho: mostrar o impacto, combinar a prioridade e registrar o acordo."
    new "Compasso grows alongside SGC behind a layer that translates data, taking over one feature at a time. The audit trail is an append-only table with the actor, profile, time, action, old value and new value. If a new request comes in along the way, show the impact, agree on priorities and document the agreement."

    # game/story/rota_corporativo/estado_corporativo.rpy:104
    old "Regressão confirma que o que já funcionava continua funcionando, inclusive o que o Compasso só toca de leve. Perfil se testa pelo \"não\": cada um tenta o que não pode e recebe acesso negado, registrado na trilha. Botão escondido não é controle de acesso. Senha não fica em arquivo do repositório: vai para o cofre, é trocada e o caso é registrado sem procurar culpados."
    new "Regression tests check that existing features still work, even those Compasso barely touches. Test profiles with negative cases. Each profile tries a forbidden action, gets denied and leaves a record in the audit trail. Hiding a button doesn’t control access. Move passwords out of repository files and into a vault, rotate them and log the issue without assigning blame."

    # game/story/rota_corporativo/estado_corporativo.rpy:147
    old "Arqueologia do Legado"
    new "Legacy Archaeology"

    # game/story/rota_corporativo/estado_corporativo.rpy:147
    old "Entendeu o SGC antes de mudar e cruzou dados, código e pessoas de primeira."
    new "You understood SGC before changing it and cross-checked the data, the code and what users told you on your first try."

    # game/story/rota_corporativo/estado_corporativo.rpy:147
    old "Escuta que Pergunta"
    new "Listen and Ask"

    # game/story/rota_corporativo/estado_corporativo.rpy:147
    old "Acertou de primeira pelo menos 2 das 3 decisões da entrevista: episódio, palavra vaga e conflito."
    new "You got at least 2 of 3 interview decisions right on the first try. The incident, the vague word and the conflict."

    # game/story/rota_corporativo/estado_corporativo.rpy:147
    old "Inspeção em Dia"
    new "Inspection Complete"

    # game/story/rota_corporativo/estado_corporativo.rpy:147
    old "Achou de primeira pelo menos 2 dos 3 defeitos da inspeção e guardou o rascunho do requisito de reabertura."
    new "You spotted at least 2 of the 3 defects on your first try and saved a draft of the reopening requirement."

    # game/story/rota_corporativo/estado_corporativo.rpy:147
    old "Acordo Registrado"
    new "Agreement on Record"

    # game/story/rota_corporativo/estado_corporativo.rpy:147
    old "Negociou o pedido do WhatsApp até um acordo sem escolher atalho."
    new "You negotiated an agreement on the WhatsApp request without taking shortcuts."

    # game/story/rota_corporativo/estado_corporativo.rpy:147
    old "Troca com o Avião Voando"
    new "Midair Engine Swap"

    # game/story/rota_corporativo/estado_corporativo.rpy:147
    old "Escolheu de primeira o estrangulamento e a trilha de auditoria só de inclusão."
    new "You picked the Strangler Fig pattern and an append-only audit trail on your first try."

    # game/story/rota_corporativo/estado_corporativo.rpy:147
    old "Rede de Regressão"
    new "Regression Safety Net"

    # game/story/rota_corporativo/estado_corporativo.rpy:147
    old "Começou pelos testes de caracterização e montou a regressão certa de primeira."
    new "You started with characterization tests and picked the right regression tests on your first try."

    # game/story/rota_corporativo/estado_corporativo.rpy:147
    old "Guardião da Trilha"
    new "Guardian of the Audit Trail"

    # game/story/rota_corporativo/estado_corporativo.rpy:147
    old "Achou o defeito real no pull request e testou os perfis pelo lado do não."
    new "You found the real defect in the pull request and ran negative tests on the profiles."

    # game/story/rota_corporativo/estado_corporativo.rpy:147
    old "Janela Cumprida"
    new "Within the Window"

    # game/story/rota_corporativo/estado_corporativo.rpy:147
    old "Seguiu o critério de parada na janela de sábado, com a RFC ou o ensaio da carga bem preparados."
    new "You followed the stop criterion during Saturday’s change window and prepared the RFC or the load rehearsal thoroughly."

    # game/story/rota_corporativo/estado_corporativo.rpy:147
    old "Memória Viva"
    new "Living Memory"

    # game/story/rota_corporativo/estado_corporativo.rpy:147
    old "Propôs o wiki \"Causos do SGC\" e o Jorge aceitou gravar a memória do sistema."
    new "You proposed the ‘Tales of SGC’ wiki and Jorge agreed to record the system’s history."

    # game/story/rota_corporativo/estado_corporativo.rpy:237
    old "Conquista: {titulo}"
    new "Achievement: {titulo}"
