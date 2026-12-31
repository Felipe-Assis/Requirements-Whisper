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
            joice "(mensagem) É hj que vc manda as candidaturas, né? Tô torcendo 💛 Vai na vaga que te der mais vontade de conhecer."
            joice "(mensagem) Vou passar a semana fazendo uns estudos de roupa. Quando a gente acabar, bora tomar um café?"
            $ recados_entregar("joice_candidaturas")
            $ conversa_ler("joice")
            menu (tipo="conversa"):
                "O que você responde a Joice?"
                "Mandar um coração":
                    $ papo_responder("joice", "joice_candidaturas:eu", _("💛"))
                "Dizer que depois conta como foi":
                    $ papo_responder("joice", "joice_candidaturas:eu", _("Bora! Depois te conto como foi"))
                "Guardar e responder mais tarde":
                    pass
            hide screen joice_mensagem_abertura
            with dissolve
        "Responder depois e continuar procurando as vagas":
            $ recados_entregar("joice_candidaturas")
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
        joice "Oi! Eu sou a [NOME_JOICE], vim comparar uns desenhos com o pessoal. Senta aqui, se tiver um tempinho."
        joice "Eu estudo roupa, mas acabo reparando em tudo, até em cadeira bonita que dá dor nas costas."
        "{i}Você se senta e diz seu nome.{/i}"
        joice "Prazer! Pode empurrar a pasta, que ela não morde."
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
        joice "Ah, antes que eu esqueça: sua caneta! Guardei num bolso separado, pra ela não sumir no meio dos meus recortes. Obrigada."
        # O aviso de devolução sai com a mutação verdadeira, junto da narração.
        $ joice_devolver_caneta()
        "{i}A caneta volta para sua mochila. Ela abre o próprio estojo e mostra que agora trouxe uma reserva.{/i}"
    $ joice_camera()
    call jogos_joice_depois from _jogos_joice_depois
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
        joice "Tem dia que eu estudo em casa. Se você quiser aparecer, é só a gente combinar antes. E se preferir ficar só nos encontros daqui, tudo bem também."
        menu (tipo="conversa"):
            "Aceitar combinar uma visita quando ela estiver em casa":
                $ joice_convite_casa = True
                joice "Então olha no mapa antes de ir. Quando eu estiver fora, a gente se encontra em outro lugar."
            "Preferir os encontros no campus e no café":
                $ joice_prefere_fora = True
                joice "Combinado. Eu levo o caderno, e você só precisa aparecer."
    if im_semana_atual == 2:
        joice "Até a próxima. Gostei da companhia."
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
    joice "É um estudo pra minha coleção. Eu queria mostrar tudo de uma vez, aí olhei de longe e não enxerguei nada. Um sucesso ao contrário."
    call joice_olhar_caderno from _joice_caderno_s1
    show expression joice_sprite("laugh") as joice at joice_enquadramento()
    "{i}Ela gira uma folha e a segura com a palma para que não deslize.{/i}"
    if im_semana_atual == 1 and im_local == "joice_campus" and joice_roupa() == "campus" and time_period() != "noite":
        # Joice está pintada na ilustração: a figura sai antes e volta depois, para não aparecer dobrada.
        hide joice with dissolve
        $ cg_mostrar("j6_campus")
        window hide
        pause 1.0
        window auto
    joice "Não adianta. Eu já virei essa folha de tudo quanto é jeito e só consigo olhar pro ombro."
    $ cam25_foco(0.48, 0.5, z=1.18, t=1.8)
    "{i}Ela encosta o lápis na cintura do desenho, mas olha para você antes de marcar.{/i}"
    joice "Era aqui que eu queria que a pessoa olhasse primeiro. E o seu olho, parou onde?"
    $ cg_retirar()
    if not renpy.showing("joice"):
        show expression joice_sprite("laugh") as joice at joice_enquadramento()
        with dissolve
    menu (tipo="conversa"):
        "Olhar os rascunhos e ouvir o que ela queria destacar":
            $ joice_escolha = "ouvir"
            show expression joice_sprite("thinking") as joice at joice_enquadramento()
            "{i}Você aponta o recorte do ombro. Ela queria destacar a linha da cintura. Vocês colocam os dois desenhos lado a lado.{/i}"
            joice "Gostei! Quase todo mundo só fala que tá bonito, e você me contou o que viu. Assim eu consigo decidir o que mudar."
        "Comparar o desenho com uma tela cheia de botões":
            $ joice_escolha = "estudar"
            show expression joice_sprite("thinking") as joice at joice_enquadramento()
            joice "Acho que nas duas você tem que escolher: o que a pessoa precisa ver primeiro? Se tudo grita ao mesmo tempo, eu só quero ir embora."
            "{i}Vocês comparam as duas situações. Ela volta ao desenho e marca a linha que queria destacar.{/i}"
        "Dizer que hoje você precisa de uma conversa mais leve":
            $ joice_escolha = "pausa"
            show expression joice_sprite("caring") as joice at joice_enquadramento()
            joice "Que bom que você falou. Eu guardo os desenhos. Me conta uma coisa pequena do seu dia, vale até um almoço bom."
            menu (tipo="conversa"):
                "Contar do almoço":
                    joice "Com sobremesa? Então o dia já tá ganho!"
                "Contar de uma bobagem que fez você rir":
                    joice "Essa eu vou guardar. Amanhã eu conto pra alguém como se fosse minha."
    if item_caneta and not caneta_emprestada_para and "joice" not in caneta_gestos:
        show expression joice_sprite("neutral") as joice at joice_enquadramento()
        joice "Minha caneta resolveu falhar bem no título. Me empresta a sua até o próximo encontro? Se você for precisar dela, eu me viro com o lápis."
        menu (tipo="conversa"):
            "Emprestar a caneta":
                if joice_emprestar_caneta():
                    $ caneta_evento("emprestada", "joice")
                show expression joice_sprite("positive") as joice at joice_enquadramento()
                joice "Vou guardar no estojo. E vou devolver, hein? Essa parte é importante."
            "Ficar com a caneta para suas anotações":
                show expression joice_sprite("positive") as joice at joice_enquadramento()
                joice "Claro. O lápis tá aqui pra essas horas."
    show expression joice_sprite("positive") as joice at joice_enquadramento()
    $ cam25_sai(1.6)
    call joice_levanta from _joice_levanta_s1
    "{i}Ela separa os desenhos numa pasta.{/i}"
    return


