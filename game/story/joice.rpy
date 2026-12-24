# Arco comum: uma amiga com projetos próprios, sem romance obrigatório.
label joice_apresentacao:
    if joice_intro_vista:
        return
    $ joice_intro_vista = True
    $ joice_entrada_semana = 1
    $ joice_apresentar()
    "{i}Antes de escolher uma vaga, você vê uma mensagem de [NOME_JOICE], sua amiga do campus. Ela mandou a foto de um caderno cheio de recortes e um áudio curto.{/i}"
    menu:
        "Ouvir a mensagem de [NOME_JOICE]":
            show screen joice_mensagem_abertura
            with dissolve
            joice "(mensagem) É hj que vc manda as candidaturas, né? Tô torcendo 💛 Escolhe pelo que vc quer conhecer, não só pelo nome bonito da vaga."
            joice "(mensagem) Vou passar a semana fazendo uns estudos de roupa. Quando a gente acabar, bora tomar um café?"
            "{i}Você responde com um coração e um 'depois te conto'. Não é promessa de acertar tudo. É ter para quem contar.{/i}"
            hide screen joice_mensagem_abertura
            with dissolve
        "Responder depois e continuar procurando as vagas":
            "{i}Você deixa o áudio separado para ouvir com calma. O campus continua sendo um lugar para conversar quando houver tempo.{/i}"
    return


label joice_convite_legado(semana):
    $ renpy.dynamic("joice_era_sem_convite")
    $ joice_era_sem_convite = not joice_conhecida and joice_entrada_semana is None
    $ joice_preparar_legado(semana)
    if joice_era_sem_convite and semana < 8:
        "{i}No mural da faculdade, uma nova roda de criação e conversa está anunciada para a semana seguinte. [NOME_JOICE], estudante interessada em moda e design, vai levar seus rascunhos. Você pode conhecê-la no campus, se quiser.{/i}"
    return


label joice_encontro:
    if not joice_encontro_disponivel():
        return
    $ renpy.dynamic("joice_escolha", "joice_fato", "joice_visita_local")
    $ renpy.dynamic("rw_audio_story")
    $ rw_audio_story = "joice_semana_%s" % im_semana_atual
    $ joice_visita_local = im_local
    $ joice_escolha = "conversar"
    $ disponivel_joice = False
    if campus_na_mesa():
        # A câmera desliza até a mesa e a estante entra na frente, à esquerda.
        $ cam25_foco(1.0, 0.5, t=0)
        pause 0.01
        $ cam25_foco(0.46, 0.5, t=3.5)
    # Joice recebe você de pé e se senta em seguida, dentro da semana. No primeiro encontro ela já está à mesa.
    $ joice_sentar("cafe" if im_semana_atual == 2 and not joice_conhecida else None)
    if not joice_conhecida:
        show expression joice_sprite("neutral") as joice at joice_enquadramento()
        with surge_g1
        joice "Oi. Eu sou a [NOME_JOICE]. Vim comparar uns desenhos com o pessoal. Senta aqui, se estiver com um tempinho."
        joice "Estudo as coisas que a gente veste, mas reparo em quase tudo. Inclusive em cadeira bonita que dá dor nas costas."
        "{i}Você se senta e diz seu nome.{/i}"
        joice "Prazer, [player_name]. Pode empurrar a pasta, ela não morde."
        $ joice_apresentar()
        "{i}Vocês trocam contato. Ela afasta a pasta para abrir espaço na mesa.{/i}"
    if im_local == "joice_passeio":
        # O encontro começa com ela lá adiante, na alameda.
        $ g1_folhas("galho")
        show expression joice_sprite("neutral") as joice at g1_vem(800, 0.30, 1010, 0.74)
        with surge_g1
    else:
        show expression joice_sprite("neutral") as joice at joice_enquadramento()
        with surge_g1
    if caneta_emprestada_para == "joice":
        joice "Antes que eu esqueça: sua caneta. Guardei num bolso só para ela não sumir no meio dos meus recortes. Obrigada."
        # O aviso de devolução sai com a mutação verdadeira, junto da narração.
        $ joice_devolver_caneta()
        "{i}A caneta volta para sua mochila. Ela abre o próprio estojo e mostra que agora trouxe uma reserva.{/i}"
    $ joice_camera()
    if im_semana_atual == 1:
        call joice_semana_1 from _joice_semana_1
    elif im_semana_atual == 2:
        call joice_semana_2 from _joice_semana_2
    elif im_semana_atual == 3:
        call joice_semana_3 from _joice_semana_3
    elif im_semana_atual == 4:
        call joice_semana_4 from _joice_semana_4
    elif im_semana_atual == 5:
        call joice_semana_5 from _joice_semana_5
    elif im_semana_atual == 6:
        call joice_semana_6 from _joice_semana_6
    elif im_semana_atual == 7:
        call joice_semana_7 from _joice_semana_7
    else:
        call joice_semana_8 from _joice_semana_8
    if not joice_convite_casa and not joice_prefere_fora and im_semana_atual in (1, 2, 4, 7):
        show expression joice_sprite("positive") as joice at joice_enquadramento()
        joice "Tem dias em que eu estudo em casa. Se você quiser aparecer, a gente combina antes. Também pode ficar só nos encontros daqui, sem cerimônia."
        menu (tipo="conversa"):
            "Aceitar combinar uma visita quando ela estiver em casa":
                $ joice_convite_casa = True
                joice "Então olha nossa combinação no mapa. Quando eu estiver fora, a gente se encontra em outro lugar."
            "Preferir os encontros no campus e no café":
                $ joice_prefere_fora = True
                joice "Combinado. Eu levo meu caderno, você leva sua companhia."
    if im_semana_atual == 2:
        joice "Até a próxima, [player_name]. Obrigada pela companhia."
        "{i}Vocês se despedem na porta.{/i}"
    $ joice_encontro_concluir(im_semana_atual, joice_escolha)
    $ disponivel_joice = True
    $ joice_sentar()
    $ g1_folhas()
    hide joice
    if im_local == "joice_casa" and not (plano_nome() or "").startswith("joice_casa_"):
        $ joice_plano("casa")
    elif (plano_nome() or "").startswith("campus_sala_quadro"):
        $ campus_corte("mesa")
    with dissolve
    $ cam25_sai(0.5)
    return


