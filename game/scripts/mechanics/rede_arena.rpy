# rede_arena.rpy
# -------------------------------
# "FECHE A SAÍDA": a arena em movimento
# -------------------------------
# RedeMundo é o que se move (não entra em save); RedeArena desenha; RedeEntrada
# recebe teclado, mouse e toque. As regras ficam em logic/rede.rpy.
#
# Coordenadas lógicas de 1600x900. Cada peça é uma imagem pronta, feita por
# tools/rede/sprites.py: desenhar formas a cada quadro (Canvas) é lento.
# Medição em docs/evolucao25d/changelog/jogo-rede.md.

# init 1: usa as listas de logic/rede.rpy.
init 1 python:
    import pygame
    import math as _rede_math
    import time as _rede_tempo
    import random as _rede_random
    from types import SimpleNamespace as _RedeCoisa

    REDE_CORES = {"luz": "#ffe2a0", "papel": "#eafaf6", "traca": "#ff6b7f", "gente": "#7fd8bf", "rosa": "#ffc9d0", "texto": "#eafaf6",
        "apagado": "#b9d3d8"}
    # Largura, altura e quadros de cada folha.
    REDE_FOLHAS = {"gente": (72, 82, 1), "papel": (48, 58, 1), "banco_dado": (140, 170, 4), "banco_copia": (140, 170, 4),
        "banco_vazio": (140, 170, 1), "muro": (200, 220, 1), "bot_trancado": (100, 104, 1), "halo": (220, 220, 1), "clarao": (180, 180, 1),
        "seta": (76, 56, 2), "anel": (128, 128, 24), "aro": (100, 100, 1), "lugar": (116, 116, 1), "treino": (90, 90, 1), "tiro": (40, 8, 1),
        "fundo": (1600, 900, 1)}
    REDE_FOLHAS.update({"inv_" + k: (220, 132, 24) for k in REDE_ONDA})
    REDE_FOLHAS.update({"bot_" + k: (100, 104, 2) for k in REDE_CURTO})
    REDE_FOLHAS.update({"coluna_" + k: (90, 820, 2 if k == "app" else 1) for k in ("senha",) + REDE_DEGRAUS})
    REDE_FOLHAS.update({"hexa_" + k: (100, 110, 1) for k in ("senha",) + REDE_DEGRAUS})
    REDE_FOLHAS.update({"faisca_" + k: (12, 12, 3) for k in ("luz", "traca", "papel")})
    REDE_FOLHAS.update({"icone_" + k: (64, 64, 1) for k in ("sms", "backup", "rosto", "alerta", "cadeado", "luz", "registro")})
    REDE_SEM_DOBRO = ("halo", "clarao", "fundo")

    REDE_GAVETAS = ((1270, 190), (1270, 450), (1270, 690))
    REDE_NUCLEO = (1190, 450)
    REDE_FORA = (1590, 450)
    # Trilhas por onde os dados correm: as mesmas pintadas no fundo.
    REDE_TRILHAS = [[(0, 150), (250, 150), (325, 225), (875, 225), (950, 150), (1600, 150)],
        [(0, 375), (700, 375), (775, 450), (1600, 450)], [(0, 600), (475, 600), (550, 675), (1025, 675), (1100, 600), (1600, 600)],
        [(700, 0), (700, 300), (800, 400)], [(1400, 900), (1400, 700), (1300, 600)], [(225, 900), (225, 750), (300, 675), (300, 525)]]

    def _rede_na_trilha(r, z):
        partes = [_rede_math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(r, r[1:])]
        z *= sum(partes)
        for a, b, d in zip(r, r[1:], partes):
            if z <= d:
                f = z / d
                return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
            z -= d
        return r[-1]

    def _rede_dist(a, b):
        return _rede_math.hypot(a.x - b.x, a.y - b.y)

    def _rede_giro(a, x, y):
        return _rede_math.atan2(y - a.y, x - a.x)

    def _rede_anda(o, destino, v, dt):
        """Anda até o destino; True ao chegar."""
        x, y = destino
        if _rede_math.hypot(o.x - x, o.y - y) < v * dt + 2:
            o.x, o.y = x, y
            return True
        a = _rede_giro(o, x, y)
        o.x += _rede_math.cos(a) * v * dt
        o.y += _rede_math.sin(a) * v * dt
        return False

    def _rede_invasor(x, y, **k):
        o = _RedeCoisa(x=x, y=y, tipo="copia", s="vai", q=0, ficha=None, f=0, g=0, fora=False, fim=False, senha_ok=False,
                       passo2=False, esquecido=False, y0=y % 7)
        o.__dict__.update(k)
        return o

    def _rede_pessoa_arena(x, y, **k):
        o = _RedeCoisa(x=x, y=y, s="anda", d=(x, y), f=0, cel=False, fora=False, fim=False, i=None, t=0, rastro=[])
        o.__dict__.update(k)
        return o

    class RedeMundo(object):
        # O mundo da sala atual. Na classe: fora de save e rollback.
        atual = None
        pausa = False

        @staticmethod
        def pega():
            """O mundo do estado atual; refaz depois de carregar, voltar ou trocar de sala."""
            w = RedeMundo.atual
            if w is None or w.estado is not rede or w.n != rede["n"]:
                w = RedeMundo.atual = RedeMundo()
            return w

        def __init__(self):
            s = self.estado = rede
            self.n = s["n"]
            self.v = _RedeCoisa(x=900 if s["sala"] == 1 else 760, y=450, a=0.0, tonto=0.0, r=0.0)
            self.invasores, self.gente, self.tiros, self.fichas, self.faiscas, self.etiquetas = [], [], [], [], [], []
            self.visto, self.carga, self.fila = set(), {}, []
            self.t = self.lenta = self.tri = self.volta = 0.0
            self.prox, self.res, self.carrega = .6, None, False
            self.fecha = None
            self.varre = None
            self.fecha_em = 1.4
            if s["sala"] == 2:
                if not s["sessao"]:
                    self.invasores = [_rede_invasor(700 + i * 90, 220 + i * 120, g=i % 3) for i in range(4)]
                self.gente = [_rede_pessoa_arena(500 + i * 100, 300 + i * 130, d=(700 + i * 150, 250 + i * 150)) for i in range(3)]
            elif s["sala"] == 3:
                self.gente = [_rede_pessoa_arena(420 + (i % 3) * 330, 170 + i // 3 * 240, d=REDE_GAVETAS[i % 3], i=i, t=i * .5)
                              for i in range(len(REDE_CONTAS))]

        # ---------------- efeitos ----------------

        def etiqueta(self, o, texto, cor="texto", dura=2.2):
            self.etiquetas = [e for e in self.etiquetas if e.o is not o]
            self.etiquetas.append(_RedeCoisa(o=o, texto=texto, cor=cor, d=dura))

        def etiqueta_em(self, x, y, texto, cor="texto", dura=2.2):
            self.etiqueta(_RedeCoisa(x=x, y=y), texto, cor, dura)

        def brilho(self, x, y, cor, n=8):
            if rede_parado():
                return
            for _i in range(n):
                a, v = _rede_random.random() * 6.3, 60 + _rede_random.random() * 180
                self.faiscas.append(_RedeCoisa(x=x, y=y, vx=_rede_math.cos(a) * v, vy=_rede_math.sin(a) * v, d=.5, cor=cor))

        def acendeu(self, k):
            if k == "troca":
                for t in self.invasores:
                    self.etiqueta(t, _("continua dentro"), "traca", 3)
            elif k == "sessao":
                self.varre = -60.0

        # ---------------- um instante ----------------

        def passo(self, dt, dx=0, dy=0, luz=False, alvo=None):
            """Avança dt segundos. dx, dy: teclas; luz: Espaço; alvo: ponto segurado com mouse ou dedo."""
            s, v = rede, self.v
            self.t += dt
            self.lenta = max(0, self.lenta - dt)
            v.tonto = max(0, v.tonto - dt)
            if dx or dy:
                n = _rede_math.hypot(dx, dy)
                v.x += dx / n * 560 * dt
                v.y += dy / n * 560 * dt
                v.a = _rede_math.atan2(dy, dx)
            elif alvo:
                q = _rede_math.hypot(alvo[0] - v.x, alvo[1] - v.y)
                if q > 12:
                    a, m = _rede_giro(v, *alvo), min(560 * dt, q)
                    v.x += _rede_math.cos(a) * m
                    v.y += _rede_math.sin(a) * m
                    v.a = a
            v.x = max(660 if s["sala"] == 1 else 60, min(1540, v.x))
            v.y = max(60, min(850, v.y))
            self._luz(dt, luz, alvo)
            for p in self.faiscas:
                p.x += p.vx * dt
                p.y += p.vy * dt
                p.d -= dt
            self.faiscas = [p for p in self.faiscas if p.d > 0]
            for e in self.etiquetas:
                e.d -= dt
            self.etiquetas = [e for e in self.etiquetas if e.d > 0]
            if s["fim"]:
                self.fecha = min(1.0, (self.fecha or 0) + dt / 1.2)
                self.fecha_em -= dt
                if self.fecha >= 1 and self.fecha_em <= -.3:
                    s["fase"] = "fim"
                    rede_marco()
                return
            if s["trans"]:
                self.fecha_em -= dt
                if self.fecha_em <= 0 or rede_parado():
                    self.fecha_em = 1.4
                    rede_fecha_sala()
                    return
            else:
                for k, x, y in rede_camadas_da_sala():
                    if not rede_ligada(k) and self._perto(k, x, y, 78, .45, dt):
                        if rede_falta(k):
                            rw_audio_ui("ui_tab")
                            self.etiqueta_em(x, y - 10, REDE_FALTA[rede_falta(k)][1], "texto", 2.6)
                        else:
                            rede_acende(k)
                        break
            if s["cartao"]:
                return
            (self._sala1, self._sala2, self._sala3)[s["sala"] - 1](dt)
            for t in self.invasores:
                if not v.tonto and not t.fora and t.s != "foge" and _rede_dist(v, t) < 40:
                    v.tonto = .9
                    v.x += 60 if v.x > t.x else -60
                    rede_toca("traca", .6)
                    rede_viu("bate", ("r", _("Ele esbarrou em você. A luz pisca e volta, sem drama.")))

        def _perto(self, k, x, y, raio, tempo, dt):
            """Ficar em cima por `tempo` segundos."""
            if _rede_math.hypot(self.v.x - x, self.v.y - y) >= raio:
                self.carga[k] = 0
                return False
            self.carga[k] = self.carga.get(k, 0) + dt
            if self.carga[k] < tempo:
                return False
            self.carga[k] = -9
            return True

        def _luz(self, dt, luz, alvo):
            s, v, porta = rede, self.v, rede["sala"] == 1
            v.r -= dt
            if (luz or alvo) and v.r <= 0 and not v.tonto:
                v.r = .2
                a, mira, m = v.a, None, 760
                dedo = _rede_math.hypot(v.x - alvo[0], v.y - alvo[1]) if alvo and not luz else 0
                for t in self.invasores:
                    if t.fora or porta and t.x < 650:
                        continue
                    q = _rede_dist(v, t)
                    desvio = abs((_rede_giro(v, t.x, t.y) - v.a + 9.42) % 6.283 - 3.1416)
                    if q < m and (dedo < 120 or desvio < .7):
                        m, mira = q, t
                if mira:
                    a = _rede_giro(v, mira.x, mira.y)
                self.tiros.append(_RedeCoisa(x=v.x, y=v.y, vx=_rede_math.cos(a) * 1100, vy=_rede_math.sin(a) * 1100, a=a, d=.75))
                rede_toca("luz")
            # Antes de ver quanto uma conta com papéis leva, a luz não atrapalha.
            mostra = s["papeis"] and not s["viu"].get("papeisF")
            for b in self.tiros:
                b.x += b.vx * dt
                b.y += b.vy * dt
                b.d -= dt
                if b.x < (632 if porta else 0):
                    b.d = 0
                for t in self.invasores:
                    if b.d <= 0 or mostra or t.fora or t.s == "foge" or porta and t.x < 632 or _rede_dist(b, t) >= 44:
                        continue
                    b.d = 0
                    self.brilho(t.x, t.y, "luz")
                    if t.q:
                        s["luz"] += t.q
                        rede_muda_ficha(t.ficha, "voltou", t.q)
                        self.fichas.append(_RedeCoisa(x=t.x, y=t.y, d=REDE_NUCLEO if porta else REDE_GAVETAS[t.g]))
                        rede_viu("luzF", ("h", _("Boa, a ficha voltou. A luz só atrasa. Quem segura é a camada.")))
                    t.q, t.s, t.f = 0, "foge", 1.8
                    rede_toca("traca")
            self.tiros = [b for b in self.tiros if b.d > 0]
            self.fichas = [f for f in self.fichas if not _rede_anda(f, f.d, 420, dt)]

        def _sai(self, t, dt):
            if not _rede_anda(t, REDE_FORA, 230, dt):
                return False
            if t.q:
                rede_muda_ficha(t.ficha, "vazou", t.q)
            rede["saiu"] += t.q
            self.brilho(1570, 450, "papel", 5)
            return True

        # ---------------- sala 1: a porta ----------------

        def _prova(self, t):
            """Quem já tentou a camada ligada agora. O chute não conta: para na senha, antes dela."""
            seg = rede["seg"]
            if seg and t.tipo != "chute":
                self.visto.add(t.tipo)
                if len(self.visto) == 4:
                    rede_degrau(seg)

        def _barra(self, t, motivo, x, f):
            t.s, t.f = "bate", f
            self.etiqueta(t, motivo, "luz")
            rede_anota(__("barrado: {quem}, {motivo}").format(quem=__(REDE_TIPO[t.tipo]), motivo=__(motivo).replace(": ", ", ")))
            rede_barrou(t.tipo)
            self.res.append(False)
            self.brilho(x, t.y, "luz", 6)

        def _sala1(self, dt):
            s, v = rede, self.v
            self.prox -= dt
            if not self.fila and self.prox <= 0 and self.res is None and not s["trans"]:
                self.res = []
                self.fila = [[i * .95, t] for i, t in enumerate(REDE_ONDA + ("gente",))]
            for f in self.fila:
                f[0] -= dt
            while self.fila and self.fila[0][0] <= 0:
                tipo = self.fila.pop(0)[1]
                if tipo == "gente":
                    cel = s["espera_cel"] and not s["celular"] and not any(p.cel for p in self.gente)
                    self.gente.append(_rede_pessoa_arena(-30, 690, s="chega", cel=cel))
                else:
                    self.invasores.append(_rede_invasor(-40, 170 + REDE_ONDA.index(tipo) * 105, tipo=tipo, s="chega"))
            for t in self.invasores:
                if t.s == "chega":
                    t.x += 215 * dt
                    if not t.senha_ok and t.x > 405:
                        t.senha_ok = True
                        passa, onde, motivo = rede_julga(t.tipo, s["seg"])
                        if onde == 1:
                            self._barra(t, motivo, 420, 1.6)
                    if t.s == "chega" and not t.passo2 and t.x > 590:
                        t.passo2 = True
                        passa, onde, motivo = rede_julga(t.tipo, s["seg"])
                        if passa:
                            t.s = "vai"
                            self.etiqueta(t, motivo, "traca")
                            rede_anota(__("entrou: {quem}").format(quem=__(REDE_TIPO[t.tipo])))
                            rede_passou(t.tipo)
                            self.res.append(True)
                            self.brilho(610, t.y, "traca", 6)
                        else:
                            self._barra(t, motivo, 600, 1.8)
                        self._prova(t)
                elif t.s == "bate":
                    t.f -= dt
                    t.fora = True
                    if t.f < 1.1:
                        t.x -= 260 * dt
                    t.fim = t.f <= 0
                elif t.s == "vai":
                    if _rede_anda(t, (REDE_NUCLEO[0] - 60, REDE_NUCLEO[1] + (t.y - REDE_NUCLEO[1]) * .1), 185, dt):
                        t.s, t.f = "pega", .5
                elif t.s == "pega":
                    t.f -= dt
                    if t.f <= 0:
                        t.q, t.s = 20, "sai"
                        t.ficha = rede_copia_ficha(20)
                        rede_toca("traca", .5)
                elif t.s == "sai":
                    t.fim = self._sai(t, dt)
                elif t.s == "foge":
                    t.f -= dt
                    t.x -= 330 * dt
                    t.fim = t.x < 640 or t.f <= 0
            self.invasores = [t for t in self.invasores if not t.fim]
            for p in self.gente:
                if p.s == "chega":
                    p.x += 215 * dt
                    if p.cel and p.x > 555:
                        p.x, p.s = 555, "espera"
                        rede_diz("r", _("A moça ali perdeu o celular. A chave estava nele."))
                        rede_marco()
                    elif p.x > 1000:
                        p.s, p.d, p.f = "anda", (1050, 640), 3
                elif p.s == "espera":
                    if self._perto("cel", 640, 690, 130, .5, dt):
                        p.s, p.cel, p.x = "chega", False, 565
                        rede_abre_celular()
                else:
                    _rede_anda(p, p.d, 120, dt)
                    p.f -= dt
                    p.fim = p.f < 0
            self.gente = [p for p in self.gente if not p.fim]
            if self.res is not None and len(self.res) == 5 and not self.fila:
                passaram = sum(self.res)
                self.res, self.prox = None, 1.2
                rede_onda(passaram)
            if s["limpa"] and s["rosto"] != "aparelho":
                if not self.carrega:
                    if self._perto("rosto", 1090, 120, 64, .15, dt):
                        self.carrega, self.carga = True, {}
                        rw_audio_ui("ui_tab")
                        rede_diz("h", _("É um rosto de treino, de ninguém. Onde ele deve ficar guardado?"))
                elif self._perto("aparelho", 800, 120, 80, .35, dt):
                    self.carrega = False
                    rede_guarda_rosto("aparelho")
                elif self._perto("servidor", 1380, 120, 80, .35, dt):
                    self.carrega, self.carga = False, {}
                    self.etiqueta_em(1380, 120, _("rosto levado"), "traca", 3)
                    rede_guarda_rosto("servidor")

        # ---------------- sala 2: por dentro ----------------

        def _sala2(self, dt):
            s = rede
            if self.varre is not None:
                self.varre += 1500 * dt
                for o in self.invasores + self.gente:
                    if o.x < self.varre and not o.fora:
                        invasor = o in self.invasores
                        if invasor and o.q:
                            rede_muda_ficha(o.ficha, "voltou", o.q)
                            o.q = 0
                        o.fora = True
                        self.etiqueta(o, _("sessão encerrada") if invasor else _("entra de novo"), "luz")
                if self.varre > 1700:
                    self.varre, self.invasores, self.volta = None, [], 1.6
                    for i, p in enumerate(self.gente):
                        p.x, p.y, p.fora, p.d = -80 - i * 120, 690, False, (700 + i * 120, 300 + i * 150)
            for t in self.invasores:
                if t.fora:
                    t.x += 700 * dt
            if s["sessao"] and self.varre is None and not s["viu"].get("papeisF") and not self.invasores:
                self.volta -= dt
                if self.volta <= 0:
                    t = _rede_invasor(300, 140, g=2, esquecido=True)
                    self.invasores.append(t)
                    self.etiqueta(t, _("computador esquecido"), "traca", 4)
                    rede_viu("pc", ("r", _("Esqueceram um computador aberto no laboratório. Alguém sentou nele.")))
            for t in self.invasores:
                if t.fora:
                    continue
                if t.s == "vai":
                    alvo = (1010, 450) if s["papeis"] else (REDE_GAVETAS[t.g][0] - 70, REDE_GAVETAS[t.g][1])
                    if _rede_anda(t, alvo, 185, dt):
                        t.s, t.f = "pega", .6
                elif t.s == "pega":
                    t.f -= dt
                    if t.f <= 0:
                        t.q, t.s = 1 if s["papeis"] else 20, "sai"
                        t.ficha = rede_copia_ficha(t.q)
                        if s["papeis"]:
                            self.etiqueta(t, _("só a própria ficha"), "luz")
                            if rede_viu("papeisF", ("h", _("Mesma conta, mesmo invasor. Antes levava vinte. Agora só alcança uma."))):
                                rede_confere()
                        else:
                            self.etiqueta(t, _("abriu a base"), "traca")
                elif t.s == "sai":
                    if self._sai(t, dt):
                        t.q, t.g = 0, (t.g + 1) % 3
                        if t.esquecido and s["viu"].get("papeisF"):
                            t.fim = True
                            rede_diz("h", _("E o computador esquecido saiu sozinho. Sessão parada também expira."))
                            rede_marco()
                        else:
                            t.x, t.y, t.s = 60, 200 + t.g * 170, "vai"
                            self.etiqueta(t, _("sessão aberta"), "traca", 1.6)
                elif t.s == "foge":
                    t.f -= dt
                    t.x = max(80, t.x - 330 * dt)
                    if t.f <= 0:
                        t.s = "vai"
                        self.etiqueta(t, _("voltou: sessão aberta"), "traca")
            self.invasores = [t for t in self.invasores if not t.fim]
            for p in self.gente:
                if not p.fora and _rede_anda(p, p.d, 110, dt):
                    p.d = (300 + _rede_random.random() * 700, 150 + _rede_random.random() * 540)

        # ---------------- sala 3: o rastro ----------------

        def _sala3(self, dt):
            s = rede
            for p in self.gente:
                if p.i in s["bloq"]:
                    p.fora = True
                    continue
                nome, fichas, invasor, _e = REDE_CONTAS[p.i]
                p.t += dt
                if _rede_anda(p, p.d, 95 if p.i % 2 else 75, dt):
                    r1, r2 = _rede_random.random(), _rede_random.random()
                    if invasor:
                        p.d = (420 + r1 * 300, 150 + r2 * 520) if p.x > 1100 else (1180, REDE_GAVETAS[p.i % 3][1])
                    else:
                        p.d = (330 + r1 * 760, 140 + r2 * 540)
                if invasor and p.t > 4.5:
                    p.t = 0
                    s["saiu"] += 20
                    rede_muda_ficha(rede_copia_ficha(20), "vazou", 20)
                    if s["registro"]:
                        rede_anota(__("{conta} abriu mais 20 fichas").format(conta=__(nome)))
                    if not rede_parado():
                        self.fichas.append(_RedeCoisa(x=p.x, y=p.y, d=REDE_FORA))
                if s["registro"] and p.i not in s["conf"] and self._perto("c%d" % p.i, p.x, p.y, 72, .55, dt):
                    rede_confere_conta(p.i)
            self.tri += dt
            if self.tri > .25:
                self.tri = 0
                for p in self.gente:
                    muito = REDE_CONTAS[p.i][1] > 9
                    ant = p.rastro[-1][:2] if p.rastro else (p.x, p.y)
                    d = _rede_math.hypot(p.x - ant[0], p.y - ant[1])
                    p.rastro.append((p.x, p.y, (ant[0] + p.x) / 2, (ant[1] + p.y) / 2, d, _rede_math.degrees(_rede_giro(_RedeCoisa(x=ant[0], y=ant[1]), p.x, p.y)), muito))
                    del p.rastro[:-16]

    def _rede_ao_carregar():
        # Quem carrega um save no meio da arena recomeça em pausa.
        RedeMundo.atual = None
        RedeMundo.pausa = True
        RedeTeclas.solta()

    config.after_load_callbacks.append(_rede_ao_carregar)

    # ---------------- entrada ----------------

    class RedeTeclas(object):
        TECLAS = {pygame.K_LEFT: "e", pygame.K_a: "e", pygame.K_RIGHT: "d", pygame.K_d: "d", pygame.K_UP: "c", pygame.K_w: "c",
                  pygame.K_DOWN: "b", pygame.K_s: "b", pygame.K_SPACE: "luz"}
        baixo = set()
        alvo = None
        # O clique que ainda está abaixado quando um cartão abre não pode acionar o botão dele.
        engole = False

        @classmethod
        def solta(cls):
            cls.baixo = set()
            if cls.alvo:
                cls.engole = True
            cls.alvo = None

        @classmethod
        def comando(cls):
            b = cls.baixo
            return {"dx": ("d" in b) - ("e" in b), "dy": ("b" in b) - ("c" in b), "luz": "luz" in b, "alvo": cls.alvo}

    def rede_pausa(valor):
        RedeMundo.pausa = valor
        RedeTeclas.solta()
        renpy.restart_interaction()

    def rede_jogando():
        return (rede is not None and rede["fase"] == "jogo" and rede["modo"] == "tempo" and not rede["cartao"]
                and not rede["fim"] and not RedeMundo.pausa)

    class RedeEntrada(renpy.Displayable):
        """Sem desenho. Fica por último na tela para receber os eventos antes dos botões."""
        def __init__(self, largura, **kwargs):
            super(RedeEntrada, self).__init__(**kwargs)
            self.largura = largura

        def render(self, width, height, st, at):
            return renpy.Render(0, 0)

        def event(self, ev, x, y, st):
            T = RedeTeclas
            if ev.type == pygame.KEYUP and ev.key in T.TECLAS:
                T.baixo.discard(T.TECLAS[ev.key])
            if ev.type == pygame.MOUSEBUTTONUP and ev.button == 1 and (T.alvo or T.engole):
                T.alvo, T.engole = None, False
                raise renpy.IgnoreEvent()
            if rede is None or rede["fase"] != "jogo" or rede["modo"] != "tempo" or rede["cartao"] or rede["fim"]:
                return
            repete = getattr(ev, "repeat", False)
            if ev.type == pygame.KEYDOWN and not ev.mod & (pygame.KMOD_CTRL | pygame.KMOD_ALT | pygame.KMOD_META):
                if ev.key == pygame.K_p and not repete:
                    rede_pausa(not RedeMundo.pausa)
                    raise renpy.IgnoreEvent()
                if RedeMundo.pausa:
                    # Em pausa as setas andam pelos botões e Esc abre o menu do jogo.
                    return
                if ev.key == pygame.K_ESCAPE:
                    rede_pausa(True)
                    raise renpy.IgnoreEvent()
                if ev.key in T.TECLAS:
                    T.baixo.add(T.TECLAS[ev.key])
                    raise renpy.IgnoreEvent()
            dentro = 0 <= x < self.largura and 0 <= y < self.largura * 9 // 16
            e = self.largura / 1600.0
            if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1 and dentro:
                if RedeMundo.pausa:
                    rede_pausa(False)
                T.alvo = (x / e, y / e)
                raise renpy.IgnoreEvent()
            if ev.type == pygame.MOUSEMOTION and T.alvo:
                T.alvo = (x / e, y / e)
                raise renpy.IgnoreEvent()

    # ---------------- desenho ----------------

    _rede_pecas = {}
    _rede_textos = {}

    def rede_peca(nome, escala, quadro=0, alfa=1.0, giro=None):
        """Um quadro de uma folha, já no tamanho da tela. Guardado para não ser refeito a cada quadro."""
        alfa, giro = round(alfa, 1), None if giro is None else int(round(giro / 6.0)) * 6 % 360
        chave = (nome, escala, quadro, alfa, giro)
        d = _rede_pecas.get(chave)
        if d is None:
            w, h, n = REDE_FOLHAS[nome]
            opcoes = {"zoom": escala}
            if n > 1:
                opcoes["crop"] = (quadro % 8 * w, quadro // 8 * h, w, h)
            if alfa < 1:
                opcoes["alpha"] = alfa
            if giro is not None:
                opcoes["rotate"] = giro
            d = _rede_pecas[chave] = Transform("images/evolucao/rede/%s%s.webp" % (nome, "" if nome in REDE_SEM_DOBRO else "@2"), **opcoes)
        return d

    def rede_letras(tamanho):
        return int(tamanho * (1.5 if texto_maior_ativo() else 1.08))

    class RedeArena(renpy.Displayable):
        # Medidas para docs e testes: tempo de cada desenho, em segundos.
        medidas = None
        ultimo = 0.0
        # Perder a janela pausa o jogo. Os testes desligam: rodam sem foco.
        vigia_foco = True
        tinha_foco = False
        painel_em = 0.0
        painel_antes = None

        def __init__(self, largura, **kwargs):
            super(RedeArena, self).__init__(**kwargs)
            self.largura, self.altura, self.e = largura, largura * 9 // 16, largura / 1600.0

        def visit(self):
            return []

        def predict_one(self):
            for nome in REDE_FOLHAS:
                renpy.display.predict.displayable(rede_peca(nome, self.e))

        def per_interact(self):
            renpy.redraw(self, 0)

        # x, y sempre no centro da peça.
        def poe(self, rv, nome, x, y, quadro=0, alfa=1.0, giro=None, escala=1.0):
            r = renpy.render(rede_peca(nome, self.e * escala, quadro, alfa, giro), 4000, 4000, 0, 0)
            rv.subpixel_blit(r, (x * self.e - r.width / 2.0, y * self.e - r.height / 2.0))
            return r

        def barra(self, rv, cor, x, y, w, h):
            e = self.e
            rv.blit(renpy.render(_rede_cor(cor), int(w * e + .5), int(h * e + .5), 0, 0), (int(x * e), int(y * e)))

        def letras(self, rv, texto, x, y, tam=28, cor="texto"):
            texto = __(texto)
            tam = max(17, int(rede_letras(tam) * self.e))
            chave = (texto, tam, cor)
            d = _rede_textos.get(chave)
            if d is None:
                if len(_rede_textos) > 300:
                    _rede_textos.clear()
                d = _rede_textos[chave] = Text(texto, size=tam, color=REDE_CORES[cor], bold=True, substitute=False,
                                               font=gui.interface_text_font, layout="nobreak", outlines=[])
            r = renpy.render(d, 2000, 200, 0, 0)
            w, h = int(r.width), int(r.height)
            px = int(max(10, min(self.largura - w - 10, x * self.e - w / 2)))
            py = int(y * self.e - h / 2)
            rv.blit(renpy.render(_rede_fundo_texto, w + 14, h + 4, 0, 0), (px - 7, py - 2))
            rv.blit(r, (px, py))

        def render(self, width, height, st, at):
            comeco = _rede_tempo.perf_counter()
            rv = renpy.Render(self.largura, self.altura)
            rv.xclipping = rv.yclipping = True
            if rede is None or rede["fase"] != "jogo":
                return rv
            tempo = rede["modo"] == "tempo"
            n = rede["n"]
            w = RedeMundo.pega() if tempo else rede_foto()
            if tempo:
                self.anda(w)
            self.desenha(rv, w, tempo)
            if RedeArena.medidas is not None:
                RedeArena.medidas.append((comeco, _rede_tempo.perf_counter() - comeco))
            if tempo:
                if rede["n"] != n:
                    if rede["cartao"]:
                        RedeTeclas.solta()
                    # Cada marco fecha a interação: é ali que save e rollback param.
                    renpy.end_interaction("marco")
                self.painel(comeco)
                if not RedeMundo.pausa and not rede["cartao"]:
                    renpy.redraw(self, 0)
            return rv

        def anda(self, w):
            agora = _rede_tempo.perf_counter()
            dt, RedeArena.ultimo = agora - RedeArena.ultimo, agora
            foco = pygame.key.get_focused()
            if RedeMundo.pausa or rede["cartao"]:
                return
            if RedeArena.vigia_foco and RedeArena.tinha_foco and not foco and not rede["fim"]:
                RedeArena.tinha_foco = False
                rede_pausa(True)
                return
            RedeArena.tinha_foco = foco
            dt = min(.04, dt) * (.6 if persistent.rede_devagar else 1) * (.45 if w.lenta > 0 and not rede_parado() else 1)
            w.passo(dt, **RedeTeclas.comando())

        def painel(self, agora):
            """Contador e cadastros mudam sem marco: atualiza a lateral até quatro vezes por segundo."""
            conta = (rede["saiu"], rede["log"], rede["dito"][1], tuple((c["n"], c["e"]) for c in rede["cad"]))
            if conta != RedeArena.painel_antes and agora - RedeArena.painel_em > .25:
                RedeArena.painel_antes, RedeArena.painel_em = conta, agora
                renpy.restart_interaction()

        def desenha(self, rv, w, tempo):
            s, sala, parado = rede, rede["sala"], rede_parado() or not tempo
            self.poe(rv, "fundo", 800, 450)
            for i, r in enumerate(REDE_TRILHAS):
                for j in range(3):
                    x, y = _rede_na_trilha(r, ((0 if parado else w.t) * (.07 + i * .008) + j / 3.0 + i * .13) % 1)
                    self.barra(rv, "#5fe0c8a0", x - 8, y - 3, 16, 6)
            # Saída
            f = 1.0 if s["fim"] and w.fecha is None else w.fecha or 0
            self.barra(rv, REDE_CORES["luz" if f >= 1 else "traca"], 1568, 348, 32, 204)
            self.barra(rv, "#000", 1572, 352, 28, 196)
            if f:
                self.barra(rv, REDE_CORES["luz"], 1566, 350, 34, 200 * f)
            self.letras(rv, _("Saída fechada") if f >= 1 else _("Saída"), 1540, 316, 27, "luz" if f >= 1 else "rosa")
            quadro_banco = 0 if parado else int(w.t * 3) % 4
            if sala == 1:
                self.barra(rv, "#00000066", 0, 0, 420, 900)
                self.letras(rv, _("Fora"), 70, 38, 26)
                self.escudos(rv, w, 420, "senha", _("1º: senha"), parado)
                if s["seg"]:
                    self.escudos(rv, w, 612, s["seg"], __("2º: {camada}").format(camada=__(REDE_CURTO[s["seg"]])), parado)
                copiando = any(c["e"] == "copiada" for c in s["cad"])
                self.poe(rv, "banco_copia" if copiando else "banco_dado", 1190, 450, quadro_banco)
                self.letras(rv, _("Fichas de matrícula"), 1190, 532, 25)
                if s["limpa"]:
                    for x, icone, nome in ((800, "icone_sms", _("Aparelho da pessoa")), (1380, "icone_backup", _("Servidor"))):
                        self.poe(rv, "lugar", x, 118)
                        self.poe(rv, icone, x, 118)
                        self.letras(rv, nome, x, 200, 25)
                    if s["rosto"] == "aparelho":
                        self.poe(rv, "icone_rosto", 846, 80, escala=.9)
                    elif not w.carrega:
                        self.poe(rv, "treino", 1090, 120)
                        self.letras(rv, _("Rosto de treino"), 1090, 246 if texto_maior_ativo() else 192, 25)
            else:
                for i, (x, y) in enumerate(REDE_GAVETAS):
                    vazio = sala == 3 and i == 1 and s["apagou"] and not s["backup"]
                    if s["papeis"]:
                        self.poe(rv, "muro", x, y + 6)
                    self.poe(rv, "banco_vazio" if vazio else "banco_dado", x, y, 0 if vazio else quadro_banco)
                    nome = (_("Alunos"), _("Notas"), _("Documentos"))[i]
                    if sala == 3 and i == 1:
                        nome = __("Notas: {n}").format(n=118 if s["backup"] else 0 if s["apagou"] else 120)
                    self.letras(rv, nome, x, y + 80, 25)
                if sala == 2 and s["papeis"]:
                    self.poe(rv, "papel", 1010, 450, escala=1.2)
                    # Acima do papel: embaixo dele, as contas paradas cobriam o começo do texto.
                    self.letras(rv, _("a própria ficha"), 1010, 392, 24)
            for k, x, y in rede_camadas_da_sala():
                self.botao(rv, w, k, x, y)
            if sala == 3 and s["registro"]:
                for p in w.gente:
                    if not p.fora:
                        for _x, _y, mx, my, d, giro, muito in p.rastro:
                            if d > 1:
                                self.traco(rv, mx, my, d, giro, muito)
            for p in w.gente:
                self.pessoa(rv, w, p, sala)
            for t in w.invasores:
                self.invasor(rv, w, t, parado)
            for p in w.fichas:
                self.poe(rv, "papel", p.x, p.y, escala=.8)
            for b in w.tiros:
                self.poe(rv, "tiro", b.x, b.y, giro=_rede_math.degrees(b.a))
            for p in w.faiscas:
                self.poe(rv, "faisca_" + p.cor, p.x, p.y, 0 if p.d > .3 else 1 if p.d > .15 else 2)
            if w.varre is not None:
                self.barra(rv, "#ffe2a055", w.varre - 160, 0, 160, 900)
                self.barra(rv, REDE_CORES["luz"], w.varre - 6, 0, 10, 900)
            for e in w.etiquetas:
                self.letras(rv, e.texto, e.o.x, e.o.y - 58, 25, e.cor)
            if tempo and not s["fim"]:
                v = w.v
                apagada = v.tonto and not parado and int(v.tonto * 12) % 2
                if not apagada:
                    self.poe(rv, "clarao", v.x, v.y)
                self.poe(rv, "seta", v.x, v.y, 1 if apagada else 0, giro=_rede_math.degrees(v.a))
                if w.carrega:
                    self.poe(rv, "icone_rosto", v.x, v.y - 56)
                if RedeMundo.pausa and not s["cartao"]:
                    self.barra(rv, "#04121ac0", 0, 0, 1600, 900)
                    self.letras(rv, _("Em pausa"), 800, 450, 60, "luz")

        def traco(self, rv, x, y, d, giro, muito):
            # Trecho do rastro: guardado enquanto existir, porque não muda mais.
            chave = ("traco", self.e, int(d), int(giro), muito)
            t = _rede_pecas.get(chave)
            if t is None:
                t = _rede_pecas[chave] = Transform(Solid("#ffb38a" if muito else "#7fd8bf77",
                    xysize=(int(d * self.e) + 3, max(2, int((6 if muito else 3) * self.e)))), rotate=int(giro))
            r = renpy.render(t, 400, 400, 0, 0)
            rv.subpixel_blit(r, (x * self.e - r.width / 2.0, y * self.e - r.height / 2.0))

        def escudos(self, rv, w, x, k, nome, parado):
            piscada = int(w.t * 1.5) % 2 if k == "app" and not parado else 0
            self.poe(rv, "coluna_" + k, x, 470, piscada)
            for y in range(110, 870, 66):
                if any(abs(p.x - x) < 70 and abs(p.y - y) < 60 for p in w.faiscas):
                    self.poe(rv, "hexa_" + k, x, y)
            fora = 0 if not texto_maior_ativo() or not rede["seg"] else -45 if k == "senha" else 45
            self.letras(rv, nome, x + fora, 38, 26, "luz")

        def anel(self, rv, x, y, carga, tempo, escala=1.0):
            if carga > 0:
                self.poe(rv, "anel", x, y, max(0, min(23, int(carga / tempo * 24) - 1)), escala=escala)

        def botao(self, rv, w, k, x, y):
            falta, ligada, maior = rede_falta(k), rede_ligada(k), texto_maior_ativo()
            if ligada:
                self.poe(rv, "halo", x, y)
            if falta:
                self.poe(rv, "bot_trancado", x, y - 5)
            else:
                self.poe(rv, "bot_" + k, x, y - 5, 1 if ligada else 0)
            self.anel(rv, x, y - 4, w.carga.get(k, 0), .45, 1.1)
            if falta:
                self.letras(rv, REDE_CURTO[k], x, y + (50 if maior else 54), 26, "apagado")
                if self.largura > 896:
                    # No passo a passo, o painel ao lado já diz o que falta.
                    self.letras(rv, REDE_FALTA[falta][0], x, y + (93 if maior else 91), 21)
            else:
                # No mapa menor com texto maior, "Encerrar sessões" encostaria em "Papéis": sai um pouco para o lado.
                lado = 60 if k == "sessao" and maior and self.largura <= 896 else 0
                self.letras(rv, REDE_CURTO[k], x + lado, y + 66, 27, "luz" if ligada else "texto")

        def pessoa(self, rv, w, p, sala):
            self.poe(rv, "gente", p.x, p.y, alfa=.4 if p.fora else 1.0)
            if sala == 3:
                q = REDE_CONTAS[p.i][1]
                if p.i in rede["bloq"]:
                    self.letras(rv, _("bloqueada"), p.x, p.y - 54, 25, "luz")
                elif p.i in rede["conf"]:
                    self.letras(rv, _("conferida"), p.x, p.y - 54, 25, "gente")
                elif rede["registro"]:
                    self.letras(rv, __("{q} fichas").format(q=q) if q > 1 else _("1 ficha"), p.x, p.y - 54, 25)
                    if rede["alerta"] and q > 9:
                        self.poe(rv, "aro", p.x, p.y)
                        self.poe(rv, "icone_alerta", p.x + 58, p.y, escala=.75)
                self.anel(rv, p.x, p.y, w.carga.get("c%d" % p.i, 0), .55)
            elif p.s == "espera":
                self.letras(rv, _("perdi o celular"), p.x - 30, p.y - 54, 25, "luz")
                self.anel(rv, p.x, p.y, w.carga.get("cel", 0), .5, .9)

        def invasor(self, rv, w, t, parado):
            alfa = max(.1, min(1.0, t.f)) if t.s == "bate" else .5 if t.fora else 1.0
            quadro = 4 if parado else int((w.t + t.y0) / 2 * 24) % 24
            nome = "inv_" + t.tipo
            if not parado and (t.fora or t.s in ("bate", "foge")):
                # A imagem falha em cinco faixas quando ele apanha.
                r = renpy.render(rede_peca(nome, self.e, quadro, alfa), 4000, 4000, 0, 0)
                x, y, h = t.x * self.e - r.width / 2.0, t.y * self.e - r.height / 2.0, r.height / 5.0
                n = int(w.t * 12)
                for i in range(5):
                    v = _rede_math.sin(n * 12.9 + i * 78.2) * 43758.5
                    faixa = r.subsurface((0, int(i * h), int(r.width), int(h) + 1))
                    rv.blit(faixa, (int(x + (v - _rede_math.floor(v) - .5) * 46 * self.e), int(y + int(i * h))))
            else:
                self.poe(rv, nome, t.x, t.y, quadro, alfa)
            if t.q:
                self.poe(rv, "papel", t.x + 34, t.y + 24, escala=.9)
            if t.s == "chega":
                self.letras(rv, REDE_TIPO[t.tipo], t.x, t.y - 56, 25, "rosa")

    def _rede_cor(cor):
        d = _rede_pecas.get(cor)
        if d is None:
            d = _rede_pecas[cor] = Solid(cor)
        return d

    _rede_fundo_texto = Frame("images/evolucao/rede/etiqueta@2.webp", 8, 8)

    def rede_foto():
        """Quadro parado do passo a passo, montado a partir do último grupo."""
        w = RedeMundo()
        w.invasores = []
        s = rede
        if s["sala"] == 1:
            for i, (tipo, passa, onde) in enumerate(s["foto"]):
                t = _rede_invasor(720 if passa else 330 if onde == 1 else 510, 145 + i * 125, tipo=tipo, s="x", q=1 if passa else 0)
                w.invasores.append(t)
                texto = (__("{quem}: passou") if passa else __("{quem}: fora")).format(quem=__(REDE_TIPO[tipo]))
                w.etiqueta(t, texto, "traca" if passa else "luz")
            if s["foto"]:
                w.gente.append(_rede_pessoa_arena(540 if s["espera_cel"] else 1010, 790 if s["espera_cel"] else 690, s="espera" if s["espera_cel"] else "x"))
        elif s["sala"] == 2:
            w.gente = []
            if not s["sessao"]:
                w.invasores = [_rede_invasor(760 + i * 40 if s["papeis"] else 1130, 330 + i * 70 if s["papeis"] else 190 + i * 160, s="x", q=1)
                               for i in range(4)]
        else:
            w.gente = [_rede_pessoa_arena(300 + i % 3 * 300, 150 + i // 3 * 210, i=i, fora=i in s["bloq"]) for i in range(len(REDE_CONTAS))]
        return w

    REDE_ARENAS = {l: (RedeArena(l), RedeEntrada(l)) for l in (1456, 1248, 896)}
