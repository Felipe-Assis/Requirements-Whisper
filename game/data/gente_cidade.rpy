# A gente da cidade: encontros que continuam uma conversa anterior. Usam a agenda, a cena e a
# memória de data/convivencia.rpy; aqui ficam só os encontros novos e as ligações entre pessoas.
init 1 python:
    # "depois": só numa semana seguinte a um destes encontros. "junto": quem também está na cena.
    # "quando": nome de uma função de logic/gente_cidade.rpy que confere um fato vivido.
    GENTE_ENCONTROS = {}
    for _gc_id, _gc_cid, _gc_poi, _gc_rota, _gc_ini, _gc_fim, _gc_favor, _gc_extra, _gc_atividade in (
        ("ivo_amendoeira", "saude_npc_ivo", "favor_praca", "saude", 5, 8, "", {"depois": ("ivo_praca",)}, _("De pé perto do banco de sempre")),
        ("primos_bandejao", "st_npc_italo", "bandejao", "startup", 7, 7, "",
            {"depois": ("italo_cafe", "rayane_orla"), "junto": ("st_npc_rayane",)}, _("Na fila do almoço")),
        ("joana_sessao", "st_npc_joana", "favor_cine_foyer", "startup", 6, 8, "", {}, _("Esperando a sessão com audiodescrição")),
        ("joana_livro", "st_npc_joana", "favor_cafe_esquina", "startup", 5, 8, "", {"depois": ("joana_cafe",)}, _("Terminando um livro perto da janela")),
        ("sergio_placar", "favor_sergio", "favor_galeria_balcao", "", 5, 6, "catalogo", {"quando": "gente_placar"}, _("Consertando o placar do campeonato")),
        ("sergio_moldura", "favor_sergio", "favor_galeria_balcao", "", 4, 8, "catalogo", {}, _("Conferindo a emenda de uma moldura")),
        ("nina_titulo", "favor_nina", "favor_cine_foyer", "", 6, 8, "concurso_joice", {"depois": ("nina_cafe", "nina_cine")}, _("Escolhendo um filme pelo título")),
        ("ademar_quadro", "favor_ademar", "padaria", "", 8, 8, "cineclube", {"depois": ("ademar_galeria",)}, _("Contando onde pendurou a gravura")),
        ("nara_janela_1", "favor_nara", "favor_galeria_corredor", "", 5, 7, "portfolio", {"quando": "gente_janela_1"}, _("Contando janelas com o lápis no ar")),
        ("nara_janela_2", "favor_nara", "favor_galeria_corredor", "", 6, 7, "portfolio", {"quando": "gente_janela_2"}, _("Com um rascunho de janela na mão")),
        ("nara_janela_3", "favor_nara", "favor_galeria_corredor", "", 8, 8, "portfolio", {"quando": "gente_janela_3"}, _("Com o zine novo pronto")),
        ("academia_turma", "favor_malu", "favor_academia_recepcao", "", 6, 8, "academia",
            {"depois": ("antonio_orla", "antonio_cafe"), "quando": "gente_turma"}, _("Recebendo a turma antes da aula")),
        ("rafa_padaria", "npc_roommate", "padaria", "", 4, 8, "", {}, _("No balcão, contando moedas")),
        ("ademar_padaria", "favor_ademar", "padaria", "", 6, 8, "cineclube", {}, _("Tomando o café de todo dia")),
        ("dora_padaria", "favor_dora", "padaria", "", 6, 8, "varal_chuva", {}, _("De passagem, com um pão de queijo na mão")),
    ):
        GENTE_ENCONTROS[_gc_id] = dict({
            "id": _gc_id, "cid": _gc_cid, "poi": _gc_poi, "rota": _gc_rota,
            "semana_min": _gc_ini, "semana_max": _gc_fim, "favor": _gc_favor, "etapa": None,
            "label": "convivencia_" + _gc_id, "atividade": _gc_atividade, "gente": True,
        }, **_gc_extra)

    # Quem retoma uma conversa, ou depende de um fato recente, vem antes de quem ainda não foi visto: a pessoa fica num lugar só, e
    # sem esta ordem a continuação esperaria todos os outros passeios dela acabarem.
    CONVIVENCIA_ENCONTROS = dict(
        [(i, e) for i, e in GENTE_ENCONTROS.items() if "depois" in e or "quando" in e]
        + [(i, e) for i, e in CONVIVENCIA_ENCONTROS.items()]
        + [(i, e) for i, e in GENTE_ENCONTROS.items() if "depois" not in e and "quando" not in e])

    # Janelas que o jogador pode oferecer a Nara: (como ele diz, como ela escreve no zine).
    GENTE_JANELAS = {
        "quarto": (_("A do meu quarto, de noite"), _("Janela de quem perdeu o sono")),
        "onibus": (_("A do ônibus, na chuva"), _("Janela que anda")),
        "trabalho": (_("A do trabalho, quando todo mundo já foi"), _("Janela das oito da noite")),
    }

    # Quem veste a camisa do Trilhos em data/gente_imagens.rpy.
    GENTE_UNIFORMES = {
        "favor_nina": "gente_nina", "favor_malu": "gente_antonio", "npc_roommate": "gente_rafa", "joice": "gente_joice",
        "st_npc_italo": "gente_italo", "st_npc_rayane": "gente_rayane", "developer_test": "gente_cesar", "co_dev": "gente_kaua",
    }

    # Encontros no caminho: (quem, meio, bairros em que cabe, rota, última semana). Uma pessoa por linha.
    GENTE_CAMINHO = {
        "sergio": ("favor_sergio", "onibus", (), "", 6),
        "ademar": ("favor_ademar", "onibus", (), "", 8),
        "italo": ("st_npc_italo", "onibus", ("cidade_universitaria",), "startup", 8),
        "nara": ("favor_nara", "metro", (), "", 8),
        "renato": ("copa_renato", "metro", (), "", 8),
        "tomas": ("copa_tomas", "metro", (), "", 8),
        "nair": ("favor_nair", "calcada", ("centro", "laranjeiras"), "", 8),
        "dora": ("favor_dora", "calcada", (), "", 8),
        "iara": ("favor_iara", "calcada", ("botafogo", "laranjeiras", "centro"), "", 8),
    }
    # No máximo por partida; os outros ficam para uma próxima.
    GENTE_CAMINHO_LIMITE = 5

    # Nina fora do concurso: a roupa de sair no cineclube, esta em todos os outros lugares.
    NINA_DIA_A_DIA = "alternativo_"
    # O retrato da caixa acompanha a roupa quando ela fala fora do quadro: (começo do nome do fundo, retrato).
    NINA_RETRATOS = (("gente_campo", "images/evolucao/gente/nina_goleira_portrait.png"), ("favor_cine", "images/evolucao/gente/nina_cinema_portrait.png"))

