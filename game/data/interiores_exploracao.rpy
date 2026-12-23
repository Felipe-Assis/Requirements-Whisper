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
    # Quarto: a arte e estas posições são cuidadas à parte (canto de cima do recorte inteiro).
    INTERIOR_EXPLORACAO_POS = {
        "quarto": {"bloco": (1580, 550), "garrafa": (1740, 475)},
    }
    # De dia o quarto tem outro enquadramento. (x, y, ampliação) na escala da mesa.
    INTERIOR_EXPLORACAO_DIA = {
        "quarto": {"bloco": (1170, 422, 0.65), "garrafa": (1405, 394, 0.65)},
    }
    # Demais salas: a posição é do fundo, não da sala, porque a mesma sala usa fundos diferentes por rota.
    # Começo do nome do fundo -> objeto: (x do centro, y da base, largura, altura) do desenho sobre o móvel.
    # "lado": para onde a sombra foge da luz; "painel": x do painel, quando ele cobriria a mesa.
    INTERIOR_EXPLORACAO_APOIO = {
        "escritorio_medica_mesa": {"lado": -1, "bloco": (335, 884, 150, 66), "garrafa": (1010, 822, 74, 192)},
        "saude_consultorio_mesa_noite": {"lado": -1, "bloco": (335, 884, 150, 66), "garrafa": (1010, 822, 74, 192)},
        "startup_sala_vidro": {"lado": -1, "bloco": (800, 716, 118, 40), "caneta": (935, 700, 78, 20)},
        "central_atendimento": {"lado": -1, "bloco": (560, 802, 112, 34), "garrafa": (470, 786, 44, 116)},
        "campus_sala": {"lado": -1, "mural": (1070, 954, 320, 96), "bloco": (520, 930, 215, 105), "garrafa": (545, 806, 86, 222)},
        "empresa_cafe": {"lado": 1, "garrafa": (795, 590, 46, 120), "bloco": (890, 603, 96, 25), "caneta": (1010, 596, 58, 13)},
        "cafe_esquina": {"lado": -1, "painel": 40, "garrafa": (1235, 598, 42, 108), "bloco": (1330, 622, 116, 36), "caneta": (1440, 612, 66, 16)},
        "cafe_torre_terreo": {"lado": 1, "painel": 40, "garrafa": (1455, 553, 30, 78), "bloco": (1530, 560, 80, 15), "caneta": (1605, 556, 46, 10)},
        "joice_casa": {"lado": 1, "joice_caderno": (900, 680, 190, 44), "referencias_cores": (1050, 672, 40, 44), "garrafa": (760, 650, 44, 116)},
    }

    # Objetos para olhar dentro de uma cena da campanha, sem abrir o mapa. Coordenadas na
    # arte 1536x1024 do fundo (bg_cobrir corta 80 px em cima e embaixo). Olhar não dá item,
    # amizade nem avanço; só o gesto (colar, tocar) fica guardado para a cena reagir.
    # Os cartões são desenhados pelo motor para o texto continuar traduzível.
    _CENA_QUADRO_SAUDE = [
        {"tipo": "rotulo", "pos": (241, 338), "texto": _("A fazer"), "cor": "#e8eef0"},
        {"tipo": "rotulo", "pos": (309, 338), "texto": _("Fazendo"), "cor": "#e8eef0"},
        {"tipo": "rotulo", "pos": (377, 339), "texto": _("Feito"), "cor": "#e8eef0"},
        {"tipo": "nota", "rect": (238, 352, 58, 27), "cor": "#f2d65c", "texto": _("Ler o formulário do NETT"), "giro": -2},
        {"tipo": "nota", "rect": (239, 384, 58, 27), "cor": "#f6a6c1", "texto": _("Entrevistar as doutoras"), "giro": 1.5},
        {"tipo": "nota", "rect": (306, 354, 58, 27), "cor": "#9fd3e6", "texto": _("Roteiro da entrevista"), "giro": -1},
    ]
    _CENA_POSTIT_TEXTO = _("Reunião de abertura\nhoje, depois do tour\ncada um traz uma dúvida")
    _CENA_POSTIT_QUADRO = {"tipo": "nota", "rect": (239, 417, 58, 30), "cor": "#f2d65c", "texto": _CENA_POSTIT_TEXTO, "giro": 3, "tam": 15}

    # Peças das cenas novas. "sala" desenha a peça também na escala da sala;
    # "sala_texto" mantém o texto nela (só onde ele cabe legível, como o relógio).
    # Na sala, o calendário já está pintado no pilar; estes papéis só entram na ampliação.
    _CENA_CALENDARIO_CO = [
        {"tipo": "nota", "rect": (380, 334, 144, 142), "cor": "#f4f1ea"},
        {"tipo": "selo", "rect": (380, 334, 144, 22), "texto": _("JANELAS · NOVEMBRO"), "tam": 17},
        {"tipo": "nota", "rect": (390, 364, 17, 16), "cor": "#c8443c"},
        {"tipo": "nota", "rect": (390, 385, 17, 16), "cor": "#c8443c"},
        {"tipo": "nota", "rect": (390, 406, 17, 16), "cor": "#9a9a96", "texto": "X", "tam": 22},
        {"tipo": "nota", "rect": (390, 427, 17, 16), "cor": "#c8443c"},
        {"tipo": "rotulo", "pos": (416, 364), "texto": _("sáb 1 · SGC 4.12"), "cor": "#28241d", "tam": 20},
        {"tipo": "rotulo", "pos": (416, 385), "texto": _("sáb 8 · folha"), "cor": "#28241d", "tam": 20},
        {"tipo": "rotulo", "pos": (416, 406), "texto": _("sáb 15 · voltou"), "cor": "#28241d", "tam": 20},
        {"tipo": "rotulo", "pos": (416, 427), "texto": _("sáb 22 · rede"), "cor": "#28241d", "tam": 20},
        {"tipo": "rotulo", "pos": (388, 452), "texto": _("plano de volta funcionou · I."), "cor": "#2f5aa8", "tam": 17},
    ]
    _CENA_PLACA_CO = {"tipo": "nota", "rect": (930, 728, 116, 34), "cor": "#f4f1ea",
                      "texto": _("[player_name]\nestágio · 12º andar"), "giro": -12, "tam": 20}
    # A mesma plaquinha na arte do plano aberto.
    _CENA_PLACA_CO_ABERTO = {"tipo": "nota", "rect": (1192, 668, 82, 22), "cor": "#f4f1ea",
                      "texto": _("[player_name]\nestágio · 12º andar"), "giro": -12, "tam": 20}
    _CENA_MARCADOR_LIVRO = {"tipo": "nota", "rect": (1068, 583, 15, 26), "cor": "#f2d65c", "giro": 4}
    _CENA_RELOGIO_REFEITORIO = {"tipo": "selo", "rect": (1196, 212, 70, 28), "texto": "12:58", "tam": 40,
                                "tam_sala": 24, "sala": True, "sala_texto": True}
    _CENA_PUDIM = {"tipo": "nota", "rect": (676, 280, 30, 18), "cor": "#f2d65c", "texto": _("pudim?"), "giro": 8, "tam": 18}
    _CENA_ADESIVO_FUMO = {"tipo": "selo", "rect": (744, 324, 40, 9), "texto": _("área livre de fumo"), "tam": 14, "sala": True}

    CENA_OLHAR = {
        "saude_escritorio": {
            "nome": _("Sala da equipe ByeByeFumo"),
            "arquivo": "images/bg/planos/escritorio_chegada_fundo.webp",
            # Arte já na escala da tela.
            "escala": 1.0, "corte": (0, 0),
            "ordem": ["quadro", "postit", "pastas"],
            # Desenhado no fundo durante toda a cena, já sem texto (escala da sala).
            "adereco": _CENA_QUADRO_SAUDE + [{"tipo": "nota", "rect": (752, 598, 28, 21), "cor": "#f2d65c", "giro": -16}],
            "adereco_feito": _CENA_QUADRO_SAUDE + [_CENA_POSTIT_QUADRO],
            "adereco_gesto": "colar",
            "objetos": {
                "quadro": {
                    "nome": _("Quadro da sprint"), "area": (226, 326, 218, 154), "zoom": (222, 324, 225, 150),
                    "desenho": _CENA_QUADRO_SAUDE + [{"tipo": "marca", "rect": (239, 417, 58, 30)}],
                    "desenho_feito": _CENA_QUADRO_SAUDE + [_CENA_POSTIT_QUADRO], "apos": "colar",
                    "texto": _("Quase tudo ainda está em A fazer, e a coluna Feito continua vazia: é o primeiro dia de todo mundo neste projeto. No canto, sobrou uma marca de fita sem post-it."),
                    "texto_feito": _("Quase tudo ainda está em A fazer, e a coluna Feito continua vazia: é o primeiro dia de todo mundo neste projeto. O lembrete da reunião voltou para o canto de onde caiu."),
                },
                "postit": {
                    "nome": _("Post-it no chão"), "nome_feito": _("Post-it da reunião"),
                    # Colado, faz parte do quadro: sai da sala como ponto próprio e fica na lista.
                    "area": (738, 582, 56, 52), "area_feito": None,
                    "zoom": (691, 558, 150, 100), "zoom_feito": (222, 324, 225, 150),
                    "desenho": [{"tipo": "nota", "rect": (714, 568, 104, 78), "cor": "#f2d65c", "texto": _CENA_POSTIT_TEXTO, "giro": -6, "tam": 30}],
                    "desenho_feito": _CENA_QUADRO_SAUDE + [_CENA_POSTIT_QUADRO], "apos": "colar",
                    "gesto": {"id": "colar", "botao": _("Colar de volta no quadro")},
                    "texto": _("Caiu do quadro, com a letra apressada de alguém. É o aviso de uma reunião que ainda vai acontecer hoje."),
                    "texto_feito": _("De volta ao quadro, no canto de onde caiu. Cada um traz uma dúvida: dá tempo de pensar na sua."),
                },
                "pastas": {
                    "nome": _("Pastas do NETT"), "area": (456, 336, 112, 214), "zoom": (412, 328, 200, 230),
                    "desenho": [
                        {"tipo": "folha", "rect": (458, 362, 132, 150), "giro": -3, "tam": 19,
                         "texto": _("Ficha de entrada · cópia\n\nNome:\n\nCigarros por dia:\n   uns 15\n\nFuma desde:\n   a faculdade")},
                        {"tipo": "tarja", "rect": (492, 396, 70, 8)},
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
        # co_01: o calendário que Ingrid aponta e a mesa que Valéria oferece.
        "corporativo_andar": {
            "nome": _("12º andar · Sistemas Corporativos"),
            "arquivo": "images/planos/compasso_chegada.webp",
            "escala": 1.0, "corte": (0, 0),
            "ordem": ["calendario", "mesa", "manual"],
            "adereco": [_CENA_PLACA_CO],
            "adereco_feito": [dict(_CENA_PLACA_CO, giro=0)],
            "plano_aberto": {"adereco": [_CENA_PLACA_CO_ABERTO],
                             "adereco_feito": [dict(_CENA_PLACA_CO_ABERTO, giro=0)]},
            "adereco_gesto": "endireitar",
            "objetos": {
                "calendario": {
                    "nome": _("Calendário de mudanças"), "area": (380, 330, 114, 150), "zoom": (338, 322, 228, 166),
                    "desenho": _CENA_CALENDARIO_CO,
                    "texto": _("Quatro sábados por mês, três em vermelho: são as janelas em que alguma mudança sobe para produção. Um deles está cinza, com um X. Embaixo, na letra da Ingrid: “voltou · plano de volta funcionou”."),
                },
                "mesa": {
                    "nome": _("Sua mesa"), "area": (900, 696, 176, 96), "zoom": (838, 640, 300, 190),
                    "desenho": [_CENA_PLACA_CO], "desenho_feito": [dict(_CENA_PLACA_CO, giro=0)], "apos": "endireitar",
                    "gesto": {"id": "endireitar", "botao": _("Endireitar a plaquinha")},
                    "texto": _("A mesa perto da janela tem uma plaquinha dobrada com seu nome, impressa às pressas junto com o crachá. Ficou torta, meio caída para o lado do monitor."),
                    "texto_feito": _("A plaquinha fica de pé, de frente para o corredor. Por enquanto é só papel dobrado, mas quem passa já sabe quem senta aqui."),
                },
                "manual": {
                    "nome": _("Manual do SGC"), "area": (420, 750, 388, 150), "zoom": (404, 724, 420, 280),
                    "desenho": [{"tipo": "folha", "rect": (434, 746, 360, 236), "giro": -2, "tam": 27,
                                 "texto": _("SGC · Manual do usuário\nRevisão 3 · 2011\n\nCap. 4 · Encerrar chamado\nO preenchimento do campo Solução é recomendado.")}],
                    "texto": _("Um manual de 2011 na bandeja, com a lombada intacta. No capítulo de encerramento, o campo Solução aparece como “recomendado”. Ninguém era obrigado a escrever o que fez, e o chamado 48213 mostra o resultado."),
                },
            },
        },
        # Noite de estudo no campus (agenda_noite), nas três rotas. Fundo e mesa juntos, na escala da tela.
        "campus_noite": {
            "nome": _("Sala de estudo · noite"),
            "arquivo": "images/evolucao/campus/planos/sala_noite.webp",
            "escala": 1.0, "corte": (0, 0),
            "ordem": ["quadro_branco", "mural", "postits"],
            "adereco_feito": [_CENA_MARCADOR_LIVRO],
            "adereco_gesto": "marcar",
            "objetos": {
                "quadro_branco": {
                    "nome": _("Quadro branco"), "area": (1330, 236, 280, 170), "zoom": (1312, 205, 390, 240),
                    "desenho": [{"tipo": "rotulo", "pos": (1332, 372), "cor": "#867b78", "tam": 21,
                                 "texto": _("grupo · 19h · traga um caso real (sem nomes)")}],
                    "texto": _("Alguém apagou o quadro com pressa. No canto de baixo sobrou, bem fraco: grupo às 19h, traga um caso real, sem nomes."),
                },
                "mural": {
                    "nome": _("Mural de cortiça"), "area": (1808, 168, 96, 196), "zoom": (1762, 150, 158, 220),
                    "desenho": [
                        {"tipo": "nota", "rect": (1810, 172, 46, 66), "cor": "#9fd3e6", "texto": _("Monitoria\nter · qui 19h"), "giro": -2, "tam": 16},
                        {"tipo": "nota", "rect": (1851, 194, 50, 76), "cor": "#f6a6c1", "texto": _("Vende-se\ncalculadora"), "giro": 2, "tam": 16},
                        {"tipo": "nota", "rect": (1810, 268, 46, 70), "cor": "#f2d65c", "texto": _("Biblioteca\naté 22h"), "giro": 1, "tam": 16},
                    ],
                    "texto": _("Monitoria às terças e quintas, uma calculadora à venda e o aviso de que a biblioteca fecha às dez. Nada aqui pede inscrição: é só aparecer."),
                },
                "postits": {
                    "nome": _("Bloquinho de post-its"), "nome_feito": _("Página marcada"),
                    "area": (1126, 606, 126, 78), "zoom": (762, 545, 520, 330),
                    "desenho": [], "desenho_feito": [_CENA_MARCADOR_LIVRO], "apos": "marcar",
                    "gesto": {"id": "marcar", "botao": _("Marcar a página do livro")},
                    "texto": _("Um bloquinho amarelo e duas tiras coloridas ao lado do livro aberto. A página é a do capítulo que a turma ainda não terminou."),
                    "texto_feito": _("Uma tira amarela fica para fora do livro. Se a noite se enrolar, você sabe por onde recomeçar."),
                },
            },
        },
        # scene_11: almoço da Saúde. Placa de oferta é desenhada pelo serviço do cenário.
        "saude_refeitorio": {
            "nome": _("Refeitório do Instituto"),
            "arquivo": "images/bg/refeitorio_tarde_ocupado.png",
            "escala": 1920 / 1672.0, "corte": (0, 0),
            "ordem": ["relogio", "oferta", "gravuras"],
            "adereco": [_CENA_RELOGIO_REFEITORIO, _CENA_PUDIM, _CENA_ADESIVO_FUMO],
            "objetos": {
                "relogio": {
                    "nome": _("Relógio da cozinha"), "area": (1182, 202, 100, 50), "zoom": (1110, 160, 250, 160),
                    "desenho": [_CENA_RELOGIO_REFEITORIO],
                    "desenho_feito": [_CENA_RELOGIO_REFEITORIO,
                                      {"tipo": "selo", "rect": (1292, 238, 44, 66), "texto": _("celular\n13:24"), "giro": -6, "tam": 22}],
                    "apos": "conferir",
                    "gesto": {"id": "conferir", "botao": _("Conferir no celular")},
                    "texto": _("Sobre a porta da cozinha, um relógio digital marca 12:58. Parece cedo para a hora em que a equipe costuma sair para almoçar."),
                    "texto_feito": _("O celular marca 13:24. O relógio da parede está quase meia hora atrasado, e quem confiar nele vai voltar tarde para a sala."),
                },
                "oferta": {
                    "nome": _("Placa da oferta"), "area": (574, 240, 126, 58), "zoom": (545, 215, 200, 105),
                    "desenho": [
                        {"tipo": "folha", "rect": (580, 245, 115, 47), "tam": 24, "texto": _("OFERTA\nArroz · feijão · legumes")},
                        _CENA_PUDIM,
                    ],
                    "texto": _("Arroz, feijão e legumes. Num canto da placa, um post-it com letra caprichada pergunta: pudim? Ninguém respondeu ainda."),
                },
                "gravuras": {
                    "nome": _("Gravuras de folhas"), "area": (732, 228, 212, 92), "zoom": (700, 205, 260, 130),
                    "desenho": [_CENA_ADESIVO_FUMO],
                    "texto": _("Duas gravuras de folhas, num verde calmo. Embaixo, um adesivo discreto avisa que o prédio é área livre de fumo: o mesmo assunto do sistema que a equipe está construindo."),
                },
            },
        },
    }
