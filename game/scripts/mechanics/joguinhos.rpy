init -2 python in jogos_regras:
    import math

    # python_object: a partida muda dezenas de vezes por segundo e não entra na volta de falas nem no save.
    class Estado(python_object):
        def __init__(self, **k):
            self.__dict__.update(k)

        def copia(self):
            novo = Estado()
            for k, v in self.__dict__.items():
                if isinstance(v, Estado):
                    v = v.copia()
                elif isinstance(v, python_list):
                    v = [z.copia() if isinstance(z, Estado) else z for z in v]
                novo.__dict__[k] = v
            return novo

    class Entrada(python_object):
        """x: para onde o dedo aponta, ou None. dir: -1, 0 ou 1. acao: apertou agora. segura: está apertando."""
        def __init__(self, x=None, dir=0, acao=False, segura=False):
            self.x, self.dir, self.acao, self.segura = x, dir, acao, segura

    def lim(v, a, b):
        return max(a, min(b, v))

    def sinal(v):
        return (v > 0) - (v < 0)

    def semente(n):
        return (int(abs(n)) % 2147483646 + 1) * 48271 % 2147483647

    def sorte(J):
        J.z = J.z * 16807 % 2147483647
        return J.z / 2147483647.0

    def mexe(J, e, dt, a, b):
        calma = J.modo == "calma"
        if e.x is not None:
            J.x += lim(e.x - J.x, -1100 * dt, 1100 * dt)
        elif e.dir:
            J.vel = min(340 if calma else 640, (J.vel or (90 if calma else 230)) + (500 if calma else 2400) * dt)
            J.x += e.dir * J.vel * dt
        else:
            J.vel = 0
        J.x = lim(J.x, a, b)



