label favor_historia_varal_chuva(etapa="preparar"):
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    call favor_historia_varal_chuva_cena(etapa) from _favor_historia_varal_chuva_cena
    $ fh_cena_ok = _return
    $ favor_cena_restaurar(fh_cena_antes)
    return fh_cena_ok

label favor_historia_varal_chuva_cena(etapa="preparar"):
    show varal_exposicao behind favor_pessoa, favor_pessoa_2, favor_dora, favor_iara
    $ set_available("all")
    if etapa == "preparar":
        "{i}A chuva forte já passou. No abrigo, Dora retira uma etiqueta molhada; Iara mantém um envelope seco sob o braço.{/i}"
        show favor_dora neutral at favor_corpo_varal_esquerda
        show favor_iara neutral at favor_corpo_varal_direita
        favor_dora "Veio ver a mostra? Ela ficou menor no caminho. A parte de fora não dá para usar hoje."
        call convivencia_trocar_contato("favor_dora")
        favor_iara "E o meu trabalho é a parte comprida."
        call convivencia_trocar_contato("favor_iara")
        show favor_dora explicando at favor_corpo_varal_esquerda
        favor_dora "Quer ajudar por quarenta e cinco minutos? Sem carregar nada molhado. Essas peças vão para secagem comigo."
        call favor_historia_convite("varal_chuva")
        if not _return:
            show favor_iara reacao at favor_corpo_varal_direita
            favor_iara "Vai por ali, que o chão está menos encharcado. A gente decide a montagem por aqui."
            hide varal_exposicao
            return False
        hide favor_dora
        hide favor_iara
        $ cg_mostrar("favor_varal_chuva_noite" if time_period() == "noite" else "favor_varal_chuva")
        favor_iara "São três fotos da minha janela. Tirando duas, parece que só fotografei janela. Com as três, parece que passei o dia fazendo isso."
        "{i}Ela ri primeiro e alisa o envelope.{/i}"
        favor_iara "Mas dá para ver o dia mudando. É essa parte que quero mostrar."
        $ cg_retirar()
        show favor_dora reacao at favor_corpo_varal_esquerda
        favor_dora "As molhadas vão para secagem. Não vou pendurar só para parecer que coube tudo."
        # Ensaio opcional na corda: aberto por um botão durante estas falas, sem pausar o roteiro
        # nem gravar nada no favor. A decisão continua na folha "O que aparece hoje".
        show screen varal_ensaio_convite
        show favor_iara explicando at favor_corpo_varal_direita
        "{i}Iara abre o envelope sobre o banco. Na corda, três pregadores continuam livres.{/i}"
        favor_iara "Quero comparar as três. Uma sozinha conta outra coisa."
        show favor_iara reacao at favor_corpo_varal_direita
        favor_iara "Se não couber hoje, prefiro combinar o que acontece depois."
        hide screen varal_ensaio_convite
        hide screen varal_ensaio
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
        # O fechamento mostra só o que foi confirmado; a segunda etapa continua prevista, sem data.
        if favor_historia_valor("varal_chuva", "composicao") == "rodizio":
            "{i}O primeiro grupo sobe no varal, com a passagem livre. O segundo, com as três janelas, entra quando a mãe de Iara chegar: sem hora marcada. Dora assume a troca.{/i}"
        elif favor_historia_valor("varal_chuva", "composicao") == "historia":
            "{i}Só a fotografia da tarde sobe no varal, com a etiqueta de Iara. As outras duas voltam ao envelope. Dora assume as próximas etapas.{/i}"
        else:
            "{i}Obras menores no varal, com a passagem livre. As três janelas ficam protegidas; a etiqueta diz ‘data em confirmação’. Dora assume as próximas etapas.{/i}"
        $ favor_retornar("varal_chuva", "preparar")
        $ favor_concluir("varal_chuva", "montagem_confirmada")
    elif etapa == "retorno":
        show favor_dora alternativo_neutral at favor_corpo_varal_esquerda
        show favor_iara alternativo_neutral at favor_corpo_varal_direita
        favor_dora "Que bom que voltou. Vamos conferir o que ficou combinado."
        call convivencia_trocar_contato("favor_dora")
        favor_iara "Trouxe as cópias separadas dos originais."
        call convivencia_trocar_contato("favor_iara")
        show favor_dora alternativo_explicando at favor_corpo_varal_esquerda
        show favor_iara alternativo_explicando at favor_corpo_varal_direita
        if favor_historia_valor("varal_chuva", "composicao") == "rodizio":
            favor_dora "Troquei no horário combinado. As três ficaram juntas."
            $ favor_escolher("varal_chuva", "etapa_posterior", "troca_realizada")
            "{i}Na linha do abrigo, as três fotos mostram a mesma janela de Iara: a cortina de manhã, a sombra à tarde e, à noite, o reflexo dela no vidro fechado.{/i}"
            favor_iara "Minha mãe achou meu reflexo antes de mim. Pediu uma cópia e perguntou por que nunca abro a janela."
        elif favor_historia_valor("varal_chuva", "composicao") == "historia":
            favor_dora "A identificação ficou com a foto. Quem chega depois também precisa saber de quem é."
            "{i}Só a fotografia da tarde ficou na linha: a mesma janela de Iara, com a sombra. As outras duas continuam com ela.{/i}"
            favor_iara "Deixei a história escrita. Contei seis vezes e comecei a trocar manhã por noite. Minha janela ganhou fuso horário."
        else:
            favor_dora "Ainda não liberaram o abrigo. Iara preferiu esperar a levar o conjunto para um lugar pior."
            favor_iara "Está protegido. Não quero trocar cuidado por uma data inventada."
            menu (tipo="conversa"):
                "Manter a lembrança da segunda etapa pendente":
                    $ favor_escolher("varal_chuva", "etapa_posterior", "pendente")
                    favor_dora "Fica como está: ‘data em confirmação’. Quando o abrigo liberar, eu aviso Iara primeiro."
                "Encerrar meu lembrete, sem marcar a etapa como realizada":
                    $ favor_escolher("varal_chuva", "etapa_posterior", "lembrete_encerrado")
                    favor_dora "Então eu tiro o seu lembrete. O conjunto segue protegido, e ninguém marcou a segunda etapa como feita."
        show favor_iara alternativo_reacao at favor_corpo_varal_direita
        favor_iara "Mandei fazer algumas cópias. Esta é da janela da tarde; os originais continuam comigo."
        show favor_dora alternativo_reacao at favor_corpo_varal_esquerda
        favor_dora "E pode olhar sem levar. Ela continua sendo uma oferta."
        call favor_historia_presente("varal_chuva", "varal_impressao", _("Iara oferece uma impressão pequena, autorizada para uso pessoal. Você pode deixar com ela."))
        $ favor_retornar("varal_chuva", "retorno")
    elif etapa == "continuidade":
        show favor_iara alternativo_neutral at favor_corpo_varal_direita
        if favor_historia_valor("varal_chuva", "presente_varal_impressao"):
            favor_iara "Achou um canto para a janela da tarde? Na minha parede faz companhia para a janela de verdade."
            call convivencia_trocar_contato("favor_iara")
            menu (tipo="conversa"):
                "Guardar a impressão para minha parede":
                    $ favor_escolher("varal_chuva", "destino_impressao", "quarto")
                    favor_iara "Na parede, então. Se a luz da tarde bater nela, a janela repete a janela."
                "Continuar protegendo na mochila":
                    $ favor_escolher("varal_chuva", "destino_impressao", "mochila")
                    favor_iara "Na mochila, longe de chuva e de cotovelo. Também serve."
        else:
            favor_iara "A cópia que te mostrei ficou comigo. Trouxe junto das outras para a próxima conversa."
        $ favor_retornar("varal_chuva", "continuidade")
    hide varal_exposicao
    return True
