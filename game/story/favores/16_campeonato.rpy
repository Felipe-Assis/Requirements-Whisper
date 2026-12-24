# Roteiro aprovado: docs/roteiros/favores/15-campeonato-proposta.md.
# A entrada/saída comum conserva os contatos; nenhum estágio recebe pontos daqui.
label favor_historia_copa_aterro(etapa="combinar"):
    $ set_available("all")
    $ renpy.dynamic("_copa_cena_antes")
    $ _copa_cena_antes = favor_cena_guardar()
    if favor_estado("varal_chuva")["concluido"] and etapa != "conferir":
        show varal_exposicao behind copa_tomas, copa_danilo, copa_renato
    if etapa == "combinar":
        call copa_encontro_combinar
    elif etapa == "conferir":
        call copa_encontro_conferir
    elif etapa == "remarcar":
        call copa_encontro_remarcar
    elif etapa == "retorno":
        call copa_encontro_retorno
    else:
        return False
    $ _copa_resultado = _return
    $ cam25_corta()
    hide copa_tomas
    hide copa_danilo
    hide copa_renato
    hide copa_banco
    # Um save feito dentro desta conversa antes dos planos novos não traz a cena de antes.
    if getattr(store, "_copa_cena_antes", None):
        $ favor_cena_restaurar(_copa_cena_antes)
    hide screen copa_site
    hide varal_exposicao
    $ cg_retirar()
    return _copa_resultado

