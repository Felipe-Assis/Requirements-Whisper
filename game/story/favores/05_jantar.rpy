# Cozinha em três distâncias: Lia ao fundo, junto do fogão; Guto no meio do piso; o colega perto de nós.
transform jantar_lia_fogao:
    subpixel True
    xanchor 0.5 xpos 560
    yanchor 1.0 ypos 910
    zoom 0.57

# "apoio": quanto os pés de cada pose de Guto ficam acima da base do PNG.
transform jantar_guto(apoio=0):
    subpixel True
    xanchor 0.5 xpos 1050
    yanchor 1.0 ypos (1010 + int(round(apoio * 0.66)))
    zoom 0.66

transform favor_colega_cozinha:
    subpixel True
    xanchor 0.5 xpos 1530
    yanchor 1.0 ypos 1340
    zoom 0.86

# Na segunda visita quem está perto é Lia; Guto fica junto da pia.
transform jantar_lia_perto:
    subpixel True
    xanchor 0.5 xpos 610
    yanchor 1.0 ypos 1225
    zoom 0.8

transform jantar_guto_pia(apoio=0):
    subpixel True
    xanchor 0.5 xpos 1090
    yanchor 1.0 ypos (900 + int(round(apoio * 0.57)))
    zoom 0.57

init python:
    def jantar_sentar():
        """Corta para a mesa. Quem serve o segundo grupo fica de pé, atrás das cadeiras; a comida é a escolhida."""
        cardapio = favor_historia_valor("jantar", "cardapio")
        g3_plano("favor_cozinha_mesa_g3")
        # Pessoas e tampo saíram do mesmo quadro: os braços apoiados ficam na frente do móvel.
        renpy.show("favor_lia mesa", at_list=[planos_pessoa(322, 1556, 1.0)], zorder=NO_MEIO_ZORDER)
        if cardapio == "turnos":
            renpy.show("npc_roommate neutral", at_list=[planos_pessoa(930, 1120, 0.66)])
            renpy.show("favor_guto neutral", at_list=[planos_pessoa(1430, 1150, 0.72)])
        else:
            renpy.show("npc_roommate jantar", at_list=[planos_pessoa(912, 1646, 1.0)], zorder=NO_MEIO_ZORDER)
            renpy.show("favor_guto mesa", at_list=[planos_pessoa(1492, 1626, 1.0)], zorder=NO_MEIO_ZORDER)
        if cardapio == "prato":
            g3_objeto("jantar_travessa_arroz", 1345, 722, 288, zorder=NO_MEIO_ZORDER)
        elif cardapio == "partes":
            g3_objeto("jantar_cesta_pao_fruta", 1345, 725, 240, zorder=NO_MEIO_ZORDER)

label favor_historia_jantar(etapa="preparar"):
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    call favor_historia_jantar_cena(etapa) from _favor_historia_jantar_cena
    $ fh_cena_ok = _return
    $ g3_fecha(fh_cena_antes)
    $ favor_cena_restaurar(fh_cena_antes)
    return fh_cena_ok

