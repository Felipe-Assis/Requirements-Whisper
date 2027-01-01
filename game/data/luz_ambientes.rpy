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
        RW_VIVOS[arquivo] = list(efeitos)
        for nome in nomes.split():
            if so_dia:
                original = renpy.get_registered_image("bg " + nome)
                renpy.image("bg " + nome, ConditionSwitch("time_period() == 'noite'", original,
                    "True", RwVivo(arquivo, original)))
            else:
                RW_VIVOS_FUNDOS[nome] = arquivo

    # Na Saúde o sol cruza a sala da direita para a esquerda. Na mesa de
    # reunião a câmera dá a volta e a janela passa para o outro lado.
    rw_luz_local("escritorio_medica_mesa", "bg/profundidade/escritorio_medica_mesa.webp",
        rw_facho((125, 80, 1260, 620), 1160, 270, 360))
    for _hora in ("manha", "tarde"):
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

    # Luz quente refletida no piso. Não há panela no fogo nestes planos.
    rw_luz_local("cozinha_noite", "bg/cozinha_noite.png",
        rw_claridade((345, 602, 765, 298), (.069, .040, .018)))
    rw_luz_local("cozinha_noite_mesa", "bg/profundidade/cozinha_noite_mesa.webp",
        rw_claridade((350, 470, 860, 410), (.074, .046, .018)))
    rw_luz_local("favor_republica_cozinha_noite", "favores/bg/republica_cozinha_noite.png",
        rw_claridade((450, 570, 745, 330), (.066, .040, .016)))
    rw_luz_local("favor_republica_cozinha", "favores/bg/republica_cozinha_tarde.png",
        rw_facho((0, 140, 975, 760), 115, 790, 320))
    rw_luz_local("cafe_esquina_manha", "bg/cafe_esquina_manha.png",
        rw_facho((345, 0, 1255, 900), 1520, 555, 365),
        ("vapor", (40, 148, 170, 155), (), {"boca": (125., 292., 13., 87.),
          "vapor": (.28, 2.8, .16), "cor": (1., .94, .81)}))
    rw_luz_local("quarto_noite_mesa", "bg/profundidade/quarto_noite_mesa.webp",
        rw_claridade((50, 225, 680, 470), (.021, .040, .085)))
    rw_luz_local("laboratorio_noite_ativo", "evolucao/campus/laboratorio_noite_ativo.png",
        rw_claridade((1080, 410, 520, 280), (.030, .058, .089)),
        rw_claridade((70, 355, 420, 260), (.022, .038, .064)))