label copa_encontro_combinar:
    # Primeiro o abrigo, com os três chegando e o meio livre para a corda do varal.
    show copa_danilo a_papel at planos_pessoa(1310, 899, 0.44)
    show copa_renato a_notebook at planos_pessoa(400, 974, 0.52)
    show copa_tomas a_prancheta at planos_pessoa(1640, 1162, 0.72)
    $ cam25_foco(0.62, 0.36, 1.05, t=3.0)
    "{i}No abrigo do Aterro, Tomás, Danilo e Renato, que organizam uma copa amadora entre amigos, se juntam à mesa lateral.{/i}"
    "{i}Tomás vira a prancheta contra o vento. A outra ponta da folha levanta. Danilo segura o papel com a própria garrafa.{/i}"
    copa_tomas "Pronto. Campo reservado, folha reservada. Só falta reservar minha tarde para jogar."
    call convivencia_trocar_contato("copa_tomas")
    # À mesa: Renato sentado ao notebook, Danilo na outra ponta e Tomás em pé deste lado. O meio
    # fica livre porque é ali que as respostas aparecem.
    $ g2_corte("copa_mesa")
    show copa_renato a_sentado at planos_pessoa(320, 850, 0.36)
    show copa_danilo a_papel at planos_pessoa(1525, 1085, 0.61)
    show copa_tomas a_prancheta at planos_pessoa(1765, 1285, 0.80) zorder 42
    with g2_entra
    $ cam25_foco(0.40, 0.42, 1.03, t=1.8)
    copa_renato "Antes disso, qual dos dois sábados você reservou? A data do cartaz é diferente da que está na página."
    call convivencia_trocar_contato("copa_renato")
    copa_tomas "Era o cartaz de ensaio."
    $ cam25_foco(0.72, 0.36, 1.08, t=1.8)
    copa_danilo "Tem gente que ensaiou se inscrever nele."
    call convivencia_trocar_contato("copa_danilo")
    $ cam25_foco(0.14, 0.52, 1.20, t=2.4)
    "{i}Renato vira o notebook. ‘Copa do Aterro — quatro times’. Um botão diz ‘Garantir vaga’. A lista tem cinco pedidos.{/i}"
    "{i}Você comenta que o botão promete bastante para um campo só.{/i}"
    $ cam25_foco(0.56, 0.40, 1.02, t=2.0)
    copa_danilo "Eu queria que dissesse ‘recebi seu pedido’. Ainda tenho elenco para conferir. Um time mandou só o nome."
    copa_tomas "Três rodadas, quatro times. Sem temporada, sem aplicativo que apita impedimento. Uma página para ninguém precisar adivinhar quando vir."
    copa_renato "E para eu não copiar a mesma resposta dezoito vezes. Na décima nona eu começo a narrar."
    if not favor_aceito("copa_aterro"):
        copa_danilo "Você ajuda a combinar o que entra nela? Trinta minutos hoje. O resto a gente divide em outros encontros, se couber."
        menu (tipo="conversa"):
            "Ajudo. Futebol eu acompanho melhor pela tabela.":
                $ favor_iniciar("copa_aterro")
                copa_renato "Excelente posição. Tem sombra e ninguém cobra corrida."
            "Hoje não cabe; quero guardar o convite.":
                $ favor_escolher("copa_aterro", "convite", "adiado")
                copa_danilo "Deixo as janelas anotadas. Este começo cabe até a semana 4; a conferência precisa acontecer em outra semana, até a 5. Não vou segurar inscrição esperando você."
                return False
            "Não consigo assumir esse trabalho.":
                $ favor_escolher("copa_aterro", "convite", "recusado")
                copa_tomas "Certo. A gente resolve com o quadro que já tem. Se passar para conversar, passa sem obrigação."
                return False
    $ rw_audio_direct("atividade")
    copa_tomas "Hoje eu saí do trabalho jurando que não ia consertar mais nada."
    "{i}Você diz que ainda dá para só segurar o papel.{/i}"
    copa_tomas "Foi assim que começou da última vez."
    copa_danilo "Então vamos combinar onde acaba. Você confirma o campo, eu confiro os pedidos e o Renato cuida dos avisos. Quem ajuda a página não ganha emprego aqui."
    call screen favor_folha(_("Um regulamento que cabe na tela"), [(_("Acordo desta copa"), COPA_REGULAMENTO)], origem=_("Dados inventados para testar; sem cadastro de pessoas reais"))
    copa_danilo "Eu jogo nas Amendoeiras. Justamente por isso, não quero escolher quem entra só porque conheço."
    "{i}Você sugere decidir a regra antes de olhar o quinto pedido.{/i}"
    copa_renato "Também recebi pedido no papel. Não podemos fingir que chegou depois porque fui eu que digitei."
    show copa_danilo a_escuta at planos_pessoa(1525, 1085, 0.61)
    menu (tipo="conversa"):
        "Ordem dos pedidos completos, com comprovante de recebimento.":
            $ copa_alterar("politica", "ordem_completos")
            copa_danilo "Quem tem pendência recebe a lista do que falta. Vale o horário de completar, por qualquer canal. Isso precisa estar escrito antes de abrir."
            "{i}Você lembra que o pedido em papel também precisa de comprovante.{/i}"
            copa_renato "Anoto na hora. Não quando lembrar de abrir o notebook."
        "Janela de recebimento; mais de quatro, sorteio registrado.":
            $ copa_alterar("politica", "janela_sorteio")
            copa_danilo "Gosto de não transformar velocidade de conexão em vantagem. Mas precisamos responder a quem espera até o fechamento."
            copa_tomas "Então nada de ‘você já está dentro’."
            copa_renato "Publico prazo e como registrar o sorteio. Não o resultado antes de acontecer."
    menu (tipo="conversa"):
        "Trocar ‘Garantir vaga’ por ‘Enviar pedido’ e explicar a confirmação.":
            copa_danilo "A organização confere elenco e disponibilidade antes de confirmar. Agora o botão cabe no que conseguimos fazer."
        "Manter o botão e explicar só no rodapé.":
            $ favor_escolher("copa_aterro", "primeira_redacao", "promessa_no_botao")
            copa_danilo "Li o botão primeiro. Se eu tiver que desfazer a promessa no rodapé, a promessa continua sendo minha."
            menu (tipo="conversa"):
                "Vamos pôr o limite perto da ação.":
                    "{i}Ao lado do botão ‘Enviar pedido’, vocês escrevem: ‘Recebido ainda não é confirmado’.{/i}"
                "Prefiro que vocês revisem esse trecho.":
                    $ copa_ajuda("Danilo · redação")
                    copa_danilo "Deixo ‘Enviar pedido’ e a explicação ao lado. Essa revisão fica comigo."
    $ copa_alterar("botao", "Enviar pedido")
    copa_tomas "A parte do campo eu confirmo. Não precisam confiar numa foto da minha folha."
    copa_renato "Na próxima visita a gente tenta quebrar a tabela. Com dados inventados. Os times agradecem."
    $ favor_entregar("copa_aterro", "copa_casos")
    $ favor_retornar("copa_aterro", "combinar")
    "{i}O notebook guarda ‘Acordos da copa — rascunho’. O público ainda vê inscrições em preparação. A conferência fica para outro dia.{/i}"
    return True

