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
        $ cam25_foco(0.66, 0.44, 1.14, t=3.6)
        "{i}É dia de feira de trocas na Praça das Palmeiras. Numa das mesas, uma etiqueta ficou torta. [NOME_FAVOR_NAIR], a dona das peças, endireita, olha e resolve deixar.{/i}"
        # À mesa: Nair atrás da toalha, com as peças entre ela e você.
        # O corte cai no rádio e a câmera sobe até ela enquanto Nair fala dele.
        $ g2_corte("feira_mesa", foco=(0.52, 0.50, 1.13))
        show favor_nair neutral at favor_corpo_feira
        with g2_entra
        $ cam25_foco(0.66, 0.40, 1.05, t=3.2)
        favor_nair "Pode olhar. Só tem um detalhe com o rádio. Ele funciona, mas nem sempre pega a estação que a gente quer."
        call convivencia_trocar_contato("favor_nair")
        show favor_nair explicando at favor_corpo_feira
        $ cam25_foco(0.78, 0.34, 1.09, t=1.8)
        favor_nair "Tem uma hora para passear? Não precisa levar nada para a visita valer."
        call favor_historia_convite("feira")
        if not _return:
            show favor_nair reacao at favor_corpo_feira
            favor_nair "Tudo bem. O rádio continua tentando escolher uma estação por nós."
            return False
        call screen favor_folha(_("Mesa de trocas"), [(_("Caixa de costura"), _("Tampa riscada, divisória solta. Troca somente por item próprio aceito por Nair.")), (_("Luminária"), _("Empréstimo até a mesa de retirada da semana 8. Volta mesmo se couber no quarto.")), (_("Caderno de receitas"), _("Não sai da mesa. Pode copiar a receita, com a lacuna no tempo do forno marcada.")), (_("Rádio, bolsa e câmera"), _("Rádio remendado, sem garantia; bolsa para troca combinada; câmera com obturador emperrado, somente exposição."))], origem=_("Olhar não troca nem empresta objetos"), imagem=favor_historia_asset("feira_caixa_costura"))
        $ g2_cg("favor_feira_noite" if time_period() == "noite" else "favor_feira")
        favor_nair "Gostou de alguma coisa ou está só descobrindo? Pode descobrir sentado. Tem uma cadeira que ninguém quis carregar."
        $ cg_retirar()
        show favor_nair reacao at favor_corpo_feira
        with g2_entra
        $ cam25_foco(0.60, 0.44, 1.03, t=2.6)
        $ renpy.dynamic("fh_feira_feita", "fh_trocas", "fh_oferecido", "fh_recebido", "fh_nome_oferecido", "fh_nome_recebido")
        $ fh_feira_feita = False
        while not fh_feira_feita:
            menu (tipo="conversa"):
                "Testar a luminária e combinar devolução":
                    $ cam25_foco(0.62, 0.50, 1.18, t=2.0)
                    favor_nair "Até a semana que vem. Se couber no seu canto, também volta. Aí a gente combina outra coisa."
                    $ fh_feira_feita = favor_emprestar("feira", "feira_luminaria", NOME_FAVOR_NAIR, 8)
                    if fh_feira_feita:
                        $ favor_escolher("feira", "escolha", "luminaria")
                        "{i}Vocês anotam dona e prazo. A luminária vai como empréstimo.{/i}"
                    else:
                        favor_nair "Sem uma devolução possível, vamos experimentar só aqui na mesa."
                "Propor uma troca por caixa ou porta-retrato":
                    $ fh_trocas = favor_trocas_disponiveis()
                    if not fh_trocas:
                        favor_nair "Veio de mãos vazias? Ótimo tamanho de bagagem. Escolha outra lembrança."
                    else:
                        call screen favor_folha(_("Sua parte da troca"), [(_("Só objetos próprios"), _("Material de estágio, empréstimos e objetos com destino reservado ficam de fora."))], [(i, n, _("Oferecer este objeto a Nair. Nada sai da mochila antes da confirmação final.")) for i, n in fh_trocas], origem=_("Troca local · pode cancelar"))
                        $ fh_oferecido = _return
                        if fh_oferecido is not False:
                            menu (tipo="conversa"):
                                "Comparar com a caixa de costura":
                                    $ fh_recebido = "feira_caixa_costura"
                                    $ cam25_foco(0.95, 0.58, 1.16, t=2.0)
                                    favor_nair "A troca eu aceito. A divisória continua por sua conta."
                                "Comparar com o porta-retrato restaurado":
                                    $ fh_recebido = "feira_porta_retrato"
                                    $ cam25_foco(0.74, 0.50, 1.20, t=2.0)
                                    favor_nair "Troquei o apoio. Agora fica em pé sem encostar em outra coisa."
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
                    favor_nair "Essa não precisa de sacola. A luminária continua aqui."
                "Copiar a receita, anotando a lacuna":
                    $ favor_escolher("feira", "escolha", "receita")
                    $ favor_entregar("feira", "feira_receita")
                    $ fh_feira_feita = True
                    $ cam25_foco(0.62, 0.64, 1.22, t=1.8)
                    favor_nair "O tempo sumiu debaixo da mancha. Escreve ‘conferir’, não inventa um forno obediente."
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
        with g2_entra
        $ cam25_foco(0.74, 0.32, 1.07, t=2.6)
        favor_nair "Chegou, [player_name]. Hoje deixei espaço na mesa para conferir as devoluções."
        call convivencia_trocar_contato("favor_nair")
        show favor_nair alternativo_explicando at planos_pessoa(1650, 1392, 0.84) zorder 42
        if favor_historia_valor("feira", "escolha") == "luminaria":
            $ cam25_foco(0.76, 0.28, 1.10, t=1.6)
            favor_nair "Coube?"
            "{i}Você conta que iluminou um canto menor do que imaginava.{/i}"
            favor_nair "Às vezes o canto é que estava grande demais. Vamos acertar a devolução?"
            menu (tipo="conversa"):
                "Entregar a luminária a Nair":
                    $ favor_devolver("feira", "feira_luminaria")
                    $ favor_escolher("feira", "luminaria_devolvida", True)
                    $ cam25_foco(0.60, 0.42, 1.12, t=2.0)
                    "{i}Ela confere a luminária e a põe de volta na mesa. O canto do quarto fica sem o objeto emprestado.{/i}"
                    "{i}Ela risca a linha da luminária onde vocês tinham anotado dona e prazo.{/i}"
                "Explicar que ainda preciso combinar a entrega":
                    $ favor_escolher("feira", "luminaria_devolvida", False)
                    favor_nair "Então continua emprestada. Não vou transformar o prazo numa troca que não fizemos."
                    "{i}A linha da luminária continua aberta no papel, com o prazo combinado ao lado. A luminária segue sendo dela.{/i}"
        elif favor_historia_valor("feira", "escolha") == "feira_porta_retrato":
            favor_nair "O apoio ficou firme?"
            menu (tipo="conversa"):
                "Ficou. Já tem foto":
                    favor_nair "Então ele já está trabalhando."
                "Ficou, mas ainda está vazio":
                    favor_nair "Sem pressa. Vazio ele também para em pé."
        elif favor_historia_valor("feira", "escolha") == "feira_caixa_costura":
            if favor_historia_valor("feira", "oferecido") in FAVORES_HISTORIAS_ITENS:
                favor_nair "A divisória e os botões fizeram as pazes?"
            else:
                # Save anterior à troca registrada: mantém a fala original.
                favor_nair "O que você trouxe seguiu para alguém que precisava. E a divisória e os botões, fizeram as pazes?"
            menu (tipo="conversa"):
                "Fizeram, cada um no seu canto":
                    favor_nair "Que bom. Aqui viviam brigando."
                "Os botões ainda escapam":
                    favor_nair "Põe um pano no fundo. Era o que eu fazia."
        elif favor_historia_valor("feira", "escolha") == "desenho":
            favor_nair "Ficou com a curva da luminária, né? Ela mesma continua por aqui."
        elif favor_historia_valor("feira", "escolha") == "receita":
            favor_nair "Ainda estou procurando o tempo do forno debaixo daquela mancha. Sua cópia ficou mais honesta que a minha."
        else:
            favor_nair "Pode olhar à vontade. Nada saiu da mesa sem combinar."
        if favor_historia_valor("feira", "escolha") not in ("luminaria", "feira_porta_retrato", "feira_caixa_costura"):
            favor_nair "Quer olhar mais alguma coisa, [player_name]?"
            menu (tipo="conversa"):
                "Quero ver o que chegou de novo":
                    favor_nair "Chegou um bule sem tampa e uma tampa sem bule. Não são um do outro, já testei."
                "Hoje só vim ver a senhora":
                    favor_nair "Então senta. Essa cadeira continua sem ninguém querer carregar."
        if (favor_historia_valor("feira", "escolha") in ("feira_porta_retrato", "feira_caixa_costura")
                and favor_historia_valor("feira", "oferecido") in FAVORES_HISTORIAS_ITENS):
            $ fh_nome_oferecido = __(FAVORES_HISTORIAS_ITENS[favor_historia_valor("feira", "oferecido")]["nome"])
            favor_nair "Aqui na mesa continua o que você deixou: [fh_nome_oferecido]."
        show favor_nair alternativo_reacao at planos_pessoa(1650, 1392, 0.84) zorder 42
        $ cam25_foco(0.50, 0.44, 1.02, t=4.0)
        favor_nair "Quando quiser olhar de novo, pode chegar sem trazer nada. O que ficou combinado continua valendo."
        $ favor_retornar("feira", "retorno")
    return True