init 4 python:
    MAPA_LUGARES["padaria"] = {"nome": _("Padaria da esquina"), "rotulo": _("Padaria"), "bairro": "laranjeiras", "ancora": (340, 860),
        "largura": 190, "balao": "acima", "voce": "esquerda", "interno": None, "predio": True}
    for _gc_rota in ("saude", "startup", "corporativo"):
        ROUTES[_gc_rota]["mapa"]["pois"].append({"id": "padaria", "nome": _("Padaria da esquina"), "lugar": "padaria",
            "sub": _("balcão, mesas e pão quente"), "bg": "gente_padaria_salao_dia", "bg_noite": "gente_padaria_salao_noite",
            "abre": 1, "acoes": [], "icone": "cafe"})

image gente_detalhe = Null()

# Atendente, gente na outra calçada e vapor. Com o movimento desligado, fica o quadro parado.
transform gente_passa_na_porta:
    xpos -180
    linear 8.0 xpos 350
    pause 7.0
    repeat

transform gente_vapor_sobe:
    subpixel True
    alpha 0.75 yoffset 0
    linear 2.6 alpha 0.35 yoffset -20
    linear 0.8 alpha 0.75 yoffset 0
    repeat

# A bola passa por quatro pontos (x, y, zoom); os tempos são de cada trecho.
transform gente_bola_rola(a, b, c, d, tb, tc, td):
    subpixel True
    xanchor 0.5 yanchor 1.0
    xpos a[0] ypos a[1] zoom a[2]
    easeout tb xpos b[0] ypos b[1] zoom b[2]
    linear tc xpos c[0] ypos c[1] zoom c[2]
    easein td xpos d[0] ypos d[1] zoom d[2]

transform gente_agua_onda:
    subpixel True
    xanchor 0.5 xpos 960 ypos 555 xzoom 1.02 alpha 0.55
    ease 3.2 yoffset 5 xoffset 8
    ease 3.2 yoffset 0 xoffset -8
    repeat

image gente_atendente_vivo:
    "gente_atendente_1"
    pause 5.0
    "gente_atendente_2" with Dissolve(0.3)
    pause 3.0
    "gente_atendente_1" with Dissolve(0.3)
    repeat

image gente_corrida_viva:
    "gente_corrida_1"
    pause 0.24
    "gente_corrida_2"
    pause 0.24
    "gente_corrida_3"
    pause 0.24
    repeat

init 3 python:
    def gente_padaria_quadro(luz):
        def monta(atendente, *passantes):
            return Fixed("bg gente_padaria_" + luz,
                Fixed(*passantes, pos=(470, 0), xysize=(340, 535)) if passantes else Null(),
                Transform(atendente, anchor=(0.5, 1.0), pos=(1350, 447)), xysize=(1920, 1080))
        porta = Transform(Fixed(At(Transform("gente_passantes", yanchor=1.0, ypos=535), gente_passa_na_porta),
            xysize=(340, 535)), crop=(0, 0, 340, 535))
        return ConditionSwitch("persistent.vida_movimento", monta("gente_atendente_vivo", porta), "True", monta("gente_atendente_1"))

    renpy.image("bg gente_padaria_salao_dia", gente_padaria_quadro("tarde"))
    renpy.image("bg gente_padaria_salao_noite", gente_padaria_quadro("noite"))

    LUGAR_TITULOS.update({
        "padaria": (_("Padaria da esquina"), _("Laranjeiras")),
        "campo": (_("Campo do Aterro"), _("Beira da baía")),
    })