label copa_encontro_conferir:
    # A mesma mesa, com outra gente perto: Danilo deste lado, Renato em pé junto do notebook.
    $ g2_corte("copa_mesa")
    show copa_renato a_anotando at planos_pessoa(290, 1080, 0.60)
    show copa_tomas a_comparando at planos_pessoa(1060, 1050, 0.58)
    show copa_danilo a_pendencia at planos_pessoa(1765, 1290, 0.80) zorder 42
    with g2_entra
    $ cam25_foco(0.56, 0.42, 1.04, t=3.0)
    "{i}Tomás trouxe a confirmação do espaço. Ao lado do notebook, Renato põe a folha ‘Tentativas de estragar a página’.{/i}"
    copa_danilo "Eu chamaria de teste."
    call convivencia_trocar_contato("copa_danilo")
    copa_renato "Esse nome explica melhor o que vou fazer."
    call convivencia_trocar_contato("copa_renato")
    if copa_estado()["politica"] == "ordem_completos":
        copa_danilo "Testei receber um pedido no papel. Ficou com comprovante e horário como os outros. Quero ver o que acontece quando falta uma pessoa no elenco."
    else:
        copa_danilo "A prévia não promete vaga. Quem recebeu o comprovante sabe quando vamos fechar a janela. Quero ver se o quinto time pula essa parte sem querer."
    $ cam25_foco(0.58, 0.36, 1.07, t=1.8)
    copa_tomas "Preenchi a primeira linha e usei como modelo da segunda."
    call convivencia_trocar_contato("copa_tomas")
    copa_renato "Clonou o horário junto."
    show copa_tomas a_aberto at planos_pessoa(1020, 1050, 0.58)
    copa_tomas "O campo, infelizmente, não veio junto."
    show copa_renato a_narrando at planos_pessoa(290, 1080, 0.60)
    $ cam25_foco(0.40, 0.40, 1.05, t=1.8)
    "{i}Renato coloca duas tampinhas no mesmo quadrado da folha.{/i}"
    copa_renato "Duas partidas entram em campo! O gramado pede demissão!"
    copa_tomas "Pode narrar meu time. Só não narra quando eu chutar para fora."
    copa_renato "Aí você está cortando quase todo meu material."
    # Tomás dá a volta na mesa e deixa o meio para a resposta.
    hide copa_tomas
    with g2_entra
    show copa_tomas a_comparando at planos_pessoa(1525, 1050, 0.58)
    with g2_entra
    $ cam25_foco(0.50, 0.40, 1.01, t=1.8)
    copa_danilo "Querem resolver a tabela ou vender ingresso para essa discussão?"
    menu (tipo="conversa"):
        "A narração fica.":
            copa_renato "Contrato verbal, testemunhas presentes."
        "Eu fico com a sombra do banco.":
            copa_renato "Ótimo lugar para notar o que a gente não viu."
    "{i}Ele guarda as tampinhas. O regulamento continua aberto: saldo de gols, gols marcados e, se necessário, sorteio registrado.{/i}"
    copa_danilo "Isso precisa aparecer agora, não quando meu time precisar."
    "{i}Você concorda: sem regra escrita, a tabela acabaria decidindo pelo nome.{/i}"
    $ _copa_aba = "Inscrições"
    while copa_estado()["publica"] < 1:
        call screen copa_site("conferir", _copa_aba)
        $ _copa_acao, _copa_valor = _return
        if _copa_acao == "guardar":
            copa_danilo "Guardo o que foi conferido. Você pode retomar até a semana 5; a atividade já iniciada não será cobrada outra vez. Depois disso, nós assumimos."
            return False
        elif _copa_acao == "regulamento":
            $ _copa_aba = _copa_valor
            call screen favor_folha(_("Regulamento da copa"), [(_("Acordo dos participantes"), COPA_REGULAMENTO)])
        elif _copa_acao == "teste":
            $ copa_testar(_copa_valor)
            $ _copa_aba = "Jogos" if _copa_valor in ("saldo", "igualdade") else "Inscrições"
        elif _copa_acao == "pedido":
            $ copa_receber_teste(*_copa_valor)
            $ _copa_aba = "Inscrições"
        elif _copa_acao == "conferir_pedido":
            $ copa_conferir_teste(_copa_valor)
            $ _copa_aba = "Inscrições"
        elif _copa_acao == "confirmar_pedido":
            $ _copa_confirmou = copa_confirmar_teste(_copa_valor)
            if not _copa_confirmou:
                copa_danilo "Antes de confirmar, preciso conferir o elenco. Se combinamos sorteio, os cinco pedidos de teste precisam estar validados para simular o fechamento."
            $ _copa_aba = "Inscrições"
        elif _copa_acao == "sorteio":
            $ _copa_sorteou = copa_sorteio_teste()
            if not _copa_sorteou:
                copa_danilo "Este exemplo usa cinco pedidos validados. Se ainda falta algum, a seleção continua pendente."
            $ _copa_aba = "Inscrições"
        elif _copa_acao == "ajuda":
            copa_danilo "Conferimos os que faltam juntos. Elenco incompleto não ocupa vaga; repetido precisa de correção; o quinto espera. Confirmar de novo não cria outra vaga."
            copa_renato "E empate completo fica provisório. Meu sobrenome não serve de critério."
            $ copa_ajudar_testes()
        elif _copa_acao == "horario":
            $ _copa_aba = "Jogos"
            $ copa_horario(_copa_valor)
            if _copa_valor == 870:
                copa_tomas "Conferi o documento: 14h30 cabe na reserva. Vinte minutos de jogo e dez para trocar."
            elif _copa_valor == 900:
                copa_tomas "Posso perguntar sobre 15h, mas não posso pintar como certo. Nossa reserva termina aí."
            else:
                copa_renato "Continua sendo um campo só. As duas linhas estão no mesmo horário."
        elif _copa_acao == "trocar":
            $ _copa_aba = "Jogos"
            $ copa_horario(840)
            copa_renato "Agora os dois problemas trocaram de camisa."
        elif _copa_acao == "revisao":
            copa_danilo "Assumo os casos restantes, com meu nome na conferência. Sua contribuição até aqui continua registrada."
            $ copa_ajudar_testes()
            copa_tomas "Eu conferi o campo: 14h30 para a segunda partida. Não vamos anunciar a janela das 15h."
            $ copa_horario(870, "Tomás")
            $ copa_ajuda("Tomás · reserva")
            copa_renato "Revisei o aviso de abertura. Recebido não é confirmado; o endereço será o mesmo para todos."
            $ copa_publicar(1, "revisão final da organização")
        elif _copa_acao == "publicar":
            $ _copa_aba = "Avisos"
            if copa_impedimentos(1):
                copa_danilo "Ainda há pontos pendentes na prévia. Podemos conferir juntos ou assumir a revisão final."
            else:
                copa_tomas "Reserva conferida."
                copa_danilo "Regras e casos conferidos. As inscrições de verdade ainda virão depois desta conversa."
                copa_renato "Aviso conferido. Publico a primeira tabela pela organização."
                $ copa_publicar(1, "revisão conjunta")
    copa_renato "Quando abrir, mando o mesmo endereço nos avisos. Não uma foto cortada da tabela."
    copa_tomas "E guardo o papel. Se a bateria acabar, o sábado continua existindo."
    "{i}A primeira rodada será no sábado. Se alguma coisa precisar mudar, vocês conversam antes da segunda.{/i}"
    $ favor_retornar("copa_aterro", "conferir")
    return True

