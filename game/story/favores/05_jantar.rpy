# O colega fica no vão livre do piso entre Lia (x 580) e Guto (x 1300), na mesma linha dos pés e na
# mesma escala: nenhum dos três se cobre e ninguém parece apoiado na mesa. Sem arte nova.
transform favor_colega_cozinha:
    xanchor 0.5
    xpos 930
    yanchor 1.0
    ypos 960
    zoom 0.5

label favor_historia_jantar(etapa="preparar"):
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    call favor_historia_jantar_cena(etapa) from _favor_historia_jantar_cena
    $ fh_cena_ok = _return
    $ favor_cena_restaurar(fh_cena_antes)
    return fh_cena_ok

label favor_historia_jantar_cena(etapa="preparar"):
    $ set_available("all")
    if etapa == "preparar":
        show npc_roommate neutral at favor_colega_cozinha
        npc_roommate "Vai comer por aqui? A gente está fazendo uma coisa pequena."
        call convivencia_trocar_contato("npc_roommate")
        show favor_guto neutral at favor_corpo_cozinha_direita(30)
        show favor_lia neutral at favor_corpo_cozinha_esquerda
        favor_guto "Pequena com sete pessoas."
        call convivencia_trocar_contato("favor_guto")
        favor_lia "Como assim sete?"
        call convivencia_trocar_contato("favor_lia")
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
        show favor_lia explicando at favor_corpo_cozinha_esquerda
        favor_lia "Eu combinei macarrão para três. Para sete, vai ser macarrão com lembrança de molho."
        show favor_guto explicando at favor_corpo_cozinha_direita(0)
        favor_guto "Achei que cada um ia trazer alguma coisa."
        show favor_lia reacao at favor_corpo_cozinha_esquerda
        favor_lia "Você falou isso para eles?"
        "{i}Ele tira o celular do bolso. Está falando agora.{/i}"
        call screen favor_folha(_("O que já chegou à cozinha"), [(_("Prateleira compartilhada"), _("Arroz para a refeição e legumes. O pote marcado tem dono e almoço de amanhã: fica fechado.")), (_("Salada — Mari"), _("A tigela já está sob o bilhete, escondida pelos pratos. A salada chegou antes da notícia.")), (_("Mesa extensível"), _("Aberta, bloqueia a passagem até a pia. A extensão fica recolhida.")), (_("Panela do colega"), _("Pode ser usada com consentimento. Ele precisa dela limpa; levar para devolver é outro combinado."))], origem=_("Cozinha coletiva · contribuições confirmadas"), imagem=favor_historia_asset("jantar_bilhete_tigela"))
        hide favor_lia
        hide favor_guto
        hide npc_roommate
        $ cg_mostrar("favor_jantar")
        favor_lia "Quero comer com vocês. Não ficar aqui ouvindo vocês comerem."
        $ cg_retirar()
        show favor_lia neutral at favor_corpo_cozinha_esquerda
        show favor_guto reacao at favor_corpo_cozinha_direita(18)
        show npc_roommate neutral at favor_colega_cozinha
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
        # Olhar a mesa é opcional e aparece uma vez; voltar dela reabre a mesma escolha de tarefa.
        $ renpy.dynamic("fh_tarefa", "fh_mesa_vista")
        $ fh_tarefa, fh_mesa_vista = None, False
        while fh_tarefa is None:
            menu (tipo="conversa"):
                "Pôr a mesa mantendo a passagem livre":
                    $ fh_tarefa = "mesa"
                "Lavar os utensílios usados no preparo":
                    $ fh_tarefa = "lavar"
                "Olhar a mesa e passar com a panela antes de decidir" if not fh_mesa_vista:
                    $ fh_mesa_vista = True
                    call screen jantar_mesa_passagem(_("A mesa e o caminho da panela"), [], [("mesa", _("Pôr a mesa assim"), _("Mesa recolhida e passagem livre até a pia."))], origem=_("Ensaio na cozinha · nada muda até você escolher"))
                    if _return == "mesa":
                        $ fh_tarefa = "mesa"
        $ favor_escolher("jantar", "tarefa", fh_tarefa)
        if fh_tarefa == "mesa":
            "{i}Você distribui os pratos. Uma pessoa testa a passagem até a pia antes de todo mundo sentar.{/i}"
        else:
            "{i}Você lava e guarda os utensílios do preparo. O pote privado continua fechado.{/i}"
        hide favor_lia
        hide favor_guto
        "{i}[NOME_FAVOR_LIA] se senta. Por alguns segundos, só se ouvem os talheres.{/i}"
        favor_lia "Eu estava quase com raiva de alguém que nem sabia que precisava trazer pão."
        favor_guto "Pode ficar um pouco com raiva de mim. Eu fiz o convite."
        favor_lia "Posso pedir que lave a tábua?"
        favor_guto "Muito mais concreto."
        npc_roommate "Uma hora, você falou. Sua parte terminou; pode ir no horário."
        $ favor_escolher("jantar", "tarefa_encerrada", True)
        $ favor_retornar("jantar", "preparar")
        $ favor_concluir("jantar", "refeicao_e_tarefa")
        # A receita descreve o que a refeição teve de verdade: só o confirmado, sem inventar prato.
        $ renpy.dynamic("fh_receita_texto")
        if favor_historia_valor("jantar", "cardapio") == "partes":
            $ fh_receita_texto = _("Lia oferece a receita do que foi servido, só com o que ficou confirmado: pão, fruta e a salada que já estava pronta. A receita não produz ingredientes.")
        elif favor_historia_valor("jantar", "cardapio") == "turnos":
            $ fh_receita_texto = _("Lia oferece a receita do que foi servido, com quantidades, a salada já pronta anotada e a ordem dos dois momentos. A receita não produz ingredientes.")
        else:
            $ fh_receita_texto = _("Lia oferece a receita do que foi servido: arroz com legumes e a salada já pronta, com as quantidades. A receita não produz ingredientes.")
        call favor_historia_presente("jantar", "jantar_receita", fh_receita_texto)
        menu (tipo="conversa"):
            "Deixar a panela lavada na cozinha":
                $ favor_escolher("jantar", "panela", "ficou")
                npc_roommate "Obrigado. Amanhã cedo eu preciso dela."
            "Assumir a devolução da panela, se houver prazo possível":
                $ renpy.dynamic("fh_panela")
                $ fh_panela = favor_emprestar("jantar", "jantar_panela_funda", NOME_NPC_ROOMMATE, min(im_semana_atual + 1, 8))
                $ favor_escolher("jantar", "panela", "emprestada" if fh_panela else "ficou")
                if not fh_panela:
                    npc_roommate "Vamos deixar por aqui. Assim não fica uma entrega que não cabe no seu horário."
                else:
                    $ renpy.dynamic("fh_prazo_panela")
                    $ fh_prazo_panela = favores_itens["jantar_panela_funda"]["prazo"]
                    npc_roommate "Combinado. Volta limpa até a semana [fh_prazo_panela]."
        hide npc_roommate
    elif etapa == "retorno":
        show favor_lia alternativo_neutral at favor_corpo_cozinha_esquerda
        show favor_guto alternativo_neutral at favor_corpo_cozinha_direita(29)
        favor_lia "Pode entrar. Hoje dá para conversar sem disputar a pia."
        call convivencia_trocar_contato("favor_lia")
        favor_guto "Dessa vez vou perguntar antes de contar gente."
        call convivencia_trocar_contato("favor_guto")
        if favor_historia_valor("jantar", "panela") == "emprestada":
            show npc_roommate neutral at favor_colega_cozinha
            npc_roommate "Opa. A sobrevivente."
            call convivencia_trocar_contato("npc_roommate")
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
            show npc_roommate neutral at favor_colega_cozinha
            npc_roommate "O segundo grupo veio depois que você saiu. Guardamos as cadeiras, como combinado."
        else:
            favor_lia "Sobrou pão. Não sobrou tudo para mim."
        # A tarefa escolhida deixou a mesa ou a pia diferentes.
        if favor_historia_valor("jantar", "tarefa") == "mesa":
            favor_lia "Ninguém esbarrou em cadeira para chegar na pia. A mesa ficou onde precisava."
        elif favor_historia_valor("jantar", "tarefa") == "lavar":
            favor_lia "Os utensílios do preparo já estavam secos no escorredor quando a gente levantou. Deu para sentar sem olhar para a pia."
        show favor_guto alternativo_explicando at favor_corpo_cozinha_direita(19)
        if favor_historia_valor("jantar", "cardapio") == "turnos":
            favor_guto "O segundo grupo foi combinado. Quero fazer isso antes do convite da próxima vez."
        elif favor_historia_valor("jantar", "cardapio") == "partes":
            favor_guto "Confirmar o que cada um traz funcionou melhor que contar promessa."
        else:
            favor_guto "Um prato só já deu trabalho. Preciso contar também quem prepara."
        show favor_lia alternativo_explicando at favor_corpo_cozinha_esquerda
        favor_lia "O pessoal concordou em separar uma prateleira comunitária. Podemos planejar a próxima contribuição, sem mexer nos potes particulares."
        show favor_guto alternativo_reacao at favor_corpo_cozinha_direita(14)
        favor_guto "Combinado tem menos surpresa. Ainda pode ter conversa."
        show favor_lia alternativo_reacao at favor_corpo_cozinha_esquerda
        favor_lia "Planejar já ajuda. A comida a gente combina antes."
        call favor_historia_acesso("jantar", _("Participar do planejamento da prateleira é opcional. Não exige comida como taxa para conviver."))
        $ favor_retornar("jantar", "retorno")
    elif etapa == "continuidade":
        show favor_lia alternativo_neutral at favor_corpo_cozinha_esquerda
        favor_lia "Escrevi ‘uma panela’ na receita e esqueci de dizer qual tamanho. Ainda bem que dá para perguntar."
        call convivencia_trocar_contato("favor_lia")
        if favor_historia_valor("jantar", "panela") == "devolvida":
            show npc_roommate neutral at favor_colega_cozinha
            npc_roommate "A minha voltou limpa. Hoje podemos planejar com a pequena."
            call convivencia_trocar_contato("npc_roommate")
        elif favor_historia_valor("jantar", "panela") == "emprestada":
            show npc_roommate neutral at favor_colega_cozinha
            npc_roommate "Antes de outra, precisamos acertar quando a minha volta."
            # A pendência só se resolve se a panela voltar de fato; combinar para depois deixa o empréstimo aberto.
            menu (tipo="conversa"):
                "Devolver a panela limpa agora":
                    $ favor_devolver("jantar", "jantar_panela_funda")
                    $ favor_escolher("jantar", "panela", "devolvida")
                    npc_roommate "Agora sim. A minha já está em casa; a gente planeja com a pequena."
                "Combinar a devolução depois":
                    npc_roommate "Então fica para antes da próxima refeição."
        call screen favor_folha(_("Prateleira comunitária"), [(_("Compartilhado"), _("Só alimentos identificados e autorizados. A próxima contribuição ainda será combinada.")), (_("Particular"), _("Nome e destino continuam valendo. Participar não libera todos os potes."))], origem=_("Planejamento; nenhuma refeição ou ingrediente criado"), imagem=favor_historia_asset("jantar_prateleira_comunitaria"))
        $ favor_retornar("jantar", "continuidade")
    return True
