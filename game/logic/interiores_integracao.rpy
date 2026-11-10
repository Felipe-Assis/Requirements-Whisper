default interior_inspecoes = set()

init python:
    # As anotações resumem observações feitas no roteiro. O papel físico
    # fica no local; nenhum dado de paciente ou cliente entra na mochila.
    INTERIOR_EVIDENCIAS = {
        "saude_ficha": {
            "rota": "saude", "nome": _("Prancheta de demonstração"),
            "titulo": _("Observação · papel como recuperação"),
            "origem": _("Ambulatório · observação da semana 4"),
            "corpo": _("NOTA DE CAMPO / SEM IDENTIFICAÇÃO DE PACIENTE\n\nSituação observada\nDurante o preenchimento de uma escala, a rede caiu e o formulário digital voltou em branco. A médica manteve uma cópia em papel.\n\nConsequência\nO atendimento pôde continuar, mas as respostas precisam ser digitadas novamente à noite. O retrabalho aumenta a chance de erro.\n\nPergunta para a equipe\nComo recuperar o preenchimento sem obrigar a pessoa a começar de novo?\n\nLimite da evidência\nEste registro descreve a observação. Não comprova que o autosave foi implementado ou testado."),
        },
        "trocado_roteiro": {
            "rota": "startup", "nome": _("Pasta da entrevista"),
            "titulo": _("Roteiro de entrevista · episódio e opinião"),
            "origem": _("Sala de vidro · estudo da semana 2"),
            "corpo": _("GRANAGO / REVISÃO DO ROTEIRO\n\nPergunta aberta\n“Me conta a última vez em que isso aconteceu?”\nBusca um episódio: contexto, ação e consequência. Na entrevista, apareceram o ônibus, o almoço repetido e os dias sem usar o app.\n\nPergunta que induz\n“Você usaria mais se a tela tivesse menos botões?”\nPede aprovação de uma solução nossa. Um sim não explica o problema.\n\nPróxima conversa\nPeça um exemplo recente, acompanhe o caminho e confirme o que entendeu antes de sugerir uma funcionalidade."),
        },
        "farol_atendimento": {
            "rota": "corporativo", "nome": _("Terminal de demonstração"),
            "titulo": _("Observação · três ligações de acompanhamento"),
            "origem": _("Central · observação da semana 1"),
            "corpo": _("CENTRAL / REGISTRO SEM DADOS PESSOAIS\n\nJanela observada\n20 minutos; três ligações pedindo andamento de demandas já abertas.\n\nCaminho do atendente\nChamado → histórico → fila técnica → e-mail de suporte. Quatro abas para uma resposta.\n\nContradição observada\nUm chamado estava Resolvido, mas a solução não estava descrita e a pessoa ainda não tinha recebido o equipamento.\n\nPergunta para o Compasso\nQue informação permite acompanhar a demanda sem outra ligação?\n\nLimite da evidência\nTrês observações não são uma taxa de toda a central. O total precisa de medição antes de ser generalizado."),
        },
    }

    def interior_anotar(evidencia):
        dados = INTERIOR_EVIDENCIAS.get(evidencia)
        if not dados or dados["rota"] != current_route():
            return False
        if evidencia in store.interior_inspecoes:
            return False
        store.interior_inspecoes.add(evidencia)
        return True

    def interior_documentos(rota):
        documentos = [{"id": "interior_" + eid, "titulo": d["titulo"],
                 "origem": d["origem"], "estado": _("Observação anotada"), "corpo": d["corpo"]}
                for eid, d in INTERIOR_EVIDENCIAS.items()
                if d["rota"] == rota and eid in store.interior_inspecoes]
        documentos.extend(interior_exploracao_documentos(rota))
        return documentos
