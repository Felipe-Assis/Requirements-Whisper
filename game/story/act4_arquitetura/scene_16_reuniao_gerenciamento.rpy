# O combinado para imprevistos: "daily", "documento" ou "ad_hoc". Volta na crise da semana 8 (scene_20).
default flag_risco = ""

label scene_16_reuniao_gerenciamento:
    $ set_available("developer_project", "developer_security")

    scene bg escritorio_interior_manha_ocupado
    with fade

    play sound "audio/effects/ambiente_reuniao.ogg"
    $ set_time(9, 0)
    $ advance_minutes(8)
    "{i}Pouco depois das nove, o sol bate bem no meio do quadro branco. Você inclina a cabeça para ler a primeira linha. Do outro lado da mesa, mais duas cabeças se inclinam.{/i}" id scene_16_reuniao_gerenciamento_45a5bd90
    if ligacoes.get("heitor_s4") == "perdida":
        $ ligacao_explicar("heitor_s4")
        "{i}Perto da porta, um guarda-chuva preto pendurado. Na etiqueta há uma lista de nomes. Ao lado do seu está escrito: ‘não atendeu’.{/i}"
    elif ligacoes.get("heitor_s4"):
        "{i}Perto da porta, um guarda-chuva preto pendurado, com uma etiqueta: ‘Dono localizado na quinta ligação.’{/i}"

    scene bg escritorio_manha_quadro
    show developer_management serious at sa_lugar(left_zoom)
    show developer_requirements thinking at sa_lugar(right_zoom)
    with corte_de_plano

    $ cam25_foco(0.28, 0.32, 1.14)
    developer_management "Bom dia, gente. Vamos rever o cronograma e os riscos do projeto? Eu sei que vocês querem voltar pro código, mas decidir o que vem primeiro é tão importante quanto programar." id scene_16_reuniao_gerenciamento_a233d7a8
    if energia_cansaco():
        developer_management "Se a semana pesou, me fala. O descanso de vocês também entra no planejamento."
    $ cam25_foco(0.8, 0.32, 1.14)
    developer_requirements "Trouxe a lista de funcionalidades e requisitos, já em ordem de prioridade. Só que nem tudo cabe na primeira entrega." id scene_16_reuniao_gerenciamento_b2988256

    $ cam25_sai()
    "{i}No projetor, aparece o cronograma do projeto: oito semanas, da elicitação à implantação. Algumas tarefas críticas estão destacadas em vermelho; outras, de menor prioridade, ficaram para o fim.{/i}"

    if s14_acordo_escopo == "base_primeiro":
        developer_management "Mudou uma coisa desde a reunião de arquitetura: a integração com o Adeus Cigarro entrou no cronograma como investigação, na próxima rodada, como a gente combinou com a [NOME_DOUTORA_1]. Data ninguém prometeu."
    elif s14_acordo_escopo == "investigar_agora":
        developer_management "Mudou uma coisa desde a reunião de arquitetura: eu reservei dois dias pra investigar a integração com o Adeus Cigarro, e a primeira entrega ficou pra depois, como a gente combinou com a [NOME_DOUTORA_1]."

    # NOVO BLOCO: Discussão de andamento
    show developer_management thinking at sa_lugar(left_zoom)
    developer_management "Mas antes eu quero ouvir vocês. Como é que o projeto tá indo até aqui?" id scene_16_reuniao_gerenciamento_7552a2f4
    menu (tipo="trabalho"):
        "Como você avalia o progresso do time?"
        "Acho que estamos no ritmo certo, entregando com qualidade.":
            show developer_requirements positive at sa_lugar(right_zoom)
            developer_requirements "Bom ouvir isso! Mas se aparecer um obstáculo, anota, mesmo que seja pequeno. Isso cresce rápido." id scene_16_reuniao_gerenciamento_29e6d711
            show developer_management thinking at sa_lugar(left_zoom)
            developer_management "Ótimo. A gente segue nas prioridades do sprint." id scene_16_reuniao_gerenciamento_149d5d7c
        "Acredito que estamos ficando um pouco para trás no cronograma.":
            show developer_requirements serious at sa_lugar(right_zoom)
            developer_requirements "Que bom que você falou. Vamos olhar o que tá pendente e onde tá travando, antes que o problema cresça." id scene_16_reuniao_gerenciamento_83d9e061
            show developer_management serious at sa_lugar(left_zoom)
            developer_management "Me passem o que ainda falta entregar. Se alguma coisa não couber no prazo, a gente conversa sobre a data." id scene_16_reuniao_gerenciamento_a7d97863
        "Sinto que tem muito retrabalho ou dúvida sobre o que priorizar.":
            show developer_requirements thinking at sa_lugar(right_zoom)
            developer_requirements "Quando você diz que uma tarefa tá pronta, o que já foi conferido? Vamos ver se todo mundo usa o mesmo critério de pronto."
            show developer_management serious at sa_lugar(left_zoom)
            developer_management "Se a documentação não tá clara, ou se a gente não tá se falando direito, vale separar um tempo pra acertar isso." id scene_16_reuniao_gerenciamento_7bb82150

    # Avaliação sobre o prazo (diretiva do usuário)
    show developer_management serious at sa_lugar(left_zoom)
    developer_management "E o prazo? Alguém acha que o cronograma tá ficando apertado?" id scene_16_reuniao_gerenciamento_3269e592
    menu (tipo="trabalho"):
        "Como você responde sobre o prazo?"
        "Sim, algumas tarefas estão demorando mais do que o previsto.":
            show developer_coding thinking at sa_lugar(right_zoom2)
            with dissolve
            developer_coding "Tem tarefa que cresceu no meio do caminho. Dá pra dividir algumas, mas em outras acho que a gente vai ter que mudar a data." id scene_16_reuniao_gerenciamento_e03ba09c
            show developer_management thinking at sa_lugar(left_zoom)
            developer_management "Me diz quais estão passando do prazo. A gente vê o que dá pra dividir e qual data precisa mudar."
        "Ainda está sob controle, mas precisamos de atenção redobrada.":
            show developer_ai positive at sa_lugar(left_zoom_2)
            with dissolve
            developer_ai "Se quiserem, eu faço um aviso automático pra mostrar o que já andou e o que ainda tá pendente." id scene_16_reuniao_gerenciamento_db5de1d2
            show developer_management base_positive at sa_lugar(left_zoom)
            developer_management "Boa, assim ninguém leva susto. E qualquer dúvida, me tragam antes de virar urgência." id scene_16_reuniao_gerenciamento_1e7ea4e5
        "Acho que alguns prazos estão folgados demais, dá para desafiar mais o time.":
            show developer_test enthusiastic at sa_lugar(right_zoom2)
            with dissolve
            developer_test "Gosto assim! Têm mais cenário de teste pra mim? Eu topo." id scene_16_reuniao_gerenciamento_f13fa2e8
            show developer_management serious at sa_lugar(left_zoom)
            developer_management "Só cuidado pra não encurtar demais e depois faltar tempo pra testar." id scene_16_reuniao_gerenciamento_cb567fab

    # Limpa gerentes para nova rodada
    hide developer_management
    hide developer_requirements

    # Menu clássico sobre priorização
    scene bg escritorio_manha_bancada
    show developer_coding mesa neutral at sa_lugar(left_zoom)
    show developer_ai positive at sa_lugar(right_zoom)
    with corte_de_plano
    $ cam25_foco(0.33, 0.34, 1.18, t=4.0)
    developer_coding "Só guardem um tempo pro code review. Se tiver que mexer em alguma coisa, prefiro saber agora." id scene_16_reuniao_gerenciamento_dfb9f2e5
    $ cam25_sai()
    developer_ai "Qual tarefa vocês querem acompanhar primeiro? Eu testo um aviso automático nela." id scene_16_reuniao_gerenciamento_9c2929bb
    hide developer_coding
    hide developer_ai
    with dissolve

    menu (tipo="trabalho"):
        "Como você sugere organizar o trabalho da equipe?"
        "Priorizar tarefas de maior impacto, mesmo que sejam mais complexas.":
            $ flag_prioridade = "impacto"
            show developer_management thinking at sa_lugar(right_zoom)
            show developer_requirements mesa enthusiastic at sa_lugar(left_zoom)
            with dissolve
            developer_management "Faz sentido. A gente entrega o que mais importa e já mostra resultado." id scene_16_reuniao_gerenciamento_f0064e3c
            developer_requirements "Só que esses requisitos têm que ficar bem refinados, senão a gente vai fazer duas vezes!" id scene_16_reuniao_gerenciamento_7271463c
        "Atacar primeiro as tarefas mais rápidas para mostrar progresso.":
            $ flag_prioridade = "entregaveis_rapidos"
            show developer_management thinking at sa_lugar(right_zoom)
            show developer_requirements mesa serious at sa_lugar(left_zoom)
            with dissolve
            developer_management "Entregar rápido anima o time. Mas não dá pra perder de vista o que é mais crítico." id scene_16_reuniao_gerenciamento_8c10f9c4
            developer_requirements "Cuidado pra tarefa grande não ficar toda pro final, hein?" id scene_16_reuniao_gerenciamento_07cb1939
        "Dividir o time em duplas para que todos avancem juntos, equilibrando desafios.":
            $ flag_prioridade = "colaborativo"
            show developer_management thinking at sa_lugar(right_zoom)
            show developer_requirements mesa positive at sa_lugar(left_zoom)
            with dissolve
            developer_management "Gosto da ideia. Em dupla, um ensina o outro." id scene_16_reuniao_gerenciamento_5570f4dc
            developer_requirements "Gostei também, ninguém fica com o peso todo nas costas!" id scene_16_reuniao_gerenciamento_1d4fd908

    # Planejamento com capacidade: duas vagas para a primeira entrega.
    show developer_management serious at sa_lugar(right_zoom)
    show developer_requirements mesa thinking at sa_lugar(left_zoom)
    $ cam25_foco(0.72, 0.34, 1.16)
    developer_management "Agora, na prática: pra primeira entrega, a equipe dá conta de dois itens. Só dois." id scene_16_reuniao_gerenciamento_494b6416
    $ cam25_foco(0.3, 0.34, 1.16)
    developer_requirements "Na entrevista, as doutoras confirmaram duas coisas que atrapalham muito: perder o histórico quando o sistema trava e calcular a escala HAD na mão."
    $ cam25_sai()
    developer_management "Monta o plano pra gente? Quais itens entram?"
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
        developer_management "O extra pode até ser bom, mas a vaga vai primeiro pro que já foi confirmado."
    else:
        show developer_requirements mesa serious at sa_lugar(left_zoom)
        developer_requirements "As duas vagas foram pra extras. Os gráficos 3D nem passaram na inspeção, lembra? E a integração não tá no que a gente combinou pra essa entrega."
        developer_management "Na primeira entrega, o que pesa é o problema que as doutoras já têm hoje."
    if _return != 2:
        "{i}Vocês refazem o plano juntos: as duas vagas ficam com o autosave e o cálculo da HAD. O resto volta para o backlog.{/i}"

    hide developer_management
    hide developer_requirements

    # Decisão estratégica (com flag de risco)
    scene bg escritorio_manha_quadro
    show developer_management serious at sa_lugar(left_zoom)
    with corte_de_plano
    menu (tipo="trabalho"):
        "Como lidar com riscos e imprevistos?"
        "Planejar reuniões rápidas diárias para monitorar e ajustar o plano.":
            $ flag_risco = "daily"
            show developer_management serious at sa_lugar(left_zoom)
            with None
            show developer_requirements positive at sa_lugar(right_zoom)
            with dissolve
            developer_management "Ótimo. Se a gente se falar todo dia, dá pra descobrir mais cedo quando alguma coisa não tá indo bem." id scene_16_reuniao_gerenciamento_4386b88c
            developer_requirements "Surgiu dúvida, a gente já resolve na hora!" id scene_16_reuniao_gerenciamento_5deaa2ba
        "Criar um documento de riscos e revisá-lo semanalmente.":
            $ flag_risco = "documento"
            $ disponivel_developer_project = False
            show developer_management thinking at sa_lugar(left_zoom)
            with None
            show developer_project serious at sa_lugar(right_zoom)
            with dissolve
            developer_management "Boa. Toda semana a gente olha de novo, e ninguém esquece os pontos críticos." id scene_16_reuniao_gerenciamento_aea5f17b
            developer_project "Cada um anota o risco da própria tarefa. A minha, por exemplo, é a cópia dos dados. Se ela falhar, o que a gente perde?" id scene_16_reuniao_gerenciamento_60b255ed
            hide developer_project
            $ disponivel_developer_project = True
        "Confiar no time para resolver problemas conforme eles aparecem.":
            $ flag_risco = "ad_hoc"
            show developer_management thinking at sa_lugar(left_zoom)
            with None
            show developer_requirements serious at sa_lugar(right_zoom)
            with dissolve
            developer_management "O time é bom, eu confio. Só não quero a gente vivendo de apagar incêndio." id scene_16_reuniao_gerenciamento_76d4dc7a
            developer_requirements "A experiência ajuda, mas eu ainda prefiro ter um plano." id scene_16_reuniao_gerenciamento_b285190f

    hide developer_management
    hide developer_requirements

    # A receita que volta na semana 7 (encontros_semana7.rpy).
    call almoco_sonia from _s16_almoco_sonia

    scene bg escritorio_interior_tarde_ocupado
    with passa_o_tempo
    play sound "audio/effects/xicara_cafe.ogg"
    $ set_time(14, 30)
    "{i}Horas depois, já à tarde, o time faz uma pausa para um café rápido e revisão das decisões.{/i}"

    show developer_requirements positive at sa_lugar(left_zoom)
    show developer_management thinking at sa_lugar(right_zoom)
    with dissolve
    $ cam25_foco(0.5, 0.36, 1.12, t=6.0)
    developer_requirements "Cronograma fechado! Vou anotar o que entra primeiro e o que a gente combinou fazer se der problema." id scene_16_reuniao_gerenciamento_85a7ae80
    developer_management "Vamos manter esse ritmo. Se alguma coisa travar, me chama e eu vejo quem pode resolver."
    hide developer_management
    hide developer_requirements
    show developer_quality positive at sa_lugar(center_zoom)
    with dissolve
    $ cam25_sai()
    developer_quality "Põe tudo lá no wiki, gente! Quem chegar depois precisa entender como a gente decidiu esses prazos. Pra mim, documentação de gestão também conta na qualidade." id scene_16_reuniao_gerenciamento_62af1165
    hide developer_quality with dissolve
    call joice_cel_sa_s5 from _jc_gancho_sa_s5

    scene bg escritorio_tarde_bancada
    with passa_o_tempo
    "{i}A reunião termina com o projeto encaminhado. Ainda resta boa parte da tarde.{/i}" id scene_16_reuniao_gerenciamento_2eb52837

    return
