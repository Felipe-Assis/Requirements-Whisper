label favor_historia_varal_chuva(etapa="preparar"):
    show varal_exposicao behind favor_pessoa, favor_pessoa_2
    $ set_available("all")
    if etapa == "preparar":
        "{i}A chuva forte já passou. No abrigo, Dora retira uma etiqueta molhada; Iara mantém um envelope seco sob o braço.{/i}"
        favor_dora "Veio ver a mostra? Ela ficou menor no caminho. A parte de fora não dá para usar hoje."
        favor_iara "E o meu trabalho é a parte comprida."
        favor_dora "Quer ajudar por quarenta e cinco minutos? Sem carregar nada molhado. Essas peças vão para secagem comigo."
        call favor_historia_convite("varal_chuva")
        if not _return:
            favor_iara "Vai por ali, que o chão está menos encharcado. A gente decide a montagem por aqui."
            hide varal_exposicao
            return False
        $ cg_mostrar("favor_varal_chuva_noite" if time_period() == "noite" else "favor_varal_chuva")
        favor_iara "São três fotos da minha janela. Tirando duas, parece que só fotografei janela. Com as três, parece que passei o dia fazendo isso."
        "{i}Ela ri primeiro e alisa o envelope.{/i}"
        favor_iara "Mas dá para ver o dia mudando. É essa parte que quero mostrar."
        $ cg_retirar()
        call screen favor_folha(_("O que cabe no abrigo"), [(_("Passagem central"), _("Manter livre. Uma pessoa com carrinho precisa atravessar.")), (_("Linha disponível"), _("Três impressões leves. Molduras pesadas ficam fora do varal.")), (_("Materiais e autoria"), _("Aquarelas úmidas ficam com as autoras. Etiquetas são refeitas consultando o registro e quem fez a obra.")), (_("Três janelas"), _("Manhã, tarde e noite; a comparação pertence ao conjunto de Iara."))], origem=_("Montagem coberta · chuva desta cena"), imagem=favor_historia_asset("varal_impressoes", "artefatos"))
        call screen favor_folha(_("O que aparece hoje"), [(_("Nenhuma composição mostra tudo"), _("Guardar uma obra exige combinar o que acontece com ela depois."))], [("rodizio", _("Rodízio anunciado, com as três janelas juntas depois"), _("Primeiro grupo agora. Dora assume a troca; o segundo inclui as três janelas quando a mãe de Iara chegar.")), ("historia", _("Foto da tarde e história contada por Iara"), _("Iara escolhe uma foto. Você acompanha o começo da conversa até seu horário; ela pode parar.")), ("segunda_etapa", _("Guardar o conjunto para uma etapa a confirmar"), _("Obras menores hoje. As três janelas ficam protegidas, com data explicitamente pendente."))], origem=_("Decisão conversada com Dora e Iara"))
        if _return is False:
            favor_dora "Obrigada pela ajuda até aqui. Eu assumo a montagem; sua saída não confirma uma composição."
            $ favor_escolher("varal_chuva", "ajuda_parcial", True)
            hide varal_exposicao
            return False
        $ favor_escolher("varal_chuva", "composicao", _return)
        if _return == "rodizio":
            favor_iara "Minha mãe só chega depois. Para mim, o segundo funciona. Quero as três juntas."
            favor_dora "Consultei as outras autoras. Eu faço a troca depois que você sair e aviso os horários na entrada."
        elif _return == "historia":
            favor_iara "De manhã fotografei a cortina. À tarde, a sombra. À noite, descobri meu reflexo nas três."
            "Visitante" "Então tem quatro coisas mudando."
            "{i}Uma visitante fica para perguntar; a outra segue. Iara olha as imagens de novo.{/i}"
        else:
            favor_iara "Prefiro mostrar juntas, mesmo que não seja hoje."
            favor_dora "Vou pedir o abrigo. O aviso fica ‘data em confirmação’, sem número inventado."
            $ favor_escolher("varal_chuva", "etapa_posterior", "pendente")
        "{i}Vocês terminam a composição aprovada, com passagem livre. Dora assume as próximas etapas.{/i}"
        $ favor_retornar("varal_chuva", "preparar")
        $ favor_concluir("varal_chuva", "montagem_confirmada")
    elif etapa == "retorno":
        if favor_historia_valor("varal_chuva", "composicao") == "rodizio":
            favor_dora "Troquei no horário combinado. As três ficaram juntas."
            $ favor_escolher("varal_chuva", "etapa_posterior", "troca_realizada")
            favor_iara "Minha mãe achou meu reflexo antes de mim. Pediu uma cópia e perguntou por que nunca abro a janela."
        elif favor_historia_valor("varal_chuva", "composicao") == "historia":
            favor_iara "Deixei a história escrita. Contei seis vezes e comecei a trocar manhã por noite. Minha janela ganhou fuso horário."
        else:
            favor_dora "Ainda não liberaram o abrigo. Iara preferiu esperar a levar o conjunto para um lugar pior."
            menu (tipo="conversa"):
                "Manter a lembrança da segunda etapa pendente":
                    $ favor_escolher("varal_chuva", "etapa_posterior", "pendente")
                "Encerrar meu lembrete, sem marcar a etapa como realizada":
                    $ favor_escolher("varal_chuva", "etapa_posterior", "lembrete_encerrado")
        favor_iara "Mandei fazer algumas cópias. Esta é da janela da tarde; os originais continuam comigo."
        call favor_historia_presente("varal_chuva", "varal_impressao", _("Iara oferece uma impressão pequena, autorizada para uso pessoal. Você pode deixar com ela."))
        $ favor_retornar("varal_chuva", "retorno")
    elif etapa == "continuidade":
        if favor_historia_valor("varal_chuva", "presente_varal_impressao"):
            favor_iara "Achou um canto para a janela da tarde? Na minha parede faz companhia para a janela de verdade."
            menu (tipo="conversa"):
                "Guardar a impressão para minha parede":
                    $ favor_escolher("varal_chuva", "destino_impressao", "quarto")
                "Continuar protegendo na mochila":
                    $ favor_escolher("varal_chuva", "destino_impressao", "mochila")
        else:
            favor_iara "A cópia que te mostrei ficou comigo. Trouxe junto das outras para a próxima conversa."
        $ favor_retornar("varal_chuva", "continuidade")
    hide varal_exposicao
    return True