# A despedida no campus: ela sai da mesa e fica de pé, perto do quadro.
label joice_levanta:
    if campus_na_mesa() and joice_roupa() == "campus":
        $ campus_corte("quadro")
        show expression joice_sprite("positive") as joice at joice_enquadramento()
        with corte_g1
    return


label joice_semana_1:
    "{i}Na mesa do campus, [NOME_JOICE] espalhou recortes de tecido, lápis e três desenhos da mesma peça. Um tem tanta informação que você não sabe por onde começar.{/i}"
    joice "É um estudo para a minha coleção. Eu queria mostrar tudo de uma vez. Aí olhei de longe e não enxerguei nada. Um sucesso ao contrário."
    call joice_olhar_caderno from _joice_caderno_s1
    show expression joice_sprite("laugh") as joice at joice_enquadramento()
    "{i}Ela gira uma folha e a segura com a palma para que não deslize.{/i}"
    if im_semana_atual == 1 and im_local == "joice_campus" and joice_roupa() == "campus" and 6 <= game_hour < 18:
        # Joice está pintada na ilustração: a figura sai antes e volta depois, para não aparecer dobrada.
        hide joice with dissolve
        $ cg_mostrar("j6_campus")
        window hide
        pause 1.0
        window auto
    joice "Pronto. Virei a folha e o ombro continuou mandando na conversa."
    $ cam25_foco(0.48, 0.5, z=1.18, t=1.8)
    "{i}Ela encosta o lápis na cintura do desenho, mas olha para você antes de marcar.{/i}"
    joice "Era aqui que eu queria que o olho chegasse. Onde o seu parou?"
    $ cg_retirar()
    if not renpy.showing("joice"):
        show expression joice_sprite("laugh") as joice at joice_enquadramento()
        with dissolve
    menu (tipo="conversa"):
        "Olhar os rascunhos e ouvir o que ela queria destacar":
            $ joice_escolha = "ouvir"
            show expression joice_sprite("thinking") as joice at joice_enquadramento()
            "{i}Você aponta o recorte do ombro. Ela queria destacar a linha da cintura. Vocês colocam os dois desenhos lado a lado.{/i}"
            joice "Gostei. Você não disse só 'bonito'. Me contou o que viu. Agora consigo decidir o que quero mudar."
        "Comparar o desenho com uma tela cheia de botões":
            $ joice_escolha = "estudar"
            show expression joice_sprite("thinking") as joice at joice_enquadramento()
            joice "Acho que as duas coisas pedem uma escolha. O que a pessoa precisa perceber primeiro? Se tudo grita, eu só quero sair."
            "{i}Vocês comparam as duas situações. Ela volta ao desenho e marca a linha que queria destacar.{/i}"
        "Dizer que hoje você precisa de uma conversa mais leve":
            $ joice_escolha = "pausa"
            show expression joice_sprite("caring") as joice at joice_enquadramento()
            joice "Obrigada por falar. Eu guardo os desenhos. Me conta uma coisa pequena do seu dia; até um almoço bom vale."
            menu (tipo="conversa"):
                "Contar do almoço":
                    joice "Com sobremesa? Então o dia já está ganho."
                "Contar de uma bobagem que fez você rir":
                    joice "Essa eu vou guardar. Amanhã eu conto para alguém como se fosse minha."
    if item_caneta and not caneta_emprestada_para and "joice" not in caneta_gestos:
        show expression joice_sprite("neutral") as joice at joice_enquadramento()
        joice "Minha caneta resolveu falhar bem no título. Você pode emprestar a sua até o próximo encontro? Se precisar dela, eu uso o lápis."
        menu (tipo="conversa"):
            "Emprestar a caneta":
                if joice_emprestar_caneta():
                    $ caneta_evento("emprestada", "joice")
                show expression joice_sprite("positive") as joice at joice_enquadramento()
                joice "Vou guardar no estojo. E devolver. Essa parte é importante."
            "Ficar com a caneta para suas anotações":
                show expression joice_sprite("positive") as joice at joice_enquadramento()
                joice "Claro. O lápis está aqui justamente para essas horas."
    show expression joice_sprite("positive") as joice at joice_enquadramento()
    $ cam25_sai(1.6)
    call joice_levanta from _joice_levanta_s1
    "{i}Ela separa os desenhos numa pasta. A primeira conversa termina com espaço para a próxima, com vontade de comparar os próximos rascunhos.{/i}"
    return


