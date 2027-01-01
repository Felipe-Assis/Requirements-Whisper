# Recortes em 1600 × 900, como em movimento_ambientes. O eixo vai da abertura
# da janela à projeção no chão ou na parede oposta, atrás das pessoas.
init 890 python:
    def rw_facho(onde, origem, destino, largura, forca=1.0):
        return ("facho", onde, (), {"feixe": (float(origem), float(destino), float(largura), forca),
                                    "densidade": 205.0 if renpy.emscripten else 142.0})

    def rw_claridade(onde, cor):
        return ("claridade", onde, (), {"cor": tuple(x * .34 for x in cor)})

    def rw_vaos(dados):
        # Cada vidro tem duas laterais verticais. Os vértices seguem o
        # sentido horário a partir do canto superior esquerdo, em 1600 × 900.
        a, b = (dados["vaos"] + [[0] * 6])[:2]
        return {"vao0": tuple(map(float, a[:4])), "vao1": tuple(map(float, b[:4])),
                "bases": tuple(map(float, a[4:] + b[4:]))}

    def rw_luz_local(nomes, arte, *efeitos, so_dia=False):
        arquivo = "images/" + arte
        lista = list(efeitos)
        nome = nomes.split()[0]
        corte = (.078125, .84375) if nome in _rw_3x2 else (0., 1.)
        if nome in _rw_janelas:
            vidro, piso = _rw_janelas[nome]
            lista.insert(0, ("vista", vidro, (arquivo, "images/movimento/mov_nuvens.webp"), dict(rw_vaos(VIDA_LUGARES[nome]), corte=corte)))
            if piso and not so_dia:
                lista.insert(1, ("projecao", piso, (arquivo,), {"corte": corte, "pano": (vidro[0] + vidro[2] * .5, 0.)}))
        for x, y, rx, ry in VIDA_LUGARES[nome].get("pontos", ()):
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
        "sala_reunioes_manha", "sala_reunioes_tarde", "transicao_elevador", "demo_day_auditorio"}
    _rw_janelas = {
        "escritorio_medica_mesa": ((967, 125, 440, 316), None),
        "escritorio_medica": ((1055, 207, 320, 260), None),
        "escritorio_interior_tarde": ((468, 28, 1110, 401), (164, 463, 833, 437)),
        "startup_coworking_chegada": ((978, 0, 622, 465), (0, 481, 1450, 419)),
        "startup_coworking_parede": ((1020, 25, 580, 421), (542, 525, 1058, 375)),
        "casarao_reuniao_mesa": ((1268, 0, 332, 524), None),
        "casarao_reuniao_dia": ((1296, 0, 249, 455), (1110, 542, 490, 358)),
        "campus_sala_dia": ((0, 0, 635, 408), (15, 508, 960, 392)),
        "central_atendimento_baia": ((965, 0, 635, 340), (470, 456, 462, 444)),
        "torre_reuniao_mesa": ((655, 0, 945, 427), None),
        "torre_reuniao_dia": ((1137, 0, 463, 470), None),
        "torre_reuniao_ilha": ((910, 0, 690, 427), (0, 561, 975, 339)),
        "compasso_escritorio_janela_manha": ((0, 0, 893, 411), (0, 428, 810, 472)),
        "compasso_escritorio_chegada": ((520, 0, 1080, 354), (657, 422, 913, 352)),
        "favor_republica_cozinha": ((0, 45, 327, 420), (245, 511, 612, 389)),
        "demo_day_coxia": ((0, 92, 824, 344), (376, 410, 544, 445)),
        "sala_arquivo_mesa": ((1278, 0, 322, 385), (1022, 445, 442, 455)),
        "sala_arquivo_tarde": ((1164, 0, 436, 338), (172, 544, 622, 356)),
        "laboratorio_dia_ativo": ((1035, 0, 565, 380), (592, 474, 825, 363)),
        "transicao_elevador": ((0, 0, 480, 425), (0, 440, 980, 460)),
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
    # O vapor já está no plano da máquina, à frente desta janela.
    _rw_janelas["copa_torre_maquina"] = ((1320, 40, 240, 108), None)
    rw_luz_local("copa_torre_maquina", "planos/copa_maquina_fundo.webp",
        rw_claridade((1280, 50, 270, 98), (.04, .05, .06)))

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
        rw_facho((510, 175, 1090, 725), 1490, 645, 290),
        rw_claridade((145, 238, 192, 168), (.055, .042, .024)))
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
        rw_claridade((350, 430, 900, 430), (.17, .107, .044)))
    rw_luz_local("favor_republica_cozinha_noite", "favores/bg/republica_cozinha_noite.png",
        rw_claridade((314, 125, 440, 359), (.167, .098, .042)),
        rw_claridade((450, 570, 745, 330), (.066, .040, .016)))
    rw_luz_local("cozinha_risoto_noite", "planos/g3/cozinha_mesa_fundo_noite.webp",
        rw_claridade((275, 90, 433, 310), (.156, .091, .038)))
    rw_luz_local("favor_republica_cozinha", "favores/bg/republica_cozinha_tarde.png",
        rw_facho((0, 140, 975, 760), 115, 790, 320))
    for _hora in ("manha", "tarde"):
        rw_luz_local("cafe_esquina_" + _hora, "bg/cafe_esquina_%s.png" % _hora,
            rw_facho((345, 0, 1255, 900), 1520, 555, 365))
    # Ao aproximar a câmera, a fala cobre o reflexo no piso. A luminária também bate na vitrine.
    rw_luz_local("cafe_esquina_noite", "bg/cafe_esquina_noite.png",
        rw_claridade((310, 275, 250, 120), (.08, .048, .016)),
        rw_claridade((30, 520, 684, 380), (.11, .066, .021)))
    rw_luz_local("quarto_noite_mesa", "bg/profundidade/quarto_noite_mesa.webp",
        rw_claridade((50, 225, 680, 470), (.021, .040, .085)))
    rw_luz_local("laboratorio_noite_ativo", "evolucao/campus/laboratorio_noite_ativo.png",
        rw_claridade((1130, 330, 438, 259), (.054, .117, .216)),
        rw_claridade((115, 301, 334, 228), (.051, .095, .189)))
    for _nome in ("bandejao_universitario_noite", "bandejao_universitario_noite_ocupado"):
        rw_luz_local(_nome, "bg/%s.png" % _nome, rw_claridade((732, 455, 775, 431), (.10, .082, .051)))
    # Vemos as costas do monitor. A luz vem do spot refletido no piso, atrás da mesa.
    rw_luz_local("escritorio_noite_bancada", "bg/profundidade/escritorio_noite_bancada.webp",
        rw_claridade((725, 512, 305, 90), (.18, .105, .046)))
    rw_luz_local("compasso_escritorio_janela_noite", "planos/compasso_janela_noite_fundo.webp",
        rw_claridade((0, 280, 670, 289), (.056, .11, .195)))
    rw_luz_local("compasso_escritorio_telas_noite", "planos/compasso_telas_noite_fundo.webp",
        rw_claridade((455, 202, 741, 291), (.025, .049, .097)))

    # Com a tela apagada, só os balizadores iluminam o corredor e o lambri. A fala cobre os dois de baixo.
    for _nome, _arte in (("favor_cine_sala_escura favor_cine_sala_escura_noite", "cine_sala_escura"),
            ("favor_cine_sala_escura_publico", "cine_sala_escura_publico")):
        rw_luz_local(_nome, "favores/bg/%s.png" % _arte,
            rw_claridade((1040, 270, 560, 560), (.205, .103, .049)),
            rw_claridade((1290, 270, 310, 440), (.10, .052, .024)))
    # No contraplano se vê a luz do projetor no visor da cabine.
    rw_luz_local("favor_cine_plateia_g3", "planos/g3/cine_plateia_fundo.webp",
        rw_claridade((790, 60, 440, 270), (.19, .15, .085)),
        rw_claridade((1200, 370, 400, 360), (.19, .095, .046)))
    rw_luz_local("favor_cine_cabine_g3", "planos/g3/cine_cabine_fundo.webp",
        rw_claridade((640, 320, 420, 300), (.19, .115, .05)),
        rw_claridade((0, 330, 210, 190), (.085, .12, .17)),
        rw_claridade((0, 50, 260, 280), (.15, .085, .042)))
    rw_luz_local("favor_galeria_balcao_g3", "planos/g3/galeria_balcao_fundo.webp",
        rw_claridade((120, 420, 1300, 240), (.205, .17, .11)),
        rw_claridade((1130, 60, 270, 320), (.19, .165, .115)))
    rw_luz_local("favor_galeria_balcao_g3_noite", "planos/g3/galeria_balcao_fundo_noite.webp",
        rw_claridade((120, 420, 1300, 240), (.21, .134, .058)),
        rw_claridade((1130, 60, 270, 320), (.19, .13, .065)))
    # O monitor bate na parede atrás de quem atende; o basculante fosco só clareia.
    rw_luz_local("saude_atendimento_noite", "evolucao/interiores/saude_atendimento_noite.png",
        rw_claridade((780, 270, 520, 330), (.08, .135, .19)),
        rw_claridade((1190, 90, 410, 170), (.08, .12, .19)),
        rw_claridade((130, 540, 800, 260), (.14, .15, .15)))

    # No saguão o sol entra pela fachada e a luz da cabine bate no piso polido.
    rw_luz_local("transicao_elevador", "bg/transicao_elevador.png",
        rw_facho((60, 30, 1140, 790), 230, 900, 330, .75),
        rw_claridade((1150, 545, 250, 300), (.11, .066, .026)))

    # A copa com "máscara" no cadastro (tools/movimento/janelas.py): à noite a folha é escura demais para ser achada
    # pela cor no shader. Fica acima do céu e abaixo das luzes. Nos outros planos, quem a lê é RwPlano.
    for _nome, _dados in VIDA_LUGARES.items():
        # No ônibus a palmeira passa por cima do RwPlano que já anima a árvore do outro lado da rua.
        if "máscara" not in _dados or _nome not in RW_VIVOS_FUNDOS or _nome == "cidade_onibus_janela_tarde":
            continue
        _arquivo = RW_VIVOS_FUNDOS[_nome]
        if any(e[0] == "copa" for e in RW_VIVOS[_arquivo]):
            continue
        _x, _y, _r, _b = _dados["vista"]
        RW_VIVOS[_arquivo].insert(1 if _nome in _rw_janelas else 0, ("copa", (10 * _x, 10 * _y, 10 * (_r - _x), 10 * (_b - _y)),
            (_arquivo, "images/movimento/vivo_janela_%s.webp" % _dados["máscara"]),
            {"corte": (.078125, .84375) if _nome in _rw_3x2 else (0., 1.), "pano": (.0023, 0.)}))
