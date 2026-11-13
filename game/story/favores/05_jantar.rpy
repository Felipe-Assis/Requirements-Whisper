label favor_historia_jantar(etapa="preparar"):
    $ set_available("all")
    if etapa == "preparar":
        show npc_roommate neutral at left_zoom
        npc_roommate "Vai comer por aqui? A gente está fazendo uma coisa pequena."
        favor_guto "Pequena com sete pessoas."
        favor_lia "Como assim sete?"
        npc_roommate "O número acabou de ser atualizado."
        favor_lia "Você tem uma hora? Me diz o que topa fazer antes de eu te entregar uma faca."
        call favor_historia_convite("jantar")
        if not _return:
            npc_roommate "Fechado. Não vou guardar prato como se você tivesse confirmado."
            hide npc_roommate
            return False
        if game_hour < 15:
            "{i}A refeição de hoje cabe no almoço. Ninguém precisa esperar uma noite extra para sentar à mesa.{/i}"
        else:
            "{i}Vocês começam a refeição no bloco de fim de tarde, com a saída combinada para dali a uma hora.{/i}"
        favor_lia "Eu combinei macarrão para três. Para sete, vai ser macarrão com lembrança de molho."
        favor_guto "Achei que cada um ia trazer alguma coisa."
        favor_lia "Você falou isso para eles?"
        "{i}Ele tira o celular do bolso. Está falando agora.{/i}"
        call screen favor_folha(_("O que já chegou à cozinha"), [(_("Prateleira compartilhada"), _("Arroz para a refeição e legumes. O pote marcado tem dono e almoço de amanhã: fica fechado.")), (_("Salada — Mari"), _("A tigela já está sob o bilhete, escondida pelos pratos. A salada chegou antes da notícia.")), (_("Mesa extensível"), _("Aberta, bloqueia a passagem até a pia. A extensão fica recolhida.")), (_("Panela do colega"), _("Pode ser usada com consentimento. Ele precisa dela limpa; levar para devolver é outro combinado."))], origem=_("Cozinha coletiva · contribuições confirmadas"), imagem=favor_historia_asset("jantar_bilhete_tigela"))
        $ cg_mostrar("favor_jantar")
        favor_lia "Quero comer com vocês. Não ficar aqui ouvindo vocês comerem."
        $ cg_retirar()
        call screen favor_folha(_("Uma refeição possível"), [(_("Tempo combinado"), _("Uma hora. Passagem livre. Quem cozinha também senta."))], [("prato", _("Arroz com legumes e a salada"), _("Um prato só. Molho guardado com autorização; mesa recolhida, cadeiras fora da passagem.")), ("turnos", _("Dois momentos, depois de consultar os convidados"), _("Lia e você comem no primeiro. Colega e Guto precisam assumir serviço e limpeza do segundo.")), ("partes", _("Reunir somente contribuições confirmadas"), _("Pão e fruta confirmados, salada já presente. ‘Vejo o que consigo’ não entra na conta."))], origem=_("Escolha do grupo · sem usar comida privada"))
        if _return is False:
            favor_lia "Eu assumo daqui. Depois a gente conta o que conseguiu combinar."
            hide npc_roommate
            return False
        $ favor_escolher("jantar", "cardapio", _return)
        if _return == "turnos":
            favor_guto "Conferi: dois chegam depois mesmo. Eu sirvo o segundo grupo e lavo a tábua."
            npc_roommate "Eu fico para limpar e guardar as cadeiras. A Lia come no primeiro."
            favor_lia "Isso, por favor."
        elif _return == "partes":
            favor_guto "Pão confirmado, fruta confirmada. E um ‘vejo o que consigo’."
            npc_roommate "Esse é o prato mais comum daqui. Vamos contar só os outros."
        else:
            favor_guto "Corto os legumes. Se alguém mostrar o tamanho."
            favor_lia "Mostro. E depois sento."
        menu (tipo="conversa"):
            "Pôr a mesa mantendo a passagem livre":
                $ favor_escolher("jantar", "tarefa", "mesa")
                "{i}Você distribui os pratos. Uma pessoa testa a passagem até a pia antes de todo mundo sentar.{/i}"
            "Lavar os utensílios usados no preparo":
                $ favor_escolher("jantar", "tarefa", "lavar")
                "{i}Você lava e guarda os utensílios do preparo. O pote privado continua fechado.{/i}"
        "{i}[NOME_FAVOR_LIA] se senta. Por alguns segundos, só se ouvem os talheres.{/i}"
        favor_lia "Eu estava quase com raiva de alguém que nem sabia que precisava trazer pão."
        favor_guto "Pode ficar um pouco com raiva de mim. Eu fiz o convite."
        favor_lia "Posso pedir que lave a tábua?"
        favor_guto "Muito mais concreto."
        npc_roommate "Uma hora, você falou. Sua parte terminou; pode ir no horário."
        $ favor_escolher("jantar", "tarefa_encerrada", True)
        $ favor_retornar("jantar", "preparar")
        $ favor_concluir("jantar", "refeicao_e_tarefa")
        call favor_historia_presente("jantar", "jantar_receita", _("Lia oferece a receita do que foi servido, com quantidades e a salada já pronta anotada. A receita não produz ingredientes."))
        menu (tipo="conversa"):
            "Deixar a panela lavada na cozinha":
                $ favor_escolher("jantar", "panela", "ficou")
                npc_roommate "Obrigado. Amanhã cedo eu preciso dela."
            "Assumir a devolução da panela, se houver prazo possível":
                $ renpy.dynamic("fh_panela")
                $ fh_panela = favor_emprestar("jantar", "jantar_panela_funda", _("Colega de República"), min(im_semana_atual + 1, 8))
                $ favor_escolher("jantar", "panela", "emprestada" if fh_panela else "ficou")
                if not fh_panela:
                    npc_roommate "Vamos deixar por aqui. Assim não fica uma entrega que não cabe no seu horário."
        hide npc_roommate
    elif etapa == "retorno":
        if favor_historia_valor("jantar", "panela") == "emprestada":
            npc_roommate "Opa. A sobrevivente."
            "{i}Você pergunta se ele está falando de você ou da panela.{/i}"
            npc_roommate "Dos dois."
            menu (tipo="conversa"):
                "Devolver a panela limpa":
                    $ favor_devolver("jantar", "jantar_panela_funda")
                    $ favor_escolher("jantar", "panela", "devolvida")
                "Manter a devolução pendente":
                    npc_roommate "Então vamos acertar isso antes da próxima refeição."
        if favor_historia_valor("jantar", "cardapio") == "prato":
            favor_lia "O macarrão ficou para outro dia. Dessa vez eu não perdi a conversa."
        elif favor_historia_valor("jantar", "cardapio") == "turnos":
            npc_roommate "O segundo grupo veio depois que você saiu. Guardamos as cadeiras, como combinado."
        else:
            favor_lia "Sobrou pão. Não sobrou tudo para mim."
        favor_lia "O pessoal concordou em separar uma prateleira comunitária. Podemos planejar a próxima contribuição, sem mexer nos potes particulares."
        call favor_historia_acesso("jantar", _("Participar do planejamento da prateleira é opcional. Não exige comida como taxa para conviver."))
        $ favor_retornar("jantar", "retorno")
    elif etapa == "continuidade":
        favor_lia "Escrevi ‘uma panela’ na receita e esqueci de dizer qual tamanho. Ainda bem que dá para perguntar."
        if favor_historia_valor("jantar", "panela") == "devolvida":
            npc_roommate "A minha voltou limpa. Hoje podemos planejar com a pequena."
        elif favor_historia_valor("jantar", "panela") == "emprestada":
            npc_roommate "Antes de outra, precisamos acertar quando a minha volta."
        call screen favor_folha(_("Prateleira comunitária"), [(_("Compartilhado"), _("Só alimentos identificados e autorizados. A próxima contribuição ainda será combinada.")), (_("Particular"), _("Nome e destino continuam valendo. Participar não libera todos os potes."))], origem=_("Planejamento; nenhuma refeição ou ingrediente criado"), imagem=favor_historia_asset("jantar_prateleira_comunitaria"))
        $ favor_retornar("jantar", "continuidade")
    return True
