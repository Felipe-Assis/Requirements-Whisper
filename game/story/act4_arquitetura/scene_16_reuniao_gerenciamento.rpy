label scene_16_reuniao_gerenciamento:
    $ set_available("developer_project", "developer_security")

    play music music_office_focused fadein 1.0
    scene bg escritorio_interior_manha_ocupado
    with dissolve

    play sound "audio/effects/ambiente_reuniao.ogg"
    $ set_time(9, 0)
    $ advance_minutes(8)
    "{i}O novo dia começa com o time reunido em torno do quadro branco. A luz da manhã invade a sala enquanto todos ajeitam seus blocos de anotações e cafés.{/i}"

    scene bg escritorio_manha_quadro
    show developer_management serious at sa_lugar(left_zoom)
    show developer_requirements thinking at sa_lugar(right_zoom)
    with corte_de_plano

    $ cam25_foco(0.28, 0.32, 1.14)
    developer_management "Vamos revisar nosso cronograma e discutir riscos do projeto. Gerenciar bem o tempo e priorizar as tarefas é tão importante quanto codar."
    if energia_cansaco():
        developer_management "[player_name], se a semana pesou, fala. Planejar também é planejar o descanso de quem faz."
    $ cam25_foco(0.8, 0.32, 1.14)
    developer_requirements "Trouxe aqui a lista de funcionalidades e requisitos priorizados. Lembrem: nem tudo cabe na primeira entrega."

    $ cam25_sai()
    "{i}No projetor, aparece o cronograma do projeto: oito semanas, da elicitação à implantação. Algumas tarefas críticas estão destacadas em vermelho; outras, de menor prioridade, ficaram para o fim.{/i}"

    if s14_acordo_escopo == "base_primeiro":
        developer_management "Uma mudança desde a reunião de arquitetura: a integração com o Adeus Cigarro entrou no cronograma como investigação na próxima rodada, como combinamos com a [NOME_DOUTORA_1]. Sem data prometida."
    elif s14_acordo_escopo == "investigar_agora":
        developer_management "Uma mudança desde a reunião de arquitetura: reservei dois dias para investigar a integração com o Adeus Cigarro, e a primeira entrega foi para depois, como combinamos com a [NOME_DOUTORA_1]."

    # NOVO BLOCO: Discussão de andamento
    show developer_management thinking at sa_lugar(left_zoom)
    developer_management "Antes de tudo, queria ouvir vocês: como sentem o andamento do projeto até aqui?"
    menu (tipo="trabalho"):
        "Como você avalia o progresso do time?"
        "Acho que estamos no ritmo certo, entregando com qualidade.":
            show developer_requirements positive at sa_lugar(right_zoom)
            developer_requirements "Bom ouvir isso! Mas lembrem de sempre registrar obstáculos — mesmo pequenos, podem virar bola de neve."
            show developer_management thinking at sa_lugar(left_zoom)
            developer_management "Ótimo, sigamos atentos às prioridades do sprint."
        "Acredito que estamos ficando um pouco para trás no cronograma.":
            show developer_requirements serious at sa_lugar(right_zoom)
            developer_requirements "Ótima percepção! Melhor revisar tarefas pendentes e entender os gargalos antes que virem problema maior."
            show developer_management serious at sa_lugar(left_zoom)
            developer_management "Vamos ver o que ainda falta entregar. Se alguma coisa não couber no prazo, a gente conversa sobre a data."
        "Sinto que tem muito retrabalho ou dúvida sobre o que priorizar.":
            show developer_requirements thinking at sa_lugar(right_zoom)
            developer_requirements "Quando você diz que uma tarefa tá pronta, o que já foi conferido? Vamos ver se todo mundo usa o mesmo critério de pronto."
            show developer_management serious at sa_lugar(left_zoom)
            developer_management "Se a documentação ou a comunicação não estiver clara, vale dedicar um tempo para alinhar tudo."

    # Avaliação sobre o prazo (diretiva do usuário)
    show developer_management serious at sa_lugar(left_zoom)
    developer_management "E sobre o prazo: alguém acha que o cronograma está ficando apertado?"
    menu (tipo="trabalho"):
        "Como você responde sobre o prazo?"
        "Sim, algumas tarefas estão demorando mais do que o previsto.":
            show developer_coding thinking at sa_lugar(right_zoom2)
            developer_coding "Tem tarefa que cresceu no meio do caminho. Dá pra dividir algumas. Pra outras, acho que vamos ter de mudar a data."
            show developer_management thinking at sa_lugar(left_zoom)
            developer_management "Me diz quais estão passando do prazo. A gente vê o que dá pra dividir e qual data precisa mudar."
        "Ainda está sob controle, mas precisamos de atenção redobrada.":
            show developer_ai positive at sa_lugar(left_zoom_2)
            developer_ai "Se quiserem, posso ajudar automatizando alertas de progresso ou pendências."
            show developer_management base_positive at sa_lugar(left_zoom)
            developer_management "Bom! Manter vigilância evita surpresas. Qualquer dúvida, tragam antes de virar urgência."
        "Acho que alguns prazos estão folgados demais, dá para desafiar mais o time.":
            show developer_test enthusiastic at sa_lugar(right_zoom2)
            developer_test "Gosto desse espírito! Se quiserem me passar mais cenários de teste, eu topo."
            show developer_management serious at sa_lugar(left_zoom)
            developer_management "Só cuidado pra não encurtar tanto o prazo que falte tempo pra testar."

    # Limpa gerentes para nova rodada
    hide developer_management
    hide developer_requirements

    # Menu clássico sobre priorização
    scene bg escritorio_manha_bancada
    show developer_coding mesa neutral at sa_lugar(left_zoom)
    show developer_ai positive at sa_lugar(right_zoom)
    with corte_com_gente
    $ cam25_foco(0.33, 0.34, 1.18, t=4.0)
    developer_coding "Só guardem um tempo pro code review. Se tiver que mexer em alguma coisa, prefiro saber agora." id scene_16_reuniao_gerenciamento_dfb9f2e5
    $ cam25_sai()
    developer_ai "Se quiserem, posso automatizar parte do acompanhamento do progresso com scripts e alertas."
    hide developer_coding
    hide developer_ai

    menu (tipo="trabalho"):
        "Como você sugere organizar o trabalho da equipe?"
        "Priorizar tarefas de maior impacto, mesmo que sejam mais complexas.":
            $ flag_prioridade = "impacto"
            show developer_management thinking at sa_lugar(right_zoom)
            show developer_requirements mesa enthusiastic at sa_lugar(left_zoom)
            developer_management "Faz sentido. Entregando o que traz mais valor, já mostramos resultado."
            developer_requirements "Mas precisamos garantir que os requisitos estejam bem refinados para evitar retrabalho!"
        "Atacar primeiro as tarefas mais rápidas para mostrar progresso.":
            $ flag_prioridade = "entregaveis_rapidos"
            show developer_management thinking at sa_lugar(right_zoom)
            show developer_requirements mesa serious at sa_lugar(left_zoom)
            developer_management "Entregar rápido motiva o time, só não podemos perder de vista as demandas mais críticas."
            developer_requirements "E atenção para não deixar as tarefas grandes acumularem para o fim!"
        "Dividir o time em duplas para que todos avancem juntos, equilibrando desafios.":
            $ flag_prioridade = "colaborativo"
            show developer_management thinking at sa_lugar(right_zoom)
            show developer_requirements mesa positive at sa_lugar(left_zoom)
            developer_management "Gosto da ideia! Trabalho em duplas estimula troca de conhecimento."
            developer_requirements "Assim todo mundo aprende e ninguém fica sobrecarregado!"

    # Planejamento com capacidade: duas vagas para a primeira entrega.
    show developer_management serious at sa_lugar(right_zoom)
    show developer_requirements mesa thinking at sa_lugar(left_zoom)
    $ cam25_foco(0.72, 0.34, 1.16)
    developer_management "Agora vamos ao concreto. Para a primeira entrega, a equipe tem capacidade para dois itens. Só dois." id scene_16_reuniao_gerenciamento_494b6416
    $ cam25_foco(0.3, 0.34, 1.16)
    developer_requirements "As doutoras confirmaram duas dores na entrevista: perder o histórico quando o sistema trava e calcular a escala HAD na mão."
    $ cam25_sai()
    developer_management "[player_name], monte o plano. Quais itens entram?"
    call pista_lembrar("saude_p_autosave") from _pl_s16_plano

    call atividade_planejamento("saude_plano", [_("Autosave do histórico de saúde"), _("Cálculo automático da escala HAD, com aviso de resposta incompleta"), _("Gráficos 3D animados no painel"), _("Integração com o app Adeus Cigarro")], [0, 1], 2)
    $ decisao("saude_plano", planejamentos["saude_plano"]["primeira_cobertura"] == 2)

    if _return == 2:
        show developer_requirements mesa positive at sa_lugar(left_zoom)
        developer_requirements "Isso! Uma vaga pro autosave do histórico, outra pro cálculo da HAD. Se faltar resposta, o sistema avisa."
        developer_management "E o resto não some: fica no backlog, com o motivo anotado."
    elif _return == 1:
        show developer_requirements mesa serious at sa_lugar(left_zoom)
        developer_requirements "Uma das duas ficou de fora. O que a gente diz pra [NOME_DOUTORA_2] quando ela perguntar por que o extra passou na frente?"
        developer_management "Extra pode ter valor, mas a vaga vai primeiro para o que já foi confirmado."
    else:
        show developer_requirements mesa serious at sa_lugar(left_zoom)
        developer_requirements "As duas vagas foram para extras. Os gráficos 3D nem passaram na inspeção, lembra? E a integração não faz parte do que combinamos para esta entrega."
        developer_management "Na primeira entrega, o que pesa é o problema que as usuárias já vivem hoje."
    if _return != 2:
        "{i}Vocês refazem o plano juntos: as duas vagas ficam com o autosave e o cálculo da HAD. O resto volta para o backlog.{/i}"

    hide developer_management
    hide developer_requirements
    with dissolve

    # Decisão estratégica (com flag de risco)
    scene bg escritorio_manha_quadro
    show developer_management serious at sa_lugar(left_zoom)
    with corte_com_gente
    menu (tipo="trabalho"):
        "Como lidar com riscos e imprevistos?"
        "Planejar reuniões rápidas diárias para monitorar e ajustar o plano.":
            $ flag_risco = "daily"
            show developer_management serious at sa_lugar(left_zoom)
            show developer_requirements positive at sa_lugar(right_zoom)
            developer_management "Ótimo. Comunicação constante evita surpresas desagradáveis."
            developer_requirements "E se surgir dúvida, alinhamos tudo na hora!"
        "Criar um documento de riscos e revisá-lo semanalmente.":
            $ flag_risco = "documento"
            show developer_management thinking at sa_lugar(left_zoom)
            show developer_requirements thinking at sa_lugar(right_zoom)
            developer_management "Boa prática! Assim ninguém esquece dos pontos críticos."
            developer_requirements "Vale também pedir que cada membro anote possíveis riscos em suas tarefas."
        "Confiar no time para resolver problemas conforme eles aparecem.":
            $ flag_risco = "ad_hoc"
            show developer_management thinking at sa_lugar(left_zoom)
            show developer_requirements serious at sa_lugar(right_zoom)
            developer_management "Temos um time competente, mas recomendo cautela para não sermos reativos demais."
            developer_requirements "A experiência conta, mas planejamento é sempre um diferencial."

    hide developer_management
    hide developer_requirements

    # A receita que volta na semana 7 (encontros_semana7.rpy).
    call almoco_sonia from _s16_almoco_sonia

    scene bg escritorio_interior_tarde_ocupado
    with dissolve
    play sound "audio/effects/xicara_cafe.ogg"
    $ set_time(14, 30)
    "{i}Horas depois, já à tarde, o time faz uma pausa para um café rápido e revisão das decisões.{/i}"

    show developer_requirements positive at sa_lugar(left_zoom)
    show developer_management thinking at sa_lugar(right_zoom)
    $ cam25_foco(0.5, 0.36, 1.12, t=6.0)
    developer_requirements "Fechamos o cronograma. Vou anotar o que entra primeiro e o que a gente combinou fazer se der problema."
    developer_management "Vamos manter esse ritmo. Se alguma coisa travar, me chama que eu vejo com quem a gente pode resolver."
    hide developer_management
    hide developer_requirements
    show developer_quality positive at sa_lugar(center_zoom)
    with dissolve
    $ cam25_sai()
    developer_quality "Não esqueçam: registrar tudo no nosso wiki ajuda muito quem entrar depois. Documentação de gestão é qualidade também!"
    hide developer_quality with dissolve
    call joice_cel_sa_s5 from _jc_gancho_sa_s5

    "{i}Você percebe como o gerenciamento não é só tarefa do gerente, mas uma responsabilidade compartilhada. Comunicação, registro e colaboração: essas são as ferramentas de times de alta performance.{/i}"

    play music music_office_relaxed fadein 1.5
    scene bg escritorio_tarde_bancada
    with dissolve
    "{i}A reunião termina com o projeto encaminhado. Ainda resta boa parte da tarde.{/i}" id scene_16_reuniao_gerenciamento_2eb52837

    return