label copa_encontro_remarcar:
    # No abrigo aberto, sem mesa: Tomás perto com a reserva, Renato ao telefone mais atrás.
    show copa_renato b_celular at planos_pessoa(1090, 1012, 0.56)
    show copa_danilo b_diferencas at planos_pessoa(1530, 1105, 0.66)
    show copa_tomas b_reserva at planos_pessoa(610, 1190, 0.75)
    $ cam25_foco(0.36, 0.38, 1.05, t=3.0)
    "{i}A primeira rodada já passou. Os três vestem as camisas que escolheram para os treinos amadores da copa. Nesta semana, antes do sábado da segunda rodada, Tomás traz a reserva revista do campo.{/i}"
    copa_tomas "Na primeira rodada deu certo. Para a segunda, a manutenção pediu a faixa das duas horas. Tenho o campo às quatro e às quatro e meia."
    call convivencia_trocar_contato("copa_tomas")
    $ cam25_foco(0.68, 0.38, 1.06, t=2.0)
    copa_danilo "Os quatro times aceitaram procurar outra janela. Ainda não disseram todos que viram esta aqui."
    call convivencia_trocar_contato("copa_danilo")
    if copa_estado()["recebimentos"].get("D", "pendente") == "pendente":
        copa_renato "Três responderam. O Palmeiras continua em silêncio. Se eu apertar publicar, a página sabe antes deles."
        call convivencia_trocar_contato("copa_renato")
    else:
        copa_renato "As quatro confirmações já ficaram registradas. Falta decidir se publicamos a proposta guardada."
    if copa_estado()["ajudas"]:
        copa_danilo "A revisão que você deixou comigo ficou no documento, com quem conferiu. Ninguém precisa fingir que fez tudo sozinho."
    else:
        copa_tomas "Usei o caso do campo duplicado para conferir a reserva. Dessa vez tinha duas linhas diferentes de verdade."
    $ copa_preparar_revisao()
    show copa_renato b_conversa at planos_pessoa(1090, 1012, 0.56)
    $ cam25_foco(0.54, 0.38, 1.10, t=2.0)
    if copa_estado()["recebimentos"].get("D", "pendente") == "pendente" and not copa_estado()["esperando"]:
        copa_tomas "E o time que não respondeu, [player_name]? Quem fala com eles?"
        menu (tipo="conversa"):
            "O Renato, que cuida dos avisos":
                copa_renato "Eu ligo. Já tenho o número."
            "O Danilo, que conhece o goleiro":
                copa_danilo "Conheço. Ele responde de madrugada, mas responde. Para hoje, melhor o Renato ligar para a responsável."
            "Eu falo":
                copa_renato "Deixa que eu ligo, eles já têm meu número. Você confere o aviso comigo."
    copa_renato "Só não quero receber quatro horários diferentes e tentar descobrir qual venceu."
    copa_tomas "Confirmo a reserva numa folha só. Se mudar, falo com você antes de mexer no cartaz."
    show copa_danilo b_escuta at planos_pessoa(1530, 1105, 0.66)
    $ cam25_foco(0.52, 0.40, 1.03, t=2.0)
    copa_danilo "E eu não levo proposta para o meu time como se fosse decisão. Mesmo que seja o horário que prefiro."
    if copa_estado()["esperando"]:
        copa_renato "Conversei com Palmeiras depois que você saiu. A pessoa responsável leu os dois horários de volta. Agora posso registrar que recebeu."
        $ copa_confirmar_recebimento("D", "Renato")
    $ _copa_aba = "Avisos"
    while copa_estado()["publica"] < 2:
        call screen copa_site("remarcar", _copa_aba)
        $ _copa_acao, _copa_valor = _return
        if _copa_acao in ("guardar", "aguardar"):
            if _copa_acao == "aguardar":
                $ copa_alterar("esperando", True)
                copa_renato "Eu converso com eles. Não precisa ficar olhando o celular junto."
            "{i}A primeira tabela continua pública. A proposta fica guardada até o fim desta semana; depois, os três publicam sem você.{/i}"
            return False
        elif _copa_acao == "regulamento":
            $ _copa_aba = _copa_valor
            call screen favor_folha(_("Regulamento da copa"), [(_("Acordo dos participantes"), COPA_REGULAMENTO)])
        elif _copa_acao == "formato":
            $ copa_alterar("formato", _copa_valor)
            if _copa_valor == "comparacao_curta":
                copa_renato "‘Mudou de duas para quatro’ vem na primeira linha. O motivo depois. Posso ler pelo telefone sem procurar legenda."
            else:
                copa_danilo "O contexto ajuda a explicar. Deixa o resumo dos horários visível sem abrir outra tela."
        elif _copa_acao in ("recebimento", "delegar"):
            if _copa_acao == "delegar":
                $ copa_ajuda("Renato · confirmação")
            if copa_estado()["recebimentos"].get("D") == "pendente":
                hide copa_renato
                with g2_entra
                show copa_renato b_celular at planos_pessoa(1150, 758, 0.29)
                with g2_entra
                $ cam25_foco(0.58, 0.46, 1.16, t=2.0)
                "{i}Renato se afasta por um instante com o telefone.{/i}"
                hide copa_renato
                with g2_entra
                show copa_renato b_conversa at planos_pessoa(1090, 1012, 0.56)
                with g2_entra
                $ cam25_foco(0.54, 0.38, 1.10, t=2.0)
                copa_renato "Falei com a pessoa responsável. Leu os dois horários de volta para mim. Agora sim posso marcar que recebeu."
                $ copa_confirmar_recebimento("D", "Renato")
            else:
                copa_renato "O recebimento já está registrado. Não vou contar essa conversa duas vezes."
        elif _copa_acao == "publicar":
            if copa_impedimentos(2):
                copa_danilo "O endereço certo não faz alguém abrir a página. Falta resolver o que a prévia está mostrando; a versão pública não mudou."
            else:
                copa_renato "Quatro confirmações e a reserva de Tomás. Publico a revisão pela organização e marco a primeira tabela como substituída."
                $ copa_publicar(2, "revisão com apoio" if copa_estado()["ajudas"] else "revisão conjunta")
    $ g2_cg("copa_aterro_revisao_noite" if time_period() == "noite" else "copa_aterro_revisao")
    copa_tomas "Agora consigo explicar a troca sem dizer ‘olha a última mensagem’."
    copa_renato "Última para quem? Essa era a parte perigosa."
    copa_danilo "Depois da segunda rodada a gente conta se funcionou fora desta mesa."
    $ cg_retirar()
    $ favor_retornar("copa_aterro", "remarcar")
    return True