label joice_semana_2:
    if im_local == "joice_cafe":
        "{i}[NOME_JOICE] acena de perto da mesa e espera você chegar para se sentar.{/i}"
        joice "Eu pedi um café e já olhei três vezes pra ver se era o meu. A moça tá atendendo cinco mesas, coitada. E eu aqui olhando feito boba, como se fosse chegar mais depressa!"
    else:
        joice "Trouxe café na garrafa e já abri três vezes pra ver se ainda tá quente. Não sei se eu quero beber ou só ter o que fazer com as mãos."
    if im_local == "joice_cafe" and not joice_lugar:
        $ g1_tira_gente()
        $ cam25_sai(0)
        $ joice_sentar("cafe")
        show expression joice_sprite("thinking") as joice at joice_enquadramento()
        with corte_g1
    else:
        show expression joice_sprite("thinking") as joice at joice_enquadramento()
    if joice_lugar:
        $ cam25_foco(0.53, 0.53, z=1.32, t=1.8, desfoque=5.0)
    "{i}Você ri. Ela deixa o celular virado para baixo.{/i}"
    $ joice_camera()
    joice "Agora me conta: quer falar do estágio, quer me ouvir reclamar do meu prazo ou quer só ficar um pouquinho em silêncio?"
    menu (tipo="conversa"):
        "Contar uma experiência que você já viveu no estágio":
            $ joice_escolha = "compartilhar"
            call joice_compartilhar_projeto from _joice_cafe_projeto
        "Ouvir o que está pesando no projeto dela":
            $ joice_escolha = "ouvir"
            show expression joice_sprite("neutral") as joice at joice_enquadramento()
            joice "Eu prometi ajudar numa apresentação bem na semana de rever a coleção. Agora eu tô ensaiando como pedir mais uns dias sem mandar um áudio de dez minutos."
            "{i}Você oferece ouvir o ensaio de uma mensagem curta: o que ela consegue entregar e o que vai precisar adiar. Ela troca duas palavras, mas mantém o pedido.{/i}"
            joice "Pronto. Mandar ainda é a parte difícil, mas pelo menos agora tá escrito do jeito que eu falo."
        "Ficar um pouco sem discutir trabalho":
            $ joice_escolha = "pausa"
            show expression joice_sprite("positive") as joice at joice_enquadramento()
            if im_local == "joice_cafe":
                "{i}O café chega. Joice vira o celular para baixo e se recosta devagar.{/i}"
            else:
                "{i}Joice fecha a garrafa e se recosta devagar.{/i}"
            if im_semana_atual == 2 and im_local == "joice_cafe" and joice_roupa() == "casual_preto" and time_period() != "noite":
                $ g1_escurece("j7_casual_preto")
                $ cg_mostrar("j7_casual_preto")
                window hide
                pause 1.0
                window auto
            joice "Essa cadeira é confortável ou a gente tá com medo de levantar?"
            "{i}Ela se inclina um pouco, escuta o rangido e ri antes que você responda.{/i}"
            joice "Retiro a pergunta. Ela já deu a opinião dela."
            $ g1_escurece()
            $ cg_retirar()
            menu (tipo="conversa"):
                "Ela pediu mais cinco minutos.":
                    joice "Vou respeitar. É raro um móvel me entender."
                "Eu também precisava sentar.":
                    joice "Então fica. Não precisa inventar assunto."
    show expression joice_sprite("positive") as joice at joice_enquadramento()
    if im_local == "joice_cafe":
        if joice_escolha != "pausa":
            "{i}O café chega.{/i}"
        $ cam25_foco(0.5, 0.5, z=1.06, t=3.0)
        "{i}Por alguns minutos ninguém tenta aproveitar a pausa para produzir mais alguma coisa.{/i}"
    else:
        "{i}Ela abre a garrafa e toma um gole. Por alguns minutos, a mesa do campus fica sem caderno aberto e sem pressa de fazer outra coisa.{/i}"
    return


