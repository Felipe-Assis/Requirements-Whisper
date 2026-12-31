label scene_2_escritorio:

    if chosen_job == "saude":
        call im_viagem_inicial("predio_projeto", 13, 30) from _im_viagem_inicial_saude
        call cenario_chegada("predio_projeto", forcar=True) from _cn_sa_chegada

        "{i}Após um trajeto de ônibus e muita expectativa, você chega ao prédio onde será desenvolvido o novo sistema web para a área da saúde.{/i}"
        $ advance_minutes(15)

        scene bg escritorio_interior_tarde
        $ cena_olhar_adereco_mostrar("saude_escritorio")
        # Plano aberto: a câmera percorre as mesas e para em quem espera por você.
        $ cam25_foco(1.0, 0.5, z=1.16, t=0)
        with fade

        "{i}Na entrada do escritório, uma jovem de sorriso simpático espera por você, com uma prancheta digital nas mãos.{/i}" id scene_2_escritorio_01233184

        show developer_requirements recepcao at chegada_a(700, 0.90)
        with dissolve
        $ objeto_foco("jiboia", 0.0, 0.5, z=1.16, t=3.5)
        developer_requirements "Oi! É você que tá começando hoje, né? Que bom que chegou!"
        $ renpy.hide("objeto_perto", layer="frente")
        $ add_contact("developer_requirements")
        $ advance_minutes(2)

        developer_requirements "Eu sou a [NOME_DEVELOPER_REQUIREMENTS], engenheira de software. Nesse projeto, eu cuido dos requisitos." id scene_2_escritorio_6fc90154
        $ add_friendship_point("developer_requirements")
        # Emily está pintada na ilustração: a figura sai antes e volta depois, para não aparecer dobrada.
        hide developer_requirements with dissolve
        $ cam25_sai()
        $ cg_mostrar("s1")
        developer_requirements "Hoje eu vou te apresentar pra equipe. Vem conhecer quem vai trabalhar com você!"
        $ advance_minutes(1)

        "{i}Ela leva você até o meio da sala, entre computadores, quadros brancos e post-its.{/i}" id scene_2_escritorio_d94e3c95
        $ advance_minutes(2)
        # Emily fica perto; cada colega aparece onde estava trabalhando na sala.
        $ cg_retirar()
        show developer_requirements enthusiastic at chegada_a(620, 0.78)
        with dissolve

        # developer_test - animado/eficiente
        show developer_test enthusiastic at chegada_a(1120, 0.52)
        with dissolve
        developer_requirements "Esse é o [NOME_DEVELOPER_TEST], dos testes. Se tiver defeito, ele acha."
        $ add_contact("developer_test")
        developer_test "Oi, mais gente no time, que bom! Eu adoro um teste difícil, então nem estranha se me vir automatizando até o café!"
        $ add_friendship_point("developer_test")
        pause 0.4
        hide developer_test with dissolve

        # developer_coding - experiente/sério
        show developer_coding serious at chegada_a(1010, 0.40)
        with dissolve
        developer_requirements "Esse é o [NOME_DEVELOPER_CODING]. Ele cuida do backend."
        $ add_contact("developer_coding")
        developer_coding "Prazer! Eu sou meio chato com código limpo. Quando você pegar uma tarefa do ByeByeFumo, a gente revisa junto."
        $ add_friendship_point("developer_coding")
        pause 0.4
        hide developer_coding with dissolve

        # developer_management - gerente, querido/organizado
        show developer_management thinking at chegada_a(1300, 0.70)
        with dissolve
        developer_requirements "Esse é o [NOME_DEVELOPER_MANAGEMENT], nosso gerente de projeto."
        $ add_contact("developer_management")
        developer_management "Olá! Se tiver dúvida de prazo ou não achar algum documento, pode falar comigo. Ah, e eu passo chamando todo mundo pra daily, viu? Ninguém escapa!" id scene_2_escritorio_e4da3218
        $ add_friendship_point("developer_management")
        pause 0.4
        hide developer_management with dissolve

        # developer_project - arquitetura, fala pouco, pontual
        hide developer_requirements
        show developer_project serious at chegada_a(960, 0.46)
        with dissolve
        developer_requirements "Esse aqui é o [NOME_DEVELOPER_PROJECT]. A arquitetura do sistema e o banco de dados ficam com ele." id scene_2_escritorio_cc8efd37
        $ add_contact("developer_project")
        developer_project "Se tiver dúvida de modelagem ou de banco, me chama. Eu tô ajudando a desenhar a arquitetura do ByeByeFumo." id scene_2_escritorio_0062e3f4
        $ add_friendship_point("developer_project")
        pause 0.3
        hide developer_project with dissolve
        show developer_requirements neutral at chegada_a(620, 0.78)

        # developer_quality - comunicativa, ensina, ajuda em requisitos
        show developer_quality positive at chegada_a(1240, 0.62)
        with dissolve
        developer_requirements "Essa é a [NOME_DEVELOPER_QUALITY], que cuida da qualidade do software. E ela adora ensinar, pode perguntar à vontade!" id scene_2_escritorio_07531bbe
        $ add_contact("developer_quality")
        developer_quality "Oi! É verdade, eu adoro mesmo. Teste, documentação, requisito... Ficou na dúvida, me procura!" id scene_2_escritorio_e56d40fe
        $ add_friendship_point("developer_quality")
        pause 0.3
        hide developer_quality with dissolve

        # developer_ai - entusiasmado, rápido, ideias novas
        show developer_ai positive at chegada_a(1340, 0.82)
        with dissolve
        developer_requirements "E esse é o [NOME_DEVELOPER_AI], que quer pôr IA em tudo." id scene_2_escritorio_b85610d0
        $ add_contact("developer_ai")
        $ cam25_foco(0.65, 0.5)
        developer_ai "E aí! Eu trabalho com IA e machine learning. Se pintar uma ideia meio maluca, me chama, que eu quero ver se dá pra testar aqui!" id scene_2_escritorio_aa2c011e
        $ add_friendship_point("developer_ai")
        $ cam25_sai()
        pause 0.3
        hide developer_ai with dissolve

        # developer_security - sério, fala devagar
        show developer_security serious at chegada_a(1090, 0.44)
        with dissolve
        developer_requirements "E, pra fechar o time, o [NOME_DEVELOPER_SECURITY], da segurança." id scene_2_escritorio_c09a81d5
        $ add_contact("developer_security")
        developer_security "Oi. Eu cuido da segurança. A gente usa checklist, log e criptografia pra proteger os seus dados e os dos pacientes." id scene_2_escritorio_a933aa93
        $ add_friendship_point("developer_security")
        pause 0.3
        hide developer_security with dissolve

        # developer_requirements retoma a apresentação
        # Plano próximo: a conversa se junta em volta do notebook, com a estante do NETT atrás.
        scene bg escritorio_chegada_perto
        show developer_quality positive at chegada_a(1560, 0.84)
        show developer_requirements recepcao at chegada_recepcao
        $ cam25_foco(0.2, 0.5, z=1.08, t=0)
        with corte_de_plano
        $ cam25_foco(0.8, 0.5, z=1.08, t=6.0, desfoque=3.0)
        developer_requirements "O pessoal tá animado com esse projeto! É um sistema pra acompanhar pacientes de saúde pulmonar, e a gente vai partir dos formulários do NETT."
        developer_requirements "Daqui a pouco você já entra nas reuniões também. Teve uma ideia, pode falar!" id scene_2_escritorio_ab6cd9bd
        $ advance_minutes(4)
        # De volta ao plano aberto: ela aponta o quadro e a estante.
        hide developer_quality
        hide developer_requirements
        $ cam25_sai(0)
        scene bg escritorio_interior_tarde
        $ cena_olhar_adereco_mostrar("saude_escritorio")
        show developer_requirements enthusiastic at chegada_a(900, 0.62)
        with corte_de_plano
        developer_requirements "Fica à vontade pra olhar a sala. O quadro da sprint é aquele ali, e as cópias do NETT ficam na estante."
        hide developer_requirements

        # Olhar é opcional e não muda progresso; só o post-it colado de volta muda a sala.
        call cena_olhar("saude_escritorio") from _cena_olhar_saude_escritorio
        if cena_olhar_feito("saude_escritorio", "colar"):
            show developer_management thinking at chegada_a(760, 0.55)
            with dissolve
            developer_management "Ah, alguém colou o lembrete da reunião de volta? Valeu! Sem ele, metade do time ia chegar atrasada."
            hide developer_management
            with dissolve
        elif cena_olhar_visto("saude_escritorio", "postit"):
            $ cena_olhar_fazer("saude_escritorio", "colar")
            "{i}Você aponta o post-it no chão para [NOME_DEVELOPER_REQUIREMENTS], que o devolve ao quadro: é o aviso da reunião de abertura, ainda hoje.{/i}"

        call saude_telefone from _s2_saude_telefone

        "{i}Muita gente se apresentou em pouco tempo. Você guardou quatro nomes e torce para lembrar dos outros.{/i}" id scene_2_escritorio_abed9258
        "{i}A tarde começa rápido enquanto você conhece os processos, explora o escritório e aprende sobre as primeiras tarefas do projeto ByeByeFumo, desde o levantamento de requisitos até o planejamento de sprints no Trello.{/i}" id scene_2_escritorio_44f0cf31
        $ rw_app_apresentar("chegada_saude", "saude", 1)
        $ advance_minutes(30)

        stop music fadeout 2.0

    else:
        # Startup e Corporativo: a chegada fica na primeira cena de cada rota
        # (rota_startup / rota_corporativo, despachadas em script.rpy).
        return

    return
