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

init python:
    RW_ABERTOS = {"praca_campus": "favor_praca", "orla": "favor_orla", "aterro": "aterro", "pontes": "favor_pontes_entrada"}

    def rw_aberto_partes():
        """{parte: pontos da tela de 1600x900}, pelas máscaras do lugar que está na cena."""
        vivo = rw_movimento_ativo()
        camadas = vivo.camadas()
        mascara, luzes, longe = [renpy.load_surface(camadas[i].filename) for i in (2, 7, 4)]
        x0, y0, largura = vivo.quadro
        # Fundo mais alto que a tela fica preso embaixo.
        topo = y0 - largura * vivo.tamanho[1] / vivo.tamanho[0] / 2.0 + (vivo.tamanho[1] - 1080) * largura / 1920.0
        def cor(m, x, y):
            w, h = m.get_size()
            return m.get_at((min(w - 1, int(x * w / 1536)), min(h - 1, int(y * h / 1024))))
        partes = {"ceu": [], "folha": [], "agua": [], "chao": []}
        for p in rw_vivo_pontos():
            x, y = x0 - largura / 2.0 + p[0] * largura / 1600.0, topo + p[1] * largura / 1600.0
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

    def rw_aberto_foto(nome=None):
        """Três fotos por momento; na última, com nome, a medida de cada parte."""
        assert rw_movimento_ativo() is not None and not rw_movimento_ativo().falhou
        store.rw_aberto_fotos.append(rw_vivo_pontos())
        if nome:
            store.rw_aberto_medidas[nome] = rw_aberto_mexeu(rw_aberto_partes(), *store.rw_aberto_fotos)
            store.rw_aberto_fotos = []

    def rw_aberto_aterro(hora):
        """A barca e as duas cabines estão onde o relógio manda, e saem de lá depois. À noite, com luz."""
        plano = RwAmbiente("aterro", hora == "noite", "images/bg/aterro_parque_%s.png" % hora, quadro="inteiro")
        dados = RW_AMBIENTES["aterro"]
        def cor(quadro, x, y):
            w, h = quadro.get_size()
            return quadro.get_at((int(x * w / 1536.0), int(y * h / 1024.0)))[:3]
        def cabines(t):
            s = rw_bondinho(t)
            # O meio de uma janela: escura de dia, acesa à noite.
            return [(a[0] + (a[2] - a[0]) * f + 1.5, a[1] + (a[3] - a[1]) * f + dados["bonde"][1] * 4 * f * (1 - f) + 4.4)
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
        for onde in (cabines, barca):
            for i, t in enumerate(instantes):
                pontos = onde(t)
                for p in pontos if isinstance(pontos, list) else [pontos]:
                    aqui, depois = [cor(q, *p) for q in (quadros[i], quadros[1 - i])]
                    assert sum(abs(a - b) for a, b in zip(aqui, depois)) > 40, (onde.__name__, t, p, aqui, depois)
        # Uma cabine sobe enquanto a outra desce, e param nas estações.
        assert rw_bondinho(8.0) < rw_bondinho(20.0) < rw_bondinho(33.0) == rw_bondinho(41.0) == 1.0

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
        parameter hora = [9, 17, 20]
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
        assert eval ("chao" in rw_aberto_medidas["clique"]) == ((lugar, hora) == ("praca_campus", 17) or (lugar == "aterro" and hora != 20))
        $ print("ABERTO", lugar, hora, rw_aberto_medidas)
        run FileDelete("evo_abertos", confirm=False)
        assert eval all(partes.get("folha", 99) > 20 and partes.get("ceu", 99) > 5 and partes.get("chao", 99) > 20 for partes in rw_aberto_medidas.values())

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

    testcase aterro_com_barca_e_bondinho:
        parameter hora = ["dia", "tarde", "noite"]
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ RW_RELOGIO.bonde = 0.0
        $ rw_aberto_aterro(hora)
