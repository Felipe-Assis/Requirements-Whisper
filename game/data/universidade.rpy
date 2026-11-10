init 5 python:
    UNIVERSIDADE_TEMAS = {
        "hierarquia": {"titulo": _("O que seus olhos procuram primeiro?"),
            "resumo": _("Hierarquia e feedback numa tela de lembretes."),
            "pergunta": _("Você quer conferir se um lembrete foi guardado. O que deveria aparecer primeiro?"),
            "debate": _("É possível começar pelo título ou procurar a resposta do botão. Compare os dois caminhos na mesma folha."),
            "ideias": [("foco", _("Dar destaque à tarefa principal")), ("feedback", _("Conferir a resposta depois do clique"))],
            "nota": _("Hierarquia ajuda a encontrar a tarefa. Feedback mostra o que aconteceu depois da ação. Tamanho, posição e palavras precisam trabalhar juntos; destaque não corrige sozinho um comportamento incorreto.")},
        "criterio": {"titulo": _("Como outra pessoa confere isso?"),
            "resumo": _("Transformar uma impressão em critério observável."),
            "pergunta": _("'Cancelar deve funcionar bem' permite conferir o resultado? Experimente uma recusa na lista de lembretes."),
            "debate": _("'Funcionar bem' deixa espaço para opiniões. Nomeie a ação e o que deve continuar igual ou mudar depois dela."),
            "ideias": [("antes_depois", _("Comparar os dados antes e depois")), ("resposta_visivel", _("Observar a resposta e os dados juntos"))],
            "nota": _("Um critério observável liga situação, ação e resultado que outra pessoa consegue conferir. Na folha, cancelar preserva a lista. A mensagem sozinha não prova que os dados ficaram iguais.")},
        "capacidade": {"titulo": _("Cabe tudo nessa tarde?"),
            "resumo": _("Escolher escopo quando o prazo fica parado."),
            "pergunta": _("A mesa da mostra tem 90 minutos de preparação. Os três cartões somam mais do que isso. O que fica?"),
            "debate": _("Deixar a amostra pronta ou revisar todos os detalhes? Marque os cartões e confira o tempo antes de prometer."),
            "ideias": [("cortar_escopo", _("Escolher o que cabe primeiro")), ("renegociar", _("Renegociar o que ficou de fora"))],
            "nota": _("Capacidade e prazo limitam o que cabe. Selecionar menos itens ou renegociar uma entrega é uma decisão explícita. Deixar algo de fora precisa ficar visível, com motivo e próxima conversa.")},
    }
    UNIVERSIDADE_MODOS = (("debater", _("Debater")), ("experimentar", _("Experimentar")), ("exemplo", _("Ver um exemplo")))
    UNIVERSIDADE_CARTOES = (("amostra", _("Preparar amostra"), 45), ("rotulos", _("Revisar rótulos"), 30), ("feedback", _("Ensaiar feedback"), 30))
    UNIVERSIDADE_APOIO = {
        "saude": _("Na ficha de demonstração, observe a ordem da validação e o que ficou gravado depois da resposta. Escolha um caso e execute-o; abrir esta nota não altera a ficha."),
        "startup": _("No organizador, mova um módulo para conferir a hierarquia. Na exclusão, execute um caso e compare lista e total. A nota não escolhe o patch nem reorganiza o produto por você."),
        "corporativo": _("No Compasso, execute uma operação e compare estado interno, estado público e histórico. Escolher uma aparência ou ler uma mensagem não comprova o comportamento do chamado."),
    }
    for _universidade_rota in ("saude", "startup", "corporativo"):
        for _universidade_tema, _universidade_dado in UNIVERSIDADE_TEMAS.items():
            ROUTES[_universidade_rota]["extras"].append({
                "id": "universidade_%s_%s" % (_universidade_rota, _universidade_tema),
                "title": _universidade_dado["titulo"], "text": _universidade_dado["nota"],
            })
