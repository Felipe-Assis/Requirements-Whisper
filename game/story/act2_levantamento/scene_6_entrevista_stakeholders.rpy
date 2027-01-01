# Nathalia contou que completou três respostas de cabeça.
default saude_pausa_nathalia = False

label scene_6_entrevista_stakeholders:
    # Emily está na sala com as doutoras; o resto da equipe pode receber mensagem.
    # As doutoras só viram contato no fim da cena.
    $ set_available("developer_ai", "developer_coding", "developer_management", "developer_project", "developer_quality", "developer_security", "developer_test")

    play music music_office_relaxed fadein 1.0
    call cidade_passagem("interno", "instituto") from _cv_sa_entrevista
    scene bg escritorio_medica
    show saude_entrevista
    with fade

    $ advance_minutes(5)
    "{i}No Instituto, uma secretária leva você e [NOME_DEVELOPER_REQUIREMENTS] até a sala das médicas: estantes cheias de pastas, duas mesas cobertas de papéis e uma janela que dá para o jardim.{/i}"
    "{i}Pouco depois, as médicas — suas stakeholders — chegam, com uma pilha de fichas e aquele olhar de quem já viveu muitos plantões.{/i}"
    $ advance_minutes(3)

    # A conversa é em volta da mesa: Emily longe, a Dra. Michelle no meio e a Dra. Nathalia
    # quase ao lado de quem joga.
    scene bg escritorio_medica_mesa
    show developer_requirements entrevista neutral at cafe_lugar
    show doutora_1 mesa neutral at cafe_lugar
    show doutora_2 mesa neutral at cafe_lugar
    with corte_de_plano

    developer_requirements "Doutoras, [player_name] acabou de entrar na nossa equipe de desenvolvimento. Hoje a gente veio mais pra ouvir vocês."
    $ advance_minutes(2)

    doutora_1 "Prazer! Olha, se preparem para ouvir, porque a gente já passou por muito sistema problemático aqui..." id scene_6_entrevista_stakeholders_82d7e283
    doutora_2 "Se tiver café eu fico mais calma, viu? (risos) Mas, falando sério, a rotina aqui é puxada. A gente precisa de alguma coisa que ajude de verdade."
    $ advance_minutes(2)

    "{i}Você abre o notebook com o roteiro da entrevista e o formulário de história clínica. É sua chance de ouvir com atenção e entender o que elas precisam.{/i}"

    # PRIMEIRA PERGUNTA: abrir pedindo um episódio concreto. Emily fala perto, só para quem joga;
    # quem responde à pergunta feita é a própria doutora.
    "{i}Enquanto as doutoras separam as fichas da pilha, [NOME_DEVELOPER_REQUIREMENTS] se inclina para perto de você.{/i}"
    hide doutora_1
    hide doutora_2
    show developer_requirements entrevista thinking at sa_entrevista_perto
    show screen leitura_papel(_("Falta descobrir"), _("Onde o sistema atrapalha.\nCom quem acontece.\nO que se perde."))
    with corte_com_gente
    menu (tipo="trabalho", questao="saude_d6_abertura", coluna=LEITURA_OPCOES):
        developer_requirements "(baixinho) Olha essas três coisas que a gente precisa descobrir. O que você perguntaria primeiro?"
        "O que mais atrapalha vocês no sistema?":
            $ decisao("saude_d6_abertura", False)
            call sa_volta_entrevista from _sa_volta_atrapalha
            $ cam25_foco(0.76, 0.36, 1.14)
            doutora_2 "Nossa, por onde eu começo? Ele trava, me pede login de novo... Tem dia que eu desisto e vou pro papel."
            "{i}Você anota \"trava e pede login\". Mas em que parte do atendimento? E o que ela perdeu?{/i}"
            $ cam25_sai(0)
        "Que função nova ajudaria mais no atendimento de vocês?":
            $ decisao("saude_d6_abertura", False)
            call sa_volta_entrevista from _sa_volta_funcao
            $ cam25_foco(0.49, 0.38, 1.18)
            doutora_1 "Exportar o relatório em PDF. Eu uso nas reuniões com a diretoria."
            "{i}Você anota o pedido, que já veio com a solução. O problema por trás dele ela não contou.{/i}"
            $ cam25_sai(0)
        "Como foi o último atendimento que ele atrapalhou?" (ajuda=True, orientacao=_("Um episódio recente mostra quem foi afetado, o que aconteceu e o prejuízo no atendimento. Isso revela a necessidade antes de sugerir funções ou telas.")):
            if decisao("saude_d6_abertura", True):
                $ add_friendship_point("doutora_2", 1)

    if not decisao_adequada("saude_d6_abertura"):
        call sa_caso_abertura from _sa_caso_abertura
    call sa_volta_entrevista from _sa_volta_abertura

    doutora_2 "Ih, semana passada mesmo! Eu tava no meio do plantão, preenchendo o histórico de saúde de um paciente, e o sistema travou."
    show doutora_1 mesa serious
    show doutora_2 mesa serious
    $ cam25_foco(0.76, 0.36, 1.14)
    doutora_2 "Perdi tudo! Aí tive que perguntar tudo de novo pra ele, coitado, com a sala de espera cheia!" id scene_6_entrevista_stakeholders_bc900623
    menu (tipo="conversa"):
        "[NOME_DOUTORA_2] para de falar."
        "(Esperar.)":
            $ saude_pausa_nathalia = True
            $ cam25_foco(0.76, 0.36, 1.18, t=2.0)
            call pausa_de_conversa from _pausa_nathalia
            doutora_2 "Tudo, não. Umas três respostas eu pus de cabeça. Ele já tava de pé, eu não ia segurar mais."
            $ cam25_foco(0.49, 0.38, 1.18)
            doutora_1 "Isso você não me contou."
            show doutora_2 mesa neutral
            doutora_2 "Tô contando agora."
            show doutora_1 mesa thinking
            doutora_1 "Me passa o nome dele depois. A gente confere no retorno."
            show doutora_2 mesa serious
            $ cam25_foco(0.76, 0.36, 1.14)
        "E o que mais atrapalhou nesse dia?":
            pass
    doutora_2 "E o sistema nem mostra quais campos são obrigatórios, você só descobre na hora de salvar."
    show doutora_1 mesa serious
    $ cam25_foco(0.49, 0.38, 1.20)
    doutora_1 "Comigo foi outra coisa. Saiu um dado de consumo errado no relatório da diretoria, e ninguém conseguiu me dizer quem tinha mexido no registro, nem quando."
    doutora_1 "Passei dois dias conferindo ficha de papel para acertar os números. Dois dias!" id scene_6_entrevista_stakeholders_d39dd2dd
    menu (tipo="conversa"):
        "[NOME_DOUTORA_1] olha para as fichas."
        "(Esperar.)":
            $ cam25_foco(0.49, 0.38, 1.24, t=2.0)
            call pausa_de_conversa from _pausa_michelle
            show doutora_1 mesa thinking
            doutora_1 "É isso. Pode perguntar."
        "(Seguir com a entrevista.)":
            pass
    $ advance_minutes(4)

    $ cam25_sai()
    show doutora_1 mesa thinking
    show developer_requirements entrevista enthusiastic
    if decisao_adequada("saude_d6_abertura"):
        developer_requirements "Viu como valeu a pena perguntar daquele dia? Agora a gente sabe onde o sistema atrapalhou, quem tava atendendo e até o que se perdeu."
    else:
        developer_requirements "Agora sim! Só de ouvir como foi aquele plantão, já dá pra anotar quem tava atendendo, onde o sistema atrapalhou e o que se perdeu."
    "{i}Você anota: salvar automaticamente durante o preenchimento, mostrar os campos obrigatórios antes de salvar, registrar quem alterou cada dado e quando.{/i}"

    "{i}Você aproveita e pede que contem também como é um dia comum.{/i}"
    show doutora_2 mesa neutral
    doutora_2 "Eu começo cadastrando quem chega. Às vezes a pessoa já veio antes e eu tenho que digitar tudo de novo: nome, data de nascimento, tudo."
    doutora_2 "Aí vou registrando a evolução, coloco os exames, vejo o que ficou pendente... E acompanho as tentativas de parar de fumar."
    show doutora_1 mesa neutral
    doutora_1 "Já eu uso mais os relatórios clínicos, nas reuniões com a diretoria e nas pesquisas. Preciso filtrar por estágio motivacional e por carga tabágica, e exportar em PDF ou Excel. Hoje, para exportar, é um sofrimento."
    $ advance_minutes(5)

    "{i}Enquanto vocês conversam, as doutoras trocam opiniões sobre o que é mais urgente no sistema.{/i}"
    doutora_1 "Mas, [NOME_DOUTORA_2], você acha mesmo que notificação é prioridade? Para mim, relatório e painel vêm primeiro. Sem os indicadores, como é que eu presto contas?"
    doutora_2 "Relatório é importante, doutora, eu sei. Mas sem aviso eu deixo passar coisa urgente no plantão! Exame, retorno, situação de risco, isso eu preciso saber rápido."
    show developer_requirements entrevista thinking
    developer_requirements "Pelo visto a gente vai ter que dar conta dos dois lados. O que você acha?"

    menu (tipo="negociacao"):
        "Sua opinião pode influenciar o foco dos requisitos."
        "Priorizar notificações, mas sem esquecer relatórios.":
            $ add_friendship_point("doutora_2", 1)
            $ add_friendship_point("doutora_1", 1)
            show developer_requirements entrevista enthusiastic
            developer_requirements "Boa. Vou anotar os avisos que fazem falta no plantão e os relatórios que a doutora leva pra diretoria."
        "Concordo com a [NOME_DOUTORA_1], relatórios bem feitos são essenciais.":
            $ add_friendship_point("doutora_1", 1)
            doutora_1 "Finalmente alguém me entende! Sem indicador clínico e sem relatório que eu possa personalizar, o sistema perde o sentido para mim. Eu tenho que prestar contas e publicar pesquisa." id scene_6_entrevista_stakeholders_98166f72
            doutora_2 "Só não me deixa de fora, hein? Eu preciso dos avisos de rotina!" id scene_6_entrevista_stakeholders_e1520e86
        "Concordo com a [NOME_DOUTORA_2], notificações são urgentes para o dia a dia.":
            $ add_friendship_point("doutora_2", 1)
            doutora_2 "Obrigada! Sem aviso a rotina não anda. Eu esqueço retorno, esqueço exame pendente..." id scene_6_entrevista_stakeholders_7868c7d4
            doutora_1 "Tudo bem, mas eu continuo precisando dos relatórios para validar os dados. Principalmente nas pesquisas." id scene_6_entrevista_stakeholders_397d37e4

    $ advance_minutes(4)

    # SEGUNDA RODADA: esclarecer uma palavra ambígua.
    "{i}Você retoma o cadastro com a [NOME_DOUTORA_2].{/i}"
    doutora_2 "No fim das contas, o que eu queria mesmo era um cadastro mais prático, sabe?"

    hide doutora_1
    hide doutora_2
    show developer_requirements entrevista thinking at sa_entrevista_perto
    show screen leitura_papel("[NOME_DOUTORA_2]", _("\"Um cadastro mais prático.\""))
    with corte_com_gente
    menu (tipo="trabalho", questao="saude_d6_ambiguidade", coluna=LEITURA_OPCOES):
        "O que você pergunta agora?"
        "O que mais toma tempo nesse cadastro?" (ajuda=True, orientacao=_("Perguntar pela tarefa que o cadastro precisa permitir transforma a palavra vaga prático em resultados observáveis, sem impor uma solução de interface.")):
            $ decisao("saude_d6_ambiguidade", True)
        "Com menos campos na tela já resolveria?":
            $ decisao("saude_d6_ambiguidade", False)
            call sa_volta_entrevista from _sa_volta_campos
            $ cam25_foco(0.76, 0.36, 1.14)
            doutora_2 "Qual você tiraria? O telefone eu uso quando alguém falta."
            "{i}Você ainda não sabe quais campos ela usa em cada atendimento.{/i}"
            $ cam25_sai(0)
        "Prático como? Mais moderno e bonito?":
            $ decisao("saude_d6_ambiguidade", False)
            call sa_volta_entrevista from _sa_volta_bonito
            $ cam25_foco(0.76, 0.36, 1.14)
            doutora_2 "Bonito é sempre bom, né? Mas não é a cor da tela que me atrasa."
            "{i}No caderno agora tem três palavras: prático, moderno, bonito. Cada pessoa da equipe vai entender de um jeito.{/i}"
            $ cam25_sai(0)

    if not decisao_adequada("saude_d6_ambiguidade"):
        call sa_caso_pratico from _sa_caso_pratico
    call sa_volta_entrevista from _sa_volta_pratico

    doutora_2 "Eu queria parar de digitar de novo o que o sistema já tem das outras visitas. O endereço podia vir pelo CEP. E os campos obrigatórios eu quero ver marcados antes de clicar em salvar, não depois!"
    doutora_1 "E o sistema tinha que avisar quando o CPF já está cadastrado. Hoje tem paciente duplicado, com o histórico dividido em duas fichas."
    show developer_requirements entrevista positive
    developer_requirements "Pronto, agora \"prático\" virou coisa que dá pra conferir: aproveitar os dados que já existem, puxar o endereço pelo CEP, mostrar os campos obrigatórios e avisar do CPF duplicado."
    $ advance_minutes(4)

    "{i}Você consulta o questionário clínico para aproveitar o tempo que resta.{/i}"

    menu (tipo="trabalho"):
        "O que mais você quer entender?"
        "Como lidam com histórico de saúde, comorbidades e psiquiatria?":
            doutora_1 "É difícil manter tudo em dia. O sistema podia sugerir o preenchimento com base nas consultas passadas, e aceitar exame digitalizado. E a parte das comorbidades psiquiátricas, das escalas HAD e AUDIT, ainda é quase toda na mão."
            doutora_2 "É, muita coisa a gente ainda anota no papel, e depois eu tenho que digitar. Ia ser ótimo poder anexar arquivo e ver a data da última atualização do histórico."
        "E quando vocês perguntam sobre álcool, cigarro e outras substâncias, o que costuma dar problema?":
            doutora_2 "Tem, sim. Eu preciso de um alerta quando o paciente tá em risco por álcool ou outras drogas. E de campo pra anotar a frequência, a quantidade e as tentativas de parar."
            doutora_1 "E para mim seria útil um gráfico da evolução do consumo, para ver quem está conseguindo reduzir e quem já parou de fumar."

    $ advance_minutes(8)

    "{i}Você faz perguntas finais sobre escalas automáticas (HAD, AUDIT, Fagerström), integração com o app, backups e acompanhamento dos pacientes ao longo do tempo.{/i}"
    doutora_2 "A escala HAD é essencial no acompanhamento. Se desse pra aplicar e já calcular direto no sistema, ia economizar um tempão!"
    doutora_1 "O cálculo da carga tabágica também é prioridade, tinha que ser automático. Outra coisa: muito paciente já usa um app, o Adeus Cigarro. Eu queria uma integração, para puxar os dados de recaída e de consumo."
    doutora_2 "E backup frequente, pelo amor de Deus! Perder tudo no meio do plantão de novo, ninguém merece."
    doutora_1 "E, no acompanhamento, um painel com a evolução dos principais indicadores de cada paciente. Isso ia facilitar muito."

    show developer_requirements entrevista enthusiastic
    developer_requirements "Muito bom! A gente podia ter saído daqui só com uma lista de pedidos, e saiu com casos de verdade. Agora é organizar isso tudo pra próxima etapa."
    $ advance_minutes(5)

    hide doutora_1
    hide doutora_2
    show doutora_1 neutral at center_zoom
    show doutora_2 neutral at right_zoom
    with corte_com_gente
    "{i}Ao final, as doutoras se levantam e pegam o celular.{/i}"
    doutora_1 "Qualquer dúvida, me chama pelo app. Prefiro resolver direto com quem está fazendo o sistema." id scene_6_entrevista_stakeholders_1bc1ceab
    show doutora_2 positive
    doutora_2 "Pode contar comigo também, viu? Ah, e se der, deixa a tela inicial verdinha? Combina com saúde. (risos)"
    $ add_contact("doutora_1")
    $ add_contact("doutora_2")
    hide developer_requirements
    hide doutora_1
    hide doutora_2
    with dissolve

    scene
    $ renpy.show("bg fachada_instituto_" + time_period(), what=cenario_cobrir(cenario_fachada("instituto")))
    with fade
    $ advance_minutes(20)
    "{i}[NOME_DEVELOPER_REQUIREMENTS] segue na frente, para outra reunião. Vocês combinam de se encontrar no escritório.{/i}"
    "{i}Na volta pelo campus, você para num banco da praça e relê as anotações. A entrevista rendeu mais do que o roteiro previa, e quase tudo de importante veio das histórias que elas contaram.{/i}"
    $ registrar("saude_reg_entrevista")
    "{i}Você marca os pontos principais no notebook antes de chegar.{/i}"

    return

