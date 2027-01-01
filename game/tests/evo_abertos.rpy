# Lugares abertos: cada parte que se mexe é medida na chegada, depois do clique, na segunda visita, ao carregar e com a
# câmera 2.5D. As partes saem das próprias máscaras do lugar.
label rw_aberto_visita:
    $ set_time(rw_aberto_hora, 0)
    $ im_semana_atual = 3
    $ rw_aberto_vez = 0
    while rw_aberto_vez < 2:
        $ rw_aberto_vez += 1
        call cenario_chegada(rw_aberto_lugar) from _rw_aberto_chegada
        $ im_mostrar_local({"poi": RW_ABERTOS[rw_aberto_lugar]})
        "Visita [rw_aberto_vez]."
        "Conversa [rw_aberto_vez]."
    $ cam25_foco(0.6, 0.45, z=1.10, t=0)
    "Com a câmera."
    $ cam25_sai(t=0)
    return

label rw_aberto_historia:
    window hide
    if rw_aberto_cena == "instituto":
        $ set_time(10, 0)
        scene
        $ renpy.show("bg fachada_instituto_manha", what=rw_fachada(cenario_fachada("instituto")))
    elif rw_aberto_cena == "casarao":
        $ set_time(17, 0)
        scene expression rw_fachada(cenario_fachada("casarao")) as bg
    elif rw_aberto_cena == "torre_perto":
        $ set_time(19, 10)
        scene
        $ renpy.show("bg torre_vertice_exterior_noite", what=Transform(rw_fachada(cenario_fachada("torre_vertice"), (768, 585, 992)), blur=3.0))
    else:
        $ renpy.scene()
        $ renpy.show("bg " + rw_aberto_cena)
    "Uma cena."
    return

label rw_aberto_cenario:
    window hide
    scene
    $ renpy.show("bg " + rw_aberto_cena)
    "Uma cena."
    $ cam25_foco(0.6, 0.45, z=1.10, t=0)
    "Com a câmera."
    $ cam25_sai(t=0)
    return

label rw_aberto_beiradas:
    window hide
    scene
    $ renpy.show("bg " + rw_aberto_cena)
    "Uma cena."
    $ cam25_foco(0.0, 0.0, 1.34, t=0, desfoque=0.0)
    $ renpy.pause(0.5, hard=True)
    $ rw_aberto_a = rw_aberto_espelho("esq")
    $ cam25_foco(1.0, 1.0, 1.34, t=0, desfoque=0.0)
    $ renpy.pause(0.5, hard=True)
    $ rw_aberto_b = rw_aberto_espelho("dir")
    $ rw_aberto_medidas = [rw_aberto_contorno()]
    $ renpy.pause(1.0, hard=True)
    $ rw_aberto_medidas.append(rw_aberto_contorno())
    $ renpy.pause(1.0, hard=True)
    $ rw_aberto_medidas.append(rw_aberto_contorno())
    $ cam25_sai(t=0)
    "Nos dois cantos."
    return

label rw_aberto_ilustracao:
    $ cg_mostrar("j2_orla")
    $ mar_encontro("j2_orla")
    "Na ilustração."
    $ cg_retirar()
    "Sem ela."
    return

