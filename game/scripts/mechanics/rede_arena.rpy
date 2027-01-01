# rede_arena.rpy
# -------------------------------
# "FECHE A SAÍDA": a arena em movimento
# -------------------------------
# RedeMundo é o que se move (não entra em save); RedeArena desenha; RedeEntrada
# recebe teclado, mouse e toque. As regras ficam em logic/rede.rpy.
#
# Coordenadas lógicas de 1600x725, com 1,2 ponto de tela para cada uma: a arena
# ocupa 1920x870 (80,6% da tela) e nada da interface fica por cima dela, só a
# lista e o menu, com o jogo parado. Cada peça é uma imagem pronta, feita por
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
        "malha": (1920, 870, 1), "brasa": (520, 725, 1), "saida_aberta": (150, 250, 1), "saida_fechada": (150, 250, 1),
        "acao_minuto": (110, 110, 1), "acao_grupo": (110, 110, 1),
        "seta": (76, 56, 2), "anel": (128, 128, 24), "aro": (100, 100, 1), "lugar": (116, 116, 1), "treino": (90, 90, 1), "tiro": (40, 8, 1)}
    REDE_FOLHAS.update({"fundo%d" % n: (1997, 905, 1) for n in (1, 2, 3)})
    REDE_FOLHAS.update({"inv_" + k: (220, 132, 24) for k in REDE_ONDA})
    REDE_FOLHAS.update({"bot_" + k: (100, 104, 2) for k in REDE_CURTO})
    REDE_FOLHAS.update({"coluna_" + k: (90, 684, 2 if k == "app" else 1) for k in ("senha",) + REDE_DEGRAUS})
    REDE_FOLHAS.update({"feixe_" + k: (240, 725, 1) for k in ("senha",) + REDE_DEGRAUS})
    REDE_FOLHAS.update({"hexa_" + k: (100, 110, 1) for k in ("senha",) + REDE_DEGRAUS})
    REDE_FOLHAS.update({"faisca_" + k: (12, 12, 3) for k in ("luz", "traca", "papel")})
    REDE_FOLHAS.update({"icone_" + k: (64, 64, 1) for k in ("sms", "backup", "rosto", "alerta", "cadeado", "registro")})
    REDE_SEM_DOBRO = ("halo", "clarao", "brasa", "malha", "fundo1", "fundo2", "fundo3") + tuple("feixe_" + k for k in ("senha",) + REDE_DEGRAUS)

    # Lugar da arena na tela, em pontos: abaixo da barra e acima da faixa das falas.
    REDE_BARRA, REDE_LARGURA, REDE_ALTURA, REDE_ESCALA = 64, 1920, 870, 1.2
    # x das duas portas; y das cinco fileiras de invasores e da fileira de quem é da casa.
    REDE_PORTAS = (370, 640)
    REDE_FILEIRAS = (92, 195, 298, 401, 504)
    REDE_FILA_CASA = 612
    REDE_GAVETAS = ((1240, 100), (1240, 335), (1240, 570))
    REDE_NUCLEO = (1150, 330)
    REDE_FORA = (1520, 330)
    # Aparelho da pessoa, rosto de treino e servidor.
    REDE_ROSTO = ((860, 70), (1145, 70), (1400, 70))
    # Trilhas por onde os dados correm: as mesmas pintadas no fundo.
    REDE_TRILHAS = [[(0, 120), (250, 120), (325, 195), (875, 195), (950, 120), (1600, 120)], [(0, 300), (700, 300), (730, 330), (1600, 330)],
        [(0, 480), (475, 480), (535, 540), (1040, 540), (1100, 480), (1600, 480)], [(700, 0), (700, 240), (790, 330)],
        [(1400, 725), (1400, 560), (1320, 480)], [(225, 725), (225, 615), (300, 540), (300, 420)]]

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

    def _rede_banca(i):
        """Onde a conta i para na sala 3 para abrir fichas: um lugar só dela, para os crachás não se empilharem."""
        return (1080 - i // 3 * 95, REDE_GAVETAS[i % 3][1])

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
            self.v = _RedeCoisa(x=900 if s["sala"] == 1 else 760, y=330, a=0.0, tonto=0.0, r=0.0)
            self.invasores, self.gente, self.tiros, self.fichas, self.faiscas, self.etiquetas = [], [], [], [], [], []
            self.visto, self.carga, self.fila = set(), {}, []
            self.t = self.lenta = self.tri = self.volta = 0.0
            self.prox, self.res, self.carrega = .6, None, False
            self.fecha = None
            self.varre = None
            self.chegou = 1.0
            # Sala cumprida: segundos até fechar, contados a partir da última fala.
            self.fecha_em = None
            # Reação: onde a porta segurou alguém e há quanto tempo saiu ficha.
            self.batidas, self.vaza = [], 0.0
            if s["sala"] == 1 and s["espera_cel"]:
                # Quem retoma o jogo encontra a aluna onde ela parou.
                self.gente = [_rede_pessoa_arena(REDE_PORTAS[1] - 57, REDE_FILA_CASA, s="espera", cel=True)]
            elif s["sala"] == 2:
                if not s["sessao"]:
                    self.invasores = [_rede_invasor(620 + i * 90, 110 + i * 105, g=i % 3) for i in range(4)]
                self.gente = [_rede_pessoa_arena(260 + i * 130, 170 + i * 120, d=(500 + i * 150, 130 + i * 130)) for i in range(3)]
            elif s["sala"] == 3:
                self.gente = [_rede_pessoa_arena(250 + (i % 3) * 300, 100 + i // 3 * 180, d=_rede_banca(i), i=i, t=i * .5)
                              for i in range(len(REDE_CONTAS))]

        # ---------------- efeitos ----------------

        def etiqueta(self, o, texto, cor="texto", dura=2.2, entre=None):
            """entre: limites em x, para o texto não cobrir uma porta."""
            self.etiquetas = [e for e in self.etiquetas if e.o is not o]
            self.etiquetas.append(_RedeCoisa(o=o, texto=texto, cor=cor, d=dura, entre=entre))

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
                # Com o movimento desligado, a luz não atravessa a sala: todos saem no mesmo instante.
                self.varre = 1701.0 if rede_parado() else -60.0

        def para(self):
            """Sala cumprida: nada mais sai nem muda de lugar no cadastro. Só a luz que já varria a sala termina."""
            self.tiros = []
            for t in self.invasores if self.varre is not None else []:
                if t.q:
                    rede_muda_ficha(t.ficha, "voltou", t.q)
                    t.q = 0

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
            v.x = max(REDE_PORTAS[1] + 48 if s["sala"] == 1 else 60, min(1540, v.x))
            v.y = max(50, min(680, v.y))
            self.vaza = max(0, self.vaza - dt)
            for b in self.batidas:
                b[2] -= dt
            self.batidas = [b for b in self.batidas if b[2] > 0]
            if not s["trans"]:
                self._luz(dt, luz, alvo)
            self.fichas = [f for f in self.fichas if not _rede_anda(f, f.d, 420, dt)]
            for p in self.faiscas:
                p.x += p.vx * dt
                p.y += p.vy * dt
                p.d -= dt
            self.faiscas = [p for p in self.faiscas if p.d > 0]
            for e in self.etiquetas:
                e.d -= dt
            self.etiquetas = [e for e in self.etiquetas if e.d > 0]
            if s["fim"]:
                self.fecha = 1.0 if rede_parado() else min(1.0, (self.fecha or 0) + dt / 1.2)
                self.fecha_em = (1.7 if self.fecha_em is None else self.fecha_em) - dt
                if self.fecha >= 1 and self.fecha_em <= 0:
                    s["fase"] = "fim"
                    rede_marco()
                return
            if s["trans"]:
                # A última fala fica pelo tempo de leitura, com o jogo parado por baixo.
                self.fecha_em = (rede_tempo_de_ler() if self.fecha_em is None else self.fecha_em) - dt
                if s["sala"] == 2:
                    self._varre(dt)
                    self._passeia(dt)
                if self.fecha_em <= 0:
                    self.fecha_em = None
                    rede_fecha_sala()
                return
            for k, x, y in rede_camadas_da_sala():
                if not rede_ligada(k) and self._perto(k, x, y, 78, .45, dt):
                    if rede_falta(k):
                        rw_audio_ui("ui_tab")
                        self.etiqueta_em(x, y, REDE_FALTA[rede_falta(k)][1], "texto", 2.6)
                    else:
                        rede_acende(k)
                    break
            if s["cartao"] or s["trans"]:
                return
            (self._sala1, self._sala2, self._sala3)[s["sala"] - 1](dt)
            if s["trans"]:
                return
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
                    if t.fora or porta and t.x < REDE_PORTAS[1] + 38:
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
                if b.x < (REDE_PORTAS[1] + 20 if porta else 0):
                    b.d = 0
                for t in self.invasores:
                    if b.d <= 0 or mostra or t.fora or t.s == "foge" or porta and t.x < REDE_PORTAS[1] + 20 or _rede_dist(b, t) >= 44:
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

        def _sai(self, t, dt):
            if not _rede_anda(t, REDE_FORA, 230, dt):
                return False
            if t.q:
                rede_muda_ficha(t.ficha, "vazou", t.q)
            rede["saiu"] += t.q
            if t.q:
                self.vaza = .9
                self.etiqueta_em(REDE_FORA[0], REDE_FORA[1] + 192, __("saíram {q}").format(q=t.q) if t.q > 1 else _("saiu 1"), "traca", 1.2)
            self.brilho(REDE_FORA[0], REDE_FORA[1], "papel", 5)
            return True

        # ---------------- sala 1: a porta ----------------

        def _prova(self, t):
            """Quem já tentou a camada ligada agora. O chute não conta: para na senha, antes dela."""
            seg = rede["seg"]
            if seg and t.tipo != "chute":
                self.visto.add(t.tipo)
                if len(self.visto) == 4:
                    rede_degrau(seg)

        def _barra(self, t, motivo, porta, f):
            x = REDE_PORTAS[porta]
            t.s, t.f = "bate", f
            self.etiqueta(t, motivo, "luz", entre=(REDE_PORTAS[0] + 40, x - 40) if porta else (0, x - 40))
            self.batidas.append([x, t.y, .7])
            rede_anota(__("barrado: {quem}, {motivo}").format(quem=__(REDE_TIPO[t.tipo]), motivo=__(motivo).replace(": ", ", ")))
            rede_barrou(t.tipo)
            self.res.append(False)
            self.brilho(x - 10, t.y, "luz", 6)

        def _sala1(self, dt):
            s, v = rede, self.v
            self.prox -= dt
            if not self.fila and self.prox <= 0 and self.res is None:
                self.res = []
                self.fila = [[i * .95, t] for i, t in enumerate(REDE_ONDA + ("gente",))]
            for f in self.fila:
                f[0] -= dt
            while self.fila and self.fila[0][0] <= 0:
                tipo = self.fila.pop(0)[1]
                if tipo == "gente":
                    cel = s["espera_cel"] and not s["celular"] and not any(p.cel for p in self.gente)
                    self.gente.append(_rede_pessoa_arena(-30, REDE_FILA_CASA, s="chega", cel=cel))
                else:
                    self.invasores.append(_rede_invasor(-40, REDE_FILEIRAS[REDE_ONDA.index(tipo)], tipo=tipo, s="chega"))
            for t in self.invasores:
                if t.s == "chega":
                    t.x += 215 * dt
                    if not t.senha_ok and t.x > REDE_PORTAS[0] - 15:
                        t.senha_ok = True
                        passa, onde, motivo = rede_julga(t.tipo, s["seg"])
                        if onde == 1:
                            self._barra(t, motivo, 0, 1.6)
                    if t.s == "chega" and not t.passo2 and t.x > REDE_PORTAS[1] - 22:
                        t.passo2 = True
                        passa, onde, motivo = rede_julga(t.tipo, s["seg"])
                        if passa:
                            t.s = "vai"
                            self.etiqueta(t, motivo, "traca", entre=(REDE_PORTAS[1] + 40, 1600))
                            rede_anota(__("entrou: {quem}").format(quem=__(REDE_TIPO[t.tipo])))
                            rede_passou(t.tipo)
                            self.res.append(True)
                            self.brilho(REDE_PORTAS[1], t.y, "traca", 6)
                        else:
                            self._barra(t, motivo, 1, 1.8)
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
                    t.fim = t.x < REDE_PORTAS[1] + 28 or t.f <= 0
            self.invasores = [t for t in self.invasores if not t.fim]
            for p in self.gente:
                if p.s == "chega":
                    p.x += 215 * dt
                    if p.cel and p.x > REDE_PORTAS[1] - 57:
                        p.x, p.s = REDE_PORTAS[1] - 57, "espera"
                        rede_diz("r", _("A moça ali perdeu o celular. A chave estava nele."))
                        rede_marco()
                    elif p.x > REDE_PORTAS[1] + 30:
                        # Sobe para o salão: a fileira das camadas começa logo depois da porta.
                        p.s, p.d, p.f = "anda", (1000, 490), 4
                elif p.s == "espera":
                    if self._perto("cel", REDE_PORTAS[1] + 28, REDE_FILA_CASA, 130, .5, dt):
                        p.s, p.cel, p.x = "chega", False, REDE_PORTAS[1] - 47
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
                    if self._perto("rosto", *REDE_ROSTO[1], 64, .15, dt):
                        self.carrega, self.carga = True, {}
                        rw_audio_ui("ui_tab")
                        rede_diz("h", _("É um rosto de treino, de ninguém. Onde ele deve ficar guardado?"))
                elif self._perto("aparelho", *REDE_ROSTO[0], 80, .35, dt):
                    self.carrega = False
                    rede_guarda_rosto("aparelho")
                elif self._perto("servidor", *REDE_ROSTO[2], 80, .35, dt):
                    self.carrega, self.carga = False, {}
                    self.etiqueta_em(REDE_ROSTO[2][0], REDE_ROSTO[2][1] + 192, _("rosto levado"), "traca", 3)
                    rede_guarda_rosto("servidor")

        # ---------------- sala 2: por dentro ----------------

        def _varre(self, dt):
            """A luz de Encerrar sessões atravessa a sala, e quem ela alcança sai."""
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
                        p.x, p.y, p.fora, p.d = -80 - i * 120, 480, False, (500 + i * 150, 130 + i * 130)
            for t in self.invasores:
                if t.fora:
                    t.x += 700 * dt

        def _passeia(self, dt):
            for p in self.gente:
                if not p.fora and _rede_anda(p, p.d, 110, dt):
                    p.d = (160 + _rede_random.random() * 700, 90 + _rede_random.random() * 380)

        def _sala2(self, dt):
            s = rede
            self._varre(dt)
            if s["sessao"] and self.varre is None and not s["viu"].get("papeisF") and not self.invasores:
                self.volta -= dt
                if self.volta <= 0:
                    t = _rede_invasor(300, 110, g=2, esquecido=True)
                    self.invasores.append(t)
                    self.etiqueta(t, _("computador esquecido"), "traca", 4)
                    rede_viu("pc", ("r", _("Esqueceram um computador aberto no laboratório. Alguém sentou nele.")))
            for t in self.invasores:
                if t.fora:
                    continue
                if t.s == "vai":
                    alvo = (1000, 310) if s["papeis"] else (REDE_GAVETAS[t.g][0] - 135, REDE_GAVETAS[t.g][1])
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
                            t.x, t.y, t.s = 60, 110 + t.g * 130, "vai"
                            self.etiqueta(t, _("sessão aberta"), "traca", 1.6)
                elif t.s == "foge":
                    t.f -= dt
                    t.x = max(80, t.x - 330 * dt)
                    if t.f <= 0:
                        t.s = "vai"
                        self.etiqueta(t, _("voltou: sessão aberta"), "traca")
            self.invasores = [t for t in self.invasores if not t.fim]
            self._passeia(dt)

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
                        p.d = (300 + r1 * 300, 90 + r2 * 390) if p.x > 800 else _rede_banca(p.i)
                    else:
                        p.d = (120 + r1 * 800, 90 + r2 * 390)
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
        # Quem carrega um save no meio da arena recomeça em pausa. Com a saída já fechando não há o que retomar:
        # a cena termina sozinha, porque ali nenhum botão tira da pausa.
        RedeMundo.atual = None
        RedeMundo.pausa = not (rede is not None and rede["fim"])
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
        def render(self, width, height, st, at):
            return renpy.Render(0, 0)

        def event(self, ev, x, y, st):
            T = RedeTeclas
            if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                # Outro clique: o anterior já acabou, mesmo que tenha sido solto fora desta tela.
                T.engole = False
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
            dentro = 0 <= x < REDE_LARGURA and 0 <= y < REDE_ALTURA
            e = REDE_ESCALA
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
        return max(17, int(tamanho * (1.3 if texto_maior_ativo() else 1.02)))

    def _rede_bate(a, b):
        return a[0] < b[0] + b[2] and b[0] < a[0] + a[2] and a[1] < b[1] + b[3] and b[1] < a[1] + a[3]

    def rede_objetos():
        """[(nome, x, y, largura, altura)] do que nunca pode ficar coberto, com x e y no centro."""
        s = rede
        lista = [("saida", REDE_FORA[0], REDE_FORA[1], 130, 230)]
        lista += [("camada_" + k, x, y - 5, 92, 92) for k, x, y in rede_camadas_da_sala()]
        if s["sala"] == 1:
            lista += [("porta_%d" % (i + 1), x, 342, 74, 676) for i, x in enumerate(REDE_PORTAS) if not i or s["seg"]]
            lista.append(("base_0", REDE_NUCLEO[0], REDE_NUCLEO[1], 118, 176))
            if s["limpa"]:
                lista += [("rosto_%d" % i, x, y, 106, 106) for i, (x, y) in enumerate(REDE_ROSTO) if i != 1 or s["rosto"] != "aparelho"]
        else:
            muro = (156, 186) if s["papeis"] else (118, 176)
            lista += [("base_%d" % i, x, y) + muro for i, (x, y) in enumerate(REDE_GAVETAS)]
        if s["modo"] == "passo" and s["sala"] < 3:
            lista.append(("acao",) + REDE_ACAO[s["sala"]] + (96, 96))
        return lista

    def _rede_marcada(p):
        """Conta que o alerta marcou e ninguém conferiu."""
        return rede["sala"] == 3 and rede["alerta"] and p.i not in rede["bloq"] + rede["conf"] and REDE_CONTAS[p.i][1] > 9

    def rede_corpos(w):
        """[(dono, nome, x, y, largura, altura)] do que se move: gente, invasor, sino do alerta e seta."""
        lista = [(t, "invasor", t.x, t.y, 60, 56) for t in w.invasores] + [(p, "pessoa", p.x, p.y, 48, 54) for p in w.gente]
        lista += [(p, "sino", p.x + 58, p.y, 40, 44) for p in w.gente if _rede_marcada(p)]
        if rede["modo"] == "tempo" and not rede["fim"]:
            lista.append((w.v, "seta", w.v.x, w.v.y, 50, 50))
            if w.carrega:
                lista.append((w.v, "rosto", w.v.x, w.v.y - 56, 46, 46))
        return lista

    def rede_alvo():
        """A peça do próximo passo, quando só há uma; onde há escolha, não aponta."""
        s, passo = rede, rede["modo"] == "passo"
        if s["trans"] or s["fim"] or s["cartao"]:
            return None
        if s["sala"] == 1:
            n = rede_proximo()
            if s["espera_cel"] and s["limpa"]:
                return "celular"
            if n and s["seg"] != n and not rede_falta(n):
                return n
            if not s["limpa"]:
                return "chave" if s["seg"] != "chave" and not n else "acao" if passo else None
            return None
        if s["sala"] == 3:
            return next((k for k, x, y in rede_camadas_da_sala() if not s[k]), None) if not s["registro"] or len(s["bloq"]) > 2 or not s["alerta"] else None
        return "acao" if passo and s["papeis"] and not s["viu"].get("papeisF") else None

    class RedeArena(renpy.Displayable):
        # Medidas para docs e testes: tempo de cada desenho, em segundos.
        medidas = None
        ultimo = 0.0
        # Perder a janela pausa o jogo. Os testes desligam: rodam sem foco.
        vigia_foco = True
        tinha_foco = False
        painel_em = 0.0
        painel_antes = None
        # Passo a passo: o grupo anda uma vez da rua até onde parou.
        grupo = None
        grupo_em = 0.0

        def __init__(self, **kwargs):
            super(RedeArena, self).__init__(**kwargs)
            self.largura, self.altura, self.e = REDE_LARGURA, REDE_ALTURA, REDE_ESCALA
            # Rótulos do último quadro: [(texto, dono, (x, y, largura, altura))], em pontos da tela. Sem dono: rótulo fixo.
            self.rotulos = []
            # Lugares ocupados: peças, corpos e os rótulos já postos.
            self.cheio = []
            # Centro de cada corpo com rótulo: [(dono, x, y)].
            self.donos = []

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

        def texto(self, texto, tam, cor, largura=None):
            """O texto pronto; com largura, quebra em duas linhas o que não cabe."""
            texto, tam = __(texto), rede_letras(tam)
            chave = (texto, tam, cor, largura)
            r = _rede_textos.get(chave)
            if r is None:
                if len(_rede_textos) > 300:
                    _rede_textos.clear()
                def faz(t):
                    return Text(t, size=tam, color=REDE_CORES[cor], bold=True, substitute=False, textalign=.5,
                                font=gui.interface_text_font, layout="nobreak", outlines=[])
                r = faz(texto)
                if largura and " " in texto and r.size()[0] > largura * self.e:
                    meio = min((i for i, c in enumerate(texto) if c == " "), key=lambda i: abs(i - len(texto) / 2.0))
                    r = faz(texto[:meio] + "\n" + texto[meio + 1:])
                _rede_textos[chave] = r
            return renpy.render(r, 2000, 400, 0, 0)

        def caixa(self, r, px, py):
            """O retângulo do rótulo, dentro da arena."""
            w, h = int(r.width), int(r.height)
            px, py = int(max(10, min(self.largura - w - 10, px))), int(max(4, min(self.altura - h - 4, py)))
            return (px - 7, py - 2, w + 14, h + 4)

        def letras(self, rv, texto, x, y, tam=26, cor="texto", ancora=.5, largura=None, alto=.5, dono=None):
            """Rótulo fixo. ancora: 0 começa em x, 1 termina em x. alto: 0 começa em y, 1 termina em y, .5 fica no meio.
            Perto de peça, use 0 ou 1: com Texto maior ele cresce para longe dela. Devolve onde acaba."""
            r = self.texto(texto, tam, cor, largura)
            w, h = int(r.width), int(r.height)
            self.cola(rv, texto, r, x * self.e - w * ancora, y * self.e - (h + 4) * alto + 2, dono)
            return y + (h + 4) * (1 - alto) / self.e

        def cola(self, rv, texto, r, px, py, dono=None):
            caixa = self.caixa(r, px, py)
            rv.blit(renpy.render(_rede_fundo_texto, caixa[2], caixa[3], 0, 0), caixa[:2])
            rv.blit(r, (caixa[0] + 7, caixa[1] + 2))
            self.rotulos.append((texto, dono, caixa))
            self.cheio.append(caixa)

        def confunde(self, o, caixa, compacto=False):
            """O rótulo ficaria mais perto de outra pessoa do que do dono?"""
            def longe(x, y):
                return _rede_math.hypot(max(caixa[0] - x, 0, x - caixa[0] - caixa[2]), max(caixa[1] - y, 0, y - caixa[1] - caixa[3]))
            if not any(d is o for d, _x, _y in self.donos):
                return False
            meu = longe(o.x * self.e, o.y * self.e) - 2
            # Dois crachás empilhados já não se distinguem pela distância ao texto.
            return any(d is not o and longe(x, y) < meu and not (compacto and _rede_dist(d, o) <= 40)
                       for d, x, y in self.donos)

        def segue(self, rv, o, texto, cor="texto", entre=None, alvo=False, compacto=False):
            """Rótulo de quem se move: fica do lado livre, perto do dono, e desvia de peça, de corpo e de outro rótulo.
            Sem lugar, não aparece; o do alvo aparece sempre, no lugar que atrapalhar menos."""
            e = self.e
            # Entre as portas também precisam caber o fundo do texto e as duas margens.
            largura = entre and entre[1] - entre[0] < 400 and entre[1] - entre[0] - 22 / e
            r = self.texto(texto, 20 if compacto else 25, cor, 75 if compacto else largura)
            w, h = int(r.width) + 14, int(r.height) + 4
            a, b = [int(v * e) for v in (entre or (0, self.largura / e))]
            # Na sala 3 o aro do alerta pede espaço; nas outras, as fileiras ficam juntas.
            longe = (46 if rede["sala"] == 3 else 35 if rede["modo"] == "tempo" else 31) * e
            cx, cy = o.x * e, o.y * e
            acima = cy - longe - h
            lugares = [(cx - w / 2, acima), (cx - w / 2, cy + longe), (cx - w - 48 * e, cy - h / 2), (cx + 48 * e, cy - h / 2)]
            # Ao lado do que estiver no caminho, na mesma altura.
            for c in self.cheio:
                if _rede_bate((cx - w / 2, acima, w, h), c):
                    lugares += [(c[0] - w - 4, acima), (c[0] + c[2] + 4, acima)]
            if alvo:
                lugares += [(cx + dx * e - w / 2, cy + dy * e - h / 2) for dy in (-60, 60, -74, 74, -92, 92, 0, -112, 112, -132, 132)
                            for dx in (0, -30, 30, -60, 60, -90, 90, -120, 120, -150, 150)]
                # Entre a seta e o crachá pode caber só a ponta da legenda.
                lugares += [(cx + dx, cy + dy) for dy in (-27 * e - h, 27 * e + 2) for dx in (-w, 0, -w / 2)]
                lugares += [(cx + dx, cy + dy) for dx in (-24 * e - w, 24 * e + 2) for dy in (-h, 0, -h / 2)]
            # O lugar do quadro anterior vem primeiro, para o texto não ficar pulando.
            antes = getattr(o, "canto", 0)
            ordem = [antes] * (antes < 4) + [i for i in range(len(lugares)) if i != antes or antes >= 4]
            sobra = []
            for i in ordem:
                x, y = lugares[i]
                x = max(a + 4, min(b - w - 4, x))
                caixa = (int(x), int(y), w, h)
                if abs(x + w / 2 - cx) > w / 2 + 60 * e or y < 2 or y + h > self.altura - 2:
                    continue
                batidas = [c for c in self.cheio if _rede_bate(caixa, c)]
                if not batidas and not self.confunde(o, caixa, compacto):
                    o.canto = i
                    self.cola(rv, texto, r, caixa[0] + 7, caixa[1] + 2, o)
                    return True
                if alvo:
                    sobra.append((sum(c in self.fixos for c in batidas), self.confunde(o, caixa), len(batidas), i, caixa))
            if sobra:
                if not compacto:
                    return self.segue(rv, o, texto, cor, entre, alvo, compacto=True)
                caixa = min(sobra)[4]
                self.cola(rv, texto, r, caixa[0] + 7, caixa[1] + 2, o)
            return bool(sobra)

        def render(self, width, height, st, at):
            comeco = _rede_tempo.perf_counter()
            rv = renpy.Render(self.largura, self.altura)
            rv.xclipping = rv.yclipping = True
            if rede is None or rede["fase"] != "jogo":
                return rv
            tempo = rede["modo"] == "tempo"
            n = rede["n"]
            w = RedeMundo.pega() if tempo else rede_foto(self.andou(comeco))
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
            elif w.chegou < 1:
                renpy.redraw(self, 0)
            return rv

        def andou(self, agora):
            """De 0 a 1: quanto o grupo do passo a passo já andou. Só anda logo depois do toque."""
            chave = (rede["sala"], rede["ondas"])
            if chave != RedeArena.grupo:
                novo = RedeArena.grupo is not None and rede["sala"] == RedeArena.grupo[0] and rede["ondas"] == RedeArena.grupo[1] + 1
                RedeArena.grupo, RedeArena.grupo_em = chave, agora if novo else 0
            return 1.0 if rede_parado() else min(1.0, (agora - RedeArena.grupo_em) / 1.2)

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
            """Contador e fala mudam sem marco: atualiza a barra e a faixa até quatro vezes por segundo."""
            conta = (rede["saiu"], rede["dito"][1])
            if conta != RedeArena.painel_antes and agora - RedeArena.painel_em > .25:
                RedeArena.painel_antes, RedeArena.painel_em = conta, agora
                renpy.restart_interaction()

        def desenha(self, rv, w, tempo):
            s, sala, parado, e = rede, rede["sala"], rede_parado() or not tempo, self.e
            def ocupa(lista):
                return [(int((x - lx / 2.0) * e), int((y - ly / 2.0) * e), int(lx * e) + 2, int(ly * e) + 2) for _n, x, y, lx, ly in lista]
            faixa = rede_faixa()
            self.rotulos = []
            self.cheio = ocupa(rede_objetos())
            titulo = None
            if faixa and faixa[0] == "sala":
                # O título do fechamento guarda o lugar antes dos rótulos.
                titulo = self.titulo(faixa[1])
                self.cheio.append(titulo[1])
            # O corredor anda um pouco menos que a seta: dá fundo à arena.
            fx, fy = (0, 0) if parado else ((800 - w.v.x) * .02, (362 - w.v.y) * .02)
            self.poe(rv, "fundo%d" % sala, 800 + fx, 362.5 + fy, escala=1 / e)
            self.poe(rv, "malha", 800, 362.5, alfa=.7, escala=1 / e)
            for i, r in enumerate(REDE_TRILHAS):
                for j in range(3):
                    x, y = _rede_na_trilha(r, ((0 if parado else w.t) * (.07 + i * .008) + j / 3.0 + i * .13) % 1)
                    self.barra(rv, "#5fe0c8a0", x - 8, y - 3, 16, 6)
            self.saida(rv, w, 1.0 if s["fim"] and w.fecha is None else w.fecha or 0, parado)
            quadro_banco = 0 if parado else int(w.t * 3) % 4
            alvo = rede_alvo()
            if sala == 1:
                self.escudos(rv, w, REDE_PORTAS[0], "senha", _("1º: senha"), parado)
                if s["seg"]:
                    self.escudos(rv, w, REDE_PORTAS[1], s["seg"], __("2º: {camada}").format(camada=__(REDE_CURTO[s["seg"]])), parado)
                copiando = any(c["e"] == "copiada" for c in s["cad"])
                x, y = REDE_NUCLEO
                self.poe(rv, "banco_copia" if copiando else "banco_dado", x, y, quadro_banco)
                self.letras(rv, _("Fichas de matrícula"), x, y + 92, alto=0)
                if s["limpa"]:
                    for (x, y), icone, nome in ((REDE_ROSTO[0], "icone_sms", _("Aparelho da pessoa")), (REDE_ROSTO[2], "icone_backup", _("Servidor"))):
                        self.poe(rv, "lugar", x, y)
                        self.poe(rv, icone, x, y)
                        self.lugar(rv, nome, x, y)
                    x, y = REDE_ROSTO[1]
                    if s["rosto"] == "aparelho":
                        self.poe(rv, "icone_rosto", REDE_ROSTO[0][0] + 46, REDE_ROSTO[0][1] - 30, escala=.9)
                    elif not w.carrega:
                        self.poe(rv, "treino", x, y)
                        self.letras(rv, _("Rosto de treino"), x, y + 58, largura=250, alto=0)
            else:
                for i, (x, y) in enumerate(REDE_GAVETAS):
                    vazio = sala == 3 and i == 1 and s["apagou"] and not s["backup"]
                    if s["papeis"]:
                        self.poe(rv, "muro", x, y, escala=.84)
                    self.poe(rv, "banco_vazio" if vazio else "banco_dado", x, y + 6, 0 if vazio else quadro_banco, escala=.92)
                    nome = (_("Alunos"), _("Notas"), _("Documentos"))[i]
                    if sala == 3 and i == 1:
                        nome = __("Notas: {n}").format(n=118 if s["backup"] else 0 if s["apagou"] else 120)
                    self.letras(rv, nome, x, y + 96, 25, alto=0)
                if sala == 2 and s["papeis"] and tempo:
                    self.poe(rv, "papel", 1000, 310, escala=1.2)
                    self.letras(rv, _("a própria ficha"), 1000, 252, 24)
            for k, x, y in rede_camadas_da_sala():
                self.botao(rv, w, k, x, y, k == alvo)
            if not tempo and sala < 3:
                self.acao(rv, alvo == "acao")
            if sala == 3 and s["registro"]:
                for p in w.gente:
                    if not p.fora:
                        for _x, _y, mx, my, d, giro, muito in p.rastro:
                            if d > 1:
                                self.traco(rv, mx, my, d, giro, muito)
            for p in w.gente:
                self.pessoa(rv, w, p, sala, alvo)
            for t in w.invasores:
                self.invasor(rv, w, t, parado, tempo)
            for p in w.fichas:
                self.poe(rv, "papel", p.x, p.y, escala=.8)
            for b in w.tiros:
                self.poe(rv, "tiro", b.x, b.y, giro=_rede_math.degrees(b.a))
            for p in w.faiscas:
                self.poe(rv, "faisca_" + p.cor, p.x, p.y, 0 if p.d > .3 else 1 if p.d > .15 else 2)
            # Luz que varre a sala: ao encerrar sessões e quando a sala fecha.
            varre = None if parado else w.varre
            if s["trans"] and tempo and not parado and not s["cartao"] and w.fecha_em is not None and w.fecha_em < 1.4:
                varre = 1800 * (1 - w.fecha_em / 1.4)
            if varre is not None:
                self.barra(rv, "#ffe2a055", varre - 160, 0, 160, 725)
                self.barra(rv, REDE_CORES["luz"], varre - 6, 0, 10, 725)
            # Os textos vêm por cima, do mais importante para o menos: primeiro o do alvo, e quem não couber some.
            self.fixos = list(self.cheio)
            self.cheio += ocupa([c[1:] for c in rede_corpos(w)])
            self.donos = [(o, o.x * e, o.y * e) for o in w.invasores + w.gente]
            self.do_alvo(rv, w, tempo, alvo)
            for a in w.etiquetas:
                self.segue(rv, a.o, a.texto, a.cor, a.entre)
            for t in w.invasores:
                if t.s == "chega" and w.chegou >= 1:
                    self.segue(rv, t, REDE_TIPO[t.tipo], "rosa")
            self.nomes(rv, w, tempo, alvo)
            if tempo and not s["fim"]:
                v = w.v
                apagada = v.tonto and not parado and int(v.tonto * 12) % 2
                if not apagada:
                    self.poe(rv, "clarao", v.x, v.y)
                self.poe(rv, "seta", v.x, v.y, 1 if apagada else 0, giro=_rede_math.degrees(v.a))
                if w.carrega:
                    self.poe(rv, "icone_rosto", v.x, v.y - 56)
            if faixa:
                self.destaca(rv, w, faixa, titulo)
            elif tempo and RedeMundo.pausa and not s["fim"]:
                self.barra(rv, "#04121a99", 0, 0, 1600, 725)
                self.letras(rv, _("Em pausa"), 800, 362, 60, "luz")

        def saida(self, rv, w, f, parado):
            """A saída inteira. f: quanto dela já fechou, de cima para baixo."""
            x, y = REDE_FORA
            if f < 1:
                pulso = 0 if parado else .1 * _rede_math.sin(w.t * 2.2)
                self.poe(rv, "brasa", x, 362, alfa=min(1.0, .6 + pulso + .4 * (w.vaza > 0)))
                # Três tamanhos e o normal: cada tamanho diferente vira uma imagem guardada.
                self.poe(rv, "saida_aberta", x, y, escala=1.0 if parado else 1 + .015 * _rede_math.ceil(w.vaza / .3))
            if f:
                self.poe(rv, "halo", x, y, alfa=f, escala=1.6)
                r = renpy.render(rede_peca("saida_fechada", self.e), 4000, 4000, 0, 0)
                rv.blit(r.subsurface((0, 0, int(r.width), int(r.height * f))), (int(x * self.e - r.width / 2.0), int(y * self.e - r.height / 2.0)))
            self.letras(rv, _("Saída fechada") if f >= 1 else _("Saída"), x, y - 120, 27, "luz" if f >= 1 else "rosa", largura=150, alto=1)

        def lugar(self, rv, nome, x, y):
            """O nome de um dos dois lugares do rosto. Sem o rosto de treino no meio, cabe em uma linha."""
            self.letras(rv, nome, x, y + 58, largura=None if rede["rosto"] == "aparelho" else 250, alto=0)

        def titulo(self, sala):
            """(texto, retângulo) do nome do fechamento, longe dos rótulos: na sala 1, à direita das portas acesas."""
            r = self.texto(REDE_FECHOU[sala], 52, "luz")
            x, y, ancora = (710, 203, 0) if sala == 1 else (640, 478, .5)
            return r, self.caixa(r, x * self.e - r.width * ancora, y * self.e - r.height / 2.0)

        def destaca(self, rv, w, faixa, titulo):
            """Jogo parado: a camada nova fica acesa e o resto escurece. No fim da sala, o nome dela no meio."""
            tipo, qual = faixa
            self.barra(rv, "#04121a8c", 0, 0, 1600, 725)
            if tipo == "sala":
                if qual == 1:
                    self.escudos(rv, w, REDE_PORTAS[0], "senha", _("1º: senha"), True)
                    self.escudos(rv, w, REDE_PORTAS[1], "chave", __("2º: {camada}").format(camada=__(REDE_CURTO["chave"])), True)
                self.cola(rv, REDE_FECHOU[qual], titulo[0], titulo[1][0] + 7, titulo[1][1] + 2)
                return
            if qual == "rosto":
                x, y = REDE_ROSTO[0]
                self.poe(rv, "halo", x, y, escala=1.4)
                self.poe(rv, "lugar", x, y)
                self.poe(rv, "icone_sms", x, y)
                self.poe(rv, "icone_rosto", x + 46, y - 30, escala=.9)
                self.lugar(rv, _("Aparelho da pessoa"), x, y)
                return
            if qual in REDE_DEGRAUS:
                self.escudos(rv, w, REDE_PORTAS[1], qual, __("2º: {camada}").format(camada=__(REDE_CURTO[qual])), True)
            for k, x, y in rede_camadas_da_sala():
                if k == qual:
                    self.poe(rv, "halo", x, y, escala=1.5)
                    self.botao(rv, w, k, x, y)

        def acao(self, rv, chama):
            """Peça do passo a passo que faz o tempo andar: o grupo que tenta ou um minuto."""
            sala = rede["sala"]
            x, y = REDE_ACAO[sala]
            if chama:
                self.poe(rv, "halo", x, y, escala=1.1)
            self.poe(rv, "acao_grupo" if sala == 1 else "acao_minuto", x, y)
            if sala == 1:
                self.letras(rv, _("Deixar um grupo tentar"), x + 56, y, 24, "luz", ancora=0, largura=205)
            else:
                self.letras(rv, _("Passar um minuto"), x, y + 51, 24, "luz", largura=250, alto=0)

        def do_alvo(self, rv, w, tempo, alvo):
            """O rótulo de quem é o próximo passo: a aluna sem celular ou a conta mais perto da seta."""
            s = rede
            if s["sala"] == 1:
                for p in w.gente:
                    if p.s == "espera":
                        self.segue(rv, p, _("perdi o celular"), "luz", (REDE_PORTAS[0] + 40, REDE_PORTAS[1] - 40), alvo=True)
            elif s["sala"] == 3 and tempo and s["registro"]:
                p = min(w.gente, key=lambda p: _rede_dist(w.v, p))
                self.segue(rv, p, *self.conta(p), alvo=True)

        def nomes(self, rv, w, tempo, alvo):
            s = rede
            if s["sala"] == 1:
                if not tempo and s["foto"]:
                    for t in w.invasores:
                        # O nome fica na rua, de onde ele saiu: só aparece depois que o caminho libera.
                        r = self.texto(REDE_TIPO[t.tipo], 24, "rosa")
                        if t.x - 31 > 150 + r.width / 2.0 / self.e + 6:
                            self.letras(rv, REDE_TIPO[t.tipo], 150, t.fila, 24, "rosa", dono=t)
                for p in w.gente:
                    if p.s != "espera" and not tempo and w.chegou >= 1:
                        self.letras(rv, _("da casa: entrou"), p.x + 44, p.y, 24, "gente", ancora=0, dono=p)
            elif s["sala"] == 3 and not tempo:
                for p in w.gente:
                    nome, q = REDE_CONTAS[p.i][:2]
                    self.letras(rv, nome, p.x, p.y - 57, 24, dono=p)
                    estado, cor = self.conta(p)
                    if estado:
                        self.letras(rv, estado, p.x, p.y + 57, 24, cor, dono=p)
            elif s["sala"] == 3 and s["registro"]:
                # Só o que importa: as marcadas e, se couber, as já resolvidas. A mais perto da seta já tem o dela.
                resolvidas = s["conf"] + s["bloq"]
                perto = min(w.gente, key=lambda p: _rede_dist(w.v, p))
                for p in sorted(w.gente, key=lambda p: (p.i in resolvidas, _rede_dist(w.v, p))):
                    if p is not perto and (p.i in resolvidas or REDE_CONTAS[p.i][1] > 9):
                        self.segue(rv, p, *self.conta(p))

        def conta(self, p):
            q = REDE_CONTAS[p.i][1]
            if p.i in rede["bloq"]:
                return _("bloqueada"), "luz"
            if p.i in rede["conf"]:
                return _("conferida"), "gente"
            if not rede["registro"]:
                return None, None
            return (__("{q} fichas").format(q=q) if q > 1 else _("1 ficha")), "texto"

        def traco(self, rv, x, y, d, giro, muito):
            # Trecho do rastro, em poucos tamanhos e ângulos, como as outras peças.
            d, giro = int(_rede_math.ceil(d / 4.0)) * 4, int(round(giro / 6.0)) * 6 % 360
            chave = ("traco", self.e, d, giro, muito)
            t = _rede_pecas.get(chave)
            if t is None:
                t = _rede_pecas[chave] = Transform(Solid("#ffb38a" if muito else "#7fd8bf77",
                    xysize=(int(d * self.e) + 3, max(2, int((6 if muito else 3) * self.e)))), rotate=giro)
            r = renpy.render(t, 400, 400, 0, 0)
            rv.subpixel_blit(r, (x * self.e - r.width / 2.0, y * self.e - r.height / 2.0))

        def escudos(self, rv, w, x, k, nome, parado):
            piscada = int(w.t * 1.5) % 2 if k == "app" and not parado else 0
            batidas = [b for b in w.batidas if b[0] == x]
            self.poe(rv, "feixe_" + k, x, 362.5, alfa=1.0 if batidas else .7)
            r = self.poe(rv, "coluna_" + k, x, 342, piscada)
            # Os escudos acendem onde seguraram alguém.
            for y in range(44, 680, 66):
                if any(abs(b[1] - y) < 40 for b in batidas) or any(abs(p.x - x) < 70 and abs(p.y - y) < 60 for p in w.faiscas):
                    self.poe(rv, "hexa_" + k, x, y)
                    if abs(y - 350) < 76:
                        # O símbolo da porta continua por cima do escudo aceso.
                        lado = int(72 * self.e)
                        px, py = int((r.width - lado) / 2), int(r.height / 2.0 + 8 * self.e - lado / 2)
                        rv.blit(r.subsurface((px, py, lado, lado)), (int(x * self.e - r.width / 2.0) + px, int(342 * self.e - r.height / 2.0) + py))
            self.letras(rv, nome, x, 700, 25, "luz")

        def anel(self, rv, x, y, carga, tempo, escala=1.0):
            if carga > 0:
                self.poe(rv, "anel", x, y, max(0, min(23, int(carga / tempo * 24) - 1)), escala=escala)

        def botao(self, rv, w, k, x, y, chama=False):
            falta, ligada = rede_falta(k), rede_ligada(k)
            if ligada or chama:
                self.poe(rv, "halo", x, y, alfa=1.0 if ligada else .6)
            if falta:
                self.poe(rv, "bot_trancado", x, y - 5)
            else:
                self.poe(rv, "bot_" + k, x, y - 5, 1 if ligada else 0)
            self.anel(rv, x, y - 4, w.carga.get(k, 0), .45, 1.1)
            fim = self.letras(rv, REDE_CURTO[k], x, y + 46, 26, "apagado" if falta else "luz" if ligada else "texto", alto=0)
            # Só o primeiro cadeado diz o que falta; os outros dependem dele.
            if falta and k == next(c for c, _x, _y in rede_camadas_da_sala() if rede_falta(c)):
                self.letras(rv, REDE_FALTA[falta][0], x, fim + 3, 21, alto=0)

        def pessoa(self, rv, w, p, sala, alvo):
            if p.s == "espera" and alvo == "celular":
                self.poe(rv, "halo", p.x, p.y)
            self.poe(rv, "gente", p.x, p.y, alfa=.4 if p.fora else 1.0)
            if sala == 3:
                if _rede_marcada(p):
                    self.poe(rv, "aro", p.x, p.y)
                    self.poe(rv, "icone_alerta", p.x + 58, p.y, escala=.75)
                self.anel(rv, p.x, p.y, w.carga.get("c%d" % p.i, 0), .55)
            elif p.s == "espera":
                self.anel(rv, p.x, p.y, w.carga.get("cel", 0), .5, .9)

        def invasor(self, rv, w, t, parado, tempo):
            alfa = max(.1, min(1.0, t.f)) if t.s == "bate" else .5 if t.fora else 1.0
            quadro = 4 if parado else int((w.t + t.y0) / 2 * 24) % 24
            nome, escala = "inv_" + t.tipo, 1.0 if tempo else .85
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
                self.poe(rv, nome, t.x, t.y, quadro, alfa, escala=escala)
            if t.q:
                self.poe(rv, "papel", t.x + 34, t.y + 24, escala=.9)

    def _rede_cor(cor):
        d = _rede_pecas.get(cor)
        if d is None:
            d = _rede_pecas[cor] = Solid(cor)
        return d

    _rede_fundo_texto = Frame("images/evolucao/rede/etiqueta@2.webp", 8, 8)

    # A peça que faz o tempo andar no passo a passo, por sala.
    REDE_ACAO = {1: (62, 636), 2: (150, 595)}

    def rede_foto(chegou=1.0):
        """Quadro do passo a passo, montado a partir do último grupo. chegou: 0 na rua, 1 onde cada um parou."""
        w, s = RedeMundo(), rede
        # Sem grupo na arena não há caminho a andar: todos esperam na rua.
        chegou = chegou if s["foto"] else 1.0
        w.invasores, w.gente, w.chegou = [], [], chegou
        if s["sala"] == 1:
            for (tipo, passa, onde), y in zip(s["foto"] or [(k, False, -1) for k in REDE_ONDA], REDE_FILEIRAS):
                fim = 150 if onde < 0 else 770 if passa else 270 if onde == 1 else 505
                t = _rede_invasor(150 + (fim - 150) * chegou, y, tipo=tipo, s="chega" if onde < 0 else "x", q=1 if passa and chegou >= 1 else 0, fila=y)
                w.invasores.append(t)
                if onde >= 0 and chegou >= 1:
                    if not passa:
                        w.batidas.append([REDE_PORTAS[onde - 1], y, 1])
                    t.canto = 3 if passa else 0
                    entre = (REDE_PORTAS[1] + 40, 1600) if passa else (0, REDE_PORTAS[0] - 40) if onde == 1 else (REDE_PORTAS[0] + 40, REDE_PORTAS[1] - 40)
                    w.etiqueta(t, _("passou") if passa else _("ficou fora"), "traca" if passa else "luz", entre=entre)
            if s["foto"] or s["espera_cel"]:
                fim, y = (REDE_PORTAS[1] - 57, REDE_FILA_CASA) if s["espera_cel"] else (985, 500)
                w.gente.append(_rede_pessoa_arena(fim, y, s="espera" if s["espera_cel"] else "x"))
        elif s["sala"] == 2:
            w.gente = [_rede_pessoa_arena(300 + i * 130, 150 + i * 130) for i in range(3)]
            quantos = 4 if not s["sessao"] else 0 if s["viu"].get("papeisF") else 1
            levou = s["foto"] and s["foto"][0][2]
            for i in range(quantos):
                t = _rede_invasor(1080, 70 + i * 128, s="x", q=1 if levou else 0)
                w.invasores.append(t)
                texto = (__("levou {q} fichas").format(q=levou) if levou > 1 else _("levou 1 ficha")) if levou else _("computador esquecido") if s["sessao"] else _("sessão aberta")
                t.canto = 2
                w.etiqueta(t, texto, "traca")
        else:
            w.gente = [_rede_pessoa_arena(170 + i % 3 * 350, 92 + i // 3 * 165, i=i, fora=i in s["bloq"]) for i in range(len(REDE_CONTAS))]
        return w

    REDE_ARENA, REDE_ENTRADA = RedeArena(), RedeEntrada()