# Emily fala perto, só para quem joga, e as médicas saem do quadro.
label sa_perto_entrevista:
    $ cam25_sai(0)
    hide doutora_1
    hide doutora_2
    hide developer_requirements
    show developer_requirements entrevista thinking at sa_entrevista_perto
    return

# Emily volta ao lugar dela na mesa, e as médicas voltam ao quadro.
label sa_volta_entrevista:
    hide screen leitura_papel
    # Sem o hide, ela herdaria o espelho de sa_entrevista_perto.
    hide developer_requirements
    show developer_requirements entrevista neutral at cafe_lugar
    show doutora_1 mesa neutral at cafe_lugar
    show doutora_2 mesa neutral at cafe_lugar
    with corte_com_gente
    return


# Os casos de quem errou a primeira. Quem erra o caso ouve o porquê e responde de novo.
label sa_caso_abertura:
    $ leitura_enganos = []
    "{i}As duas se voltam para a pilha de fichas. [NOME_DEVELOPER_REQUIREMENTS] se inclina de novo e propõe um exemplo.{/i}"
    call sa_perto_entrevista from _sa_perto_abertura
    show screen leitura_papel(_("Faz de conta que responderam assim"), _("\"Ah, esse sistema vive travando. Um tormento, viu?\""))
    with corte_com_gente

