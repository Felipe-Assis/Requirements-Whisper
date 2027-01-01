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
        config.show("favor_lia mesa", at_list=[planos_pessoa(322, 1556, 1.0)], zorder=NO_MEIO_ZORDER)
        if cardapio == "turnos":
            config.show("npc_roommate neutral", at_list=[planos_pessoa(930, 1120, 0.66)])
            config.show("favor_guto neutral", at_list=[planos_pessoa(1430, 1150, 0.72)])
        else:
            config.show("npc_roommate jantar", at_list=[planos_pessoa(912, 1646, 1.0)], zorder=NO_MEIO_ZORDER)
            config.show("favor_guto mesa", at_list=[planos_pessoa(1492, 1626, 1.0)], zorder=NO_MEIO_ZORDER)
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
        npc_roommate "E aí, vai comer por aqui? A gente tá fazendo uma coisa pequena."
        call convivencia_trocar_contato("npc_roommate")
        show favor_guto neutral at jantar_guto(30)
        show favor_lia neutral at jantar_lia_fogao
        with corte_de_plano
        "{i}[NOME_FAVOR_GUTO] e [NOME_FAVOR_LIA], que também usam a cozinha da República, já estão com as panelas na mão.{/i}"
        favor_guto "Pequena com sete pessoas."
        call convivencia_trocar_contato("favor_guto")
        $ cam25_foco(0.3, 0.35, 1.12)
        favor_lia "Sete? Como assim, sete?"
        call convivencia_trocar_contato("favor_lia")
        $ cam25_foco(0.72, 0.3, 1.05, t=1.0)
        npc_roommate "Agora são sete! Acabaram de confirmar no grupo."
        $ cam25_sai()
        favor_lia "Você tem uma hora? Me diz o que topa fazer antes de eu te entregar uma faca."
        call favor_historia_convite("jantar")
        if not _return:
            npc_roommate "Fechado! Mas prato eu não guardo, hein? Depois não vem chorar."
            hide npc_roommate
            return False
        if game_hour < 15:
            "{i}Vocês começam a cozinhar para o almoço.{/i}"
        else:
            "{i}Vocês começam a cozinhar no fim da tarde. Você avisa que sai dali a uma hora.{/i}"
        show favor_lia explicando at jantar_lia_fogao
        $ cam25_foco(0.32, 0.35, 1.14)
        favor_lia "Eu combinei macarrão pra três. Pra sete, vai ser macarrão com uma lembrança de molho!"
        show favor_guto explicando at jantar_guto(0)
        favor_guto "É que eu achei que cada um ia trazer alguma coisa..."
        show favor_lia reacao at jantar_lia_fogao
        favor_lia "E você falou isso pra eles?"
        "{i}Ele tira o celular do bolso. Está falando agora.{/i}"
        $ cam25_sai()
        call screen favor_folha(_("O que já chegou à cozinha"), [(_("Prateleira compartilhada"), _("Arroz para a refeição e legumes. O pote marcado tem dono e almoço de amanhã: fica fechado.")), (_("Salada — Mari"), _("A tigela já está sob o bilhete, escondida pelos pratos. A salada chegou antes da notícia.")), (_("Mesa extensível"), _("Aberta, bloqueia a passagem até a pia. A extensão fica recolhida.")), (_("Panela do colega"), _("Pode ser usada com consentimento. Ele precisa dela limpa; levar para devolver é outro combinado."))], origem=_("Cozinha coletiva · contribuições confirmadas"), imagem=favor_historia_asset("jantar_bilhete_tigela"))
        hide favor_lia
        hide favor_guto
        hide npc_roommate
        with None
        $ rw_audio_direct("climax")
        $ cg_mostrar("favor_jantar")
        favor_lia "Eu quero comer com vocês, não ficar aqui só ouvindo vocês comerem!"
        $ cg_retirar(animar=False)
        show favor_lia neutral at jantar_lia_fogao
        show favor_guto reacao at jantar_guto(18)
        show npc_roommate neutral at favor_colega_cozinha
        with corte_de_plano
        call screen favor_folha(_("Uma refeição possível"), [(_("Tempo combinado"), _("Uma hora. Passagem livre. Quem cozinha também senta."))], [("prato", _("Arroz com legumes e a salada"), _("Um prato só. Molho guardado com autorização; mesa recolhida, cadeiras fora da passagem.")), ("turnos", _("Dois momentos, depois de consultar os convidados"), _("Lia e você comem no primeiro. Colega e Guto precisam assumir serviço e limpeza do segundo.")), ("partes", _("Reunir somente contribuições confirmadas"), _("Pão e fruta confirmados, salada já presente. ‘Vejo o que consigo’ não entra na conta."))], origem=_("Escolha do grupo · sem usar comida privada"))
        if _return is False:
            favor_lia "Pode deixar que eu assumo daqui. Depois a gente te conta o que conseguiu combinar."
            hide npc_roommate
            return False
        $ favor_escolher("jantar", "cardapio", _return)
        if _return == "turnos":
            favor_guto "Conferi aqui, dois vão chegar depois mesmo. Eu sirvo o segundo grupo e lavo a tábua."
            npc_roommate "E eu fico pra limpar e guardar as cadeiras. A Lia come no primeiro."
            favor_lia "Isso, por favor."
        elif _return == "partes":
            favor_guto "Confirmaram o pão, confirmaram a fruta, e um me respondeu ‘vejo o que consigo’."
            npc_roommate "Pô, esse é o prato que mais sai aqui. Vamos contar só com os outros."
        else:
            favor_guto "Eu corto os legumes, se alguém me mostrar o tamanho."
            favor_lia "Eu mostro. E depois eu sento!"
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
        with corte_de_plano
        "{i}[NOME_FAVOR_LIA] se senta. Por alguns segundos, só se ouvem os talheres.{/i}"
        $ cam25_foco(0.3, 0.3, 1.07, t=2.2)
        if favor_historia_valor("jantar", "cardapio") == "partes":
            favor_lia "Eu tava quase com raiva de gente que nem sabia que era pra trazer pão."
        else:
            favor_lia "Eu tava quase com raiva de gente que só fez uma coisa. Aceitou um convite pra jantar."
        $ cam25_foco(0.72, 0.3, 1.07, t=1.8)
        favor_guto "Pode ficar com um pouco de raiva de mim, fui eu que convidei."
        favor_lia "E se eu só te cobrar a tábua lavada?"
        favor_guto "Bem melhor, isso eu sei resolver!"
        $ cam25_sai()
        npc_roommate "Uma hora, lembra? Você já fez a sua parte, pode ir."
        $ favor_escolher("jantar", "tarefa_encerrada", True)
        $ favor_retornar("jantar", "preparar")
        $ favor_concluir("jantar", "refeicao_e_tarefa")
        # A receita descreve o que a refeição teve de verdade: só o confirmado, sem inventar prato.
        $ renpy.dynamic("fh_receita_texto")
        if favor_historia_valor("jantar", "cardapio") == "partes":
            $ fh_receita_texto = _("Lia oferece a receita com o que foi servido: pão, fruta e a salada que já estava pronta.")
        elif favor_historia_valor("jantar", "cardapio") == "turnos":
            $ fh_receita_texto = _("Lia oferece a receita com as quantidades e a ordem dos dois turnos. Ela anotou que a salada já estava pronta.")
        else:
            $ fh_receita_texto = _("Lia oferece a receita do arroz com legumes, com as quantidades e uma nota sobre a salada que já estava pronta.")
        call favor_historia_presente("jantar", "jantar_receita", fh_receita_texto)
        menu (tipo="conversa"):
            "Deixar a panela lavada na cozinha":
                $ favor_escolher("jantar", "panela", "ficou")
                npc_roommate "Valeu! Amanhã cedo eu preciso dela."
            "Assumir a devolução da panela, se houver prazo possível":
                $ renpy.dynamic("fh_panela")
                $ fh_panela = favor_emprestar("jantar", "jantar_panela_funda", NOME_NPC_ROOMMATE, min(im_semana_atual + 1, 8))
                $ favor_escolher("jantar", "panela", "emprestada" if fh_panela else "ficou")
                if not fh_panela:
                    npc_roommate "Deixa ela aí mesmo! Com esse seu horário, a coitada nunca mais voltava."
                else:
                    $ renpy.dynamic("fh_prazo_panela")
                    $ fh_prazo_panela = favores_itens["jantar_panela_funda"]["prazo"]
                    npc_roommate "Combinado. Quero ela limpa de volta até a semana [fh_prazo_panela], hein?"
        hide npc_roommate
    elif etapa == "retorno":
        # A panela veio com você: só está na mesinha se ficou emprestada, e some quando é devolvida.
        if favor_historia_valor("jantar", "panela") == "emprestada":
            $ g3_objeto("jantar_panela_funda", 214, 632, 122)
        show favor_guto alternativo_neutral at jantar_guto_pia(29)
        show favor_lia alternativo_neutral at jantar_lia_perto
        with dissolve
        favor_lia "Pode entrar! Hoje dá pra conversar sem disputar a pia."
        call convivencia_trocar_contato("favor_lia")
        $ cam25_foco(0.62, 0.3, 1.1, t=1.8)
        favor_guto "Dessa vez eu vou perguntar antes de sair contando gente."
        call convivencia_trocar_contato("favor_guto")
        if favor_historia_valor("jantar", "panela") == "emprestada":
            show npc_roommate neutral at favor_colega_cozinha
            with dissolve
            $ cam25_foco(0.85, 0.3, 1.12)
            npc_roommate "Opa, olha quem sobreviveu!"
            call convivencia_trocar_contato("npc_roommate")
            "{i}Você pergunta se ele está falando de você ou da panela.{/i}"
            # Da cara dele até a panela, na outra ponta da cozinha.
            $ cam25_foco(0.1, 0.47, 1.07, t=2.0)
            npc_roommate "Dos dois, ué."
            $ cam25_sai()
            menu (tipo="conversa"):
                "Devolver a panela limpa":
                    $ renpy.hide("g3_objeto")
                    with corte_de_plano
                    $ favor_devolver("jantar", "jantar_panela_funda")
                    $ favor_escolher("jantar", "panela", "devolvida")
                    favor_guto "Voltou limpa! Tá mais limpa do que quando saiu."
                "Manter a devolução pendente":
                    npc_roommate "Bora resolver isso antes da próxima refeição, que eu tô com saudade da minha panela!"
        else:
            $ cam25_sai()
        if favor_historia_valor("jantar", "cardapio") == "prato":
            favor_lia "O macarrão ficou pra outro dia, mas pelo menos eu não perdi a conversa."
        elif favor_historia_valor("jantar", "cardapio") == "turnos":
            show npc_roommate neutral at favor_colega_cozinha
            with dissolve
            npc_roommate "O segundo grupo chegou depois que você saiu. E as cadeiras tavam lá, guardadas como a gente combinou. Eu vigiei!"
        else:
            favor_lia "Sobrou pão! Só não sobrou o serviço todo pra mim."
        # A tarefa escolhida deixou a mesa ou a pia diferentes.
        if favor_historia_valor("jantar", "tarefa") == "mesa":
            favor_lia "E ninguém esbarrou em cadeira pra chegar na pia. A mesa ficou no lugar certo."
        elif favor_historia_valor("jantar", "tarefa") == "lavar":
            favor_lia "Quando a gente levantou, a louça que a gente usou pra cozinhar já tava seca no escorredor. Comi sem ficar de olho na pia."
        show favor_guto alternativo_explicando at jantar_guto_pia(19)
        $ cam25_foco(0.4, 0.3, 1.1)
        if favor_historia_valor("jantar", "cardapio") == "turnos":
            favor_guto "Combinar o segundo grupo deu certo. Só que da próxima vez eu combino antes de convidar."
        elif favor_historia_valor("jantar", "cardapio") == "partes":
            favor_guto "Ainda bem que a gente perguntou o que cada um ia trazer. Senão eu ia contar até com aquele ‘vejo o que consigo’."
        else:
            favor_guto "Um prato só já deu um trabalhão! Eu contei direitinho quantas pessoas vinham comer e nem pensei em quem ia cozinhar."
        $ cam25_sai()
        show favor_lia alternativo_explicando at jantar_lia_perto
        favor_lia "O pessoal topou separar uma prateleira pra todo mundo. Aí a gente combina o que pôr lá sem mexer nos potes dos outros."
        favor_lia "O que você ia botar nessa prateleira?"
        menu (tipo="conversa"):
            "Arroz":
                favor_lia "Arroz é o primeiro que some. Compra dois."
            "Café":
                favor_lia "Ih, aí o Guto não sai mais daqui."
            "Etiqueta e caneta":
                favor_lia "Etiqueta! Finalmente alguém falou em etiqueta."
        show favor_guto alternativo_reacao at jantar_guto_pia(14)
        favor_guto "É, se a gente combinar antes, pelo menos não tem aquele susto. Mas ainda dá pra vir aqui só pra conversar, né?"
        show favor_lia alternativo_reacao at jantar_lia_perto
        $ cam25_foco(0.25, 0.25, 1.12, t=2.0, desfoque=4)
        favor_lia "Claro que dá! Se ajudar a pensar no que a gente vai fazer, melhor ainda. Só me avisa antes se for pra cozinhar."
        $ cam25_sai()
        call favor_historia_acesso("jantar", _("Participar do planejamento da prateleira é opcional. Não exige comida como taxa para conviver."))
        $ favor_retornar("jantar", "retorno")
    elif etapa == "continuidade":
        show favor_lia alternativo_neutral at jantar_lia_fogao
        with dissolve
        $ cam25_foco(0.32, 0.35, 1.16, t=2.4)
        favor_lia "Tô pensando na receita pro próximo jantar. Aqui diz ‘uma panela’. Custava dizer o tamanho? Pra sete pessoas, qual você ia usar?"
        menu (tipo="conversa"):
            "A funda":
                favor_lia "A funda, é. E ainda vai respingar no fogão todo."
            "Duas pequenas":
                favor_lia "Duas bocas do fogão? Gostei, sai na metade do tempo."
        call convivencia_trocar_contato("favor_lia")
        if favor_historia_valor("jantar", "panela") == "devolvida":
            show npc_roommate neutral at favor_colega_cozinha
            with dissolve
            $ cam25_foco(0.8, 0.3, 1.1)
            npc_roommate "A minha panela voltou limpa. Hoje dá pra planejar com a pequena."
            call convivencia_trocar_contato("npc_roommate")
        elif favor_historia_valor("jantar", "panela") == "emprestada":
            show npc_roommate neutral at favor_colega_cozinha
            with dissolve
            $ cam25_foco(0.8, 0.3, 1.1)
            npc_roommate "Epa, outra panela? E a minha, volta quando?"
            # A pendência só se resolve se a panela voltar de fato; combinar para depois deixa o empréstimo aberto.
            menu (tipo="conversa"):
                "Devolver a panela limpa agora":
                    $ favor_devolver("jantar", "jantar_panela_funda")
                    $ favor_escolher("jantar", "panela", "devolvida")
                    npc_roommate "Agora sim! Com a minha em casa, a gente planeja com a pequena."
                "Combinar a devolução depois":
                    npc_roommate "Tá, mas antes da próxima refeição eu quero ela aqui."
        $ cam25_sai()
        call screen favor_folha(_("Prateleira comunitária"), [(_("Compartilhado"), _("Só alimentos identificados e autorizados. A próxima contribuição ainda será combinada.")), (_("Particular"), _("Nome e destino continuam valendo. Participar não libera todos os potes."))], origem=_("Planejamento; nenhuma refeição ou ingrediente criado"), imagem=favor_historia_asset("jantar_prateleira_comunitaria"))
        $ favor_retornar("jantar", "continuidade")
    return True