label joice_semana_2:
    if im_local == "joice_cafe":
        "{i}[NOME_JOICE] acena de perto da mesa e espera você chegar para se sentar.{/i}"
        joice "Eu pedi um café e já olhei três vezes se veio o meu. A moça está atendendo cinco mesas. Minha ansiedade não faz o café correr."
    else:
        joice "Trouxe café na garrafa e já abri três vezes para ver se ainda está quente. Não sei se quero beber ou só arrumar o que fazer com as mãos."
    if im_local == "joice_cafe" and not joice_lugar:
        $ g1_tira_gente()
        $ cam25_sai(0)
        $ joice_sentar("cafe")
        show expression joice_sprite("thinking") as joice at joice_enquadramento()
        with corte_g1
    else:
        show expression joice_sprite("thinking") as joice at joice_enquadramento()
    if joice_lugar:
        $ cam25_foco(0.62, 0.5, z=1.32, t=1.8, desfoque=5.0)
    "{i}Você ri. Ela deixa o celular virado para baixo.{/i}"
    $ joice_camera()
    joice "Agora me conta: quer falar do estágio, quer me ouvir reclamar do meu prazo ou quer dividir o silêncio um pouquinho?"
    menu (tipo="conversa"):
        "Contar uma experiência que você já viveu no estágio":
            $ joice_escolha = "compartilhar"
            call joice_compartilhar_projeto from _joice_cafe_projeto
        "Ouvir o que está pesando no projeto dela":
            $ joice_escolha = "ouvir"
            show expression joice_sprite("neutral") as joice at joice_enquadramento()
            joice "Eu prometi ajudar numa apresentação justo na semana de rever a coleção. Agora estou ensaiando como pedir mais uns dias sem mandar um áudio de dez minutos."
            "{i}Você oferece ouvir o ensaio de uma mensagem curta: o que ela consegue entregar e o que vai precisar adiar. Ela troca duas palavras, mas mantém o pedido.{/i}"
            joice "Pronto. Mandar ainda é a parte difícil. Pelo menos agora está escrito como eu falo."
        "Ficar um pouco sem discutir trabalho":
            $ joice_escolha = "pausa"
            show expression joice_sprite("positive") as joice at joice_enquadramento()
            if im_local == "joice_cafe":
                "{i}O café chega. Joice vira o celular para baixo e testa o encosto com um movimento cauteloso.{/i}"
            else:
                "{i}Joice fecha a garrafa e testa o encosto com um movimento cauteloso.{/i}"
            if im_semana_atual == 2 and im_local == "joice_cafe" and joice_roupa() == "casual_preto" and 6 <= game_hour < 18:
                $ g1_escurece("j7_casual_preto")
                $ cg_mostrar("j7_casual_preto")
                window hide
                pause 1.0
                window auto
            joice "Essa cadeira é confortável ou a gente está com medo de levantar?"
            "{i}Ela se inclina um pouco, escuta o rangido e ri antes que você responda.{/i}"
            joice "Retiro a pergunta. Ela já deu opinião."
            $ g1_escurece()
            $ cg_retirar()
            menu (tipo="conversa"):
                "Ela pediu mais cinco minutos.":
                    joice "Vou respeitar. Raramente um móvel me entende."
                "Eu também precisava sentar.":
                    joice "Então fica. Não precisa inventar assunto."
    show expression joice_sprite("positive") as joice at joice_enquadramento()
    if im_local == "joice_cafe":
        if joice_escolha != "pausa":
            "{i}O café chega.{/i}"
        $ cam25_foco(0.5, 0.45, z=1.06, t=3.0)
        "{i}Por alguns minutos ninguém tenta aproveitar a pausa para produzir mais alguma coisa.{/i}"
    else:
        "{i}Ela abre a garrafa e toma um gole. Por alguns minutos, a mesa do campus fica sem caderno aberto e sem pressa de fazer outra coisa.{/i}"
    return


