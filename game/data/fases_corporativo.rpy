init python:
    def _co_fase(desde, semana):
        reaberto = co_consulta_wellington()
        vpn = dict(id="48213", titulo=reaberto["titulo"], solicitante=NOME_CO_SOLICITANTE,
                   estado=_("Resolvido"), solucao="", atendente="", leitura="")
        senha = dict(id="48215", titulo=_("Redefinição de senha"), horas=72,
                     estado=_("Em atendimento"), motivo=CO_FAROL_RN07, autor=_("sistema"))
        fase = dict(vpn=vpn, senha=senha, acoes=("consultar",),
                    autor=NOME_CO_DEV, piloto=False)
        if desde == 1:
            fase.update(selo=_("Protótipo"), mudanca=_("A consulta já lê o chamado do SGC."),
                        pendencia=_("O chamado está resolvido, mas a solução ficou em branco."))
        elif desde == 3:
            # Só o protótipo traz dados de exemplo. O registro real segue em branco.
            fase["sgc"] = dict(vpn)
            vpn.update(atendente=NOME_CO_DEV, solucao=reaberto["historico"][0]["solucao_anterior"],
                       leitura="09:40")
            fase.update(selo=_("Protótipo com dados de exemplo"),
                        mudanca=_("A consulta mostra a solução, quem atendeu e a hora da leitura."),
                        pendencia=_("Ainda não dá para reabrir pelo celular."))
        elif desde == 6:
            vpn.update(estado=_("Em atendimento"))
            fase.update(selo=_("Cópia de teste"), acoes=("consultar", "resolver"),
                        patch="atomico", escolha=co_farol_patch,
                        mudanca=_("O servidor recusa uma solução só com espaços."),
                        pendencia=_("Uma descrição como “ok” ainda passa."))
        else:
            piloto = co_negociacao_opcao == "investigar_agora"
            vpn.update(atendente=NOME_CO_DEV, solucao=reaberto["historico"][0]["solucao_anterior"],
                       leitura=_("há 1 minuto"))
            fase.update(selo=_("Piloto") if piloto else _("Publicado"), piloto=piloto,
                        autor=NOME_CO_SOLICITANTE,
                        acoes=("consultar", "resolver", "reabrir"),
                        mudanca=_("Reabrir guarda o motivo e a solução anterior."),
                        pendencia=_("A liberação geral ficou para a próxima janela.") if piloto else
                                  _("A central ainda precisa resolver a falha da VPN."))
        fase.setdefault("sgc", dict(vpn))
        return fase


# "Onde eu parei": uma frase do que aconteceu, uma do que ficou no meio e uma do que vem agora, no
# começo de cada semana. Só fatos que toda partida já viu. "aconteceu" continua "Você acabou de".
init python:
    RETOMADA_CORPORATIVO = {
        1: {"titulo": _("Semana 1, segunda, 8h50"),
            "aconteceu": _("aceitar a vaga de estágio no Grupo Vértice."),
            "meio": _("Você ainda não conhece a equipe nem o sistema."),
            "agora": _("Chegar à torre e pegar o crachá.")},
        2: {"titulo": _("Semana 2, segunda, 9h"),
            "aconteceu": _("terminar a semana 1. O [NOME_CO_LEGADO] apresentou a Tia Neide, o servidor velho."),
            "meio": _("O chamado 48213 está como Resolvido, e ninguém escreveu o que foi feito."),
            "agora": _("Ler chamados de verdade e preparar a entrevista.")},
        3: {"titulo": _("Semana 3, segunda, 9h"),
            "aconteceu": _("terminar a semana 2. O [NOME_CO_DEV] emoldurou o aviso “NAO MEXER”, de 2010."),
            "meio": _("Sua pergunta no caderno: os chamados dizem uma coisa e quem atende diz outra. Quem está certo?"),
            "agora": _("Transformar o que vocês ouviram em histórias e critérios.")},
        4: {"titulo": _("Semana 4, terça, 9h"),
            "aconteceu": _("terminar a semana 3. A equipe leu os requisitos um por um, procurando defeito."),
            "meio": _("O [NOME_CO_DEV] passou o fim de semana desenhando um sistema novo."),
            "agora": _("Decidir como o Compasso vai conversar com o SGC.")},
        5: {"titulo": _("Semana 5, segunda, 9h"),
            "aconteceu": _("terminar a semana 4. Teve bolo no décimo segundo andar."),
            "meio": _("O [NOME_CO_LEGADO] se aposenta em março, e metade das rotinas da noite não está em documento nenhum."),
            "agora": _("Escolher o que cabe no prazo e escrever a RFC.")},
        6: {"titulo": _("Semana 6, segunda, 9h"),
            "aconteceu": _("terminar a semana 5. A carga foi ensaiada numa cópia, e a RFC está escrita."),
            "meio": _("Quem decide é o CAB, na quinta da semana 7."),
            "agora": _("Escrever os testes e só depois mudar o código.")},
        7: {"titulo": _("Semana 7, segunda, 9h15"),
            "aconteceu": _("terminar a semana 6. Um chamado com três espaços na descrição já é recusado."),
            "meio": _("Falta ver o que acontece quando alguém entra com o perfil errado."),
            "agora": _("Testar tudo antes da reunião de quinta.")},
        8: {"titulo": _("Semana 8, sexta, 18h"),
            "aconteceu": _("terminar a semana 7. O CAB aprovou a mudança."),
            "meio": _("O seu nome já está na lista do vigia do prédio."),
            "agora": _("Aproveitar o fim da tarde na torre. Às 23h30, voltar para a janela da meia-noite.")},
    }
    RETOMADA_CORPORATIVO_LUGAR = _("Na torre, com a equipe do Compasso")
