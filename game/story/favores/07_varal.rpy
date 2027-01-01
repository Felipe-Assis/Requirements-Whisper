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
        with dissolve
        $ objeto_foco("pregador", 0.5, 0.42, 1.07, t=3.0)
        "{i}A chuva forte já passou. No abrigo do Aterro, Dora, que organiza a mostra de varal, retira uma etiqueta molhada. Iara, uma das autoras, mantém um envelope seco sob o braço.{/i}"
        $ renpy.hide("objeto_perto", layer="frente")
        $ cam25_foco(0.30, 0.46, 1.14, t=1.6)
        favor_dora "Veio ver a mostra? Com essa chuva ela encolheu. A parte de fora não dá pra usar hoje."
        call convivencia_trocar_contato("favor_dora")
        $ cam25_foco(0.70, 0.36, 1.14, t=1.8)
        favor_iara "E o meu trabalho é justo o mais comprido!"
        call convivencia_trocar_contato("favor_iara")
        show favor_dora explicando at planos_pessoa(560, 1068, 0.62)
        show favor_iara neutral at planos_pessoa(1330, 1012, 0.56)
        $ cam25_foco(0.40, 0.36, 1.06, t=1.6)
        favor_dora "Quer ajudar? São quarenta e cinco minutos, e você não carrega nada molhado. Essas peças eu mesma levo pra secar."
        call favor_historia_convite("varal_chuva")
        if not _return:
            show favor_iara reacao at planos_pessoa(1330, 1012, 0.56)
            favor_iara "Vai por ali, que o chão tá menos encharcado. A montagem a gente decide por aqui."
            hide varal_exposicao
            return False
        $ g2_cg("favor_varal_chuva_noite" if time_period() == "noite" else "favor_varal_chuva")
        favor_iara "São três fotos da minha janela. Se tirar duas, parece que eu só fotografei uma janela. Com as três, parece que eu passei o dia inteiro nisso!"
        "{i}Ela ri primeiro e alisa o envelope.{/i}"
        favor_iara "Mas dá pra ver o dia mudando, e é essa parte que eu quero mostrar."
        $ cg_retirar()
        # Junto da corda: a conversa passa a ser sobre o que cabe nela.
        $ g2_corte("varal_corda")
        show varal_exposicao corda behind favor_dora, favor_iara
        show favor_dora reacao at planos_pessoa(1580, 1118, 0.72)
        show favor_iara neutral at planos_pessoa(1240, 1025, 0.60)
        with corte_de_plano
        $ cam25_foco(0.80, 0.34, 1.08, t=2.0)
        favor_dora "As molhadas vão pra secagem. Eu não vou pendurar peça pingando só pra parecer que coube tudo."
        # Ensaio opcional na corda: aberto por um botão durante estas falas, sem pausar o roteiro
        # nem gravar nada no favor. A decisão continua na folha "O que aparece hoje".
        show screen varal_ensaio_convite
        show favor_iara explicando at planos_pessoa(1240, 1025, 0.60)
        show favor_dora neutral at planos_pessoa(1580, 1118, 0.72)
        $ cam25_foco(0.52, 0.36, 1.07, t=2.4)
        "{i}Iara abre o envelope sobre o banco. Na corda, três pregadores continuam livres.{/i}"
        favor_iara "Eu quero que dê pra comparar as três. Com uma só, a história é outra."
        show favor_iara reacao at planos_pessoa(1240, 1025, 0.60)
        $ cam25_foco(0.62, 0.30, 1.16, t=2.2)
        favor_iara "Se não couber hoje, eu prefiro já deixar combinado o que a gente faz depois."
        hide screen varal_ensaio_convite
        hide screen varal_ensaio
        call screen favor_folha(_("O que cabe no abrigo"), [(_("Passagem central"), _("Manter livre. Uma pessoa com carrinho precisa atravessar.")), (_("Linha disponível"), _("Três impressões leves. Molduras pesadas ficam fora do varal.")), (_("Materiais e autoria"), _("Aquarelas úmidas ficam com as autoras. Etiquetas são refeitas consultando o registro e quem fez a obra.")), (_("Três janelas"), _("Manhã, tarde e noite; a comparação pertence ao conjunto de Iara."))], origem=_("Montagem coberta · chuva desta cena"), imagem=favor_historia_asset("varal_impressoes", "artefatos"))
        call screen favor_folha(_("O que aparece hoje"), [(_("Nenhuma composição mostra tudo"), _("Guardar uma obra exige combinar o que acontece com ela depois."))], [("rodizio", _("Rodízio anunciado, com as três janelas juntas depois"), _("Primeiro grupo agora. Dora assume a troca; o segundo inclui as três janelas quando a mãe de Iara chegar.")), ("historia", _("Foto da tarde e história contada por Iara"), _("Iara escolhe uma foto. Você acompanha o começo da conversa até seu horário; ela pode parar.")), ("segunda_etapa", _("Guardar o conjunto para uma etapa a confirmar"), _("Obras menores hoje. As três janelas ficam protegidas, com data explicitamente pendente."))], origem=_("Decisão conversada com Dora e Iara"))
        if _return is False:
            favor_dora "Pode ir, e obrigada pela ajuda! Como vai ficar a gente ainda resolve."
            $ favor_escolher("varal_chuva", "ajuda_parcial", True)
            hide varal_exposicao
            return False
        $ favor_escolher("varal_chuva", "composicao", _return)
        if _return == "rodizio":
            favor_iara "Minha mãe só chega depois, pra mim o segundo grupo funciona. Eu só quero as três juntas."
            $ cam25_foco(0.80, 0.32, 1.12, t=2.0)
            favor_dora "Já falei com as outras autoras. Quando sua mãe chegar, eu ponho as três juntas e aviso lá na entrada."
        elif _return == "historia":
            $ cam25_foco(0.62, 0.30, 1.14, t=2.0)
            favor_iara "De manhã eu fotografei a cortina, e de tarde, a sombra. Aí de noite, com o vidro fechado, apareceu o meu reflexo!"
            "Visitante" "Então são três coisas mudando na mesma janela."
            "{i}Uma visitante fica para perguntar; a outra segue. Iara olha as imagens de novo.{/i}"
        else:
            $ cam25_foco(0.62, 0.30, 1.14, t=2.0)
            favor_iara "Eu prefiro mostrar as três juntas, mesmo que não seja hoje."
            favor_dora "Vou pedir o abrigo pra outro dia. No aviso fica ‘data em confirmação’, eu não vou inventar uma."
            $ favor_escolher("varal_chuva", "etapa_posterior", "pendente")
        if favor_historia_valor("varal_chuva", "composicao") == "historia":
            $ cam25_foco(0.30, 0.40, 1.16, t=2.2)
        # O fechamento mostra só o que foi confirmado; a segunda etapa continua prevista, sem data.
        if favor_historia_valor("varal_chuva", "composicao") == "rodizio":
            "{i}O primeiro grupo sobe no varal, com a passagem livre. O segundo, com as três janelas, entra quando a mãe de Iara chegar: sem hora marcada. Dora assume a troca.{/i}"
        elif favor_historia_valor("varal_chuva", "composicao") == "historia":
            $ rw_gesto("varal")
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
        with corte_de_plano
        favor_dora "Que bom que você voltou! Vamos conferir o que ficou combinado?"
        call convivencia_trocar_contato("favor_dora")
        $ cam25_foco(0.76, 0.30, 1.08, t=1.8)
        favor_iara "Eu trouxe as cópias, separadas dos originais."
        call convivencia_trocar_contato("favor_iara")
        show favor_dora alternativo_explicando at planos_pessoa(1145, 1048, 0.62)
        show favor_iara alternativo_explicando at planos_pessoa(1520, 1165, 0.72)
        if favor_historia_valor("varal_chuva", "composicao") == "rodizio":
            favor_dora "Quando a mãe da Iara chegou, eu fiz a troca. As três ficaram juntas."
            $ favor_escolher("varal_chuva", "etapa_posterior", "troca_realizada")
            $ rw_gesto("varal")
            "{i}Na linha do abrigo, as três fotos mostram a mesma janela de Iara: a cortina de manhã, a sombra à tarde e, à noite, o reflexo dela no vidro fechado.{/i}"
            $ cam25_foco(0.62, 0.34, 1.05, t=2.0)
            favor_iara "Minha mãe achou o meu reflexo antes de mim! Pediu uma cópia e ainda perguntou por que eu nunca abro a janela."
            favor_iara "E você, tinha visto o meu reflexo na foto da noite?"
            menu (tipo="conversa"):
                "Só agora":
                    favor_iara "Então minha mãe ganhou de nós três!"
                "Vi, e não quis falar":
                    favor_iara "Ah, podia ter falado! Eu ia rir."
        elif favor_historia_valor("varal_chuva", "composicao") == "historia":
            favor_dora "A etiqueta ficou junto da foto. Quem chega depois também precisa saber de quem é."
            $ cam25_foco(0.40, 0.40, 1.10, t=2.4)
            "{i}Só a fotografia da tarde ficou na linha: a mesma janela de Iara, com a sombra. As outras duas continuam com ela.{/i}"
            $ cam25_foco(0.62, 0.34, 1.05, t=2.0)
            favor_iara "Deixei a história escrita, porque eu contei seis vezes e já tava trocando manhã por noite. Minha janela ganhou até fuso horário."
            favor_iara "Você ia contar também ou deixava só a foto?"
            menu (tipo="conversa"):
                "Contaria":
                    favor_iara "Me confere os horários antes, que eu troco!"
                "Só a foto":
                    favor_iara "Eu também pensei nisso. Aí me perguntaram seis vezes."
        else:
            favor_dora "Ainda não liberaram o abrigo. A Iara preferiu esperar, em vez de levar as fotos pra um lugar pior."
            favor_iara "Elas tão bem guardadas. Eu espero uma data de verdade."
            menu (tipo="conversa"):
                "Manter a lembrança da segunda etapa pendente":
                    $ favor_escolher("varal_chuva", "etapa_posterior", "pendente")
                    favor_dora "Fica ‘data em confirmação’ mesmo. Quando liberarem o abrigo, eu aviso a Iara primeiro."
                "Encerrar meu lembrete, sem marcar a etapa como realizada":
                    $ favor_escolher("varal_chuva", "etapa_posterior", "lembrete_encerrado")
                    favor_dora "Tá, eu tiro o seu lembrete. As fotos ficam bem guardadas. E pode olhar aqui, a segunda etapa ainda tá em aberto."
        show favor_iara alternativo_reacao at planos_pessoa(1520, 1165, 0.72)
        $ cam25_foco(0.78, 0.30, 1.10, t=2.0)
        favor_iara "Mandei fazer umas cópias. Essa aqui é da janela da tarde, e os originais continuam comigo."
        show favor_dora alternativo_reacao at planos_pessoa(1145, 1048, 0.62)
        favor_dora "Leva só se quiser."
        # Recua: com o menu aberto, os dois rostos ficam acima das opções.
        $ cam25_foco(0.60, 0.54, 1.03, t=2.0)
        call favor_historia_presente("varal_chuva", "varal_impressao", _("Iara oferece uma impressão pequena, autorizada para uso pessoal. Você pode deixar com ela."))
        $ favor_retornar("varal_chuva", "retorno")
    elif etapa == "continuidade":
        # Só Iara, perto, com o abrigo aberto atrás dela.
        show favor_iara alternativo_neutral at planos_pessoa(1540, 1330, 0.84)
        with dissolve
        $ cam25_foco(0.68, 0.34, 1.05, t=2.6)
        if favor_historia_valor("varal_chuva", "presente_varal_impressao"):
            favor_iara "Achou um canto pra janela da tarde? Na minha parede ela faz companhia pra janela de verdade."
            call convivencia_trocar_contato("favor_iara")
            menu (tipo="conversa"):
                "Guardar a impressão para minha parede":
                    $ favor_escolher("varal_chuva", "destino_impressao", "quarto")
                    $ cam25_foco(0.40, 0.42, 1.12, t=3.0)
                    favor_iara "Na parede, então! Se a luz da tarde bater nela, vai ter janela em cima de janela."
                "Continuar protegendo na mochila":
                    $ favor_escolher("varal_chuva", "destino_impressao", "mochila")
                    $ cam25_foco(0.80, 0.28, 1.14, t=2.0)
                    favor_iara "Na mochila também serve, longe de chuva e de cotovelo."
        else:
            $ cam25_foco(0.78, 0.28, 1.12, t=2.4)
            favor_iara "Aquela cópia que eu te mostrei ficou comigo, eu trouxe junto com as outras. Quer ver de novo, agora sem chuva?"
            menu (tipo="conversa"):
                "Quero":
                    "{i}Ela segura a cópia contra a luz para você ver a sombra.{/i}"
                "Hoje só vim dar um oi":
                    favor_iara "Oi pra você também! Senta aqui."
        $ favor_retornar("varal_chuva", "continuidade")
    hide varal_exposicao
    return True
