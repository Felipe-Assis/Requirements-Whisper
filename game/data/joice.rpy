# Amizade comum às três rotas; não faz parte da equipe avaliada no estágio.
define NOME_JOICE = _("Joice")
define joice = Character(NOME_JOICE, color="#D7B46A", image="joice")
default contato_joice = False
default disponivel_joice = True
default amizade_joice = 0.0

init 4 python:
    JOICE_ROTINA = {
        1: {"poi": "joice_campus", "roupa": "campus", "tema": _("rascunhos de uma coleção")},
        2: {"poi": "joice_cafe", "roupa": "passeio", "tema": _("uma preocupação de cada vez")},
        3: {"poi": "joice_casa", "roupa": "casa", "tema": _("um canto para criar")},
        4: {"poi": "joice_campus", "roupa": "campus", "tema": _("o que cabe nesta semana")},
        5: {"poi": "joice_casa", "roupa": "chuva", "tema": _("chuva e uma pausa combinada")},
        6: {"poi": "joice_casa", "roupa": "casa", "tema": _("rever sem apagar o começo")},
        7: {"poi": "joice_passeio", "roupa": "passeio", "tema": _("conversar sem trabalhar")},
        8: {"poi": "joice_casa", "roupa": "celebracao", "tema": _("uma pequena comemoração")},
    }
    JOICE_POIS = [
        {"id": "joice_campus", "nome": _("Mesa de Joice no campus"), "lugar": "predio_projeto",
         "sub": _("térreo · mesa de criação e estudo"), "bg": "campus_sala_dia", "bg_noite": "campus_sala_noite",
         "abre": 1, "acoes": [], "icone": "estudando"},
        {"id": "joice_cafe", "nome": _("Mesa de Joice no café"), "lugar": "cafe_esquina",
         "sub": _("mesa da janela · encontro combinado"), "bg": "cafe_esquina_tarde",
         "abre": 1, "acoes": [], "icone": "cafe"},
        {"id": "joice_casa", "nome": _("Casa de Joice"), "lugar": "casa_joice",
         "sub": _("sala de estudo e criação · visita com convite"), "bg": "joice_casa_tarde",
         "abre": 1, "acoes": [], "icone": "conversando"},
        {"id": "joice_passeio", "nome": _("Passeio com Joice"), "lugar": "praca_campus",
         "sub": _("praça das palmeiras · caminhada curta"), "bg": "favor_praca_tarde",
         "abre": 1, "acoes": [], "icone": "descansando"},
    ]
    # Ponto residencial na área de casas, abaixo e à esquerda da República.
    # Coordenada conferida sobre cidade_base.png, sem endereço real.
    MAPA_LUGARES["casa_joice"] = {
        "nome": _("Casa de Joice"), "bairro": "laranjeiras", "ancora": (420, 1030),
        "largura": 190, "balao": "esquerda", "voce": "direita", "interno": None, "predio": True,
    }
    AMIGOS_DATA["joice"] = {
        "name": NOME_JOICE, "portrait": "images/characters/joice/portrait.png",
        "desc": _("Sua amiga do campus. Moda, design, estudo e conversas sem pressa."),
        "offline": [_("Pode me contar. A gente não precisa resolver tudo numa mensagem.")],
    }
    for _joice_rota in ("saude", "startup", "corporativo"):
        _joice_dados = ROUTES[_joice_rota]
        _joice_dados.setdefault("contatos_comuns", []).append("joice")
        _joice_dados["contacts_order"].append("joice")
        _joice_dados["mapa"]["pois"].extend(dict(p) for p in JOICE_POIS)
        for _joice_semana, _joice_rotina in JOICE_ROTINA.items():
            _joice_dia = _joice_dados["intermissoes"][_joice_semana]
            # A mesa do campus acolhe o primeiro encontro tardio ou uma
            # conversa fora de casa; o helper abre somente um POI por vez.
            for _joice_pid in {"joice_campus", _joice_rotina["poi"]}:
                _joice_dia.setdefault("agenda", {})[_joice_pid] = ["joice"]
            _joice_dia.setdefault("atividade", {})["joice"] = ("conversando", _joice_rotina["tema"])

init 5 python:
    JOICE_ATRIBUTOS = tuple(roupa + "_" + estado
        for roupa in ("campus", "casa", "passeio", "chuva", "celebracao")
        for estado in ("neutral", "thinking", "positive")) + ("campus_caring", "campus_laugh", "portrait")

