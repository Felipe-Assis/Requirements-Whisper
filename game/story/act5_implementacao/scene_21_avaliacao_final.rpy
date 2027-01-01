label scene_21_avaliacao_final:
    $ set_available()
    $ disponivel_doutora_1 = False
    $ disponivel_doutora_2 = False

    # Transição: Manhã no escritório
    scene bg escritorio_interior_manha_ocupado
    with fade

    $ set_time(8, 30)
    $ advance_minutes(12)
    "{i}No último dia, dá para ouvir o clique do mouse lá do fundo do escritório. Na parede, o primeiro slide da apresentação aparece, some e aparece de novo.{/i}" id scene_21_avaliacao_final_b9902d91

    show developer_management serious at sa_lugar(left_zoom)
    with dissolve
    developer_management "Pessoal, caprichem na apresentação, hein? É a nossa chance de mostrar o trabalho pro Instituto!" id scene_21_avaliacao_final_754c367b
    if energia_cansaco():
        developer_management "Ontem foi puxado, eu sei. Hoje você só precisa contar o que a gente fez, do jeito que viveu."

    "{i}Você confere os slides, o protótipo rodando e revisa as anotações no notebook.{/i}" id scene_21_avaliacao_final_038e0077

    if sa_cadastro_aberta:
        show developer_requirements thinking at sa_lugar(right_zoom2)
        with dissolve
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
    scene bg onibus_dia
    with fade
    "{i}Depois do almoço fora do campus, a equipe pega o ônibus de volta ao Instituto. A cada freada, alguém segura a mochila do colega. [NOME_DEVELOPER_REQUIREMENTS] aproveita o sinal fechado para ensaiar a primeira pergunta.{/i}"

    # Chegada ao Instituto
    call cenario_chegada("instituto", forcar=True) from _cn_avaliacao_instituto
    with fade
    play sound "audio/effects/passos.ogg"
    "{i}Você desce do ônibus ainda pensando no que as médicas vão pedir para ver primeiro. Na entrada do Instituto, a equipe se junta de novo e segue pelo corredor.{/i}" id scene_21_avaliacao_final_ba0da2bb

    $ cidade_mostrar("interno", "instituto")
    with fade
    "{i}No corredor, uma avó interrompe a história que contava ao neto e deseja boa sorte ao grupo.{/i}"

    # Sala de reunião: início da apresentação
    scene bg escritorio_medica
    with fade

    show developer_requirements enthusiastic at sa_lugar(left_zoom)
    $ cg_mostrar("s6")
    developer_requirements "Chegamos! A [NOME_DOUTORA_1] e a [NOME_DOUTORA_2] já estão ali. Se elas perguntarem pelo cadastro, o que a gente consegue mostrar hoje?"

    show doutora_1 positive at sa_lugar(right_zoom)
    show doutora_2 neutral at sa_lugar(right_zoom2)
    with dissolve

    "{i}Você abre o notebook na página da entrega, com as anotações ao lado. Na tela da sala, as duas médicas acompanham a apresentação do sistema.{/i}" id scene_21_avaliacao_final_797abea0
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
        $ resultado_tech = "DevOps"
    elif "badge_team_work" in inventario:
        $ resultado_tech = "Teamwork"
    else:
        $ resultado_tech = "Padrao"

    # A avaliação é em volta da mesa, com a equipe de pé atrás.
    scene bg escritorio_medica_mesa
    show developer_requirements entrevista positive at cafe_lugar
    show doutora_1 mesa neutral at cafe_lugar
    show doutora_2 mesa neutral at cafe_lugar
    $ cam25_foco(0.25, 0.38, 1.10, t=0)
    with corte_de_plano
    $ cam25_foco(0.6, 0.38, 1.14, t=4.0)
    if _sa_avaliacao["status"] == "consistente":
        doutora_1 "Na cópia que vocês mostraram, o cadastro completo entrou, e as recusas não mexeram nas outras fichas. E a ficha sem CPF está certa, eu mesma confirmo: nome, data de nascimento e nome da mãe bastam para abrir."
        doutora_2 "E ficou tudo registrado, os cinco casos. Isso ajuda a revisar essa parte, e os outros módulos têm os testes deles."
        doutora_2 "[NOME_DEVELOPER_TEST], dessa vez eu não devolvo! Eu falei que ia cobrar."
        developer_test "Essa é sua, doutora."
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
        doutora_1 "Na próxima atualização, me avisem com antecedência. Eu preciso me organizar para o plantão."
        if _sa_avaliacao["status"] == "consistente":
            doutora_2 "E repitam aqueles cinco casos quando mexerem no cadastro, viu? Agora eu entendi como acompanhar isso com vocês."
        else:
            doutora_2 "Mas primeiro eu quero conferir esse cadastro com vocês. Só depois eu levo a revisão pro plantão."
    elif resultado_tech == "Teamwork":
        doutora_2 "Gostei de ver como vocês dividiram o trabalho. Na próxima revisão, me chamem pra ver o que muda no plantão."
    else:
        if _sa_avaliacao["status"] == "consistente":
            doutora_2 "Gostei de acompanhar vocês conferindo o cadastro. Deu pra entender o que mudou e o que cada teste mostrou."
        else:
            doutora_2 "Obrigada por ouvirem a gente contar como é o plantão. Mesmo quando ainda fica alguma dúvida, é bom poder conversar sem pressa."

    $ cam25_foco(0.5, 0.4, 1.10, t=6.0)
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
        developer_requirements "O que tá no relatório foi você que rodou e conferiu."
    elif _sa_fecho["nivel"] == "com_ajuda":
        developer_requirements "Uma parte você conferiu com a equipe, e tá escrito assim no relatório."
    else:
        developer_requirements "Ainda não tem caso aprovado pra mostrar, e tá escrito assim no relatório."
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
        with dissolve
        developer_management "Dá orgulho ver o quanto você cresceu nessas oito semanas. Foi muito bom ter você na equipe!"
        hide developer_management
        with dissolve

    # Padding: clima de celebração e encerramento da reunião
    play sound "audio/effects/aplausos.ogg"

    call scene_21_foto from _jc_scene_21_foto
    call sa_bilhete_da_mesa from _s21_bilhete_da_mesa
    # Reflexão e aprendizado final. A hora depende de quem ficou para o bilhete.
    if sol_baixo():
        scene bg onibus_tarde
    else:
        scene bg onibus_dia
    with fade
    "{i}No ônibus, a cidade passa pela janela. Você lembra do primeiro dia, quando ainda não sabia o nome de ninguém.{/i}"

    scene expression interior_exploracao_fundo("quarto") as bg
    with fade
    "{i}De volta ao quarto, você fecha o notebook. Amanhã não tem daily.{/i}" id scene_21_avaliacao_final_7f178c2b
    call vo_recado_s8 from _s21_vo

    call fecha_semana() from _fecha_scene_21_avaliacao_final
    "{i}Fim da Semana 8\n\nO ByeByeFumo está no ar.{/i}" id scene_21_avaliacao_final_96a7b387

    return

# Convite para a foto da equipe (scripts/mechanics/jogo_foto.rpy).
label scene_21_foto:
    $ cam25_corta()
    scene
    $ renpy.show("bg saude_recepcao_dia", what=cenario_cobrir("images/evolucao/interiores/saude_recepcao_dia.png"))
    with fade
    show developer_requirements enthusiastic at planos_pessoa(830, 1072, 0.585)
    show developer_coding neutral at planos_pessoa(1330, 1072, 0.585)
    with dissolve
    $ cam25_foco(0.44, 0.40, 1.10, t=1.6)
    "{i}Na saída, a equipe para na recepção do Instituto.{/i}"
    if projeto_avaliar("saude")["status"] == "consistente":
        "{i}A recepcionista que ligou para vocês na primeira tarde levanta para atender uma senhora, volta e olha a tela.{/i}"
        saude_npc_recepcao "Ó, levantei, voltei e a ficha tá aqui!"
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
