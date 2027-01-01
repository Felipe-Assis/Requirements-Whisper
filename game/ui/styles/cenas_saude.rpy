# cenas_saude.rpy
# -------------------------------
# ROTA DE SAÚDE E CASA EM PROFUNDIDADE
# -------------------------------
# As cenas abrem no fundo de sempre (plano aberto) e cortam para um destes planos
# quando a conversa se junta num lugar. Montagem: tools/cenarios/planos_saude.py.
# Ideias e medidas: docs/evolucao25d/saude.md.
#
# As poses "mesa" são de quem está sentado: recorte da cabeça ao quadril, já com a
# cadeira. Só servem com um móvel na frente. As "entrevista" e "mesa" do consultório
# são quadros do tamanho da tela: mostre em cafe_lugar.

image bg sala_reunioes_tarde_equipe = "images/bg/profundidade/sala_reunioes_tarde_equipe.webp"
image bg sala_reunioes_mesa_manha = "images/bg/profundidade/sala_reunioes_mesa_manha.webp"
image bg sala_reunioes_mesa_tarde = "images/bg/profundidade/sala_reunioes_mesa_tarde.webp"
image bg sala_reunioes_mesa_noite = "images/bg/profundidade/sala_reunioes_mesa_noite.webp"
image bg escritorio_medica_mesa = "images/bg/profundidade/escritorio_medica_mesa.webp"
image bg saude_consultorio_mesa_noite = "images/bg/profundidade/saude_consultorio_mesa_noite.webp"
image bg escritorio_manha_quadro = "images/bg/profundidade/escritorio_manha_quadro.webp"
image bg escritorio_tarde_quadro = "images/bg/profundidade/escritorio_tarde_quadro.webp"
image bg escritorio_manha_bancada = "images/bg/profundidade/escritorio_manha_bancada.webp"
image bg escritorio_tarde_bancada = "images/bg/profundidade/escritorio_tarde_bancada.webp"
image bg escritorio_noite_bancada = "images/bg/profundidade/escritorio_noite_bancada.webp"
image bg escritorio_festa_bolo = "images/bg/profundidade/escritorio_festa_bolo.webp"
image bg quarto_noite_mesa = "images/bg/profundidade/quarto_noite_mesa.webp"
image bg cozinha_noite_mesa = "images/bg/profundidade/cozinha_noite_mesa.webp"
image bg transito_manha_ponto = "images/bg/profundidade/transito_manha_ponto.webp"
image bg onibus_dia = onibus_por_dentro("tarde", "dia")
image bg onibus_tarde = onibus_por_dentro("tarde")
image bg onibus_noite = onibus_por_dentro("noite")

image developer_requirements mesa neutral = "images/characters/developer_requirements/mesa_neutral.png"
image developer_requirements mesa thinking = "images/characters/developer_requirements/mesa_thinking.png"
image developer_requirements mesa positive = "images/characters/developer_requirements/mesa_positive.png"
image developer_requirements mesa enthusiastic = "images/characters/developer_requirements/mesa_positive.png"
image developer_requirements mesa serious = "images/characters/developer_requirements/mesa_serious.png"
image developer_quality mesa positive = "images/characters/developer_quality/mesa_neutral.png"
image developer_quality mesa enthusiastic = "images/characters/developer_quality/mesa_neutral.png"
image developer_quality mesa thinking = "images/characters/developer_quality/mesa_thinking.png"
image developer_quality mesa serious = "images/characters/developer_quality/mesa_serious.png"
image developer_coding mesa serious = "images/characters/developer_coding/mesa_neutral.png"
image developer_coding mesa thinking = "images/characters/developer_coding/mesa_neutral.png"
image developer_coding mesa neutral = "images/characters/developer_coding/mesa_positive.png"
image developer_coding mesa positive = "images/characters/developer_coding/mesa_positive.png"
image developer_ai mesa positive = "images/characters/developer_ai/mesa_neutral.png"
image developer_ai mesa concentrated = "images/characters/developer_ai/mesa_neutral.png"
image developer_management mesa thinking = "images/characters/developer_management/mesa_neutral.png"
image developer_project mesa thinking = "images/characters/developer_project/mesa_neutral.png"
image developer_test mesa enthusiastic = "images/characters/developer_test/mesa_neutral.png"
image developer_test mesa confident = "images/characters/developer_test/mesa_neutral.png"
image developer_security mesa serious = "images/characters/developer_security/mesa_neutral.png"