image joice campus_neutral = "images/characters/joice/campus_neutral.png"
image joice campus_thinking = "images/characters/joice/campus_thinking.png"
image joice campus_positive = "images/characters/joice/campus_positive.png"
image joice casa_neutral = "images/characters/joice/casa_neutral.png"
image joice casa_thinking = "images/characters/joice/casa_thinking.png"
image joice casa_positive = "images/characters/joice/casa_positive.png"
image joice passeio_neutral = "images/characters/joice/passeio_neutral.png"
image joice passeio_thinking = "images/characters/joice/passeio_thinking.png"
image joice passeio_positive = "images/characters/joice/passeio_positive.png"
image joice chuva_neutral = "images/characters/joice/chuva_neutral.png"
image joice chuva_thinking = "images/characters/joice/chuva_thinking.png"
image joice chuva_positive = "images/characters/joice/chuva_positive.png"
image joice celebracao_neutral = "images/characters/joice/celebracao_neutral.png"
image joice celebracao_thinking = "images/characters/joice/celebracao_thinking.png"
image joice celebracao_positive = "images/characters/joice/celebracao_positive.png"
# O vestido vermelho do encontro (ENCONTRO_LOOKS, em data/namoro.rpy).
image joice vermelho_neutral = "images/characters/joice/vermelho_neutral.png"
image joice vermelho_thinking = "images/characters/joice/vermelho_thinking.png"
image joice vermelho_positive = "images/characters/joice/vermelho_positive.png"
# A roupa do campus sem o caderno no braço, para o encontro.
image joice campus_livre_neutral = "images/characters/joice/campus_livre_neutral.png"
image joice campus_livre_thinking = "images/characters/joice/campus_livre_thinking.png"
image joice campus_livre_positive = "images/characters/joice/campus_livre_positive.png"
image joice campus_caring = "images/characters/joice/campus_caring.png"
image joice campus_laugh = "images/characters/joice/campus_laugh.png"
# Sentada à mesa da sala de estudo (campus_sentado). A mesma arte com o rosto de cada estado.
image joice mesa_neutral = "images/characters/joice/mesa_neutral.png"
image joice mesa_thinking = "images/characters/joice/mesa_thinking.png"
image joice mesa_positive = "images/characters/joice/mesa_positive.png"
image joice mesa_caring = "images/characters/joice/mesa_caring.png"
image joice mesa_laugh = "images/characters/joice/mesa_laugh.png"
# À mesa da república, com Guto: sem a mão no rosto, olhando para quem joga.
image joice mesa_conta_neutral = "images/characters/joice/mesa_conta_neutral.png"
image joice mesa_conta_positive = "images/characters/joice/mesa_conta_positive.png"
image joice portrait = "images/characters/joice/portrait.png"
image bg joice_casa_dia = Transform("images/evolucao/joice/casa_dia.png", xysize=(1920, 1080), fit="cover")
image bg joice_casa_tarde = Transform("images/evolucao/joice/casa_tarde.png", xysize=(1920, 1080), fit="cover")
image bg joice_casa_noite = Transform("images/evolucao/joice/casa_noite.png", xysize=(1920, 1080), fit="cover")
image bg joice_casa_chuva = Transform("images/evolucao/joice/casa_chuva.png", xysize=(1920, 1080), fit="cover")

# Looks novos de Joice: casual preto no café da semana 2 e praia na praça da semana 7. A arte é a real, em
# images/evolucao/figurinos/joice_<look>_<estado>.png; não há alias para os looks que já existiam. Gestos:
# casual preto = neutral, positive, chiclete e thinking; praia = neutral, positive e thinking.
# favor_joice_roupa() continua lendo JOICE_ROTINA, então as CGs J2, J3 e J5 não mudam de roupa.
init 6 python:
    JOICE_ROUPA_ENCONTRO = {(2, "joice_cafe"): "casual_preto", (7, "joice_passeio"): "praia"}
    JOICE_LOOKS_NOVOS = {"casual_preto": ("neutral", "positive", "chiclete", "thinking"), "praia": ("neutral", "positive", "thinking")}
    # No café, a pausa antes de a conversa começar ("thinking") é o chiclete. A pose pensativa do casual preto é do encontro.
    JOICE_ESTADO_NO_LOOK = {"casual_preto": {"thinking": "chiclete"}}

    def joice_look_arquivo(look, estado):
        return "images/evolucao/figurinos/joice_%s_%s.png" % (look, estado)

    for _look, _estados in JOICE_LOOKS_NOVOS.items():
        for _estado in _estados:
            if renpy.loadable(joice_look_arquivo(_look, _estado)):
                renpy.image(("joice", _look + "_" + _estado), joice_look_arquivo(_look, _estado))

    # Um look só é usado com os três gestos carregáveis; os testes podem ligar e desligar este conjunto.
    JOICE_LOOKS_ATIVOS = set(l for l, es in JOICE_LOOKS_NOVOS.items() if all(renpy.loadable(joice_look_arquivo(l, e)) for e in es))