label copa_encontro_retorno:
    # Depois da rodada: Tomás no banco com a bola, Danilo em pé, Renato perto com a cópia.
    show copa_danilo b_copia at planos_pessoa(830, 1068, 0.62)
    show copa_tomas b_sentado at g2_tomas_banco
    show copa_renato b_seta at planos_pessoa(420, 1162, 0.72)
    $ cam25_foco(0.34, 0.30, 1.05, t=3.0)
    "{i}O abrigo segue em uso normal. Sem taça ou festa na mesa. Renato desenha uma seta no canto de sua cópia.{/i}"
    copa_renato "Essa seta ganhou a rodada."
    call convivencia_trocar_contato("copa_renato")
    "{i}Você diz que pensou que fosse um dos times.{/i}"
    copa_renato "Eles também jogaram. Mas duas pessoas chegaram com a primeira foto. Viram ‘substituída’, abriram a outra e vieram no horário novo."
    $ cam25_foco(0.76, 0.48, 1.10, t=2.2)
    copa_tomas "Não fiquei repetindo o endereço do campo na beira da linha. Consegui jogar um pedaço."
    call convivencia_trocar_contato("copa_tomas")
    $ cam25_foco(0.48, 0.40, 1.04, t=2.2)
    copa_danilo "E ninguém virou jogador fantasma porque faltou um dado no formulário. A pendência ficou na inscrição, não na pessoa."
    call convivencia_trocar_contato("copa_danilo")
    if copa_estado()["politica"] == "ordem_completos":
        copa_danilo "Um time perguntou por que estava na espera. Mostrei quando o pedido ficou completo e a mesma regra para os quatro. Não virou favorito por ser meu conhecido."
    else:
        copa_danilo "O quinto time viu o registro do sorteio. Não ficou feliz por esperar, mas não precisou adivinhar quem eu favoreci. A próxima vaga segue o combinado."
    if copa_estado()["formato"] == "comparacao_curta":
        copa_renato "Li o antes e depois para quem estava sem internet. A pessoa repetiu os horários e parei de explicar."
    else:
        copa_renato "A explicação evitou outra discussão sobre manutenção. O resumo no fim foi o que guardaram."
    if copa_estado()["ajudas"]:
        "{i}Você lembra que uma parte eles precisaram terminar.{/i}"
        copa_tomas "Sim. A parte que era nossa. Pedir revisão foi melhor que deixar um botão fingindo certeza."
    else:
        "{i}Você conta que achou que ia só arrumar uma página.{/i}"
        copa_danilo "Arrumou o jeito de conferir a mesma coisa. A página foi onde isso ficou visível."
    if im_semana_atual >= 8:
        copa_renato "Fechamos as três rodadas; agora estamos guardando os avisos."
    else:
        copa_danilo "A terceira rodada ainda vem neste sábado. Hoje contamos como foi a segunda, sem adivinhar campeão."
    $ copa_alterar("relato", True)
    call screen favor_folha(_("Casos que a tabela aprendeu"), [(_("Memória da revisão"), copa_documento())], origem=_("Consulta disponível depois nos Documentos"))
    copa_renato "Posso deixar seu nome nos agradecimentos pela revisão? Ou só ‘revisão em conjunto’."
    menu (tipo="conversa"):
        "Pode usar meu nome escolhido.":
            $ copa_alterar("credito", player_name)
        "Prefiro revisão em conjunto.":
            $ copa_alterar("credito", "revisão em conjunto")
    # Ele se levanta e o banco fica.
    show copa_banco at g2_tomas_banco behind copa_danilo
    hide copa_tomas
    with g2_entra
    show copa_tomas b_cartao at planos_pessoa(1570, 1087, 0.64)
    with g2_entra
    $ cam25_foco(0.78, 0.34, 1.10, t=2.2)
    copa_tomas "Fiz cópias pequenas do calendário. Uma pode ir com você. Não vale como passe de jogador. Já tentei mostrar para a trave e ela não respondeu."
    menu (tipo="conversa"):
        "Aceitar o cartão.":
            $ favor_entregar("copa_aterro", "copa_cartao")
            $ favor_escolher("copa_aterro", "presente_copa_cartao", True)
            menu (tipo="conversa"):
                "Guardar na mochila.":
                    $ favor_item_destino("copa_cartao", "mochila")
                "Deixar no quarto, se houver espaço.":
                    if favor_quarto_cabe("copa_cartao"):
                        $ favor_item_destino("copa_cartao", "quarto")
                    else:
                        $ favor_item_destino("copa_cartao", "mochila")
                        "{i}Sem espaço disponível à vista no quarto, o cartão fica protegido na mochila.{/i}"
        "Vou consultar pelo notebook.":
            $ favor_escolher("copa_aterro", "presente_copa_cartao", False)
            copa_tomas "Melhor. Minha impressora merece uma folga."
    copa_danilo "A consulta fica aberta. Se alguém perguntar por que mudou o horário, a resposta continua lá. Não precisa pegar outro serviço."
    "{i}Você diz que quer levar essa ideia de conferir antes de prometer.{/i}"
    copa_danilo "Começa por perguntar quem precisa confiar na promessa."
    $ favor_retornar("copa_aterro", "retorno")
    $ favor_concluir("copa_aterro", "revisao_com_apoio" if copa_estado()["ajudas"] else "revisao_conjunta")
    return True

