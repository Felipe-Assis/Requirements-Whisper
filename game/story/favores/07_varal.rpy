label favor_historia_varal_chuva(etapa="preparar"):
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    call favor_historia_varal_chuva_cena(etapa) from _favor_historia_varal_chuva_cena
    $ fh_cena_ok = _return
    $ cam25_corta()
    $ favor_cena_restaurar(fh_cena_antes)
    return fh_cena_ok

label favor_historia_varal_chuva_cena(etapa="preparar"):
    show varal_exposicao behind favor_pessoa, favor_pessoa_2, favor_dora, favor_iara
    $ set_available("all")
    if etapa == "preparar":
        # Plano aberto: Dora agachada, perto, recolhendo o que molhou; Iara mais atrás, com o envelope.
        show favor_iara envelope at planos_pessoa(1330, 1012, 0.56)
        show favor_dora agachada at planos_pessoa(600, 935, 0.37)
        $ cam25_foco(0.5, 0.42, 1.07, t=3.0)
        "{i}A chuva forte já passou. No abrigo do Aterro, Dora, que organiza a mostra de varal, retira uma etiqueta molhada. Iara, uma das autoras, mantém um envelope seco sob o braço.{/i}"
        $ cam25_foco(0.30, 0.46, 1.14, t=1.6)
        favor_dora "Veio ver a mostra? Ela ficou menor no caminho. A parte de fora não dá para usar hoje."
        call convivencia_trocar_contato("favor_dora")
        $ cam25_foco(0.70, 0.36, 1.14, t=1.8)
        favor_iara "E o meu trabalho é a parte comprida."
        call convivencia_trocar_contato("favor_iara")
        show favor_dora explicando at planos_pessoa(560, 1068, 0.62)
        show favor_iara neutral at planos_pessoa(1330, 1012, 0.56)
        $ cam25_foco(0.40, 0.36, 1.06, t=1.6)
        favor_dora "Quer ajudar por quarenta e cinco minutos? Sem carregar nada molhado. Essas peças vão para secagem comigo."
        call favor_historia_convite("varal_chuva")
        if not _return:
            show favor_iara reacao at planos_pessoa(1330, 1012, 0.56)
            favor_iara "Vai por ali, que o chão está menos encharcado. A gente decide a montagem por aqui."
            hide varal_exposicao
            return False
        $ g2_cg("favor_varal_chuva_noite" if time_period() == "noite" else "favor_varal_chuva")
        favor_iara "São três fotos da minha janela. Tirando duas, parece que só fotografei janela. Com as três, parece que passei o dia fazendo isso."
        "{i}Ela ri primeiro e alisa o envelope.{/i}"
        favor_iara "Mas dá para ver o dia mudando. É essa parte que quero mostrar."
        $ cg_retirar()
        # Junto da corda: a conversa passa a ser sobre o que cabe nela.
        $ g2_corte("varal_corda")
        show varal_exposicao corda behind favor_dora, favor_iara
        show favor_dora reacao at planos_pessoa(1580, 1118, 0.72)
        show favor_iara neutral at planos_pessoa(1240, 1025, 0.60)
        with g2_entra
        $ cam25_foco(0.80, 0.34, 1.08, t=2.0)
        favor_dora "As molhadas vão para secagem. Não vou pendurar só para parecer que coube tudo."
        # Ensaio opcional na corda: aberto por um botão durante estas falas, sem pausar o roteiro
        # nem gravar nada no favor. A decisão continua na folha "O que aparece hoje".
        show screen varal_ensaio_convite
        show favor_iara explicando at planos_pessoa(1240, 1025, 0.60)
        show favor_dora neutral at planos_pessoa(1580, 1118, 0.72)
        $ cam25_foco(0.52, 0.36, 1.07, t=2.4)
        "{i}Iara abre o envelope sobre o banco. Na corda, três pregadores continuam livres.{/i}"
        favor_iara "Quero comparar as três. Uma sozinha conta outra coisa."
        show favor_iara reacao at planos_pessoa(1240, 1025, 0.60)
        $ cam25_foco(0.62, 0.30, 1.16, t=2.2)
        favor_iara "Se não couber hoje, prefiro combinar o que acontece depois."
        hide screen varal_ensaio_convite
        hide screen varal_ensaio
        call screen favor_folha(_("O que cabe no abrigo"), [(_("Passagem central"), _("Manter livre. Uma pessoa com carrinho precisa atravessar.")), (_("Linha disponível"), _("Três impressões leves. Molduras pesadas ficam fora do varal.")), (_("Materiais e autoria"), _("Aquarelas úmidas ficam com as autoras. Etiquetas são refeitas consultando o registro e quem fez a obra.")), (_("Três janelas"), _("Manhã, tarde e noite; a comparação pertence ao conjunto de Iara."))], origem=_("Montagem coberta · chuva desta cena"), imagem=favor_historia_asset("varal_impressoes", "artefatos"))
        call screen favor_folha(_("O que aparece hoje"), [(_("Nenhuma composição mostra tudo"), _("Guardar uma obra exige combinar o que acontece com ela depois."))], [("rodizio", _("Rodízio anunciado, com as três janelas juntas depois"), _("Primeiro grupo agora. Dora assume a troca; o segundo inclui as três janelas quando a mãe de Iara chegar.")), ("historia", _("Foto da tarde e história contada por Iara"), _("Iara escolhe uma foto. Você acompanha o começo da conversa até seu horário; ela pode parar.")), ("segunda_etapa", _("Guardar o conjunto para uma etapa a confirmar"), _("Obras menores hoje. As três janelas ficam protegidas, com data explicitamente pendente."))], origem=_("Decisão conversada com Dora e Iara"))
        if _return is False:
            favor_dora "Pode ir, e obrigada pela ajuda. A gente ainda não decidiu como vai ficar, e tudo bem."
            $ favor_escolher("varal_chuva", "ajuda_parcial", True)
            hide varal_exposicao
            return False
        $ favor_escolher("varal_chuva", "composicao", _return)
        if _return == "rodizio":
            favor_iara "Minha mãe só chega depois. Para mim, o segundo funciona. Quero as três juntas."
            $ cam25_foco(0.80, 0.32, 1.12, t=2.0)
            favor_dora "Já falei com as outras autoras. Quando sua mãe chegar, eu ponho as três juntas e aviso lá na entrada."
        elif _return == "historia":
            $ cam25_foco(0.62, 0.30, 1.14, t=2.0)
            favor_iara "De manhã eu fotografei a cortina, e de tarde, a sombra. Aí de noite, com o vidro fechado, apareceu o meu reflexo!"
            "Visitante" "Então são três coisas mudando na mesma janela."
            "{i}Uma visitante fica para perguntar; a outra segue. Iara olha as imagens de novo.{/i}"
        else:
            $ cam25_foco(0.62, 0.30, 1.14, t=2.0)
            favor_iara "Prefiro mostrar juntas, mesmo que não seja hoje."
            favor_dora "Vou pedir o abrigo. O aviso fica ‘data em confirmação’, sem número inventado."
            $ favor_escolher("varal_chuva", "etapa_posterior", "pendente")
        if favor_historia_valor("varal_chuva", "composicao") == "historia":
            $ cam25_foco(0.30, 0.40, 1.16, t=2.2)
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
        # Desta vez Iara está perto e Dora confere a montagem lá atrás.
        $ g2_corte("varal_corda")
        show varal_exposicao corda behind favor_dora, favor_iara
        show favor_dora alternativo_neutral at planos_pessoa(1145, 1048, 0.62)
        show favor_iara alternativo_neutral at planos_pessoa(1520, 1165, 0.72)
        with g2_entra
        favor_dora "Que bom que voltou, [player_name]. Vamos conferir o que ficou combinado."
        call convivencia_trocar_contato("favor_dora")
        $ cam25_foco(0.76, 0.30, 1.08, t=1.8)
        favor_iara "Trouxe as cópias separadas dos originais."
        call convivencia_trocar_contato("favor_iara")
        show favor_dora alternativo_explicando at planos_pessoa(1145, 1048, 0.62)
        show favor_iara alternativo_explicando at planos_pessoa(1520, 1165, 0.72)
        if favor_historia_valor("varal_chuva", "composicao") == "rodizio":
            favor_dora "Fiz a troca quando a mãe da Iara chegou. As três ficaram juntas."
            $ favor_escolher("varal_chuva", "etapa_posterior", "troca_realizada")
            $ cam25_foco(0.40, 0.40, 1.10, t=2.4)
            "{i}Na linha do abrigo, as três fotos mostram a mesma janela de Iara: a cortina de manhã, a sombra à tarde e, à noite, o reflexo dela no vidro fechado.{/i}"
            $ cam25_foco(0.62, 0.34, 1.05, t=2.0)
            favor_iara "Minha mãe achou meu reflexo antes de mim. Pediu uma cópia e perguntou por que nunca abro a janela."
            favor_iara "Você tinha visto meu reflexo na foto da noite, [player_name]?"
            menu (tipo="conversa"):
                "Só agora":
                    favor_iara "Então minha mãe ganhou de nós três."
                "Vi, e não quis falar":
                    favor_iara "Podia ter falado. Eu ia rir."
        elif favor_historia_valor("varal_chuva", "composicao") == "historia":
            favor_dora "A identificação ficou com a foto. Quem chega depois também precisa saber de quem é."
            $ cam25_foco(0.40, 0.40, 1.10, t=2.4)
            "{i}Só a fotografia da tarde ficou na linha: a mesma janela de Iara, com a sombra. As outras duas continuam com ela.{/i}"
            $ cam25_foco(0.62, 0.34, 1.05, t=2.0)
            favor_iara "Deixei a história escrita. Contei seis vezes e comecei a trocar manhã por noite. Minha janela ganhou fuso horário."
            favor_iara "Você contaria também, ou deixaria só a foto?"
            menu (tipo="conversa"):
                "Contaria":
                    favor_iara "Então confere os horários. Eu troco."
                "Só a foto":
                    favor_iara "Também pensei. Aí perguntaram seis vezes."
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
        show favor_iara alternativo_reacao at planos_pessoa(1520, 1165, 0.72)
        $ cam25_foco(0.78, 0.30, 1.10, t=2.0)
        favor_iara "Mandei fazer algumas cópias. Esta é da janela da tarde; os originais continuam comigo."
        show favor_dora alternativo_reacao at planos_pessoa(1145, 1048, 0.62)
        favor_dora "Leva só se quiser."
        # Recua: com o menu aberto, os dois rostos ficam acima das opções.
        $ cam25_foco(0.60, 0.54, 1.03, t=2.0)
        call favor_historia_presente("varal_chuva", "varal_impressao", _("Iara oferece uma impressão pequena, autorizada para uso pessoal. Você pode deixar com ela."))
        $ favor_retornar("varal_chuva", "retorno")
    elif etapa == "continuidade":
        # Só Iara, perto, com o abrigo aberto atrás dela.
        show favor_iara alternativo_neutral at planos_pessoa(1540, 1330, 0.84)
        $ cam25_foco(0.68, 0.34, 1.05, t=2.6)
        if favor_historia_valor("varal_chuva", "presente_varal_impressao"):
            favor_iara "Achou um canto para a janela da tarde? Na minha parede faz companhia para a janela de verdade."
            call convivencia_trocar_contato("favor_iara")
            menu (tipo="conversa"):
                "Guardar a impressão para minha parede":
                    $ favor_escolher("varal_chuva", "destino_impressao", "quarto")
                    $ cam25_foco(0.40, 0.42, 1.12, t=3.0)
                    favor_iara "Na parede, então. Se a luz da tarde bater nela, a janela repete a janela."
                "Continuar protegendo na mochila":
                    $ favor_escolher("varal_chuva", "destino_impressao", "mochila")
                    $ cam25_foco(0.80, 0.28, 1.14, t=2.0)
                    favor_iara "Na mochila, longe de chuva e de cotovelo. Também serve."
        else:
            $ cam25_foco(0.78, 0.28, 1.12, t=2.4)
            favor_iara "A cópia que te mostrei ficou comigo. Trouxe junto das outras. Quer ver de novo, agora sem chuva?"
            menu (tipo="conversa"):
                "Quero":
                    "{i}Ela segura a cópia contra a luz para você ver a sombra.{/i}"
                "Hoje só vim dar um oi":
                    favor_iara "Também serve. Senta aqui."
        $ favor_retornar("varal_chuva", "continuidade")
    hide varal_exposicao
    return True
