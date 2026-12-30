# xo_pombo.rpy
# -------------------------------
# XÔ, POMBO!: defenda a mesa da padaria com um borrifador
# -------------------------------
# As regras não conhecem tela nem relógio: recebem a entrada e um passo de tempo fixo.
# Repetem prototipos/jogos11.js conta por conta, inclusive a ordem dos sorteios: mudar a
# ordem muda a partida e quebra a comparação de tests/evo_jogos.rpy.

init -1 python in jogos_regras:
    P = dict(TEMPO=75, JATOS=75, XP=(96, 236, 376, 516), YPAO=690, YG=752, DX=88, DY=78, BOC=20, MESA=20,
        NIV=(0, 350, 900, 1350, 1800))
    MESAS = ("pao", "coisas", "revoada", "sindico")
    VOLTA = ("ultimo", "coisas", "revoada", "sindico")
    COISAS = ("colher", "chave", "oculos", "acucar")
    # Segundos para subir com a peça no bico. O que é leve sobe como o pão.
    SOBE = dict(pao=1.6, oculos=1.6, acucar=1.6, colher=3, chave=3)
    ACERTOS = ("molhou", "chefe", "chefeFoi")

    def _p_mesa(n):
        # c: pombos por fila. l: filas. n: pombos por bando. chefe: jatos que o Síndico aguenta. v: voltas na lista.
        v = (n - 1) // 4
        k = (VOLTA if v else MESAS)[(n - 1) % 4]
        o = dict(pao=dict(c=5, l=2), ultimo=dict(c=5, l=2), coisas=dict(c=5, l=3), revoada=dict(n=7 if v else 5),
            sindico=dict(c=4, l=1, chefe=8 + v))[k]
        o.update(k=k, v=v)
        return o

    def _p_pecas(k):
        if k == "coisas":
            return [Estado(t=t, i=i, k=0, x=P["XP"][i], e=1) for i, t in enumerate(COISAS)]
        pratos = dict(revoada=(), pao=(0, 1, 2, 3), sindico=(1, 2), ultimo=(9,))[k]
        return [Estado(t="pao", i=i, k=b, x=(306 if i == 9 else P["XP"][i]) + (b - 1.5) * P["BOC"], e=1)
            for i in pratos for b in range(4)]

    def _p_pombo(**k):
        q = dict(c=0, l=0, f=0, b=0, x=0.0, y=0.0, est="fila", p=0.0, vx=0, alvo=None, leva=None, x0=0.0, y0=0.0, xa=0.0, lado=1)
        q.update(k)
        return Estado(**q)

    def _p_monta(J):
        o = _p_mesa(J.onda)
        J.k = o["k"]
        J.pecas = _p_pecas(o["k"])
        J.caro, J.chefe, J.pombos = [], None, []
        J.dir = -1 if sorte(J) < .5 else 1
        J.fx = J.fy = 0
        J.mt = .9 if J.onda == 1 else 2.2
        J.ct = 2.4
        J.escapou = 0
        if J.k == "revoada":
            for b in range(3):
                l = 1 if sorte(J) < .5 else -1
                y = 240 + int(sorte(J) * 3) * 80
                v = (160 + o["v"] * 15) * l
                for i in range(o["n"]):
                    f = (i + 1) // 2 * 58
                    J.pombos.append(_p_pombo(l=(b + i) % 3, b=b, est="voa", vx=v,
                        x=(-40 - f if l > 0 else 652 + f) - v * b * 2.3, y=y + (1 if i % 2 else -1) * ((i + 1) // 2) * 30))
        else:
            chefe = o.get("chefe", 0)
            J.fx = 306 - (o["c"] - 1) * P["DX"] / 2.0
            J.fy = 330 if chefe else 196
            for l in range(o["l"]):
                for c in range(o["c"]):
                    tipo = 2 if chefe else {0: 2, 1: 1}.get(o["l"] - 1 - l, 0)
                    J.pombos.append(_p_pombo(c=c, l=tipo, f=l, x=J.fx + c * P["DX"], y=J.fy + l * P["DY"]))
            if chefe:
                J.chefe = Estado(x=306.0, y=214, hp=chefe, max=chefe, t=0.0, abre=0, d=J.dir, ct=0)
        J.total = len(J.pombos)
        J.prim = 1
        J.ev.append(["onda", J.onda, J.k])

    def pombo_novo(modo="tempo", s=1, ini=0):
        J = Estado(jogo="pombo", modo="calma" if modo == "calma" else "tempo", z=semente(s), fase="pronto", t=0.0,
            rel=P["TEMPO"], jat=P["JATOS"], x=306.0, vel=0.0, jatos=[], caro=[], pecas=[], k="", onda=ini + 1, pombos=[],
            chefe=None, esp=0.0, jan=0.0, cad=0.0, entup=0.0, pts=0, combo=0, maior=0, tiros=0, molhou=0, mergulho=0,
            chefes=0, perdas=0, devolvidos=0, limpas=0, ev=[], motivo=None)
        _p_monta(J)
        J.ev = []
        return J

    def restam(J):
        return sum(1 for p in J.pecas if p.e == 1)

    def no_bico(J):
        return sum(1 for p in J.pecas if p.e == 2)

    def _p_perto(J, x):
        # A peça livre mais perto. Quem já foi escolhida por outro pombo fica de fora.
        m, d = -1, 1e9
        for i, p in enumerate(J.pecas):
            e = abs(p.x - x)
            if p.e == 1 and e < d and not any(q.alvo == i for q in J.pombos):
                m, d = i, e
        return m

    def _p_some(J, i):
        p = J.pecas[i]
        p.e = 0
        J.perdas += 1
        J.ev.append(["levou", p.x, restam(J) + no_bico(J), p.t])

    def _p_fim(J, m):
        J.fase, J.motivo, J.jatos = "fim", m, []
        J.ev.append(["fim", m])

    def _p_ponto(J, g):
        # Do terceiro acerto seguido em diante, cada um vale 4 a mais. No Sem pressa, 3 a mais desde o segundo, e 8 fixos.
        J.combo += 1
        J.maior = max(J.maior, J.combo)
        g += 3 * min(J.combo - 1, 6) + 8 if J.modo == "calma" else 4 * max(0, min(J.combo - 2, 12))
        J.pts += g
        return g

    def _p_fila(J, dt, calma):
        """O bando anda de lado, e um de cada vez abre as asas, mostra que peça quer e desce atrás dela."""
        viv, n = J.pombos, J.onda
        v = (24 + 6 * min(n, 9)) * (1 + .9 * (1 - len(viv) / float(J.total))) * (.6 if calma else 1)
        J.fx += J.dir * v * dt
        a, b, y = 1e9, -1e9, 0
        for q in viv:
            x = J.fx + q.c * P["DX"]
            a, b = min(a, x), max(b, x)
            if q.est == "fila":
                y = max(y, J.fy + q.f * P["DY"])
        if J.dir > 0 and b > 568 or J.dir < 0 and a < 44:
            J.dir *= -1
            J.fy += 20
        if y > 600:
            q = max((z for z in viv if z.est == "fila"), key=lambda z: z.f)
            i = _p_perto(J, J.fx + q.c * P["DX"])
            if i >= 0:
                _p_some(J, i)
            J.fy = 330 if J.chefe else 196
            J.ev.append(["pousou"])
        J.mt -= dt
        if J.mt <= 0:
            f = [q for q in viv if q.est == "fila"]
            k = int(sorte(J) * len(f))
            q = f[k] if f else None
            i = _p_perto(J, q.x) if q else -1
            if i >= 0:
                q.est, q.p, q.alvo = "aviso", 0.0, i
                J.ev.append(["aviso", q.x, q.y, J.pecas[i].t])
            J.mt = (max(1, 1.9 - .12 * n) + sorte(J) * .8) * (.85 if J.k == "coisas" else 1)
        if not calma and n > 1:
            J.ct -= dt
            if J.ct <= 0:
                q = viv[int(sorte(J) * len(viv))]
                if q.est == "fila":
                    J.caro.append(Estado(x=q.x, y=q.y + 26))
                J.ct = max(.9, 2.6 - .2 * n) * (.6 + sorte(J) * .8)

    def _p_anda(J, q, dt):
        if q.est == "voa":
            if J.esp <= 0:
                q.x += q.vx * dt
            return
        x, y = J.fx + q.c * P["DX"], J.fy + q.f * P["DY"]
        if q.est == "fila":
            q.x, q.y = x, y
        elif q.est == "aviso":
            q.x, q.y = x, y
            q.p += dt / .75
            if q.p >= 1:
                q.est, q.p, q.x0, q.y0, q.xa = "desce", 0.0, x, y, J.pecas[q.alvo].x
                q.lado = -1 if sorte(J) < .5 else 1
        elif q.est == "desce":
            q.p += dt / max(1.15, 1.8 - .07 * J.onda)
            p = min(1, q.p)
            q.x = lim(q.x0 + (q.xa - q.x0) * p + q.lado * 60 * math.sin(math.pi * p), 34, 578)
            q.y = q.y0 + (P["YPAO"] - 44 - q.y0) * p ** 1.3
            if p >= 1:
                w = J.pecas[q.alvo]
                w.e = 2
                q.leva, q.est, q.p, q.x0, q.y0 = q.alvo, "volta", 0.0, q.x, q.y
                J.ev.append(["pegou", w.x, w.t])
        else:
            q.p += dt / float(SOBE[J.pecas[q.leva].t])
            p = min(1, q.p)
            q.x = q.x0 + (x - q.x0) * p
            q.y = q.y0 + (y - q.y0) * p
            if p >= 1:
                q.est = "fila"
                _p_some(J, q.leva)
                q.leva = q.alvo = None

    def _p_jato(J, w, h, dt):
        """Anda a água. Devolve se ela continua no ar."""
        w.y -= 900 * dt
        if h and J.chefe and J.esp <= 0 and abs(w.y - h.y) < 44 and abs(w.x - h.x) < (78 if h.abre else 52):
            if h.abre:
                J.ev.append(["guarda", w.x, h.y])
                return False
            h.hp -= 1
            if h.hp <= 0:
                J.chefes += 1
                J.ev.append(["chefeFoi", h.x, h.y, _p_ponto(J, 100)])
                J.chefe = None
            else:
                J.ev.append(["chefe", h.x, h.y, _p_ponto(J, 10), h.hp])
            return False
        for i, q in enumerate(J.pombos):
            if abs(w.x - q.x) < 25 and abs(w.y - q.y) < 30:
                ar = q.est in ("desce", "volta")
                # O primeiro pombo de cada mesa vale 10, os outros 4, e no ar 15.
                g = _p_ponto(J, 10 if J.prim else 15 if ar else 4)
                J.prim = 0
                J.molhou += 1
                if q.est not in ("fila", "voa"):
                    J.mergulho += 1
                pc = J.pecas[q.leva] if q.leva is not None else None
                if pc:
                    pc.e = 1
                    J.devolvidos += 1
                del J.pombos[i]
                J.ev.append(["molhou", q.x, q.y, g, 1 if ar else 0, q.l, J.combo])
                if pc:
                    J.ev.append(["devolveu", q.x, q.y, pc.t, pc.x])
                return False
        if w.y < 120:
            J.combo = 0
            J.ev.append(["errou", w.x])
            return False
        return True

    def _p_caroco(J, c, dt):
        c.y += 270 * dt
        if P["YG"] < c.y < P["YG"] + 60 and abs(c.x - J.x) < 28 and J.entup <= 0:
            J.entup, J.combo = 1.2, 0
            J.ev.append(["entupiu", J.x])
            return False
        return c.y < 850

    def pombo_passo(J, e, dt):
        if J.fase == "fim":
            return J
        calma = J.modo == "calma"
        mexe(J, e, dt, 40, 572)
        J.cad -= dt
        quer = e.acao or e.segura
        if J.fase == "pronto":
            if not quer:
                return J
            J.fase = "jogo"
            J.ev.append(["comeca"])
        if quer and J.cad <= 0 and J.entup <= 0 and J.esp <= 0 and (not calma or not J.jatos and J.jan <= 0 and J.jat > 0):
            J.jatos.append(Estado(x=J.x, y=P["YG"]))
            J.cad = .36
            J.tiros += 1
            if calma:
                J.jat -= 1
                J.jan = .6
            J.ev.append(["jato"])
        # Sem pressa: o mundo só anda enquanto a água voa.
        if calma and pombo_parado(J):
            if J.jat <= 0:
                _p_fim(J, "agua")
            return J
        J.jan -= dt
        J.t += dt
        if J.entup > 0:
            J.entup -= dt
        if not calma:
            J.rel = max(0, J.rel - dt)
            if J.rel <= 0:
                _p_fim(J, "cafe")
                return J
        if J.esp > 0:
            J.esp -= dt
            if J.esp <= 0:
                J.onda += 1
                _p_monta(J)
        h, solta = J.chefe, J.k == "revoada"
        if J.pombos and J.esp <= 0 and not solta:
            _p_fila(J, dt, calma)
        for q in J.pombos:
            _p_anda(J, q, dt)
        if solta and J.esp <= 0:
            ficam = [q for q in J.pombos if not (q.x > 652 if q.vx > 0 else q.x < -40)]
            J.escapou += len(J.pombos) - len(ficam)
            J.pombos = ficam
        if h and J.esp <= 0:
            # O guarda-chuva abre e fecha. Aberto, a água não passa.
            h.t += dt
            h.abre = 1 if h.t % 2.9 > 1.8 else 0
            h.x += h.d * (45 if calma else 85) * dt
            if h.x > 510:
                h.d = -1
            if h.x < 102:
                h.d = 1
            if not calma:
                h.ct = (h.ct or 1.6) - dt
                if h.ct <= 0:
                    J.caro.append(Estado(x=h.x, y=h.y + 50))
                    h.ct = 1.5
        J.jatos = [w for w in J.jatos if _p_jato(J, w, h, dt)]
        J.caro = [c for c in J.caro if _p_caroco(J, c, dt)]
        if J.esp > 0:
            return J
        # A mesa acaba sem pombo, e o que sobrou vale até 20 pontos vezes o número dela, ou sem nada em cima.
        T = len(J.pecas)
        vazia = T and not restam(J) and not no_bico(J)
        if not vazia and (J.pombos or J.chefe):
            return J
        if vazia:
            J.ev.append(["levaram", [[q.x, q.y, q.l] for q in J.pombos], [J.chefe.x, J.chefe.y] if J.chefe else None])
            J.pombos, J.chefe = [], None
        else:
            g = int(math.floor(P["MESA"] * J.onda * (restam(J) / float(T) if T else 1 - J.escapou / float(J.total)) + .5))
            J.pts += g
            J.limpas += 1
            J.ev.append(["limpou", J.onda, g, 0 if T else J.escapou])
        J.caro = []
        if calma and J.onda >= 4:
            _p_fim(J, "pao" if vazia else "xo")
            return J
        J.esp = .8
        return J

    def pombo_parado(J):
        return J.jan <= 0 and J.esp <= 0 and not J.jatos

    def pombo_preve(J, x):
        """Só para o Sem pressa: joga uma cópia para saber o que a água encontra se sair agora."""
        C = J.copia()
        C.x, C.ev, C.cad = x, [], 0
        for i in range(50):
            pombo_passo(C, Entrada(acao=i == 0), 1 / 60.0)
            for a in C.ev:
                if a[0] in ACERTOS or a[0] in ("guarda", "errou"):
                    return a
            C.ev = []
        return None

    # Sete colunas de 76 pixels, para jogar só de ouvido no Sem pressa.
    def coluna_de(x):
        return lim(1 + int(math.floor((x - 40) / 76.0)), 1, 7)

    def coluna_x(c):
        return 78 + (c - 1) * 76

    def pombo_ouve(J):
        """Onde borrifar, e não só onde o pombo está."""
        pontos = []
        for c in range(1, 8):
            for d in (0, -13, 13, -26, 26):
                a = pombo_preve(J, coluna_x(c) + d)
                if a and a[0] in ACERTOS:
                    pontos.append(dict(col=c, x=coluna_x(c) + d, oque="pombo" if a[0] == "molhou" else "chefe"))
                    break
        m = pombo_preve(J, J.x)
        leva = [q for q in J.pombos if q.leva is not None]
        return dict(voce=coluna_de(J.x), pontos=pontos, alvos=[p["col"] for p in pontos],
            perto=min(pontos, key=lambda p: abs(p["x"] - J.x)) if pontos else None,
            mira=bool(m and m[0] in ACERTOS), k=J.k, tem=restam(J) + no_bico(J), de=len(J.pecas),
            leva=coluna_de(leva[0].x) if leva else 0, jat=J.jat, sindico=bool(J.chefe) and J.esp <= 0,
            abre=bool(J.chefe and J.chefe.abre))