image developer_requirements entrevista enthusiastic = "images/characters/developer_requirements/entrevista_neutral.png"
image developer_requirements entrevista neutral = "images/characters/developer_requirements/entrevista_positive.png"
image developer_requirements entrevista positive = "images/characters/developer_requirements/entrevista_positive.png"
image developer_requirements entrevista thinking = "images/characters/developer_requirements/entrevista_thinking.png"
image doutora_1 mesa neutral = "images/characters/doutora_1/mesa_neutral.png"
image doutora_1 mesa positive = "images/characters/doutora_1/mesa_neutral.png"
image doutora_1 mesa serious = "images/characters/doutora_1/mesa_serious.png"
image doutora_1 mesa thinking = "images/characters/doutora_1/mesa_thinking.png"
image doutora_2 mesa neutral = "images/characters/doutora_2/mesa_neutral.png"
image doutora_2 mesa serious = "images/characters/doutora_2/mesa_serious.png"
image doutora_2 mesa positive = "images/characters/doutora_2/mesa_positive.png"

# Rafa jantando: mesa, prato e cadeira fazem parte da pose.
image npc_roommate mesa = "images/characters/npc_roommate/mesa_neutral.png"

# Chamada de vídeo da cena 14: a médica aparece na tela descida do teto, e não na sala.
image doutora_1 telao neutral = telao_chamada("doutora_1 neutral")
image doutora_1 telao serious = telao_chamada("doutora_1 serious")