label copa_consultar:
    $ _copa_aba = "Avisos"
    while True:
        call screen copa_site("consulta", _copa_aba)
        $ _copa_acao, _copa_valor = _return
        if _copa_acao == "guardar":
            return
        $ _copa_aba = _copa_valor
        call screen favor_folha(_("Regulamento da copa"), [(_("Acordo dos participantes"), COPA_REGULAMENTO)])

# Quem falaria está em outro lugar da cidade: quem ficou na mesa conta o mesmo, ou o trio deixa um recado.
label copa_outra_voz(texto):
    $ renpy.dynamic("_copa_cid")
    $ _copa_cid = (favor_presentes("copa_mesa", im_semana_atual) or [None])[0]
    if _copa_cid is None:
        "{i}Não há ninguém na mesa agora. Preso ao quadro, um recado do trio:{/i}"
        $ renpy.say(None, __(texto))
        return
    $ renpy.say(getattr(store, _copa_cid), __(texto))
    call convivencia_trocar_contato(_copa_cid) from _copa_outra_voz_contato
    return

label copa_visita_publica(resultado_anterior=None):
    $ renpy.dynamic("_copa_registro")
    if im_local != "copa_mesa" or im_bloco_atual not in FAVORES_BLOCOS or not 3 <= im_semana_atual <= 8:
        return resultado_anterior
    $ _copa_registro = favor_estado("copa_aterro")
    if _copa_registro["escolhas"].get("convite") == "recusado" or not _copa_registro["etapas"]:
        copa_tomas "A gente ficou com o quadro por enquanto. Tem funcionado com alguém por perto. Pode passar sem assumir nada."
        call convivencia_trocar_contato("copa_tomas")
    elif "conferir" not in _copa_registro["etapas"] and im_semana_atual > 5:
        if "copa_danilo" in favor_presentes("copa_mesa", im_semana_atual):
            copa_danilo "O combinado que você ajudou a escrever ficou. Para abrir, conferimos nós três. Seu rascunho não virou teste feito por você."
            call convivencia_trocar_contato("copa_danilo")
        else:
            call copa_outra_voz(_("O combinado que você ajudou a escrever ficou. Para abrir, conferimos nós três. Seu rascunho não virou teste feito por você.")) from _copa_voz_combinado
    elif "remarcar" not in _copa_registro["etapas"] and im_semana_atual > 6:
        if "copa_renato" in favor_presentes("copa_mesa", im_semana_atual):
            copa_renato "A remarcação saiu por conversa com cada time e um aviso novo. Deixei o histórico junto. Nós assumimos essa atualização depois da sua revisão."
            call convivencia_trocar_contato("copa_renato")
        else:
            call copa_outra_voz(_("A remarcação saiu por conversa com cada time e um aviso novo. Deixei o histórico junto. Nós assumimos essa atualização depois da sua revisão.")) from _copa_voz_remarcacao
        $ copa_relato_publico()
    elif "retorno" not in _copa_registro["etapas"]:
        if "copa_danilo" in favor_presentes("copa_mesa", im_semana_atual):
            copa_danilo "O que já foi revisado está guardado. O próximo encontro continua com seu prazo e seu custo; esta consulta não marca presença nele."
        else:
            call copa_outra_voz(_("O que já foi revisado está guardado. O próximo encontro continua com seu prazo e seu custo; esta consulta não marca presença nele.")) from _copa_voz_revisado
    elif im_semana_atual >= 8:
        if "copa_renato" in favor_presentes("copa_mesa", im_semana_atual):
            copa_renato "Fechamos as três rodadas. Agora estamos guardando os avisos. O histórico continua aberto."
        else:
            call copa_outra_voz(_("Fechamos as três rodadas. Agora estamos guardando os avisos. O histórico continua aberto.")) from _copa_voz_fechamento
    elif "copa_danilo" in favor_presentes("copa_mesa", im_semana_atual):
        copa_danilo "A terceira rodada ainda vai acontecer neste sábado. Por enquanto, o relato é da segunda."
    else:
        call copa_outra_voz(_("A terceira rodada ainda vai acontecer neste sábado. Por enquanto, o relato é da segunda.")) from _copa_voz_terceira
    if _copa_registro["etapas"]:
        call copa_consultar
    return resultado_anterior
