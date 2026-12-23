label scene_2_escritorio:

    if chosen_job == "saude":
        call im_viagem_inicial("predio_projeto", 13, 30) from _im_viagem_inicial_saude
        call cenario_chegada("predio_projeto", forcar=True) from _cn_sa_chegada
        play music music_office_motivated fadein 1.5

        "{i}Após um trajeto de ônibus e muita expectativa, você chega ao prédio onde será desenvolvido o novo sistema web para a área da saúde.{/i}"
        $ advance_minutes(15)

        scene bg escritorio_interior_tarde
        $ cena_olhar_adereco_mostrar("saude_escritorio")
        # Plano aberto: a câmera percorre as mesas e para em quem espera por você.
        $ cam25_foco(1.0, 0.5, z=1.16, t=0)
        with fade

        "{i}Na entrada do escritório, uma jovem de sorriso simpático espera por você, com uma prancheta digital nas mãos.{/i}" id scene_2_escritorio_01233184

        show developer_requirements recepcao at chegada_a(700, 0.66)
        $ cam25_foco(0.0, 0.5, z=1.16, t=3.5)
        developer_requirements "Olá! Você deve ser [player_name], certo? Que bom ter você no nosso time!"
        $ add_contact("developer_requirements")
        $ advance_minutes(2)

        developer_requirements "Eu sou a [NOME_DEVELOPER_REQUIREMENTS], engenheira de software responsável pela parte de requisitos desse projeto."
        $ add_friendship_point("developer_requirements")
        # Emily está pintada na ilustração: a figura sai antes e volta depois, para não aparecer dobrada.
        hide developer_requirements with Dissolve(0.3)
        $ cam25_sai()
        $ cg_mostrar("s1")
        developer_requirements "Hoje vou te apresentar à equipe. Vamos conhecer quem vai te acompanhar nessa jornada?"
        $ advance_minutes(1)

        "{i}Ela leva você até o meio da sala, entre computadores, quadros brancos e post-its.{/i}" id scene_2_escritorio_d94e3c95
        $ advance_minutes(2)
        # Emily fica perto; cada colega aparece onde estava trabalhando na sala.
        $ cg_retirar()
        show developer_requirements enthusiastic at chegada_a(620, 0.78)
        with Dissolve(0.3)

        # developer_test - animado/eficiente
        show developer_test enthusiastic at chegada_a(1120, 0.52)
        developer_requirements "Esse é o [NOME_DEVELOPER_TEST], nosso expert em testes!"
        $ add_contact("developer_test")
        developer_test "Oi! Que bom ter você aqui! Sou apaixonado por desafios de teste e validação. Não se assuste se me ver codando e automatizando até o café!"
        $ add_friendship_point("developer_test")
        pause 0.4
        hide developer_test with dissolve

        # developer_coding - experiente/sério
        show developer_coding serious at chegada_a(1010, 0.40)
        developer_requirements "Aqui temos o [NOME_DEVELOPER_CODING], referência em desenvolvimento backend."
        $ add_contact("developer_coding")
        developer_coding "Prazer, sou criterioso com código limpo e funcionalidade bem feita. Você vai me ver bastante atento aos detalhes, principalmente nas integrações do sistema ByeByeFumo com o app móvel."
        $ add_friendship_point("developer_coding")
        pause 0.4
        hide developer_coding with dissolve

        # developer_management - gerente, querido/organizado
        show developer_management thinking at chegada_a(1300, 0.70)
        developer_requirements "Esse é o [NOME_DEVELOPER_MANAGEMENT], nosso gerente de projeto."
        $ add_contact("developer_management")
        developer_management "Olá! Pode contar comigo para alinhar prazos, organizar documentação e garantir que ninguém perca a daily!"
        $ add_friendship_point("developer_management")
        pause 0.4
        hide developer_management with dissolve

        # developer_project - arquitetura, fala pouco, pontual
        hide developer_requirements
        show developer_project serious at chegada_a(960, 0.46)
        developer_requirements "Aqui, [NOME_DEVELOPER_PROJECT], responsável pela arquitetura do sistema e banco de dados."
        $ add_contact("developer_project")
        developer_project "Sou direto: se precisar de algo sobre modelagem ou banco, é só chamar. Estamos desenhando uma arquitetura robusta pro ByeByeFumo."
        $ add_friendship_point("developer_project")
        pause 0.3
        hide developer_project with dissolve
        show developer_requirements neutral at chegada_a(620, 0.78)

        # developer_quality - comunicativa, ensina, ajuda em requisitos
        show developer_quality positive at chegada_a(1240, 0.62)
        developer_requirements "A [NOME_DEVELOPER_QUALITY] cuida da qualidade do software e adora compartilhar conhecimento!"
        $ add_contact("developer_quality")
        developer_quality "Oi! Testes, documentação, requisitos... Se quiser conversar sobre qualidade ou aprender algo novo, pode me procurar!"
        $ add_friendship_point("developer_quality")
        pause 0.3
        hide developer_quality with dissolve

        # developer_ai - entusiasmado, rápido, ideias novas
        show developer_ai positive at chegada_a(1340, 0.82)
        developer_requirements "Já [NOME_DEVELOPER_AI] é nosso entusiasta de IA e inovação."
        $ add_contact("developer_ai")
        $ cam25_foco(0.65, 0.5)
        developer_ai "E aí! Sou fissurado em IA, machine learning e inovação. Se tiver uma ideia maluca, me chama. Bora revolucionar esse sistema juntos, do requisito ao deploy!"
        $ add_friendship_point("developer_ai")
        $ cam25_sai()
        pause 0.3
        hide developer_ai with dissolve

        # developer_security - sério, fala devagar
        show developer_security serious at chegada_a(1090, 0.44)
        developer_requirements "E fechando o time, [NOME_DEVELOPER_SECURITY], segurança total!"
        $ add_contact("developer_security")
        developer_security "Oi, sou o responsável por garantir que tudo esteja seguro. Checklist, logs, criptografia... Pode confiar, seus dados (e os dos pacientes) estarão protegidos."
        $ add_friendship_point("developer_security")
        pause 0.3
        hide developer_security with dissolve

        # developer_requirements retoma a apresentação
        # Plano próximo: a conversa se junta em volta do notebook, com a estante do NETT atrás.
        hide developer_requirements with Dissolve(0.3)
        scene bg escritorio_chegada_perto
        show developer_quality positive at chegada_a(1560, 0.84)
        show developer_requirements recepcao at chegada_recepcao
        $ cam25_foco(0.2, 0.5, z=1.08, t=0)
        with Dissolve(0.3)
        $ cam25_foco(0.8, 0.5, z=1.08, t=6.0, desfoque=3.0)
        developer_requirements "O time todo está animado com o projeto! Vamos desenvolver um sistema inovador para acompanhamento de pacientes, baseado nos formulários do NETT e focado em saúde pulmonar."
        developer_requirements "Logo você vai participar de reuniões e poderá dar sugestões. O segredo aqui é colaboração, curiosidade e organização!"
        $ advance_minutes(4)
        # De volta ao plano aberto: ela aponta o quadro e a estante.
        hide developer_quality
        hide developer_requirements
        with Dissolve(0.3)
        $ cam25_sai(0)
        scene bg escritorio_interior_tarde
        $ cena_olhar_adereco_mostrar("saude_escritorio")
        show developer_requirements enthusiastic at chegada_a(900, 0.62)
        with Dissolve(0.3)
        developer_requirements "Fica à vontade para olhar a sala. O quadro da sprint é aquele ali, e as cópias do NETT estão na estante."
        hide developer_requirements

        # Olhar é opcional e não muda progresso; só o post-it colado de volta muda a sala.
        call cena_olhar("saude_escritorio") from _cena_olhar_saude_escritorio
        if cena_olhar_feito("saude_escritorio", "colar"):
            show developer_management thinking at chegada_a(760, 0.55)
            with dissolve
            developer_management "Alguém colou o lembrete da reunião de volta? Valeu. Sem ele, metade do time ia chegar atrasada."
            hide developer_management
            with dissolve
        elif cena_olhar_visto("saude_escritorio", "postit"):
            $ cena_olhar_fazer("saude_escritorio", "colar")
            "{i}Você aponta o post-it no chão para [NOME_DEVELOPER_REQUIREMENTS], que o devolve ao quadro: é o aviso da reunião de abertura, ainda hoje.{/i}"

        "{i}Você sente um misto de ansiedade e empolgação ao olhar para aquela equipe diversa e acolhedora.{/i}"
        "{i}A tarde começa rápido enquanto você conhece os processos, explora o escritório e aprende sobre as primeiras tarefas do projeto ByeByeFumo, desde o levantamento de requisitos até o planejamento de sprints no Trello.{/i}" id scene_2_escritorio_44f0cf31
        $ advance_minutes(30)

        stop music fadeout 2.0

    else:
        # Startup e Corporativo: a chegada fica na primeira cena de cada rota
        # (rota_startup / rota_corporativo, despachadas em script.rpy).
        return

    return
