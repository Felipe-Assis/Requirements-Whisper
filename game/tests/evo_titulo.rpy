# Tela de título: letreiro, opções que acendem a mesa e a varanda que se mexe (ui/styles/titulo_vivo.rpy).
#   RW_INSPECAO_DIR = pasta das capturas; sem ela, nada é gravado.
# No celular: RW_CELULAR=1 RENPY_VARIANT="phone small touch mobile web".
init 5 python:
    import os

    # Recortes da pintura (1672 x 941) e quanto cada um tem de mudar: média da diferença e parte dos pontos que muda.
    RW_TI_REGIOES = {
        "cipó": ((15, 20, 110, 230), 2.5, .10), "copa rosa": ((625, 260, 715, 300), 1, .05), "buganvília": ((455, 110, 560, 260), 2.5, .15),
        "vaso": ((400, 370, 560, 560), 1.5, .08), "gato": ((570, 448, 690, 500), .8, .03), "nuvens": ((1150, 5, 1540, 70), 1.2, .05),
        "água": ((1320, 165, 1560, 200), 1.5, .08), "esteira do sol": ((1595, 155, 1645, 200), 3, .15), "barca": ((1130, 275, 1290, 306), 2, .05),
        "sol na parede": ((250, 250, 360, 520), 3, .12), "sol na mesa": ((700, 550, 770, 580), 1.5, .08), "sol na madeira": ((1560, 540, 1672, 620), 2, .08),
        "luminária": ((830, 285, 872, 322), 1, .03), "letreiro": ((50, 50, 560, 180), .5, .01)}

    RW_TI_FIXOS = [(575, 252, 604, 288), (625, 180, 655, 205), (670, 185, 690, 240), (790, 425, 1100, 432), (560, 690, 740, 840), (930, 600, 1200, 730), (1310, 350, 1520, 480)]

    def rw_ti_cap(nome):
        pasta = os.environ.get("RW_INSPECAO_DIR")
        if pasta:
            os.makedirs(pasta, exist_ok=True)
            renpy.screenshot(os.path.join(pasta, nome + ("_cel" if renpy.variant("touch") else "") + ".png"))

    def rw_ti_foto():
        """O quadro que está na tela, com 1672 pontos de largura: um por ponto da pintura."""
        import renpy.pygame as pygame
        tela = renpy.display.draw.screenshot(renpy.display.interface.surftree)
        return pygame.transform.smoothscale(tela, (1672, 941)).copy()

    def rw_ti_muda(a, b, onde, passo=2):
        x0, y0, x1, y1 = onde
        difs = [max(abs(i - j) for i, j in zip(a.get_at((x, y))[:3], b.get_at((x, y))[:3])) for x in range(x0, x1, passo) for y in range(y0, y1, passo)]
        return sum(difs) / float(len(difs)), sum(d > 8 for d in difs) / float(len(difs))

    # O miolo de cada objeto, longe da borda e dos vizinhos.
    RW_TI_MIOLOS = {"nav_comecar": (560, 690, 740, 840), "nav_carregar": (930, 600, 1200, 730), "nav_preferencias": (1310, 350, 1520, 480),
        "nav_finais": (1380, 640, 1430, 700), "nav_sobre": (860, 495, 1000, 545), "nav_ajuda": (1420, 540, 1470, 580), "nav_sair": (320, 620, 430, 800)}

    def rw_ti_clareou(a, b):
        """Quanto cada objeto clareou (+) ou escureceu (-), de 0 a 255."""
        def media(f, r):
            v = [sum(f.get_at((x, y))[:3]) / 3. for x in range(r[0], r[2], 3) for y in range(r[1], r[3], 3)]
            return sum(v) / len(v)
        return {k: round(media(b, r) - media(a, r), 1) for k, r in RW_TI_MIOLOS.items()}

    def rw_ti_parados(fotos):
        """Regiões que mudam menos do que o combinado, entre o par de fotos que mais mudou."""
        faltam = []
        for nome, (onde, media, parte) in RW_TI_REGIOES.items():
            m = [rw_ti_muda(a, b, onde) for a, b in zip(fotos, fotos[1:])]
            m = (max(i for i, _ in m), max(j for _, j in m))
            print("RW_TI movimento %s: media %.2f, pontos %.0f%%" % (nome, m[0], 100 * m[1]))
            if m[0] < media or m[1] < parte:
                faltam.append(nome)
        return faltam

    def rw_ti_opcoes():
        """As opções na tela, com a área de toque: {id: (x, y, largura, altura)}."""
        return {i: (f.x, f.y, f.w, f.h) for i in TITULO_OBJETOS for f in renpy.display.focus.focus_list
            if renpy.get_widget("main_menu", i) in (f.widget, getattr(f.widget, "child", None))}

    def rw_ti_caixas():
        caixas = {"nome": (48, 50, 600, 169)}
        for ident, x, y in (("titulo_apoio", 57, 228), ("titulo_versao", None, None)):
            w, h = renpy.render(renpy.get_widget("main_menu", ident), 1920, 1080, 0, 0).get_size()
            caixas[ident] = (1920 - 28 - w if x is None else x, 1080 - 18 - h if y is None else y, w, h)
        caixas.update(rw_ti_opcoes())
        return caixas

    def rw_ti_sobrepostas():
        caixas = list(rw_ti_caixas().items())
        return [(a, b) for i, (a, (x, y, w, h)) in enumerate(caixas) for b, (x2, y2, w2, h2) in caixas[i + 1:]
            if min(x + w, x2 + w2) - max(x, x2) > 1 and min(y + h, y2 + h2) - max(y, y2) > 1]

    def rw_ti_fora():
        return [n for n, (x, y, w, h) in rw_ti_caixas().items() if x < 0 or y < 0 or x + w > 1920 or y + h > 1080]

    def rw_ti_luminancia(cor):
        v = [c / 255. for c in cor[:3]]
        v = [c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4 for c in v]
        return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]

    def rw_ti_contraste(foto, caixas):
        """O pior contraste do texto de cada caixa sobre o fundo sem texto."""
        k = 1672 / 1920.
        pior = {}
        for nome, (x, y, w, h) in caixas.items():
            tinta = rw_ti_luminancia((0xef, 0xe6, 0xcf) if nome == "titulo_versao" else (0xf6, 0xed, 0xd8))
            fundo = sorted(rw_ti_luminancia(foto.get_at((min(1671, int(i * k)), min(940, int(j * k))))) for i in range(int(x), int(x + w), 2) for j in range(int(y), int(y + h), 2))
            pior[nome] = (tinta + .05) / (fundo[-1] + .05)
        return pior

    def rw_ti_mostrar_finais(sim):
        if sim:
            store.rw_ti_total = finais_album_total
            store.finais_album_total = lambda: (1, 9)
        elif hasattr(store, "rw_ti_total"):
            store.finais_album_total = store.rw_ti_total
            del store.rw_ti_total
        renpy.restart_interaction()

    class RwTiPassada(object):
        """O foco correndo pela lista; guarda o escuro do quadro e a força da luz mais forte."""
        def __init__(self, quem):
            self.quem, self.escuros, self.forcas, self.acabou, self.quando = list(quem), [], [], False, 0
            config.periodic_callbacks.append(self)

        def __call__(self):
            agora = renpy.display.core.get_time()
            if self.acabou or agora - self.quando < .05:
                return
            if self.quando:
                self.escuros.append(titulo_varanda.escuro)
                self.forcas.append(max([f for _a, f in titulo_varanda.luzes.values()] + [0.]))
            self.quando = agora
            if self.quem:
                renpy.set_focus("main_menu", self.quem.pop(0))
            else:
                self.acabou = True

    class RwTiFilme(object):
        """Um quadro a cada 1/20 s do relógio da varanda, com o foco passeando pelas opções."""
        def __init__(self, roteiro, fim):
            self.roteiro, self.fim, self.quadro, self.espera = dict(roteiro), fim, 0, 2
            self.pasta = os.path.join(os.environ["RW_INSPECAO_DIR"], "filme")
            os.makedirs(self.pasta, exist_ok=True)
            titulo_vida.preso = 0.
            config.periodic_callbacks.append(self)

        def __call__(self):
            if self.quadro >= self.fim:
                return
            self.espera -= 1
            if self.espera > 0:
                return
            self.espera = 2
            import renpy.pygame as pygame
            tela = renpy.display.draw.screenshot(renpy.display.interface.surftree)
            pygame.image.save(pygame.transform.smoothscale(tela, (1280, 720)), os.path.join(self.pasta, "%03d.jpg" % self.quadro))
            self.quadro += 1
            titulo_vida.preso = self.quadro / 20.
            if self.quadro in self.roteiro:
                quem = self.roteiro[self.quadro]
                if quem:
                    renpy.set_focus("main_menu", quem)
                else:
                    renpy.display.focus.clear_focus()

