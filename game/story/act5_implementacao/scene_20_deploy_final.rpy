label scene_20_deploy_final:

    $ set_available()

    scene bg escritorio_interior_manha_ocupado
    with fade

    $ set_time(9, 0)
    $ advance_minutes(9)
    play sound "audio/effects/ambiente_reuniao.ogg"
    "{i}Na manhã que abre a semana 8, toda a equipe está no escritório. Chegou o dia de implantar o sistema do Instituto.{/i}" id scene_20_deploy_final_4cc5659b

    show developer_management serious at sa_lugar(left_zoom)
    with dissolve
    $ cam25_foco(0.28, 0.3, 1.14)
    developer_management "Pessoal, antes de colocar o sistema em produção, vamos conferir se tá tudo em ordem?"
    $ cam25_sai()
    if energia_cansaco():
        developer_management "Quem estiver no limite me avisa antes. Com cansaço, a gente erra no deploy."

    show developer_quality positive at sa_lugar(right_zoom)
    with dissolve
    developer_quality "Vamos passar pelo checklist final, item por item! E anotando tudo, que depois ninguém lembra o que fez." id scene_20_deploy_final_8869f259
    hide developer_quality
    with dissolve

    window hide
    pause 1.1
    window show

    "{i}Checklist final:\n• Revisão de código\n• Testes automatizados\n{/i}" id scene_20_deploy_final_e1d5b953
    "{i}• Documentação\n• Backup\n{/i}" id scene_20_deploy_final_e239246c
    "{i}• Ambiente de produção\n• Script de rollback{/i}" id scene_20_deploy_final_d1dc6727

    $ checklist_deploy = []
    $ acertos_deploy = 0

    menu (tipo="trabalho"):
        "Documentação está atualizada e fácil de acessar?"
        "Sim, revisamos e está no Wiki da equipe.":
            show developer_quality positive at sa_lugar(right_zoom)
            with dissolve
            developer_quality "Ótimo! Isso ajuda até quem chegar na equipe depois. Se der, guarda as versões da documentação também." id scene_20_deploy_final_a4a3222b
            hide developer_quality
        "Tem coisa solta no drive ainda...":
            show developer_quality thinking at sa_lugar(right_zoom)
            with dissolve
            developer_quality "Ih, cuidado! Documento espalhado vira confusão. Escolhe um lugar só e deixa tudo lá." id scene_20_deploy_final_bddc4166
            hide developer_quality
            with dissolve
            "{i}Você move os arquivos para o wiki antes de seguir.{/i}"

    scene bg escritorio_manha_quadro
    show developer_management serious at sa_lugar(left_zoom)
    with corte_de_plano
    "{i}A equipe passa agora à checagem dos testes.{/i}" id scene_20_deploy_final_73cae3d2
    show developer_quality positive at sa_lugar(right_zoom)
    with dissolve
    developer_quality "Hoje cedo eu fechei os testes que faltavam nas telas de relatório. A cobertura passou de 85\%."
    hide developer_quality
    with dissolve

    menu (tipo="trabalho"):
        "Todos os testes passaram nos últimos commits?"
        "Sim, cobertura acima de 85\% e sem falhas.":
            show developer_test confident at sa_lugar(right_zoom)
            with dissolve
            developer_test "Maravilha! Com teste bem feito, eu fico bem mais tranquilo no deploy. E a pipeline do CI/CD, já olhou?" id scene_20_deploy_final_e42716a6
            hide developer_test
            with dissolve
        "Ficaram alguns testes quebrando, mas nada grave.":
            show developer_test thinking at sa_lugar(right_zoom)
            with dissolve
            developer_test "Se o teste falhou, tem coisa ali. Anota o que aconteceu, corrige a causa e roda a suíte de novo." id scene_20_deploy_final_fcdbba09
            hide developer_test
            with dissolve
            "{i}A equipe corrige a causa e roda a suíte outra vez. Agora passa.{/i}"

    "{i}Por fim, segurança dos dados:{/i}"

    menu (tipo="trabalho"):
        "Backup do banco e dos arquivos realizado?"
        "Sim, já salvei o backup em nuvem e local.":
            show developer_project positive at sa_lugar(right_zoom)
            with dissolve
            developer_project "Ótimo. Agora testa se dá pra restaurar os dados. E repete esse teste de tempos em tempos." id scene_20_deploy_final_a9c47287
            hide developer_project
            with dissolve
        "Ainda não, mas vou fazer agora.":
            show developer_project serious at sa_lugar(right_zoom)
            with dissolve
            developer_project "Faz agora. Se a atualização der errado, essa cópia pode salvar o projeto e até o nosso emprego. Anota sempre o hash do backup." id scene_20_deploy_final_4c7acfa0
            hide developer_project
            with dissolve
            "{i}O backup leva quinze minutos. Só depois a checagem continua.{/i}"
        "Contar o que você viu na sala de servidores: ninguém nunca restaurou esse backup. Pedir um teste de restauração antes" (tipo="pista") if pista_tem("saude_p_backup"):
            $ pista_usar("saude_p_backup")
            show developer_security serious at sa_lugar(right_zoom)
            with dissolve
            developer_security "Eu tinha deixado isso pra depois do deploy. Ia ser tarde."
            "{i}Em vinte minutos, [NOME_DEVELOPER_PROJECT] e [NOME_DEVELOPER_SECURITY] restauram a cópia em homologação. O banco volta inteiro, mas a pasta dos exames digitalizados não estava no backup.{/i}"
            show developer_project serious at sa_lugar(center_zoom)
            with dissolve
            developer_project "Se o servidor caísse amanhã, os exames anexados sumiam. Incluí a pasta e agendei um teste de restauração por mês."
            $ add_friendship_point("developer_security", 0.5)
            hide developer_security
            hide developer_project
            with dissolve

    $ registrar("saude_reg_implantacao")
    "{i}Checagem registrada. A equipe faz uma pausa para o café.{/i}" id scene_20_deploy_final_b144b1db

    play sound "audio/effects/xicara_cafe.ogg"
    scene bg empresa_cafe_tarde_balcao
    with fade
    $ time_at_least(12, 50)

    show developer_ai cafe positive at cafe_lugar
    with dissolve
    developer_ai "E aí, quem quer café antes do grande momento? Prometo só falar de IA se for na pausa!" id scene_20_deploy_final_6743a943
    show developer_quality cafe positive at cafe_lugar
    with dissolve
    developer_quality "Eu quero! A gente sempre toma um café antes do deploy. Só deixa eu pegar o checklist aqui!" id scene_20_deploy_final_28a54cd7
    show developer_test cafe enthusiastic at cafe_lugar
    with dissolve
    developer_test "Só não derruba no notebook, hein! (risos)"
    if sa_aviso_testes:
        call sa_equipe_retorno from _s20_aviso
    hide developer_ai
    hide developer_quality
    hide developer_test
    with dissolve

    "{i}No café, alguém lembra dos gráficos 3D animados. “Quem foi que pediu mesmo?” Um olha para o outro por cima da xícara. Até hoje ninguém confessou.{/i}" id scene_20_deploy_final_efa32944

    # Decisão de deploy
    $ telas_etapa = "decisao"
    scene bg escritorio_interior_tarde_ocupado
    with fade
    $ set_time(13, 30)

    "{i}De volta à sala, você ouve as opções de [NOME_DEVELOPER_CODING] e [NOME_DEVELOPER_PROJECT] para hospedar e publicar o sistema.{/i}"

    scene bg escritorio_tarde_bancada
    show developer_coding mesa serious at sa_lugar(left_zoom)
    show developer_project thinking at sa_lugar(right_zoom)
    with corte_de_plano
    $ cam25_foco(0.33, 0.34, 1.16)
    developer_coding "Dá pra ir pelo tradicional, que é servidor próprio. A gente controla tudo, mas a manutenção e a segurança ficam na nossa mão." id scene_20_deploy_final_dd92849d
    $ cam25_foco(0.76, 0.34, 1.16)
    developer_project "Ou alugar uma instância na nuvem. É mais flexível, mas tem que cuidar da escala, do custo e das configurações automáticas." id scene_20_deploy_final_993011f4
    show developer_ai positive at sa_lugar(center_zoom)
    with dissolve
    $ cam25_foco(0.5, 0.34, 1.10)
    developer_ai "E se a gente usar Docker? A imagem que a gente testa é a mesma que vai pra produção. Deu ruim, volta a anterior. Eu monto o CI/CD, se quiserem."
    hide developer_ai
    with dissolve
    $ cam25_sai()

    menu (tipo="trabalho"):
        "Qual estratégia de deploy você sugere para a equipe?"
        "Eu ficaria com o servidor próprio pra ter controle de tudo.":
            show developer_coding mesa positive
            developer_coding "Gosto. Bem configurado, é seguro. Só tem que manter tudo atualizado, com firewall e log ligados." id scene_20_deploy_final_4f598485
            hide developer_coding
        "Eu iria pra nuvem. Dá pra crescer sem cuidar de tanto equipamento.":
            show developer_project positive at sa_lugar(right_zoom)
            developer_project "Boa escolha pra um sistema que vai crescer. Só fica de olho na conta no fim do mês. E escolhe região no Brasil, porque é dado de saúde." id scene_20_deploy_final_c137a167
            hide developer_project
        "Vamos automatizar os próximos deploys com Docker e CI/CD!":
            show developer_ai enthusiastic at sa_lugar(center_zoom)
            with dissolve
            developer_ai "Amo! Acabou o 'funciona só na minha máquina'! E automatiza os secrets e os tokens também, hein." id scene_20_deploy_final_08e9efb6
            hide developer_ai
            if "docker" not in inventario:
                $ inventario.append("docker")
            if "badge_devops" not in inventario:
                "{i}Você ganhou o selo 'Visão DevOps' no inventário.{/i}"
                $ inventario.append("badge_devops")

    # Intervenção divertida: ligação do stakeholder (mensagem no celular)
    # Quem liga é a doutora; a colega está na sala e atende no viva-voz.
    hide developer_coding
    with dissolve
    call chamada_recebida_entrada("doutora_1") from _feedback_scene_20_deploy_final_140
    "{i}Seu celular vibra: é a [NOME_DOUTORA_1], ansiosa, querendo saber do deploy.{/i}"
    show screen chamada_recebida_aviso("doutora_1", atendida=True)
    show developer_requirements positive at sa_lugar(left_zoom, 640, 0.84)
    with dissolve
    developer_requirements "(no viva-voz) Pode ficar tranquila, [NOME_DOUTORA_1]! A gente tá conferindo tudo, daqui a pouco tá no ar!"
    hide developer_requirements
    with dissolve
    hide screen chamada_recebida_aviso

    "{i}O time se olha e sorri. Falta pouco.{/i}" id scene_20_deploy_final_dfb059b2

    # Mini-game: Resolver último bug crítico antes do deploy (simulado)
    scene bg escritorio_interior_tarde_ocupado
    with passa_o_tempo
    $ advance_minutes(8)

    $ telas_etapa = "falha"
    "{i}Tudo pronto... mas um bug crítico aparece no teste final: o sistema trava quando cadastra mais de 1000 pacientes.{/i}"
    show developer_test thinking at sa_lugar(left_zoom)
    with dissolve
    developer_test "Segura o deploy. Bora repetir o cadastro? Quero ver onde trava."
    # O que se combinou na semana 5 (scene_16) decide quem puxa a conversa.
    if flag_risco == "daily":
        developer_test "Igual à reunião rápida: um número só. Qual foi a última contagem que passou?"
        "{i}Mil pacientes passam. Com mil e um, trava.{/i}"
        developer_test "Então é nessa virada. Ninguém mexe em outra coisa."
    elif flag_risco == "documento":
        show developer_quality thinking at sa_lugar(right_zoom)
        with dissolve
        developer_quality "Abri o documento de riscos. Deixa eu procurar o limite de pacientes..."
        "{i}Ela desce a lista até o fim. O número não está lá.{/i}"
        developer_quality "Não tem. Então a gente descobre agora e escreve. Quanto passa?"
        developer_test "Mil passa. Mil e um trava."
        hide developer_quality
        with dissolve
    elif flag_risco == "ad_hoc":
        show developer_management thinking at sa_lugar(right_zoom)
        with dissolve
        developer_management "Gente, um de cada vez. O que a gente já viu acontecer?"
        developer_test "Mil passa. Mil e um trava."
        developer_management "Certo, isso a gente sabe. E o que ainda falta descobrir?"
        developer_test "Por quê."
        hide developer_management
        with dissolve
    hide developer_test
    with dissolve

    menu (tipo="trabalho"):
        "Como você resolve o bug crítico?"
        "Identifico vazamento de memória e otimizo a função.":
            show developer_coding positive at sa_lugar(left_zoom)
            with dissolve
            developer_coding "Mandou bem, e foi rápido! Agora documenta como você resolveu, pra gente não cair nessa de novo."
            hide developer_coding
            with dissolve
            $ inventario.append("badge_bug_buster")
        "Divido a tarefa com [NOME_DEVELOPER_AI] e [NOME_DEVELOPER_PROJECT] para achar o gargalo.":
            show developer_ai positive at sa_lugar(center_zoom)
            show developer_project positive at sa_lugar(right_zoom)
            with dissolve
            developer_ai "Em três vai mais rápido! Já botei o profiling pra rodar e tô olhando o heap." id scene_20_deploy_final_c071a2dd
            developer_project "Achei uma query lenta, tô otimizando agora. Valeu pela ajuda." id scene_20_deploy_final_a13ada31
            hide developer_ai
            hide developer_project
            with dissolve
            $ inventario.append("badge_team_work")
        "Suspendo a publicação e aviso a equipe e a clínica.":
            show developer_quality positive at sa_lugar(right_zoom)
            with dissolve
            developer_quality "Eu também esperaria. É mais seguro adiar o deploy. Avisa os stakeholders da nova previsão, tá?" id scene_20_deploy_final_a7d41de1
            hide developer_quality
            call tempo_passa(90) from _tempo_scene_20
            "{i}Em homologação, a equipe identifica a consulta lenta, corrige o problema e repete o teste com mais de mil pacientes. [NOME_DEVELOPER_REQUIREMENTS] avisa a [NOME_DOUTORA_1] que a equipe vai publicar assim que confirmar o resultado.{/i}"
            $ inventario.append("badge_resiliencia")
        "Contar o que você viu: o servidor de testes reinicia toda madrugada, e nenhum teste rodou mais de um dia" (tipo="pista") if pista_tem("saude_p_memoria"):
            $ pista_usar("saude_p_memoria")
            show developer_coding serious at sa_lugar(left_zoom)
            with dissolve
            developer_coding "Então pode ter alguma coisa crescendo devagar, e o reinício escondia. Tá com cara de vazamento de memória."
            show developer_test enthusiastic at sa_lugar(right_zoom)
            with dissolve
            developer_test "Deixa eu ver a memória na listagem de pacientes... Achei! Cada busca guarda a lista inteira num cache que ninguém limpa."
            "{i}A correção leva vinte minutos. O servidor de testes deixa de reiniciar de madrugada e ganha um alerta de memória.{/i}"
            hide developer_coding
            hide developer_test
            with dissolve
            $ inventario.append("badge_bug_buster")

    $ telas_etapa = "corrigido"
    $ rw_audio_direct("celebracao")
    "{i}O painel fica verde. Por uns dois segundos ninguém fala nada, todo mundo esperando ele mudar de ideia. O ByeByeFumo está no ar. O painel continua verde.{/i}" id scene_20_deploy_final_9fcc3b35
    $ rw_app_apresentar("publicacao_byebyefumo", "saude", 8)

    # Feedback coletivo — clima de vitória
    play sound "audio/effects/aplausos.ogg"
    # A equipe em V, do fundo do corredor até perto da câmera.
    show developer_coding neutral at sa_lugar(left_zoom, 640, 0.58)
    show developer_test positive at sa_lugar(center_zoom, 880, 0.52)
    show developer_ai positive at sa_lugar(center_zoom, 1110, 0.56)
    show developer_management positive at sa_lugar(left_zoom, 340, 0.78)
    show developer_quality positive at sa_lugar(right_zoom, 1450, 0.76)
    $ cam25_foco(0.5, 0.36, 1.18, t=0)
    with corte_de_plano
    $ cam25_sai(4.0)
    developer_management "Parabéns, equipe, tá no ar! Amanhã a gente mostra o resultado pro pessoal do Instituto." id scene_20_deploy_final_ed5d3359
    $ cam25_foco(0.8, 0.36, 1.12)
    developer_quality "Ainda bem que vocês repetiram aquele cadastro antes de subir." id scene_20_deploy_final_47662cc5
    $ cam25_foco(0.45, 0.36, 1.20)
    if sa_cadastro_aberta and not sa_cadastro_pronto():
        developer_test "A entrega saiu, mas a pendência do cadastro foi junto no relatório. Amanhã a gente mostra as duas coisas, tá?"
    else:
        developer_test "Passou até com mil e um! Que orgulho de trabalhar com vocês!" id scene_20_deploy_final_4ac0fcac
    developer_ai "Bora comemorar! A pizza hoje é por minha conta. Mas só depois de um último backup!" id scene_20_deploy_final_0e8bd818
    hide developer_management
    hide developer_quality
    hide developer_test
    hide developer_ai
    with dissolve
    $ cam25_sai()

    # O selo espera o sistema estar no ar, para não cortar a crise.
    if inventario[-1] == "badge_bug_buster":
        "{i}Você ganhou o selo 'Bug Crítico Resolvido' no inventário.{/i}"
    elif inventario[-1] == "badge_team_work":
        "{i}Você ganhou o selo 'Trabalho em Equipe' no inventário.{/i}"
    elif inventario[-1] == "badge_resiliencia":
        "{i}Você ganhou o selo 'Resiliência' no inventário.{/i}"

    scene bg escritorio_noite_bancada
    with passa_o_tempo
    $ advance_minutes(29)
    $ time_at_least(19, 10)
    $ energia_gastar(2, _("dia de deploy"))
    "{i}À noite, a equipe comemora com a pizza que o [NOME_DEVELOPER_AI] prometeu.{/i}" id scene_20_deploy_final_bc533e92
    "{i}Amanhã tem a apresentação para o pessoal do Instituto.{/i}" id scene_20_deploy_final_b4708ea6
    call evolucao_joseph_risoto from _s20_joseph_risoto

    window hide
    pause 1.2
    window show

    "{i}O sistema está no ar.\n\nO cadastro que travava depois de mil pacientes passou no teste.{/i}"

    return