label joice_semana_3:
    if im_local == "joice_casa":
        "{i}[NOME_JOICE] recebe você na sala. A mesa de estudo divide espaço com um canto de criação: tecidos dobrados, desenhos presos no mural e uma fita métrica enrolada num copo.{/i}"
        joice "Pode deixar a mochila ali. Só cuidado com a cadeira, que metade dos meus planos tá empilhada nela."
    else:
        "{i}[NOME_JOICE] trouxe ao campus uma pasta do seu canto de criação. Os desenhos cabem na mesa de vocês.{/i}"
        joice "Trouxe só três. Se eu trouxesse tudo, a gente ia precisar de outra sala."
    if im_local == "joice_casa":
        # Recebe de pé e senta no tapete para mostrar o desenho.
        $ joice_sentar("tapete")
        show expression joice_sprite("neutral") as joice at joice_enquadramento()
        with corte_g1
        $ joice_camera()
    show expression joice_sprite("thinking") as joice at joice_enquadramento()
    joice "Tô tentando fazer uma peça que fique bonita em movimento. Parada, no desenho, é fácil. Eu quero que a pessoa consiga sentar, andar, pegar uma coisa no alto."
    call joice_olhar_caderno from _joice_caderno_s3
    menu (tipo="conversa"):
        "Oferecer ajuda para anotar os movimentos":
            $ joice_escolha = "estudar"
            joice "Quero observar com uma peça de teste, numa pessoa de verdade. E ela tem que poder me dizer que tá apertando, mesmo se eu estiver apaixonada pelo desenho."
            joice "Aceito a ajuda, sim. Vamos anotar as perguntas? Eu escolho os movimentos que fazem sentido pra peça."
            $ favor_aceitar("concurso_joice")
            "{i}Você anota os movimentos que ela quer observar. Joice aproxima o desenho e aponta onde a costura precisa acompanhar cada gesto.{/i}"
        "Ouvir por que essa peça importa para ela":
            $ joice_escolha = "ouvir"
            show expression joice_sprite("neutral") as joice at joice_enquadramento()
            joice "Eu gosto quando a pessoa veste uma coisa e continua sendo ela. Tem roupa que faz a gente passar o dia inteiro se ajeitando pra caber na foto. Essa eu não quero fazer."
            joice "Ainda tenho muita coisa pra aprender, mas é pra esse lado que eu quero ir."
    show expression joice_sprite("positive") as joice at joice_enquadramento()
    $ joice_aproxima()
    joice "Obrigada por levar meu trabalho a sério. Tem gente que acha que moda é só escolher uma cor bonita."
    "{i}Você acompanha as perguntas dela e guarda a pasta quando ela pede. Sai conhecendo um pouco mais do trabalho que existe por trás dos desenhos.{/i}"
    return


