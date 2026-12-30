# cabe_mais_um.rpy
# -------------------------------
# CABE MAIS UM: empilhe a louça da república até a visita chegar
# -------------------------------
# As regras não conhecem tela nem relógio. Repetem prototipos/celular8.js conta por conta,
# inclusive a ordem dos sorteios: mudar a ordem muda a partida e quebra a comparação de
# tests/evo_jogos.rpy. A dificuldade foi aprovada como está (C15).

init -1 python in jogos_regras:
    L = dict(CX=306, TEMPO=75, PECAS=24, META=720, NIV=(0, 200, 450, 721, 1200))
    # Tudo em pixels do celular. w: largura. h: altura. m: peso. b: para que lado o peso puxa.
    LOUCA = dict(
        raso=dict(w=200, h=24, m=3), fundo=dict(w=170, h=40, m=3), tigela=dict(w=138, h=58, m=2.4),
        copo=dict(w=68, h=80, m=1.1), caneca=dict(w=88, h=68, m=1.5, b=7), panela=dict(w=166, h=80, m=5, b=20),
        pote=dict(w=150, h=64, m=2), tampa=dict(w=160, h=26, m=1), forma=dict(w=246, h=32, m=4))
    SACO = ("raso", "raso", "fundo", "fundo", "tigela", "tigela", "copo", "copo", "caneca", "panela", "pote", "tampa", "forma")

    def louca_topo(p):
        return LOUCA[p.k]["w"] / 2.0 * .84 + 14 + (8 if p.perf else 0)

    def louca_base(p):
        return LOUCA[p.k]["w"] / 2.0 * .8 + 12

    def _l_altura(J):
        return sum(LOUCA[p.k]["h"] for p in J.pilha)

    def _l_tira(J):
        if not J.saco:
            J.saco = [k for k in SACO]
            for i in range(len(J.saco) - 1, 0, -1):
                k = int(sorte(J) * (i + 1))
                J.saco[i], J.saco[k] = J.saco[k], J.saco[i]
        return J.saco.pop()

    def _l_vem(J, k):
        J.lado *= -1
        J.vel = 0
        J.c = L["CX"] + (J.pilha[-1].x - L["CX"]) * .8 if J.pilha else L["CX"]
        x = J.c + J.lado * (110 + sorte(J) * 110 if J.modo == "calma" else 205)
        J.mov = Estado(k=k, x=x, t=0.0, f=-1 if sorte(J) < .5 else 1, cai=0, v=0.0, y=235.0, trocou=0)

    def louca_nova(modo="tempo", s=1):
        J = Estado(jogo="louca", modo="calma" if modo == "calma" else "tempo", z=semente(s), fase="pronto", t=0.0,
            rel=L["TEMPO"], falta=L["PECAS"], pilha=[], caidas=[], pts=0, combo=0, maior=0, perf=0, pares=0, quebrou=0,
            saco=[], guard="copo", mov=None, n=0, ev=[], lado=1, alto=0, c=L["CX"], vel=0.0, esp=0.0, acaba=None,
            motivo=None, de_pe=0, bal=0.0)
        _l_vem(J, "raso")
        return J

    def louca_analisa(J):
        """Onde a pilha está mais perto de cair: 0 é firme, 1 cai, e o sinal é o lado."""
        massa, soma, pior, onde = 0, 0, 0, -1
        for i in range(len(J.pilha) - 1, -1, -1):
            p = J.pilha[i]
            q = LOUCA[p.k]
            massa += q["m"]
            soma += q["m"] * (p.x + q.get("b", 0) * p.f)
            b = J.pilha[i - 1] if i else None
            bx, bs = (b.x, louca_topo(b)) if b else (L["CX"], 165)
            lo, hi = max(bx - bs, p.x - louca_base(p)), min(bx + bs, p.x + louca_base(p))
            r = sinal(p.x - bx) * 9 if hi <= lo else (soma / float(massa) - (lo + hi) / 2.0) / max(1, (hi - lo) / 2.0)
            if abs(r) > abs(pior):
                pior, onde = r, i
        return pior, onde

    def louca_solta(J):
        if not J.mov or J.mov.cai or J.fase == "fim":
            return False
        J.fase = "jogo"
        J.mov.cai, J.mov.v = 1, 300.0
        return True

    def louca_troca(J):
        # Uma troca por peça.
        m = J.mov
        if not m or m.cai or m.trocou or J.fase == "fim":
            return False
        m.k, J.guard, m.trocou = J.guard, m.k, 1
        J.ev.append(["troca", m.k])
        return True

    def louca_leva(J, x):
        if J.mov and not J.mov.cai:
            J.mov.x = lim(x, J.c - 270, J.c + 270)

    def _l_pousa(J):
        m, b, calma = J.mov, J.pilha[-1] if J.pilha else None, J.modo == "calma"
        # A peça pousa onde a tela mostra a de baixo, já inclinada pelo balanço.
        bx, vis = (b.x, b.dx) if b else (L["CX"], L["CX"])
        d = m.x - vis
        if not b:
            d = lim(d, -90, 90)
        par = bool(b and b.k == "pote" and m.k == "tampa" and abs(d) <= 30)
        if par:
            d = 0
        perf = abs(d) <= (7 if calma else 11)
        fica = 0 if perf else d
        J.pilha.append(Estado(k=m.k, x=bx + fica, f=m.f, perf=1 if perf else 0, alt=J.alto, sq=1.0, dx=vis + fica, rot=0.0, cor=J.n % 3))
        J.n += 1
        J.mov, J.esp = None, .22
        if calma:
            J.falta -= 1
        r, i = louca_analisa(J)
        if abs(r) >= 1:
            so = i == len(J.pilha) - 1
            q = J.pilha[i:]
            del J.pilha[i:]
            J.quebrou += 1
            J.combo = 0
            for n, z in enumerate(q):
                z.vx, z.vy, z.va, z.a = sinal(r) * (120 + n * 26), -120 - n * 20, sinal(r) * (2 + n * .3), 0.0
                J.caidas.append(z)
            J.alto = _l_altura(J)
            J.ev.append(["caiu" if so else "desabou", len(q), sinal(r)])
            if J.quebrou >= 3:
                J.acaba = "quebrou"
        else:
            J.alto = _l_altura(J)
            g = 10
            if perf:
                J.combo += 1
                J.perf += 1
                J.maior = max(J.maior, J.combo)
                g += 10 * min(J.combo, 4 if calma else 5)
            else:
                J.combo = 0
            if par:
                g += 30
                J.pares += 1
            J.pts += g
            J.ev.append(["par" if par else "encaixe" if perf else "pos", g, J.combo, sinal(d)])
        if calma and J.falta <= 0 and not J.acaba:
            J.acaba = "visita"

    def louca_passo(J, e, dt):
        J.t += dt
        if J.fase == "jogo" and J.modo == "tempo" and not J.acaba:
            J.rel -= dt
            if J.rel <= 0:
                J.rel, J.acaba = 0, "visita"
        m = J.mov
        if not e.dir:
            J.vel = 0
        if m:
            if m.cai:
                m.v += 4200 * dt
                m.y -= m.v * dt
                if m.y <= 0:
                    _l_pousa(J)
            elif J.modo == "tempo":
                m.t += dt
                periodo = max(1.9, 3.5 - .055 * J.n)
                m.x = J.c + J.lado * 205 * (2 / math.pi) * math.asin(.985 * math.cos(2 * math.pi * m.t / periodo))
            elif e.dir:
                J.vel = min(330, (J.vel or 60) + 500 * dt)
                louca_leva(J, m.x + e.dir * J.vel * dt)
        elif J.fase != "fim":
            if J.acaba:
                J.fase, J.motivo, J.de_pe = "fim", J.acaba, len(J.pilha)
                J.pts += J.de_pe * 5
                J.ev.append(["fim", J.acaba])
            else:
                J.esp -= dt
                if J.esp <= 0:
                    _l_vem(J, _l_tira(J))
        return J

    def louca_junta(J, balanco=0.0):
        """O balanço da pilha, uma vez a cada 1/60 s. Mexe em dx, que decide onde a próxima peça pousa."""
        r, onde = louca_analisa(J)
        an = 0 if onde < 0 else lim(r, -1, 1)
        J.bal += (an * abs(an) * .1 + balanco * abs(an) * .03 - J.bal) * .12
        for i, p in enumerate(J.pilha):
            solta = 0 <= onde <= i
            d = lim((p.alt - J.pilha[onde].alt + 20) * J.bal, -46, 46) if solta else 0
            p.dx += (p.x + d - p.dx) * .25
            p.rot = J.bal * .7 if solta else 0
            p.sq = max(0, p.sq - .09)
        return r, onde

    def louca_nivel(pts, rodadas):
        """Conta o recorde ou, para quem só joga por jogar, o número de rodadas."""
        return max(sum(1 for v in L["NIV"] if pts >= v), 3 if rodadas >= 6 else 2 if rodadas >= 3 else 1)
