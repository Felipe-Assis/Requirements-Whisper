# Seis salas existentes. Textos da partida ficam no motor, nunca na imagem.
init 2 python:
    INTERIOR_SALAS = {
        "ambulatorio": {
            "nome": _("Ambulatório do Instituto"), "rota": "saude", "fonte": "saude_ficha",
            "evento_fonte": (4, "ambulatorio", "observar"),
            "objetos": ["fonte", "bloco", "garrafa"], "acoes": ["examinar", "anotar", "beber"],
            "nota_titulo": _("Pergunta de campo · continuar sem perder respostas"),
            "nota_corpo": _("COMPAREI PAPEL E FORMULÁRIO\n\nO papel permitiu continuar o atendimento depois da queda da rede. A cópia para o sistema, feita depois, continua sendo retrabalho.\n\nPergunta que vou levar à equipe\nComo retomar do ponto interrompido e conferir quais respostas foram recuperadas?\n\nEsta é uma pergunta de levantamento. Não comprova que a recuperação foi implementada ou testada."),
            "resposta": _("Essa pergunta separa duas coisas: continuar o atendimento e confiar no que voltou depois. Vamos conferir as duas; a anotação sozinha ainda não prova a solução."),
        },
        "sala_vidro": {
            "nome": _("Sala de vidro da GranaGo"), "rota": "startup", "fonte": "trocado_roteiro",
            "evento_fonte": (2, "sala_vidro", "estudar"),
            "objetos": ["fonte", "bloco", "caneta"], "acoes": ["examinar", "anotar", "emprestar", "devolver"],
            "nota_titulo": _("Minha próxima pergunta · episódio antes da solução"),
            "nota_corpo": _("REESCRITA DO ROTEIRO\n\nPergunta que eu deixei de lado\nVocê usaria mais se a tela tivesse menos botões?\n\nPergunta que vou levar\nMe conta a última vez em que você tentou corrigir um gasto. O que aconteceu, o que você fez e como conferiu o resultado?\n\nA nova pergunta procura um episódio. A resposta ainda precisa ser ouvida; escrever o roteiro não conta como entrevista realizada."),
            "resposta": _("Agora dá para a pessoa contar o que aconteceu, sem escolher entre as nossas soluções. Quando formos conversar, vamos ouvir a resposta antes de propor outro botão."),
        },
        "central": {
            "nome": _("Central de atendimento do Compasso"), "rota": "corporativo", "fonte": "farol_atendimento",
            "evento_fonte": (1, "central", "observar"),
            "objetos": ["fonte", "bloco", "garrafa"], "acoes": ["examinar", "anotar", "beber"],
            "nota_titulo": _("Pergunta de campo · resolvido para quem?"),
            "nota_corpo": _("COMPAREI ESTADO E EXPLICAÇÃO\n\nO estado Resolvido não respondeu, sozinho, à pessoa que ligou. Na observação, a solução estava vazia e foi preciso procurar em outras telas.\n\nPergunta que vou levar à central\nQue explicação a pessoa solicitante precisa encontrar para acompanhar o atendimento sem fazer outra ligação?\n\nTrês ligações observadas não medem toda a central. Esta nota não altera chamado, permissão ou trilha do sistema."),
            "resposta": _("É isso: Resolvido sem explicação não encerra a dúvida de quem ligou. Guarde a pergunta sem dados pessoais; depois precisamos conferir a resposta no fluxo, não só no texto do requisito."),
        },
        "quarto": {
            "nome": _("Seu quarto"), "rota": None, "fonte": None,
            "objetos": ["bloco", "garrafa"], "acoes": ["examinar", "anotar", "beber"],
            "nota_titulo": _("Meu kit · conferência antes de sair"),
            "nota_corpo": _("CONFERÊNCIA PESSOAL\n\nConferi os materiais que já coloquei na mochila. A lista abaixo registra aquele momento, sem adicionar outro exemplar de nenhum item.\n\nAntes de sair, quero levar meu material e separar uma dúvida para perguntar ao mentor. Não preciso decorar tudo no primeiro dia."),
            "resposta": _("Trazer uma dúvida anotada já ajuda a começar a conversa. O material serve para lembrar do que você viu; pode perguntar sem medo de parecer uma pergunta pequena."),
        },
        "campus_sala": {
            "nome": _("Sala de estudo da faculdade"), "rota": None, "fonte": None,
            "objetos": ["mural", "bloco", "garrafa"], "acoes": ["examinar", "anotar", "beber"],
            "nota_titulo": _("Minha pergunta para o grupo de estudo"),
            "nota_corpo": _("CADERNO DE ESTUDO\n\nPergunta que quero discutir\nComo explicar uma decisão do estágio com contexto, motivo e consequência, sem expor dados de ninguém?\n\nVou escolher um exemplo que já vivi e ouvir como outra pessoa o entendeu. A pergunta fica guardada; reservar uma noite ou escrever esta nota não comprova participação no grupo."),
            "resposta": _("Vamos começar pela situação que você viu, depois o que decidiu e o que aconteceu. Se a explicação depender de nomes ou dados de alguém, a gente troca por um exemplo sem identificação."),
        },
        "cafe": {
            "nome": _("Café ou copa"), "rota": None, "fonte": None,
            "objetos": ["garrafa", "bloco", "caneta"], "acoes": ["beber", "reabastecer", "anotar", "emprestar", "devolver"],
            "nota_titulo": _("Uma pausa e uma pergunta de cada vez"),
            "nota_corpo": _("NOTA DA PAUSA\n\nSeparei uma dúvida para a próxima conversa, em vez de tentar resolver tudo ao mesmo tempo.\n\nPergunta que quero levar\nO que precisa ficar registrado agora e o que posso retomar com a equipe depois?\n\nTomar água e organizar uma pergunta não concluem atividade, teste ou entrega do projeto."),
            "resposta": _("Boa pergunta para trazer numa pausa. Vamos escolher o que precisa de registro agora e deixar claro o que continua em aberto. Não precisa fingir que resolveu tudo antes de conversar."),
        },
        "joice_casa": {
            "nome": _("Casa de Joice · mesa de criação"), "rota": None, "fonte": None,
            "objetos": ["joice_caderno", "referencias_cores", "garrafa"],
            "acoes": ["examinar", "beber", "pedir_agua", "reabastecer"],
        },
    }

    INTERIOR_EXPLORACAO_SPRITES = {
        "bloco": {"arquivo": "images/evolucao/objetos/bloco_de_notas.png", "recorte": (0, 37, 1474, 968), "tamanho": (175, 90)},
        "garrafa": {"arquivo": "images/evolucao/objetos/garrafinha.png", "recorte": (37, 19, 1165, 1211), "tamanho": (72, 130)},
        "caneta": {"arquivo": "images/evolucao/objetos/caneta.png", "recorte": (145, 52, 1297, 908), "tamanho": (145, 35)},
        "mural": {"arquivo": "images/evolucao/interiores/saude_prancheta.png", "recorte": (140, 55, 1885, 625), "tamanho": (200, 65)},
        "joice_caderno": {"arquivo": "images/evolucao/joice/caderno_colecao.png", "recorte": (0, 0, 1536, 1024), "tamanho": (230, 65)},
        "referencias_cores": {"arquivo": "images/evolucao/joice/amostras_tecido.png", "recorte": (170, 120, 675, 1290), "tamanho": (45, 85)},
    }
    # Pontos de apoio nos móveis das bases já usadas pelo jogo.
    INTERIOR_EXPLORACAO_POS = {
        "ambulatorio": {"bloco": (780, 735), "garrafa": (940, 675)},
        "sala_vidro": {"bloco": (730, 685), "caneta": (700, 775)},
        "central": {"bloco": (315, 740), "garrafa": (540, 650)},
        "quarto": {"bloco": (1580, 550), "garrafa": (1740, 475)},
        "campus_sala": {"mural": (770, 300), "bloco": (700, 820), "garrafa": (1040, 700)},
        "cafe": {"bloco": (690, 640), "garrafa": (1020, 540), "caneta": (550, 660)},
        "joice_casa": {"joice_caderno": (800, 635), "referencias_cores": (1060, 610), "garrafa": (710, 580)},
    }