label joice_semana_4:
    "{i}[NOME_JOICE] guardou um lugar para você na mesa do campus. Hoje ela não espalhou os desenhos.{/i}"
    if 2 in joice_encontros and joice_encontros[2]["escolha"] == "ouvir":
        joice "Lembra que eu tava tentando fazer tudo? Hoje eu trouxe uma lista menor. Não virei uma pessoa organizada de repente, só tirei duas coisas da semana."
    else:
        joice "Eu tava tentando fazer tudo na mesma semana. Hoje eu trouxe uma lista menor. Não virei uma pessoa organizada de repente, só tirei duas coisas da semana."
    show expression joice_sprite("thinking") as joice at joice_enquadramento()
    joice "E a sua semana, como foi? Sobrou um respiro no meio do estágio?"
    menu (tipo="conversa"):
        "Falar de como foi a semana no estágio":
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
                    joice "Tá bom. Eu guardo os desenhos e fico aqui com você."
        "Perguntar como ela escolheu o que adiar":
            $ joice_escolha = "ouvir"
            joice "Fiquei com o que eu tinha combinado de verdade. O resto eu tinha prometido só na minha cabeça, ninguém mais sabia."
            show expression joice_sprite("laugh") as joice at joice_enquadramento()
            joice "Minha cabeça é uma chefe bem inconveniente. Tô tentando negociar com ela."
    show expression joice_sprite("neutral") as joice at joice_enquadramento()
    if 2 in joice_encontros and joice_encontros[2]["escolha"] == "ouvir":
        joice "Ah, e eu mandei aquela mensagem que te mostrei! A pessoa respondeu 'tudo bem'. Passei dois dias com medo de duas palavras."
    call jogos_joice_pilha from _jogos_joice_pilha
    show expression joice_sprite("positive") as joice at joice_enquadramento()
    $ cam25_sai(1.6)
    if joice_escolha != "abraco":  # no abraço ela já se levantou
        call joice_levanta from _joice_levanta_s4
    joice "Semana que vem eu posso estar enrolada com os tecidos. Se não der pra sair, a gente combina outro dia."
    return


