# Recortes em 1600 × 900, como em movimento_ambientes. O eixo vai da abertura
# da janela à projeção no chão ou na parede oposta, atrás das pessoas.
init 890 python:
    def rw_facho(onde, origem, destino, largura, forca=1.0):
        return ("facho", onde, (), {"feixe": (float(origem), float(destino), float(largura), forca),
                                    "densidade": 205.0 if renpy.emscripten else 142.0})

    def rw_claridade(onde, cor):
        return ("claridade", onde, (), {"cor": cor})

    def rw_luz_local(nomes, arte, *efeitos, so_dia=False):
        arquivo = "images/" + arte
        lista = list(efeitos)
        nome = nomes.split()[0]
        corte = (.078125, .84375) if nome in _rw_3x2 else (0., 1.)
        if nome in _rw_janelas:
            vidro, piso = _rw_janelas[nome]
            lista.insert(0, ("vista", vidro, (arquivo, "images/movimento/mov_nuvens.webp"), {"corte": corte}))
            if piso:
                lista.insert(1, ("projecao", piso, (arquivo,), {"corte": corte, "pano": (vidro[0] + vidro[2] * .5, 0.)}))
        for x, y, rx, ry in _rw_noite.get(nome, ()):
            lista.append(("cidade", (x - rx, y - ry, 2 * rx, 2 * ry), (arquivo,), {"corte": corte}))
        RW_VIVOS[arquivo] = lista
        for nome in nomes.split():
            if so_dia:
                original = renpy.get_registered_image("bg " + nome)
                renpy.image("bg " + nome, ConditionSwitch("time_period() == 'noite' or sol_baixo()", original,
                    "True", RwVivo(arquivo, original)))
            else:
                RW_VIVOS_FUNDOS[nome] = arquivo

    # Janela e projeção, em coordenadas do plano, sem o móvel da frente.
    _rw_3x2 = {"cozinha_noite", "favor_republica_cozinha", "favor_republica_cozinha_noite",
        "sala_arquivo_tarde", "cafe_esquina_manha", "cafe_esquina_tarde", "cafe_esquina_noite",
        "sala_reunioes_manha", "sala_reunioes_tarde"}
    _rw_janelas = {
        "escritorio_medica_mesa": ((967, 125, 440, 316), (320, 349, 225, 216)),
        "escritorio_medica": ((1055, 207, 320, 260), (410, 396, 220, 85)),
        "escritorio_interior_tarde": ((468, 28, 1110, 401), (164, 463, 833, 437)),
        "startup_coworking_chegada": ((978, 0, 622, 465), (0, 481, 1450, 419)),
        "startup_coworking_parede": ((1020, 25, 580, 421), (542, 525, 1058, 375)),
        "casarao_reuniao_mesa": ((1268, 0, 332, 524), (0, 305, 835, 352)),
        "casarao_reuniao_dia": ((1296, 0, 249, 455), (1110, 542, 490, 358)),
        "campus_sala_dia": ((0, 0, 635, 408), (15, 508, 960, 392)),
        "central_atendimento_baia": ((965, 0, 635, 340), (470, 456, 462, 444)),
        "torre_reuniao_mesa": ((655, 0, 945, 427), (0, 190, 532, 355)),
        "torre_reuniao_dia": ((1137, 0, 463, 470), None),
        "torre_reuniao_ilha": ((910, 0, 690, 427), (0, 561, 975, 339)),
        "compasso_escritorio_janela_manha": ((0, 0, 893, 411), (0, 428, 810, 472)),
        "compasso_escritorio_chegada": ((520, 0, 1080, 354), (657, 422, 913, 352)),
        "favor_republica_cozinha": ((0, 45, 327, 420), (245, 511, 612, 389)),
        "demo_day_coxia": ((0, 92, 824, 344), (376, 410, 544, 445)),
        "sala_arquivo_mesa": ((1278, 0, 322, 385), (1022, 445, 442, 455)),
        "sala_arquivo_tarde": ((1164, 0, 436, 338), (172, 544, 622, 356)),
        "laboratorio_dia_ativo": ((1035, 0, 565, 380), (592, 474, 825, 363)),
    }
    for _nome in ("bandejao_universitario_tarde", "bandejao_universitario_tarde_ocupado"):
        _rw_janelas[_nome] = ((405, 251, 540, 145), (0, 455, 467, 445))
    for _hora in ("manha", "tarde"):
        _rw_janelas["escritorio_%s_bancada" % _hora] = ((943, 18, 657, 487), (256, 476, 903, 424))
        _rw_janelas["escritorio_%s_quadro" % _hora] = ((1120, 76, 480, 381), (729, 476, 583, 424))
        _rw_janelas["sala_reunioes_mesa_" + _hora] = ((92, 144, 352, 303), (585, 347, 424, 253))
        _rw_janelas["sala_reunioes_" + _hora] = ((981, 47, 415, 320), None)
        _rw_janelas["compasso_escritorio_quadro_" + _hora] = ((808, 0, 792, 362), None)
        _rw_janelas["cafe_esquina_" + _hora] = ((686, 0, 914, 452), (390, 652, 993, 248))
    # Centro e raios de cada janela acesa, medidos na pintura. Não incluem
    # o poste do laboratório, o Cristo no alto do morro ou o varal da cozinha.
    _rw_noite = {
        "campus_sala_noite": [(298, 306, 12, 16), (418, 310, 8, 17), (462, 310, 7, 14)],
        "cozinha_noite_mesa": [(1289, 345, 4, 6), (1348, 332, 5, 6), (1459, 326, 5, 6)],
        "favor_republica_cozinha_noite": [(75, 272, 3, 5), (117, 302, 3, 4), (211, 295, 3, 4)],
        "cozinha_risoto_noite": [(73, 177, 3, 4), (162, 187, 3, 4), (276, 182, 3, 4)],
        "quarto_noite_mesa": [(1351, 330, 6, 8), (1468, 363, 7, 11), (1533, 388, 11, 15)],
        "laboratorio_noite_ativo": [(1424, 310, 5, 9), (1438, 310, 4, 9), (1527, 347, 5, 13)],
        "compasso_escritorio_janela_noite": [(112, 359, 6, 8), (195, 369, 7, 8), (267, 363, 6, 13)],
        "compasso_escritorio_telas_noite": [(1064, 336, 7, 7), (1161, 263, 3, 3), (1281, 320, 6, 7)],
        "escritorio_noite_bancada": [(1266, 365, 4, 7), (1382, 342, 4, 7), (1408, 340, 4, 7)],
        "cafe_esquina_noite": [(807, 273, 7, 12), (1384, 278, 6, 10), (1571, 258, 9, 14)],
    }

    # Na Saúde o sol cruza a sala da direita para a esquerda. Na mesa de
    # reunião a câmera dá a volta e a janela passa para o outro lado.
    rw_luz_local("escritorio_medica_mesa", "bg/profundidade/escritorio_medica_mesa.webp",
        rw_facho((125, 80, 1260, 620), 1160, 270, 360))
    rw_luz_local("escritorio_medica", "evolucao/interiores/saude_consultorio_dia.png",
        rw_facho((180, 130, 1280, 560), 1260, 345, 332))
    for _hora in ("manha", "tarde"):
        _nome = "sala_reunioes_" + _hora
        rw_luz_local(_nome, "bg/%s.png" % _nome, rw_facho((180, 20, 1290, 717), 1252, 350, 312))
        rw_luz_local("compasso_escritorio_quadro_" + _hora, "planos/compasso_quadro_%s_fundo.webp" % _hora,
            rw_claridade((1130, 390, 410, 275), (.026, .061, .145)))
        for _plano, _facho in (
            ("escritorio_%s_bancada", rw_facho((310, 90, 1290, 740), 1480, 510, 428)),
            ("escritorio_%s_quadro", rw_facho((540, 100, 1060, 690), 1460, 725, 330)),
            ("sala_reunioes_mesa_%s", rw_facho((40, 110, 1130, 635), 185, 1020, 305))):
            _plano = _plano % _hora
            rw_luz_local(_plano, "bg/profundidade/%s.webp" % _plano, _facho)
    rw_luz_local("escritorio_interior_tarde", "bg/planos/escritorio_chegada_fundo.webp",
        rw_facho((130, 80, 1470, 820), 1390, 350, 470))

    # Casarão e campus. A parede envidraçada também devolve luz para o corredor.
    rw_luz_local("startup_coworking_chegada", "planos/startup_chegada_fundo.webp",
        rw_facho((260, 0, 1340, 810), 1510, 460, 390))
    rw_luz_local("startup_coworking_parede", "planos/startup_parede_fundo.webp",
        rw_facho((510, 15, 1090, 820), 1470, 675, 310),
        rw_claridade((0, 60, 540, 655), (.054, .042, .026)))
    rw_luz_local("casarao_reuniao_mesa", "planos/casarao_mesa_fundo.webp",
        rw_facho((0, 60, 1600, 800), 1430, 195, 395))
    rw_luz_local("casarao_reuniao_quadro", "planos/casarao_quadro_fundo.webp",
        rw_facho((510, 175, 1090, 725), 1490, 645, 290))
    rw_luz_local("demo_day_coxia", "planos/demoday_coxia_fundo_dia.png",
        rw_facho((50, 45, 990, 825), 210, 885, 360), so_dia=True)
    rw_luz_local("campus_sala_dia campus_sala_estudo", "evolucao/campus/planos/sala_dia_fundo.webp",
        rw_facho((0, 45, 1230, 840), 155, 1050, 415))
    rw_luz_local("campus_sala_noite", "evolucao/campus/planos/sala_noite_fundo.webp",
        rw_claridade((145, 190, 410, 245), (.056, .033, .012)))
    for _nome in ("bandejao_universitario_tarde", "bandejao_universitario_tarde_ocupado"):
        rw_luz_local(_nome, "bg/%s.png" % _nome,
            rw_facho((0, 70, 760, 830), 20, 570, 275),
            rw_claridade((630, 474, 900, 340), (.058, .048, .032)))

    # Torre e central. Quem está sentado fica em outro plano, entre o sol e a mesa.
    rw_luz_local("central_atendimento_baia", "planos/central_baia_fundo.webp",
        rw_facho((320, 65, 1280, 695), 1390, 460, 325))
    rw_luz_local("sala_arquivo_mesa", "planos/arquivo_mesa_fundo_dia.png",
        rw_facho((820, 50, 780, 850), 1570, 1030, 225), so_dia=True)
    rw_luz_local("sala_arquivo_tarde", "bg/sala_arquivo_dia.png",
        rw_facho((240, 30, 1360, 820), 1490, 425, 335), so_dia=True)
    rw_luz_local("torre_reuniao_mesa", "bg/profundidade/torre_reuniao_mesa.webp",
        rw_facho((0, 80, 1380, 735), 1240, 60, 455))
    rw_luz_local("torre_reuniao_ilha", "planos/torre_ilha_fundo.webp",
        rw_facho((0, 95, 1600, 785), 1440, 235, 445))
    rw_luz_local("compasso_escritorio_janela_manha compasso_escritorio_janela_tarde",
        "planos/compasso_janela_fundo.webp", rw_facho((0, 80, 1050, 810), 90, 870, 365))
    rw_luz_local("compasso_escritorio_chegada compasso_escritorio_telas_manha compasso_escritorio_telas_tarde",
        "planos/compasso_chegada_fundo.webp", rw_facho((410, 120, 1190, 690), 1440, 530, 365, .75))

    rw_luz_local("torre_reuniao_dia", "bg/torre_reuniao_dia.png",
        rw_facho((443, 0, 1157, 764), 1460, 575, 332, .75))
    rw_luz_local("casarao_reuniao_dia", "bg/casarao_reuniao_dia.png",
        rw_facho((445, 0, 1155, 900), 1480, 550, 304))
    rw_luz_local("laboratorio_dia_ativo", "evolucao/campus/laboratorio_dia_ativo.png",
        rw_facho((547, 0, 1053, 900), 1460, 713, 356))
    rw_luz_local("sala_servidores_neide", "planos/servidores_neide_fundo.webp",
        ("servidores", (0, 147, 1600, 640), ("images/planos/servidores_neide_fundo.webp",
         "images/movimento/vivo_servidores.webp"), {"corte": (0., 1.)}))

    def rw_xicara(x, y, altura=132.):
        return ("vapor", (x - 117, y - altura * 1.25, 234, altura * 1.3), (),
            {"boca": (float(x), float(y), 16., altura), "vapor": (.68, 2.8, .12), "cor": (1., .96, .88)})

    # A luz da coifa alcança o fogão e o piso, o vapor sai da xícara servida.
    rw_luz_local("cozinha_noite", "bg/cozinha_noite.png",
        rw_xicara(214, 472, 169.), rw_claridade((151, 183, 523, 436), (.14, .085, .041)),
        rw_claridade((345, 602, 765, 298), (.095, .059, .028)))
    rw_luz_local("cozinha_noite_mesa", "bg/profundidade/cozinha_noite_mesa.webp",
        rw_claridade((205, 138, 391, 310), (.15, .096, .052)),
        rw_claridade((350, 470, 860, 410), (.074, .046, .018)))
    rw_luz_local("favor_republica_cozinha_noite", "favores/bg/republica_cozinha_noite.png",
        rw_claridade((314, 125, 440, 359), (.167, .098, .042)),
        rw_claridade((450, 570, 745, 330), (.066, .040, .016)))
    rw_luz_local("cozinha_risoto_noite", "planos/g3/cozinha_mesa_fundo_noite.webp",
        rw_claridade((275, 90, 433, 310), (.156, .091, .038)))
    rw_luz_local("favor_republica_cozinha", "favores/bg/republica_cozinha_tarde.png",
        rw_facho((0, 140, 975, 760), 115, 790, 320))
    for _hora in ("manha", "tarde"):
        rw_luz_local("cafe_esquina_" + _hora, "bg/cafe_esquina_%s.png" % _hora,
            rw_facho((345, 0, 1255, 900), 1520, 555, 365), rw_xicara(149, 329))
    rw_luz_local("cafe_esquina_noite", "bg/cafe_esquina_noite.png",
        rw_claridade((30, 520, 684, 380), (.11, .066, .021)), rw_xicara(149, 329))
    rw_luz_local("quarto_noite_mesa", "bg/profundidade/quarto_noite_mesa.webp",
        rw_claridade((50, 225, 680, 470), (.021, .040, .085)))
    rw_luz_local("laboratorio_noite_ativo", "evolucao/campus/laboratorio_noite_ativo.png",
        rw_claridade((1080, 305, 520, 302), (.054, .117, .216)),
        rw_claridade((70, 281, 420, 275), (.051, .095, .189)))
    for _nome in ("bandejao_universitario_noite", "bandejao_universitario_noite_ocupado"):
        rw_luz_local(_nome, "bg/%s.png" % _nome, rw_claridade((732, 455, 775, 431), (.10, .082, .051)),
            rw_xicara(1086, 418, 109.))
    rw_luz_local("escritorio_noite_bancada", "bg/profundidade/escritorio_noite_bancada.webp",
        rw_claridade((0, 305, 507, 324), (.063, .136, .23)))
    rw_luz_local("compasso_escritorio_janela_noite", "planos/compasso_janela_noite_fundo.webp",
        rw_claridade((0, 280, 670, 289), (.023, .045, .08)))
    rw_luz_local("compasso_escritorio_telas_noite", "planos/compasso_telas_noite_fundo.webp",
        rw_claridade((455, 202, 741, 291), (.025, .049, .097)))
