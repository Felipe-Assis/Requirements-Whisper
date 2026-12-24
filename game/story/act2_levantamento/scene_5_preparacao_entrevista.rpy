label scene_5_preparacao_entrevista:
    # Manhã agitada no quarto
#     $ disponivel_developer_ai = False
#     $ disponivel_developer_coding = False
#     $ disponivel_developer_management = False
    $ disponivel_developer_requirements = False
#     $ disponivel_developer_project = False
#     $ disponivel_developer_quality = False
#     $ disponivel_developer_security = False
#     $ disponivel_developer_test = False
    play music music_home_dreamy fadein 1.0
    scene bg quarto_manha
    with dissolve

    $ set_time(10, 30)

    $ advance_minutes(7)
    play sound "audio/local/sfx/alarm_clock.ogg" volume .55
    "{i}Sexta-feira da semana 2. Você passou os últimos dias montando o roteiro da entrevista com [NOME_DEVELOPER_REQUIREMENTS]. Hoje o alarme toca mais uma vez, e você percebe que perdeu a hora.{/i}" id scene_5_preparacao_entrevista_65501ec9
    "{i}Num salto, você se veste, arruma a mochila às pressas e corre para não perder o ônibus.{/i}" id scene_5_preparacao_entrevista_aa65b802
    stop sound fadeout .2
    $ advance_minutes(5)

    scene bg transito_manha
    with (fade if im_animacoes_ligadas() else None)
    $ advance_minutes(20)
    "{i}Enquanto espera o ônibus, você sente aquele frio na barriga: hoje é dia de entrevistar os stakeholders do projeto.{/i}" id scene_5_preparacao_entrevista_fff45538
    # Do ponto: quem espera está perto e o ônibus vem crescendo do fundo da avenida.
    scene bg transito_manha_ponto
    show onibus_linha at onibus_longe
    with corte_de_plano
    "{i}O trânsito parece mais lento que o normal. Você aproveita para revisar rapidamente suas anotações no celular: perguntas sobre funcionalidades, fluxos, restrições e detalhes do dia a dia no Instituto.{/i}" id scene_5_preparacao_entrevista_093ee42c
    play sound "audio/effects/bus.ogg"
    if persistent.vida_movimento:
        show onibus_linha at onibus_para
        pause 1.8
    else:
        show onibus_linha at onibus_parado
        pause 0.8
    $ advance_minutes(10)

    play music music_office_relaxed fadein 1.0
    scene bg escritorio_interior_manha_ocupado
    with (dissolve if im_animacoes_ligadas() else None)
    $ advance_minutes(5)

    # Chegada ao escritório, developer_requirements já está lá
    show developer_requirements thinking at sa_lugar(left_zoom)
    developer_requirements "Bom dia, [player_name]! Achei que você não ia chegar... Tudo bem por aí?"
    menu (tipo="conversa"):
        "Como você responde?"
        "Desculpe o atraso, o ônibus demorou demais.":
            developer_requirements "Sem problemas! Acontece com todo mundo. O importante é estar aqui agora."
        "Fiquei revisando as perguntas no caminho para não fazer feio na entrevista!":
            $ add_friendship_point("developer_requirements", 1)
            developer_requirements "Ótimo! Proatividade faz toda diferença nessas horas. Mostra compromisso de verdade."
        "Quase perdi a hora, mas prometo que foi só hoje!":
            developer_requirements "Relaxa, não sou chefe para brigar por isso! Só não vai virar rotina, hein?"
    $ advance_minutes(3)

    "{i}Você percebe um café recém-passado na copa da empresa.{/i}" id scene_5_preparacao_entrevista_eef9f5cd
    menu (tipo="conversa"):
        "Deseja pegar um café para você e para [NOME_DEVELOPER_REQUIREMENTS]?"
        "Sim, pego dois cafés e ofereço um para ela.":
            $ add_friendship_point("developer_requirements", 1)
            "{i}Você pega duas xícaras e entrega uma para [NOME_DEVELOPER_REQUIREMENTS].{/i}" id scene_5_preparacao_entrevista_94aac7c8
            developer_requirements "Poxa, valeu! Começar o dia com café e boa companhia é ótimo."
        "Só pego para mim, preciso acordar!":
            "{i}Você pega seu café e sente o calor da xícara ajudar a despertar.{/i}" id scene_5_preparacao_entrevista_cdde4bbd
        "Prefiro não tomar café agora.":
            "{i}Você decide esperar mais um pouco antes de tomar café.{/i}" id scene_5_preparacao_entrevista_d796b2f2
    $ advance_minutes(2)

    hide developer_requirements

    # Orientação sobre a entrevista, reforço de amizade e contexto técnico
    scene bg escritorio_manha_bancada
    show developer_requirements mesa enthusiastic at sa_lugar(left_zoom)
    with corte_com_gente
    developer_requirements "Hoje você vai participar da entrevista com duas stakeholders: a [NOME_DOUTORA_1] e a [NOME_DOUTORA_2], médicas do Instituto que usam o sistema atual todos os dias."
    developer_requirements "Prepare perguntas que ajudem a entender tanto as necessidades técnicas quanto o dia a dia delas. Lembre-se: o objetivo é captar dores reais, não só o que o sistema deveria fazer."
    $ cam25_foco(0.40, 0.34, 1.16)
    developer_requirements "Perguntas abertas ajudam a extrair mais detalhes. Peça exemplos de situações reais, anote pontos-chave e não tenha medo de perguntar sobre o cotidiano — muitas vezes surgem requisitos importantes fora do roteiro!"
    developer_requirements "Aliás, seu notebook já tem um roteiro inicial e o questionário clínico do Instituto. Mas se sentir confiança, pode improvisar e aprofundar onde achar necessário. Escuta ativa é tudo!"
    $ advance_minutes(5)
    $ cam25_sai()

    $ cidade_mostrar("campus")
    with cidade_corte()
    "{i}Vocês atravessam juntos a praça do campus até o Instituto, onde as médicas atendem. O clima é de leve tensão, mas também de expectativa pelo que você pode aprender hoje.{/i}"
    hide developer_requirements

    # Transição/padding antes da próxima cena
    play music music_office_concentrated_2 fadein 0.8
    scene black
    with fade
    $ advance_minutes(15)
    $ cidade_mostrar("fachada", "instituto")
    with cidade_corte()
    "{i}Alguns minutos depois, tudo pronto para começar a entrevista...{/i}" id scene_5_preparacao_entrevista_35608a35

    return
