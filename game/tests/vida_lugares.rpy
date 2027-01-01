# No pico da rajada, o deslocamento do primeiro e do último pixel
# deve continuar nulo. A última parte da dobra amortece antes do limite.
init 2 python:
    renpy.register_shader("rw.teste_bainha", private_uniforms=True,
        variables=RW_VIVO_VARIAVEIS, fragment_functions=RW_VIVO_FUNCOES,
        vertex_200="""v_tex_coord = a_position.xy / u_model_size;""",
        fragment_300="""
            vec2 tam = u_rw_onde.zw;
            vec2 pos = .5 + floor(v_tex_coord * 9.) / 8. * (tam - 1.);
            float peso = rw_bainha(pos, tam);
            gl_FragColor = vec4(vec3(peso), 1.);
        """)

    def rw_confere_bainhas():
        for fundo, dados in VIDA_LUGARES.items():
            if dados["grupo"] != "interiores" or "pano" not in dados:
                continue
            x, y, r, b = dados["pano"]
            # Leia o centro de cada célula para não misturar vizinhos
            # quando a janela e o jogo têm resoluções diferentes.
            m = Model(size=(90, 90)).shader("rw.teste_bainha")
            m.uniform("u_rw_onde", (0., 0., 10.*(r-x), 10.*(b-y)))
            tela = renpy.render_to_surface(m, resize=False)
            w, h = tela.get_size()
            def peso(i, j):
                return tela.get_at((int((i+.5)*w/9), int((j+.5)*h/9)))[0]
            for i in range(9):
                for par in ((i,0), (i,8), (0,i), (8,i)):
                    assert peso(*par) == 0, (fundo, par)
            assert 0 < peso(4,7) < peso(4,6) < peso(4,4), fundo
        return True

    def rw_confere_caixilhos():
        """Com vento, a folha não pode trazer a cor do caixilho para dentro do vidro. Pontos em 1600 x 900."""
        for fundo in ("casarao_reuniao_dia", "startup_coworking_tarde", "transicao_elevador"):
            arte = bg_cobrir("images/bg/%s.png" % fundo, largura=renpy.image_size("images/bg/%s.png" % fundo)[0],
                altura=renpy.image_size("images/bg/%s.png" % fundo)[1])
            arquivo = "images/movimento/vivo_janela_%s.webp" % VIDA_LUGARES[fundo]["máscara"]
            mascara = renpy.load_surface(arquivo)
            mw, mh = mascara.get_size()
            def folha(x, y):
                return mascara.get_at((min(mw - 1, int((x + .5) * mw / 1600)), min(mh - 1, int((y + .5) * mh / 900))))[0]
            # Folha plena com caixilho ou parede a até sete pontos: é onde a cor errada entrava.
            pontos = [(x, y) for x in range(8, 1592, 2) for y in range(0, 900, 4)
                if folha(x, y) > 240 and min(folha(x - 7, y), folha(x + 7, y)) < 6]
            for efeito in ("plano", "copa"):
                if efeito == "plano":
                    plano = RwPlano(fundo, arte)
                    plano.poe(renpy.Render(1920, 1080), 1.2, 0.)
                    m = plano.modelos
                    m.uniform("u_ar_acaso", (-9., 0.))
                    campo, com, sem = "u_pl_dia", (0., 1., 0., 0.), (0., 0., 0., 0.)
                else:
                    m = Model(size=(1920, 1080)).shader("rw.vivo_copa").texture(arte).texture(Image(arquivo))
                    m.uniform("u_rw_onde", (0., 0., 1600., 900.))
                    m.uniform("u_rw_corte", (0., 1.))
                    campo, com, sem = "u_rw_pano", (.0023, 0.), (0., 0.)
                def quadro(t, vento, onde):
                    m.uniform("u_rw_tempo", t)
                    m.uniform(campo, vento)
                    renpy.display.render.invalidate(m)
                    rw_caixilho_conta[0] += 1
                    tela = renpy.render_to_surface(m, st=rw_caixilho_conta[0], resize=True)
                    w, h = tela.get_size()
                    return [[tela.get_at((int((x + .5) * w / 1600), int((y + .5) * h / 900))) for x, y in p] for p in onde]
                # As cores de folha e de vidro em volta de cada ponto. A cor de fora delas veio do caixilho.
                perto = quadro(0., sem, [[(x + a, y + b) for a in range(-8, 9, 2) for b in range(-4, 5, 2)
                    if 0 <= x + a < 1600 and 0 <= y + b < 900 and folha(x + a, y + b) > 240] for x, y in pontos])
                pior = 0
                # A rajada mais forte passa dentro destes segundos.
                for t in range(40):
                    solto = quadro(t * .6, com, [[p] for p in pontos])
                    pior = max(pior, sum(q[3] > 200 and min(max(abs(a - b) for a, b in zip(p[:3], q[:3])) for p in cores) > 45
                        for cores, (q,) in zip(perto, solto)))
                print("CAIXILHO", fundo, efeito, pior, "de", len(pontos))
                rw_caixilho_lista.append((fundo, efeito, pior, len(pontos)))
        return all(n and pior <= n * .02 for _f, _e, pior, n in rw_caixilho_lista)

    rw_caixilho_lista = []
    rw_caixilho_conta = [0]

