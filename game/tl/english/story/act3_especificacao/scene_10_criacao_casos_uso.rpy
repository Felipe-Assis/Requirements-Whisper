# TODO: Translation updated at 2026-06-06 18:51

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:11
translate english scene_10_criacao_casos_uso_b1a53850:

    # "{i}Você ouve as teclas e sente o cheiro de café passado na hora.{/i}"
    "{i}Você ouve as teclas e sente o cheiro de café passado na hora.{/i}"

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:16
translate english scene_10_criacao_casos_uso_f4251f29:

    # developer_requirements "Bom dia! Vamos começar pelo que acontece mais? Pensa em quem tá chegando pra atender: o que essa pessoa faz primeiro no sistema?"
    developer_requirements "Bom dia! Vamos começar pelo que acontece mais? Pensa em quem tá chegando pra atender: o que essa pessoa faz primeiro no sistema?"

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:19
translate english scene_10_criacao_casos_uso_f329e3f2:

    # "{i}Você senta ao lado de [NOME_DEVELOPER_REQUIREMENTS] e abre o notebook. Juntos, começam a mapear os passos do cadastro de pacientes, histórico de saúde e registro de atendimentos.{/i}"
    "{i}Você senta ao lado de [NOME_DEVELOPER_REQUIREMENTS] e abre o notebook. Juntos, começam a mapear os passos do cadastro de pacientes, histórico de saúde e registro de atendimentos.{/i}"

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:22
translate english scene_10_criacao_casos_uso_a6e8d40a:

    # developer_requirements "Vamos pelo UC1, Cadastro de Paciente. Que dados entram? Nome, idade, endereço, profissão, escolaridade, telefone, por aí vai."
    developer_requirements "Vamos pelo UC1, Cadastro de Paciente. Que dados entram? Nome, idade, endereço, profissão, escolaridade, telefone, por aí vai."

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:23
translate english scene_10_criacao_casos_uso_423e1e1d:

    # developer_requirements "Os campos obrigatórios têm que aparecer destacados. E se a pessoa já tem ficha, o sistema puxa o que já sabe, pra ninguém digitar de novo."
    developer_requirements "Os campos obrigatórios têm que aparecer destacados. E se a pessoa já tem ficha, o sistema puxa o que já sabe, pra ninguém digitar de novo."

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:27
translate english scene_10_criacao_casos_uso_e1d83fb3:

    # "{i}Vocês discutem o fluxo principal: profissional logado, acessa 'Novo Paciente', preenche formulário, salva, sistema armazena e confirma. Também anotam exceções: e se faltar conexão? E se faltar campo obrigatório?{/i}"
    "{i}Vocês discutem o fluxo principal: profissional logado, acessa 'Novo Paciente', preenche formulário, salva, sistema armazena e confirma. Também anotam exceções: e se faltar conexão? E se faltar campo obrigatório?{/i}"

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:30
translate english scene_10_criacao_casos_uso_d67aa784:

    # developer_requirements "Agora o UC2, registro do histórico de saúde. O profissional entra no prontuário e preenche tratamento em andamento, medicamento, gravidez, essas coisas. E tem que dar pra atualizar em toda consulta."
    developer_requirements "Agora o UC2, registro do histórico de saúde. O profissional entra no prontuário e preenche tratamento em andamento, medicamento, gravidez, essas coisas. E tem que dar pra atualizar em toda consulta."

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:33
translate english scene_10_criacao_casos_uso_4a5eaa61:

    # "{i}Vocês já visualizam os próximos casos de uso essenciais: registro de comorbidades clínicas (UC3), psiquiátricas (UC4), uso de substâncias (UC6, UC7), escalas HAD, AUDIT e Fagerström.{/i}"
    "{i}Vocês já visualizam os próximos casos de uso essenciais: registro de comorbidades clínicas (UC3), psiquiátricas (UC4), uso de substâncias (UC6, UC7), escalas HAD, AUDIT e Fagerström.{/i}"

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:36
translate english scene_10_criacao_casos_uso_c098a72a:

    # developer_requirements "Um detalhe importante: na escala HAD, que é o UC5, o sistema tem que calcular o resultado sozinho, o de ansiedade e o de depressão. E tem que dar pra salvar pela metade, se o paciente não terminar de primeira."
    developer_requirements "Um detalhe importante: na escala HAD, que é o UC5, o sistema tem que calcular o resultado sozinho, o de ansiedade e o de depressão. E tem que dar pra salvar pela metade, se o paciente não terminar de primeira."

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:40
translate english scene_10_criacao_casos_uso_63ff2e81:

    # "{i}Durante o mapeamento do fluxo de registro de exames, surge uma dúvida técnica sobre dependências entre módulos.{/i}"
    "{i}Durante o mapeamento do fluxo de registro de exames, surge uma dúvida técnica sobre dependências entre módulos.{/i}"

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:41
translate english scene_10_criacao_casos_uso_f8a1a4f0:

    # "{i}Você decide enviar uma mensagem rápida para [NOME_DEVELOPER_PROJECT], conhecido por ser direto e eficiente, pedindo uma revisão do diagrama de entidades.{/i}"
    "{i}Você decide enviar uma mensagem rápida para [NOME_DEVELOPER_PROJECT], conhecido por ser direto e eficiente, pedindo uma revisão do diagrama de entidades.{/i}"

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:44
translate english scene_10_criacao_casos_uso_9e6fbfed:

    # developer_project "(mensagem pelo chat) Vi seu diagrama. Só cuidado para não criar dependência circular entre módulos de pacientes, exames e acompanhamento. Melhor separar a persistência de dados da lógica de negócios."
    developer_project "(mensagem pelo chat) Vi seu diagrama. Só cuidado para não criar dependência circular entre módulos de pacientes, exames e acompanhamento. Melhor separar a persistência de dados da lógica de negócios."

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:46
translate english scene_10_criacao_casos_uso_3e1913df:

    # developer_requirements "Boa, [NOME_DEVELOPER_PROJECT]. Assim dá pra mexer na regra sem ter que mexer em como os dados são guardados."
    developer_requirements "Boa, [NOME_DEVELOPER_PROJECT]. Assim dá pra mexer na regra sem ter que mexer em como os dados são guardados."

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:52
translate english scene_10_criacao_casos_uso_df600a74:

    # developer_ai "E se a gente usasse esses dados pra disparar alerta sozinho? Dá pra ir juntando como cada paciente evolui, e lá na frente a IA sugere uma intervenção, monta um relatório..."
    developer_ai "E se a gente usasse esses dados pra disparar alerta sozinho? Dá pra ir juntando como cada paciente evolui, e lá na frente a IA sugere uma intervenção, monta um relatório..."

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:54
translate english scene_10_criacao_casos_uso_8eecc5a4:

    # developer_test "Já quero ver isso rodando com teste automatizado! Só detalha bem os fluxos alternativos e as exceções. Faltou um campo, caiu a conexão, e aí, o que acontece? É disso que eu faço teste."
    developer_test "Já quero ver isso rodando com teste automatizado! Só detalha bem os fluxos alternativos e as exceções. Faltou um campo, caiu a conexão, e aí, o que acontece? É disso que eu faço teste."

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:62
translate english scene_10_criacao_casos_uso_cbc9d2fc:

    # developer_requirements "Deixa comigo, [NOME_DEVELOPER_TEST]! Eu separo os fluxos alternativos e as exceções e te passo pra revisar."
    developer_requirements "Deixa comigo, [NOME_DEVELOPER_TEST]! Eu separo os fluxos alternativos e as exceções e te passo pra revisar."

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:66
translate english scene_10_criacao_casos_uso_371b87d2:

    # "{i}Após algumas horas intensas, vocês decidem fazer uma pausa para alongar e conversar.{/i}"
    "{i}Após algumas horas intensas, vocês decidem fazer uma pausa para alongar e conversar.{/i}"

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:72
translate english scene_10_criacao_casos_uso_25410a8c:

    # developer_requirements "Já vi sistema em que ninguém pensou no fluxo alternativo. O paciente esquecia o CPF e o cadastro travava inteiro! Desde então eu reviso com quem usa antes de fechar caso de uso."
    developer_requirements "Já vi sistema em que ninguém pensou no fluxo alternativo. O paciente esquecia o CPF e o cadastro travava inteiro! Desde então eu reviso com quem usa antes de fechar caso de uso."

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:75
translate english scene_10_criacao_casos_uso_9827dded:

    # developer_requirements "O que ajuda é jogar limpo com o time e comemorar as entregas pequenas também. E ir trocando de tarefa quando dá, pra ninguém ficar com peso demais."
    developer_requirements "O que ajuda é jogar limpo com o time e comemorar as entregas pequenas também. E ir trocando de tarefa quando dá, pra ninguém ficar com peso demais."

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:78
translate english scene_10_criacao_casos_uso_5ac71608:

    # developer_requirements "Que legal ouvir isso! Eu uso a teoria todo dia, ainda mais quando tenho que explicar pros stakeholders por que a gente decidiu alguma coisa."
    developer_requirements "Que legal ouvir isso! Eu uso a teoria todo dia, ainda mais quando tenho que explicar pros stakeholders por que a gente decidiu alguma coisa."

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:84
translate english scene_10_criacao_casos_uso_8fde23fd:

    # developer_quality "(mensagem pelo chat) Quando terminar, me manda esses casos de uso? Quero revisar antes de a gente documentar tudo. Ah, e capricha nos fluxos alternativos e nas exceções!"
    developer_quality "(mensagem pelo chat) Quando terminar, me manda esses casos de uso? Quero revisar antes de a gente documentar tudo. Ah, e capricha nos fluxos alternativos e nas exceções!"

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:86
translate english scene_10_criacao_casos_uso_55b8d95c:

    # developer_requirements "Que bom que ela vai ler também. Às vezes a gente escreve pensando num caminho só e nem percebe."
    developer_requirements "Que bom que ela vai ler também. Às vezes a gente escreve pensando num caminho só e nem percebe."

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:95
translate english scene_10_criacao_casos_uso_46186512:

    # "{i}Você salva o rascunho com cadastro, histórico, comorbidades, escalas e acompanhamento. A integração fica para discutir.{/i}"
    "{i}Você salva o rascunho com cadastro, histórico, comorbidades, escalas e acompanhamento. A integração fica para discutir.{/i}"

# game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:96
translate english scene_10_criacao_casos_uso_d955d62a:

    # "{i}As colaborações estão fluindo cada vez melhor e, a cada etapa, o sistema vai ganhando forma nos detalhes.{/i}"
    "{i}As colaborações estão fluindo cada vez melhor e, a cada etapa, o sistema vai ganhando forma nos detalhes.{/i}"

translate english strings:

    # game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:68
    old "Durante a pausa, sobre o que você quer conversar com [NOME_DEVELOPER_REQUIREMENTS]?"
    new "Durante a pausa, sobre o que você quer conversar com [NOME_DEVELOPER_REQUIREMENTS]?"

    # game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:68
    old "Pergunto sobre desafios enfrentados em projetos antigos."
    new "Pergunto sobre desafios enfrentados em projetos antigos."

    # game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:68
    old "Pergunto como manter o time motivado em tarefas repetitivas."
    new "Pergunto como manter o time motivado em tarefas repetitivas."

    # game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy:68
    old "Falo sobre como a universidade está ajudando no trabalho."
    new "Falo sobre como a universidade está ajudando no trabalho."

