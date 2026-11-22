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

    # Objetos para olhar dentro de uma cena da campanha, sem abrir o mapa. Coordenadas na
    # arte 1536x1024 do fundo (bg_cobrir corta 80 px em cima e embaixo). Olhar não dá item,
    # amizade nem avanço; só o gesto (colar, tocar) fica guardado para a cena reagir.
    # Os cartões são desenhados pelo motor para o texto continuar traduzível.
    _CENA_QUADRO_SAUDE = [
        {"tipo": "rotulo", "pos": (503, 241), "texto": _("A fazer"), "cor": "#e8eef0"},
        {"tipo": "rotulo", "pos": (599, 241), "texto": _("Fazendo"), "cor": "#e8eef0"},
        {"tipo": "rotulo", "pos": (695, 241), "texto": _("Feito"), "cor": "#e8eef0"},
        {"tipo": "nota", "rect": (500, 258, 82, 36), "cor": "#f2d65c", "texto": _("Ler o formulário do NETT"), "giro": -2},
        {"tipo": "nota", "rect": (502, 302, 82, 36), "cor": "#f6a6c1", "texto": _("Entrevistar as doutoras"), "giro": 1.5},
        {"tipo": "nota", "rect": (596, 262, 82, 36), "cor": "#9fd3e6", "texto": _("Roteiro da entrevista"), "giro": -1},
    ]
    _CENA_POSTIT_TEXTO = _("Reunião de abertura\nhoje, depois do tour\ncada um traz uma dúvida")
    _CENA_POSTIT_QUADRO = {"tipo": "nota", "rect": (501, 348, 82, 40), "cor": "#f2d65c", "texto": _CENA_POSTIT_TEXTO, "giro": 3, "tam": 15}

    CENA_OLHAR = {
        "saude_escritorio": {
            "nome": _("Sala da equipe ByeByeFumo"),
            "arquivo": "images/bg/escritorio_interior_tarde.png",
            "ordem": ["quadro", "postit", "pastas"],
            # Desenhado no fundo durante toda a cena, já sem texto (escala da sala).
            "adereco": _CENA_QUADRO_SAUDE + [{"tipo": "nota", "rect": (614, 664, 34, 30), "cor": "#f2d65c", "giro": -16}],
            "adereco_feito": _CENA_QUADRO_SAUDE + [_CENA_POSTIT_QUADRO],
            "adereco_gesto": "colar",
            "objetos": {
                "quadro": {
                    "nome": _("Quadro da sprint"), "area": (490, 232, 288, 176), "zoom": (474, 222, 320, 196),
                    "desenho": _CENA_QUADRO_SAUDE + [{"tipo": "marca", "rect": (501, 348, 82, 40)}],
                    "desenho_feito": _CENA_QUADRO_SAUDE + [_CENA_POSTIT_QUADRO], "apos": "colar",
                    "texto": _("Quase tudo ainda está em A fazer, e a coluna Feito continua vazia: é o primeiro dia de todo mundo neste projeto. No canto, sobrou uma marca de fita sem post-it."),
                    "texto_feito": _("Quase tudo ainda está em A fazer, e a coluna Feito continua vazia: é o primeiro dia de todo mundo neste projeto. O lembrete da reunião voltou para o canto de onde caiu."),
                },
                "postit": {
                    "nome": _("Post-it no chão"), "nome_feito": _("Post-it da reunião"),
                    # Colado, faz parte do quadro: sai da sala como ponto próprio e fica na lista.
                    "area": (606, 652, 52, 52), "area_feito": None,
                    "zoom": (560, 612, 150, 100), "zoom_feito": (474, 222, 320, 196),
                    "desenho": [{"tipo": "nota", "rect": (583, 622, 104, 78), "cor": "#f2d65c", "texto": _CENA_POSTIT_TEXTO, "giro": -6, "tam": 30}],
                    "desenho_feito": _CENA_QUADRO_SAUDE + [_CENA_POSTIT_QUADRO], "apos": "colar",
                    "gesto": {"id": "colar", "botao": _("Colar de volta no quadro")},
                    "texto": _("Caiu do quadro, com a letra apressada de alguém. É o aviso de uma reunião que ainda vai acontecer hoje."),
                    "texto_feito": _("De volta ao quadro, no canto de onde caiu. Cada um traz uma dúvida: dá tempo de pensar na sua."),
                },
                "pastas": {
                    "nome": _("Pastas do NETT"), "area": (283, 236, 160, 214), "zoom": (272, 228, 200, 230),
                    "desenho": [
                        {"tipo": "folha", "rect": (318, 262, 132, 150), "giro": -3, "tam": 19,
                         "texto": _("Ficha de entrada · cópia\n\nNome:\n\nCigarros por dia:\n   uns 15\n\nFuma desde:\n   a faculdade")},
                        {"tipo": "tarja", "rect": (352, 296, 70, 8)},
                    ],
                    "texto": _("Cópias dos formulários em papel, com os nomes tarjados. O campo pede cigarros por dia e a resposta veio escrita à mão: “uns 15”. O sistema vai receber respostas assim, e alguém vai ter que decidir o que fazer com elas."),
                },
            },
        },
        "startup_coworking": {
            "nome": _("Coworking da GranaGo"),
            "arquivo": "images/bg/startup_coworking_manha.png",
            "ordem": ["parede", "celulares", "caneca"],
            "objetos": {
                "parede": {
                    "nome": _("Parede de pedidos"), "area": (48, 268, 166, 186), "zoom": (34, 252, 196, 214),
                    "escurecer": 0.45,
                    "desenho": [
                        {"tipo": "nota", "rect": (44, 262, 74, 34), "cor": "#f2d65c", "texto": _("Botão de apagar"), "giro": -3},
                        {"tipo": "nota", "rect": (124, 266, 74, 34), "cor": "#f6a6c1", "texto": _("Modo escuro"), "giro": 2},
                        {"tipo": "nota", "rect": (46, 306, 74, 34), "cor": "#9fd3e6", "texto": _("Exportar planilha"), "giro": 1},
                        {"tipo": "nota", "rect": (128, 310, 74, 34), "cor": "#b9e08c", "texto": _("Dividir a conta"), "giro": -2},
                        {"tipo": "nota", "rect": (50, 350, 74, 34), "cor": "#f7b46a", "texto": _("Gráfico de pizza"), "giro": 2.5},
                        {"tipo": "nota", "rect": (64, 396, 140, 54), "cor": "#fbf8ef", "giro": -1, "tam": 17,
                         "texto": _("“Lancei o almoço duas vezes e não consigo apagar.”\nLorena, avaliação do beta")},
                    ],
                    "texto": _("Cinco post-its já chegam com a solução pronta: um botão, um modo, um gráfico. Só o cartão branco, da Lorena, conta o que aconteceu com alguém."),
                },
                "celulares": {
                    "nome": _("Celulares de teste"), "area": (980, 578, 116, 82), "zoom": (968, 566, 140, 100),
                    "desenho": [],
                    "desenho_feito": [{"tipo": "selo", "rect": (1062, 622, 34, 12), "texto": _("carregando…"), "tam": 15}], "apos": "tocar",
                    "gesto": {"id": "tocar", "botao": _("Tocar no mais barato")},
                    "texto": _("Três aparelhos em pé no suporte, do mais novo ao mais velho, com o GranaGo aberto na lista do mês."),
                    "texto_feito": _("Você toca no mais velho. A lista demora um instante para aparecer, enquanto os outros dois já responderam."),
                },
                "caneca": {
                    "nome": _("Caneca do Otávio"), "area": (1194, 692, 78, 66), "zoom": (1166, 668, 140, 100),
                    "desenho": [
                        {"tipo": "fita", "rect": (1203, 718, 44, 11), "texto": _("OTÁVIO"), "tam": 22},
                        {"tipo": "nota", "rect": (1244, 680, 54, 40), "cor": "#f2d65c", "giro": 6, "tam": 21,
                         "texto": _("De onde vem o total?\napp → API → banco")},
                    ],
                    "texto": _("Café frio e um nome na fita crepe. Colado nela, um post-it com a pergunta preferida do Otávio: que caminho o dado faz até virar o total da tela."),
                },
            },
        },
    }