label joice_semana_3:
    if im_local == "joice_casa":
        "{i}[NOME_JOICE] recebe você na sala. A mesa de estudo divide espaço com um canto de criação: tecidos dobrados, desenhos presos no mural e uma fita métrica enrolada num copo.{/i}"
        joice "Pode deixar a mochila ali. Só cuidado com a cadeira: metade dos meus planos está empilhada nela."
    else:
        "{i}[NOME_JOICE] trouxe ao campus uma pasta do seu canto de criação. Os desenhos cabem na mesa de vocês.{/i}"
        joice "Trouxe só três. Se eu trouxesse tudo, a gente precisava pedir outra sala."
    if im_local == "joice_casa":
        # Recebe de pé e senta no tapete para mostrar o desenho.
        $ joice_sentar("tapete")
        show expression joice_sprite("neutral") as joice at joice_enquadramento()
        with corte_g1
        $ joice_camera()
    show expression joice_sprite("thinking") as joice at joice_enquadramento()
    joice "Estou tentando fazer uma peça que seja bonita em movimento. Parada no desenho é fácil. Quero que alguém consiga sentar, andar e pegar uma coisa no alto."
    call joice_olhar_caderno from _joice_caderno_s3
    menu (tipo="conversa"):
        "Oferecer ajuda para anotar os movimentos":
            $ joice_escolha = "estudar"
            joice "Quero observar com uma peça de teste e uma pessoa de verdade. E deixar a pessoa dizer que está apertando, mesmo se eu estiver apaixonada pelo desenho."
            joice "Aceito a ajuda. Vamos anotar as perguntas? Eu escolho os movimentos que fazem sentido pra peça."
            $ favor_aceitar("concurso_joice")
            "{i}Você anota os movimentos que ela quer observar. Joice aproxima o desenho e aponta onde a costura precisa acompanhar cada gesto.{/i}"
        "Ouvir por que essa peça importa para ela":
            $ joice_escolha = "ouvir"
            show expression joice_sprite("neutral") as joice at joice_enquadramento()
            joice "Eu gosto quando alguém veste uma coisa e continua sendo a pessoa. Não quando passa o dia inteiro ajeitando a roupa para caber na foto."
            joice "Ainda tenho muito para aprender a fazer. Mas é nessa direção que eu quero ir."
    show expression joice_sprite("positive") as joice at joice_enquadramento()
    $ joice_aproxima()
    joice "Obrigada por levar meu trabalho a sério. Às vezes falam de moda como se fosse só escolher uma cor bonita."
    "{i}Você acompanha as perguntas dela e guarda a pasta quando ela pede. Sai conhecendo um pouco mais do trabalho que existe por trás dos desenhos.{/i}"
    return


