# O corpo da história está em favor_historia_concurso_joice_cena. Este envelope garante a limpeza da cena (sprites
# de pessoas e animais) em qualquer saída: recusa, adiamento, folha cancelada ou fim normal. Só some o que a
# história trouxe; o fundo e as imagens que o chamador já tinha na tela ficam como estavam.
label favor_historia_concurso_joice(etapa="preparar"):
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    call favor_historia_concurso_joice_cena(etapa) from _favor_historia_concurso_joice_cena
    $ fh_cena_ok = _return
    $ cam25_sai(0)
    $ favor_cena_restaurar(fh_cena_antes)
    $ localidades_conteudo_limpar()
    return fh_cena_ok

label favor_historia_concurso_joice_cena(etapa="preparar"):
    $ set_available("all")
    # Roupa da rotina da semana (no evento, a de passeio) e sem antecipar resultado nem peça nova.
    if etapa == "preparar":
        # A peça na cadeira fica no meio do ateliê e é por ela que a conversa passa.
        $ atelie_corte("livre")
        $ concurso_objeto("peca_cadeira_original", 660, 911, 0.45)
        show expression favor_joice_imagem("thinking") as joice at g1_pe(1260, 0.74)
        with corte_de_plano
        $ cam25_foco(0.6, 0.35, z=1.06, t=3.0)
        joice "Tem um concurso no Mercado das Oficinas. Passei duas vezes pelo cartaz fingindo que tava olhando a loja do lado, e na terceira eu peguei o regulamento."
        joice "Quero levar aquela peça que eu venho estudando. São quarenta e cinco minutos no ateliê, e você vai anotando enquanto eu observo. Topa?"
        call favor_historia_convite("concurso_joice")
        if not _return:
            joice "Se não der, eu vou mesmo assim e depois te conto."
            hide joice
            $ localidades_conteudo_limpar()
            return False
        "{i}No encontro combinado, [NOME_FAVOR_NINA], amiga de [NOME_JOICE], chega ao ateliê para a prova. A peça descansa sobre uma cadeira. [NOME_FAVOR_NINA] já está com a versão de teste, costurada num retalho estampado. Ela prende o cabelo e olha para a prancheta na sua mão.{/i}"
        # Três distâncias: Nina perto, a peça no meio e Joice mais ao fundo.
        $ atelie_corte("livre")
        $ concurso_objeto("peca_cadeira_original", 1010, 825, 0.38)
        show favor_nina neutral at g1_pe(560, 0.72)
        show expression favor_joice_imagem("neutral") as joice at g1_pe(1440, 0.62)
        with corte_de_plano
        favor_nina "Posso sentar antes de vocês me olharem com essa cara de pesquisa?"
        favor_nina "É você que anota tudo, né? A [NOME_JOICE] me avisou. Então anota: eu vim de sapato confortável."
        call convivencia_trocar_contato("favor_nina")
        $ cam25_foco(0.76, 0.3, z=1.2, t=1.0)
        joice "Senta, por favor! Sentar é justamente uma das coisas que eu quero ver."
        $ g1_tira_gente()
        $ cam25_sai(0)
        show favor_nina cadeira_neutral at planos_pessoa(720, 1180, 0.66)
        show expression favor_joice_imagem("thinking") as joice at g1_pe(1440, 0.62)
        with corte_de_plano
        "{i}Ela senta, ajeita a barra e levanta, sem que ninguém toque na roupa que está vestindo.{/i}"
        show favor_nina explicando at g1_pe(700, 0.74)
        $ cam25_foco(0.38, 0.28, z=1.14, t=1.6)
        favor_nina "Aqui puxa quando eu levanto o braço, ó. Em pé, parada, eu gosto. Mas é só sentar que eu tenho que ficar ajeitando a roupa."
        show favor_nina neutral at g1_pe(700, 0.74)
        call screen favor_folha(_("A cadeira entra no desenho"), [(_("Desenho antigo"), _("O recorte que Joice quer preservar atravessa a área apontada por Nina.")), (_("Costura marcada"), _("Nina relatou tensão ao levantar o braço. A careta sozinha não explica o que sentiu.")), (_("Cadeira"), _("O caimento muda ao sentar. A pessoa pode parar a observação a qualquer momento."))], [("repetir", _("Pedir uma repetição, se estiver confortável"), _("Nina aceita repetir uma vez, devagar, e depois tirar a peça. Anotar esse movimento apenas.")), ("relato", _("Parar e comparar com a peça fora do corpo"), _("Guardar o relato e apontar o desenho. Nenhuma nova prova é atribuída a Nina.")), ("esconder", _("Sugerir esconder essa área na foto"), _("Uma mudança de ângulo não altera a tensão da costura. Conversar com Joice antes de decidir."))], origem=_("Observação da mesma peça da semana 3"), imagem=favor_historia_asset("peca_cadeira"))
        if _return is False:
            joice "Tudo bem. A gente continua a prova outro dia."
            hide joice
            $ localidades_conteudo_limpar()
            return False
        if _return == "esconder":
            joice "Eu até acho um ângulo bonito, mas a costura vai continuar puxando. Quero resolver a roupa antes da foto."
            menu (tipo="conversa"):
                "Pedir uma repetição confortável e encerrar":
                    $ favor_escolher("concurso_joice", "observacao", "repetir")
                    show favor_nina reacao at g1_pe(700, 0.74)
                    favor_nina "Uma vez só, devagar. Depois eu quero tirar."
                "Parar e guardar o relato":
                    $ favor_escolher("concurso_joice", "observacao", "relato")
                    show favor_nina reacao at g1_pe(700, 0.74)
                    favor_nina "Melhor! Assim eu aponto na peça, sem ficar puxando a roupa em mim."
        else:
            $ favor_escolher("concurso_joice", "observacao", _return)
            show favor_nina reacao at g1_pe(700, 0.74)
            favor_nina "Combinado. E se não entender, me pergunta, que a minha careta também pode ser fome."
        "{i}Você entrega as anotações a [NOME_JOICE]. Ela marca a linha, sem cortar o tecido ainda.{/i}"
        $ cam25_foco(0.75, 0.3, z=1.24, t=1.6)
        joice "Vou pensar e dormir antes de desmanchar qualquer coisa. Hoje eu tô defendendo essa linha como se ela pagasse aluguel!"
        $ favor_escolher("concurso_joice", "observacao_entregue", True)
        $ favor_retornar("concurso_joice", "preparar")
    elif etapa == "confirmar":
        $ campus_corte("mesa")
        show expression campus_joice_mesa("thinking") as joice at campus_enquadramento()
        with corte_de_plano
        joice "Tirei a linha! Testei, desmanchei, e só aceitei depois de dormir. Agora eu quero escolher como mostrar a versão mais simples."
        $ localidades_conteudo_mostrar("atelie", "confirmar")
        call screen favor_folha(_("Ficha do Mercado das Oficinas"), [(_("Peça autoral em estudo"), _("Protótipos aceitos com limites declarados. A inscrição não exige uma coleção pronta.")), (_("Depois da revisão"), _("O recorte removido não volta para nenhuma modalidade. Evento na semana 7; escolha confirmada com Joice."))], [("acabada", _("Sugerir uma versão menor e acabada"), _("Competir com menos acessórios; mostrar caminhar e sentar. Menos variedade, mais acabamento.")), ("prototipo", _("Sugerir o protótipo com limites declarados"), _("Estudo em desenvolvimento. O processo fica visível; o acabamento ainda pesa na avaliação.")), ("aberta", _("Sugerir a mostra sem julgamento"), _("Retirar a modalidade competitiva dentro do prazo. Sem júri; mais tempo de conversa."))], origem=_("Autoria e decisão final de Joice"), imagem=favor_historia_asset("ficha_regulamento", "artefatos"))
        if _return is False:
            joice "Sem pressa, a gente decide isso outro dia."
            hide joice
            $ localidades_conteudo_limpar()
            return False
        $ favor_escolher("concurso_joice", "modalidade", _return)
        show expression campus_joice_mesa("positive") as joice
        $ cam25_foco(0.55, 0.32, z=1.16, t=1.8, desfoque=4.0)
        joice "Vou por esse caminho. Sua opinião me ajudou, mas quem assina sou eu."
        "{i}Vocês escolhem mostrar a peça no manequim. Não precisam de uma autorização de retrato de [NOME_FAVOR_NINA] para isso.{/i}"
        $ favor_escolher("concurso_joice", "imagem", "peca_manequim")
        $ favor_retornar("concurso_joice", "confirmar")
    elif etapa == "evento":
        # Joice ao lado do manequim; quem visita chega pelo primeiro plano, de costas.
        $ concurso_objeto("manequim_joice", 1420, 985, 0.84)
        show expression favor_joice_imagem("neutral") as joice at g1_pe(1010, 0.74)
        with corte_de_plano
        "{i}O salão do Mercado das Oficinas está cheio. [NOME_JOICE] guardou um lugar para você ao lado do manequim com a peça.{/i}"
        joice "Ai, que bom que você veio! Eu falo primeiro do que mudei ou mostro logo a peça?"
        menu (tipo="conversa"):
            "Mostra a peça":
                joice "Boa! Aí eles me perguntam e eu só respondo."
            "Fala do que mudou":
                joice "Então fica com o desenho antigo na mão. Se eu travar, você levanta ele."
            "Respira primeiro":
                joice "Nossa, isso eu tinha esquecido."
        $ g1_escurece("j3")
        $ cg_mostrar("j3")
        joice "Ai, não! Passei a semana inteira tirando o que sobrava e olha eu aqui, com um fio pendurado no vestido!"
        "{i}Ela encontra um fio na lateral do vestido, tira e respira quando chamam seu nome.{/i}"
        $ g1_escurece()
        $ cg_retirar()
        $ cam25_foco(0.62, 0.3, z=1.08, t=2.6)
        if favor_historia_valor("concurso_joice", "modalidade") == "acabada":
            # No palco ninguém é nomeado: Nina aceitou ser observada, não ser citada diante do júri.
            if favor_historia_valor("concurso_joice", "observacao") == "repetir":
                joice "Eu reduzi os recortes por causa de dois movimentos que a gente observou: sentar e levantar o braço."
            elif favor_historia_valor("concurso_joice", "observacao") == "relato":
                joice "Me contaram onde a costura puxava, aí eu fui no desenho e reduzi os recortes ali."
            else:
                joice "Reduzi os recortes que mais prendiam."
            $ cam25_foco(0.73, 0.4, z=1.22, t=1.8, desfoque=4.0)
            "{i}O júri elogia a clareza e pede mais variedade. A peça não fica entre as premiadas.{/i}"
            $ cam25_foco(0.53, 0.25, z=1.16, t=1.6)
            joice "Variedade foi justo o que eu tirei pra conseguir terminar. Fiquei um pouco frustrada. Mas eu ainda gosto dela."
            $ favor_escolher("concurso_joice", "resultado", "sem_classificacao")
        elif favor_historia_valor("concurso_joice", "modalidade") == "prototipo":
            joice "Nesta versão, essa parte já tá resolvida. O acabamento daqui ainda tá em estudo."
            show concurso_visitante at concurso_visita
            "Visitante" "Posso ver o desenho anterior?"
            $ cam25_foco(0.68, 0.32, z=1.14, t=1.6)
            joice "Pode! Ele veio junto."
            "{i}O comentário do júri reconhece o processo e aponta acabamento pendente. Não há prêmio.{/i}"
            $ favor_escolher("concurso_joice", "resultado", "processo_acabamento_pendente")
        else:
            show concurso_visitante at concurso_visita
            "Visitante" "Por que você tirou justo essa linha?"
            joice "Você tem cinco minutos?"
            "Visitante" "Tenho."
            $ cam25_foco(0.55, 0.25, z=1.1, t=1.4)
            joice "Cuidado, que eu conto tudo!"
            if favor_historia_valor("concurso_joice", "observacao") == "repetir":
                joice "Na prova, era só a pessoa sentar ou levantar o braço que a costura puxava. Por isso eu tirei aquela linha."
            elif favor_historia_valor("concurso_joice", "observacao") == "relato":
                joice "Quem provou a peça me contou onde puxava, e eu fui conferir no desenho."
            $ favor_escolher("concurso_joice", "resultado", "mostra_sem_juri")
        hide concurso_visitante
        with dissolve
        $ cam25_sai(1.8)
        "{i}Quando o salão começa a esvaziar, você ajuda [NOME_JOICE] a cobrir o manequim. Vocês se despedem na porta.{/i}"
        $ favor_escolher("concurso_joice", "presenca_evento", True)
        $ favor_retornar("concurso_joice", "evento")
    elif etapa == "relato":
        # Só o relato: nada do salão aparece para quem não foi.
        $ campus_corte("quadro")
        show expression favor_joice_imagem("neutral") as joice at g1_pe(1000, 0.68)
        with corte_de_plano
        $ cam25_foco(0.55, 0.2, z=1.12, t=2.8)
        joice "Senti sua falta lá, mas consegui apresentar! Levei os dois desenhos e a peça no manequim. Depois eu quero te mostrar o comentário que recebi."
        $ cam25_foco(0.52, 0.24, z=1.22, t=1.8, desfoque=4.0)
        joice "O que você quer saber primeiro?"
        menu (tipo="conversa"):
            "O que falaram da peça":
                joice "Vou contar sem enfeitar."
            "Como você ficou":
                joice "Tremi no começo. Depois me perguntaram da costura, e aí eu esqueci de tremer."
        # Quem não foi ao evento ouve o resultado de Joice; o jogo não o registra como visto.
        if favor_historia_valor("concurso_joice", "modalidade") == "acabada":
            joice "O júri elogiou a clareza e pediu mais variedade. Prêmio eu não ganhei."
        elif favor_historia_valor("concurso_joice", "modalidade") == "prototipo":
            joice "O júri gostou de ver como eu fiz, mas disse que faltava acabamento. Não levei prêmio."
        elif favor_historia_valor("concurso_joice", "modalidade") == "aberta":
            joice "Era a mostra sem júri. Eu conversei um monte com quem parou pra olhar."
        $ cam25_sai(2.0)
        "{i}Você ouve como foi, do começo ao fim.{/i}"
        $ favor_escolher("concurso_joice", "presenca_evento", False)
        $ favor_escolher("concurso_joice", "relato_recebido", True)
        $ favor_retornar("concurso_joice", "relato")
    elif etapa == "retorno":
        $ campus_corte("mesa")
        show expression campus_joice_mesa("thinking") as joice at campus_enquadramento()
        with corte_de_plano
        joice "Eu queria gostar de tudo ao mesmo tempo: da peça, do resultado, de como eu falei. Por enquanto eu gostei de uns pedaços."
        if favor_historia_valor("concurso_joice", "presenca_evento"):
            joice "E você, o que viu, olhando de longe?"
            menu (tipo="conversa"):
                "Que a barra não saiu do lugar":
                    joice "Não saiu mesmo! Eu fiquei olhando pra ela o tempo todo."
                "Que você falou depressa, mas bem":
                    joice "Depressa eu sei que foi. Mas esse ‘bem’ eu vou guardar."
                "Que ainda falta acabamento":
                    joice "Falta mesmo. Pelo menos agora eu sei onde."
        else:
            joice "E você? Quando termina uma coisa, gosta dela logo ou demora?"
            menu (tipo="conversa"):
                "Demoro para gostar":
                    joice "Ai, que alívio! Achei que era defeito meu."
                "Gosto logo e me arrependo depois":
                    joice "Comigo é ao contrário! Tirando a média, dá uma pessoa tranquila."
        if favor_historia_valor("concurso_joice", "modalidade") == "aberta":
            joice "Ainda fiquei curiosa com o concurso. Mas gostei de ter ido assim, sem júri."
        else:
            joice "Não fiquei entre as premiadas. Quero falar um pouco disso, e depois a gente escolhe um lanche."
        $ cam25_foco(0.44, 0.42, z=1.14, t=2.0)
        "{i}Ela põe o desenho antigo e o simplificado juntos. Aponta onde a peça agora deixa a pessoa sentar sem ajeitar a barra.{/i}"
        $ cam25_foco(0.55, 0.3, z=1.1, t=1.8)
        joice "Olhando rápido parece pouca coisa. Mas deu um trabalho..."
        $ favor_retornar("concurso_joice", "retorno")
        $ favor_concluir("concurso_joice", "observacao_e_retorno_apresentacao")
        call favor_historia_presente("concurso_joice", "amostra_tecido", _("Joice oferece uma amostra do tecido realmente usado, presa à cópia do recorte simplificado. A peça inteira continua com ela."))
        call favor_historia_acesso("concurso_joice", _("Joice quer ver se tem mesa no ateliê para testar um retalho. A visita só acontece com horário livre e autorização até o fim da semana 8."))
    elif etapa == "continuidade":
        # As duas do outro lado da mesa; o tecido vem até perto de você.
        $ atelie_corte("mesa")
        show favor_nina alternativo_neutral at g1_pe(300, 0.74)
        show expression favor_joice_imagem("neutral") as joice at g1_pe(1230, 0.74)
        with corte_de_plano
        "{i}No ateliê, há uma mesa reservada para vocês três.{/i}"
        favor_nina "Hoje eu só vim olhar o retalho, hein?"
        call convivencia_trocar_contato("favor_nina")
        $ cam25_foco(0.62, 0.34, z=1.08, t=2.0)
        joice "Olha como a dobra muda quando a gente prende só uma ponta."
        "{i}Na mesa reservada, ela mostra um retalho seu. Você segura uma ponta enquanto ela compara a dobra; as máquinas continuam sob responsabilidade do ateliê.{/i}"
        show favor_nina alternativo_explicando at g1_pe(300, 0.74)
        $ cam25_foco(0.24, 0.3, z=1.08, t=1.6)
        favor_nina "Ah, assim dá pra comparar as dobras sem eu ter que vestir de novo."
        favor_nina "Você que tá segurando a ponta: qual das duas dobras puxa menos?"
        menu (tipo="conversa"):
            "A de cima":
                favor_nina "Também acho! É essa que eu ia querer vestir."
            "A de baixo":
                favor_nina "Com o pano parado, sim. Agora levanta um pouco a ponta. Viu?"
        $ localidades_conteudo_mostrar("atelie", "continuidade")
        show favor_nina alternativo_reacao at g1_pe(300, 0.74)
        favor_nina "Assim eu fico por perto e não vira prova outra vez."
        # Nina lembra como foi observada na primeira vez.
        if favor_historia_valor("concurso_joice", "observacao") == "repetir":
            favor_nina "Da outra vez eu tive que levantar o braço de novo pra vocês verem a costura puxar. Hoje o retalho faz isso por mim."
        elif favor_historia_valor("concurso_joice", "observacao") == "relato":
            favor_nina "Da outra vez eu só contei onde puxava. Hoje vocês tão vendo, nem preciso contar."
        $ cam25_sai(1.8)
        joice "Foi bom fechar uma parte dos estudos. Coleção inteira já é outra história."
        $ favor_retornar("concurso_joice", "continuidade")
    hide joice
    $ localidades_conteudo_limpar()
    return True