label favor_historia_jantar_cena(etapa="preparar"):
    $ set_available("all")
    if etapa == "preparar":
        show npc_roommate neutral at favor_colega_cozinha
        with dissolve
        npc_roommate "Vai comer por aqui, [player_name]? A gente está fazendo uma coisa pequena."
        call convivencia_trocar_contato("npc_roommate")
        show favor_guto neutral at jantar_guto(30)
        show favor_lia neutral at jantar_lia_fogao
        with corte_de_plano
        "{i}[NOME_FAVOR_GUTO] e [NOME_FAVOR_LIA], que também usam a cozinha da República, já estão com as panelas na mão.{/i}"
        favor_guto "Pequena com sete pessoas."
        call convivencia_trocar_contato("favor_guto")
        $ cam25_foco(0.3, 0.35, 1.12)
        favor_lia "Como assim sete?"
        call convivencia_trocar_contato("favor_lia")
        $ cam25_foco(0.72, 0.3, 1.05, t=1.0)
        npc_roommate "O número acabou de ser atualizado."
        $ cam25_sai()
        favor_lia "Você tem uma hora? Me diz o que topa fazer antes de eu te entregar uma faca."
        call favor_historia_convite("jantar")
        if not _return:
            npc_roommate "Fechado. Não vou guardar prato como se você tivesse confirmado."
            hide npc_roommate
            return False
        if game_hour < 15:
            "{i}Vocês começam a cozinhar para o almoço.{/i}"
        else:
            "{i}Vocês começam a cozinhar no fim da tarde. Você avisa que sai dali a uma hora.{/i}"
        show favor_lia explicando at jantar_lia_fogao
        $ cam25_foco(0.32, 0.35, 1.14)
        favor_lia "Eu combinei macarrão para três. Para sete, vai ser macarrão com lembrança de molho."
        show favor_guto explicando at jantar_guto(0)
        favor_guto "Achei que cada um ia trazer alguma coisa."
        show favor_lia reacao at jantar_lia_fogao
        favor_lia "Você falou isso para eles?"
        "{i}Ele tira o celular do bolso. Está falando agora.{/i}"
        $ cam25_sai()
        call screen favor_folha(_("O que já chegou à cozinha"), [(_("Prateleira compartilhada"), _("Arroz para a refeição e legumes. O pote marcado tem dono e almoço de amanhã: fica fechado.")), (_("Salada — Mari"), _("A tigela já está sob o bilhete, escondida pelos pratos. A salada chegou antes da notícia.")), (_("Mesa extensível"), _("Aberta, bloqueia a passagem até a pia. A extensão fica recolhida.")), (_("Panela do colega"), _("Pode ser usada com consentimento. Ele precisa dela limpa; levar para devolver é outro combinado."))], origem=_("Cozinha coletiva · contribuições confirmadas"), imagem=favor_historia_asset("jantar_bilhete_tigela"))
        hide favor_lia
        hide favor_guto
        hide npc_roommate
        with None
        $ rw_audio_direct("climax")
        $ cg_mostrar("favor_jantar")
        favor_lia "Quero comer com vocês. Não ficar aqui ouvindo vocês comerem."
        $ cg_retirar(animar=False)
        show favor_lia neutral at jantar_lia_fogao
        show favor_guto reacao at jantar_guto(18)
        show npc_roommate neutral at favor_colega_cozinha
        with g3_passagem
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
        $ jantar_sentar()
        with g3_passagem
        "{i}[NOME_FAVOR_LIA] se senta. Por alguns segundos, só se ouvem os talheres.{/i}"
        $ cam25_foco(0.3, 0.3, 1.07, t=2.2)
        favor_lia "Eu estava quase com raiva de alguém que nem sabia que precisava trazer pão."
        $ cam25_foco(0.72, 0.3, 1.07, t=1.8)
        favor_guto "Pode ficar um pouco com raiva de mim. Eu fiz o convite."
        favor_lia "Posso pedir que lave a tábua?"
        favor_guto "Muito mais concreto."
        $ cam25_sai()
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
        # A panela veio com você: só está na mesinha se ficou emprestada, e some quando é devolvida.
        if favor_historia_valor("jantar", "panela") == "emprestada":
            $ g3_objeto("jantar_panela_funda", 214, 632, 122)
        show favor_guto alternativo_neutral at jantar_guto_pia(29)
        show favor_lia alternativo_neutral at jantar_lia_perto
        with dissolve
        favor_lia "Pode entrar, [player_name]. Hoje dá para conversar sem disputar a pia."
        call convivencia_trocar_contato("favor_lia")
        $ cam25_foco(0.62, 0.3, 1.1, t=1.8)
        favor_guto "Dessa vez vou perguntar antes de contar gente."
        call convivencia_trocar_contato("favor_guto")
        if favor_historia_valor("jantar", "panela") == "emprestada":
            show npc_roommate neutral at favor_colega_cozinha
            with dissolve
            $ cam25_foco(0.85, 0.3, 1.12)
            npc_roommate "Opa. A sobrevivente."
            call convivencia_trocar_contato("npc_roommate")
            "{i}Você pergunta se ele está falando de você ou da panela.{/i}"
            # Da cara dele até a panela, na outra ponta da cozinha.
            $ cam25_foco(0.1, 0.47, 1.07, t=2.0)
            npc_roommate "Dos dois."
            $ cam25_sai()
            menu (tipo="conversa"):
                "Devolver a panela limpa":
                    $ renpy.hide("g3_objeto")
                    with corte_de_plano
                    $ favor_devolver("jantar", "jantar_panela_funda")
                    $ favor_escolher("jantar", "panela", "devolvida")
                    favor_guto "Voltou limpa! Mais limpa do que foi."
                "Manter a devolução pendente":
                    npc_roommate "Então vamos acertar isso antes da próxima refeição."
        else:
            $ cam25_sai()
        if favor_historia_valor("jantar", "cardapio") == "prato":
            favor_lia "O macarrão ficou para outro dia. Dessa vez eu não perdi a conversa."
        elif favor_historia_valor("jantar", "cardapio") == "turnos":
            show npc_roommate neutral at favor_colega_cozinha
            with dissolve
            npc_roommate "O segundo grupo veio depois que você saiu. Guardamos as cadeiras, como combinado."
        else:
            favor_lia "Sobrou pão. Não sobrou tudo para mim."
        # A tarefa escolhida deixou a mesa ou a pia diferentes.
        if favor_historia_valor("jantar", "tarefa") == "mesa":
            favor_lia "Ninguém esbarrou em cadeira para chegar na pia. A mesa ficou onde precisava."
        elif favor_historia_valor("jantar", "tarefa") == "lavar":
            favor_lia "Os utensílios do preparo já estavam secos no escorredor quando a gente levantou. Deu para sentar sem olhar para a pia."
        show favor_guto alternativo_explicando at jantar_guto_pia(19)
        $ cam25_foco(0.4, 0.3, 1.1)
        if favor_historia_valor("jantar", "cardapio") == "turnos":
            favor_guto "O segundo grupo foi combinado. Quero fazer isso antes do convite da próxima vez."
        elif favor_historia_valor("jantar", "cardapio") == "partes":
            favor_guto "Confirmar o que cada um traz funcionou melhor que contar promessa."
        else:
            favor_guto "Um prato só já deu trabalho. Preciso contar também quem prepara."
        $ cam25_sai()
        show favor_lia alternativo_explicando at jantar_lia_perto
        favor_lia "O pessoal concordou em separar uma prateleira comunitária. Podemos planejar a próxima contribuição, sem mexer nos potes particulares."
        favor_lia "O que você poria nessa prateleira, [player_name]?"
        menu (tipo="conversa"):
            "Arroz":
                favor_lia "Arroz some primeiro. Compra dois."
            "Café":
                favor_lia "Aí o Guto não sai mais daqui."
            "Etiqueta e caneta":
                favor_lia "Finalmente alguém."
        show favor_guto alternativo_reacao at jantar_guto_pia(14)
        favor_guto "Combinado tem menos surpresa. Ainda pode ter conversa."
        show favor_lia alternativo_reacao at jantar_lia_perto
        $ cam25_foco(0.25, 0.25, 1.12, t=2.0, desfoque=4)
        favor_lia "Planejar já ajuda. A comida a gente combina antes."
        $ cam25_sai()
        call favor_historia_acesso("jantar", _("Participar do planejamento da prateleira é opcional. Não exige comida como taxa para conviver."))
        $ favor_retornar("jantar", "retorno")
    elif etapa == "continuidade":
        show favor_lia alternativo_neutral at jantar_lia_fogao
        $ cam25_foco(0.32, 0.35, 1.16, t=2.4)
        favor_lia "Escrevi ‘uma panela’ na receita e esqueci de dizer qual tamanho. Para sete pessoas, qual você usaria?"
        menu (tipo="conversa"):
            "A funda":
                favor_lia "A funda. E ainda vai respingar no fogão."
            "Duas pequenas":
                favor_lia "Dois fogos, então. Gostei, sai na metade do tempo."
        call convivencia_trocar_contato("favor_lia")
        if favor_historia_valor("jantar", "panela") == "devolvida":
            show npc_roommate neutral at favor_colega_cozinha
            with dissolve
            $ cam25_foco(0.8, 0.3, 1.1)
            npc_roommate "A minha voltou limpa. Hoje podemos planejar com a pequena."
            call convivencia_trocar_contato("npc_roommate")
        elif favor_historia_valor("jantar", "panela") == "emprestada":
            show npc_roommate neutral at favor_colega_cozinha
            with dissolve
            $ cam25_foco(0.8, 0.3, 1.1)
            npc_roommate "Antes de outra, precisamos acertar quando a minha volta."
            # A pendência só se resolve se a panela voltar de fato; combinar para depois deixa o empréstimo aberto.
            menu (tipo="conversa"):
                "Devolver a panela limpa agora":
                    $ favor_devolver("jantar", "jantar_panela_funda")
                    $ favor_escolher("jantar", "panela", "devolvida")
                    npc_roommate "Agora sim. A minha já está em casa; a gente planeja com a pequena."
                "Combinar a devolução depois":
                    npc_roommate "Então fica para antes da próxima refeição."
        $ cam25_sai()
        call screen favor_folha(_("Prateleira comunitária"), [(_("Compartilhado"), _("Só alimentos identificados e autorizados. A próxima contribuição ainda será combinada.")), (_("Particular"), _("Nome e destino continuam valendo. Participar não libera todos os potes."))], origem=_("Planejamento; nenhuma refeição ou ingrediente criado"), imagem=favor_historia_asset("jantar_prateleira_comunitaria"))
        $ favor_retornar("jantar", "continuidade")
    return True