label joice_semana_5:
    if im_local == "joice_casa":
        "{i}A chuva bate na janela da sala. [NOME_JOICE] acabou de chegar e deixa o guarda-chuva fechado perto da porta, longe dos tecidos.{/i}"
        joice "A gente escapou da pior parte da chuva. Pode sentar, que hoje o canto de criação vai ficar fechado por meia hora."
    else:
        "{i}Uma chuva forte prende vocês no campus. Vocês puxam as cadeiras para longe da janela aberta e esperam o barulho diminuir.{/i}"
        joice "Bom, pelo jeito a gente vai ter que parar um pouquinho até essa chuva passar."
    if im_local == "joice_casa" and not joice_lugar:
        $ g1_tira_gente()
        $ cam25_sai(0)
        $ joice_sentar("sofa")
        show expression joice_sprite("thinking") as joice at joice_enquadramento()
        with corte_g1
        $ joice_camera()
    else:
        show expression joice_sprite("thinking") as joice at joice_enquadramento()
    joice "Não quero passar esse tempo todo olhando pra uma tela. Quer ouvir uma frustração minha, bem pequena, ou prefere contar uma sua?"
    menu (tipo="conversa"):
        "Ouvir a frustração dela":
            $ joice_escolha = "ouvir"
            joice "Separei um tecido lindo que não funciona pra peça. Passei tanto tempo escolhendo que quase fingi que funcionava. Vou guardar pra outra coisa."
            "{i}Você pergunta se ela quer uma opinião. Ela diz que agora queria só contar. Você guarda a sugestão e escuta.{/i}"
        "Falar do estágio sem pedir uma solução":
            $ joice_escolha = "compartilhar"
            call joice_compartilhar_projeto from _joice_chuva_projeto
        "Propor um intervalo sem assuntos de trabalho":
            $ joice_escolha = "pausa"
            show expression joice_sprite("neutral") as joice at joice_enquadramento()
            $ joice_janela()
            "{i}Joice acompanha uma borda escura da nuvem com o dedo no ar.{/i}"
            if im_semana_atual == 5 and im_local == "joice_casa" and joice_roupa() == "chuva" and time_period() != "noite":
                $ g1_escurece("j8_chuva")
                $ cg_mostrar("j8_chuva")
                window hide
                pause 1.0
                window auto
            joice "Aquela ali parece uma bolsa que eu ia ter vergonha de vender."
            "{i}Ela desenha uma alça invisível, inclina a cabeça e desiste com uma risada curta.{/i}"
            joice "Ficou pior. Agora parece que eu tentei."
            $ joice_camera()
            $ g1_escurece()
            $ cg_retirar()
            menu (tipo="conversa"):
                "Serve para guardar preocupação.":
                    joice "Só se tiver fundo, que hoje eu trouxe bastante."
                "Eu levaria um lanche.":
                    joice "Faz mais sentido que a minha. Eu ia sair com fome e com uma ideia ruim."
    show expression joice_sprite("positive") as joice at joice_enquadramento()
    $ joice_janela()
    if joice_lugar == "sofa":
        "{i}Entre uma fala e outra, vocês acompanham a chuva. Ela se ajeita no sofá, um pouco mais perto, e continua a conversa.{/i}"
    else:
        "{i}Entre uma fala e outra, vocês acompanham a chuva. Ela puxa a cadeira um pouco mais para perto e continua a conversa.{/i}"
    call jogos_joice_pombo from _jogos_joice_pombo
    call joice_semana_5_noite from _jc_joice_semana_5_noite
    return