init 12 python hide:
    SOMBRA_PLANOS["gente_padaria_salao_dia"] = SOMBRA_PLANOS["gente_padaria_tarde"]
    SOMBRA_PLANOS["gente_padaria_salao_noite"] = SOMBRA_PLANOS["gente_padaria_noite"]

# Depois de audio_local.rpy (init 20), que lê o manifesto.
init 26 python hide:
    for plano in ("tarde", "noite", "mesa", "balcao"):
        RW_AUDIO["bindings"]["bg gente_padaria_" + plano]["ambience"] = RW_AUDIO_ASSETS["ambience"]["padaria"]
    for luz in ("dia", "noite"):
        RW_AUDIO["bindings"]["bg gente_padaria_salao_" + luz] = dict(
            RW_AUDIO["bindings"]["bg cafe_esquina_tarde"], ambience=RW_AUDIO_ASSETS["ambience"]["padaria"])
    for plano in ("chegada", "beira", "gol", "mar"):
        RW_AUDIO["bindings"]["bg gente_campo_" + plano] = dict(
            RW_AUDIO["bindings"]["bg aterro_parque_tarde"], ambience=RW_AUDIO_ASSETS["ambience"]["campo_sabado"])
    for meio in ("onibus", "metro"):
        musica, ambiente = CIDADE_SONS[meio]
        RW_AUDIO["bindings"]["bg gente_" + meio] = {"music": RW_AUDIO_ASSETS["music"][musica],
            "ambience": RW_AUDIO_ASSETS["ambience"][ambiente], "route_music": {}, "layers": []}

init 3 python:
    G2_PISOS_PASSEIO.update({"bandejao_universitario": (465, 1050), "favor_academia_recepcao": (385, 1400), "gente_padaria": (340, 1340)})
    G2_PASSEIOS.update({
        "ivo_amendoeira": (1500, 0.58, ((0.72, 0.36, 1.06), (0.80, 0.16, 1.10), (0.74, 0.30, 1.12))),
        "primos_bandejao": (1700, 0.60, ((0.74, 0.38, 1.05), (0.80, 0.32, 1.13), (0.72, 0.40, 1.05))),
        "joana_sessao": (1180, 0.58, ((0.60, 0.42, 1.06), (0.62, 0.34, 1.14), (0.84, 0.30, 1.10))),
        "joana_livro": (900, 0.70, ((0.47, 0.32, 1.05), (0.47, 0.26, 1.14), (0.76, 0.36, 1.10))),
        "sergio_placar": (860, 0.72, ((0.45, 0.35, 1.06), (0.62, 0.50, 1.14), (0.45, 0.28, 1.12))),
        "sergio_moldura": (860, 0.72, ((0.45, 0.35, 1.06), (0.45, 0.26, 1.14), (0.55, 0.40, 1.06))),
        "nina_titulo": (1480, 0.62, ((0.74, 0.44, 1.07), (0.80, 0.32, 1.12), (0.72, 0.36, 1.12))),
        "ademar_quadro": (580, 0.50, ((0.32, 0.40, 1.05), (0.28, 0.32, 1.13), (0.32, 0.40, 1.05))),
        "nara_janela_1": (1660, 0.58, ((0.78, 0.32, 1.06), (0.84, 0.26, 1.12), (0.80, 0.26, 1.14))),
        "nara_janela_2": (1700, 0.58, ((0.76, 0.32, 1.05), (0.78, 0.30, 1.10), (0.80, 0.26, 1.14))),
        "nara_janela_3": (1660, 0.62, ((0.78, 0.32, 1.06), (0.80, 0.28, 1.14), (0.78, 0.36, 1.06))),
        "rafa_padaria": (820, 0.50, ((0.44, 0.40, 1.05), (0.42, 0.32, 1.13), (0.44, 0.40, 1.05))),
        "ademar_padaria": (580, 0.50, ((0.32, 0.40, 1.05), (0.28, 0.32, 1.13), (0.32, 0.40, 1.05))),
        "dora_padaria": (820, 0.50, ((0.44, 0.40, 1.05), (0.42, 0.32, 1.13), (0.44, 0.40, 1.05))),
        "academia_turma": (1000, 0.52, ((0.54, 0.44, 1.05), (0.50, 0.38, 1.10), (0.56, 0.42, 1.04))),
    })
    # Horizonte e chão dos planos do campo.
    G2_ABERTOS.update({"gente_campo_chegada": (500, 900), "gente_campo_beira": (515, 800),
                       "gente_campo_gol": (520, 967), "gente_campo_mar": (500, 1440)})
    for _gc_plano in ("gente_campo_chegada", "gente_campo_beira", "gente_campo_gol", "gente_campo_mar"):
        CENARIO_PLANOS.setdefault(_gc_plano, {"piso": G2_ABERTOS[_gc_plano], "pos": {}})