testsuite bainhas:
    # A conta é em Python, dentro de um quadro só. Com o computador cheio ela passa de 45 s.
    setup:
        $ _test.timeout = 300
    teardown:
        $ _test.timeout = 45
    testcase rajada:
        pause until screen "main_menu"
        assert eval rw_confere_bainhas()
    testcase caixilhos:
        pause until screen "main_menu"
        assert eval rw_confere_caixilhos()

label rw_plano_visita:
    window hide
    $ renpy.scene()
    $ renpy.show("bg " + rw_cena_nome)
    "Chegada."
    "Segundo passo."
    "Depois da chegada."
    return

# O fundo passa pelos mesmos labels de evo_cenas. A grade exclui o HUD, a
# caixa de fala e o cursor. Um LED ocupa menos área que uma copa.
init python:
    def rw_mede_plano(nome, antes, camera):
        depois = rw_vivo_pontos()
        delta = [max(abs(x - y) for x, y in zip(cor, depois[p])) for p, cor in antes.items()]
        mudou = sum(d >= 2 for d in delta)
        media = sum(delta) / len(delta)
        print("MOVIMENTO", nome, camera, mudou, round(media, 4), max(delta))
        assert media <= 45., (nome, camera, media)
        rw_ciclo.soma(antes)
        rw_ciclo.soma(depois)
        return mudou >= 10 and media >= .004

    # Dois ou três níveis ninguém vê. Limites medidos em 8 s, com a câmera parada e andando: a luz larga dos lugares
    # aprovados muda 8 níveis em 5,2% da grade ou mais; vapor, folha no vidro e LED mudam 16 níveis em 0,28% ou mais.
    # O cinema escuro que parecia parado marcava 0,06% e zero.
    RW_CICLO_LARGO, RW_CICLO_NITIDO = (8, .04), (16, .002)

    def rw_adianta(segundos):
        """Leva as luzes, o vento e o travelling a outro ponto do ciclo, sem esperar."""
        inicio, posicao, velocidade = rw_movimento_marco
        store.rw_movimento_marco = (inicio, posicao + segundos, velocidade)

    class RwCiclo(python_object):
        """Quanto cada ponto variou desde limpa(). Quem já se mexe na leitura curta não percorre o resto dos 8 s."""
        def limpa(self):
            self.faixa, self.voltas, self.espera, self.vive = {}, 0, 0., None

        def soma(self, pontos):
            for p, cor in pontos.items():
                f = self.faixa.get(p)
                self.faixa[p] = (cor, cor) if f is None else (tuple(map(min, f[0], cor)), tuple(map(max, f[1], cor)))

        def percorre(self, nome, camera):
            if self.vive is not None:
                return True
            agora = renpy.display.core.get_time()
            if agora < self.espera:
                return False
            if self.voltas:
                self.soma(rw_vivo_pontos())
            faixas = [max(b - a for a, b in zip(*f)) for f in self.faixa.values()]
            areas = [sum(f >= niveis for f in faixas) / float(len(faixas)) for niveis, _area in (RW_CICLO_LARGO, RW_CICLO_NITIDO)]
            vive = areas[0] >= RW_CICLO_LARGO[1] or areas[1] >= RW_CICLO_NITIDO[1]
            if vive or self.voltas == 5:
                self.vive = vive
                print("CICLO", nome, camera, *[round(100 * a, 2) for a in areas], self.voltas)
                return True
            # A luz da sala leva dez segundos: o primeiro salto cai perto do lado oposto do ciclo.
            rw_adianta(1.5 if self.voltas else 4.)
            self.voltas, self.espera = self.voltas + 1, agora + .12
            return False

    rw_ciclo = RwCiclo()
    rw_ciclo.limpa()

    def rw_plano_gotas(fundo):
        # O mesmo instante sem e com gotas isola o vidro do vento e da luz.
        vivo = rw_movimento_ativo()
        m = vivo.modelos
        vidro = vivo.valores["vidro"]
        limites = VIDA_LUGARES[fundo]["vidros"]
        def quadro(t, ligado):
            m.uniform("u_rw_tempo", t)
            m.uniform("u_pl_vidro", (float(ligado),) + vidro[1:])
            renpy.display.render.invalidate(m)
            return renpy.render_to_surface(m, st=t + float(ligado), resize=True).copy()
        mudou = 0
        for t in (1., 3., 6.):
            a, b = quadro(t, False), quadro(t, True)
            w, h = a.get_size()
            for i in range(1, w, 6):
                for j in range(1, h, 6):
                    if a.get_at((i,j))[:3] == b.get_at((i,j))[:3]:
                        continue
                    x, y = (i+.5)*160/w, (j+.5)*90/h
                    assert any(l <= x <= r and t0 <= y <= t1 for l, t0, r, t1 in limites), (fundo, x, y)
                    mudou += 1
        print('GOTAS', fundo, mudou, vidro, limites)
        return mudou > 0