label joice_semana_4:
    "{i}[NOME_JOICE] guardou um lugar para você na mesa do campus. Hoje ela não espalhou os desenhos.{/i}"
    if 2 in joice_encontros and joice_encontros[2]["escolha"] == "ouvir":
        joice "Lembra que eu estava tentando fazer tudo? Hoje trouxe uma lista menor. Não virei uma pessoa organizada de repente; só tirei duas coisas da semana."
    else:
        joice "Eu estava tentando fazer tudo na mesma semana. Hoje trouxe uma lista menor. Não virei uma pessoa organizada de repente; só tirei duas coisas da semana."
    show expression joice_sprite("thinking") as joice at joice_enquadramento()
    joice "E você, [player_name]? Como ficou a sua semana? Sobrou um respiro no meio do estágio?"
    menu (tipo="conversa"):
        "Compartilhar uma situação concreta do estágio":
            $ joice_escolha = "compartilhar"
            call joice_compartilhar_projeto from _joice_prazos_projeto
        "Admitir que hoje precisa só de companhia":
            $ joice_escolha = "pausa"
            show expression joice_sprite("caring") as joice at joice_enquadramento()
            $ joice_aproxima()
            joice "Então eu fico aqui. Quer um abraço ou só companhia quietinha do seu lado?"
            menu (tipo="conversa"):
                "Aceitar um abraço":
                    $ joice_escolha = "abraco"
                    $ renpy.dynamic("joice_de_pe")
                    $ joice_de_pe = campus_na_mesa() and joice_roupa() == "campus"
                    if joice_de_pe:
                        # Só para o abraço ela se levanta e dá a volta na mesa.
                        $ campus_corte("quadro")
                        show joice abraco_neutral at planos_pessoa(980, 1167, 0.74)
                        with corte_g1
                        $ cam25_foco(0.51, 0.06, z=1.10, t=2.4, desfoque=6.0)
                    "{i}Vocês se abraçam por um instante. Ela espera você se afastar antes de perguntar se quer sentar.{/i}"
                    if joice_de_pe:
                        $ campus_corte("mesa")
                        show expression joice_sprite("caring") as joice at joice_enquadramento()
                        with corte_g1
                "Preferir só a companhia":
                    $ joice_escolha = "companhia"
                    joice "Está bem. Eu guardo os desenhos e fico aqui com você."
        "Perguntar como ela escolheu o que adiar":
            $ joice_escolha = "ouvir"
            joice "Fiquei com o que eu tinha combinado de verdade. O resto era uma promessa que eu tinha feito na minha cabeça e ninguém mais sabia."
            show expression joice_sprite("laugh") as joice at joice_enquadramento()
            joice "Minha cabeça é uma chefe bem inconveniente. Estou tentando negociar com ela."
    show expression joice_sprite("neutral") as joice at joice_enquadramento()
    if 2 in joice_encontros and joice_encontros[2]["escolha"] == "ouvir":
        joice "E mandei aquela mensagem que te mostrei. A pessoa respondeu 'tudo bem'. Passei dois dias com medo de duas palavras."
    show expression joice_sprite("positive") as joice at joice_enquadramento()
    $ cam25_sai(1.6)
    if joice_escolha != "abraco":  # no abraço ela já se levantou
        call joice_levanta from _joice_levanta_s4
    joice "Semana que vem posso estar enrolada com os tecidos. Se não der para sair, a gente combina outro dia."
    return


label joice_semana_5:
    if im_local == "joice_casa":
        "{i}A chuva bate na janela da sala. [NOME_JOICE] acabou de chegar e deixa o guarda-chuva fechado perto da porta, longe dos tecidos.{/i}"
        joice "Chegou antes da pior parte da chuva. Pode sentar; hoje o canto de criação vai ficar fechado por meia hora."
    else:
        "{i}Uma chuva forte prende vocês no campus. Vocês puxam as cadeiras para longe da janela aberta e esperam o barulho diminuir.{/i}"
        joice "Bom. A previsão do tempo decidiu que hoje tem pausa."
    if im_local == "joice_casa" and not joice_lugar:
        $ g1_tira_gente()
        $ cam25_sai(0)
        $ joice_sentar("sofa")
        show expression joice_sprite("thinking") as joice at joice_enquadramento()
        with corte_g1
        $ joice_camera()
    else:
        show expression joice_sprite("thinking") as joice at joice_enquadramento()
    joice "Não quero passar esse intervalo inteiro olhando uma tela. Quer me ouvir contar uma pequena frustração ou prefere falar da sua?"
    menu (tipo="conversa"):
        "Ouvir a frustração dela":
            $ joice_escolha = "ouvir"
            joice "Separei um tecido lindo que não funciona para a peça. Passei tanto tempo escolhendo que quase tentei fingir que funcionava. Vou guardar para outra coisa."
            "{i}Você pergunta se ela quer uma opinião. Ela diz que agora queria só contar. Você guarda a sugestão e escuta.{/i}"
        "Compartilhar uma preocupação, sem pedir que ela resolva":
            $ joice_escolha = "compartilhar"
            call joice_compartilhar_projeto from _joice_chuva_projeto
        "Propor um intervalo sem assuntos de trabalho":
            $ joice_escolha = "pausa"
            show expression joice_sprite("neutral") as joice at joice_enquadramento()
            $ joice_janela()
            "{i}Joice acompanha uma borda escura da nuvem com o dedo no ar.{/i}"
            if im_semana_atual == 5 and im_local == "joice_casa" and joice_roupa() == "chuva" and 6 <= game_hour < 18:
                $ g1_escurece("j8_chuva")
                $ cg_mostrar("j8_chuva")
                window hide
                pause 1.0
                window auto
            joice "Aquela parece uma bolsa que eu teria vergonha de vender."
            "{i}Ela desenha uma alça invisível, inclina a cabeça e desiste com uma risada curta.{/i}"
            joice "Ficou pior. Agora parece que eu tentei."
            $ joice_camera()
            $ g1_escurece()
            $ cg_retirar()
            menu (tipo="conversa"):
                "Serve para guardar preocupação.":
                    joice "Só se tiver fundo. Hoje eu trouxe bastante."
                "Eu levaria um lanche.":
                    joice "Prioridade correta. A minha ia sair com fome e uma ideia ruim."
    show expression joice_sprite("positive") as joice at joice_enquadramento()
    $ joice_janela()
    if joice_lugar == "sofa":
        "{i}Entre uma fala e outra, vocês acompanham a chuva. Ela se ajeita no sofá, um pouco mais perto, e continua a conversa.{/i}"
    else:
        "{i}Entre uma fala e outra, vocês acompanham a chuva. Ela puxa a cadeira um pouco mais para perto e continua a conversa.{/i}"
    call joice_semana_5_noite from _jc_joice_semana_5_noite
    return


