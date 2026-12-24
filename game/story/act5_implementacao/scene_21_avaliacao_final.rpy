label scene_21_avaliacao_final:
    $ set_available()
    $ disponivel_doutora_1 = False
    $ disponivel_doutora_2 = False

    play music music_home_reflecting fadein 1.0
    # Transição: Manhã no escritório
    scene bg escritorio_interior_manha_ocupado
    with fade

    $ set_time(8, 30)
    $ advance_minutes(12)
    "{i}O último dia começa. O escritório está mais silencioso que o normal; todos preparam documentos e apresentações para o grande encontro de entrega.{/i}"

    show developer_management serious at sa_lugar(left_zoom)
    developer_management "Pessoal, caprichem na apresentação. É nossa chance de mostrar o valor do nosso trabalho ao Instituto!"
    if energia_cansaco():
        developer_management "E, [player_name]: ontem foi puxado. Hoje você só precisa contar o que fizemos, do jeito que viveu."

    "{i}Você confere os slides, o protótipo rodando e revisa as anotações no notebook.{/i}" id scene_21_avaliacao_final_038e0077

    if sa_cadastro_aberta:
        show developer_requirements thinking at sa_lugar(right_zoom2)
        if sa_cadastro_pronto():
            developer_requirements "Lembra da ficha que era gravada antes do aviso? Sua sequência e os cinco casos ficaram no caderno. Quero mostrar como você chegou à correção, não só a tela pronta."
        elif sa_cadastro_provisorio_confirmado():
            developer_requirements "Separei as pendências da sua bancada. Na apresentação, vamos mostrar o que foi conferido e o que ainda precisa ser repetido. Isso também faz parte da entrega."
        else:
            developer_requirements "A alternativa sem CPF ficou como pergunta aberta na sua bancada. Vou levar essa dúvida à equipe clínica junto com o seu rastro de testes."
        hide developer_requirements

    # Tempo livre da semana 8 (manhã até o almoço). A música da cena volta
    # sozinha no fim; a linha seguinte já troca o fundo.
    call im_intermissao(8) from _im_saude_s8

    # Transição: trajeto até o instituto
    $ set_time(14, 0)
    play sound "audio/effects/bus.ogg"
    scene bg onibus_tarde
    with (fade if im_animacoes_ligadas() else None)
    "{i}Depois de um almoço de comemoração fora do campus, a equipe pega o ônibus de volta, rumo ao Instituto. O trânsito do Rio de Janeiro, como sempre, é imprevisível. Todos revisam mentalmente os pontos principais da apresentação.{/i}"

    # Chegada ao Instituto
    call cenario_chegada("instituto", forcar=True) from _cn_avaliacao_instituto
    with (fade if im_animacoes_ligadas() else None)
    play sound "audio/effects/passos.ogg"
    "{i}Você desce do ônibus e segue com o grupo até a sala de reuniões do Instituto, sentindo a responsabilidade pesar — e o orgulho também.{/i}"

    $ cidade_mostrar("interno", "instituto")
    with cidade_corte()
    "{i}No corredor, uma avó interrompe a história que contava ao neto e deseja boa sorte ao grupo.{/i}"

    # Sala de reunião: início da apresentação
    scene bg escritorio_medica
    with dissolve

    show developer_requirements enthusiastic at sa_lugar(left_zoom)
    $ cg_mostrar("s6")
    developer_requirements "Chegamos! A [NOME_DOUTORA_1] e a [NOME_DOUTORA_2] já estão aguardando. Respirem fundo — o trabalho está pronto para ser mostrado!"

    show doutora_1 positive at sa_lugar(right_zoom)
    show doutora_2 neutral at sa_lugar(right_zoom2)

    "{i}A equipe se organiza. Você apresenta o sistema, mostrando as principais funcionalidades, relatórios, telas e os diferenciais do projeto. Os stakeholders acompanham atentos.{/i}"
    $ cg_retirar()

    $ projeto_registrar_resultado_historico("saude")
    window hide
    call screen projeto_painel("saude", em_cena=True, publicar=True)
    window auto
    $ amizade_total = sum(get_friendship_point(cid) for cid in route_team("saude"))
    $ final_grade = final_saude()
    $ _sa_avaliacao = projeto_avaliar("saude")

    # Apresentação: decisões técnicas e flags
    if "docker" in inventario or "badge_devops" in inventario:
        "{i}Você destaca a adoção de novas tecnologias que facilitam o uso e a manutenção do sistema, mesmo que explique de maneira simples para os presentes.{/i}" id scene_21_avaliacao_final_9ba9ca26
        $ resultado_tech = "DevOps"
    elif "badge_team_work" in inventario:
        "{i}Você valoriza o trabalho em equipe, destacando que todos colaboraram para o projeto funcionar para quem realmente usa no dia a dia.{/i}" id scene_21_avaliacao_final_41772c7a
        $ resultado_tech = "Teamwork"
    else:
        "{i}Você enfatiza como ouvir os usuários e testar junto fez toda diferença na construção do sistema.{/i}" id scene_21_avaliacao_final_f4669367
        $ resultado_tech = "Padrao"

    # A avaliação é em volta da mesa, com a equipe de pé atrás.
    scene bg escritorio_medica_mesa
    show developer_requirements entrevista positive at cafe_lugar
    show doutora_1 mesa neutral at cafe_lugar
    show doutora_2 mesa neutral at cafe_lugar
    $ cam25_foco(0.25, 0.38, 1.10, t=0)
    with corte_com_gente
    $ cam25_foco(0.6, 0.38, 1.14, t=4.0)
    if _sa_avaliacao["status"] == "consistente":
        doutora_1 "Na cópia demonstrada, o cadastro completo entrou e as recusas preservaram as fichas. A alternativa sem CPF seguiu o acordo."
        doutora_2 "Os cinco casos estão registrados. Isso ajuda a revisar esse fluxo; os outros módulos têm seus próprios testes."
    elif _sa_avaliacao["status"] == "revisao":
        doutora_1 "Há uma falha crítica observada na cópia. Não vamos aprovar esse cadastro enquanto ela permanecer."
        doutora_2 "Separem a correção e repitam os casos. A entrega guarda o que vimos hoje."
    elif _sa_avaliacao["status"] == "pendente":
        doutora_1 "A demonstração tem pendências. Vamos conferir os casos que faltam antes de concluir sobre esse fluxo."
        doutora_2 "Uma pergunta ainda sem resposta continua como pergunta no documento."
    else:
        doutora_1 "Não temos uma revisão da bancada incorporada à demonstração. Não posso avaliar esses casos só pelos slides."
        doutora_2 "Vamos manter esse limite visível no relatório."

    $ cam25_sai()
    # Volta ao acordo de escopo da scene_14 (integração com o Adeus Cigarro).
    if s14_acordo_escopo == "base_primeiro":
        doutora_1 "E sobre o Adeus Cigarro: confesso que fiquei chateada na hora. Mas o autosave e as escalas eram mesmo o mais urgente. Agora quero marcar aquela investigação da integração."
    elif s14_acordo_escopo == "investigar_agora":
        doutora_1 "E obrigada por terem investigado a integração com o Adeus Cigarro antes de prometer. Esperar alguns dias valeu: agora sei o que dá para fazer e o que depende do outro app."

    if resultado_tech == "DevOps":
        doutora_1 "Na próxima atualização, me avisem com antecedência. Plantão não combina com surpresa."
        if _sa_avaliacao["status"] == "consistente":
            doutora_2 "E repitam aqueles cinco casos quando o cadastro mudar. Agora eu entendi como acompanhar isso com vocês."
        else:
            doutora_2 "Primeiro quero conferir esse cadastro com vocês, antes de levar a revisão para o plantão."
    elif resultado_tech == "Teamwork":
        doutora_2 "Dá pra ver que vocês trabalharam juntos mesmo. Todo mundo ficou envolvido, e isso deixa o sistema com a cara do nosso Instituto."
        doutora_1 "Quando a equipe conversa de verdade com a gente, todo mundo ganha."
    else:
        if _sa_avaliacao["status"] == "consistente":
            doutora_2 "Gostei de acompanhar vocês conferindo o cadastro. Ficou claro o que mudou e o que cada teste mostrou."
        else:
            doutora_2 "Obrigada por escutarem a nossa rotina. Mesmo quando falta uma resposta, ajuda poder conversar sem pressa."
        doutora_1 "Organização e escuta são as melhores partes desse projeto."

    $ _sa_despedida = projeto_epilogo_texto("saude")
    $ cam25_foco(0.5, 0.4, 1.10, t=6.0)
    "[_sa_despedida]"
    if projeto_relacoes("saude")["proxima"]:
        doutora_1 "Obrigada por terem mantido a conversa aberta. Vamos combinar a próxima revisão juntos."
    else:
        doutora_1 "Obrigada pelo trabalho. O relatório ajuda a próxima conversa a começar pelos fatos."
    $ cam25_sai()
    # Fechamento: o que foi observado, o que segue aberto e a próxima checagem.
    $ _sa_fecho = sa_evo_fechamento()
    $ _sa_evid = _sa_fecho["evidencia"]
    $ _sa_pend = _sa_fecho["pendencia"]
    $ _sa_prox = _sa_fecho["proxima"]
    show developer_requirements entrevista enthusiastic
    if _sa_fecho["nivel"] == "propria":
        developer_requirements "O que está no relatório você rodou e conferiu na sua sequência. Isso é evidência sua, e uma correção não apaga o que você tentou primeiro."
    elif _sa_fecho["nivel"] == "com_ajuda":
        developer_requirements "Você conferiu uma parte com a equipe. Na próxima, tenta repetir sem apoio. Assim a gente vê o que já ficou claro."
    else:
        developer_requirements "Você leu, anotou e conversou, mas a cópia não chegou a ser demonstrada. Isso é revisão, e o relatório mantém essa diferença."
    $ cam25_foco(0.25, 0.4, 1.10)
    developer_requirements "[_sa_evid]"

    # A câmera só anda depois do dissolve: juntos, eles mostrariam as pessoas dobradas.
    show developer_requirements entrevista positive
    with None
    show developer_coding positive at consulta_atras(700) behind developer_requirements, doutora_1, doutora_2
    with dissolve
    $ cam25_foco(0.38, 0.34, 1.12)
    developer_coding "Ainda temos trabalho pela frente. [_sa_pend]"
    show developer_test positive at consulta_atras(1250) behind doutora_1, doutora_2
    with dissolve
    $ cam25_sai()
    developer_test "Já deixei o próximo passo anotado. [_sa_prox]"
    if projeto_relacoes("saude")["proxima"]:
        developer_test "Gostei de trabalhar com você. Podemos continuar essa conversa depois da apresentação."

    # Final especial se amizade total máxima
    if amizade_total >= 50:
        hide developer_test
        show developer_management enthusiastic at consulta_atras(1250) behind doutora_1, doutora_2
        developer_management "Orgulho de ver como você evoluiu como profissional e colega. O time é a prova de que colaboração faz a diferença!"
        hide developer_management

    # Padding: clima de celebração e encerramento da reunião
    play sound "audio/effects/aplausos.ogg"
    "{i}A reunião termina com os resultados e os próximos passos registrados. As oito semanas foram cheias de encontros, tentativas e revisões.{/i}"

    call scene_21_foto from _jc_scene_21_foto
    # Reflexão e aprendizado final
    scene bg onibus_tarde
    with (dissolve if im_animacoes_ligadas() else None)
    "{i}No ônibus, a cidade passa pela janela. Você pensa em tudo que viveu: erros, acertos, amizades, superações, aprendizado e, principalmente, a confiança que foi ganhando pelo caminho.{/i}"

    scene expression interior_exploracao_fundo("quarto") as bg
    with dissolve
    "{i}De volta ao quarto, fecha o notebook e sente um misto de alívio, orgulho e vontade de recomeçar — já imaginando o próximo projeto.{/i}"

    window hide
    pause 1.1
    window show

    "{i}Fim da Semana 8 — Projeto entregue, ciclo concluído.{/i}"
    "{i}Você percebeu que a prática consolidou tudo que aprendeu na universidade, e que agora tem base para encarar os próximos desafios.{/i}"
    "{i}Lembre-se: na Engenharia de Software, aprender com o time, ouvir o usuário e revisar cada detalhe são diferenciais para qualquer projeto de sucesso.{/i}"

    return