testsuite vida_lugares:
    setup:
        $ _test.timeout = 120
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ hud_avisos_limpar()
    before testcase:
        $ cam25_sai(t=0)
        $ rw_movimento_iniciar()
        $ _preferences.text_cps = 0
        # A caixa de fala maior cobre parte da grade medida.
        $ persistent.texto_maior = False
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
    teardown:
        $ _test.timeout = 45

    testcase movimento:
        # RW_PARTE="2/4" roda só o segundo quarto dos lugares. O motor lê esta linha antes do init.
        parameter fundo = sorted(b for b,d in __import__("json").load(renpy.file("data/vida_lugares.json")).items() if d["grupo"] == "interiores")[(lambda p: slice(int(p[0]) - 1, None, int(p[1])))(__import__("os").environ.get("RW_PARTE", "1/1").split("/"))]
        $ set_time(20 if "noite" in fundo else 14, 0)
        $ rw_cena_nome = fundo
        # Sem sorteio: a lâmpada que oscila uma vez por minuto não conta como vida do lugar.
        $ ar_sossega(120)
        run Jump("rw_cena_viva")
        pause until "Uma cena."
        $ rw_adianta(9.4 if isinstance(renpy.get_registered_image("bg " + fundo), RwRua) else 0)
        $ rw_ciclo.limpa()
        pause 0.18
        assert eval im_animacoes_ligadas() and renpy.showing("bg " + fundo)
        $ rw_plano_antes = rw_vivo_pontos()
        pause 0.8
        $ rw_plano_mexeu = rw_mede_plano(fundo, rw_plano_antes, False)
        # A luz pode estar no ponto de virada: espere mais antes de dizer que a cena parou.
        if eval not rw_plano_mexeu:
            pause 1.6
            $ rw_plano_mexeu = rw_mede_plano(fundo, rw_plano_antes, False)
        assert eval rw_plano_mexeu
        pause until eval rw_ciclo.percorre(fundo, False)
        assert eval rw_ciclo.vive
        run Jump("rw_cena_camera")
        pause until "Sem câmera."
        advance
        pause until "Uma cena."
        pause 0.22
        assert eval cam25_camera
        $ rw_ciclo.limpa()
        $ rw_plano_antes = rw_vivo_pontos()
        pause 0.8
        $ rw_plano_mexeu = rw_mede_plano(fundo, rw_plano_antes, True)
        if eval not rw_plano_mexeu:
            pause 1.6
            $ rw_plano_mexeu = rw_mede_plano(fundo, rw_plano_antes, True)
        assert eval rw_plano_mexeu
        pause until eval rw_ciclo.percorre(fundo, True)
        $ cam25_sai(t=0)
        assert eval rw_ciclo.vive

