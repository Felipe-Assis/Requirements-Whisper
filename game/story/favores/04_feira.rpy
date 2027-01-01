label favor_historia_feira(etapa="preparar"):
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    call favor_historia_feira_cena(etapa) from _favor_historia_feira_cena
    $ fh_cena_ok = _return
    $ cam25_corta()
    $ favor_cena_restaurar(fh_cena_antes)
    return fh_cena_ok

label favor_historia_feira_cena(etapa="preparar"):
    $ set_available("all")
    $ cenario_servico_mostrar()
    if etapa == "preparar":
        # Plano aberto: a feira inteira, com Nair ao lado da mesa dela.
        show favor_nair neutral at planos_pessoa(1240, 731, 0.29)
        with dissolve
        $ objeto_foco("flores", 0.66, 0.44, 1.14, t=3.6)
        "{i}É dia de feira de trocas na Praça das Palmeiras. Numa das mesas, uma etiqueta ficou torta. [NOME_FAVOR_NAIR], a dona das peças, endireita, olha e resolve deixar.{/i}"
        $ renpy.hide("objeto_perto", layer="frente")
        # À mesa: Nair atrás da toalha, com as peças entre ela e você.
        # O corte cai no rádio e a câmera sobe até ela enquanto Nair fala dele.
        $ g2_corte("feira_mesa", foco=(0.52, 0.50, 1.13))
        show favor_nair neutral at favor_corpo_feira
        with corte_de_plano
        $ cam25_foco(0.66, 0.40, 1.05, t=3.2)
        favor_nair "Pode olhar! Só tem um detalhe com o rádio: ele funciona, mas nem sempre pega a estação que a gente quer."
        call convivencia_trocar_contato("favor_nair")
        show favor_nair explicando at favor_corpo_feira
        $ cam25_foco(0.78, 0.34, 1.09, t=1.8)
        favor_nair "Você tem uma hora pra passear por aqui? Não precisa levar nada, não. Só de olhar eu já gosto."
        call favor_historia_convite("feira")
        if not _return:
            show favor_nair reacao at favor_corpo_feira
            favor_nair "Tudo bem. Eu fico aqui com o rádio, que ele escolhe a estação por mim."
            return False
        call screen favor_folha(_("Mesa de trocas"), [(_("Caixa de costura"), _("Tampa riscada, divisória solta. Troca somente por item próprio aceito por Nair.")), (_("Luminária"), _("Empréstimo até a mesa de retirada da semana 8. Volta mesmo se couber no quarto.")), (_("Caderno de receitas"), _("Não sai da mesa. Pode copiar a receita, com a lacuna no tempo do forno marcada.")), (_("Rádio, bolsa e câmera"), _("Rádio remendado, sem garantia; bolsa para troca combinada; câmera com obturador emperrado, somente exposição."))], origem=_("Olhar não troca nem empresta objetos"), imagem=favor_historia_asset("feira_caixa_costura"))
        $ g2_cg("favor_feira_noite" if time_period() == "noite" else "favor_feira")
        favor_nair "Gostou de alguma coisa ou tá só de olho, meu bem? Senta aí. Tem uma cadeira que ninguém quis carregar."
        $ cg_retirar()
        show favor_nair reacao at favor_corpo_feira
        with dissolve
        $ cam25_foco(0.60, 0.44, 1.03, t=2.6)
        $ renpy.dynamic("fh_feira_feita", "fh_trocas", "fh_oferecido", "fh_recebido", "fh_nome_oferecido", "fh_nome_recebido")
        $ fh_feira_feita = False
        while not fh_feira_feita:
            menu (tipo="conversa"):
                "Testar a luminária e combinar devolução":
                    $ cam25_foco(0.62, 0.50, 1.18, t=2.0)
                    favor_nair "Leva até a semana que vem. E mesmo que ela caiba no seu canto, ela volta, hein? Aí a gente combina outra coisa."
                    $ fh_feira_feita = favor_emprestar("feira", "feira_luminaria", NOME_FAVOR_NAIR, 8)
                    if fh_feira_feita:
                        $ favor_escolher("feira", "escolha", "luminaria")
                        "{i}Vocês anotam dona e prazo. A luminária vai como empréstimo.{/i}"
                    else:
                        favor_nair "Se não dá pra combinar a devolução, a gente experimenta só aqui na mesa."
                "Propor uma troca por caixa ou porta-retrato":
                    $ fh_trocas = favor_trocas_disponiveis()
                    if not fh_trocas:
                        favor_nair "Não trouxe nada pra trocar? Chega mais, vamos olhar o que tem na mesa."
                    else:
                        call screen favor_folha(_("Sua parte da troca"), [(_("Só objetos próprios"), _("Material de estágio, empréstimos e objetos com destino reservado ficam de fora."))], [(i, n, _("Oferecer este objeto a Nair. Nada sai da mochila antes da confirmação final.")) for i, n in fh_trocas], origem=_("Troca local · pode cancelar"))
                        $ fh_oferecido = _return
                        if fh_oferecido is not False:
                            menu (tipo="conversa"):
                                "Comparar com a caixa de costura":
                                    $ fh_recebido = "feira_caixa_costura"
                                    $ cam25_foco(0.95, 0.58, 1.16, t=2.0)
                                    favor_nair "A troca eu aceito! Agora, a divisória solta fica por sua conta."
                                "Comparar com o porta-retrato restaurado":
                                    $ fh_recebido = "feira_porta_retrato"
                                    $ cam25_foco(0.74, 0.50, 1.20, t=2.0)
                                    favor_nair "Desse aí eu troquei o apoio. Agora ele fica em pé sem encostar em nada."
                            menu (tipo="conversa"):
                                "Confirmar a troca combinada":
                                    $ fh_feira_feita = favor_trocar("feira", fh_oferecido, fh_recebido)
                                    if fh_feira_feita:
                                        $ favor_escolher("feira", "escolha", fh_recebido)
                                        # Guarda o que saiu: o retorno diz o que ficou na mesa, sem inventar outro destino.
                                        $ favor_escolher("feira", "oferecido", fh_oferecido)
                                        $ fh_nome_oferecido = __(FAVORES_HISTORIAS_ITENS[fh_oferecido]["nome"])
                                        $ fh_nome_recebido = __(FAVORES_HISTORIAS_ITENS[fh_recebido]["nome"])
                                        "{i}Troca feita. Com [NOME_FAVOR_NAIR]: [fh_nome_oferecido]. Com você: [fh_nome_recebido].{/i}"
                                "Ficar com meu objeto e escolher outra lembrança":
                                    pass
                "Desenhar a curva da luminária":
                    $ favor_escolher("feira", "escolha", "desenho")
                    $ favor_entregar("feira", "feira_desenho")
                    $ fh_feira_feita = True
                    $ cam25_foco(0.62, 0.48, 1.22, t=2.6)
                    favor_nair "Essa nem precisa de sacola! Já a luminária fica aqui comigo."
                "Copiar a receita, anotando a lacuna":
                    $ favor_escolher("feira", "escolha", "receita")
                    $ favor_entregar("feira", "feira_receita")
                    $ fh_feira_feita = True
                    $ cam25_foco(0.62, 0.64, 1.22, t=1.8)
                    favor_nair "A mancha tá bem em cima do tempo de forno. Bota aí ‘conferir’, que se eu chutar os minutos você ainda vai queimar o bolo!"
        # Recua até a mesa inteira.
        $ cam25_foco(0.50, 0.46, 1.01, t=3.0)
        "{i}Você termina a visita com a escolha que fez. As outras coisas continuam na mesa.{/i}"
        $ favor_retornar("feira", "preparar")
        $ favor_concluir("feira", "visita_e_escolha_final")
    elif etapa == "retorno":
        $ renpy.dynamic("fh_nome_oferecido")
        # Nair passa para o lado de quem chega; a câmera vem da mesa até ela.
        $ g2_corte("feira_mesa")
        show favor_nair alternativo_neutral at planos_pessoa(1650, 1392, 0.84) zorder 42
        with corte_de_plano
        $ cam25_foco(0.74, 0.32, 1.07, t=2.6)
        favor_nair "Olha quem chegou! Hoje eu deixei um espaço na mesa pra conferir as devoluções."
        call convivencia_trocar_contato("favor_nair")
        show favor_nair alternativo_explicando at planos_pessoa(1650, 1392, 0.84) zorder 42
        if favor_historia_valor("feira", "escolha") == "luminaria":
            $ cam25_foco(0.76, 0.28, 1.10, t=1.6)
            favor_nair "E a luminária, coube?"
            "{i}Você conta que iluminou um canto menor do que imaginava.{/i}"
            favor_nair "Às vezes o canto é que era grande demais. Vamos acertar a devolução?"
            menu (tipo="conversa"):
                "Entregar a luminária a Nair":
                    $ favor_devolver("feira", "feira_luminaria")
                    $ favor_escolher("feira", "luminaria_devolvida", True)
                    $ cam25_foco(0.60, 0.42, 1.12, t=2.0)
                    "{i}Ela confere a luminária e a põe de volta na mesa. O canto do quarto fica sem o objeto emprestado.{/i}"
                    "{i}Ela risca a linha da luminária onde vocês tinham anotado dona e prazo.{/i}"
                "Explicar que ainda preciso combinar a entrega":
                    $ favor_escolher("feira", "luminaria_devolvida", False)
                    favor_nair "Ela continua emprestada, meu bem. Troca a gente não fez, ela ainda é minha!"
                    "{i}A linha da luminária continua aberta no papel, com o prazo combinado ao lado. A luminária segue sendo dela.{/i}"
        elif favor_historia_valor("feira", "escolha") == "feira_porta_retrato":
            favor_nair "E o porta-retrato? O apoio ficou firme?"
            menu (tipo="conversa"):
                "Ficou. Já tem foto":
                    favor_nair "Ah, então ele já tá trabalhando!"
                "Ficou, mas ainda está vazio":
                    favor_nair "Sem pressa. Vazio ele também para em pé."
        elif favor_historia_valor("feira", "escolha") == "feira_caixa_costura":
            if favor_historia_valor("feira", "oferecido") in FAVORES_HISTORIAS_ITENS:
                favor_nair "E a divisória e os botões, fizeram as pazes?"
            else:
                # Save anterior à troca registrada: mantém a fala original.
                favor_nair "O que você trouxe foi pra uma pessoa que tava precisando. E a divisória e os botões, fizeram as pazes?"
            menu (tipo="conversa"):
                "Fizeram, cada um no seu canto":
                    favor_nair "Que bom! Aqui eles viviam brigando."
                "Os botões ainda escapam":
                    favor_nair "Põe um paninho no fundo, era o que eu fazia."
        elif favor_historia_valor("feira", "escolha") == "desenho":
            favor_nair "Você levou a curva da luminária, né? A luminária mesma continua por aqui."
        elif favor_historia_valor("feira", "escolha") == "receita":
            if gente_visto("receita_nair"):
                favor_nair "Escrevi os quarenta minutos bem aqui, do lado da mancha. E copiei a receita inteira na outra página, por via das dúvidas!"
            else:
                favor_nair "Eu ainda tô procurando o tempo do forno debaixo daquela mancha. A sua cópia ficou mais honesta que a minha."
        else:
            favor_nair "Pode olhar à vontade. Daqui não saiu nada sem combinar."
        if favor_historia_valor("feira", "escolha") not in ("luminaria", "feira_porta_retrato", "feira_caixa_costura"):
            favor_nair "Quer olhar mais alguma coisa?"
            menu (tipo="conversa"):
                "Quero ver o que chegou de novo":
                    favor_nair "Chegou um bule sem tampa e uma tampa sem bule. E um não serve no outro, que eu já testei!"
                "Hoje só vim ver a senhora":
                    favor_nair "Senta, que essa cadeira continua sem ninguém querer carregar!"
        if (favor_historia_valor("feira", "escolha") in ("feira_porta_retrato", "feira_caixa_costura")
                and favor_historia_valor("feira", "oferecido") in FAVORES_HISTORIAS_ITENS):
            $ fh_nome_oferecido = __(FAVORES_HISTORIAS_ITENS[favor_historia_valor("feira", "oferecido")]["nome"])
            favor_nair "E o que você deixou continua aqui na mesa: [fh_nome_oferecido]."
        show favor_nair alternativo_reacao at planos_pessoa(1650, 1392, 0.84) zorder 42
        $ cam25_foco(0.50, 0.44, 1.02, t=4.0)
        favor_nair "Quando quiser olhar de novo, é só chegar, não precisa trazer nada. E o que a gente combinou continua valendo."
        $ favor_retornar("feira", "retorno")
    return True