label joice_semana_6:
    if im_local == "joice_casa":
        joice "Pode entrar. Separei o desenho antigo e o novo aqui na mesa. Quero te mostrar uma coisa."
    else:
        joice "Trouxe o desenho antigo e o novo na pasta. Olha o que mudou."
    if im_local == "joice_casa" and not joice_lugar:
        $ g1_tira_gente()
        $ cam25_sai(0)
        $ joice_sentar("tapete")
        show expression joice_sprite("thinking") as joice at joice_enquadramento()
        with corte_g1
    else:
        show expression joice_sprite("thinking") as joice at joice_enquadramento()
    "{i}No desenho novo, a peça tem menos recortes. Ao lado, uma anotação sobre movimento e conforto. Ela aponta uma costura que deixou de existir.{/i}"
    $ joice_aproxima()
    joice "Eu tinha medo de simplificar e parecer que tinha trabalhado menos. Mas foi justamente o trabalho que me deixou tirar isso."
    call joice_olhar_caderno from _joice_caderno_s6
    if im_local == "joice_casa" and joice_roupa() == "casa":
        # Do tapete, com o desenho na mão, para a mesa dela.
        $ joice_plano("joice_escrivaninha")
        $ joice_lugar = "escrivaninha"
        show expression joice_sprite("thinking") as joice at joice_enquadramento()
        with corte_g1
        $ joice_camera()
        pause 0.4
    menu (tipo="conversa"):
        "Pedir que ela conte a decisão que deu mais trabalho":
            $ joice_escolha = "ouvir"
            "{i}Joice alisa a folha mais antiga. Uma ponta insiste em levantar.{/i}"
            if im_semana_atual == 6 and im_local == "joice_casa" and joice_roupa() == "casa" and (game_hour >= 16 or game_hour < 6):
                $ g1_escurece("j9_casa_noite" if time_period() == "noite" else "j9_casa")
                $ cg_mostrar("j9_casa_noite" if time_period() == "noite" else "j9_casa")
                window hide
                pause 1.0
                window auto
            joice "Essa linha estava em tudo. Tirei e fiquei procurando onde ela tinha ido."
            "{i}Ela aproxima a versão nova sem cobrir a primeira.{/i}"
            joice "Aqui ficou melhor para mover o braço. Mas eu precisei daquela bagunça para perceber."
            $ g1_escurece()
            $ cg_retirar()
            menu (tipo="conversa"):
                "Guardar as duas lado a lado.":
                    joice "Sim. Não quero que pareça que comecei sabendo."
                "Pedir que conte o que mudou no teste.":
                    joice "A costura puxava. No papel eu só via a forma; com movimento, vi o problema."
            "{i}Você acompanha a explicação. Ela guarda os dois desenhos, sem esconder o primeiro.{/i}"
        "Compartilhar uma revisão que você viveu no estágio":
            $ joice_escolha = "compartilhar"
            call joice_compartilhar_projeto from _joice_revisao_projeto
    show expression joice_sprite("neutral") as joice at joice_enquadramento()
    $ joice_camera()
    joice "Hoje consegui parar numa versão. Amanhã ainda posso mudar de ideia, mas não vou passar a noite mexendo só para sentir que mereci descansar."
    show expression joice_sprite("positive") as joice at joice_enquadramento()
    joice "Quer escolher uma música antes de ir? Agora essa é a decisão mais difícil da mesa."
    menu (tipo="conversa"):
        "Uma calma":
            $ rw_audio_story = "escolha_joice_noite"
            joice "Boa. Hoje o dia já fez barulho demais."
        "Uma para cantar junto":
            $ rw_audio_story = "escolha_joice"
            joice "Então canta mesmo, hein? Eu começo errado, e você me corrige."
    if im_local == "joice_casa":
        "{i}Vocês ouvem até o fim, e ela acompanha você até a porta.{/i}"
    else:
        "{i}Vocês ouvem até o fim, com um fone para cada um. Ela guarda a pasta e se despede.{/i}"
    return


