init 5 python:
    UNIVERSIDADE_TEMAS = {
        "hierarquia": {"titulo": _("O que seus olhos procuram primeiro?"),
            "resumo": _("Hierarquia e feedback numa tela de lembretes."),
            # "convite" entra na fala de boas-vindas só enquanto a folha é nova.
            "convite": _("mexer na tela de lembretes"),
            "pergunta": _("Você quer conferir se um lembrete foi guardado. O que deveria aparecer primeiro?"),
            "debate": _("É possível começar pelo título ou procurar a resposta do botão. Compare os dois caminhos na mesma folha."),
            "ideias": [("foco", _("Dar destaque à tarefa principal")), ("feedback", _("Conferir a resposta depois do clique"))],
            "nota": _("Hierarquia ajuda a encontrar a tarefa. Feedback mostra o que aconteceu depois da ação. Tamanho, posição e palavras precisam trabalhar juntos; destaque não corrige sozinho um comportamento incorreto.")},
        "criterio": {"titulo": _("Como outra pessoa confere isso?"),
            "resumo": _("Transformar uma impressão em critério observável."),
            "convite": _("conferir um cancelamento"),
            "pergunta": _("'Cancelar deve funcionar bem' permite conferir o resultado? Experimente uma recusa na lista de lembretes."),
            "debate": _("'Funcionar bem' deixa espaço para opiniões. Nomeie a ação e o que deve continuar igual ou mudar depois dela."),
            "ideias": [("antes_depois", _("Comparar os dados antes e depois")), ("resposta_visivel", _("Observar a resposta e os dados juntos"))],
            "nota": _("Um critério observável liga situação, ação e resultado que outra pessoa consegue conferir. Na folha, cancelar preserva a lista. A mensagem sozinha não prova que os dados ficaram iguais.")},
        "capacidade": {"titulo": _("Cabe tudo nessa tarde?"),
            "resumo": _("Escolher escopo quando o prazo fica parado."),
            "convite": _("montar uma tarde de 90 minutos"),
            "pergunta": _("A mesa da mostra tem 90 minutos de preparação. Os três cartões somam mais do que isso. O que fica?"),
            "debate": _("Deixar a amostra pronta ou revisar todos os detalhes? Marque os cartões e confira o tempo antes de prometer."),
            "ideias": [("cortar_escopo", _("Escolher o que cabe primeiro")), ("renegociar", _("Renegociar o que ficou de fora"))],
            "nota": _("Capacidade e prazo limitam o que cabe. Selecionar menos itens ou renegociar uma entrega é uma decisão explícita. Deixar algo de fora precisa ficar visível, com motivo e próxima conversa.")},
        "fila": {"titulo": _("Quem é o próximo da fila?"),
            "resumo": _("Ordem, prioridade e desempate numa fila de pedidos."),
            "convite": _("descobrir quem vai esperar mais numa fila"),
            "pergunta": _("Cinco pedidos chegaram ao balcão da mostra. Dois têm a mesma prioridade. Qual deles você chama agora?"),
            "debate": _("Uma regra segue a ordem em que os cartões caíram no balcão. A outra desempata por quem chegou antes. As duas parecem justas até você ver quem espera."),
            "ideias": [("desempate", _("Combinar o desempate antes de rodar a fila")), ("identidade", _("Conferir o número do pedido, não só a descrição"))],
            "modos": {"debater": _("Comparar duas regras"), "experimentar": _("Montar minha fila"), "exemplo": _("Ver uma fila pronta")},
            "inicio": _("Antes de rodar, diga quem você chamaria: o P-09 ou o P-12? Depois escolha a regra."),
            "nota": _("A regra de ordenação decide quem espera, e o desempate faz parte da regra. Quando ninguém combina o desempate, a ordem da pilha decide por acaso. Dois pedidos com a mesma descrição podem ser de pessoas diferentes: é o número que identifica cada um.")},
        "ia": {"titulo": _("O que a IA deixou passar?"),
            "resumo": _("Comparar os erros de duas sugestões de triagem."),
            "convite": _("ver o que uma IA deixou passar"),
            "pergunta": _("Duas sugestões de IA fizeram a triagem de oito chamados fictícios do campus. As duas acertaram seis de oito. Qual você usaria para decidir o que alguém confere primeiro?"),
            "debate": _("As duas acertaram seis de oito. Abra os chamados que cada uma errou antes de escolher: a mesma nota pode esconder erros bem diferentes."),
            "ideias": [("tipo_erro", _("Separar os tipos de erro antes de comparar")), ("conferencia", _("Usar a sugestão para ordenar a conferência, sem fechar chamado"))],
            "modos": {"debater": _("Comparar as duas sugestões"), "experimentar": _("Abrir os erros"), "exemplo": _("Ver uma triagem conferida")},
            "inicio": _("Primeiro faça sua aposta: qual sugestão você usaria? Depois abra os erros de cada uma."),
            "nota": _("A mesma taxa de acerto pode esconder erros com custos bem diferentes. Deixar passar uma urgência custa mais do que conferir um alarme falso. A sugestão ajuda a ordenar a fila de conferência; quem fecha o chamado continua sendo uma pessoa.")},
    }
    UNIVERSIDADE_MODOS = (("debater", _("Debater")), ("experimentar", _("Experimentar")), ("exemplo", _("Ver um exemplo")))
    # Folhas acrescentadas ao catálogo; a fala de boas-vindas destaca uma delas.
    UNIVERSIDADE_NOVIDADES = ("fila", "ia")
    # Balcão da mostra, na ordem em que os cartões caíram (a "pilha"). Chegada em
    # minutos depois das 18h; prioridade 1 é a mais urgente. Dados fictícios.
    UNIVERSIDADE_FILA = (
        {"id": "P-07", "pedido": _("Emprestar um carregador"), "quem": _("Mesa 1"), "chegada": 31, "prioridade": 3},
        {"id": "P-12", "pedido": _("Religar a tomada da mesa 6"), "quem": _("Mesa 6"), "chegada": 38, "prioridade": 1},
        {"id": "P-14", "pedido": _("Imprimir o cartaz da mostra"), "quem": _("Mesa 4"), "chegada": 32, "prioridade": 2},
        {"id": "P-09", "pedido": _("Trocar a lâmpada da mesa 2"), "quem": _("Mesa 2"), "chegada": 35, "prioridade": 1},
        {"id": "P-11", "pedido": _("Imprimir o cartaz da mostra"), "quem": _("Mesa 5"), "chegada": 40, "prioridade": 2},
    )
    UNIVERSIDADE_FILA_EMPATE = ("P-09", "P-12")
    UNIVERSIDADE_FILA_REPETIDO = ("P-14", "P-11")
    UNIVERSIDADE_FILA_INICIO = 40
    UNIVERSIDADE_FILA_ATENDIMENTO = 5
    UNIVERSIDADE_FILA_PRIORIDADES = {1: _("Agora"), 2: _("Hoje"), 3: _("Quando der")}
    UNIVERSIDADE_FILA_REGRAS = (("pilha", _("pela ordem da pilha")), ("chegada", _("com desempate por chegada")))
    # Oito chamados fictícios do campus, em ordem de chegada. "a" e "b" dizem se
    # cada sugestão marcou o chamado como urgente. As duas acertam seis de oito.
    UNIVERSIDADE_CHAMADOS = (
        {"id": "C-1", "texto": _("A porta de emergência do bloco B não abre"), "urgente": True, "a": True, "b": True},
        {"id": "C-2", "texto": _("Faltam cadeiras para a mostra"), "urgente": False, "a": False, "b": False},
        {"id": "C-3", "texto": _("O projetor da sala 12 desliga sozinho"), "urgente": False, "a": False, "b": True},
        {"id": "C-4", "texto": _("O mouse da recepção está falhando"), "urgente": False, "a": False, "b": False},
        {"id": "C-5", "texto": _("Trocar a senha do wi-fi de visitantes"), "urgente": False, "a": False, "b": True},
        {"id": "C-6", "texto": _("Atualizar o mural de avisos"), "urgente": False, "a": False, "b": False},
        {"id": "C-7", "texto": _("Vazamento perto do quadro de luz do térreo"), "urgente": True, "a": False, "b": True},
        {"id": "C-8", "texto": _("Cheiro de queimado na copa"), "urgente": True, "a": False, "b": True},
    )
    UNIVERSIDADE_IA_SUGESTOES = (("a", _("Sugestão A")), ("b", _("Sugestão B")))
    UNIVERSIDADE_IA_CONFERENCIA = 4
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
