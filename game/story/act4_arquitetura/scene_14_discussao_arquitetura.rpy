# Acordo da negociação de escopo (integração com o app Adeus Cigarro):
# "base_primeiro" ou "investigar_agora". Lido em scene_16 e scene_21.
default s14_acordo_escopo = ""

label scene_14_discussao_arquitetura:
    $ set_available("developer_management", "developer_requirements", "developer_quality", "developer_security")

    scene bg escritorio_interior_manha_ocupado
    $ quadro_cena_mostrar("s14", "inicio")
    with fade

    $ set_time(9, 0)
    $ advance_minutes(10)
    "{i}Na segunda-feira que abre a semana 4, a equipe se reúne no escritório para desenhar a arquitetura do sistema. No quadro branco já aparecem as primeiras caixas.{/i}" id scene_14_discussao_arquitetura_8670431f

    # Junto do quadro: três distâncias entre a parede e as mesas.
    scene bg escritorio_manha_quadro
    $ quadro_cena_mostrar("s14", "inicio")
    show developer_project serious at sa_lugar(left_zoom)
    show developer_coding serious at sa_lugar(right_zoom)
    with corte_de_plano

    $ cam25_foco(0.38, 0.32, 1.14)
    developer_project "Hoje a gente define a arquitetura base do sistema. O que a gente escolher agora fica difícil de mudar depois, então nada de pressa." id scene_14_discussao_arquitetura_62f4b182
    $ cam25_sai()
    $ advance_minutes(2)

    show developer_coding neutral at sa_lugar(right_zoom)
    developer_coding "O que me preocupa é a gente abrir esse código daqui a um ano e não conseguir mexer sem derrubar tudo. Se tá na moda, pra mim tanto faz. Tem que ficar de pé e dar pra entender." id scene_14_discussao_arquitetura_cdbef196

    show developer_test enthusiastic at sa_lugar(center_zoom)
    with dissolve
    developer_test "Pra testar, quanto mais modular e desacoplado, melhor! Eu automatizo cada pedaço e acho o bug mais rápido." id scene_14_discussao_arquitetura_cd9d83ae
    play sound "audio/effects/feedback_positive.ogg"
    if energia_cansaco():
        developer_test "(baixinho) Tá com cara de sono. Pega um café, que essa discussão vai longe."

    $ advance_minutes(4)
    $ quadro_cena_mostrar("s14", "caixas")
    "{i}A conversa esquenta. No quadro, caixas e setas ligam cadastro, prontuário, escalas e relatórios, enquanto os argumentos se multiplicam.{/i}"

    window hide
    pause 1.0
    window show

    # Discussão sobre modelagem de banco de dados
    show developer_project thinking at sa_lugar(left_zoom)
    developer_project "Falando em banco, eu começaria pelas tabelas principais: paciente, atendimento, exame, histórico clínico, tentativa de parada e escala tabágica." id scene_14_discussao_arquitetura_5a339e4d
    show developer_coding serious at sa_lugar(right_zoom)
    developer_coding "Concordo. Paciente e atendimento é um-para-muitos, e o exame aponta pros dois. As tabelas de escala a gente normaliza, pra facilitar na hora de juntar os números." id scene_14_discussao_arquitetura_56f71976

    show developer_test confident at sa_lugar(center_zoom)
    developer_test "Cada registro de evolução pode apontar pra um exame ou pra uma tentativa de parada. Ah, e log de alteração tem que ter tabela própria! Senão, como é que eu rastreio quem mexeu?" id scene_14_discussao_arquitetura_82143ab0
    show developer_ai concentrated at sa_lugar(right_zoom2)
    with dissolve
    developer_ai "E se depois a gente quiser fazer análise preditiva? Já bota timestamp nas tabelas principais, que ajuda muito na mineração de dados!" id scene_14_discussao_arquitetura_96ada3b7
    hide developer_ai
    with dissolve

    $ advance_minutes(5)
    show developer_project thinking at sa_lugar(left_zoom)
    show developer_coding serious at sa_lugar(right_zoom)
    developer_project "Agora, o que vocês preferem? Monolito, que é mais simples e mais fácil de entender, ou microsserviços, já pensando em crescer depois?" id scene_14_discussao_arquitetura_83caf8fe

    developer_coding "Com o monolito eu tenho menos dependências pra resolver no começo. Fica mais fácil implantar e debugar também." id scene_14_discussao_arquitetura_e98255a6
    show developer_test thinking at sa_lugar(center_zoom)
    developer_test "Mas com microsserviços eu testo cada um separado! E dá pra escalar só a parte crítica, sem mexer no sistema todo." id scene_14_discussao_arquitetura_d2c9aa86

    # developer_ai volta à conversa, disruptivo
    show developer_ai positive at sa_lugar(right_zoom2)
    with dissolve
    developer_ai "Posso jogar uma ideia? E se alguns módulos fossem funções serverless? Custa pouco e atualiza rapidinho!" id scene_14_discussao_arquitetura_9d51cc87

    show developer_coding serious at sa_lugar(right_zoom)
    developer_coding "Só não vamos reinventar a roda... Cada escolha dessas é mais uma coisa pra monitorar e pra integrar." id scene_14_discussao_arquitetura_b57e0d28

    # Player input: decisão arquitetural (flag para próximas cenas)
    menu (tipo="trabalho"):
        "Qual abordagem você sugere?"
        "Eu começaria com um monolito. É mais simples e dá pra entregar logo.":
            $ flag_arquitetura = "monolito"
            show developer_project serious at sa_lugar(left_zoom)
            developer_project "Vai ser mais fácil pra quem entrar no projeto depois. Mas a documentação tem que ser clara." id scene_14_discussao_arquitetura_6c3116ae
            show developer_coding thinking at sa_lugar(right_zoom)
            developer_coding "Menos armadilha no caminho. Gostei." id scene_14_discussao_arquitetura_80d98bd0
            play sound "audio/effects/feedback_positive.ogg"
        "Eu iria de microsserviços, pensando em como o sistema vai crescer depois.":
            $ flag_arquitetura = "microsservicos"
            show developer_test enthusiastic at sa_lugar(center_zoom)
            developer_test "Adoro! Vai dar pra brincar com teste automatizado em cada serviço. Só que a integração entre eles tem que ficar caprichada." id scene_14_discussao_arquitetura_7cb01b1e
            show developer_ai positive at sa_lugar(right_zoom2)
            developer_ai "Com a nuvem bem configurada, cada módulo cresce conforme o uso. A gente só precisa bolar um jeito bom de monitorar isso tudo." id scene_14_discussao_arquitetura_f6b3c5c0
            play sound "audio/effects/feedback_positive.ogg"
        "Eu tentaria um híbrido: começa junto e vai separando os módulos aos poucos.":
            $ flag_arquitetura = "hibrido"
            show developer_project thinking at sa_lugar(left_zoom)
            developer_project "Interessante. A gente começa simples e vai separando os módulos críticos aos poucos." id scene_14_discussao_arquitetura_c345e317
            show developer_coding neutral at sa_lugar(right_zoom)
            developer_coding "Vai dar mais trabalho de revisão. Mas a gente entrega rápido e ainda consegue crescer depois." id scene_14_discussao_arquitetura_aff00835
            show developer_ai thinking at sa_lugar(right_zoom2)
            developer_ai "Gostei! Se for pra automatizar a migração, eu ajudo com os scripts e os pipelines." id scene_14_discussao_arquitetura_60f439e1
            play sound "audio/effects/feedback_positive.ogg"

    $ registrar("saude_reg_arquitetura")
    $ quadro_cena_mostrar("s14", "escolha")
    "{i}Você faz um esboço no notebook e projeta para o grupo: os módulos, o banco e por onde passam os dados do paciente. O diagrama vira o centro da discussão.{/i}"

    # Debate extra: prós e contras (pode exibir dicas)
    show developer_coding serious at sa_lugar(right_zoom)
    developer_coding "Qualquer uma tem seu lado ruim. Eu quero saber onde vai doer e deixar anotado por que a gente escolheu." id scene_14_discussao_arquitetura_764ef1cc

    show developer_test confident at sa_lugar(center_zoom)
    developer_test "Já anotou os critérios de aceitação da arquitetura? A gente precisa conseguir integrar sem dificuldade, cobrir com testes, monitorar e fazer o rollback automático." id scene_14_discussao_arquitetura_92509559

    show developer_project thinking at sa_lugar(left_zoom)
    developer_project "No banco, eu quero índice pra CPF e pra data de exame, e um campo ativo, pra busca ficar rápida. E versão em cada registro, porque em histórico clínico a gente não apaga nada por cima." id scene_14_discussao_arquitetura_90132057

    $ advance_minutes(8)
    # Passagem do tempo para tarde: mudança de cenário
    hide developer_project
    hide developer_coding
    hide developer_test
    hide developer_ai
    call sa_equipe_apaga from _s14_apaga

    scene bg escritorio_interior_tarde_ocupado
    $ quadro_cena_mostrar("s14", "escolha")
    with passa_o_tempo
    $ set_time(14, 0)
    "{i}Duas da tarde. No quadro, uma caixa já mudou de lugar quatro vezes e tem uma seta que ninguém assume. O café acabou.{/i}" id scene_14_discussao_arquitetura_08a9054f

    # Pequena interrupção casual
    $ rw_audio_sfx("cell_vibration_message", 1.0)
    show developer_quality portrait at retrato_remoto
    developer_quality "(mensagem no chat) Se precisarem de revisão de documentação técnica, me avisem! Quero ver esses diagramas bem feitos!"
    $ papo_guardar("grupo_saude", "sa_s4_documentacao", "developer_quality")
    stop sound fadeout .015
    hide developer_quality

    # Feedback de acordo com flag escolhida
    if flag_arquitetura == "monolito":
        show developer_coding positive at sa_lugar(right_zoom)
        with dissolve
        developer_coding "É simples, direto, e dá pra evoluir. Só não me esqueçam do versionamento." id scene_14_discussao_arquitetura_adcb16a7
        hide developer_coding
        with dissolve
    elif flag_arquitetura == "microsservicos":
        show developer_ai enthusiastic at sa_lugar(right_zoom2)
        with dissolve
        developer_ai "Bora testar as integrações automatizadas desde já! Eu até já tenho um template pronto pra deploy." id scene_14_discussao_arquitetura_c89fcc0f
        hide developer_ai
        with dissolve
    elif flag_arquitetura == "hibrido":
        show developer_project confident at sa_lugar(left_zoom)
        with dissolve
        developer_project "É um pouco dos dois, e funciona se a equipe combinar direito. Vamos documentar o plano de migração." id scene_14_discussao_arquitetura_cd6b6e2d
        hide developer_project

    # Pedido de mudança no meio da entrega: integração com o app Adeus Cigarro
    # (citado pela doutora na entrevista e anotado como desejável nos casos de uso).
    $ advance_minutes(25)
    play sound "audio/effects/cell_vibration.ogg"
    scene bg escritorio_tarde_quadro
    $ quadro_cena_mostrar("s14", "escolha")
    with corte_de_plano
    "{i}No meio da tarde, chega uma chamada de vídeo do Instituto. [NOME_DEVELOPER_PROJECT] passa a chamada para o telão da sala.{/i}"
    show doutora_1 telao neutral at telao_lugar
    show developer_coding serious at sa_lugar(right_zoom, 1700, 0.84)
    with dissolve
    doutora_1 "Boa tarde, pessoal. Vou ser rápida, que tenho ambulatório daqui a pouco."
    $ cam25_foco(0.5, 0.3, 1.12)
    doutora_1 "Lembram do app Adeus Cigarro? Muito paciente meu já usa. Eu quero que o sistema puxe de lá as recaídas e o consumo de cada um, já nesta primeira entrega."
    $ cam25_foco(0.9, 0.34, 1.16)
    developer_coding "Doutora, a ideia é boa. Mas o app é de outra empresa: a gente precisa de autorização, de acesso aos dados, e ninguém aqui conhece essa API ainda."
    $ cam25_sai()
    developer_coding "Se a integração entrar agora, eu tiro tempo do autosave do histórico e do cálculo das escalas. E foi isso que vocês pediram primeiro."
    doutora_1 "Eu entendo. Mas hoje eu passo horas copiando esses números na mão para as planilhas da pesquisa. Horas."
    "{i}Os olhares se voltam para você. Como o pedido vai ser conduzido?{/i}"

    $ s14_acordo_escopo = ""
    while not s14_acordo_escopo:
        menu (tipo="negociacao", questao="saude_negociacao_escopo"):
            "Como você conduz o pedido da [NOME_DOUTORA_1]?"
            "Aceitar a integração e manter o prazo, sem falar da capacidade da equipe.":
                $ decisao("saude_negociacao_escopo", False)
                show developer_coding serious
                developer_coding "Pra caber no prazo, eu ia ter que cortar os testes do autosave. As duas coisas, com segurança, eu não consigo prometer."
                show doutora_1 telao serious at telao_lugar
                doutora_1 "Então eu ganho um recurso novo e continuo perdendo histórico no meio do plantão? Assim não serve."
                "{i}Prometer tudo sem olhar a capacidade só empurra o problema para a véspera da entrega. Vale pensar de novo.{/i}"
            "Recusar, porque a integração não estava na especificação.":
                $ decisao("saude_negociacao_escopo", False)
                doutora_1 "A especificação é da semana passada. E eu continuo copiando número por número na mão. Isso não some só porque ninguém anotou."
                show developer_coding thinking
                developer_coding "Ela tem razão. Requisito muda. O que a gente precisa é mostrar o que essa mudança custa e combinar o que vem primeiro."
                "{i}A médica ainda vai passar horas copiando os números. O que vocês poderiam combinar com ela?{/i}"
            "Entregar primeiro o autosave e as escalas. Investigar a integração na próxima rodada." (ajuda=True, orientacao=_("Entregar autosave e escalas primeiro preserva o trabalho combinado e os testes. A integração continua registrada para investigação; a limitação é adiar esse novo recurso sem prometer uma data.")):
                $ decisao("saude_negociacao_escopo", True)
                doutora_1 "Tudo bem. Sigo com as planilhas por enquanto, mas quero participar dessa investigação."
                show developer_coding positive
                developer_coding "Combinado. O autosave, as escalas e os testes ficam. A integração eu anotei pra gente estudar, mas data eu ainda não tenho, doutora."
                "Acordo proposto: a primeira entrega mantém o autosave do histórico e o cálculo das escalas. Na rodada seguinte, a equipe e a [NOME_DOUTORA_1] investigam a integração com o Adeus Cigarro antes de estimar uma data."
                menu (tipo="negociacao"):
                    "[NOME_DOUTORA_1] e [NOME_DEVELOPER_CODING] conferem o registro."
                    "Confirmar o acordo com os dois.":
                        $ s14_acordo_escopo = "base_primeiro"
                    "Rever o acordo antes de confirmar.":
                        pass
            "Investigar a integração agora e renegociar a data da primeira entrega." (ajuda=True, orientacao=_("Investigar a integração agora esclarece o acesso à API, as autorizações e o esforço necessário. O custo é adiar a primeira entrega, preservando autosave e escalas; a nova data será renegociada depois da investigação, que não garante que a integração seja viável.")):
                $ decisao("saude_negociacao_escopo", True)
                doutora_1 "Eu prefiro esperar alguns dias a receber o sistema sem isso. Enquanto vocês investigam, eu sigo com as planilhas."
                show developer_coding thinking
                developer_coding "Vou ver o que a API oferece, que autorização a gente precisa e quanto trabalho dá. Mas já aviso: pode ser que a gente investigue e descubra que não dá."
                "Acordo proposto: a equipe investiga agora a integração com o Adeus Cigarro. A [NOME_DOUTORA_1] aceita adiar a primeira entrega; a nova data só será combinada depois da investigação, sem cortar o autosave nem as escalas."
                menu (tipo="negociacao"):
                    "[NOME_DOUTORA_1] e [NOME_DEVELOPER_CODING] conferem o registro."
                    "Confirmar o acordo com os dois.":
                        $ s14_acordo_escopo = "investigar_agora"
                    "Rever o acordo antes de confirmar.":
                        pass

    $ quadro_cena_mostrar("s14", "acordo")
    show developer_coding neutral
    developer_coding "Tá anotado o que muda e o que vem primeiro. Agora a equipe sabe no que tá entrando."
    doutora_1 "E eu já sei o que vou continuar fazendo na mão enquanto isso. Obrigada pela franqueza."
    hide doutora_1
    hide developer_coding
    with dissolve
    "{i}A chamada termina, e o telão volta a mostrar o quadro da reunião.{/i}"

    show developer_test positive at sa_lugar(right_zoom, 1240, 0.62)
    with dissolve
    developer_test "Boa, gente! Já dá pra começar a escrever os testes disso." id scene_14_discussao_arquitetura_66507865
    hide developer_test
    with dissolve

    $ advance_minutes(40)
    "{i}A reunião termina, e cada um volta para a mesa com uma tarefa.{/i}" id scene_14_discussao_arquitetura_08fa9309
    call evolucao_joseph_renan from _s14_joseph_renan

    scene bg escritorio_noite_bancada
    with passa_o_tempo
    $ set_time(19, 10)
    "{i}Você fecha o notebook, mas deixa o caderno aberto na página do diagrama. Ao lado daquela seta, você escreveu “perguntar de novo amanhã”.{/i}"

    return
