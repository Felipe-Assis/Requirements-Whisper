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
    developer_management "Pessoal, caprichem na apresentação, hein? É a nossa chance de mostrar o trabalho pro Instituto!" id scene_21_avaliacao_final_754c367b
    if energia_cansaco():
        developer_management "Ontem foi puxado, eu sei. Hoje você só precisa contar o que a gente fez, do jeito que viveu."

    "{i}Você confere os slides, o protótipo rodando e revisa as anotações no notebook.{/i}" id scene_21_avaliacao_final_038e0077

    if sa_cadastro_aberta:
        show developer_requirements thinking at sa_lugar(right_zoom2)
        if sa_cadastro_pronto():
            developer_requirements "Lembra dos cinco casos? Sua sequência tá no caderno. Vou mostrar quais fichas entraram na cópia e por que as recusadas ficaram de fora."
        elif sa_cadastro_provisorio_confirmado():
            developer_requirements "Separei o que ficou pendente na sua bancada. Na apresentação, a gente mostra o que já conferiu e o que ainda precisa testar de novo."
        else:
            developer_requirements "Ficou aquela pergunta do cadastro sem CPF. Vou levar a dúvida e as suas anotações dos testes pra equipe clínica."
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
    developer_requirements "Chegamos! Olha lá a [NOME_DOUTORA_1] e a [NOME_DOUTORA_2] esperando. Respira fundo, gente, que o trabalho tá pronto!"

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
        "{i}Você conta como a equipe preparou o pacote e automatizou a publicação. Na próxima atualização, dá para repetir os mesmos passos.{/i}" id scene_21_avaliacao_final_9ba9ca26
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
        doutora_1 "Na cópia que vocês mostraram, o cadastro completo entrou, e as recusas não mexeram nas outras fichas. E a ficha sem CPF está certa, eu mesma confirmo: nome, data de nascimento e nome da mãe bastam para abrir."
        doutora_2 "E ficou tudo registrado, os cinco casos. Isso ajuda a revisar essa parte, e os outros módulos têm os testes deles."
    elif _sa_avaliacao["status"] == "revisao":
        doutora_1 "Eu vi uma falha crítica nessa cópia. Enquanto ela estiver aí, a gente não aprova esse cadastro."
        doutora_2 "Corrijam isso separado e rodem os casos de novo. E no relatório deixem o que a gente viu hoje, tá?"
    elif _sa_avaliacao["status"] == "pendente":
        doutora_1 "A demonstração ainda tem pendências. Quero conferir os casos que faltam antes de dizer se essa parte está boa."
        doutora_2 "O que ficou sem resposta vai pro documento, e depois a gente confirma."
    else:
        doutora_1 "Vocês não trouxeram a revisão da bancada para a demonstração. Só pelos slides, eu não tenho como avaliar esses casos."
        doutora_2 "Então a gente escreve no relatório que esses casos ficaram sem avaliação."

    $ cam25_sai()
    # Volta ao acordo de escopo da scene_14 (integração com o Adeus Cigarro).
    if s14_acordo_escopo == "base_primeiro":
        doutora_1 "E sobre o Adeus Cigarro: confesso que fiquei chateada na hora. Mas o autosave e as escalas eram mesmo o mais urgente. Agora quero marcar aquela investigação da integração."
    elif s14_acordo_escopo == "investigar_agora":
        doutora_1 "E obrigada por terem investigado a integração com o Adeus Cigarro antes de prometer. Valeu esperar alguns dias. Agora eu sei o que dá para fazer e o que depende do outro app."

    if resultado_tech == "DevOps":
        doutora_1 "Na próxima atualização, me avisem com antecedência. Plantão não combina com surpresa."
        if _sa_avaliacao["status"] == "consistente":
            doutora_2 "E repitam aqueles cinco casos quando mexerem no cadastro, viu? Agora eu entendi como acompanhar isso com vocês."
        else:
            doutora_2 "Mas primeiro eu quero conferir esse cadastro com vocês. Só depois eu levo a revisão pro plantão."
    elif resultado_tech == "Teamwork":
        doutora_2 "Gostei de ver como vocês dividiram o trabalho. Na próxima revisão, me chamem pra ver o que muda no plantão."
        doutora_1 "Quando a equipe conversa de verdade com a gente, todo mundo sai ganhando." id scene_21_avaliacao_final_9de1cc6b
    else:
        if _sa_avaliacao["status"] == "consistente":
            doutora_2 "Gostei de acompanhar vocês conferindo o cadastro. Deu pra entender o que mudou e o que cada teste mostrou."
        else:
            doutora_2 "Obrigada por escutarem a nossa rotina. Mesmo quando falta uma resposta, é bom poder conversar sem pressa."
        doutora_1 "Vocês se organizaram e ouviram a gente. Isso é o melhor desse projeto." id scene_21_avaliacao_final_4094140e

    $ _sa_despedida = projeto_epilogo_texto("saude")
    $ cam25_foco(0.5, 0.4, 1.10, t=6.0)
    "[_sa_despedida]"
    if projeto_relacoes("saude")["proxima"]:
        doutora_1 "Obrigada por continuarem ouvindo a gente. Vamos marcar logo a próxima revisão?"
    else:
        doutora_1 "Obrigada pelo trabalho. Com esse relatório, a próxima conversa já começa pelo que aconteceu."
    $ cam25_sai()
    # Fechamento: o que foi observado, o que segue aberto e a próxima checagem.
    $ _sa_fecho = sa_evo_fechamento()
    $ _sa_evid = _sa_fecho["evidencia"]
    $ _sa_pend = _sa_fecho["pendencia"]
    $ _sa_prox = _sa_fecho["proxima"]
    show developer_requirements entrevista enthusiastic
    if _sa_fecho["nivel"] == "propria":
        developer_requirements "O que tá no relatório você rodou e conferiu na sua sequência, é evidência sua. E a correção não apaga o que você tentou primeiro."
    elif _sa_fecho["nivel"] == "com_ajuda":
        developer_requirements "Uma parte você conferiu com a equipe. Na próxima, tenta repetir sem ajuda, e a gente vê o que já ficou claro."
    else:
        developer_requirements "Você leu, anotou, conversou, mas a cópia não chegou a ser demonstrada. Isso é revisão, e tá escrito assim no relatório."
    $ cam25_foco(0.25, 0.4, 1.10)
    developer_requirements "[_sa_evid]"

    # A câmera só anda depois do dissolve: juntos, eles mostrariam as pessoas dobradas.
    show developer_requirements entrevista positive
    with None
    show developer_coding positive at consulta_atras(700) behind developer_requirements, doutora_1, doutora_2
    with dissolve
    $ cam25_foco(0.38, 0.34, 1.12)
    developer_coding "Ainda tem trabalho pela frente. [_sa_pend]"
    show developer_test positive at consulta_atras(1250) behind doutora_1, doutora_2
    with dissolve
    $ cam25_sai()
    developer_test "Já deixei o próximo passo anotado. [_sa_prox]"
    if projeto_relacoes("saude")["proxima"]:
        developer_test "Gostei de trabalhar com você! Depois da apresentação a gente continua essa conversa?"

    # Final especial se amizade total máxima
    if amizade_total >= 50:
        hide developer_test
        show developer_management enthusiastic at consulta_atras(1250) behind doutora_1, doutora_2
        developer_management "Dá orgulho ver o quanto você cresceu nessas oito semanas. Foi muito bom ter você na equipe!"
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
    developer_requirements "Espera! A equipe inteira na recepção, no mesmo horário? Isso nunca aconteceu. Foto!"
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
            developer_requirements "Deixa comigo. Levo as vinte e quatro pra casa e volto com uma."
    hide developer_requirements
    hide developer_coding
    with dissolve
    return