label joice_semana_6:
    if im_local == "joice_casa":
        joice "Pode entrar. Separei o desenho antigo e o novo aqui na mesa, quero te mostrar uma coisa."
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
    joice "Eu tinha medo de simplificar e parecer que trabalhei menos. Só que foi de tanto trabalhar que eu consegui tirar isso."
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
            joice "Essa linha tava em tudo. Eu tirei e fiquei procurando onde ela tinha ido parar."
            "{i}Ela aproxima a versão nova sem cobrir a primeira.{/i}"
            joice "Aqui ficou melhor pra mexer o braço. Mas eu precisei daquela bagunça pra perceber."
            $ g1_escurece()
            $ cg_retirar()
            menu (tipo="conversa"):
                "Guardar as duas lado a lado.":
                    joice "Isso. Não quero que pareça que eu já comecei sabendo."
                "Pedir que conte o que mudou no teste.":
                    joice "A costura puxava aqui, ó. No papel eu só via o formato da peça. Foi só quando a pessoa se mexeu que eu reparei."
            "{i}Você acompanha a explicação. Ela guarda os dois desenhos, sem esconder o primeiro.{/i}"
        "Contar o que você precisou rever no estágio":
            $ joice_escolha = "compartilhar"
            call joice_compartilhar_projeto from _joice_revisao_projeto
    show expression joice_sprite("neutral") as joice at joice_enquadramento()
    $ joice_camera()
    joice "Hoje eu consegui parar numa versão. Amanhã eu posso até mudar de ideia, mas não vou passar a noite mexendo só pra sentir que mereci descansar."
    show expression joice_sprite("positive") as joice at joice_enquadramento()
    joice "Quer escolher uma música antes de ir? É a decisão mais difícil que sobrou na mesa."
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
    joice "Gosto dessa sombra. Parece uma estampa que muda toda vez que a gente olha."
    "{i}Joice abre a mão sob uma faixa de sombra. Quando tenta alinhar os dedos, o vento desmonta a forma.{/i}"
    if im_semana_atual == 7 and im_local == "joice_passeio" and joice_roupa() == "praia" and time_period() != "noite":
        $ g1_escurece("j10_praia")
        $ cg_mostrar("j10_praia")
        window hide
        pause 1.0
        window auto
    joice "Ficou boa! Durou meio segundo."
    joice "Essa eu não vou nem fotografar."
    $ g1_escurece()
    $ cg_retirar()
    show expression joice_sprite("thinking") as joice at joice_enquadramento()
    $ joice_aproxima()
    joice "Hoje eu queria sair sem os desenhos, e fiquei com medo de não ter assunto. Engraçado, né? A gente começa a achar que é só aquilo que tá fazendo."
    menu (tipo="conversa"):
        "Perguntar uma coisa que não tenha relação com trabalho":
            $ joice_escolha = "passear"
            show expression joice_sprite("neutral") as joice at joice_enquadramento()
            joice "Um lugar pra passar uma tarde? Uma feira de coisa antiga! Nem é pra comprar. Eu ia querer descobrir quem resolveu desenhar cada coisa daquele jeito."
            joice "E você? Onde passaria uma tarde inteira?"
            menu (tipo="conversa"):
                "Perto do mar, sem hora para voltar":
                    joice "Eu vou junto. Levo a canga, e você escolhe onde tem sombra."
                "Em casa, sem ninguém me chamar":
                    joice "Também vale. Nesse dia eu nem mando mensagem, mando no dia seguinte."
        "Dizer que você gosta da companhia mesmo sem novidades":
            $ joice_escolha = "pausa"
            show expression joice_sprite("positive") as joice at joice_enquadramento()
            joice "Eu também gosto. Até olhar folha fica melhor com você aqui."
        "Falar do estágio e perguntar se ela quer mudar de assunto":
            $ joice_escolha = "compartilhar"
            call joice_compartilhar_projeto from _joice_passeio_projeto
            joice "Gostei de ouvir. Agora vamos deixar o projeto lá e escolher por onde a gente volta?"
    show expression joice_sprite("positive") as joice at joice_enquadramento()
    if im_local == "joice_passeio":
        $ cam25_foco(0.62, 0.12, z=1.14, t=3.0, desfoque=0.0)
    if namorando():
        call namoro_palmeiras from _namoro_palmeiras
    "{i}Vocês ficam mais um pouco olhando as palmeiras.{/i}"
    return


