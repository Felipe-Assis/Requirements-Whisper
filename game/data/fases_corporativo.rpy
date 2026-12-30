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