init python:
    RW_ABERTOS_ORLA = {cid: (luz, partes) for luz, partes, cids in (
        ("orla", {"folha": (200, 15, 300, 50), "ceu": (900, 60, 1200, 120), "agua": (900, 420, 1600, 600), "joice": (440, 100, 690, 900)},
            ("encontro_orla", "encontro_orla_preto", "encontro_orla_rosa", "encontro_orla_azul")),
        ("orla_noite", {"folha": (10, 20, 80, 110), "ceu": (960, 50, 1160, 110), "agua": (800, 262, 1600, 292), "joice": (300, 20, 720, 900)},
            ("encontro_orla_noite", "encontro_orla_noite_rosa")),
        ("orla_dia", {"folha": (1120, 20, 1290, 110), "ceu": (760, 90, 940, 150), "agua": (760, 380, 1180, 440), "joice": (300, 95, 630, 870)},
            ("j2_orla",)),
        ("praca", {"folha": (20, 20, 320, 90), "palmeiras": (660, 60, 770, 160), "joice": (880, 30, 1160, 900)},
            ("encontro_praca", "encontro_praca_rosa", "encontro_praca_azul"))) for cid in cids}
    RW_ABERTOS = {"praca_campus": "favor_praca", "orla": "favor_orla", "aterro": "aterro", "pontes": "favor_pontes_entrada"}

    def rw_aberto_pontos():
        """Como rw_vivo_pontos, mas desde o alto: no jardim o céu é só uma nesga lá em cima."""
        tela = renpy.display.draw.screenshot(renpy.display.interface.surftree)
        w, h = tela.get_size()
        return {(x, y): tela.get_at((w * x // 1600, h * y // 900))[:3] for x in range(8, 1600, 8) for y in range(8, 640, 8)}

    def rw_aberto_ambiente():
        """O lugar de fora que está na cena, também por baixo da luz e do reflexo de RwPlano."""
        vivo = rw_movimento_ativo()
        return vivo.parado if isinstance(vivo, RwPlano) else vivo

    def rw_aberto_na_arte(p):
        """O ponto da tela de 1600x900 que a câmera 2.5D mostra em p, com a câmera no neutro."""
        cena = renpy.game.context().scene_lists
        camera = getattr(cena.camera_transform.get("master"), "state", None)
        if camera is None or not camera.perspective:
            return p
        # A projeção de frente_camera25, para o fundo.
        d, longe = config.perspective[1], -cena.get_displayable_by_tag("master", "bg").state.zpos
        ate = d + longe + (camera.zpos or 0)
        return [c + (v - c + (desvio or 0) / 1.2 * d / ate) * ate / (d + longe)
            for v, c, desvio in zip(p, (800, 450), (camera.xoffset, camera.yoffset))]

    def rw_aberto_partes():
        """{parte: pontos da tela de 1600x900}, pelas máscaras do lugar que está na cena."""
        vivo = rw_aberto_ambiente()
        camadas = vivo.camadas()
        mascara, luzes, longe = [renpy.load_surface(camadas[i].filename) for i in (2, 7, 4)]
        x0, y0, largura = vivo.quadro
        # Fundo mais alto que a tela fica preso embaixo.
        topo = y0 - largura * vivo.tamanho[1] / vivo.tamanho[0] / 2.0 + (vivo.tamanho[1] - 1080) * largura / 1920.0
        def cor(m, x, y):
            w, h = m.get_size()
            return m.get_at((min(w - 1, int(x * w / 1536)), min(h - 1, int(y * h / 1024))))
        partes = {"ceu": [], "folha": [], "agua": [], "chao": []}
        for p in rw_aberto_pontos():
            na_arte = rw_aberto_na_arte(p)
            x, y = x0 - largura / 2.0 + na_arte[0] * largura / 1600.0, topo + na_arte[1] * largura / 1600.0
            r, g = cor(mascara, x, y)[:2]
            if r > 200:
                partes["folha"].append(p)
            elif g > 200 and r < 10:
                partes["ceu"].append(p)
            elif "agua" in RW_AMBIENTES[vivo.lugar] and cor(luzes, x, y)[0] > 200:
                partes["agua"].append(p)
            elif not vivo.noite and cor(longe, x, y)[2] not in (150, 255):
                partes["chao"].append(p)
        return {nome: pontos for nome, pontos in partes.items() if len(pontos) > 20}

    def rw_aberto_mexeu(partes, *fotos):
        """Parte de cada conjunto, em %, que mudou da primeira foto para alguma das outras."""
        return {nome: round(100.0 * sum(any(f[p] != fotos[0][p] for f in fotos[1:]) for p in pontos) / len(pontos), 1)
            for nome, pontos in partes.items()}

    def rw_aberto_janela(antes, depois, janela):
        """Parte da janela, em %, que mudou de uma foto para a outra. Sem janela, nada mudou."""
        if not janela:
            return 0
        x0, y0, x1, y1 = janela
        pontos = [p for p in antes if x0 <= p[0] <= x1 and y0 <= p[1] <= y1]
        return round(100.0 * sum(antes[p] != depois[p] for p in pontos) / len(pontos), 1)

    def rw_aberto_foto(nome=None):
        """Três fotos por momento; na última, com nome, a medida de cada parte."""
        assert rw_aberto_ambiente() is not None and not rw_aberto_ambiente().falhou and not rw_movimento_ativo().falhou
        store.rw_aberto_fotos.append(rw_aberto_pontos())
        if nome:
            store.rw_aberto_medidas[nome] = rw_aberto_mexeu(rw_aberto_partes(), *store.rw_aberto_fotos)
            store.rw_aberto_fotos = []

    def rw_aberto_cabines(arquivo):
        """A barca e as duas cabines estão onde o relógio manda, e saem de lá depois. À noite, com luz."""
        lugar, noite = RW_AMBIENTES_ARTE[arquivo]
        plano = RwAmbiente(lugar, noite, arquivo, quadro="inteiro")
        dados, k = RW_AMBIENTES[lugar], RW_AMBIENTES[lugar]["bonde"][0]
        def cor(quadro, x, y):
            w, h = quadro.get_size()
            return quadro.get_at((int(x * w / 1536.0), int(y * h / 1024.0)))[:3]
        def cabines(t):
            s = rw_bondinho(t)
            # O meio de uma janela: escura de dia, acesa à noite.
            return [(a[0] + (a[2] - a[0]) * f + 1.5 * k, a[1] + (a[3] - a[1]) * f + dados["bonde"][1] * 4 * f * (1 - f) + 4.4 * k)
                for a, f in zip(dados["cabo"], (1 - s, s))]
        def barca(t):
            x, y, segue = dados["barca"]
            # O casco claro, abaixo das janelas.
            return x - (t * 24 + 300) % segue, y + math.sin(t * 2) * .65 - 4
        instantes = (10.0, 20.0)
        quadros = []
        for t in instantes:
            # Sem lugar anterior, o plano não emenda no relógio de ninguém: o instante é este mesmo.
            plano.lido = RW_RELOGIO.lugar = None
            quadros.append(renpy.render_to_surface(plano, width=1920, height=1280, st=t, at=t))
        assert plano.ligado and not plano.falhou
        for onde in (cabines, barca) if "barca" in dados else (cabines,):
            for i, t in enumerate(instantes):
                pontos = onde(t)
                for p in pontos if isinstance(pontos, list) else [pontos]:
                    aqui, depois = [cor(q, *p) for q in (quadros[i], quadros[1 - i])]
                    assert sum(abs(a - b) for a, b in zip(aqui, depois)) > 40, (onde.__name__, t, p, aqui, depois)
        rw_aberto_sobe_e_desce()

    def rw_aberto_cabines_vivo(arquivo):
        """O mesmo, nos planos de medidas 1600x900: terraço de noite e janela do ônibus."""
        dados = next(e[3] for e in RW_VIVOS[arquivo] if e[0] == "bondinho")
        k, flecha = dados["bonde"]
        quadros = []
        for t in (10.0, 20.0):
            plano, RW_RELOGIO.lugar = RwVivo(arquivo), None
            quadros.append(renpy.render_to_surface(plano, width=1920, height=1080, st=t, at=t))
            assert plano.ligado and not plano.falhou
        for i, t in enumerate((10.0, 20.0)):
            s = rw_bondinho(t)
            for a, f in ((dados["boca"], 1 - s), (dados["feixe"], s)):
                x, y = a[0] + (a[2] - a[0]) * f + 1.5 * k, a[1] + (a[3] - a[1]) * f + flecha * 4 * f * (1 - f) + 4.4 * k
                w, h = quadros[0].get_size()
                aqui, depois = [q.get_at((int(x * w / 1600), int(y * h / 900)))[:3] for q in (quadros[i], quadros[1 - i])]
                assert sum(abs(a - b) for a, b in zip(aqui, depois)) > 40, (t, x, y, aqui, depois)
        rw_aberto_sobe_e_desce()

    def rw_aberto_fase(w):
        """Deixa o bondinho do lugar em cena no segundo w da subida."""
        lugar = rw_aberto_ambiente()
        RW_RELOGIO.bonde, RW_RELOGIO.sobe = w - (lugar.lido - lugar.salto) % RW_BONDINHO_VOLTA, False

    def rw_aberto_relogio():
        """Os segundos que a cena viveu. Com a máquina cheia, andam menos que os do relógio de parede."""
        lugar = rw_aberto_ambiente()
        return lugar.lido - lugar.salto

    def rw_aberto_subindo():
        """(altura, cor do vidro) da cabine que sobe, ou None se ela não está no céu; e a tela inteira, para comparar depois."""
        lugar = rw_aberto_ambiente()
        dados, tempo = RW_AMBIENTES[lugar.lugar], lugar.lido - lugar.salto
        k, flecha = dados["bonde"]
        s = rw_bondinho(tempo)
        via, f = (dados["cabo"][0], 1 - s) if (tempo + RW_RELOGIO.bonde) % RW_BONDINHO_VOLTA < 42 else (dados["cabo"][1], s)
        x, y = via[0] + (via[2] - via[0]) * f + 1.5 * k, via[1] + (via[3] - via[1]) * f + flecha * 4 * f * (1 - f) + 4.4 * k
        mascara = renpy.load_surface(lugar.camadas()[2].filename)
        if mascara.get_at((int(x), int(y)))[1] < 128:
            return None
        # O corte de 16:9 da arte, na tela inteira.
        x0, y0, largura = lugar.quadro
        tela = renpy.display.draw.screenshot(renpy.display.interface.surftree)
        w, h = tela.get_size()
        return y, (int((x - x0 + largura / 2) * w / largura), int((y - y0 + largura * .28125) * w / largura)), tela

    def rw_aberto_sobe_na_fala(antes, depois):
        # Duas fotos da mesma fala: a cabine está nas duas, mais alta na segunda, e o lugar de cada uma muda de cor.
        if not antes or not depois or not depois[0] < antes[0] - 1:
            return False
        return all(sum(abs(a - b) for a, b in zip(*[foto[2].get_at(ponto)[:3] for foto in (antes, depois)])) > 40
            for ponto in (antes[1], depois[1]))

    def rw_aberto_espelho(lado):
        """A menor diferença entre os dois lados de uma dobra perto da borda. Arte refletida dá quase zero."""
        tela, direita = renpy.display.draw.screenshot(renpy.display.interface.surftree), lado == "dir"
        renpy.pygame.image.save(tela, rw_insp.cap("borda_%s_%s" % (lado, rw_aberto_cena)))
        w, h = tela.get_size()
        # À direita só o chão anda a mais.
        linhas = range(780, 856, 8) if direita else range(140, 840, 20)
        cores = [[tela.get_at(((1599 - x if direita else x) * w // 1600, y * h // 900))[:3] for x in range(180)] for y in linhas]
        return min(sum(abs(a - b) for linha in cores for i in range(2, f, 2) for a, b in zip(linha[f - i], linha[f + i]))
            / (3.0 * len(cores) * len(range(2, f, 2))) for f in range(16, 90))

    def rw_aberto_contorno():
        """Os pontos de linha fina e escura no céu de onde a copa saiu, com a câmera à direita."""
        tela = renpy.display.draw.screenshot(renpy.display.interface.surftree)
        k = tela.get_size()[0] / 1600.0
        luz = lambda x, y: sum(tela.get_at((int(x * k), int(y * k)))[:3]) / 3.0
        pontos = [(x, y) for y in range(4, 24) for x in range(790, 910)]
        return {(x, y) for x, y in pontos if max(min(luz(x - 3, y), luz(x + 3, y)), min(luz(x, y - 3), luz(x, y + 3))) - luz(x, y) > 14}

    def rw_aberto_contorno_fica(vezes):
        """A % desses pontos que tem linha escura a até 6 pontos dali em todos os instantes.
        O contorno só balança com o vento; em 2 s um bando de pássaros já passou inteiro."""
        perto = [{(x + a, y + b) for x, y in v for a in range(-6, 7) for b in range(-6, 7)} for v in vezes[1:]]
        return 100.0 * len(vezes[0].intersection(*perto)) / 2400

    def rw_aberto_pecas(cena):
        """Quanto a cor muda, da ilustração para a tela, na barca e em cada cabine; e a % que muda no resto."""
        lugar, dados = rw_aberto_ambiente(), RW_AMBIENTES["aterro"]
        arte = renpy.load_surface(lugar.arquivo)
        tela = renpy.display.draw.screenshot(renpy.display.interface.surftree)
        w, h = tela.get_size()
        x0, y0, largura = lugar.quadro
        def muda(x, y):
            aqui = tela.get_at((int((x - x0 + largura / 2) * w / largura), int((y - y0 + largura * .28125) * w / largura)))
            return sum(abs(a - b) for a, b in zip(aqui[:3], arte.get_at((int(x), int(y)))[:3]))
        barca, s = dados["parada"]
        k, flecha = dados["bonde"]
        # O casco, que se lê de dia, ou uma janela, acesa à noite.
        medidas = [max(muda(barca, dados["barca"][1] - 1), muda(barca + 2.5, dados["barca"][1] - 6))]
        for a, f in zip(dados["cabo_noite" if lugar.noite else "cabo"], (1 - s, s)):
            medidas.append(muda(a[0] + (a[2] - a[0]) * f + 1.5 * k, a[1] + (a[3] - a[1]) * f + flecha * 4 * f * (1 - f) + 4.4 * k))
        # Grama, banco e caminho, acima da caixa de fala.
        resto = [muda(x, y) > 90 for x in range(200, 1000, 16) for y in range(480, 560, 8)]
        return medidas + [100.0 * sum(resto) / len(resto)]

    def rw_aberto_grade(arquivo, clara, janela):
        """Em % dos pontos que mudam ao longo de quatro segundos: os fios da grade e a água nos vãos dela."""
        lugar, noite = RW_AMBIENTES_ARTE[arquivo]
        plano, arte = RwAmbiente(lugar, noite, arquivo, quadro="inteiro"), renpy.load_surface(arquivo)
        quadros = []
        for t in (3.0, 4.1, 5.3, 7.0):
            plano.lido = RW_RELOGIO.lugar = None
            quadros.append(renpy.render_to_surface(plano, width=1920, height=1280, st=t, at=t))
        assert plano.ligado and not plano.falhou
        w, h = quadros[0].get_size()
        fios, vaos = [], []
        x0, y0, x1, y1 = janela
        for x in range(x0, x1):
            for y in range(y0, y1):
                # Só o miolo do fio, e só o vão sem nenhum fio por perto.
                perto = [min(c[:3]) if clara else 255 - max(c[:3]) for c in [arte.get_at((x + i, y + j)) for i in (-2, 0, 2) for j in (-2, 0, 2)]]
                cores = [q.get_at((int((x + .5) * w / 1536), int((y + .5) * h / 1024)))[:3] for q in quadros]
                if perto[4] > (190 if clara else 195):
                    # A sombra da nuvem escurece o fio claro sem trocar a cor dele; a água, sim.
                    tons = [(max(c) - min(c)) / (max(c) + 1.0) if clara else max(c) / 200.0 for c in cores]
                    fios.append(max(tons) - min(tons) > .14)
                elif max(perto) < (100 if clara else 130):
                    vaos.append(max(max(abs(a - b) for a, b in zip(cores[0], c)) for c in cores[1:]) > 3)
        medida = [round(100.0 * sum(n) / len(n), 1) for n in (fios, vaos)]
        print("GRADE", arquivo, medida, len(fios), len(vaos))
        assert len(fios) > 20 and len(vaos) > 20
        return medida

    def rw_aberto_sobe_e_desce():
        # Uma cabine sobe enquanto a outra desce, e param nas estações.
        assert rw_bondinho(8.0) < rw_bondinho(20.0) < rw_bondinho(33.0) == rw_bondinho(41.0) == 1.0

    def rw_aberto_na_cg(tag):
        """A ilustração aberta é a que se mexe, mesmo dentro de um transform."""
        vivos = []
        renpy.game.context().scene_lists.get_displayable_by_tag("cg", tag).visit_all(lambda d: vivos.append(isinstance(d, MarVivo) and d.animado))
        return any(vivos)

    def rw_aberto_orla(cid, luz, partes):
        """Ilustrações da orla: {parte: janela da arte}, em % de pontos que mudam. A Joice não muda nenhum."""
        plano = MarVivo(luz, CGS[cid]["arquivo"])
        quadros = []
        for t in (3.0, 9.0, 16.0):
            plano.ultimo, plano.tempo = None, t
            quadros.append(renpy.render_to_surface(plano, st=t))
        assert plano.animado and not plano.falhou
        w, h = quadros[0].get_size()
        medidas = {}
        for nome, (x0, y0, x1, y1) in partes.items():
            pontos = [(x * w // 1672, y * h // 941) for x in range(x0, x1, 7) for y in range(y0, y1, 5)]
            mudou = sum(any(q.get_at(p) != quadros[0].get_at(p) for q in quadros[1:]) for p in pontos)
            medidas[nome] = round(100.0 * mudou / len(pontos), 1)
        print("ORLA", cid, medidas)
        return medidas

testsuite evo_abertos:
    setup:
        $ _test.timeout = 20
    teardown:
        $ _test.timeout = 5
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ _preferences.text_cps = 0
        $ hud_avisos_limpar()
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ persistent.rw_chegadas = {"praca", "orla", "aterro", "pontes"}
    after testcase:
        $ persistent.vida_movimento = True
        $ im_semana_atual = 0

    testcase vivo_depois_da_chegada:
        # Depois do clique, na segunda visita da mesma hora, ao carregar e com a câmera: nada congela.
        parameter lugar = ["praca_campus", "orla", "aterro", "pontes"]
        # Às 18h o sol está baixo: a arte do Aterro é outra.
        parameter hora = [9, 17, 18, 20]
        $ rw_aberto_lugar, rw_aberto_hora = lugar, hora
        $ chosen_job = "corporativo" if lugar == "aterro" else "saude"
        $ cenarios_fachadas_vistas = []
        run Jump("rw_aberto_visita")
        pause until screen "cenario_endereco"
        pause 0.3
        keysym "K_RETURN"
        pause until "Continuar · Enter"
        pause 0.2
        $ rw_aberto_antes = rw_movimento_ativo().lido - rw_movimento_ativo().salto
        keysym "K_RETURN"
        pause until "Visita 1."
        pause 0.3
        # O vento segue de onde estava: nada recomeça no clique.
        assert eval 0 < rw_movimento_ativo().lido - rw_movimento_ativo().salto - rw_aberto_antes < 4
        $ rw_aberto_medidas, rw_aberto_fotos = {}, []
        advance until "Conversa 1."
        pause 0.4
        $ rw_aberto_foto()
        pause 0.7
        $ rw_aberto_foto()
        pause 0.9
        $ rw_aberto_foto("clique")
        advance until "Conversa 2."
        pause 0.4
        $ rw_aberto_foto()
        pause 0.7
        $ rw_aberto_foto()
        pause 0.9
        $ rw_aberto_foto("segunda")
        run FileSave("evo_abertos", confirm=False)
        pause 0.2
        run FileLoad("evo_abertos", confirm=False)
        pause until "Conversa 2."
        pause 0.4
        $ rw_aberto_foto()
        pause 0.7
        $ rw_aberto_foto()
        pause 0.9
        $ rw_aberto_foto("carregou")
        advance until "Com a câmera."
        pause 0.4
        $ rw_aberto_foto()
        pause 0.7
        $ rw_aberto_foto()
        pause 0.9
        $ rw_aberto_foto("camera")
        $ print("ABERTO", lugar, hora, rw_aberto_medidas)
        run FileDelete("evo_abertos", confirm=False)
        # As partes que cada lugar mostra a essa hora: uma que suma também reprova. Nuvem e sombra no chão andam devagar; parada, qualquer parte mede 0.
        $ rw_aberto_espera = {"praca_campus": "ceu folha", "orla": "ceu folha agua", "aterro": "ceu folha agua", "pontes": "folha"}[lugar].split()
        if eval (lugar == "praca_campus" and hora in (17, 18)) or (lugar == "aterro" and hora != 20):
            $ rw_aberto_espera.append("chao")
        assert eval sorted(rw_aberto_medidas) == ["camera", "carregou", "clique", "segunda"]
        assert eval all(partes.get(nome, 0) > (5 if nome in ("ceu", "chao") else 20) for partes in rw_aberto_medidas.values() for nome in rw_aberto_espera)

    testcase vivo_na_historia:
        # As cenas da história que mostram a fachada sem passar pela chegada.
        parameter cena = ["instituto", "casarao", "torre_perto", "cafe_esquina_exterior_dia", "empresa_exterior_manha", "fachada_instituto_tarde"]
        $ rw_aberto_cena = cena
        run Jump("rw_aberto_historia")
        pause until "Uma cena."
        pause 0.6
        $ rw_aberto_a = rw_vivo_pontos()
        pause 1.6
        $ rw_aberto_b = rw_vivo_pontos()
        $ rw_aberto_n = 100.0 * sum(rw_aberto_a[p] != rw_aberto_b[p] for p in rw_aberto_a) / len(rw_aberto_a)
        $ print("HISTORIA", cena, round(rw_aberto_n, 1))
        assert eval rw_movimento_ativo() is not None and rw_aberto_n > 2
        # Desligado, é a ilustração de sempre no mesmo corte.
        $ persistent.vida_movimento = False
        $ renpy.restart_interaction()
        pause 0.4
        assert eval not rw_movimento_ativo().ligado
        $ rw_aberto_a = rw_vivo_pontos()
        pause 0.4
        assert eval rw_vivo_pontos() == rw_aberto_a

    testcase cenario_inteiro_vivo:
        # Cada parte que a arte mostra se mexe, com a câmera 2.5D e sem ela.
        # O fundo sem chegada própria e o que precisa se mexer nele.
        parameter caso = [
            ("gente_campo_chegada", "ceu folha agua chao"), ("gente_campo_beira", "ceu folha agua chao"), ("gente_campo_gol", "ceu folha agua"),
            ("startup_terraco_dia", "ceu folha agua"), ("startup_terraco_poente", "ceu folha agua"), ("gente_campo_mar", "ceu folha agua"),
            ("favor_jardim_joice", "ceu folha chao"), ("favor_praca_feira", "ceu folha chao"), ("favor_praca_feira_ocupada", "ceu folha chao"),
            ("favor_jardim_joice_noite", "ceu folha"), ("favor_jardim_joice_chuva", "ceu folha"), ("favor_praca_feira_noite", "ceu folha"),
            ("favor_praca_feira_ocupada_noite", "ceu folha"), ("copa_aterro_dia", "folha"), ("copa_aterro_poente", "folha"), ("copa_aterro_noite", "folha"),
            ("favor_aterro_abrigo", "folha"), ("favor_aterro_abrigo_exposicao", "folha"), ("favor_aterro_abrigo_noite", "folha")]
        $ rw_aberto_cena = caso[0]
        $ rw_aberto_medidas, rw_aberto_fotos = {}, []
        run Jump("rw_aberto_cenario")
        pause until "Uma cena."
        pause 0.5
        $ rw_aberto_foto()
        pause 0.8
        $ rw_aberto_foto()
        pause 1.0
        $ rw_aberto_foto("parado")
        screenshot rw_insp.cap("cena_" + caso[0])
        advance until "Com a câmera."
        pause 0.5
        $ rw_aberto_foto()
        pause 0.8
        $ rw_aberto_foto()
        pause 1.0
        $ rw_aberto_foto("camera")
        $ print("CENARIO", caso[0], rw_aberto_medidas)
        assert eval all(partes.get(nome, 0) > (5 if nome in ("ceu", "chao") else 20) for partes in rw_aberto_medidas.values() for nome in caso[1].split())
        assert eval rw_aberto_ambiente().chuva == (caso[0] == "favor_jardim_joice_chuva")

    testcase conversa_ao_ar_livre:
        # Nos planos de conversa as folhas se mexem com a câmera e sem ela; o ônibus, o piso e o céu sem varal não.
        # Cada caso: fundo, janela de folhas e janela que fica parada.
        parameter caso = [
            ("ponto_noite", (420, 20, 560, 110), (300, 480, 900, 560)), ("ponto_noite_onibus", (420, 20, 560, 110), (400, 270, 1050, 560)),
            ("startup_terraco_apagado", (16, 300, 120, 480), (700, 20, 1500, 150)),
            ("feira_mesa", (600, 60, 740, 130), (100, 450, 400, 620)), ("feira_mesa_noite", (600, 60, 740, 130), (100, 450, 400, 620)),
            ("pontes_rua", (1390, 30, 1560, 170), ()), ("pontes_rua_noite", (1390, 30, 1560, 170), ()),
            ("pontes_calcada", (570, 40, 720, 140), ()), ("pontes_calcada_noite", (570, 40, 720, 140), ())]
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ rw_aberto_cena = caso[0]
        run Jump("rw_aberto_cenario")
        pause until "Uma cena."
        pause 0.5
        $ rw_aberto_a = rw_aberto_pontos()
        pause 1.2
        $ rw_aberto_b = rw_aberto_pontos()
        $ rw_aberto_medidas = [rw_aberto_janela(rw_aberto_a, rw_aberto_b, janela) for janela in caso[1:]]
        screenshot rw_insp.cap("conversa_" + caso[0])
        advance until "Com a câmera."
        pause 0.5
        $ rw_aberto_a = rw_aberto_pontos()
        pause 1.2
        $ rw_aberto_b = rw_aberto_pontos()
        $ rw_aberto_medidas.append(rw_aberto_janela(rw_aberto_a, rw_aberto_b, caso[1]))
        $ print("CONVERSA", caso[0], rw_aberto_medidas)
        assert eval rw_aberto_medidas[0] > 40 and rw_aberto_medidas[2] > 40 and rw_aberto_medidas[1] == 0

    testcase bondinho_no_cabo:
        parameter arquivo = ["images/bg/aterro_parque_dia.png", "images/bg/aterro_parque_tarde.png", "images/bg/aterro_parque_noite.png",
            "images/evolucao/gente/campo_chegada.webp", "images/evolucao/gente/campo_beira.webp", "images/evolucao/gente/campo_gol.webp",
            "images/evolucao/gente/campo_mar.webp", "images/evolucao/interiores/startup_terraco_dia.png",
            "images/evolucao/interiores/startup_terraco_poente.webp", "images/bg/startup_terraco_noite.png",
            "images/planos/terraco_mureta_fundo.webp", "images/evolucao/jogos/bg/terraco_apagado.webp", "images/cidade/onibus_janela_tarde.webp"]
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ RW_RELOGIO.bonde = 0.0
        $ (rw_aberto_cabines_vivo if arquivo in RW_VIVOS else rw_aberto_cabines)(arquivo)

    testcase bondinho_sobe_na_fala:
        # Escondidas as duas cabines (0, 27 e 38), uma entra no vão; à vista (12), nada pula; saindo (24), a seguinte não demora.
        parameter fase = [0, 12, 24, 27, 38]
        $ set_time(17, 45)
        $ energia_semana = 8
        run Jump("im_corporativo_s6_descansar_aterro")
        pause until eval renpy.showing("bg aterro_parque_tarde") and rw_aberto_ambiente().lido is not None
        pause 0.5
        $ rw_aberto_fase(fase)
        $ rw_aberto_bonde = RW_RELOGIO.bonde
        advance until "bondinho sobe devagar"
        $ rw_aberto_n = rw_aberto_relogio() + (6.0 if fase == 24 else 4.0)
        pause until eval rw_aberto_relogio() >= rw_aberto_n
        assert eval (RW_RELOGIO.bonde == rw_aberto_bonde) == (fase == 12)
        $ rw_aberto_a = rw_aberto_subindo()
        screenshot rw_insp.cap("bondinho_fala_%d_a" % fase)
        $ rw_aberto_n = rw_aberto_relogio() + 3.0
        pause until eval rw_aberto_relogio() >= rw_aberto_n
        $ rw_aberto_b = rw_aberto_subindo()
        screenshot rw_insp.cap("bondinho_fala_%d_b" % fase)
        $ print("BONDINHO", fase, rw_aberto_a and rw_aberto_a[:2], rw_aberto_b and rw_aberto_b[:2])
        assert eval rw_aberto_sobe_na_fala(rw_aberto_a, rw_aberto_b)

    testcase camera_na_borda:
        # Nos extremos da câmera a árvore e o chão que andam a mais não podem dobrar a arte.
        parameter cena = ["aterro_parque_dia", "aterro_parque_tarde", "aterro_parque_noite"]
        $ rw_aberto_cena = cena
        run Jump("rw_aberto_beiradas")
        pause until "Uma cena."
        advance until "Nos dois cantos."
        $ rw_aberto_medidas = rw_aberto_contorno_fica(rw_aberto_medidas)
        $ print("ESPELHO", cena, round(rw_aberto_a, 1), round(rw_aberto_b, 1), "contorno", round(rw_aberto_medidas, 1))
        assert eval rw_aberto_a > 8 and rw_aberto_b > 9
        # Nem deixar no céu o contorno das folhas que saíram dali.
        assert eval rw_aberto_medidas < 3

    testcase grade_parada_na_agua:
        # A rede e o guarda-corpo ficam firmes; a água anda nos vãos.
        parameter caso = [("images/evolucao/gente/campo_gol.webp", True, (985, 405, 1340, 475)),
            ("images/evolucao/gente/campo_chegada.webp", True, (1185, 440, 1332, 480)),
            ("images/evolucao/interiores/startup_terraco_dia.png", False, (1110, 540, 1390, 590))]
        $ rw_aberto_medidas = rw_aberto_grade(*caso)
        assert eval rw_aberto_medidas[0] < 5 and rw_aberto_medidas[1] > 30

    testcase mesmo_conteudo_parado:
        # Com o movimento desligado, a barca e as cabines continuam na cena, sem andar.
        parameter cena = ["aterro_parque_dia", "aterro_parque_tarde", "aterro_parque_noite"]
        $ persistent.vida_movimento = False
        $ rw_aberto_cena = cena
        run Jump("rw_aberto_cenario")
        pause until "Uma cena."
        pause 0.4
        $ rw_aberto_a = rw_aberto_pecas(cena)
        $ rw_aberto_b = rw_vivo_pontos()
        screenshot rw_insp.cap("parado_" + cena)
        pause 1.2
        assert eval not rw_movimento_ativo().ligado and rw_vivo_pontos() == rw_aberto_b
        $ print("PARADO", cena, rw_aberto_a)
        assert eval min(rw_aberto_a[:3]) > 40 and rw_aberto_a[3] < 1

    testcase terraco_anoitece_com_quem_esta_nele:
        # A ação começa às 18h20 e é cobrada no fim: o terraço não fica no pôr do sol depois das 19h.
        $ chosen_job = "startup"
        $ set_time(18, 20)
        $ im_semana_atual = 3
        $ im_mostrar_local({"poi": "terraco"})
        $ renpy.show("st_qualidade neutral")
        assert eval renpy.showing("bg startup_terraco_poente") and not im_luz_do_local({"poi": "terraco"})
        $ set_time(19, 50)
        $ rw_aberto_mudou = im_luz_do_local({"poi": "terraco"})
        assert eval rw_aberto_mudou and renpy.showing("bg startup_terraco_noite") and renpy.showing("st_qualidade")
        # Uma cena que trocou de lugar fica onde está.
        $ cenario_mostrar("bg startup_coworking_tarde")
        assert eval not im_luz_do_local({"poi": "terraco"}) and renpy.showing("bg startup_coworking_tarde")

    testcase ilustracoes_da_orla:
        # Folhas, nuvens e água; ela fica como foi desenhada, com qualquer roupa.
        $ rw_aberto_medidas = [rw_aberto_orla(cid, *dados) for cid, dados in RW_ABERTOS_ORLA.items()]
        assert eval all(m["joice"] == 0 and min(v for nome, v in m.items() if nome != "joice") > 40 for m in rw_aberto_medidas)
        run Jump("rw_aberto_ilustracao")
        pause until "Na ilustração."
        assert eval cg_ativa == "j2_orla" and rw_aberto_na_cg("cg_j2_orla")
        advance until "Sem ela."
        assert eval not renpy.showing("cg_j2_orla", layer="cg")