init python:
    TELAO = (800, 450)

    def telao_chamada(pessoa):
        largura, altura = TELAO
        imagem = Fixed(
            Transform("bg escritorio_medica", xysize=(largura, altura), blur=5),
            Transform(pessoa, zoom=0.92, xanchor=0.5, xpos=largura // 2, ypos=24),
            xysize=TELAO)
        return Fixed(
            Solid("#3b4147", xysize=(largura + 60, 26)),
            Transform(Solid("#23282d", xysize=(largura + 28, altura + 28)), pos=(16, 20)),
            Transform(Crop((0, 0, largura, altura), imagem), pos=(30, 34)),
            Transform(Solid("#23282d", xysize=(largura + 28, 10)), pos=(16, altura + 46)),
            xysize=(largura + 60, altura + 60))

    def onibus_por_dentro(periodo, rua=None):
        """O ônibus em primeiro plano e a cidade correndo atrás dos vidros."""
        faixa = "images/bg/profundidade/onibus_cidade_%s.webp" % (rua or periodo)
        return Fixed(
            ConditionSwitch("persistent.vida_movimento", At(HBox(faixa, faixa), onibus_janela), "True", faixa),
            "images/bg/profundidade/onibus_%s.webp" % periodo,
            xysize=(1920, 1080))

    # Som de cada plano: o do lugar que ele mostra.
    RW_AUDIO_PLANOS = {
        "bg sala_reunioes_tarde_equipe": "bg sala_reunioes_tarde",
        "bg sala_reunioes_mesa_manha": "bg sala_reunioes_manha",
        "bg sala_reunioes_mesa_tarde": "bg sala_reunioes_tarde",
        "bg sala_reunioes_mesa_noite": "bg sala_reunioes_noite",
        "bg saude_consultorio_mesa_noite": "bg saude_consultorio_noite",
        "bg escritorio_medica_mesa": "bg escritorio_medica",
        "bg escritorio_manha_quadro": "bg escritorio_interior_manha_ocupado",
        "bg escritorio_manha_bancada": "bg escritorio_interior_manha_ocupado",
        "bg escritorio_tarde_quadro": "bg escritorio_interior_tarde_ocupado",
        "bg escritorio_tarde_bancada": "bg escritorio_interior_tarde_ocupado",
        "bg escritorio_noite_bancada": "bg escritorio_interior_noite",
        "bg escritorio_festa_bolo": "bg escritorio_interior_festa",
        "bg quarto_noite_mesa": "bg quarto_noite",
        "bg cozinha_noite_mesa": "bg cozinha_noite",
        "bg transito_manha_ponto": "bg transito_manha",
        "bg onibus_dia": "bg transito_tarde",
        "bg onibus_tarde": "bg transito_tarde",
        "bg onibus_noite": "bg transito_noite",
        "bg ponto_noite": "bg transito_noite",
        "bg ponto_noite_onibus": "bg transito_noite",
    }

transform onibus_janela:
    subpixel True
    xpos 0
    linear 16.0 xpos -1920
    repeat

# O ônibus da linha vem do fundo da avenida. Posição e tamanho seguem o mesmo ponto
# de fuga: (1100, 580) no fundo, parada em (500, 830).
image onibus_linha = "images/frente/transito_manha_onibus.webp"

transform onibus_longe(t=12.0):
    subpixel True
    xanchor 0.5 yanchor 1.0
    xpos 1064 ypos 595 zoom 0.046
    linear t xpos 920 ypos 655 zoom 0.231

transform onibus_para(t=1.6):
    subpixel True
    xanchor 0.5 yanchor 1.0
    easeout t xpos 500 ypos 830 zoom 0.77

# Cozinha: Rafa senta no meio do piso, sob o lustre.
transform cozinha_mesa_rafa:
    xanchor 0.5 xpos 1010
    yanchor 1.0 ypos 988
    zoom 0.7

transform onibus_parado:
    xanchor 0.5 yanchor 1.0
    xpos 500 ypos 830 zoom 0.77

# O aniversariante: aparece na porta, ao fundo, e vem até o bolo.
transform festa_porta:
    xanchor 0.5 xpos 185
    yanchor 1.0 ypos 712
    zoom 0.24

transform festa_entra(t=2.2):
    subpixel True
    xanchor 0.5 yanchor 1.0
    ease t xpos 640 ypos 1114 zoom 0.58

# Atrás da mesa do consultório, entre as médicas sentadas.
transform consulta_atras(x, z=0.56):
    xanchor 0.5 xpos x
    yanchor 1.0 ypos int(330 + 1300 * z)
    zoom z

transform telao_lugar:
    xpos 700 ypos 96

init 1 python:
    _antes_saude = set(CENARIO_FRENTE)
    for _plano in ("escritorio_medica_mesa", "saude_consultorio_mesa_noite"):
        # O fundo do consultório não traz a mesa: as telas que cobrem a cena a desenham por cima.
        frente_registra(_plano, _plano, perto=60.0, desfoque=0.0, inteiro=True)
    CENARIO_FRENTE["saude_consultorio_mesa_noite"]["atras"] = Image("images/planos/saude_consultorio_mesa_noite_atras.webp")
    for _plano in ("sala_reunioes_mesa_manha", "sala_reunioes_mesa_tarde", "sala_reunioes_mesa_noite",
                   "escritorio_manha_bancada", "escritorio_tarde_bancada", "escritorio_noite_bancada"):
        frente_registra(_plano, _plano, perto=110.0, desfoque=0.0)
    frente_registra("escritorio_festa_bolo", "escritorio_festa_bolo", perto=140.0, desfoque=0.0)
    frente_registra("quarto_noite_mesa", "quarto_noite_mesa", perto=320.0, desfoque=0.0, chega=(0.0, 0.0, 1.10))
    frente_registra("transito_manha_ponto", "transito_manha_ponto", perto=260.0, desfoque=0.0, chega=(0.0, 0.0, 1.12))
    FRENTES_SAUDE = set(CENARIO_FRENTE) - _antes_saude
    del _plano, _antes_saude

    # Área branca do quadro nos planos próximos, em pixels da tela.
    QUADRO_S14_QUADS = {n: ((122, 98), (688, 328), (688, 570), (122, 698)) for n in ("escritorio_manha_quadro", "escritorio_tarde_quadro")}

    # O ônibus pertence ao cenário.
    CAM25_NO_FUNDO = CAM25_NO_FUNDO + ("onibus_linha",)

    # Lugares de cada plano, no formato de escritorios_profundidade.rpy: x e zoom; a
    # altura dos pés sai do piso. Na bancada, quem está à esquerda está sentado
    # (pose "mesa", quadro de 720x800) e os demais ficam de pé atrás do móvel.
    _aberto = {"piso": (400, 1370), "pos": {
        "esquerda": (540, 0.66), "esquerda2": (690, 0.54), "centro": (820, 0.56), "direita2": (980, 0.52), "direita": (1120, 0.60)}}
    _quadro = {"piso": (430, 1300), "pos": {
        "esquerda": (850, 0.66), "esquerda2": (960, 0.52), "centro": (1080, 0.52), "direita2": (1280, 0.56), "direita": (1590, 0.82)}}
    _bancada = {"piso": (430, 1300), "sentado": (730, 905, 0.94), "pos": {
        "esquerda": (760, 0.76), "esquerda2": (980, 0.56), "centro": (1060, 0.54), "direita2": (1610, 0.60), "direita": (1290, 0.70)}}
    # Consultório aberto: quem está à esquerda fica na frente da mesa, perto da câmera.
    CENARIO_PLANOS["escritorio_medica"] = {"piso": (290, 1500), "pos": {
        "esquerda": (590, 0.84), "esquerda2": (740, 0.78), "centro": (960, 0.74), "direita2": (1300, 0.62), "direita": (1660, 0.70)}}
    # Cozinha: de pé no piso, entre a porta e o fogão.
    CENARIO_PLANOS["cozinha_noite_mesa"] = {"piso": (300, 1250), "pos": {
        "esquerda": (620, 0.62), "esquerda2": (740, 0.50), "centro": (960, 0.60), "direita2": (1240, 0.50), "direita": (1130, 0.62)}}
    # Festa: atrás da mesa do bolo. "centro" é o lugar do aniversariante.
    CENARIO_PLANOS["escritorio_festa_bolo"] = {"piso": (360, 1300), "pos": {
        "esquerda": (1690, 0.80), "esquerda2": (1100, 0.52), "centro": (640, 0.58), "direita2": (880, 0.52), "direita": (1390, 0.62)}}
    CENARIO_PLANOS.update({
        "escritorio_interior_manha_ocupado": _aberto, "escritorio_interior_tarde_ocupado": _aberto,
        "escritorio_interior_noite_ocupado": _aberto, "escritorio_interior_noite": _aberto,
        "escritorio_interior_vazio": _aberto, "escritorio_interior_festa": _aberto,
        "escritorio_manha_quadro": _quadro, "escritorio_tarde_quadro": _quadro,
        "escritorio_manha_bancada": _bancada, "escritorio_tarde_bancada": _bancada,
        "escritorio_noite_bancada": _bancada,
    })
    del _aberto, _quadro, _bancada

    def sa_lugar(padrao, x=None, z=None):
        """A posição usual da cena (left_zoom, right_zoom...) na perspectiva do plano que
        está na tela. Num fundo sem plano devolve a própria posição usual."""
        dados = cenario_plano()
        nome = {left_zoom: "esquerda", left_zoom_2: "esquerda2", center_zoom: "centro",
                right_zoom2: "direita2", right_zoom: "direita"}.get(padrao)
        if nome not in dados.get("pos", {}):
            return padrao
        if nome == "esquerda" and "sentado" in dados and x is None:
            return planos_pessoa(*dados["sentado"])
        usual, zoom = dados["pos"][nome]
        zoom = zoom if z is None else z
        horizonte, por_zoom = dados["piso"]
        return planos_pessoa(usual if x is None else x, int(horizonte + por_zoom * zoom), zoom)

# Sala de reuniões, à mesa: Emily conduz de pé, junto da janela; os colegas sentam em
# duas distâncias. A base fica escondida pelo tampo.
transform reuniao_de_pe:
    xanchor 0.5 xpos 560
    yanchor 0.0 ypos 176
    zoom 0.60

transform reuniao_longe:
    xanchor 0.5 xpos 600
    yanchor 1.0 ypos 712
    zoom 0.70

transform reuniao_meio:
    xanchor 0.5 xpos 960
    yanchor 1.0 ypos 706
    zoom 0.66

transform reuniao_perto:
    xanchor 0.5 xpos 1550
    yanchor 1.0 ypos 800
    zoom 0.93

# Quem pergunta com uma folha aberta (LEITURA_OPCOES) fica à direita dela. Na bancada, pose "mesa".
# Na entrevista, o quadro inteiro de Emily vem para perto, espelhado: ela olha para a folha.
transform sa_leitura_perto:
    subpixel True
    xanchor 0.5 xpos 1570
    yanchor 1.0 ypos 905
    zoom 0.94

# A dois, na bancada: Emily ouve, um pouco atrás, e o colega pergunta.
transform sa_leitura_ouve:
    subpixel True
    xanchor 0.5 xpos 1390
    yanchor 1.0 ypos 872
    zoom 0.76

transform sa_leitura_colega:
    subpixel True
    xanchor 0.5 xpos 1700
    yanchor 1.0 ypos 905
    zoom 0.94

transform sa_entrevista_perto:
    subpixel True
    xanchor 0.0 xpos -440
    yanchor 0.0 ypos -130
    zoom 1.0
    xzoom -1.25 yzoom 1.25