init -1 python in jogos:
    import math, random, time
    import pygame
    import store
    import store.jogos_regras as regras
    from renpy.display.matrix import Matrix2D

    lim, sinal, Estado = regras.lim, regras.sinal, regras.Estado

    # A tela do celular nos protótipos e onde ela fica no quadro de 1920 por 1080.
    W, H, PX, PY = 612, 1008, 144, 36
    PASTA = "images/evolucao/joguinhos/"
    CANAIS = ("jogos_1", "jogos_2", "jogos_3", "jogos_4")
    # Cada arquivo de jogo põe aqui o que é dele: nova, passo, anda, eventos, anima, desenha, botoes, inicio e pronto.
    ARTE = python_dict()
    # Desenhos parados da capa, por nome.
    PARADO = python_dict()

    # O motor descarta os eventos de dedo que o jogo não pede. Sem eles, dois dedos viram um mouse só.
    store.config.pygame_events += [pygame.FINGERDOWN, pygame.FINGERMOTION, pygame.FINGERUP]

    for _c in CANAIS + ("jogos_colunas",):
        renpy.music.register_channel(_c, mixer="sfx", loop=False)

    # ---------------------------------------------------------------- estado e tabela
    def nome(cid):
        n = __(getattr(store, "NOME_" + cid.upper(), cid))
        return n.split()[0] if cid.startswith("copa_") else n

    def semana():
        return lim(max(store.agenda_semana_atual, store.im_semana_atual), 1, 8)

    def tem_contato(cid):
        return bool(getattr(store, "contato_" + cid, False))

    def lista():
        """Os jogos que aparecem no aplicativo: os baixados e os que já tiveram convite."""
        return [j for j in ORDEM if j in store.jogos_tem or semana() >= COMECO[j]]

    def convite(jogo):
        c = CONVITE[jogo]
        return c.get("todas") or c.get(store.current_route()) or c["saude"]

    def parceiros():
        d = DUPLAS.get(store.current_route(), DUPLAS["saude"])
        return [c for c in d] + [c for c in DUPLAS["cidade"] if tem_contato(c)]

    def dupla():
        return store.jogos_dupla if store.jogos_dupla in parceiros() else "npc_roommate"

    def recorde(jogo):
        """O melhor número da pessoa, ou None se ela nunca terminou uma partida."""
        if jogo != "frescobol":
            return store.jogos_recorde.get(jogo)
        p = [v[0] for k, v in store.jogos_recorde.items() if k.startswith("frescobol:")]
        return max(p) if p else None

    def cortes(jogo):
        return dict(louca=regras.L, frescobol=regras.F, pombo=regras.P)[jogo]["NIV"]

    def nivel_de(jogo, pts):
        return max(1, sum(1 for v in cortes(jogo) if pts >= v))

    def nivel(jogo):
        pts = recorde(jogo) or 0
        return regras.louca_nivel(pts, store.louca_rodadas) if jogo == "louca" else nivel_de(jogo, pts)

    def _aparece(x):
        e = x.get("exige")
        if e == "sempre":
            return True
        if e == "leo":
            return store.louca_sabe_leo
        return all(tem_contato(c) for c in ((e,) if e else x["quem"]))

    def _pontos(x, i):
        if x["quem"] == ("npc_roommate",):
            if store.jogos_epilogo:
                return x["epilogo"]
            return x["sabendo"][i] if store.louca_sabe_leo else x["pontos"][i]
        if x["quem"] == ("leo",) and store.leo_revanche and i >= 4:
            return store.leo_revanche
        return x["pontos"][i]

    def _quando(x, i, n):
        if i + 3 in x.get("parou", ()):
            return _("semana passada")
        if x.get("quando"):
            return x["quando"]
        if i and x["pontos"][i - 1] == x["pontos"][i]:
            return _("faz uns dias")
        return (_("hoje"), _("ontem"), _("anteontem"))[(n + i) % 3]

    def _nomes(x):
        if x.get("mostra"):
            return __(x["mostra"])
        l = [nome(c) for c in x["quem"]]
        return __("%s e %s") % (l[0], l[1]) if len(l) > 1 else l[0]

    def _linhas_de(jogo):
        g = RECORDES[jogo]
        return g["todas"] + g.get(store.current_route(), [])

    def linhas(jogo):
        """A tabela de hoje, do maior para o menor. Sem posição, sem seta e sem aviso de que alguém passou."""
        i = max(0, semana() - 3)
        l = []
        for n, x in enumerate(_linhas_de(jogo)):
            if x["pontos"][i] is None or not _aparece(x):
                continue
            quem = _nomes(x)
            curto = quem
            if x.get("apelido"):
                curto = quem if store.jogos_segredo else x["apelido"]
                quem = "%s (%s)" % (quem, x["apelido"]) if store.jogos_segredo else x["apelido"]
            l.append(Estado(nome=quem, curto=curto, pts=_pontos(x, i), seq=x["seguidas"][i] if x.get("seguidas") else None,
                quando=_quando(x, i, n), eu=False, cao=x.get("cao", False)))
        for k, v in store.jogos_recorde.items():
            if k == jogo:
                l.append(Estado(nome=__("Você"), curto="", pts=v, seq=None, quando=_("sua melhor rodada"), eu=True, cao=False))
            elif k.startswith(jogo + ":"):
                l.append(Estado(nome=__("Você e %s") % nome(k.split(":")[1]), curto="", pts=v[0], seq=v[1],
                    quando=_("a melhor de vocês"), eu=True, cao=False))
        return sorted(l, key=lambda x: (-x.pts, not x.eu))

    def escada(jogo):
        """Durante a partida, o próximo número da lista, com o recorde da pessoa no meio."""
        l = [(x.pts, _("Próximo: %s")) for x in linhas(jogo) if not x.eu and not x.cao]
        if recorde(jogo):
            l.append((recorde(jogo), _("Recorde: %s")))
        return sorted(l)

    def passados(jogo, antes, pts):
        return [x.curto for x in linhas(jogo) if not x.eu and antes <= x.pts < pts]

    def frase_passou(jogo, l):
        if not l:
            return ""
        quem = l[0] if len(l) == 1 else __("%s e %s") % (", ".join(l[:-1]), l[-1])
        return (__("Vocês passaram %s.") if jogo == "frescobol" else __("Você passou %s.")) % quem

    def frase_meta(jogo):
        """Quem falta passar."""
        pts = recorde(jogo) or 0
        l = [x for x in linhas(jogo) if not x.eu and not x.cao and x.pts > pts]
        if not l:
            return __("Você está no alto da lista.")
        x = l[-1]
        t = (__("%s fizeram %s.") if x.seq is not None else __("%s fez %s.")) % (x.curto, x.pts)
        return t + " " + __("Você fez %s.") % pts if pts else t

    def dono_720():
        """O 720 começa no nome do Rafa. Quem descobre o segredo vê a lista mudar para o Léo."""
        if not store.louca_sabe_leo:
            return nome("npc_roommate"), regras.L["META"]
        return __("Léo"), store.leo_revanche if store.leo_revanche and semana() >= 7 else regras.L["META"]

    # ---------------------------------------------------------------- som e voz
    def movimento():
        return bool(store.persistent.vida_movimento) and store._preferences.transitions != 0

    def toca(arquivo):
        if store.jogos_som:
            mesa.canal = (mesa.canal + 1) % len(CANAIS)
            renpy.music.play("audio/joguinhos/%s.wav" % arquivo, channel=CANAIS[mesa.canal])

    def cala(tudo=False):
        for c in (CANAIS if tudo else ()) + ("jogos_colunas",):
            renpy.music.stop(channel=c, fadeout=0)

    def troca_som():
        store.jogos_som = not store.jogos_som
        if store.jogos_som:
            toca("comum-sino2")
        else:
            cala(True)
        renpy.retain_after_load()

    # ---------------------------------------------------------------- pincel
    # Tudo o que se repete fica guardado: um quadro só cola imagens prontas, sem redesenhar nenhuma.
    _imagens, _tintas, _textos = python_dict(), python_dict(), python_dict()
    RAIOS = (4, 8, 12, 14, 16, 18, 20, 24, 26, 30, 46)
    ALTURA_LETRA = .93

    def imagem(n):
        d = _imagens.get(n)
        if d is None:
            d = _imagens[n] = renpy.displayable(PASTA + n + "@2.webp")
        return d

    def _tinta(raio, cor):
        d = _tintas.get((raio, cor))
        if d is None and not raio:
            d = _tintas[raio, cor] = store.Solid(cor)
        elif d is None:
            c = store.Color(cor)
            d = _tintas[raio, cor] = store.Transform(store.Frame(imagem("comum/r%d" % raio), raio + 1, raio + 1),
                matrixcolor=store.TintMatrix(c.replace_opacity(1.0)), alpha=c.alpha)
        return d

    def _letra(t, p, cor, borda, o):
        k = (t, p, cor, borda)
        d = _textos.get(k)
        if d is None:
            if len(_textos) > 600:
                _textos.clear()
            x = renpy.text.text.Text(t, style="_text", size=p, font=store.gui.interface_text_font, bold=True, color=cor, outlines=[(o, borda, 0, 0)] if borda else [],
                substitute=False, layout="nobreak")
            d = _textos[k] = (x, x.size()[0] - 2 * o)
        return d

    def largura(t, p):
        return _letra(t, p, "#fff", None, 0)[1]

    class Pena(python_object):
        """Cola imagens, retângulos e letras num Render. As medidas são as do protótipo: 612 por 1008."""
        def __init__(self, rv, maior=False):
            self.rv, self.maior = rv, maior

        def _gira(self, cr, x, y, dx, dy, e, ey, r, a):
            """dx, dy: a origem dentro da imagem. A volta de Matrix2D leva a origem para (x, y)."""
            c, s = math.cos(r), math.sin(r)
            m = renpy.Render(*cr.get_size())
            m.reverse = Matrix2D(e * c, -ey * s, e * s, ey * c)
            m.forward = Matrix2D(c / e, s / e, -s / ey, c / ey)
            self._apaga(m, a)
            m.subpixel_blit(cr, (0.0, 0.0))
            self.rv.subpixel_blit(m, (x - e * c * dx + ey * s * dy, y - e * s * dx - ey * c * dy))

        def _apaga(self, m, a):
            if a < 1:
                m.alpha = a
                m.add_shader("renpy.alpha")
                m.add_uniform("u_renpy_alpha", a)
                m.add_uniform("u_renpy_over", 1.0)

        def img(self, n, x, y, e=1.0, ey=None, r=0.0, a=1.0, canto=False):
            """n: imagem com a origem no centro, ou no canto. e, ey: escala. r: giro. a: opacidade."""
            cr = renpy.render(imagem(n), W, H, 0, 0)
            w, h = cr.get_size()
            dx, dy = (0, 0) if canto else (w / 2.0, h / 2.0)
            ey = e if ey is None else ey
            if e == 1 and ey == 1 and not r and a >= 1:
                self.rv.subpixel_blit(cr, (float(x - dx), float(y - dy)))
            elif a > 0 and e and ey:
                self._gira(cr, x, y, dx, dy, e, ey, r, a)

        def pedaco(self, forma, cor, x, y, e, r=0.0, a=1.0):
            """Um disco (raio 10) ou um quadradinho (10 por 7) na cor pedida."""
            d = _tintas.get((forma, cor))
            if d is None:
                d = _tintas[forma, cor] = store.Transform(imagem("comum/" + forma), matrixcolor=store.TintMatrix(cor))
            cr = renpy.render(d, W, H, 0, 0)
            w, h = cr.get_size()
            if a > 0 and e:
                self._gira(cr, x, y, w / 2.0, h / 2.0, e, e, r, a)

        def ret(self, x, y, w, h, raio, cor):
            raio = max([r for r in RAIOS if r <= min(raio, w / 2.0 - 1, h / 2.0 - 1)] or [0])
            if w > 0 and h > 0:
                self.rv.subpixel_blit(renpy.render(_tinta(raio, cor), int(round(w)), int(round(h)), 0, 0), (float(x), float(y)))

        def caixa(self, x, y, w, h, raio, cor, borda, l=5):
            m = l / 2.0
            self.ret(x - m, y - m, w + l, h + l, raio + 2, borda)
            self.ret(x + m, y + m, w - l, h - l, max(4, raio - 2), cor)

        def corpo(self, p):
            return int(round(p * 1.15)) if self.maior and p <= 34 else p

        def txt(self, t, x, y, p, cor, al=.5, borda=None, a=1.0, maximo=None):
            """y é a linha de base. al: 0 esquerda, .5 centro, 1 direita."""
            p = self.corpo(p)
            if maximo and largura(t, p) > maximo:
                p = int(p * maximo / float(largura(t, p)))
            o = int(round(p * .13)) if borda else 0
            d, w = _letra(t, p, cor, borda, o)
            cr = renpy.render(d, 2000, 600, 0, 0)
            if a < 1:
                m = renpy.Render(*cr.get_size())
                self._apaga(m, a)
                m.blit(cr, (0, 0))
                cr = m
            self.rv.subpixel_blit(cr, (float(x - w * al - o), float(y - p * ALTURA_LETRA - o)))

        def faixa(self, t, y, cor, letra, borda):
            w = min(W - 12, largura(t, self.corpo(26)) + 44)
            self.caixa((W - w) / 2.0, y, w, 48, 24, cor, borda, 4)
            self.txt(t, W / 2, y + 34, 26, letra, maximo=w - 30)

        def aviso(self, t, cor, claro, base):
            """A ajuda no meio da tela, com a parte de baixo em base."""
            l = t.split("|")
            p = self.corpo(26)
            v = p + 8
            w = min(W - 16, max(largura(z, p) for z in l) + 44)
            h = len(l) * v + 20
            self.caixa((W - w) / 2.0, base - h, w, h, 16, cor, claro, 3)
            for i, z in enumerate(l):
                self.txt(z, W / 2, base - h + p + 11 + i * v, 26, "#fff", maximo=w - 24)

        def balao(self, t, x, y, traco, bico, baixo=False):
            """A fala de alguém da tela. A ponta do bico fica em (x, y)."""
            l = t.split("|")
            p = self.corpo(26)
            w = max(largura(z, p) for z in l) + 34
            h = len(l) * (p + 7) + 18
            cx = lim(x, w / 2.0 + 12, W - w / 2.0 - 12)
            by = y + 16 if baixo else max(110, y - 16 - h)
            if not baixo:
                y = by + h + 16
            self.caixa(cx - w / 2.0, by, w, h, 16, "#fff", traco)
            bx = lim(x, cx - w / 2.0 + 26, cx + w / 2.0 - 26)
            self.img("comum/bico-" + bico, bx, by - 7 if baixo else by + h + 7, e=1 if x > cx else -1, ey=-1 if baixo else 1)
            for i, z in enumerate(l):
                self.txt(z, cx, by + p + 8 + i * (p + 7), 26, traco)

    # ---------------------------------------------------------------- efeitos de tela, separados das regras
    class Tela(python_object):
        def __init__(self, jogo, par):
            self.t = 0.0
            self.textos, self.pedacos, self.foge, self.rastro, self.cai = python_list(), python_list(), python_list(), python_list(), python_list()
            self.fala = self.dica = self.anun = self.placa = self.caida = self.pv = None
            self.bv = self.bp = self.pulo = self.alegre = self.triste = self.susto = self.sind0 = self.fim = 0.0
            self.quem, self.gente, self.recado = "", par, ""
            # Até quando a última fala deve durar, no relógio da tela.
            self.livre = 0.0
            self.la, self.ld, self.pvx, self.pvn, self.mira = 1, 1.0, -1, -1, False
            self.nivel, self.rec = nivel(jogo), escada(jogo)
            self.mov = movimento()

        def sobe(self, t, x, y, p=30, cor="#fff6e0", borda="#1f2a44", v=1.0):
            self.textos.append(Estado(t=t, x=x, y=y, p=p, cor=cor, borda=borda, v=v))

        def espalha(self, x, y, n, cores, l=30, f=320, s=240, redondo=False, v=.6):
            if self.mov:
                for i in range(n):
                    self.pedacos.append(Estado(x=x + (random.random() - .5) * l, y=y, vx=(random.random() - .5) * f,
                        vy=-(60 + random.random() * s), r=random.random() * 6, s=5 + random.random() * 8,
                        cor=cores[i % len(cores)], v=v, v0=v, redondo=redondo))

        def diz(self, t, d=2.2):
            self.fala = Estado(t=__(t), v=d)

        def anima(self, dt):
            self.t += dt
            for k in ("bv", "bp", "pulo", "alegre", "triste", "susto"):
                v = getattr(self, k)
                if v > 0:
                    setattr(self, k, max(0, v - dt))
            for k in ("fala", "dica", "anun", "placa"):
                o = getattr(self, k)
                if o:
                    o.v -= dt
                    if o.v < 0:
                        setattr(self, k, None)
            for p in self.pedacos:
                p.vy += 700 * dt
                p.x += p.vx * dt
                p.y += p.vy * dt
                p.r += dt * 6
                p.v -= dt
            for p in self.textos:
                p.y -= (46 if self.mov else 0) * dt
                p.v -= dt
            self.pedacos = python_list(p for p in self.pedacos if p.v > 0)
            self.textos = python_list(p for p in self.textos if p.v > 0)

    def soltos(g, T, some=None):
        """Os pedacinhos e os textos que sobem. some(p) esconde o que cairia em cima de outra coisa escrita."""
        for p in T.pedacos:
            a = max(0, min(1, p.v / p.v0 * 1.5))
            g.pedaco("disco" if p.redondo else "quadrado", p.cor, p.x, p.y, p.s / (20.0 if p.redondo else 10.0), 0 if p.redondo else p.r, a)
        for p in T.textos:
            if not (some and some(p)):
                w = largura(p.t, g.corpo(p.p)) / 2.0 + 10
                g.txt(p.t, lim(p.x, w, W - w), p.y, p.p, p.cor, borda=p.borda, a=min(1, p.v * 3))


    def placar(g, J, T, claro, fraco, ouro):
        """Os pontos e o próximo número da lista. O tempo é de cada jogo."""
        g.txt(str(J.pts), 18, 56, 46, claro, al=0, maximo=210)
        if T.rec:
            falta = [x for x in T.rec if x[0] >= J.pts]
            g.txt(__(falta[0][1]) % falta[0][0] if falta else __("No alto!"), 18, 92, 26, fraco if falta else ouro, al=0, maximo=222)

    # ---------------------------------------------------------------- o que cada jogo põe no lugar
    class Arte(python_object):
        fixo = 1 / 120.0
        # Segurar o botão continua a ação, fora do Sem pressa.
        segura = False
        # Segundos entre o fim da partida e a página do resultado.
        espera = 2.2

        def inicio(self, m):
            pass

        def aperta(self, m, quem, k, x, y, toque):
            """True quando o jogo já cuidou deste toque."""
            return False

        def tela_age(self, m, toque):
            return True

        def move(self, m, quem, x, y):
            m.ent.x = x

        def larga(self, m, quem):
            pass

        def tecla(self, m, k, baixou, repete):
            return False

        def volta(self, m):
            return __("De volta ao jogo.")

        def escrito(self, m):
            return "", ""

    # ---------------------------------------------------------------- a partida
    class Mesa(python_object):
        """A partida em curso. É um objeto só, que muda por dentro: nada daqui entra no save."""
        canal = 0
        lida, livre = "", 0.0

        def __init__(self):
            self.ent, self.seg, self.dirs = regras.Entrada(), python_set(), python_dict()
            self.frases, self.res = python_list(), None
            self.limpa()

        def limpa(self):
            """Toda saída passa por aqui: botão Sair, fim, outra rodada, carregar um save."""
            self.J = self.T = self.arte = self.pede = None
            self.jogo = self.modo = self.par = ""
            self.para = self.voltou = self.gravou = self.parado = self.toque = self.quer = False
            self.ac = self.ult = 0.0
            self.escrito = ""
            self.alvos = python_dict()
            self.solta()
            del self.frases[:]

        def solta(self):
            self.ent.x, self.ent.dir, self.ent.acao, self.ent.segura = None, 0, False, False
            self.seg.clear()
            self.dirs.clear()
            self.alvos.clear()
            self.pm = None

        def atual(self):
            self.ent.segura = bool(self.seg)
            self.ent.dir = list(self.dirs.values())[-1] if self.dirs else 0

        def comeca(self, jogo, modo, par=None, s=None):
            self.limpa()
            cala(True)
            self.jogo, self.modo, self.par, self.arte = jogo, modo, par, ARTE[jogo]
            self.J = self.arte.nova(modo, par, random.randrange(10 ** 9) if s is None else s)
            self.T = Tela(jogo, par)
            self.res = None
            self.ult = time.time()
            self.arte.inicio(self)

        def diz(self, t):
            self.frases.append(t)

        def dica(self, k, t, d=3.4):
            """Uma ajuda aparece uma vez por jogo. d: quantos segundos fica."""
            k = self.jogo + ":" + k
            if k not in store.jogos_dicas:
                store.jogos_dicas.add(k)
                self.T.dica = Estado(t=__(t), v=d)
                self.diz(__(t))

        def pontos(self):
            """Pede o total. Na partida ele espera a voz terminar o que está lendo. Na pausa sai na hora."""
            if self.J is not None and self.J.fase != "fim":
                self.quer = True
                if self.para:
                    self.fala_tudo()

        def lendo(self):
            """A voz ainda está lendo? No computador o motor acompanha a fala até o fim.
            Na web, no celular e na área de transferência ele não sabe, e aí vale a estimativa:
            a Microsoft Maria lê umas 7 letras por segundo."""
            tts, agora = renpy.display.tts, time.time()
            if tts.last_spoken is not self.lida:
                self.lida, self.livre = tts.last_spoken, agora + 3 + len(tts.last_spoken) / 7.0
            if tts.tts_queue:
                return True
            if store._preferences.self_voicing is True and (renpy.windows or renpy.macintosh or renpy.linux):
                return tts.is_active()
            return agora < self.livre

        def fala_tudo(self):
            if self.frases:
                t = " ".join(self.frases).replace("|", " ")
                del self.frases[:]
                self.escrito = t
                renpy.display.tts.speak(t, translate=False)
            lendo = self.lendo()
            if self.quer and (self.para or not lendo):
                # Fora de "escrito": o painel Agora continua com a última orientação.
                self.quer = False
                renpy.display.tts.speak(__("%s pontos.") % self.J.pts, translate=False)

        def anda(self, dt):
            """dt segundos de tela. As regras andam em passos fixos, sempre do mesmo tamanho."""
            a = self.arte
            self.ac += dt
            while self.ac >= a.fixo - 1e-9:
                a.passo(self)
                self.ent.acao = False
                self.ac -= a.fixo
            a.eventos(self)
            self.T.anima(dt)
            a.anima(self, dt)
            if self.J.fase == "fim":
                self.T.fim += dt
                self.pede = "fim" if self.T.fim > self.arte.espera else None if self.gravou else "grava"
            self.fala_tudo()

        def pausa(self, v):
            if self.J is None or self.J.fase == "fim" or self.para == v:
                return
            self.para, self.voltou = v, not v
            self.solta()
            cala(True)
            del self.frases[:]
            self.ult = time.time()
            self.diz(__("Pausa.") if v else self.arte.volta(self))
            self.fala_tudo()
            renpy.redraw(quadro, 0)
            renpy.restart_interaction()

        def interrompe(self):
            """Um menu do jogo abriu por cima. A tecla será solta lá dentro, onde a partida não ouve."""
            if self.J is None or self.para:
                return
            if self.J.fase == "fim":
                self.solta()
                cala(True)
            else:
                self.pausa(True)

        def atende(self):
            """O que um quadro pediu e só pode acontecer fora do desenho."""
            p, self.pede = self.pede, None
            if p == "pausa":
                self.pausa(True)
            elif self.J is not None:
                self.grava()
                if p == "fim":
                    self.parado = True
                    vai("fim")

        def grava(self):
            """Uma vez por partida, com a dupla do começo. Voltar falas ou carregar não repete o recorde."""
            if self.gravou:
                return
            self.gravou, self.quer = True, False
            J, jogo, r = self.J, self.jogo, store.jogos_recorde
            antes, nivel_antes = recorde(jogo), nivel(jogo)
            passou = passados(jogo, antes or 0, J.pts)
            if jogo == "frescobol":
                v = r.get("frescobol:" + self.par, (0, 0))
                r["frescobol:" + self.par] = (max(v[0], J.pts), max(v[1], J.maior))
            else:
                r[jogo] = max(antes or 0, J.pts)
            if jogo == "louca":
                store.louca_rodadas += 1
                store.louca_altura = max(store.louca_altura, int(J.hmax))
            store.jogos_ultima = dict(jogo=jogo, parceiro=self.par, pontos=J.pts, seguidas=J.maior)
            self.res = Estado(pts=J.pts, novo=antes is not None and J.pts > antes, subiu=nivel(jogo) > nivel_antes,
                passou=frase_passou(jogo, passou), modo=self.modo)
            self.diz(__("Fim da rodada. %s pontos.") % J.pts)
            self.diz(self.res.passou)
            self.fala_tudo()
            renpy.retain_after_load()
            renpy.block_rollback()

        # ------------------------------------------------ dedo, mouse e tecla, em medidas do celular
        def alvo(self, x, y):
            largura, altura = (112, 112) if renpy.variant("touch") else (92, 100)
            if x >= W - largura and y <= altura:
                return "pausa"
            for b in self.arte.botoes(self):
                if b.x - 5 <= x <= b.x + b.w + 5 and b.y - 5 <= y <= b.y + b.h + 5:
                    return b.id
            return "tela"

        def aperta(self, quem, x, y, toque=False):
            if self.para or self.J is None or self.J.fase == "fim":
                return
            k = self.alvos[quem] = self.alvo(x, y)
            if k == "pausa":
                self.pausa(True)
            elif not self.arte.aperta(self, quem, k, x, y, toque):
                if k == "tela":
                    self.ent.x, self.pm = x, quem
                    if self.arte.tela_age(self, toque):
                        self.age(quem)
                elif k in ("esq", "dir"):
                    self.ent.x = None
                    self.dirs[quem] = -1 if k == "esq" else 1
                elif k == "acao":
                    self.age(quem)
            self.atual()

        def age(self, quem):
            self.ent.acao = True
            if self.arte.segura and self.modo != "calma":
                self.seg.add(quem)

        def move(self, quem, x, y):
            if self.para or self.J is None or self.J.fase == "fim":
                return
            if self.pm == quem or quem == "mouse" and self.pm is None and 0 <= x <= W and 0 <= y <= H and self.alvo(x, y) == "tela":
                self.arte.move(self, quem, x, y)

        def larga(self, quem):
            """Cada dedo encerra só o que ele começou."""
            self.seg.discard(quem)
            self.dirs.pop(quem, None)
            if self.J is not None and self.pm == quem:
                self.pm = None
                self.arte.larga(self, quem)
            self.alvos.pop(quem, None)
            self.atual()

        def tecla(self, k, baixou, repete=False):
            """True quando a tecla é do jogo."""
            if k in (pygame.K_ESCAPE, pygame.K_p, pygame.K_AC_BACK):
                if baixou and not repete:
                    if self.J.fase == "fim":
                        self.pede = "fim"
                    else:
                        self.pausa(not self.para)
                return True
            if k == pygame.K_q:
                if baixou and not repete:
                    self.pontos()
                return True
            if self.para:
                return False
            d = {pygame.K_LEFT: -1, pygame.K_a: -1, pygame.K_RIGHT: 1, pygame.K_d: 1}.get(k)
            if d:
                if baixou and not repete:
                    self.ent.x = None
                    self.dirs["t%d" % d] = d
                elif not baixou:
                    self.dirs.pop("t%d" % d, None)
            elif self.arte.tecla(self, k, baixou, repete):
                pass
            elif k in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_KP_ENTER):
                if baixou and not repete:
                    self.age("espaco")
                elif not baixou:
                    self.larga("espaco")
            else:
                return k in (pygame.K_UP, pygame.K_DOWN, pygame.K_TAB, pygame.K_PAGEUP, pygame.K_PAGEDOWN)
            self.atual()
            return True

    def botao(id, x, w, rotulo="", icone=None, pri=False, aceso=False, p=36, y=864, h=126, solto=False):
        """solto: o próprio jogo desenha este."""
        return Estado(id=id, x=x, y=y, w=w, h=h, rotulo=rotulo, icone=icone, pri=pri, aceso=aceso, p=p, solto=solto)

    # Telas do motor que abrem na mesma interação, por cima da partida.
    POR_CIMA = ("_accessibility", "confirm")

    class Quadro(renpy.Displayable):
        """A tela do jogo: anda, desenha e recebe o que a pessoa aperta."""
        def render(self, w, h, st, at):
            rv = renpy.Render(W, H)
            rv.xclipping = rv.yclipping = True
            m = mesa
            if m.J is None:
                return rv
            agora = time.time()
            dt, m.ult = agora - m.ult, agora
            if not m.para and not m.parado:
                # Uma pausa longa entre dois quadros é janela minimizada ou aparelho dormindo.
                if renpy.get_screen(POR_CIMA) or m.J.fase == "jogo" and (dt > 1 or not renpy.display.interface.keyboard_focused):
                    m.pede = "pausa"
                else:
                    m.anda(lim(dt, 0, .05))
                renpy.redraw(self, 0)
                if m.pede:
                    renpy.timeout(0)
            g = Pena(rv, grande())
            m.arte.desenha(g, m)
            if not m.parado:
                self.controles(g, m)
            return rv

        def controles(self, g, m):
            c = CORES[m.jogo]
            for b in m.arte.botoes(m):
                if b.solto:
                    continue
                fundo = c.d if b.aceso else "#fff" if b.id in m.alvos.values() else c.c if b.pri else c.b
                y = b.y + (3 if b.id in m.alvos.values() else 0)
                if b.aceso:
                    g.ret(b.x - 4, y - 4, b.w + 8, b.h + 8, 24, "#fff")
                g.ret(b.x, y, b.w, b.h, 20, c.a)
                g.ret(b.x + 5, y + 5, b.w - 10, b.h - 10, 16, fundo)
                g.ret(b.x + 5, y + b.h - 12, b.w - 10, 7, 4, "#0000001a")
                letra = "#fff" if b.aceso else c.a
                l = b.rotulo.split("|") if b.rotulo else []
                p = g.corpo(b.p)
                alto = (40 if l else 56) if b.icone else 0
                base = y + (b.h - alto - len(l) * p * 1.1) / 2.0
                if b.icone:
                    g.pedaco(b.icone, letra, b.x + b.w / 2.0, base + alto / 2.0, alto / 56.0)
                for i, t in enumerate(l):
                    g.txt(t, b.x + b.w / 2.0, base + alto + (i + .84) * p * 1.1, b.p, letra, maximo=b.w - 16)
            g.pedaco("i-pausa", c.b, W - 48, 52, 54 / 56.0)

        def event(self, ev, x, y, st):
            m = mesa
            if m.pede:
                m.atende()
            if m.J is None or m.parado:
                return
            t = ev.type
            if t in (pygame.FINGERDOWN, pygame.FINGERMOTION, pygame.FINGERUP):
                m.toque = True
                quem = (ev.touchid, ev.fingerid)
                jw, jh = renpy.get_physical_size()
                e = min(jw / 1920.0, jh / 1080.0)
                x, y = (ev.x * jw - (jw - 1920 * e) / 2) / e - PX, (ev.y * jh - (jh - 1080 * e) / 2) / e - PY
                if t == pygame.FINGERUP:
                    m.larga(quem)
                elif t == pygame.FINGERMOTION:
                    m.move(quem, x, y)
                elif 0 <= x <= W and 0 <= y <= H and not m.para:
                    m.aperta(quem, x, y, True)
                return
            if t in (pygame.MOUSEBUTTONDOWN, pygame.MOUSEBUTTONUP, pygame.MOUSEMOTION):
                # O sistema repete o dedo como mouse. Quem já contou como dedo não conta de novo.
                if getattr(ev, "which", 0) == pygame.TOUCH_MOUSEID:
                    if not m.para:
                        raise renpy.IgnoreEvent()
                    return
                if t == pygame.MOUSEMOTION:
                    m.move("mouse", x, y)
                    return
                if t == pygame.MOUSEBUTTONUP and ev.button == 1:
                    m.larga("mouse")
                if m.para:
                    return
                if t == pygame.MOUSEBUTTONDOWN and ev.button == 1 and 0 <= x <= W and 0 <= y <= H:
                    m.aperta("mouse", x, y)
                raise renpy.IgnoreEvent()
            if t in (pygame.KEYDOWN, pygame.KEYUP):
                if not ev.mod & (pygame.KMOD_CTRL | pygame.KMOD_ALT | pygame.KMOD_META | pygame.KMOD_SHIFT) or t == pygame.KEYUP:
                    if m.tecla(ev.key, t == pygame.KEYDOWN, getattr(ev, "repeat", False)):
                        raise renpy.IgnoreEvent()
            elif renpy.map_event(ev, "game_menu"):
                m.pausa(not m.para)
                raise renpy.IgnoreEvent()
            elif not m.para and (renpy.map_event(ev, "rollback") or renpy.map_event(ev, "rollforward")):
                raise renpy.IgnoreEvent()

        def _tts_all(self, raw=False):
            if mesa.voltou and not mesa.parado:
                # Quem volta da pausa já ouviu as regras ao começar: a leitura da tela acaba aqui, sem a coluna do lado.
                return renpy.display.tts.TTSDone("")
            return __(NOMES[mesa.jogo]) + ". " + mesa.arte.ajuda(mesa) + " " + __("Aperte Q para ouvir seus pontos.") if mesa.J is not None and not mesa.para else ""

        _tts = _tts_all

    mesa = Mesa()
    quadro = Quadro()

    class OuvePontos(store.Action):
        def __call__(self):
            mesa.pontos()

        @property
        def alt(self):
            # Durante a partida, encostar no botão não lê o nome dele por cima da dica.
            if mesa.J is not None and not mesa.para:
                raise renpy.display.tts.TTSRoot()

    class Escrito(renpy.Displayable):
        """O que a voz diz no Sem pressa do Xô, Pombo!, escrito ao lado. A voz já falou, então aqui ela cala."""
        def __init__(self, largo, tam, **k):
            super(Escrito, self).__init__(**k)
            self.largo, self.tam, self.d = largo, tam, python_dict()

        def _texto(self, i, t, cor):
            if self.d.get(i, (None,))[0] != t:
                self.d[i] = (t, renpy.text.text.Text(t, style="_text", size=self.tam, font=store.gui.interface_text_font, bold=True, color=cor, substitute=False, xmaximum=self.largo))
            return renpy.render(self.d[i][1], self.largo, 600, 0, 0)

        def render(self, w, h, st, at):
            rv = renpy.Render(self.largo, self.tam * 8)
            if mesa.J is not None:
                a, b = mesa.arte.escrito(mesa)
                cr = self._texto(0, a, "#fff4dc")
                rv.blit(cr, (0, 0))
                rv.blit(self._texto(1, b, "#ffd36b"), (0, max(self.tam * 5, cr.height) + 12))
            renpy.redraw(self, .1)
            return rv

        def _tts_all(self, raw=False):
            return ""

        _tts = _tts_all

    # ---------------------------------------------------------------- peças das telas
    CORES = python_dict(
        app=Estado(a="#24304a", b="#fff6e0", c="#ffc94d", d="#2aa39a", e="#fffaf0", f="#b8361f", lado="claro"),
        louca=Estado(a="#12343b", b="#fff3dc", c="#ffc24b", d="#ff6b57", e="#fff8ea", f="#b8361f", lado="vidro"),
        frescobol=Estado(a="#1f2a44", b="#fff6e0", c="#ffc94d", d="#ff6b57", e="#fffaf0", f="#b8361f", lado="canga"),
        pombo=Estado(a="#3a2219", b="#fff4dc", c="#ffd36b", d="#d9482b", e="#fffaf0", f="#a8301a", lado="giz"))

    class Caixa(renpy.Displayable):
        """Fundo de botão ou cartão, com cantos redondos. anel: marca de foco, que não depende da cor."""
        def __init__(self, fundo, borda, raio=20, l=5, sombra=False, anel=False, lado=0, cor_lado="", fora="", **k):
            super(Caixa, self).__init__(**k)
            self.v = (fundo, borda, raio, l, sombra, anel, lado, cor_lado, fora)

        def __eq__(self, o):
            return isinstance(o, Caixa) and o.v == self.v

        def __hash__(self):
            return hash(self.v)

        def render(self, w, h, st, at):
            fundo, borda, raio, l, sombra, anel, lado, cor_lado, fora = self.v
            rv = renpy.Render(w, h)
            g = Pena(rv)
            if anel:
                g.ret(-9, -9, w + 18, h + 18, raio + 10, "#14181f")
                g.ret(-5, -5, w + 10, h + 10, raio + 6, "#fff")
            if fora:
                g.ret(-4, -4, w + 8, h + 8, raio, fora)
            if l:
                g.ret(0, 0, w, h, raio, borda)
            g.ret(l, l, w - 2 * l, h - 2 * l, max(raio - l, 4), fundo)
            if lado:
                g.ret(l, l, lado, h - 2 * l, 4, cor_lado)
            if sombra:
                g.ret(l, h - l - 7, w - 2 * l, 7, 4, "#0000001a")
            return rv

    class Parado(renpy.Displayable):
        """Um desenho que não se mexe, feito com a mesma Pena do jogo."""
        def __init__(self, qual, *args, **k):
            super(Parado, self).__init__()
            self.v = (k.get("wh", (W, H)), qual) + args

        def __eq__(self, o):
            return isinstance(o, Parado) and o.v == self.v

        def __hash__(self):
            return hash(self.v)

        def render(self, w, h, st, at):
            rv = renpy.Render(*self.v[0])
            rv.xclipping = rv.yclipping = True
            PARADO[self.v[1]](Pena(rv), *self.v[2:])
            return rv

    def grande():
        return store.texto_maior_ativo() or renpy.variant("small")

    def tam(n):
        return max(int(round(n * 1.15)), n + 4) if grande() and n < 42 else n

    def coluna(c):
        """A largura da primeira coluna nas caixas ao lado."""
        return (250 if c.lado == "vidro" else 220) + (30 if grande() else 0)

    def pede_nivel(jogo, i):
        """O que leva a cada nível. Na louça, jogar várias rodadas também sobe os níveis 2 e 3."""
        pts = cortes(jogo)[i]
        if not pts:
            return __("Desde a primeira rodada")
        if jogo == "louca" and i in (1, 2):
            return __("%s pontos, ou %s rodadas") % (pts, 3 * i)
        return __("%s pontos") % pts

    def barra(jogo, pts):
        """Nível, quanto encheu e o que falta."""
        N, nomes = cortes(jogo), NIVEIS[jogo]
        n = nivel_de(jogo, pts)
        if jogo == "louca":
            # Aqui o nível também conta as rodadas, e vale o recorde.
            n, pts = nivel(jogo), recorde(jogo) or 0
        if n == 5:
            return n, 1.0, __("Nível mais alto")
        a, b = N[n - 1], N[n]
        return n, lim((pts - a) / float(b - a), .04, 1), __("Faltam %s pontos para “%s”") % (b - pts, __(nomes[n]))

    def retrato(cid):
        """O retrato da pessoa, ou None para quem não tem."""
        if cid in ("npc_roommate", "joice"):
            return "images/characters/%s/portrait.png" % ("amigo" if cid == "npc_roommate" else cid)
        return store.AMIGOS_DATA.get(cid, {}).get("portrait")

    def foto(cid, w, h):
        """O retrato recortado na medida pedida, sem cortar a cabeça."""
        f = retrato(cid)
        iw, ih = renpy.image_size(f)
        ch = int(iw * h / float(w))
        return store.Transform(f, crop=(0, int((ih - ch) * .15), iw, ch), size=(w, h)) if ch < ih else store.Transform(f, size=(w, h))

    _aquecidos = python_set()

    def aquece(jogo):
        """Lê as imagens do jogo na capa, para a rodada não engasgar."""
        if jogo in _aquecidos or renpy.emscripten:
            return
        _aquecidos.add(jogo)
        for f in renpy.list_files():
            if f.startswith(PASTA + jogo + "/") or f.startswith(PASTA + "comum/"):
                renpy.display.im.cache.preload_image(imagem(f[len(PASTA):-8]))

    # ---------------------------------------------------------------- caminhos entre as páginas
    def tela(k, v=None):
        s = renpy.get_screen("joguinhos")
        return s.scope.get(k, v) if s else v

    def vai(p, jogo=None):
        s = renpy.get_screen("joguinhos")
        if s:
            s.scope["pag"] = p
            if jogo:
                s.scope["j"] = jogo
        if p == "capa":
            aquece(tela("j"))
        renpy.restart_interaction()

    def joga(modo):
        jogo = tela("j")
        par = (tela("parceiro") or dupla()) if jogo == "frescobol" else None
        store.jogos_ultima = dict(jogo=jogo, parceiro=par, pontos=None, seguidas=None)
        # Salvar no meio e carregar não devolve a pausa: a rodada já conta como começada.
        renpy.retain_after_load()
        mesa.comeca(jogo, modo, par)
        mesa.fala_tudo()
        vai("jogo")

    def sai(p="capa"):
        mesa.limpa()
        cala(True)
        vai(p)

    def escolhe(cid):
        store.jogos_dupla = cid
        toca("frescobol-par-forte" if PARCEIRO[cid][0] == "danilo" else "frescobol-par")
        renpy.retain_after_load()
        renpy.restart_interaction()

    def baixa(jogo):
        store.jogos_tem.add(jogo)
        renpy.retain_after_load()
        renpy.restart_interaction()

    def gasta():
        """Na pausa do trabalho e na partida marcada com alguém, vale uma rodada só."""
        return bool(tela("pausa") or tela("uma"))

    def acabou():
        return gasta() and bool(store.jogos_ultima)

    def ao_carregar():
        mesa.limpa()

    store.config.after_load_callbacks.append(ao_carregar)

    def ao_interagir():
        # Todo menu do jogo abre uma interação nova, em que a tela dos joguinhos não existe.
        if mesa.J is not None and not renpy.get_screen("joguinhos"):
            mesa.interrompe()

    store.config.start_interact_callbacks.append(ao_interagir)

