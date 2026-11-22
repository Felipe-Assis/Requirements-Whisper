label favor_historia_mostra(etapa="preparar"):
    $ set_available("all")
    if etapa in ("evento", "continuidade"):
        scene bg mostra_auditorio
    show screen informacoes_mostra(etapa)
    $ favor_historia_pessoa("helena", "retorno_neutral" if etapa in ("retorno", "continuidade") else "neutral")
    if etapa == "preparar":
        "{i}Uma caixa de bases de papelão não cabe embaixo da mesa. [NOME_FAVOR_HELENA] tenta mais uma vez, depois aceita que vai ter de sentar de lado.{/i}"
        $ favor_historia_pessoa("helena", "positive")
        favor_helena "Eu anunciei uma atividade pequena. A caixa está tentando me desmentir."
        call convivencia_trocar_contato("favor_helena")
        $ favor_historia_pessoa("helena", "neutral")
        favor_helena "Semana que vem, na Maré: três minutos para mostrar uma tentativa. Pode falar ou ajudar na montagem. Hoje são trinta minutos; o evento leva uma hora, além da viagem."
        call favor_historia_convite("mostra")
        if not _return:
            favor_helena "Está bem. Se passar por lá, não vou te puxar para o palco."
            $ renpy.hide("mostra_cartoes")
            hide screen informacoes_mostra
            return False
        menu (tipo="conversa"):
            "Apresentar uma tentativa com o exemplo da optativa":
                $ favor_escolher("mostra", "papel", "apresentar")
                favor_helena "Problema, tentativa e resultado. Se o resultado ainda é uma pergunta, escreva a pergunta."
            "Ajudar a montar a mesa do grupo":
                $ favor_escolher("mostra", "papel", "montagem")
                favor_helena "A mesa também fala. Vamos dar o crédito a quem fez o exemplo, e o da montagem a você."
        call screen favor_folha(_("Os três cartões"), [(_("Problema"), _("As pessoas não sabem quais guarda-chuvas estão livres na sala de estudo.")), (_("Tentativa"), _("Etiquetas no suporte indicam o que pode ser retirado.")), (_("Resultado observado"), _("Duas pessoas encontraram um guarda-chuva. A devolução ainda não foi observada."))], [("problema", _("Começar pelo problema"), _("Problema → etiquetas → duas retiradas; devolução em aberto.")), ("tentativa", _("Começar pelas etiquetas"), _("Etiquetas → explicar o empréstimo → duas retiradas; devolução em aberto.")), ("resultado", _("Começar pelo resultado"), _("Duas retiradas → explicar o problema → mostrar a tentativa. Duas de quantas? Pergunta ainda aberta."))], origem=_("Exemplo ficcional da optativa · montagem local"), imagem=favor_historia_asset("cartoes_mostra"))
        if _return is False:
            favor_helena "Deixo os cartões separados. Ainda não vou chamar isso de ensaio pronto."
            $ renpy.hide("mostra_cartoes")
            hide screen informacoes_mostra
            return False
        $ favor_escolher("mostra", "ordem", _return)
        if _return == "problema":
            favor_helena "Entendi para que serve. Agora fiquei esperando você mostrar a etiqueta."
        elif _return == "tentativa":
            favor_helena "Achei que fosse etiqueta de preço. Conta logo o que está sendo emprestado."
        else:
            favor_helena "Duas pessoas conseguiram. Duas de quantas? Pode ser uma pergunta para deixar aqui."
        $ favor_historia_pessoa("helena", "thinking")
        favor_helena "E quem fez essa parte com você?"
        $ favor_historia_pessoa("helena", "neutral")
        "{i}O exemplo é do grupo da optativa. Você ainda não confirmou nomes individuais para a exposição.{/i}"
        menu (tipo="conversa"):
            "Usar crédito coletivo e identificar minha montagem":
                $ favor_escolher("mostra", "credito", "grupo_optativa_montagem")
            "Pedir confirmação dos nomes; manter coletivo enquanto isso":
                $ favor_escolher("mostra", "credito", "coletivo_nomes_pendentes")
        favor_helena "Sem resposta, continua coletivo. Agora conseguimos ler o começo de longe."
        $ favor_retornar("mostra", "preparar")
    elif etapa == "evento":
        $ mostra_cartoes_mostrar(corrigido=False)
        "{i}A persiana emperra. Na projeção, a seta fina parece uma marca da parede. Os cartões continuam legíveis na mesa.{/i}"
        "Pessoa no fundo" "Isso é uma seta ou sujeira?"
        favor_helena "Ainda temos os cartões. Não vamos gastar seus três minutos discutindo com a persiana."
        call convivencia_trocar_contato("favor_helena")
        "{i}Você lê a frase grande: ‘Resolve o empréstimo’. Só a retirada foi observada. Você troca a frase antes de apresentar.{/i}"
        $ mostra_cartoes_mostrar()
        call screen favor_folha(_("O que podemos afirmar"), [(_("Promessa corrigida"), _("Observamos duas retiradas. A devolução ainda é uma pergunta.")), (_("Crédito"), _("Exemplo do grupo da optativa. Os nomes ainda estão por confirmar; vale o crédito coletivo.") if favor_historia_valor("mostra", "credito") == "coletivo_nomes_pendentes" else _("Exemplo do grupo da optativa; apresentação e montagem identificadas separadamente."))], [("mesa", _("Chamar para a mesa"), _("As pessoas próximas examinam os cartões. Quem ficar ao fundo recebe uma versão ampliada depois.")), ("seta", _("Desenhar um percurso grande"), _("Uma seta mostra a retirada. O segundo exemplo permanece na mesa, fora da fala.")), ("dupla", _("Dividir a demonstração com Helena"), _("Helena mostra a retirada. Você explica o que falta e mantém o crédito do grupo."))], origem=_("Mostra dos três minutos · formato da participação"))
        if _return is False:
            favor_helena "Posso segurar seu lugar enquanto você decide. Não vou anunciar que você apresentou."
            $ renpy.hide("mostra_cartoes")
            hide screen informacoes_mostra
            return False
        $ favor_escolher("mostra", "formato", _return)
        $ mostra_cartoes_mostrar()
        if _return == "mesa":
            "{i}Você chama o público para perto. Duas pessoas ficam no fundo; você separa os cartões ampliados para elas.{/i}"
            "Visitante" "E se eu devolver em outra sala?"
            favor_helena "Essa pergunta não estava no ensaio. Vamos guardar."
        elif _return == "seta":
            "{i}Você desenha uma seta enorme. Alguém reconhece a seta perdida, agora inteira, e ri.{/i}"
            favor_helena "Agora dá para ver até do ponto de ônibus."
        else:
            $ cg_mostrar("favor_mostra")
            "{i}Helena encena a retirada. Vocês hesitam ao trocar a fala e deixam a comparação final nos cartões, sem estourar os três minutos.{/i}"
            favor_helena "Gostei do sinal com o cartão. Eu já ia continuar a sua parte."
            $ cg_retirar()
        "Visitante" "Tenho um guarda-chuva em casa que nunca descobri de quem era."
        "{i}Uma segunda pessoa olha para a própria mochila. A sala ri antes da próxima mesa.{/i}"
        # O formato escolhido decide o que quem estava na sala conseguiu acompanhar.
        if favor_historia_valor("mostra", "formato") == "mesa":
            "{i}No fundo, as duas pessoas leem os cartões ampliados e conseguem ver o que foi observado: duas retiradas. Da devolução, ninguém tem notícia.{/i}"
        elif favor_historia_valor("mostra", "formato") == "seta":
            "{i}Da última fileira dá para seguir a seta inteira, mas o segundo exemplo ficou na mesa e quase ninguém chegou a vê-lo.{/i}"
        else:
            "{i}A retirada e o que falta saíram em falas separadas, uma de cada voz. Quem chegou no meio olhou os cartões para entender o começo.{/i}"
        if favor_historia_valor("mostra", "papel") == "apresentar":
            favor_helena "Sua parte terminou. Obrigada por falar os seus três minutos e pelo cuidado com o que a gente podia dizer."
        else:
            favor_helena "Sua parte terminou. Obrigada por ficar na montagem e pelo cuidado com o que a gente podia dizer."
        $ favor_escolher("mostra", "pergunta", "devolucao_outra_sala")
        $ favor_retornar("mostra", "evento")
        $ favor_concluir("mostra", "contribuicao_confirmada")
        call favor_historia_presente("mostra", "cartoes_mostra", _("Helena devolve os três cartões que vocês realmente usaram. Você quer guardar?"))
        call favor_historia_presente("mostra", "passe_colaborador", _("Ela oferece um passe de colaborador desta edição. Uma visita aos bastidores ainda precisa de horário e vaga."))
    elif etapa == "retorno":
        $ favor_historia_pessoa("helena", "retorno_thinking")
        favor_helena "Trouxe a pergunta que sobrou. Quer conversar ou guardar?"
        call convivencia_trocar_contato("favor_helena")
        $ favor_historia_pessoa("helena", "retorno_neutral")
        menu (tipo="conversa"):
            "Perguntar onde seria registrada a devolução em outra sala":
                favor_helena "Eu ia dizer ‘na nossa ficha’. Mas a outra sala tem outra ficha. Primeiro precisamos ouvir quem recebe."
                $ favor_escolher("mostra", "retorno_pergunta", "conversada")
            "Guardar como pergunta em aberto":
                favor_helena "Então fica como pergunta. Não vou escrever ‘resolvido’ por cima."
                $ favor_escolher("mostra", "retorno_pergunta", "guardada")
        $ favor_historia_pessoa("helena", "retorno_positive")
        if favor_historia_valor("mostra", "formato") == "seta":
            favor_helena "A seta gigante aparece na foto do mural. Ocupa quase tanto espaço quanto a caixa."
        elif favor_historia_valor("mostra", "formato") == "mesa":
            favor_helena "Na foto, dá para ver o semicírculo que vocês fizeram em volta da mesa."
        elif favor_historia_valor("mostra", "formato") == "dupla":
            favor_helena "Na foto ficaram nossos dois lugares de fala e os cartões entre eles."
        else:
            favor_helena "Na foto, os três cartões aparecem em cima da mesa, na ordem em que vocês os deixaram."
        # A legenda segue o que foi confirmado: sem confirmação de nomes, continua coletiva.
        if favor_historia_valor("mostra", "credito") == "coletivo_nomes_pendentes":
            favor_helena "A legenda do mural diz ‘grupo da optativa’. Os nomes entram quando cada pessoa confirmar; não escrevi nenhum por palpite."
        elif favor_historia_valor("mostra", "credito") == "grupo_optativa_montagem":
            favor_helena "A legenda do mural diz ‘grupo da optativa’, com a montagem identificada. Os outros nomes continuam coletivos."
        $ favor_historia_pessoa("helena", "retorno_neutral")
        call favor_historia_acesso("mostra", _("Helena oferece uma visita acompanhada de vinte minutos à próxima montagem. A reserva depende da agenda; o passe sozinho não abre a área."))
        $ favor_retornar("mostra", "retorno")
    elif etapa == "continuidade":
        $ mostra_cartoes_mostrar()
        favor_helena "Trouxe os três cartões? Hoje vamos olhar pela porta por onde o público entra."
        call convivencia_trocar_contato("favor_helena")
        "{i}Helena confirma a mesa reservada. Vocês reaproveitam a ordem escolhida, sem mudar a pergunta em aberto por um resultado inventado.{/i}"
        menu (tipo="conversa"):
            "Ajudar a posicionar os cartões":
                "{i}Você desloca a base até o primeiro cartão deixar de esconder o segundo.{/i}"
            "Observar a leitura da entrada":
                "{i}Você fica na porta e conta o que consegue ler. Helena ajusta a base.{/i}"
        # O primeiro cartão é o da ordem que a pessoa escolheu no ensaio.
        if favor_historia_valor("mostra", "ordem") == "tentativa":
            favor_helena "A etiqueta vem primeiro e ninguém sabe ainda o que está sendo emprestado. Hoje a gente cola uma frase embaixo dela. Obrigada."
        elif favor_historia_valor("mostra", "ordem") == "resultado":
            favor_helena "O resultado vem primeiro, então o ‘duas de quantas?’ chega antes do problema. Hoje a gente deixa o problema mais perto da frente. Obrigada."
        else:
            favor_helena "Hoje o primeiro cartão não precisa gritar. Obrigada."
        $ favor_retornar("mostra", "continuidade")
    $ renpy.hide("favor_pessoa")
    $ renpy.hide("favor_banco")
    $ renpy.hide("mostra_cartoes")
    hide screen informacoes_mostra
    return True