testsuite vida_retorno:
    setup:
        $ _test.timeout = 120
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ hud_avisos_limpar()
    before testcase:
        $ _preferences.text_cps = 0
        $ persistent.texto_maior = False
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
    teardown:
        $ renpy.unlink_save("vida_retorno")
        $ _test.timeout = 45

    testcase volta:
        # RW_PARTE="2/4" roda só o segundo quarto dos lugares. O motor lê esta linha antes do init.
        parameter fundo = sorted(b for b,d in __import__("json").load(renpy.file("data/vida_lugares.json")).items() if d["grupo"] == "interiores")[(lambda p: slice(int(p[0]) - 1, None, int(p[1])))(__import__("os").environ.get("RW_PARTE", "1/1").split("/"))]
        $ set_time(20 if "noite" in fundo else 14, 0)
        $ rw_cena_nome = fundo
        run Jump("rw_plano_visita")
        pause until "Chegada."
        advance
        pause until "Segundo passo."
        advance
        pause until "Depois da chegada."
        # O travelling de RwRua dura nove segundos. Medir durante o
        # percurso contaria o deslocamento da câmera como vida da sala.
        if eval isinstance(renpy.get_registered_image("bg " + fundo), RwRua):
            pause 9.4
        else:
            pause 3.2
        $ rw_plano_antes = rw_vivo_pontos()
        pause 0.8
        # Um brilho lento pode mudar menos de dois níveis em 0,8 s.
        # Nesse caso compare com a mesma referência após 2,4 s no total.
        $ rw_plano_mexeu = rw_mede_plano(fundo, rw_plano_antes, "segundo clique")
        if eval not rw_plano_mexeu:
            pause 1.6
        assert eval rw_plano_mexeu or rw_mede_plano(fundo, rw_plano_antes, "segundo clique")
        $ renpy.save("vida_retorno")
        $ rw_cena_nome = "cozinha_noite" if fundo != "cozinha_noite" else "quarto_noite"
        run Jump("rw_cena_viva")
        pause until "Uma cena."
        $ rw_cena_nome = fundo
        run Jump("rw_plano_visita")
        pause until "Chegada."
        if eval isinstance(renpy.get_registered_image("bg " + fundo), RwRua):
            pause 9.4
        else:
            pause 0.25
        $ rw_plano_antes = rw_vivo_pontos()
        pause 0.8
        $ rw_plano_mexeu = rw_mede_plano(fundo, rw_plano_antes, "segunda visita")
        if eval not rw_plano_mexeu:
            pause 1.6
        assert eval rw_plano_mexeu or rw_mede_plano(fundo, rw_plano_antes, "segunda visita")
        run FileLoad("vida_retorno", confirm=False, slot=True)
        pause until "Depois da chegada."
        if eval isinstance(renpy.get_registered_image("bg " + fundo), RwRua):
            pause 9.4
        else:
            pause 0.25
        assert eval renpy.showing("bg " + fundo)
        $ rw_plano_antes = rw_vivo_pontos()
        pause 0.8
        $ rw_plano_mexeu = rw_mede_plano(fundo, rw_plano_antes, "carga")
        if eval not rw_plano_mexeu:
            pause 1.6
        assert eval rw_plano_mexeu or rw_mede_plano(fundo, rw_plano_antes, "carga")

testsuite vida_acaso:
    setup:
        $ _test.timeout = 30
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ hud_avisos_limpar()
    before testcase:
        $ _preferences.text_cps = 0
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
    teardown:
        $ _test.timeout = 45

    testcase chuva:
        parameter fundo = ["joice_casa_chuva", "joice_casa_chuva_noite", "joice_sofa_chuva",
            "joice_sofa_chuva_noite", "cafe_esquina_chuva", "cafe_esquina_chuva_noite", "transito_noite"]
        $ rw_cena_nome = fundo
        run Jump("rw_cena_viva")
        pause until "Uma cena."
        pause 0.3
        $ rw_gotas_ok = rw_plano_gotas(fundo)
        assert eval rw_gotas_ok

    testcase acontecimento:
        parameter fundo = ["quarto_noite_mesa", "transito_noite", "mostra_palco", "copa_torre_maquina",
            "joice_casa_vela", "favor_cine_sala_escura", "sala_servidores_neide", "joice_sofa_chuva"]
        $ rw_cena_nome = fundo
        run Jump("rw_cena_viva")
        pause until "Uma cena."
        pause 3.2
        $ rw_evento = VIDA_LUGARES[fundo]["acontecimento"]
        $ ar_dispara(rw_evento)
        pause 0.4
        $ print("ACASO", fundo, rw_evento, AR_ACASO.nome, AR_ACASO.lugar, im_animacoes_ligadas())
        assert eval AR_ACASO.nome == rw_evento and AR_ACASO.lugar == VIDA_LUGARES[fundo]["lugar"]
        assert eval 15 <= AR_ACASO.proximo - AR_ACASO.fim <= 60
        $ rw_movimento_parar("teste_lugar")
        pause 0.7
        $ rw_plano_antes = rw_vivo_pontos()
        pause 0.35
        $ rw_parou = rw_plano_antes == rw_vivo_pontos()
        $ rw_movimento_seguir("teste_lugar")
        assert eval rw_parou
        $ renpy.scene()
        assert eval rw_movimento_ativo() is None