init python:
    def jogos_ponto_de(quem, jogo):
        """O número desta pessoa na tabela, nesta rota e nesta semana. 0 se ela ainda não jogou."""
        i = max(0, jogos.semana() - 3)
        for x in jogos._linhas_de(jogo):
            if quem in x["quem"]:
                return jogos._pontos(x, i) or 0
        return 0

    def jogos_fixar_revanche():
        """O Léo volta a jogar e passa por pouco. Vale uma vez."""
        global leo_revanche
        r = jogos_recorde.get("louca", 0)
        if leo_revanche is None and 720 < r < 1500:
            leo_revanche = min(r + 10, 1500)
        return leo_revanche

init python in jogos:
    def capa(g, jogo, par=None):
        g.img(jogo + "/capa", 0, 0, canto=True)
        if jogo == "frescobol":
            pessoa(g, par, 172, 578, 1.0, mx=52, my=-74, cara="riso")
        elif jogo == "louca":
            titulo_louca(g)

    def papel(g, jogo):
        g.img(jogo + ("/fim" if jogo == "louca" else "/papel"), 0, 0, canto=True)

    def enche(g, borda, cor, quanto):
        """A barra de nível."""
        g.ret(0, 0, 500, 28, 14, borda)
        g.ret(4, 4, 492, 20, 8, "#fff")
        g.ret(4, 4, 492 * quanto, 20, 8, cor)

    PARADO.update(capa=capa, papel=papel, enche=enche)

    def icone(jogo):
        return store.AlphaMask(store.Transform(imagem("comum/icone-" + jogo), size=(140, 140)),
            store.Transform(store.Frame(imagem("comum/r26"), 27, 27), size=(140, 140)))

    def cor_titulo(c):
        return dict(giz="#ffd36b", vidro="#fff3dc").get(c.lado, c.a)

    def cor_linha(c):
        return dict(giz="#ffd36b", vidro="#ffd07a").get(c.lado, c.a)

    def cor_texto(c):
        return dict(giz="#fff4dc", vidro="#fff3dc").get(c.lado, c.a)

    def minuscula(t):
        return t[:1].lower() + t[1:]

    def meu(jogo):
        """A linha da pessoa no aplicativo."""
        if jogo not in store.jogos_tem:
            return __("Toque para baixar")
        return __("Seu recorde: %s") % recorde(jogo) if recorde(jogo) is not None else __("Você ainda não jogou")

    def frase_capa(jogo):
        if recorde(jogo) is not None:
            return meu(jogo)
        l = linhas(jogo)
        return __("Recorde: %s, %s") % (l[0].curto, l[0].pts) if l else __("Ninguém jogou ainda")

    def de_novo():
        joga(mesa.modo)

    def fecha():
        """Devolve o que aconteceu nesta visita: a última partida, ou False."""
        mesa.limpa()
        cala(True)
        return store.jogos_ultima or False

    def volta_de():
        """A página que fica atrás de Níveis e Recordes."""
        return "fim" if mesa.res is not None and mesa.parado else "capa"

    def abaixo():
        """O que o Esc faz fora da partida."""
        p = tela("pag")
        if p in ("niveis", "recordes"):
            return vai(volta_de())
        if p == "capa" and not tela("jogo"):
            return vai("app")
        if p == "fim" and not acabou():
            return sai()
        return fecha()

    def lista_parceiros():
        """Três por vez, e a folha que mostra quem está escolhido."""
        l = parceiros()
        n = (len(l) + 2) // 3
        f = lim(store.jogos_folha if store.jogos_folha is not None else l.index(dupla()) // 3, 0, n - 1)
        return l[f * 3:f * 3 + 3], f, n

    def folha(d):
        store.jogos_folha = lista_parceiros()[1] + d
        renpy.restart_interaction()

# Qual folha da escolha de dupla está aberta. None segue quem está escolhido.
default jogos_folha = None

style jogos_t is _text:
    font gui.interface_text_font
    size 27
    color "#1f2a44"
    layout "tex"

style jogos_b is _button:
    padding (12, 6, 12, 10)
    margin (0, 0)
    focus_mask None

style jogos_b_text is jogos_t:
    font gui.interface_text_font
    bold True
    textalign .5
    align (.5, .5)

screen jogos_botao(rot, acao, c, pri=False, h=86, p=28, voz=None, icone=None, foco=False, nome=None, larg=None, teclado=True):
    button:
        style "jogos_b"
        id (nome or "jogos_" + rot)
        if larg:
            xsize larg
        else:
            xfill True
        yminimum (max(112, h) if renpy.variant("touch") else h)
        action acao
        alt (voz or __(rot))
        default_focus (100 if foco else 0)
        keyboard_focus teclado
        background jogos.Caixa(c.c if pri else c.b, c.a, sombra=True)
        hover_background jogos.Caixa("#ffe08f" if pri else "#fff", c.a, sombra=True, anel=True)
        hbox:
            align (.5, .5)
            spacing 8
            if icone:
                add jogos.imagem("comum/i-" + icone) matrixcolor TintMatrix(c.a) zoom (jogos.tam(36) / 56.0) yalign .5
            if rot:
                text rot style "jogos_b_text" size jogos.tam(max(27, p) if renpy.variant("touch") else p) color c.a yalign .5

screen jogos_quadro(titulo, c, dest=False):
    frame:
        style "empty"
        xfill True
        if c.lado == "giz":
            background jogos.Caixa("#22302b", "#9a5f33", raio=14, l=12, fora="#3a2219")
            padding (44, 34, 40, 36)
        elif c.lado == "canga":
            background jogos.Caixa(c.e, c.a, raio=8, lado=26, cor_lado="#2aa39a" if dest else c.d)
            padding (62, 28, 34, 30)
        elif c.lado == "vidro":
            background jogos.Caixa("#132a33f5", "#132a33f5", raio=20, l=0)
            padding (36, 28, 34, 30)
        else:
            background jogos.Caixa(c.e, c.e, raio=14, l=0)
            padding (32, 24, 32, 26)
        vbox:
            spacing 12
            xfill True
            text titulo style "jogos_t" bold True size jogos.tam(35) color jogos.cor_titulo(c)
            transclude

screen jogos_paragrafo(t, c, negrito=False, p=27):
    text t style "jogos_t" size jogos.tam(p) color jogos.cor_texto(c) bold negrito

screen jogos_linhas(l, c, preco=False):
    vbox:
        xfill True
        spacing (4 if preco else 8)
        for a, b in l:
            if c.lado in ("canga", "vidro"):
                add Solid("#1f2a4433" if c.lado == "canga" else "#ffffff26") ysize 3
            if preco:
                fixed:
                    yfit True
                    text a style "jogos_t" size jogos.tam(27) color jogos.cor_texto(c) xmaximum 740
                    text b style "jogos_t" bold True size jogos.tam(27) color jogos.cor_titulo(c) xalign 1.0
            else:
                hbox:
                    spacing 24
                    text a style "jogos_t" bold True size jogos.tam(27) color jogos.cor_linha(c) min_width jogos.coluna(c) xmaximum jogos.coluna(c)
                    text b style "jogos_t" size jogos.tam(27) color jogos.cor_texto(c)

screen jogos_mensagem(cid, em, falas, c):
    hbox:
        spacing 18
        frame:
            style "empty"
            background Solid("#cfe3df")
            xysize (120, 96)
            add jogos.foto(cid, 120, 96)
        vbox:
            spacing 8
            text em style "jogos_t" size jogos.tam(26) color ("#46536b" if c.lado == "claro" else jogos.cor_texto(c))
            for f in falas:
                frame:
                    style "empty"
                    background jogos.Caixa("#e6eef0", "#e6eef0", raio=16, l=0)
                    padding (18, 10, 18, 12)
                    text f style "jogos_t" size jogos.tam(26) color "#24304a"

screen jogos_topo(titulo, c):
    fixed:
        ysize (112 if renpy.variant("touch") else 86)
        fixed:
            xsize 194
            use jogos_botao(_("Voltar"), Function(jogos.vai, jogos.volta_de()), c, icone="esq", foco=True, nome="jogos_voltar")
        frame:
            style "empty"
            xpos 212
            xysize (360, 112 if renpy.variant("touch") else 86)
            background jogos.Caixa(c.a, c.a, l=0)
            text titulo style "jogos_t" bold True size 38 color c.b align (.5, .5)

screen jogos_jogar(c, foco=False):
    grid 2 1:
        xfill True
        spacing 12
        use jogos_botao(_("Jogar"), Function(jogos.joga, "tempo"), c, pri=True, foco=foco, nome="jogos_jogar")
        use jogos_botao(_("Sem pressa"), Function(jogos.joga, "calma"), c, nome="jogos_calma")

screen joguinhos(jogo=None, parceiro=None, pausa=False, uma=False):
    modal True
    zorder 150
    roll_forward False
    default pag = "capa" if jogo else "app"
    default j = jogo or "louca"
    $ c = jogos.CORES["app" if pag == "app" else j]

    # Um save carregado nunca traz a partida: a tela volta para a capa.
    if pag in ("jogo", "fim") and jogos.mesa.J is None:
        timer .01 action Function(jogos.vai, "capa")

    if pag == "app":
        add Solid("#33506b")
    elif j == "louca":
        add "bg cozinha_noite"
        add Solid("#0d1a20c7")
    else:
        add jogos.imagem("comum/fundo-" + j) xysize (1920, 1080)

    if pag in ("jogo", "fim") and jogos.mesa.J is not None:
        add jogos.quadro pos (144, 36)

    fixed:
        pos (144, 36)
        xysize (612, 1008)
        if pag == "app":
            use jogos_app(c)
        elif pag == "capa":
            use jogos_capa(j, c, parceiro, pausa, uma, jogo)
        elif pag == "jogo" and jogos.mesa.para:
            use jogos_pausa(c)
        elif pag == "fim" and jogos.mesa.res is not None:
            use jogos_fim(j, c, uma)
        elif pag == "niveis":
            use jogos_niveis(j, c)
        elif pag == "recordes":
            use jogos_recordes(j, c)
    add jogos.imagem("comum/moldura") pos (127, 19)

    viewport:
        xpos 846
        yalign .5
        xsize 1000
        ymaximum 1040
        yfill False
        mousewheel True
        draggable True
        pagekeys True
        scrollbars "vertical"
        vscrollbar_unscrollable "hide"
        vscrollbar_xsize 14
        vscrollbar_base_bar Solid("#0006")
        vscrollbar_thumb Solid(c.b)
        vscrollbar_keyboard_focus False
        frame:
            style "empty"
            xsize 980
            yminimum 1036
            padding (6, 6, 14, 6)
            vbox:
                yalign .5
                spacing 26
                use jogos_ao_lado(pag, j, c, parceiro, pausa)

    if pag != "jogo":
        key "game_menu" action Function(jogos.abaixo)

screen jogos_app(c):
    add jogos.Caixa("#dfe9e6", "#dfe9e6", raio=30, l=0)
    viewport:
        mousewheel True
        draggable True
        xysize (612, 1008)
        frame:
            style "empty"
            padding (20, 30, 20, 24)
            vbox:
                spacing 16
                text _("Joguinhos") style "jogos_t" bold True size 46 color c.a xalign .5
                for n, x in enumerate(jogos.lista()):
                    $ tem = x in jogos_tem
                    button:
                        style "empty"
                        id ("jogos_app_" + x)
                        padding (14, 14, 16, 16)
                        xfill True
                        yminimum 182
                        background jogos.Caixa(c.e, c.a, raio=26)
                        hover_background jogos.Caixa("#fff", c.a, raio=26, anel=True)
                        action (Function(jogos.vai, "capa", x) if tem else Function(jogos.baixa, x))
                        default_focus (100 if not n else 0)
                        hbox:
                            spacing 20
                            fixed:
                                xysize (150, 150)
                                add jogos.Caixa(c.a, c.a, raio=30, l=0)
                                add jogos.icone(x) pos (5, 5)
                            vbox:
                                yalign .5
                                spacing 6
                                text jogos.NOMES[x] style "jogos_t" bold True size jogos.tam(32) color c.a
                                text jogos.meu(x) style "jogos_t" size jogos.tam(27 if renpy.variant("touch") else 26) color c.a
                                text (__("Convite: %s, semana %s") % (jogos.nome(jogos.convite(x)[0]), jogos.COMECO[x])) style "jogos_t" size jogos.tam(27 if renpy.variant("touch") else 26) color c.a
                if not jogos.lista():
                    text _("Nenhum jogo por enquanto. Quando alguém mandar um, ele aparece aqui.") style "jogos_t" size jogos.tam(28) color c.a textalign .5 xalign .5
                use jogos_botao(_("Fechar"), Function(jogos.fecha), c, nome="jogos_fechar", foco=not jogos.lista())

screen jogos_capa(j, c, parceiro, pausa, uma, direto):
    $ par = parceiro or jogos.dupla()
    $ toque = renpy.variant("touch")
    $ altura = 112 if toque else 86
    $ som = 120 if jogos.grande() else 142
    add jogos.Caixa(c.a, c.a, raio=30, l=0)
    add jogos.Parado("capa", j, par)
    frame:
        style "empty"
        background jogos.Caixa(c.a, c.a, raio=26, l=0)
        padding (22, 7, 22, 9)
        xalign .5
        ypos dict(frescobol=312, pombo=384, louca=276)[j]
        text jogos.frase_capa(j) style "jogos_t" bold True size jogos.tam(27 if renpy.variant("touch") else 26) color c.b
    vbox:
        xpos 20
        xsize 572
        yalign 1.0
        yoffset -20
        spacing (6 if toque else 12)
        if j == "frescobol" and not jogos.acabou():
            $ tres, f, n = jogos.lista_parceiros()
            hbox:
                xalign .5
                spacing 10
                if not toque and n > 1 and not parceiro:
                    use jogos_botao("", Function(jogos.folha, -1) if f else None, c, h=58, icone="esq", larg=72, voz=_("Pessoas anteriores"), nome="jogos_antes")
                frame:
                    style "empty"
                    yalign .5
                    background jogos.Caixa(c.a, c.a, raio=18, l=0)
                    padding ((6, 4) if toque else (18, 6, 18, 8))
                    text jogos.PARCEIRO[par][1] style "jogos_t" size jogos.tam(27 if toque else 25) color c.b xmaximum (560 if toque else 372) textalign .5
                if not toque and n > 1 and not parceiro:
                    use jogos_botao("", Function(jogos.folha, 1) if f < n - 1 else None, c, h=58, icone="dir", larg=72, voz=_("Mais pessoas"), nome="jogos_depois")
            if not parceiro:
                $ setas = toque and n > 1
                $ foto_larg, foto_alt = (102 if setas else 174, 56 if toque else 96)
                grid (5 if setas else 3) 1:
                    xfill True
                    spacing (3 if setas else 10)
                    if setas:
                        use jogos_botao("", Function(jogos.folha, -1) if f else None, c, icone="esq", larg=112, voz=_("Pessoas anteriores"), nome="jogos_antes")
                    for k, cid in enumerate(tres):
                        button:
                            style "empty"
                            id ("jogos_par_" + cid)
                            padding (5, 5, 5, 8)
                            if toque:
                                yminimum 112
                            xfill True
                            background jogos.Caixa(c.c if cid == par else c.e, c.a)
                            hover_background jogos.Caixa("#ffe9b8", c.a, anel=True)
                            action [SelectedIf(cid == par), Function(jogos.escolhe, cid)]
                            alt jogos.nome(cid)
                            vbox:
                                spacing 4
                                fixed:
                                    xysize (foto_larg, foto_alt)
                                    add Solid(("#bfe3dc", "#ffd9a0", "#ffc1ac")[k])
                                    add jogos.foto(cid, 102 if toque else 174, foto_alt) xalign .5
                                    if toque and cid == par:
                                        text "✓" style "jogos_t" bold True size 30 color "#fff" outlines [(2, c.a)]
                                if toque:
                                    $ nome = jogos.nome(cid)
                                    text nome style "jogos_t" bold True size 31 color c.a xalign .5 layout "nobreak" at app_aperta(min(1.0, foto_larg / max(1, jogos.largura(nome, 31))))
                                else:
                                    text (("✓ " if cid == par else "") + jogos.nome(cid)) style "jogos_t" bold True size jogos.tam(25) color c.a xalign .5
                    for k in range(3 - len(tres)):
                        null
                    if setas:
                        use jogos_botao("", Function(jogos.folha, 1) if f < n - 1 else None, c, icone="dir", larg=112, voz=_("Mais pessoas"), nome="jogos_depois")
        if jogos.acabou():
            use jogos_botao(_("Continuar") if uma else _("Voltar ao trabalho"), Function(jogos.fecha), c, pri=True, foco=True, nome="jogos_sair")
        else:
            use jogos_jogar(c, foco=True)
        hbox:
            spacing (4 if toque else 10)
            if direto:
                use jogos_botao("", Function(jogos.fecha), c, icone="esq", larg=altura, voz=_("Agora não"), nome="jogos_voltar")
            else:
                use jogos_botao("", Function(jogos.sai, "app"), c, icone="esq", larg=altura, voz=_("Voltar aos Joguinhos"), nome="jogos_voltar")
            use jogos_botao(_("Níveis"), Function(jogos.vai, "niveis"), c, p=25, larg=140, nome="jogos_niveis")
            use jogos_botao(_("Recordes"), Function(jogos.vai, "recordes"), c, p=25, larg=(196 if jogos.grande() else 174), nome="jogos_recordes")
            use jogos_botao("" if jogos.grande() else _("Som") if jogos_som else _("Mudo"), Function(jogos.troca_som), c, p=25, icone="som" if jogos_som else "mudo",
                larg=(som - 8 if toque else som), voz=_("Som ligado. Desligar") if jogos_som else _("Som desligado. Ligar"), nome="jogos_som")

screen jogos_pausa(c):
    add jogos.Caixa(c.a, c.a, raio=30, l=0)
    vbox:
        xpos 70
        xsize 472
        yalign .5
        spacing 20
        text _("Pausa") style "jogos_t" bold True size 60 color c.b xalign .5
        use jogos_botao(_("Continuar"), Function(jogos.mesa.pausa, False), c, pri=True, foco=True, nome="jogos_continuar")
        if not jogos.gasta():
            use jogos_botao(_("Começar de novo"), Function(jogos.de_novo), c, nome="jogos_de_novo")
        use jogos_botao(_("Som ligado") if jogos_som else _("Som desligado"), Function(jogos.troca_som), c, icone="som" if jogos_som else "mudo", nome="jogos_som")
        use jogos_botao(_("Sair"), Function(jogos.sai), c, nome="jogos_sair")

screen jogos_fim(j, c, uma):
    $ r = jogos.mesa.res
    $ J = jogos.mesa.J
    $ a = jogos.ARTE[j]
    $ n, cheio, falta = jogos.barra(j, r.pts)
    frame:
        style "empty"
        pos (28, 24)
        xsize 556
        background jogos.Caixa(c.e, c.a, raio=30, l=6)
        padding (28, 18, 28, 22)
        vbox:
            xfill True
            spacing 4
            text a.motivo(J) style "jogos_t" bold True size jogos.tam(26) color c.a xalign .5 textalign .5
            fixed:
                ysize 92
                text str(r.pts) style "jogos_t" bold True size 96 color c.f align (.5, .5)
            text (_("Seu novo recorde") if r.novo else _("pontos")) style "jogos_t" bold True size jogos.tam(26) color c.a xalign .5
            if r.subiu:
                frame:
                    style "empty"
                    xfill True
                    background jogos.Caixa(c.c, c.a, raio=14, l=4)
                    padding (10, 6, 10, 8)
                    text _("Subiu de nível!") style "jogos_t" bold True size jogos.tam(26) color c.a xalign .5
            if r.passou:
                text r.passou style "jogos_t" bold True size jogos.tam(26) color c.f xalign .5 textalign .5
            for x, y in a.numeros(J):
                add Solid("#00000022") ysize 3
                fixed:
                    yfit True
                    text x style "jogos_t" size jogos.tam(26) color c.a
                    text str(y) style "jogos_t" bold True size jogos.tam(26) color c.a xalign 1.0
            add Solid("#00000022") ysize 3
            text (__("Nível %s de 5") % n) style "jogos_t" size jogos.tam(25) color c.a xalign .5
            text jogos.NIVEIS[j][n - 1] style "jogos_t" bold True size jogos.tam(31) color c.a xalign .5
            add jogos.Parado("enche", c.a, c.d, cheio, wh=(500, 28))
            text falta style "jogos_t" size jogos.tam(25) color c.a xalign .5 textalign .5
    vbox:
        xpos 20
        xsize 572
        yalign 1.0
        yoffset -20
        spacing 12
        if jogos.acabou():
            use jogos_botao(_("Continuar") if uma else _("Voltar ao trabalho"), Function(jogos.fecha), c, pri=True, foco=True, nome="jogos_sair")
        else:
            grid 2 1:
                xfill True
                spacing 12
                use jogos_botao(_("De novo"), Function(jogos.de_novo), c, pri=True, foco=True, nome="jogos_de_novo")
                use jogos_botao(_("Capa"), Function(jogos.sai), c, nome="jogos_capa")
        grid 2 1:
            xfill True
            spacing 12
            use jogos_botao(_("Níveis"), Function(jogos.vai, "niveis"), c, nome="jogos_niveis")
            use jogos_botao(_("Recordes"), Function(jogos.vai, "recordes"), c, nome="jogos_recordes")

screen jogos_niveis(j, c):
    $ n = 0 if jogos.recorde(j) is None else jogos.nivel(j)
    add jogos.Parado("papel", j)
    vbox:
        pos (20, 22)
        xsize 572
        spacing 14
        use jogos_topo(_("Níveis"), c)
        viewport:
            ysize ((880 if jogos.acabou() else 782) - (52 if renpy.variant("touch") else 0))
            mousewheel True
            draggable True
            pagekeys True
            vbox:
                spacing 12
                for i, t in enumerate(jogos.NIVEIS[j]):
                    frame:
                        style "empty"
                        xfill True
                        yminimum 134
                        background jogos.Caixa(c.c if n == i + 1 else c.e, c.a)
                        padding (18, 14, 18, 16)
                        hbox:
                            yalign .5
                            spacing 16
                            fixed:
                                xysize (60, 60)
                                yalign .5
                                add jogos.Caixa(c.a, c.a, raio=30, l=0)
                                text str(i + 1) style "jogos_t" bold True size 32 color c.b align (.5, .5)
                            vbox:
                                yalign .5
                                spacing 3
                                text t style "jogos_t" bold True size jogos.tam(29) color c.a
                                text jogos.pede_nivel(j, i) style "jogos_t" size jogos.tam(25) color c.a
                                if n == i + 1:
                                    frame:
                                        style "empty"
                                        background jogos.Caixa(c.a, c.a, raio=8, l=0)
                                        padding (12, 2, 12, 4)
                                        text _("Você está aqui") style "jogos_t" bold True size jogos.tam(25) color c.b
                                elif n > i + 1:
                                    text _("✓ Passou") style "jogos_t" bold True size jogos.tam(25) color c.a
        if not jogos.acabou():
            use jogos_botao(_("Jogar"), Function(jogos.joga, "tempo"), c, pri=True, nome="jogos_jogar")

screen jogos_recordes(j, c):
    add jogos.Parado("papel", j)
    $ l = jogos.linhas(j)
    vbox:
        pos (20, 22)
        xsize 572
        spacing 14
        use jogos_topo(_("Recordes"), c)
        viewport:
            ysize ((880 if jogos.acabou() else 782) - (52 if renpy.variant("touch") else 0))
            mousewheel True
            draggable True
            pagekeys True
            vbox:
                spacing 12
                for x in l:
                    frame:
                        style "empty"
                        xfill True
                        yminimum 104
                        background jogos.Caixa(c.c if x.eu else c.e, c.a)
                        padding (22, 12, 22, 14)
                        fixed:
                            yfit True
                            vbox:
                                xmaximum 340
                                text x.nome style "jogos_t" bold True size jogos.tam(28) color c.a
                                text x.quando style "jogos_t" size jogos.tam(25) color c.a
                            vbox:
                                xalign 1.0
                                text str(x.pts) style "jogos_t" bold True size jogos.tam(36) color c.a xalign 1.0
                                if x.seq is not None:
                                    text (__("%s seguidas") % x.seq) style "jogos_t" size jogos.tam(25) color c.a xalign 1.0
                if jogos.recorde(j) is None:
                    frame:
                        style "empty"
                        xfill True
                        background jogos.Caixa(c.e, c.e, raio=14, l=0)
                        padding (18, 12, 18, 14)
                        text _("Jogue uma rodada para entrar na lista.") style "jogos_t" size jogos.tam(26) color c.a xalign .5 textalign .5
        if not jogos.acabou():
            use jogos_botao(_("Jogar"), Function(jogos.joga, "tempo"), c, pri=True, nome="jogos_jogar")

screen jogos_ao_lado(pag, j, c, parceiro, pausa):
    if pag == "app":
        if jogos.lista():
            use jogos_quadro(_("Quem mandou"), c):
                vbox:
                    spacing 22
                    for x in jogos.lista():
                        $ cid, falas = jogos.convite(x)
                        use jogos_mensagem(cid, __("%s, semana %s") % (jogos.nome(cid), jogos.COMECO[x]), falas, c)
    elif pag == "capa":
        if pausa and not jogos.acabou():
            use jogos_quadro(_("Uma rodada usa a sua pausa"), c, dest=True):
                use jogos_paragrafo(_("Você ainda não está no fim do expediente. Dá para jogar uma vez e voltar. Sair no meio também conta."), c)
        if j == "frescobol":
            $ jeito, resumo = jogos.PARCEIRO[parceiro or jogos.dupla()]
            use jogos_quadro("%s: %s" % (jogos.nome(parceiro or jogos.dupla()), jogos.minuscula(__(resumo))), c, dest=True):
                use jogos_paragrafo(jogos.JEITO[jeito], c)
        for n, (titulo, l, solto) in enumerate(jogos.REGRA[j]):
            use jogos_quadro(titulo, c, dest=n == 1):
                if l:
                    use jogos_linhas(l, c, preco=j == "pombo")
                if solto:
                    use jogos_paragrafo(solto, c)
    elif pag == "jogo":
        if _preferences.self_voicing:
            # Durante a partida, Enter e setas são do jogo: ali o botão é do dedo e do mouse, e o teclado usa Q.
            use jogos_botao(_("Ouvir os pontos (Q)"), jogos.OuvePontos(), c, icone="som", voz=_("Ouvir os pontos. Tecla Q"), nome="jogos_pontos", larg=460, teclado=jogos.mesa.para)
        $ titulo, l, solto = jogos.COMANDOS[j][jogos.mesa.modo or "tempo"]
        if j == "pombo" and jogos.mesa.modo == "calma":
            use jogos_quadro(_("Agora"), c, dest=True):
                add jogos.Escrito(850, jogos.tam(34))
        use jogos_quadro(titulo, c):
            use jogos_linhas(l, c)
            if solto:
                use jogos_paragrafo(solto, c)
        if jogos.recorde(j) is not None and not (j == "pombo" and jogos.mesa.modo == "calma"):
            use jogos_quadro(_("Para passar"), c):
                use jogos_paragrafo(jogos.frase_meta(j), c)
    elif pag == "fim" and jogos.mesa.J is not None:
        $ a = jogos.ARTE[j]
        use jogos_quadro(_("Para a próxima"), c, dest=True):
            use jogos_paragrafo(a.conselho(jogos.mesa.J), c)
        use jogos_quadro(_("Para passar"), c):
            use jogos_paragrafo(jogos.frase_meta(j), c)
    elif pag == "niveis":
        use jogos_quadro(_("O que dizem de você"), c):
            vbox:
                spacing 14
                for t, d in zip(jogos.NIVEIS[j], jogos.DIZEM[j]):
                    vbox:
                        use jogos_paragrafo(t, c, negrito=True)
                        use jogos_paragrafo(d, c)
        use jogos_quadro(_("O nível nunca desce"), c):
            use jogos_paragrafo(_("Vale a sua melhor rodada, nos dois modos."), c)
    elif pag == "recordes":
        use jogos_quadro(_("Quem aparece aqui"), c):
            if j == "frescobol":
                use jogos_paragrafo(_("O recorde é da dupla. Embaixo dos pontos vai a maior sequência sem a bola cair. Você tem uma linha para cada pessoa com quem jogou."), c)
            else:
                use jogos_paragrafo(_("Quem está nos seus contatos e tem o jogo. Cada um escolheu o nome que aparece, e tem gente que não usou o próprio."), c)
        if jogos.recorde(j) is not None:
            use jogos_quadro(_("Para passar"), c, dest=True):
                use jogos_paragrafo(jogos.frase_meta(j), c)

# Abre o aplicativo. Sem jogo, começa na lista; com jogo, na capa dele.
#   pausa: na agenda de trabalho, vale uma rodada só, e sair no meio também gasta a pausa.
#   uma: uma rodada marcada com alguém. Dá para recusar ou sair no meio.
# Devolve None se nenhuma rodada começou. Senão, dict(jogo, parceiro, pontos, seguidas), com
# pontos None para quem saiu no meio. Nada na história pode depender dos pontos.
#
#   call joguinhos_abrir from celular_joguinhos            # ícone do celular
#   call joguinhos_abrir(pausa=True) from pausa_joguinhos  # agenda de trabalho
#   if _return:
#       $ a_pausa_foi_usada = True
label joguinhos_abrir(jogo=None, parceiro=None, pausa=False, uma=False):
    $ renpy.dynamic("rw_audio_activity_before")
    $ rw_audio_activity_before = rw_audio_activity
    $ rw_audio_activity = True
    $ cam25_corta()
    $ jogos_ultima = None
    $ jogos.mesa.limpa()
    window hide
    call screen joguinhos(jogo, parceiro, pausa, uma)
    window auto
    $ rw_audio_activity = rw_audio_activity_before
    return _return or None

# Uma partida com alguém dentro de uma conversa. A conversa continua igual com qualquer resultado.
#   call jogos_partida("frescobol", "joice") from joice_frescobol
label jogos_partida(jogo, parceiro=None):
    $ jogos_tem.add(jogo)
    call joguinhos_abrir(jogo, parceiro, uma=True) from jogos_partida_abrir
    return _return
