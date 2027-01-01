# vida_viagens.rpy
# -------------------------------
# O QUE SE MEXE EM CADA QUADRO DA VIAGEM
# -------------------------------
# Cada arte que im_preparar_variante pode sortear e que não está viva por VIDA_LUGARES entra aqui, com os efeitos
# de RwVivo. Medidas em 1600x900 da tela da viagem: nas artes 3:2 (bg/) ela mostra o alto do desenho e corta só o pé.
# Máscaras e ruas em tools/movimento/viagens.py. game/tests/viagens.rpy reprova arte nova que fique parada.
init 895 python:
    def _rw_viagem(arte, mapa, *luzes, folha=None, alca=None, agua=None, rua=None, ceu=None, pontos=()):
        """folha, alca, agua e ceu: o recorte (x, y, largura, altura) onde cada um acontece.
        rua: (x, y da fuga, quanto da distância até ela passa por segundo, segundos de cada passada, recorte, nome da arte limpa)."""
        arquivo, mapa = "images/" + arte, "images/movimento/vivo_viagem_" + mapa
        corte, lista = {"corte": (0., .84375) if arte.startswith("bg/") else (0., 1.)}, []
        if ceu:
            lista.append(("vista", ceu, (arquivo, "images/movimento/mov_nuvens.webp"), dict(corte, vao0=(0.,) * 4, vao1=(0.,) * 4, bases=(0.,) * 4)))
        if rua:
            lista.append(("corre", rua[4], ("images/movimento/vivo_viagem_%s.webp" % rua[5], mapa + ".webp"), {"feixe": tuple(map(float, rua[:4]))}))
        if agua:
            lista.append(("terraco", agua, (arquivo, mapa + "_agua.webp"), corte))
        for onde in (folha, alca):
            if onde:
                lista.append(("copa", onde, (arquivo, mapa + ".webp"), dict(corte, pano=(.0023, .0026))))
        lista += [("cidade", (x - rx, y - ry, 2 * rx, 2 * ry), (arquivo,), corte) for x, y, rx, ry in pontos]
        RW_VIVOS["viagem/" + arte] = lista + list(luzes)
        # A mesma arte com sol baixo (tools/cenarios/poente.py) é o mesmo desenho: as máscaras servem.
        dourada = im_arte_dourada(arte)
        if arte != dourada and renpy.loadable("images/" + dourada):
            _rw_viagem(dourada, mapa[len("images/movimento/vivo_viagem_"):], *luzes, folha=folha, alca=alca, agua=agua, rua=rua, ceu=ceu, pontos=pontos)

    _rw_antigas = "evolucao/jogabilidade/transicoes/"

    # ---- por dentro: a rua corre, a alça balança; gente, banco e barra ficam
    for _arte, _rua, _mapa in (("onibus_dia", "", ""), ("onibus", "_tarde", ""), ("onibus_noite", "_noite", "_noite")):
        _rw_viagem("bg/transicao_%s.png" % _arte, "onibus_dentro" + _mapa, alca=(850, 50, 750, 300),
            rua=(1140, 448, .30, 1.4, (0, 0, 1600, 660), "onibus_dentro_rua" + _rua))
    _rw_viagem("bg/transicao_metro.png", "metro_dentro", alca=(280, 110, 1040, 300), rua=(800, 505, .55, 1.2, (0, 210, 1600, 360), "metro_dentro_rua"))
    _rw_viagem(_rw_antigas + "metro_noite_vagao.png", "metro_cidade", alca=(590, 0, 810, 250), rua=(-700, 430, .10, 3.0, (0, 165, 1600, 290), "metro_cidade_rua"))
    _rw_viagem("cidade/metro_vagao_cheio.webp", "vagao_cheio", alca=(610, 20, 340, 200), rua=(250, 370, .55, 1.2, (820, 0, 780, 420), "vagao_cheio_rua"))
    _rw_viagem("cidade/metro_vagao_noite.webp", "vagao_noite", alca=(370, 10, 1080, 240), rua=(1015, 310, .16, 2.6, (60, 180, 1540, 240), "vagao_noite_rua"))
    _rw_viagem("cidade/onibus_em_pe_manha.webp", "onibus_em_pe", alca=(545, 0, 515, 160), rua=(-165, 280, .18, 1.6, (440, 0, 1160, 870), "onibus_em_pe_rua"))

    # A plataforma e a cabine cheias só tinham a luz da sala, devagar demais para uma viagem de segundos.
    RW_VIVOS["viagem/cidade/metro_plataforma_cheia.webp"] = [rw_claridade(onde, (.34, .32, .24)) for onde in ((-10, 370, 160, 140), (180, 370, 170, 140))] + [
        rw_claridade((380, 440, 460, 340), (.16, .18, .22))]
    RW_VIVOS["viagem/cidade/torre_elevador.webp"] = [rw_claridade((640, 380, 430, 400), (.24, .20, .11)), rw_claridade((500, 90, 620, 330), (.12, .14, .16))]
    RW_VIVOS["viagem/cidade/torre_elevador_poente.webp"] = [rw_claridade((560, 380, 600, 430), (.36, .22, .07)), rw_claridade((500, 90, 620, 330), (.20, .14, .08))]

    # ---- na rua e no campus, de dia
    _rw_viagem("bg/transicao_calcada.png", "calcada", folha=(200, 0, 1400, 800))
    _rw_viagem("bg/transicao_campus.png", "campus", folha=(0, 0, 1600, 880), agua=(355, 460, 325, 85), ceu=(0, 0, 1600, 470))
    _rw_viagem(_rw_antigas + "onibus_dia_azul.png", "onibus_azul", folha=(0, 0, 1600, 700), ceu=(330, 0, 1270, 160))
    _rw_viagem(_rw_antigas + "metro_dia_plataforma.png", "metro_dia", folha=(0, 0, 1600, 530), ceu=(1380, 20, 220, 210))
    _rw_viagem("cidade/calcada_manha.webp", "calcada_manha", folha=(0, 0, 1600, 620))
    _rw_viagem("cidade/calcada_centro_tarde.webp", "centro", folha=(0, 0, 1600, 660))
    _rw_viagem("cidade/calcada_chuva.webp", "calcada_chuva", folha=(0, 0, 1600, 690))
    _rw_viagem("cidade/campus_manha.webp", "campus_manha", folha=(0, 0, 1600, 760), agua=(330, 360, 320, 80), ceu=(330, 0, 1270, 300))
    _rw_viagem("cidade/campus_chuva.webp", "campus_chuva", folha=(0, 0, 1600, 760), agua=(335, 380, 400, 80))
    _rw_viagem("cidade/metro_entrada_manha.webp", "metro_entrada", folha=(0, 0, 1600, 690))
    _rw_viagem("cidade/metro_entrada_chuva.webp", "metro_chuva", folha=(0, 0, 1600, 690))
    _rw_viagem("cidade/onibus_ponto_manha.webp", "ponto", folha=(0, 0, 1600, 760))
    _rw_viagem("cidade/onibus_ponto_chuva.webp", "ponto_chuva", folha=(0, 0, 1600, 760))
    _rw_viagem("cidade/transito_ponte_manha.webp", "ponte", folha=(0, 0, 480, 360), agua=(955, 340, 645, 100), ceu=(400, 0, 1200, 320))

    # ---- as fachadas com gente: só na história, dentro do passeio de RwRua
    _rw_viagem("cidade/predio_tarde_gente.webp", "predio", folha=(0, 0, 1600, 900), ceu=(0, 0, 330, 330))
    _rw_viagem("cidade/republica_tarde_gente.webp", "republica", folha=(0, 0, 1600, 790), ceu=(0, 0, 700, 300))
    _rw_viagem("cidade/aceleradora_gente.webp", "aceleradora", folha=(0, 0, 1360, 570), ceu=(0, 0, 1600, 300))
    _rw_viagem("cidade/bandejao_gente.webp", "bandejao", folha=(0, 0, 1600, 630), ceu=(700, 0, 900, 230))

    # ---- na rua e no campus, à noite: a janela que apaga e a luz do poste no chão
    _rw_viagem("bg/transicao_calcada_noite.png", "calcada",
        rw_claridade((130, 590, 1010, 270), (.26, .16, .05)), rw_claridade((1180, 90, 260, 260), (.16, .10, .03)), folha=(200, 0, 1400, 800),
        pontos=((600, 131, 18, 18), (603, 404, 18, 18), (676, 205, 8, 28), (676, 310, 10, 28), (678, 421, 8, 20), (747, 378, 5, 14), (1546, 341, 7, 7), (1580, 341, 6, 7)))
    _rw_viagem("bg/transicao_campus_noite.png", "campus",
        rw_claridade((60, 270, 130, 130), (.28, .20, .08)), rw_claridade((1440, 250, 170, 160), (.28, .20, .08)), folha=(0, 0, 1600, 880), agua=(355, 460, 325, 85),
        pontos=((907, 405, 21, 9), (888, 436, 19, 9), (852, 481, 15, 9), (950, 344, 15, 10), (1090, 408, 12, 22), (1226, 332, 24, 34), (1335, 262, 11, 24)))
    _rw_viagem(_rw_antigas + "onibus_noite_vermelho.png", "onibus_vermelho",
        rw_claridade((1010, 610, 110, 210), (.55, .10, .05)), rw_claridade((1250, 610, 110, 200), (.55, .10, .05)),
        rw_claridade((90, 560, 160, 210), (.34, .21, .07)), rw_claridade((340, 580, 200, 170), (.26, .16, .05)), rw_claridade((1390, 600, 150, 160), (.28, .17, .05)),
        folha=(0, 0, 1600, 620),
        pontos=((944, 71, 21, 17), (942, 112, 22, 18), (942, 156, 22, 18), (1017, 56, 13, 13), (1018, 100, 13, 12), (733, 165, 8, 9), (781, 168, 9, 9), (793, 197, 23, 9), (605, 217, 10, 8), (606, 244, 10, 8)))
    _rw_viagem("cidade/calcada_noite.webp", "calcada_noite",
        rw_claridade((390, 250, 330, 180), (.20, .12, .04)), rw_claridade((1260, 60, 320, 230), (.16, .10, .03)), folha=(0, 0, 1600, 640),
        pontos=((832, 124, 18, 14), (887, 224, 13, 25), (730, 65, 11, 26), (1526, 307, 7, 7), (1586, 259, 8, 9)))
    _rw_viagem("cidade/campus_noite.webp", "campus_noite",
        rw_claridade((420, 540, 620, 250), (.20, .14, .05)), rw_claridade((880, 560, 320, 200), (.14, .10, .03)), folha=(0, 0, 1600, 760), agua=(335, 370, 250, 80),
        pontos=((854, 302, 22, 8), (822, 334, 20, 10), (1220, 250, 14, 30), (1290, 205, 12, 28), (1380, 170, 10, 28), (1470, 118, 10, 32)))
    _rw_viagem("cidade/onibus_ponto_noite.webp", "ponto_noite",
        rw_claridade((60, 430, 480, 190), (.24, .16, .06)), folha=(0, 0, 1600, 760),
        pontos=((561, 158, 15, 34), (629, 152, 17, 44), (720, 170, 20, 38), (508, 315, 14, 44), (211, 186, 11, 13), (211, 255, 11, 10)))
    _rw_viagem("cidade/transito_ponte_noite.webp", "ponte_noite", folha=(0, 0, 480, 360), agua=(955, 340, 645, 100),
        pontos=((300, 255, 13, 15), (355, 280, 13, 15), (245, 226, 11, 13), (820, 330, 15, 9), (1010, 322, 13, 9), (630, 330, 13, 9), (700, 325, 13, 9)))

    # ---- a escada do casarão: a folha nas janelas e a luz que passa no degrau
    for _arte, _cor in (("_dia", (.22, .20, .13)), ("", (.30, .17, .06)), ("_noite", (.24, .14, .05))):
        _rw_viagem("bg/transicao_escada%s.png" % _arte, "escada",
            rw_claridade((860, 390, 560, 420), _cor), rw_claridade((120, 620, 320, 250), _cor),
            *([rw_claridade((1290, 20, 310, 400), (.26, .15, .05))] if _arte != "_dia" else []), folha=(0, 0, 1330, 740))

    # ---- o saguão: o de dia é o plano da história, 83 pontos mais baixo
    _rw_viagem("bg/transicao_elevador.png", "elevador", rw_facho((60, 113, 1140, 787), 230, 900, 330, .75), rw_claridade((1150, 628, 250, 272), (.11, .066, .026)),
        folha=(0, 200, 900, 330), ceu=(0, 0, 480, 508))
    _rw_viagem("bg/transicao_elevador_noite.png", "elevador",
        rw_claridade((1150, 628, 330, 272), (.30, .18, .07)), rw_claridade((280, 640, 800, 260), (.13, .10, .06)), folha=(0, 200, 900, 330),
        pontos=((250, 242, 9, 9), (252, 295, 9, 9), (319, 287, 19, 11), (326, 323, 17, 10), (384, 281, 11, 9), (740, 320, 15, 17), (710, 314, 9, 10), (846, 326, 11, 9), (90, 129, 8, 10)))

# Os planos de rua da cidade guardam a arte em "parado" e a passeiam. Viva aqui, ela vive também nas cenas da história.
init 911 python hide:
    for pid in CIDADE_PLANOS:
        chave, rua = "viagem/cidade/%s.webp" % pid, renpy.get_registered_image("bg cidade_" + pid)
        if chave in RW_VIVOS:
            rua = next((d for d in getattr(rua, "children", [rua]) if isinstance(d, RwRua)), None)
            if rua:
                viva, dourada = RwVivo(chave, rua.parado), "viagem/cidade/%s_poente.webp" % pid
                rua.parado = ConditionSwitch("sol_baixo() or time_period() == 'noite'", RwVivo(dourada, rua.parado), "True", viva) if dourada in RW_VIVOS else viva