label joice_semana_8:
    if im_local == "joice_casa":
        "{i}Na sala de [NOME_JOICE], a mesa de criação está arrumada para uma pequena comemoração. Os desenhos continuam no mural; os copos ganharam espaço entre eles.{/i}"
    else:
        "{i}[NOME_JOICE] aparece no campus com uma roupa de comemoração e uma sacola pequena. Trouxe um lanche para dividir na mesa.{/i}"
    joice "Terminei uma sequência dos meus estudos! Ainda não é uma coleção pronta, mas já é um pedaço do caminho, e eu queria comemorar."
    show expression joice_sprite("thinking") as joice at joice_enquadramento()
    $ joice_aproxima()
    joice "E você? Como é que tá fechando essas semanas? O que mais ficou na sua cabeça?"
    menu (tipo="conversa"):
        "Comemorar o trabalho dela e perguntar qual desenho ela vai guardar":
            $ joice_escolha = "celebrar"
            joice "O primeiro e esse daqui. O primeiro me lembra por que eu comecei, e esse, o que eu precisei mudar. Eu gosto dos dois."
        "Contar uma experiência que ficou com você":
            $ joice_escolha = "compartilhar"
            call joice_compartilhar_projeto from _joice_celebracao_projeto
        "Dizer que ainda está organizando o que sente":
            $ joice_escolha = "pausa"
            show expression joice_sprite("neutral") as joice at joice_enquadramento()
            joice "A gente vai conversando. Pega seu copo, que eu já quero brindar!"
    if favor_estado("versoes_joice")["concluido"]:
        show expression joice_sprite("neutral") as joice at joice_enquadramento()
        joice "E tá tudo copiado. Testei hoje cedo: abri a cópia no computador da biblioteca antes de comprar os copos."
    if current_route() in joice_projetos:
        show expression joice_sprite("neutral") as joice at joice_enquadramento()
        if current_route() == "saude":
            joice "E a Dona Amparo, como vai? Ainda tem noventa e sete, espero."
        elif current_route() == "startup":
            joice "Contei pra turma que testei um aplicativo sem sair do lugar, olhando pra um garfo. Ninguém acreditou que eu ajudei."
        else:
            joice "Se você encontrar o [NOME_CO_SOLICITANTE], pergunta da alça do colete. Eu costurei, mas quem diz se ficou bom é ele."
    show expression joice_sprite("positive") as joice at joice_enquadramento()
    $ g1_escurece("j5_casa" if im_local == "joice_casa" else "j5_campus")
    $ cg_mostrar("j5_casa" if im_local == "joice_casa" else "j5_campus")
    joice "Eu gosto de ter você por perto. Quando o desenho sai bom e quando eu só quero enfiar tudo numa gaveta."
    "{i}Vocês brindam com o que tem na mesa.{/i}"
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
                    joice "Gosto de ver o que você tá fazendo. Depois me conta o que resolveu mudar."
                else:
                    joice "Tudo bem. Depois você me mostra com calma."
                return
            "Falar do estágio sem mostrar a tela":
                pass
    $ joice_fato = joice_fato_disponivel()
    if joice_fato is None:
        show expression joice_sprite("neutral") as joice at joice_enquadramento()
        joice "E o que mais tá te dando frio na barriga?"
        menu (tipo="conversa"):
            "Errar na frente de todo mundo":
                joice "Ah, esse medo eu conheço. Eu erro primeiro na frente do manequim, que não comenta nada."
            "Não saber o que perguntar":
                joice "Então pergunta isso: ‘o que eu devia estar perguntando?’ Já me salvou numa aula."
        "{i}Você conta o que está esperando do estágio e as dúvidas que ainda tem.{/i}"
        return
    "{i}Você escolhe contar sobre [joice_fato['titulo']!t], sem nomes nem dados de quem participou.{/i}"
    $ joice_compartilhar(joice_fato["id"])
    show expression joice_sprite("thinking") as joice at joice_enquadramento()
    if current_route() == "saude":
        joice "Eu fico pensando no cuidado pra pessoa conseguir dizer o que precisa. Às vezes a tela parece organizada pra quem fez, mas é difícil pra quem tá com medo ou com pressa."
    elif current_route() == "startup":
        joice "Na tela parece só um numerozinho, mas pode ser a pessoa decidindo se tem dinheiro pra almoçar. Eu ia querer ouvir esse lado antes de escolher o que destacar."
    else:
        joice "Quando já tem uma rotina inteira funcionando, você mexe numa coisa e acaba mexendo no trabalho de alguém. Eu ia perguntar o que a pessoa precisa continuar conseguindo fazer."
    show expression joice_sprite("neutral") as joice at joice_enquadramento()
    joice "Foi isso que eu entendi, e pode ser só um pedaço. O que você achou mais difícil?"
    menu (tipo="conversa"):
        "Dizer que eu não sabia":
            joice "Eu ensaio essa frase no espelho, e na hora sai outra coisa."
        "Decidir sem ter certeza":
            joice "Sei como é. Antes de cortar tecido eu meço três vezes, e ainda corto de olho meio fechado."
    "{i}Ela escuta até o fim. Quando você perde o fio, retoma a última coisa que disse, e a conversa continua.{/i}"
    show expression joice_sprite("positive") as joice at joice_enquadramento()
    joice "Obrigada por me contar. Da próxima vez pode ser uma coisa que deu alegria também, viu?"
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
