label scene_18_codificacao_implementacao:
    $ set_available("developer_management", "developer_requirements", "developer_project", "developer_security")
    play music music_office_concentrated_1 fadein 1.0
    scene bg escritorio_interior_manha_ocupado
    with fade

    $ set_time(9, 0)
    $ advance_minutes(14)
    play sound "audio/effects/teclado.ogg"
    "{i}Terça-feira de manhã. A equipe já está focada: hoje é o grande dia da codificação.{/i}" id scene_18_codificacao_implementacao_d93e15c4
    "{i}Você se senta ao lado de [NOME_DEVELOPER_CODING] e [NOME_DEVELOPER_TEST]. Ambos já estão imersos no projeto.{/i}"
    if s14_acordo_escopo == "investigar_agora":
        show developer_management serious at sa_lugar(left_zoom)
        with dissolve
        developer_management "Antes de começar: a investigação do Adeus Cigarro terminou. Pra gente ter acesso, a empresa do app precisa autorizar. A [NOME_DOUTORA_1] já tem a resposta por escrito, com a nova data da entrega."
        hide developer_management with dissolve

    scene bg escritorio_manha_bancada
    show developer_coding mesa serious at sa_lugar(left_zoom)
    show developer_test enthusiastic at sa_lugar(right_zoom)
    with corte_de_plano

    $ cam25_foco(0.32, 0.34, 1.14)
    developer_coding "Vamos direto ao ponto. Aqui o código tem que ser limpo, eficiente e seguro. Nada de gambiarra, nada de copia e cola!" id scene_18_codificacao_implementacao_12ab9b39
    hide developer_test
    show developer_test confident at sa_lugar(right_zoom)
    $ cam25_foco(0.74, 0.34, 1.18)
    developer_test "Terminou um pedaço, me chama! Quero testar cada parte assim que ficar pronta." id scene_18_codificacao_implementacao_66a3bc52
    $ cam25_sai()

    # Ficha DEMO e controles de validação, sem a captura antiga.
    show screen sa_cadastro_demonstracao("ficha")
    "{i}Você revisa o layout da tela de cadastro de paciente, planejando cada campo e interação conforme os requisitos levantados. Essa interface será seu desafio do dia!{/i}"
    hide screen sa_cadastro_demonstracao
    pause 0.8

    # Mini-game: Escolha de abordagem técnica
    "{i}Você recebe a tarefa de implementar o cadastro de pacientes. Há algumas formas diferentes de resolver o problema. Como você prefere abordar?{/i}"

    $ tempo_gasto = 0
    $ bugs_detectados = 0
    $ feedback_coding = ""
    $ finalizou_no_escritorio = False

    menu (tipo="trabalho"):
        "Escolha sua abordagem:"
        "Implementar rápido, mas sem muitos comentários e testes.":
            $ tempo_gasto += 2
            $ bugs_detectados += 2
            $ feedback_coding = "A primeira versão saiu rápido, mas os testes pegaram duas falhas."
            hide developer_coding
            show developer_coding mesa serious at sa_lugar(left_zoom)
            developer_coding "Rodar, roda. Mas não dá pra entender. E se eu não entendo, quem é que vai?" id scene_18_codificacao_implementacao_36562075
            hide developer_test
            show developer_test thinking at sa_lugar(right_zoom)
            developer_test "Já achei uns bugs nos testes automatizados. Bora corrigir junto?" id scene_18_codificacao_implementacao_39c1b0ea
        "Seguir à risca as boas práticas: testes, documentação, padrão, mas demora mais.":
            $ tempo_gasto += 3
            $ bugs_detectados += 0
            $ feedback_coding = "Ficou impecável, mas demorou mais do que a gente tinha previsto. O prazo apertou!"
            hide developer_coding
            show developer_coding mesa positive at sa_lugar(left_zoom)
            developer_coding "Excelente! Esse código serve de exemplo pra equipe toda. Mas cuidado com o relógio, que o prazo não perdoa." id scene_18_codificacao_implementacao_726b4f37
            hide developer_test
            show developer_test enthusiastic at sa_lugar(right_zoom)
            developer_test "Testar código assim é uma alegria! Os testes que eu rodei passaram." id scene_18_codificacao_implementacao_f65dfe32
        "Buscar ajuda do time, fazer pair programming por notebook/telefone.":
            $ tempo_gasto += 2
            $ bugs_detectados += 1
            $ feedback_coding = "Com o time junto andou bem, mas ainda tem uns detalhes pra revisar."
            play sound "audio/effects/cell_vibration.ogg"
            show developer_ai positive at sa_lugar(center_zoom)
            developer_ai "Se precisar de um snippet pra validar dado, ou até de automação, eu te mando agora!" id scene_18_codificacao_implementacao_3bc4bd61
            show developer_quality thinking at sa_lugar(right_zoom2)
            developer_quality "E aproveita pra usar o checklist de qualidade! Ele segura muito bug bobo." id scene_18_codificacao_implementacao_871df06f
            hide developer_ai
            hide developer_quality
            hide developer_coding
            show developer_coding mesa thinking at sa_lugar(left_zoom)
            developer_coding "O código ficou bom. Mas revisa mais uma vez, vê se tá claro e se tá no padrão." id scene_18_codificacao_implementacao_528ed94b
            hide developer_test
            show developer_test confident at sa_lugar(right_zoom)
            developer_test "Apareceram uns bugs pequenos. Nada grave, mas dá uma olhada nos testes que falharam." id scene_18_codificacao_implementacao_0aa1fd74
        "Tentar uma solução super inovadora, mas mais arriscada e difícil de manter.":
            $ tempo_gasto += 4
            $ bugs_detectados += 2
            $ feedback_coding = "A ideia é criativa! Só que o código ficou difícil de entender e de corrigir."
            hide developer_coding
            show developer_coding mesa serious at sa_lugar(left_zoom)
            developer_coding "Ideia nova é legal, mas aqui eu preciso saber o que vai acontecer. Essa aí você vai ter que explicar pro time todo!" id scene_18_codificacao_implementacao_9fd3dd50
            hide developer_test
            show developer_test thinking at sa_lugar(right_zoom)
            developer_test "Achei umas falhas que eu nem esperava. E se a gente simplificar antes de entregar?" id scene_18_codificacao_implementacao_d238f357

    call sa_oficina_cadastro from _s18_oficina_cadastro
    call sa_evo_comparar_fichas from _s18_evo_comparar

    # Simulação de avanço do tempo
    scene bg escritorio_tarde_bancada
    show developer_coding mesa neutral at sa_lugar(left_zoom)
    show developer_test thinking at sa_lugar(right_zoom)
    with corte_com_gente
    $ time_at_least(15, 30)
    if tempo_gasto <= 2:
        "{i}Você termina sua implementação ainda durante a tarde, com tempo para revisar e discutir com a equipe.{/i}"
        $ finalizou_no_escritorio = True
    elif tempo_gasto <= 3:
        "{i}O tempo voa! Quando percebe, já é fim de tarde, mas ainda dá para fazer uma revisão rápida antes do expediente acabar.{/i}"
        $ finalizou_no_escritorio = True
    else:
        "{i}A tarde passa, e o módulo ainda não fechou. Falta uma parte, e o expediente está perto do fim.{/i}" id scene_18_codificacao_implementacao_b5a75190
        $ finalizou_no_escritorio = False

    # Feedback dinâmico com developer_coding e developer_test
    hide developer_coding
    show developer_coding mesa neutral at sa_lugar(left_zoom)
    $ cam25_foco(0.35, 0.32, 1.18, t=3.0)
    developer_coding "[feedback_coding]"
    $ cam25_sai()
    if bugs_detectados > 0:
        hide developer_test
        show developer_test thinking at sa_lugar(right_zoom)
        developer_test "E esses bugs, a gente acerta antes de fechar o dia? Eu te ajudo." id scene_18_codificacao_implementacao_8afc532b
    else:
        hide developer_test
        show developer_test enthusiastic at sa_lugar(right_zoom)
        developer_test "Os testes do jeito que você escolheu passaram de primeira! O que faltou na bancada eu deixei anotado à parte."

    # Listagem lida do ensaio da bancada, sem a captura antiga.
    show screen sa_cadastro_demonstracao("listagem")
    "{i}Você abre a lista de pacientes. No notebook ficam os resultados do ensaio de cadastro e o que ainda falta conferir.{/i}"
    hide screen sa_cadastro_demonstracao
    pause 0.7
    call joice_cel_sa_s6 from _jc_gancho_sa_s6

    # Tempo livre da semana 6, para todos os caminhos. Depois dele, a cena
    # volta ao escritório à noite (o caminho "terminou" não tem scene própria).
    call im_intermissao(6) from _im_saude_s6
    $ time_at_least(18, 0)
    scene bg escritorio_noite_bancada
    with dissolve
    play music music_office_relaxed fadein 1.0

    # Decisão: se não finalizou no escritório, ramifica para trabalhar em casa ou terminar no próximo dia
    if not finalizou_no_escritorio:
        play sound "audio/effects/abrindo_porta.ogg"
        scene bg transito_noite
        with (fade if im_animacoes_ligadas() else None)
        $ time_at_least(19, 40)
        "{i}Já é noite quando você deixa o escritório, com o corpo cansado e o notebook na mochila. Ainda falta terminar parte do módulo...{/i}"
        menu (tipo="trabalho"):
            "Como prefere lidar com o trabalho restante?"
            "Continuar em casa e terminar de madrugada.":
                play music music_home_reflecting fadein 1.3
                # Chove desde a saída do escritório (bg transito_noite).
                call cidade_passagem("fachada", "republica", chuva=True) from _cv_sa_virada
                scene bg quarto_noite
                with (fade if im_animacoes_ligadas() else None)
                scene bg quarto_noite_mesa
                with corte_de_plano
                "{i}Em casa, você abre o notebook na escrivaninha e segue sem pausa, entre um café e outro.{/i}"
                $ set_time(3, 10)
                "{i}Passa das três da manhã quando o último teste fica verde. Você fecha o notebook, mas a cabeça não desliga.{/i}"
                $ energia_diaria = 1
                $ energia_gastar(3, _("virou a noite"))
                $ im_hora_extra_somar(60)
            "Deixar para finalizar pela manhã, descansando e evitando erros por cansaço.":
                "{i}Você prioriza o descanso e decide acordar cedo para revisar com calma no escritório.{/i}"
                call scene_18_2_codificacao_final from _scene_18_2_codificacao_final
                return

    # Feedback positivo extra de outros NPCs, caso termine no escritório
    if finalizou_no_escritorio:
        show developer_quality positive at sa_lugar(right_zoom2)
        $ cam25_foco(0.88, 0.34, 1.18)
        developer_quality "Escrevi mais um teste pro cadastro. Roda comigo? Quero comparar com os primeiros resultados." id scene_18_codificacao_implementacao_64b18b31
        hide developer_quality
        show developer_ai positive at sa_lugar(center_zoom)
        $ cam25_foco(0.5, 0.34, 1.12)
        developer_ai "Também quero ver! Como você montou os dados do teste, [NOME_DEVELOPER_QUALITY]? E, se quiserem automatizar o build e o deploy, me chamem." id scene_18_codificacao_implementacao_586fc5c5
        $ cam25_sai()
        hide developer_ai

    "{i}Você percebe como cada escolha de implementação influencia não só o produto final, mas todo o andamento do projeto — inclusive sua rotina, saúde e a relação com os colegas.{/i}"

    # Estatísticas/mini ranking do dia
    "{i}Resumo da codificação:{/i}"
    "{i}• Tempo gasto: [tempo_gasto] unidades{/i}"
    "{i}• Bugs detectados: [bugs_detectados]{/i}"
    if bugs_detectados == 0:
        "{i}• Parabéns! Ganhou o selo 'Código sem Bugs' no inventário.{/i}"
        $ inventario.append("selo_codigo_sem_bugs")

    play sound "audio/effects/feedback_positive.ogg"
    if finalizou_no_escritorio:
        scene bg escritorio_noite_bancada
        with fade
        $ advance_minutes(21)
        "{i}O expediente termina com aquele misto de alívio e aprendizado. A cada semana, o trabalho fica mais natural e os próximos desafios assustam menos.{/i}"

        $ set_available('all')

        play music music_home_reflecting fadein 1.3
        scene bg quarto_noite
        with fade
        $ advance_minutes(17)
        $ cam25_foco(0.35, 0.45, 1.10, t=7.0, desfoque=0.0)
        "{i}Em casa, você abre o notebook e bate os resultados dos testes com as anotações da bancada.{/i}"
        $ cam25_sai()
        "{i}A teoria da faculdade, finalmente, faz sentido na prática.{/i}"
    else:
        $ set_available('all')
        scene bg quarto_manha
        with fade
        $ set_time(7, 0)
        "{i}Quando o despertador toca, parece que você acabou de deitar. O módulo está entregue, mas o cansaço cobra o preço: [NOME_DEVELOPER_TEST] já avisou no grupo que encontrou falhas para corrigir.{/i}"
        "{i}A noite em claro rendeu código, mas também os erros que só a pressa e o sono deixam passar.{/i}"

    call joice_projeto_saude from _joice_projeto_saude

    window hide
    pause 1.1
    window show

    "{i}Fim da Semana 6\n\nAprendizado: Conceitos avançados de programação e atenção à qualidade tornam o desenvolvimento mais eficiente e menos estressante.{/i}"
    "{i}Aplicar teoria na prática transforma desafios em crescimento real.{/i}"

    return