label joice_semana_7:
    if im_local == "joice_passeio":
        "{i}Vocês caminham pela praça das palmeiras. [NOME_JOICE] vai devagar, olhando a luz atravessar as folhas, sem tirar o celular da bolsa.{/i}"
    else:
        "{i}Pela janela da sala do campus, vocês veem a luz atravessar as folhas das palmeiras. [NOME_JOICE] deixa o celular guardado na bolsa.{/i}"
    joice "Gosto dessa sombra. Parece uma estampa que muda toda vez que a gente tenta olhar de novo."
    "{i}Joice abre a mão sob uma faixa de sombra. Quando tenta alinhar os dedos, o vento desmonta a forma.{/i}"
    if im_semana_atual == 7 and im_local == "joice_passeio" and joice_roupa() == "praia" and 6 <= game_hour < 18:
        $ g1_escurece("j10_praia")
        $ cg_mostrar("j10_praia")
        window hide
        pause 1.0
        window auto
    joice "Ficou boa. Durou meio segundo."
    joice "Hoje essa pode existir sem virar arquivo."
    $ g1_escurece()
    $ cg_retirar()
    show expression joice_sprite("thinking") as joice at joice_enquadramento()
    $ joice_aproxima()
    joice "Hoje eu queria sair sem trazer os desenhos. Fiquei com medo de não ter assunto. Engraçado como a gente começa a se resumir ao que está fazendo."
    menu (tipo="conversa"):
        "Perguntar uma coisa que não tenha relação com trabalho":
            $ joice_escolha = "passear"
            show expression joice_sprite("neutral") as joice at joice_enquadramento()
            joice "Um lugar onde eu queria passar uma tarde? Uma feira de coisas antigas. Não para comprar tudo. Para descobrir quem resolveu desenhar cada coisa daquele jeito."
            joice "E você, [player_name]? Onde passaria uma tarde inteira?"
            menu (tipo="conversa"):
                "Perto do mar, sem hora para voltar":
                    joice "Vou junto. Eu levo a canga, e você escolhe onde tem sombra."
                "Em casa, sem ninguém me chamar":
                    joice "Também vale. Nesse dia eu nem mando mensagem. Mando no dia seguinte."
        "Dizer que você gosta da companhia mesmo sem novidades":
            $ joice_escolha = "pausa"
            show expression joice_sprite("positive") as joice at joice_enquadramento()
            joice "Eu também. Até ficar olhando essas folhas fica melhor com você aqui."
        "Contar uma experiência do estágio, depois perguntar se ela quer mudar de assunto":
            $ joice_escolha = "compartilhar"
            call joice_compartilhar_projeto from _joice_passeio_projeto
            joice "Gostei de ouvir. Agora vamos deixar o projeto lá e escolher por onde a gente volta?"
    show expression joice_sprite("positive") as joice at joice_enquadramento()
    if im_local == "joice_passeio":
        $ cam25_foco(0.62, 0.12, z=1.14, t=3.0, desfoque=0.0)
    if namorando():
        call namoro_palmeiras from _namoro_palmeiras
    "{i}Vocês ficam mais um pouco olhando as palmeiras. A conversa não precisa de uma conclusão para ter valido o encontro.{/i}"
    return


label joice_semana_8:
    if im_local == "joice_casa":
        "{i}Na sala de [NOME_JOICE], a mesa de criação está arrumada para uma pequena comemoração. Os desenhos continuam no mural; os copos ganharam espaço entre eles.{/i}"
    else:
        "{i}[NOME_JOICE] aparece no campus com uma roupa de comemoração e uma sacola pequena. Trouxe um lanche para dividir na mesa.{/i}"
    joice "Terminei uma sequência dos meus estudos. Ainda não é uma coleção pronta. Mas é um pedaço do caminho que eu queria comemorar."
    show expression joice_sprite("thinking") as joice at joice_enquadramento()
    $ joice_aproxima()
    joice "E você, [player_name]? Como está fechando essas semanas? O que ficou mais na sua cabeça?"
    menu (tipo="conversa"):
        "Comemorar o trabalho dela e perguntar qual desenho ela vai guardar":
            $ joice_escolha = "celebrar"
            joice "O primeiro e esse daqui. Um me lembra por que comecei; o outro, o que precisei mudar. Posso gostar dos dois."
        "Contar uma experiência que ficou com você":
            $ joice_escolha = "compartilhar"
            call joice_compartilhar_projeto from _joice_celebracao_projeto
        "Dizer que ainda está organizando o que sente":
            $ joice_escolha = "pausa"
            show expression joice_sprite("neutral") as joice at joice_enquadramento()
            joice "A gente vai conversando. Pega seu copo, que eu já estou pronta para brindar."
    if favor_estado("versoes_joice")["concluido"]:
        show expression joice_sprite("neutral") as joice at joice_enquadramento()
        joice "E está tudo copiado. Testei hoje cedo: abri a cópia no computador da biblioteca antes de comprar os copos."
    if current_route() in joice_projetos:
        show expression joice_sprite("neutral") as joice at joice_enquadramento()
        if current_route() == "saude":
            joice "E a Dona Amparo, como vai? Ainda tem noventa e sete, espero."
        elif current_route() == "startup":
            joice "Contei para a turma que testei um aplicativo parada, olhando para um garfo. Ninguém acreditou que eu ajudei."
        else:
            joice "Se encontrar o [NOME_CO_SOLICITANTE], pergunta da alça do colete. Eu costurei, mas quem diz se ficou bom é ele."
    show expression joice_sprite("positive") as joice at joice_enquadramento()
    $ g1_escurece("j5_casa" if im_local == "joice_casa" else "j5_campus")
    $ cg_mostrar("j5_casa" if im_local == "joice_casa" else "j5_campus")
    joice "Eu gosto de ter você por perto. Nos dias de desenho bom e nos dias em que eu só quero guardar tudo numa gaveta."
    "{i}Vocês brindam com o que há na mesa. Tem coisas para comemorar e coisas ainda difíceis de contar. Há tempo para as duas.{/i}"
    $ g1_escurece()
    $ cg_retirar()
    if namorando():
        call namoro_brinde from _namoro_brinde
    return


