# frescobol.rpy
# -------------------------------
# FRESCOBOL: a dupla mantém a bola no ar até o sol se pôr
# -------------------------------
# As regras não conhecem tela nem relógio: recebem a entrada e um passo de tempo fixo.
# Repetem prototipos/jogos11.js conta por conta, inclusive a ordem dos sorteios: mudar a
# ordem muda a partida e quebra a comparação de tests/evo_jogos.rpy.

init -1 python in jogos_regras:
    F = dict(TEMPO=75, TROCAS=36, YV=735, YM=655, YP=285, MEIA=54, CENTRO=.28, A=70, B=542,
        # Quando começa cada momento: em segundos, ou em trocas no Sem pressa.
        INI=dict(tempo=(0, 14, 30, 46, 61), calma=(0, 7, 14, 21, 29)),
        NIV=(0, 280, 600, 1150, 1750))
    # abre: até onde a bola foge. vel: menor é mais rápida. corre: pixels por segundo.
    # mais: pontos a mais por troca. efeito: chance de curva.
    PAR = dict(
        lia=dict(abre=105, vel=1.06, corre=330, mais=0, efeito=0),
        guto=dict(abre=140, vel=1.04, corre=300, mais=2, efeito=.6),
        danilo=dict(abre=175, vel=.86, corre=390, mais=3, efeito=0))
    PASSA = dict(cao=165, mate=125, boia=100)

    def frescobol_novo(modo="tempo", par="lia", s=1, ini=None):
        J = Estado(jogo="frescobol", modo="calma" if modo == "calma" else "tempo", par=par if par in PAR else "lia",
            z=semente(s), fase="pronto", t=0.0, rel=F["TEMPO"], falta=F["TROCAS"], x=306.0, vel=0.0, px=306.0, vpar=0,
            yv=F["YV"], bola=None, esp=0.0, pts=0, seq=0, maior=0, trocas=0, rit=0, combo=0, medida=0, fortes=0,
            quedas=0, toques=0, arma=0, ordem=[], mi=0, mom="manha", marca=4, vento=None, passa=None, pp=0.0, qp=0,
            ev=[], motivo=None)
        m = ["vento", "mare", "cheia"]
        if ini is None:
            for i in (2, 1):
                j = int(sorte(J) * (i + 1))
                m[i], m[j] = m[j], m[i]
        J.ordem = ["manha"] + m + ["sol"]
        if ini:
            v = F["INI"][J.modo][ini]
            if J.modo == "tempo":
                J.rel -= v
            else:
                J.falta -= v
            J.rit = 6
            _f_entra(J, ini)
        return J

    def _f_andou(J):
        return F["TROCAS"] - J.falta if J.modo == "calma" else F["TEMPO"] - J.rel

    def _f_entra(J, i):
        # Só vale para a próxima bola da dupla: a que está no ar segue como saiu.
        J.mi, J.mom, J.marca = i, J.ordem[i], 2
        I = F["INI"][J.modo]
        J.vento = None
        if J.mom == "vento":
            lado = -1 if sorte(J) < .5 else 1
            J.vento = Estado(f=lado * (60 + sorte(J) * 25), vira=(I[i] + I[i + 1]) / 2.0)
        J.pp = J.t + (1.2 if J.mom == "cheia" else 3)
        J.qp = int(sorte(J) * 3)
        J.ev.append(["momento", J.mom, sinal(J.vento.f) if J.vento else 0])

    def _f_momento(J):
        I, a = F["INI"][J.modo], _f_andou(J)
        if J.mi < 4 and a >= I[J.mi + 1]:
            _f_entra(J, J.mi + 1)
        elif J.vento and J.vento.vira and a >= J.vento.vira:
            J.vento = Estado(f=-J.vento.f, vira=0)
            J.marca = 2
            J.ev.append(["virou", sinal(J.vento.f)])

    def _f_dur(J):
        # Maré alta encurta o caminho. No pôr do sol a bola vai alta e devagar.
        return ((1.45 if J.modo == "calma" else max(.58, 1.5 * .955 ** J.rit))
            * (.35 + .65 * (J.yv - F["YP"]) / (F["YV"] - F["YP"])) * (1.22 if J.mom == "sol" else 1))

    def _f_poe(J, x, y, alvo, para, dur, **o):
        b = dict(x=x, y=y, x0=x, y0=y, alvo=alvo, para=para, dur=dur, p=0.0, q0=0, cur=0, ven=0, forte=0, desv=0,
            alto=1 if J.mom == "sol" else 0, marca=0)
        b.update(o)
        J.bola = Estado(**b)

    def _f_devolve(J, forte):
        q, r = PAR[J.par], sorte(J) * 2 - 1
        ve = J.vento.f if J.vento else 0
        # O vento empurra a chegada, e a chegada continua dentro da areia.
        alvo = lim(J.x + ve * .7 + r * q["abre"] * (1 + min(J.rit, 25) * .03) * (.75 if J.mom == "manha" else 1), F["A"] + 20, F["B"] - 20)
        cur = 0
        if sorte(J) < q["efeito"]:
            lado = -1 if sorte(J) < .5 else 1
            cur = lado * (70 + sorte(J) * 50)
        _f_poe(J, J.px, F["YP"], alvo, "voce", max(.47, _f_dur(J) * q["vel"] * (.82 if forte else 1) * (1.1 if cur else 1)),
            cur=cur, ven=ve * 1.5, marca=1 if J.marca > 0 else 0)
        if J.marca:
            J.marca -= 1
        J.ev.append(["par", J.px, cur, 1 if forte else 0])

    def _f_fim(J, m):
        J.fase, J.motivo, J.bola = "fim", m, None
        J.ev.append(["fim", m])

    def _f_acabou(J):
        return J.rel <= 0 if J.modo == "tempo" else J.falta <= 0

    def _f_caiu(J, quem):
        b, s = J.bola, J.seq
        J.quedas += 1
        J.seq = J.combo = J.arma = 0
        J.rit //= 2
        J.bola, J.esp = None, 1.3
        J.ev.append(["caiu", quem, b.x, s])
        if _f_acabou(J):
            _f_fim(J, "sol")

    def _f_bate(J, u):
        b, q, f, calma = J.bola, PAR[J.par], J.arma, J.modo == "calma"
        med = abs(u) <= F["CENTRO"]
        dobro = 2 if J.mom == "sol" else 1
        J.arma = 0
        J.seq += 1
        J.trocas += 1
        J.falta -= 1
        J.maior = max(J.maior, J.seq)
        g = 8 + int(min(J.rit, 20) * .3) + q["mais"] + (6 if calma else -1)
        if med:
            J.combo += 1
            J.medida += 1
            g += (4 if calma else 2) * min(J.combo, 5)
        else:
            J.combo = 0
        if f:
            g += 10
            J.fortes += 1
        g *= dobro
        J.pts += g
        J.rit += 1
        alvo = lim(b.x + u * 230, F["A"], F["B"])
        dur = _f_dur(J) * .92 * (.72 if f else 1)
        longe = max(0, abs(alvo - J.px) - 40) / dur
        J.vpar = max(q["corre"], longe * 1.1) if abs(u) <= .6 else q["corre"]
        J.ev.append(["bate", g, J.seq, J.combo if med else 0, f, b.x])
        if _f_acabou(J):
            return _f_fim(J, "sol")
        _f_momento(J)
        _f_poe(J, b.x, J.yv, alvo, "par", dur, forte=f)

    def _f_passa(J, dt):
        # Um por vez: avisa na beirada, depois entra.
        p = J.passa
        if p:
            if p.aviso > 0:
                p.aviso -= dt
            else:
                p.x += p.v * dt
                if p.x < -70 or p.x > 682:
                    J.passa = None
                    J.pp = J.t + (.5 + sorte(J) if J.mom == "cheia" else 6)
            return
        if J.t < J.pp or J.mom not in ("mare", "cheia"):
            return
        k = "boia"
        if J.mom == "cheia":
            k = ("cao", "mate", "boia")[J.qp % 3]
            J.qp += 1
        l = 1 if sorte(J) < .5 else -1
        J.passa = Estado(k=k, x=-60 if l > 0 else 672, v=l * PASSA[k], y=470 if J.mom == "mare" else 505, aviso=1.1, tocou=0)
        J.ev.append(["vem", k, l])

    def frescobol_passo(J, e, dt):
        if J.fase == "fim":
            return J
        calma = J.modo == "calma"
        mexe(J, e, dt, F["A"] - 20, F["B"] + 20)
        if J.fase == "pronto":
            if e.acao:
                J.fase, J.esp = "jogo", .35
                J.ev.append(["comeca"])
            return J
        b = J.bola
        if not (calma and b and b.para == "voce" and b.p >= 1):
            J.t += dt
            if not calma:
                J.rel = max(0, J.rel - dt)
            _f_momento(J)
            _f_passa(J, dt)
            J.yv += lim((F["YM"] if J.mom == "mare" else F["YV"]) - J.yv, -34 * dt, 34 * dt)
        if e.acao and not calma:
            J.arma = 0 if J.arma else 1
            J.ev.append(["arma", J.arma])
        if not b:
            J.px += lim(306 - J.px, -120 * dt, 120 * dt)
            J.esp -= dt
            if J.esp <= 0:
                if _f_acabou(J):
                    _f_fim(J, "sol")
                else:
                    _f_devolve(J, 0)
            return J
        if b.para == "par":
            J.px += lim(b.alvo - J.px, -J.vpar * dt, J.vpar * dt)
        else:
            J.px += lim(306 - J.px, -45 * dt, 45 * dt)
        ya = b.y
        b.p += dt / b.dur
        if calma and b.para == "voce" and b.p > 1:
            b.p = 1
        p, y1 = b.p, F["YP"] if b.para == "par" else J.yv
        b.y = b.y0 + (y1 - b.y0) * p
        b.x = lim(b.x0 + (b.alvo - b.x0) * p + b.cur * math.sin(math.pi * min(1, p)) + b.ven * (p * p - p), 30, 582)
        s = J.passa
        if s and not s.tocou and not b.desv and s.aviso <= 0 and (ya - s.y) * (b.y - s.y) <= 0 and abs(b.x - s.x) < 48:
            s.tocou = 1
            J.toques += 1
            J.pts += 25
            lado = -1 if sorte(J) < .5 else 1
            alvo = lim(b.x + lado * (70 + sorte(J) * 90), F["A"] + 20, F["B"] - 20)
            dur = max(b.dur * (1 - p), .6 if b.para == "par" else .95)
            J.ev.append(["toque", s.k, b.x])
            _f_poe(J, b.x, b.y, alvo, b.para, dur, q0=.5, desv=1, marca=1)
            if b.para == "par":
                J.vpar = max(J.vpar, abs(alvo - J.px) / dur * 1.1)
            return J
        if b.p < 1:
            return J
        if b.para == "par":
            if abs(b.x - J.px) <= 60:
                _f_devolve(J, b.forte)
            elif b.p > 1.08:
                _f_caiu(J, "par")
            return J
        u = (b.x - J.x) / float(F["MEIA"])
        if calma:
            if e.acao:
                if abs(u) <= 1:
                    _f_bate(J, u)
                else:
                    J.ev.append(["longe", sinal(u)])
            return J
        if abs(u) <= 1:
            _f_bate(J, u)
        elif b.p > 1.07:
            _f_caiu(J, "voce")
        return J