label sa_caso_abertura.pergunta:
    menu (tipo="trabalho", questao="saude_d6_abertura", coluna=LEITURA_OPCOES):
        developer_requirements "(baixinho) O que dá pra escrever no caderno só com isso?"
        "A hora da consulta em que ele trava.":
            if leitura_errar("hora"):
                jump sa_caso_abertura.outra_vez
            developer_requirements "(baixinho) Tem aí em que hora aconteceu? Eu só ouvi que vive travando."
            jump sa_caso_abertura.pergunta
        "O pedaço da ficha que se perde.":
            if leitura_errar("ficha"):
                jump sa_caso_abertura.outra_vez
            developer_requirements "(baixinho) Pode ser que se perca. Só que ninguém contou."
            jump sa_caso_abertura.pergunta
        "Quanto o travamento incomoda." (ajuda=True, orientacao=_("A resposta só diz que o sistema trava e incomoda. A hora, a pessoa e o campo perdido ninguém contou ainda, e é isso que a próxima pergunta precisa trazer.")):
            $ leitura_certo()
    developer_requirements "(baixinho) Pois é. Pergunta como foi da última vez que travou. Vamos ver se ela conta em que momento foi, com quem e o que se perdeu."
    "{i}Você pergunta pelo último atendimento que o sistema atrapalhou.{/i}"
    return