label joice_compartilhar_projeto:
    $ renpy.dynamic("joice_previa", "joice_comentario")
    $ joice_previa = joice_previa_disponivel()
    if joice_previa is not None:
        menu (tipo="conversa"):
            "Mostrar uma cópia da interface":
                window hide
                call screen joice_previa_projeto(joice_previa)
                window auto
                if _return:
                    show expression joice_sprite("thinking") as joice at joice_enquadramento()
                    $ joice_comentario = joice_previa_comentario(joice_previa)
                    joice "[joice_comentario!t]"
                    show expression joice_sprite("positive") as joice at joice_enquadramento()
                    joice "Gosto de ver o que você está fazendo. Depois me conta o que resolveu mudar."
                else:
                    joice "Tudo bem. Depois você me mostra com calma."
                return
            "Contar uma experiência do estágio":
                pass
    $ joice_fato = joice_fato_disponivel()
    if joice_fato is None:
        show expression joice_sprite("neutral") as joice at joice_enquadramento()
        joice "E o que mais está te dando frio na barriga?"
        menu (tipo="conversa"):
            "Errar na frente de todo mundo":
                joice "Esse eu conheço. Eu erro primeiro na frente do manequim, que não comenta."
            "Não saber o que perguntar":
                joice "Então pergunta isso: ‘o que eu devia estar perguntando?’ Já me salvou numa aula."
        "{i}Você conta o que está esperando do estágio e as dúvidas que ainda tem.{/i}"
        return
    "{i}Você escolhe contar sobre [joice_fato['titulo']!t], sem nomes nem dados de quem participou.{/i}"
    $ joice_compartilhar(joice_fato["id"])
    show expression joice_sprite("thinking") as joice at joice_enquadramento()
    if current_route() == "saude":
        joice "Eu fico pensando no cuidado para uma pessoa conseguir dizer o que precisa. Às vezes uma tela parece organizada para quem fez e difícil para quem está com medo ou com pressa."
    elif current_route() == "startup":
        joice "Um número na tela parece pequeno. Mas pode ser a pessoa decidindo se tem dinheiro para almoçar. Eu queria ouvir esse lado antes de escolher o que destacar."
    else:
        joice "Quando já tem uma rotina inteira funcionando, mexer numa coisa também mexe no trabalho de alguém. Eu perguntaria o que a pessoa precisa continuar conseguindo fazer."
    show expression joice_sprite("neutral") as joice at joice_enquadramento()
    joice "Isso é o que eu entendi do que você contou. Posso estar entendendo só um pedaço. O que você achou mais difícil?"
    menu (tipo="conversa"):
        "Dizer que eu não sabia":
            joice "Eu ensaio essa frase no espelho. Na hora sai outra coisa."
        "Decidir sem ter certeza":
            joice "Sei como é. Antes de cortar tecido, eu meço três vezes e ainda corto de olho meio fechado."
    "{i}Ela escuta até o fim. Quando você perde o fio, retoma a última coisa que disse, e a conversa continua.{/i}"
    show expression joice_sprite("positive") as joice at joice_enquadramento()
    joice "Obrigada por dividir comigo. Da próxima também pode me contar uma coisa que deu alegria, viu?"
    return


label joice_olhar_caderno:
    if not renpy.loadable("images/evolucao/joice/caderno_colecao.png"):
        return
    menu (tipo="conversa"):
        "Abrir o caderno de Joice":
            $ joice_caderno_visto.add(im_semana_atual)
            window hide
            call screen joice_caderno
            if _return == "pagina":
                call pagina_joice_abrir from _pagina_joice_abrir_caderno
            window auto
        "Continuar a conversa":
            pass
    return
