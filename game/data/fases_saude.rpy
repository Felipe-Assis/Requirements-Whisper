init python:
    def _sa_fase(desde, semana):
        ficha = sa_cadastro_amostra("sem_documento")[1]
        ficha.update(cigarros=20, anos=15, tentativas=2)
        provisorio = desde >= 3 and sa_cadastro_provisorio_confirmado()
        fase = dict(ficha=ficha, legado=desde == 1, provisorio=provisorio, rascunho=desde >= 6,
                    acoes=("buscar", "preencher", "interromper", "salvar"))
        if desde == 1:
            fase.update(selo=_("Sistema do ambulatório"), autor=NOME_DOUTORA_2,
                        mudanca=_("A ficha demora a abrir e só pede o CPF ao salvar."),
                        pendencia=_("Se a conexão cair, a ficha volta em branco."))
        elif desde == 3:
            fase.update(selo=_("Desenho"), autor=NOME_DEVELOPER_REQUIREMENTS,
                        mudanca=_("O cadastro já mostra o que é obrigatório."),
                        pendencia=_("O CPF fica para a próxima visita.") if provisorio else
                                  _("Ainda falta combinar o que fazer sem CPF."))
        elif desde == 6:
            fase.update(selo=_("Cópia de teste"), autor=NOME_DEVELOPER_TEST,
                        mudanca=_("O rascunho guarda os campos preenchidos e avisa o que falta."),
                        pendencia={6: _("Falta testar a queda da conexão na consulta."),
                                   7: _("A última resposta pode voltar pela metade."),
                                   8: _("Falta a conferência final antes de publicar.")}[semana],
                        ordem=tuple(sa_cadastro_ordem))
        else:
            fase.update(selo=_("Publicado"), autor=NOME_DEVELOPER_CODING,
                        mudanca=_("A busca travava com mais de mil fichas. A equipe corrigiu e repetiu o teste."),
                        pendencia=_("Falta completar o CPF na ficha de exemplo.") if provisorio else
                                  _("A alternativa sem CPF ainda precisa de confirmação."),
                        documento_demo=sa_cadastro_amostra("valido")[1]["documento"])
        return fase
