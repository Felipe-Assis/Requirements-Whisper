label scene_10_criacao_casos_uso:
    # Emily, Lucas e César passam pela mesa; Heitor e Daiana falam pelo chat.
    $ set_available("developer_coding", "developer_management", "developer_project", "developer_quality", "developer_security")

    $ set_time(8, 25)
    call cidade_trajeto("republica", "predio_projeto", hora=(9, 10)) from _cv_sa_quinta
    $ set_time(9, 10)
    play music music_office_concentrated_1 fadein 1.0
    scene bg escritorio_interior_manha_ocupado
    with fade

    $ advance_minutes(8)
    if (agenda_estado(3, criar=False) or {}).get("realizadas", {}).get("terca") == "grupo":
        "{i}Quinta-feira da semana 3. Depois do grupo de estudos de terça, você volta ao escritório. Hoje a equipe vai escrever os casos de uso e revisar a especificação.{/i}"
    else:
        "{i}Quinta-feira da semana 3. Você chega cedo ao escritório para escrever os primeiros casos de uso e revisar a especificação com a equipe.{/i}"
    "{i}Você ouve as teclas e sente o cheiro de café passado na hora.{/i}"
    with dissolve

    show developer_requirements thinking at sa_lugar(left_zoom)
    developer_requirements "Bom dia! Vamos começar pelo que acontece mais? Pensa em quem tá chegando pra atender: o que essa pessoa faz primeiro no sistema?" id scene_10_criacao_casos_uso_f4251f29
    $ advance_minutes(3)

    # Caça à ambiguidade: o rascunho de requisito que saiu da entrevista.
    developer_requirements "Antes, dá uma olhada nesse rascunho que eu fiz com as anotações da entrevista. Se eu deixar uma palavra vaga aqui, como é que a gente vai saber o que escrever no caso de uso?"
    call amb_atividade("saude_amb_historico") from _amb_s10
    show developer_requirements positive at sa_lugar(left_zoom)
    developer_requirements "Agora dá pra testar cada pedaço. Os 3 minutos são proposta nossa, a gente confirma com a [NOME_DOUTORA_2] antes de fechar."
    $ advance_minutes(7)

    "{i}Você senta ao lado de [NOME_DEVELOPER_REQUIREMENTS] e abre o notebook. Juntos, começam a mapear os passos do cadastro de pacientes, histórico de saúde e registro de atendimentos.{/i}"

    # O notebook já está na bancada deste plano.
    scene bg escritorio_manha_bancada
    show developer_requirements mesa positive at sa_lugar(left_zoom)
    with corte_com_gente
    $ cam25_foco(0.42, 0.34, 1.12)
    developer_requirements "Vamos pelo UC1, Cadastro de Paciente. Que dados entram? Nome, idade, endereço, profissão, escolaridade, telefone, por aí vai."
    developer_requirements "Os campos obrigatórios têm que aparecer destacados. E se a pessoa já tem ficha, o sistema puxa o que já sabe, pra ninguém digitar de novo." id scene_10_criacao_casos_uso_423e1e1d
    $ cam25_sai()
    $ advance_minutes(7)

    "{i}Vocês discutem o fluxo principal: profissional logado, acessa 'Novo Paciente', preenche formulário, salva, sistema armazena e confirma. Também anotam exceções: e se faltar conexão? E se faltar campo obrigatório?{/i}"

    show developer_requirements mesa neutral
    developer_requirements "Agora o UC2, registro do histórico de saúde. O profissional entra no prontuário e preenche tratamento em andamento, medicamento, gravidez, essas coisas. E tem que dar pra atualizar em toda consulta." id scene_10_criacao_casos_uso_d67aa784
    $ advance_minutes(6)

    "{i}Vocês já visualizam os próximos casos de uso essenciais: registro de comorbidades clínicas (UC3), psiquiátricas (UC4), uso de substâncias (UC6, UC7), escalas HAD, AUDIT e Fagerström.{/i}"

    show developer_requirements mesa enthusiastic
    developer_requirements "Um detalhe importante: na escala HAD, que é o UC5, o sistema tem que calcular o resultado sozinho, o de ansiedade e o de depressão. E tem que dar pra salvar pela metade, se o paciente não terminar de primeira." id scene_10_criacao_casos_uso_c098a72a

    # Interação via notebook com developer_project
    $ advance_minutes(3)
    "{i}Durante o mapeamento do fluxo de registro de exames, surge uma dúvida técnica sobre dependências entre módulos.{/i}"
    "{i}Você decide enviar uma mensagem rápida para [NOME_DEVELOPER_PROJECT], conhecido por ser direto e eficiente, pedindo uma revisão do diagrama de entidades.{/i}"
    $ papo_responder("developer_project", "sa_s3_diagrama:eu", _("Heitor, você pode olhar meu diagrama de entidades? Fiquei na dúvida nas dependências entre os módulos."))

    call mensagem_recebida_entrada("developer_project") from _feedback_scene_10_criacao_casos_uso_51
    show developer_project portrait at retrato_remoto
    developer_project "(mensagem pelo chat) Vi seu diagrama. Só cuidado para não criar dependência circular entre módulos de pacientes, exames e acompanhamento. Melhor separar a persistência de dados da lógica de negócios." id scene_10_criacao_casos_uso_9e6fbfed
    $ papo_guardar("developer_project", "sa_s3_diagrama")
    hide developer_project
    show developer_requirements mesa neutral
    developer_requirements "Boa, [NOME_DEVELOPER_PROJECT]. Assim dá pra mexer na regra sem ter que mexer em como os dados são guardados."
    $ advance_minutes(2)

    # Entrada de developer_ai (presencial, curioso)
    show developer_ai positive at sa_lugar(right_zoom)
    with dissolve
    $ cam25_foco(0.76, 0.34, 1.16)
    developer_ai "E se a gente usasse esses dados pra disparar alerta sozinho? Dá pra ir juntando como cada paciente evolui, e lá na frente a IA sugere uma intervenção, monta um relatório..." id scene_10_criacao_casos_uso_df600a74
    show developer_requirements mesa enthusiastic
    $ cam25_foco(0.33, 0.34, 1.14)
    developer_requirements "Ia ser incrível! Mas primeiro o básico tem que funcionar. Vou anotar como caso de uso desejável, junto com a integração com o Adeus Cigarro e os indicadores automáticos."
    hide developer_ai
    $ advance_minutes(2)

    # Entrada de developer_test, animando o clima
    show developer_test enthusiastic at sa_lugar(right_zoom2)
    with dissolve
    $ cam25_sai()
    developer_test "Já quero ver isso rodando com teste automatizado! Só detalha bem os fluxos alternativos e as exceções. Faltou um campo, caiu a conexão, e aí, o que acontece? É disso que eu faço teste." id scene_10_criacao_casos_uso_8eecc5a4
    show developer_requirements mesa thinking
    developer_requirements "Deixa comigo, [NOME_DEVELOPER_TEST]! Eu separo os fluxos alternativos e as exceções e te passo pra revisar." id scene_10_criacao_casos_uso_cbc9d2fc
    hide developer_test

    $ advance_minutes(110)
    "{i}Após algumas horas intensas, vocês decidem fazer uma pausa para alongar e conversar.{/i}"
    show developer_requirements mesa neutral
    menu (tipo="conversa"):
        "Durante a pausa, sobre o que você quer conversar com [NOME_DEVELOPER_REQUIREMENTS]?"
        "Pergunto sobre desafios enfrentados em projetos antigos.":
            show developer_requirements mesa serious
            developer_requirements "Já vi sistema em que ninguém pensou no fluxo alternativo. O paciente esquecia o CPF e o cadastro travava inteiro! Desde então eu reviso com quem usa antes de fechar caso de uso." id scene_10_criacao_casos_uso_25410a8c
        "Pergunto como manter o time motivado em tarefas repetitivas.":
            show developer_requirements mesa thinking
            developer_requirements "O que ajuda é jogar limpo com o time e comemorar as entregas pequenas também. E ir trocando de tarefa quando dá, pra ninguém ficar com peso demais." id scene_10_criacao_casos_uso_9827dded
        "Falo sobre como a universidade está ajudando no trabalho.":
            show developer_requirements mesa positive
            developer_requirements "Que legal ouvir isso! Eu uso a teoria todo dia, ainda mais quando tenho que explicar pros stakeholders por que a gente decidiu alguma coisa." id scene_10_criacao_casos_uso_5ac71608
        "Contar o que vi na recepção do ambulatório: um paciente sem CPF, anotado num papel" (tipo="pista") if pista_tem("saude_p_cpf"):
            $ pista_usar("saude_p_cpf")
            show developer_requirements mesa serious
            if sa_balcao_ponto:
                developer_requirements "Então o nome dele ficou lá no papel, mas se a gente for procurar no sistema, não acha. Já vi um cadastro inteiro travar por causa de um caso assim."
            else:
                developer_requirements "Num papel? E se a médica procurar o paciente no sistema, como é que ela acha? Já vi um cadastro inteiro travar porque ninguém previu o que fazer sem o CPF."
            developer_requirements "Vamos escrever agora: fluxo alternativo do UC1, paciente sem documento. Faz um cadastro provisório com nome, data de nascimento e nome da mãe. O CPF fica pendente, e o sistema lembra na próxima visita."
            "{i}O UC1 ganha o fluxo alternativo FA1, com o passo onde começa e como termina. Ao lado, você anota a origem: observação na recepção.{/i}"
            $ add_friendship_point("developer_requirements", 0.5)
    $ advance_minutes(4)

    # Recebe uma mensagem de developer_quality sugerindo revisão futura
    $ rw_audio_sfx("cell_vibration_message", 1.0)
    show developer_quality portrait at retrato_remoto
    developer_quality "(mensagem pelo chat) Quando terminar, me manda esses casos de uso? Quero revisar antes de a gente documentar tudo. Ah, e capricha nos fluxos alternativos e nas exceções!" id scene_10_criacao_casos_uso_8fde23fd
    $ papo_guardar("grupo_saude", "sa_s3_revisao", "developer_quality")
    stop sound fadeout .015
    hide developer_quality
    show developer_requirements mesa enthusiastic
    $ cam25_foco(0.35, 0.32, 1.18, t=4.0)
    developer_requirements "Que bom que ela vai ler também. Às vezes a gente escreve pensando num caminho só e nem percebe."
    $ cam25_sai(0)

    hide developer_requirements

    play music music_office_relaxed fadein 1.5
    scene bg escritorio_interior_tarde_ocupado
    with dissolve
    $ advance_minutes(15)
    "{i}Você salva o rascunho com cadastro, histórico, comorbidades, escalas e acompanhamento. A integração fica para discutir.{/i}"
    "{i}O rascunho já tem as observações da equipe. Agora falta aquela última leitura dos casos de uso que vocês combinaram pelo chat.{/i}" id scene_10_criacao_casos_uso_d955d62a
    $ registrar("saude_reg_casos_uso")
    call joice_cel_sa_s3 from _jc_gancho_sa_s3

    return
