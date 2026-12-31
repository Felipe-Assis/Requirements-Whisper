init python:
    def st_amostra_granago(caso="bia"):
        """Valores em centavos. O café já estava no celular na cópia de teste do Rafa."""
        if caso == "bia":
            icones = {"AL": "talher", "LI": "livro", "TR": "onibus"}
            return [dict(l, icone=icones[l["id"][:2]]) for l in st_gastos_fixture()]

        cafe = dict(id="CA-01", nome=_("Café"), valor=500, icone="cafe")
        lanche = dict(id="LA-01", nome=_("Biscoito"), valor=700, icone="lanche")
        tunel = [lanche, dict(lanche, id="LA-02")]
        return {
            "beta": [dict(id="AL-01", nome=_("Almoço"), valor=2000, icone="talher"),
                     dict(id="BA-01", nome=_("Bandejão"), valor=450, icone="talher"),
                     dict(id="ON-01", nome=_("Ônibus"), valor=430, icone="onibus"), cafe],
            "tunel": tunel,
            "cafe": [cafe, lanche],
            "duplicado": [cafe] + tunel,
            "rafa": [cafe, dict(id="ME-01", nome=_("Mercado"), valor=6200, icone="cesta"),
                     dict(id="GA-01", nome=_("Gás"), valor=3800, icone="nota")],
            "reenvio": st_amostra_granago() + [cafe],
        }[caso]

    def st_rascunho_granago():
        """J09, antes de mostrar o beta público sem a lixeira."""
        return dict(selo=_("Rascunho interno"), autor=NOME_ST_MENTORA,
                    linhas=st_amostra_granago(), patch="abrir", pendente=None, desfazer=None)

    def _st_fase(desde, semana, outro_lado):
        excluir = ("abrir", "cancelar", "confirmar", "desfazer")
        versao = st_candidata_efetiva() if desde >= 6 else None
        if outro_lado and desde == 6:
            versao = "B" if versao == "A" else "A"
        fase = dict(linhas=st_amostra_granago(), pendente=None, desfazer=None,
                    ordem=tuple(st_interface_ordem) if desde >= 3 else ("total", "lancamentos"),
                    versao=versao, percentual=0, reenvio_unico=desde >= 6)
        if desde == 1:
            fase.update(selo=_("Beta na loja"), autor=_("Equipe GranaGo"),
                        mudanca=_("O gasto entra na lista e o total sobe."),
                        pendencia=_("Um segundo toque pode repetir o gasto. Ainda não dá para apagar."),
                        acoes=("lancar",), patch=None)
        elif desde == 3:
            fase.update(selo=_("Desenho"), autor=NOME_ST_MOBILE,
                        mudanca=_("O desenho pergunta antes de apagar. Você pode mudar a ordem da tela."),
                        pendencia=_("A loja ainda distribui o beta sem a lixeira."),
                        acoes=excluir, patch="confirmar")
        else:
            fase.update(selo=_("Cópia de teste"), autor=NOME_ST_QUALIDADE,
                        mudanca=_("A cópia A apaga ao abrir a pergunta.") if versao == "A" else
                                _("A cópia B espera a confirmação."),
                        pendencia=_("Cancelar não traz o gasto de volta.") if versao == "A" else
                                  _("A pergunta não distingue os dois almoços."),
                        acoes=("lancar",) + excluir, patch="abrir" if versao == "A" else "confirmar",
                        original=st_candidata_original, rafa=st_rafa_resultado,
                        revisao=st_granago_revisao if semana >= 7 else None)
            if semana == 7 and current_route() != "startup":
                fase.update(selo=_("Demonstração"), versao=None, original=None, rafa=None,
                            revisao=None, patch="confirmar", mudanca=_("Cancelar mantém o total."),
                            pendencia=_("A pergunta não distingue os dois almoços."))
            if desde == 8 or (semana == 8 and st_d17_exclusao):
                # st_18: ou a tela da conta ficou pronta na semana 7, ou só sai junto com a 1.0.
                fase.update(acoes=fase["acoes"] + ("excluir_conta",), prazo_conta_dias=15)
            if desde == 8:
                fase.update(autor=NOME_ST_MOBILE, percentual=st_granago_percentual, selo=_("Publicado"))
                if outro_lado:
                    fase.update(versao=None, percentual=100 - st_granago_percentual, patch=None,
                                acoes=("lancar", "excluir_conta"),
                                mudanca=_("Reenviar o mesmo gasto não duplica o lançamento."),
                                pendencia=_("A exclusão de gastos ainda não chegou para este grupo."))
                else:
                    st_plantao_aplicar(fase)
        return fase