# Convite para a foto da equipe (scripts/mechanics/jogo_foto.rpy).
label scene_21_foto:
    $ cam25_corta()
    scene
    $ renpy.show("bg saude_recepcao_dia", what=cenario_cobrir("images/evolucao/interiores/saude_recepcao_dia.png"))
    with dissolve
    show developer_requirements enthusiastic at planos_pessoa(830, 1072, 0.585)
    show developer_coding neutral at planos_pessoa(1330, 1072, 0.585)
    with dissolve
    $ cam25_foco(0.44, 0.40, 1.10, t=1.6)
    "{i}Na saída, a equipe para na recepção do Instituto.{/i}"
    developer_requirements "Espera! A equipe inteira na recepção, no mesmo horário. Isso nunca aconteceu. Foto!"
    $ cam25_foco(0.70, 0.40, 1.10, t=1.6)
    developer_coding "Deixo o celular no balcão, disparando sozinho. Vinte e quatro vezes. Programar timer eu sei."
    $ cam25_sai(1.0)
    menu (tipo="conversa"):
        "Escolher a foto da equipe":
            hide developer_requirements
            hide developer_coding
            with dissolve
            show developer_coding corrida at foto_vem(1330, 1072, 0.585)
            "{i}[NOME_DEVELOPER_CODING] apoia o celular, aperta o botão e corre. Ninguém ali tinha visto [NOME_DEVELOPER_CODING] correr.{/i}"
            hide developer_coding
            with dissolve
            call jc_foto_jogo("saude") from _jc_scene_21_foto_jogo
        "Deixar que [NOME_DEVELOPER_REQUIREMENTS] escolha":
            "{i}[NOME_DEVELOPER_CODING] aperta o botão e corre. O celular dispara vinte e quatro vezes. Em quase todas, alguém está rindo ou de olho fechado.{/i}"
            developer_requirements "Deixa comigo. Levo as vinte e quatro para casa e volto com uma."
    hide developer_requirements
    hide developer_coding
    with dissolve
    return