# O fundo sem letra nenhuma, para medir o contraste.
screen rw_ti_fundo():
    zorder 300
    add titulo_varanda
    add TITULO_VEU xysize (1920, 1080)

testsuite evo_titulo:
    before testcase:
        $ _preferences.transitions = 2
        $ persistent.vida_movimento = True
        $ persistent.texto_maior = False
        $ titulo_vida.preso = None
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Language(None)
        run ShowMenu("main_menu")
        pause 0.6

    after testcase:
        run Hide("rw_ti_fundo")
        $ rw_ti_mostrar_finais(False)
        $ titulo_vida.preso = None
        $ persistent.vida_movimento = True
        $ persistent.texto_maior = False
        $ _preferences.transitions = 0
        run Language(None)
        if not screen "main_menu":
            keysym "K_ESCAPE"
        pause until screen "main_menu"

    testcase letreiro_e_versao:
        pause 1.5
        $ rw_ti_cap("depois")
        assert eval renpy.get_widget("main_menu", "titulo_apoio").text == ["Oito semanas para se virar no Rio"]
        assert eval renpy.get_widget("main_menu", "titulo_versao").text == [config.version]
        assert eval "The Requirements Whisperer" in renpy.get_widget("main_menu", "titulo_nome")._tts_all(False)

    testcase nada_se_sobrepoe:
        parameter lingua = [None, "english"]
        parameter maior = [False, True]
        parameter finais = [False, True]
        $ persistent.texto_maior = maior
        $ rw_ti_mostrar_finais(finais)
        run Language(lingua)
        $ renpy.restart_interaction()
        pause 0.8
        $ print("RW_TI caixas", lingua, maior, finais, rw_ti_caixas())
        $ rw_ti_cap("%s%s%s" % (lingua or "portugues", "_maior" if maior else "", "_finais" if finais else ""))
        assert eval rw_ti_sobrepostas() == []
        assert eval rw_ti_fora() == []
        assert eval ("nav_finais" in rw_ti_opcoes()) == finais
        assert eval len(rw_ti_opcoes()) == (4 if renpy.variant("touch") else 6) + finais
        # No navegador do celular o botão ≡ da página ocupa 44 px da borda esquerda: 127 unidades numa tela de 667 x 375.
        assert eval min(x for x, _y, _w, _h in rw_ti_opcoes().values()) >= (118 if renpy.variant("touch") else 0)
        assert eval min(h for _x, _y, _w, h in rw_ti_opcoes().values()) >= (112 if renpy.variant("touch") else 60)

    testcase contraste:
        $ rw_ti_mostrar_finais(True)
        $ persistent.texto_maior = True
        run Language("english")
        $ renpy.restart_interaction()
        pause 0.8
        # O nome do jogo é um desenho grande; conta o texto corrido.
        $ rw_ti_c = {k: v for k, v in rw_ti_caixas().items() if k != "nome"}
        run Show("rw_ti_fundo")
        $ titulo_vida.preso = 2.
        pause 0.4
        $ rw_ti_p = [rw_ti_contraste(rw_ti_foto(), rw_ti_c)]
        $ titulo_vida.preso = 31.
        pause 0.4
        $ rw_ti_p.append(rw_ti_contraste(rw_ti_foto(), rw_ti_c))
        $ titulo_vida.preso = 77.
        pause 0.4
        $ rw_ti_p.append(rw_ti_contraste(rw_ti_foto(), rw_ti_c))
        # A mochila acesa fica ao lado das opções. Na web não há Sair.
        if eval "nav_sair" in rw_ti_opcoes():
            $ renpy.set_focus("main_menu", "nav_sair")
            $ titulo_vida.preso = None
            pause 1.0
            assert eval list(titulo_varanda.luzes) == ["nav_sair"]
            $ rw_ti_p.append(rw_ti_contraste(rw_ti_foto(), rw_ti_c))
        $ print("RW_TI contraste", {k: round(min(p[k] for p in rw_ti_p), 2) for k in rw_ti_c})
        assert eval min(min(p.values()) for p in rw_ti_p) >= 4.5

    testcase opcao_acende_objeto:
        parameter quem = ["nav_comecar", "nav_carregar", "nav_preferencias", "nav_finais", "nav_sobre", "nav_ajuda", "nav_sair"]
        $ rw_ti_mostrar_finais(True)
        $ renpy.display.focus.clear_focus()
        pause 1.0
        assert eval quem in rw_ti_opcoes() or renpy.variant("touch") and quem in ("nav_ajuda", "nav_sair")
        if eval quem in rw_ti_opcoes():
            $ rw_ti_a = rw_ti_foto()
            $ renpy.set_focus("main_menu", quem)
            pause 1.6
            $ rw_ti_cap("foco_" + TITULO_OBJETOS[quem]["nome"])
            # O objeto da opção fica mais claro, e nenhum outro.
            $ rw_ti_l = rw_ti_clareou(rw_ti_a, rw_ti_foto())
            $ print("RW_TI luz", quem, titulo_foco(), renpy.get_mouse_pos(), rw_ti_l)
            assert eval titulo_foco() == quem and list(titulo_varanda.luzes) == [quem]
            assert eval rw_ti_l[quem] > 2 and max(v for k, v in rw_ti_l.items() if k != quem) < 0
            $ renpy.display.focus.clear_focus()
            pause 1.1
            assert eval titulo_varanda.luzes == {}
            # O mouse acende do mesmo jeito.
            move id quem
            pause 0.5
            assert eval titulo_foco() == quem and list(titulo_varanda.luzes) == [quem] and titulo_varanda.luzes[quem][1] == 1.
            move pos (1000, 30)

    testcase passar_depressa_nao_pisca:
        $ rw_ti_mostrar_finais(True)
        $ renpy.display.focus.clear_focus()
        pause 1.0
        # Uma opção a cada 0,05 s, duas vezes pela lista: o escuro só pode subir, aos poucos, e nenhum objeto chega a acender.
        $ rw_ti_v = [q for i in range(2) for q in TITULO_OBJETOS if q in rw_ti_opcoes()]
        $ rw_ti_e = RwTiPassada(rw_ti_v)
        pause until eval rw_ti_e.acabou
        $ config.periodic_callbacks.remove(rw_ti_e)
        $ print("RW_TI passada", [round(x, 2) for x in rw_ti_e.escuros], round(max(rw_ti_e.forcas), 2))
        assert eval len(rw_ti_e.escuros) > 8 and all(0 <= b - a < .5 for a, b in zip(rw_ti_e.escuros, rw_ti_e.escuros[1:]))
        assert eval max(rw_ti_e.forcas) < .45

    testcase quadros_por_segundo:
        $ renpy.display.focus.clear_focus()
        pause 0.5
        $ config.performance_window = 3.0
        $ renpy.display.interface.frame_times = []
        $ renpy.set_focus("main_menu", "nav_comecar")
        pause 2.5
        $ rw_ti_t = list(renpy.display.interface.frame_times)
        $ rw_ti_q = (len(rw_ti_t) - 1) / (rw_ti_t[-1] - rw_ti_t[0])
        $ print("RW_TI quadros por segundo: %.1f" % rw_ti_q)
        assert eval rw_ti_q >= 50

    testcase teclado_percorre:
        # A seta leva de uma opção à seguinte, e a luz vai junto.
        $ renpy.set_focus("main_menu", "nav_comecar")
        pause 0.4
        assert eval titulo_foco() == "nav_comecar"
        keysym "K_DOWN"
        pause 0.4
        assert eval titulo_foco() == "nav_carregar"
        keysym "K_RETURN"
        pause until not screen "main_menu"
        keysym "K_ESCAPE"
        pause until screen "main_menu"

    testcase um_clique_abre:
        # Um clique ou um toque basta; a luz não pede um segundo.
        click id "nav_sobre"
        pause until screen "about"
        keysym "K_ESCAPE"
        pause until screen "main_menu"

    testcase tudo_se_mexe:
        $ renpy.display.focus.clear_focus()
        $ titulo_vida.preso = 3.
        pause 1.2
        $ rw_ti_f = [rw_ti_foto()]
        $ titulo_vida.preso = 4.4
        pause 0.4
        $ rw_ti_f.append(rw_ti_foto())
        $ titulo_vida.preso = 9.
        pause 0.4
        $ rw_ti_f.append(rw_ti_foto())
        $ titulo_vida.preso = 22.
        pause 0.4
        $ rw_ti_f.append(rw_ti_foto())
        $ titulo_vida.preso = 60.
        pause 0.4
        $ rw_ti_f.append(rw_ti_foto())
        assert eval rw_ti_parados(rw_ti_f) == []
        # O que é de pedra fica no lugar: janelas do prédio, guarda-corpo, e os papéis da mesa.
        $ rw_ti_x = [round(max(rw_ti_muda(a, b, r)[1] for a, b in zip(rw_ti_f, rw_ti_f[1:])), 3) for r in RW_TI_FIXOS]
        $ print("RW_TI fixos", rw_ti_x)
        assert eval max(rw_ti_x) < .02

    testcase parado_sem_movimento:
        $ persistent.vida_movimento = False
        run ShowMenu("main_menu")
        $ renpy.display.focus.clear_focus()
        pause 1.0
        $ rw_ti_a = rw_ti_foto()
        $ rw_ti_cap("sem_movimento")
        pause 1.5
        assert eval rw_ti_muda(rw_ti_a, rw_ti_foto(), (0, 0, 1672, 941), 5) == (0., 0.)
        # O foco continua acendendo o objeto, de uma vez.
        $ renpy.set_focus("main_menu", "nav_comecar")
        pause 0.35
        $ rw_ti_b = rw_ti_foto()
        $ rw_ti_cap("sem_movimento_foco")
        assert eval rw_ti_muda(rw_ti_a, rw_ti_b, (480, 640, 840, 860), 5)[1] > .2
        pause 0.8
        assert eval rw_ti_muda(rw_ti_b, rw_ti_foto(), (0, 0, 1672, 941), 5) == (0., 0.)

# Não é prova: grava os quadros do filme de demonstração.
testsuite evo_titulo_filme:
    enabled False
    before testcase:
        $ _preferences.transitions = 2
        pause until screen "main_menu"

    testcase filme:
        $ renpy.display.focus.clear_focus()
        $ rw_ti_mostrar_finais(True)
        $ titulo_vida.recomeca()
        $ rw_ti_filme = RwTiFilme([(28, "nav_comecar"), (58, "nav_carregar"), (84, "nav_preferencias"), (104, "nav_finais"), (124, "nav_sobre"), (142, "nav_ajuda"), (160, "nav_sair"), (178, None)], 200)
        run ShowMenu("main_menu")
        pause until eval rw_ti_filme.quadro >= 200
        $ config.periodic_callbacks.remove(rw_ti_filme)
        $ titulo_vida.preso = None
        $ rw_ti_mostrar_finais(False)
        $ _preferences.transitions = 0