label sa_caso_abertura.outra_vez:
    if leitura_dica():
        developer_requirements "(baixinho) Procura no papel uma hora, uma pessoa ou um campo da ficha. Achou algum?"
    else:
        call leitura_lembrar from _sa_caso_abertura_lembrar
    jump sa_caso_abertura.pergunta

label sa_caso_pratico:
    $ leitura_enganos = []
    "{i}A [NOME_DOUTORA_1] mostra uma ficha à colega, e [NOME_DEVELOPER_REQUIREMENTS] aproveita.{/i}"
    call sa_perto_entrevista from _sa_perto_pratico
    show screen leitura_papel(_("Dois jeitos de ler \"prático\""), _("Quem desenha: tirou o telefone da ficha.\nQuem programa: pôs o endereço pelo CEP."))
    with corte_com_gente

label sa_caso_pratico.pergunta:
    menu (tipo="trabalho", questao="saude_d6_ambiguidade", coluna=LEITURA_OPCOES):
        developer_requirements "(baixinho) Faz de conta que a equipe já saiu fazendo. Como a gente descobre se alguém acertou?"
        "Perguntando qual dos dois ela prefere.":
            if leitura_errar("escolher"):
                jump sa_caso_pratico.outra_vez
            developer_requirements "(baixinho) Aí ela escolhe entre dois palpites nossos. E se for uma terceira coisa?"
            jump sa_caso_pratico.pergunta
        "Vendo onde ela perde tempo na ficha." (ajuda=True, orientacao=_("As duas mudanças são palpites da equipe. Ver onde a médica perde tempo na ficha mostra o que ela queria dizer com essa palavra.")):
            $ leitura_certo()
        "Juntando as duas mudanças na tela.":
            if leitura_errar("juntar"):
                jump sa_caso_pratico.outra_vez
            developer_requirements "(baixinho) E lá se vai o telefone, sem ninguém ter pedido."
            jump sa_caso_pratico.pergunta
    developer_requirements "(baixinho) Então pergunta isso pra ela."
    "{i}Você pergunta o que mais toma tempo no cadastro.{/i}"
    return

label sa_caso_pratico.outra_vez:
    if leitura_dica():
        developer_requirements "(baixinho) Foi a gente que pensou nessas duas mudanças, lembra? Quem é que pode contar o que atrasa o cadastro?"
    else:
        call leitura_lembrar from _sa_caso_pratico_lembrar
    jump sa_caso_pratico.pergunta
