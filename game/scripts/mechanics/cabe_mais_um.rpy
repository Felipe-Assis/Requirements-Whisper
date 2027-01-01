# cabe_mais_um.rpy
# -------------------------------
# CABE MAIS UM: empilhe a louça da república até a visita chegar
# -------------------------------
# As regras não conhecem tela nem relógio. Repetem prototipos/celular8.js conta por conta,
# inclusive a ordem dos sorteios: mudar a ordem muda a partida e quebra a comparação de
# tests/evo_jogos.rpy. A dificuldade foi aprovada como está (C15).
# Uma diferença, pedida na revisão: a última peça cai sozinha 5 s depois de a visita chegar.
# No protótipo, a partida esperava para sempre.

init -1 python in jogos_regras:
    L = dict(CX=306, TEMPO=75, FOLGA=5, PECAS=24, META=720, NIV=(0, 200, 450, 721, 1200))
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
            rel=L["TEMPO"], folga=L["FOLGA"], falta=L["PECAS"], pilha=[], caidas=[], pts=0, combo=0, maior=0, perf=0, pares=0, quebrou=0,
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
        elif J.modo == "tempo" and J.acaba and J.mov and not J.mov.cai:
            J.folga -= dt
            if J.folga <= 0:
                louca_solta(J)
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

define jogos.LOUCA_NOME = dict(raso=_("Prato raso"), fundo=_("Prato fundo"), tigela=_("Tigela"), copo=_("Copo"), caneca=_("Caneca"),
    panela=_("Panela"), pote=_("Pote"), tampa=_("Tampa"), forma=_("Forma"))
# Altura da pilha, em pixels do celular, e o que a tela comemora.
define jogos.MARCO = ((700, _("Passou do teto!")), (1330, _("Chegou no telhado!")), (1950, _("Nas nuvens!")), (3000, _("Oi, lua!")))

init python in jogos:
    def titulo_louca(g):
        """O nome na capa. Os outros dois jogos já trazem o nome desenhado."""
        for i, t in enumerate(__("Cabe|Mais Um").split("|")):
            d = renpy.text.text.Text(t, style="_text", size=98, font=store.gui.interface_text_font, bold=True, kerning=-4, color="#ff6b57", outlines=[(7, "#12343b", 0, 0)], substitute=False)
            cr = renpy.render(d, W, 200, 0, 0)
            g.rv.blit(cr, (int((W - cr.width) / 2), 52 + i * 93))

    class ArteLouca(Arte):
        # O balanço da pilha decide onde a peça pousa e anda uma vez a cada 1/60 s, com dois passos de regra.
        fixo = 1 / 60.0
        espera = 2.6

        def nova(self, modo, par, s):
            return regras.louca_nova(modo, s)

        def passo(self, m):
            if m.ent.acao:
                regras.louca_solta(m.J)
            for i in (0, 1):
                regras.louca_passo(m.J, m.ent, 1 / 120.0)
            regras.louca_junta(m.J, math.sin(m.J.t * 3.1) if m.T.mov else 0.0)

        def inicio(self, m):
            T = m.T
            T.cam = T.cx = T.trem = 0.0
            T.marco, T.vi, T.arrasta, T.ultima, m.J.hmax = 0, None, 0, False, 0
            t = __("Arraste ou use ◄ ►.|Depois, Soltar") if m.modo == "calma" else __("Toque, ou aperte espaço,|para soltar")
            T.dica = Estado(t=t, v=99)
            m.diz(t + ".")

        def ajuda(self, m):
            t = __("Espaço solta, seta para cima troca, P ou Esc pausa.")
            return t + " " + __("Setas para os lados movem.") if m.modo == "calma" else t

        def botoes(self, m):
            # O Trocar é desenhado aqui, com a peça guardada dentro.
            l = [botao("troca", 16, 172, solto=True)]
            if m.modo != "calma":
                return l + [botao("acao", 206, 390, __("Soltar"), pri=True)]
            seta = 102 if renpy.variant("touch") else 92
            return l + [botao("esq", 200, seta, icone="i-esq"), botao("acao", 212 + seta, 372 - 2 * seta, __("Soltar"), pri=True, p=31), botao("dir", 596 - seta, seta, icone="i-dir")]

        def motivo(self, J):
            return __("A visita chegou. %s de pé.") % J.de_pe if J.motivo == "visita" else __("Três quebras. A visita que lute.")

        def numeros(self, J):
            return [(_("Encaixes"), __("%s de %s") % (J.perf, J.n)), (_("Maior sequência"), J.maior), (_("Potes com tampa"), J.pares), (_("Quebras"), J.quebrou)]

        def conselho(self, J):
            if J.pts >= 1200:
                return _("Agora falta só lavar a de verdade.")
            if J.quebrou >= 3:
                return _("Quando a pilha pender, solte a próxima um pouco para o outro lado.")
            if J.maior < 3:
                return _("Dois encaixes seguidos já valem mais que quatro peças soltas.")
            return _("Guarde uma peça larga para depois do copo.")

        # ------------------------------------------------ controles
        def aperta(self, m, quem, k, x, y, toque):
            if k == "troca":
                regras.louca_troca(m.J)
                return True
            if k == "tela" and m.modo == "calma":
                # No Sem pressa a tela arrasta a peça. Quem solta é o botão.
                m.pm, m.T.arrasta = quem, x
                return True
            return False

        def move(self, m, quem, x, y):
            if m.pm == quem and m.modo == "calma" and m.J.mov:
                regras.louca_leva(m.J, m.J.mov.x + x - m.T.arrasta)
                m.T.arrasta = x

        def tecla(self, m, k, baixou, repete):
            if k in (pygame.K_UP, pygame.K_t):
                if baixou and not repete:
                    regras.louca_troca(m.J)
                return True
            if k == pygame.K_DOWN:
                if baixou and not repete:
                    m.age("baixo")
                return True
            return False

        # ------------------------------------------------ o que aconteceu
        def lado(self, r):
            return __("direita") if r > 0 else __("esquerda")

        def eventos(self, m):
            J, T = m.J, m.T
            fila, J.ev = J.ev, []
            cx = regras.L["CX"]
            for e in fila:
                k = e[0]
                x = (J.pilha[-1].x if J.pilha else cx) - T.cx
                y = 830 + T.cam - J.alto
                if J.n == 1 and T.dica and T.dica.v > 9:
                    T.dica = None
                if k in ("encaixe", "par"):
                    g, n = e[1], e[2]
                    toca("louca-tim-%d" % min(n, 10))
                    T.espalha(x, y, 26 if k == "par" else 8 + n * 3, ("#ffc24b", "#fff3dc", "#ff6b57", "#8fd9c4"), l=110, f=420, s=320, v=.7)
                    t = __("Se acharam!") if k == "par" else __("Encaixou! ×%s") % n if n > 1 else __("Encaixou!")
                    T.sobe(t, x, y - 70, 42 if k == "par" else 32 + min(n, 6) * 2, "#ffc24b", "#12343b", 1.1)
                    T.sobe("+%d" % g, x + 120, y - 20, 28, "#fff3dc", "#12343b", 1.1)
                    m.dica("perf", _("Centro com centro encaixa|e a sequência vale mais"))
                elif k == "pos":
                    toca("louca-pousa-%d" % random.randrange(3))
                    T.sobe("+%d" % e[1], x + 110, y - 20, 26, "#fff3dc", "#12343b", 1.1)
                    r = regras.louca_analisa(J)[0]
                    if abs(r) > .5:
                        m.dica("torta", _("Pendeu para a direita.|Conserte com a próxima do outro lado") if r > 0 else _("Pendeu para a esquerda.|Conserte com a próxima do outro lado"))
                elif k in ("caiu", "desabou"):
                    toca("louca-caco")
                    T.trem = 14.0 if k == "caiu" else 26.0
                    T.sobe(__("Crec!") if k == "caiu" else __("Foram %s!") % e[1], x, y - 110, 46, "#ff6b57", "#12343b", 1.1)
                    m.diz((__("Uma peça caiu.") if k == "caiu" else __("%s peças caíram.") % e[1]) + " " + __("Quebra %s de 3.") % J.quebrou)
                elif k == "troca":
                    toca("louca-troca")
                    m.diz(__("Agora: %s.") % __(LOUCA_NOME[e[1]]).lower())
                elif k == "fim":
                    T.dica = None
                    toca("louca-visita" if e[1] == "visita" else "louca-acabou")
                    m.diz(__(self.motivo(J)))
                if k in ("encaixe", "par", "pos"):
                    J.hmax = max(J.hmax, J.alto)
                    if T.marco < len(MARCO) and J.alto >= MARCO[T.marco][0]:
                        T.sobe(__(MARCO[T.marco][1]), W / 2, y - 170, 38, "#fff", "#12343b", 1.1)
                        T.marco += 1
                        toca("louca-marco")
            v = J.mov
            if m.modo == "tempo" and J.acaba and v and not v.cai and not T.ultima:
                T.ultima = True
                t = __("Última peça!|Ela cai sozinha em %s segundos") % regras.L["FOLGA"]
                T.dica = Estado(t=t, v=regras.L["FOLGA"])
                m.diz(t + ".")
            if v is not None and v is not T.vi:
                T.vi = v
                if J.n > 1:
                    if v.k == "panela":
                        m.dica("panela", _("O cabo pesa. Compense um pouco"))
                    elif v.k == "copo":
                        m.dica("copo", _("Copo é base ruim.|Trocar guarda para depois"))
                    elif v.k == "pote":
                        m.dica("pote", _("Pote quer tampa em cima"))
                if m.modo == "calma":
                    r = regras.louca_analisa(J)[0]
                    t = __(LOUCA_NOME[v.k])
                    if v.k == "panela":
                        t += __(", cabo para a %s") % self.lado(v.f)
                    t += ". " + (__("Pilha pendendo para a %s.") % self.lado(r) if abs(r) > .5 else __("Pilha firme."))
                    m.diz(t + " " + __("Faltam %s.") % J.falta)

        def anima(self, m, dt):
            J, T = m.J, m.T
            for p in J.caidas:
                p.vy -= 1500 * dt
                p.dx += p.vx * dt
                p.alt += p.vy * dt
                p.a += p.va * dt
            J.caidas = [p for p in J.caidas if 830 + T.cam - p.alt < H + 300]
            T.trem = 0.0 if T.trem < .5 else T.trem * .86 ** (dt * 60)
            alvo = max(0, J.alto - 300)
            visita = J.fase == "fim" and J.motivo == "visita"
            if visita and T.fim > .5:
                # A câmera desce para mostrar a pilha inteira.
                alvo = 0
            antes = T.cam
            T.cam += (alvo - T.cam) * min(1, dt * (2.6 if visita else 5))
            T.cx += ((J.c - W / 2) * .9 - T.cx) * min(1, dt * 3)
            for l in (T.textos, T.pedacos):
                for p in l:
                    p.y += T.cam - antes

        # ------------------------------------------------ desenho
        def peca(self, g, k, cor, f, cara, x, y, r=0.0, sx=1.0, sy=1.0, pele=None, a=1.0):
            """Uma peça com a base em (x, y)."""
            tinge = k in ("raso", "fundo", "tigela", "caneca")
            g.img("louca/%s-%s-%d-%s" % (k, pele if tinge and pele else "comum", cor % 3 if tinge else 0, "e" if f < 0 and k in ("caneca", "panela") else "d"),
                x, y, e=sx, ey=sy, r=r, a=a)
            h = regras.LOUCA[k]["h"]
            if h >= 40 and k != "tampa":
                d = h * .44 * sy
                g.img("louca/cara-%s-%d" % (cara, 13 if k == "copo" else 17), x + d * math.sin(r), y - d * math.cos(r), e=sx, ey=sy, r=r, a=a)

        def tracos(self, g, x, y0, y1, traco, vao, l, cor):
            while y0 < y1:
                g.ret(x - l / 2.0, y0, l, min(traco, y1 - y0), 0, cor)
                y0 += traco + vao

        def predio(self, g, T, topo):
            """Cozinha, vizinho de cima, telhado e céu. Só entra o andar que aparece."""
            k, cam, d = "louca/", T.cam, -T.cx * .35
            Y = lambda a: 830 + cam - a
            ve = lambda a, b: Y(b) < H and Y(a) > 0
            if Y(1270) > 0:
                f = (1300, 2000, 2700, 3400)
                z = lim(cam + 500, 1300, 3399)
                i = sum(1 for v in f[1:3] if z >= v)
                # O céu e as estrelas foram guardados menores.
                g.img(k + "ceu-%d" % i, 0, 0, e=4, canto=True)
                g.img(k + "ceu-%d" % (i + 1), 0, 0, e=4, a=(z - f[i]) / float(f[i + 1] - f[i]), canto=True)
                if cam > 1500:
                    g.img(k + "estrelas", d, Y(2300) - 1520, e=2, canto=True)
                    if ve(3000, 3200):
                        g.img(k + "lua", 470 + d, Y(3080))
                for x, a, s in ((30, 1950, 1), (400, 2180, .8), (120, 2480, 1.2), (420, 2790, 1)):
                    if ve(a - 60, a + 90):
                        g.img(k + "nuvem", x + 50 * s + d, Y(a) - 10 * s, e=s)
                if ve(1500, 1900):
                    x = 460 + d + (math.sin(T.t * .8) * 18 if T.mov else 0)
                    g.img(k + "linha-pipa", x, Y(1810), canto=True)
                    g.img(k + "pipa", x, Y(1810))
                if ve(1290, 1700):
                    g.img(k + "telhado", -120 + d, Y(1604), canto=True)
            if ve(700, 1300):
                g.img(k + "vizinho", -120 + d, Y(1270), canto=True)
                for x in (456, 478):
                    g.img(k + "pupila", x + d, Y(938) + (-3 if topo > 1000 else 3))
            if ve(-180, 640):
                g.img(k + "cozinha", -120 + d, Y(640), canto=True)
            for a in (640, 1270):
                if ve(a - 20, a + 80):
                    if topo > a - 40:
                        # A pilha passou: a laje abre no meio.
                        g.img(k + "laje-%d-e" % a, 0, Y(a + 60) - 5, canto=True)
                        g.img(k + "laje-%d-d" % a, 482, Y(a + 60) - 5, canto=True)
                    else:
                        g.img(k + "laje-%d" % a, -120 + d, Y(a + 60) - 5, canto=True)
            if ve(-60, 0):
                g.img(k + "balcao", -120 + d, Y(0) - 3, canto=True)

        def desenha(self, tela_, m):
            J, T, cx = m.J, m.T, m.T.cx
            rv = renpy.Render(W, H)
            g = Pena(rv, tela_.maior)
            Y = lambda a: 830 + T.cam - a
            topo, pele = J.alto, "ouro" if T.nivel >= 5 else "azul" if T.nivel >= 3 else None
            self.predio(g, T, topo)
            r, onde = regras.louca_analisa(J)
            medo = abs(r) > .62
            alta = store.louca_altura
            if alta > 300 and 150 < Y(alta) < 830:
                for i in range(22):
                    g.ret(i * 28, Y(alta) - 2, 16, 4, 0, "#fff")
                g.txt(__("Sua pilha mais alta"), W - 14, Y(alta) - 14, 26, "#fff", al=1, borda="#12343b")
            for i, p in enumerate(J.pilha):
                y = Y(p.alt)
                if -140 < y < H + 160:
                    s = p.sq if T.mov else 0
                    cara = "feliz" if p.sq > 0 and p.perf else "medo" if medo and i >= onde else "feliz" if p.perf else "ok"
                    self.peca(g, p.k, p.cor, p.f, cara, p.dx - cx, y, p.rot, 1 + s * .14, 1 - s * .2, pele)
            for p in J.caidas:
                self.peca(g, p.k, p.cor, p.f, "medo", p.dx - cx, Y(p.alt), p.a, pele=pele)
            v = J.mov
            if v and J.fase != "fim":
                y, h, x = Y(topo) - v.y, regras.LOUCA[v.k]["h"], v.x - cx
                if v.cai:
                    g.img("louca/luva-1", x, Y(topo) - 235 - h - (v.v - 300) * .03)
                else:
                    if J.modo == "calma" or J.n < 4:
                        self.tracos(g, x, y + 8, Y(topo), 6, 12, 5, "#12343b99")
                        if J.pilha:
                            self.tracos(g, J.pilha[-1].dx - cx, Y(topo) - 52, Y(topo) - 4, 6, 12, 5, "#fff")
                    g.img("louca/luva-0", x, y - h)
                self.peca(g, v.k, J.n, v.f, "medo" if v.cai else "ok", x, y, pele=pele)
            soltos(g, T)
            t = T.trem if T.mov else 0
            tela_.rv.subpixel_blit(rv, ((random.random() - .5) * t, (random.random() - .5) * t))
            g = tela_
            if J.fase != "fim" and len(J.pilha) > 1 and abs(r) > .5:
                if r > 0:
                    a = __("Quase caindo para a direita ►") if medo else __("Balançando para a direita ►")
                else:
                    a = __("◄ Quase caindo para a esquerda") if medo else __("◄ Balançando para a esquerda")
                g.faixa(a, 118, "#ff6b57" if medo else "#fff3dc", "#12343b", "#12343b")
            if T.dica and J.fase != "fim":
                g.aviso(T.dica.t, "#0c2a30", "#fff3dc", 832)
            g.ret(0, 0, W, 104, 0, "#0c2a30")
            g.ret(0, 848, W, 160, 0, "#0c2a30")
            if not m.parado:
                self.placar(g, m)

        def placar(self, g, m):
            J, T = m.J, m.T
            quem, meta = dono_720()
            toque = renpy.variant("touch")
            g.txt(str(J.pts), 18, 56, 46, "#fff3dc", al=0, maximo=205)
            g.txt(__("Passou o %s!") % quem if J.pts > meta else __("%s fez %s") % (quem, meta), 18, 92, 26, "#ffc24b" if J.pts > meta else "#b9d8d4", al=0, maximo=188 if toque else 205)
            # A visita anda até a porta.
            a, z = (226, 396) if toque else (236, 436)
            tempo = J.modo == "tempo"
            f = 1 - J.rel / float(regras.L["TEMPO"]) if tempo else 1 - J.falta / float(regras.L["PECAS"])
            x = a + (z - a - 30) * f
            g.ret(a, 60, z - a, 8, 4, "#ffffff2e")
            g.ret(a, 60, max(10, x - a), 8, 4, "#ffc24b")
            g.img("louca/visita", x, 46 - (abs(math.sin(T.t * 7)) * 4 if T.mov and J.fase == "jogo" else 0))
            g.img("louca/porta", z - 9, 46)
            fim = tempo and J.rel <= 10 and J.fase == "jogo" or not tempo and J.falta <= 4
            if J.fase == "fim":
                t = __("Chegou!") if J.motivo == "visita" else __("Acabou")
            elif tempo and J.acaba:
                t = __("Última peça")
            elif tempo:
                t = (__("Tá chegando! %s") if fim else __("%s s")) % int(math.ceil(J.rel))
            else:
                t = __("faltam %s") % J.falta
            g.txt(t, (a + z) / 2.0, 95, 27 if toque else 26, "#ffc24b" if fim else "#b9d8d4", maximo=164 if toque else 206)
            centro = 469 if toque else 489
            for i in range(3):
                g.img("louca/quebra-%d" % (i < J.quebrou), centro + (i - 1) * 27, 42)
            g.txt(__("quebras"), centro, 92, 27 if toque else 24, "#b9d8d4", maximo=114 if toque else 84)
            on = "troca" in m.alvos.values()
            g.caixa(16, 864, 172, 126, 16, "#3b5a60" if on else "#24454b", "#b9d8d4", 3)
            q = regras.LOUCA[J.guard]
            self.peca(g, J.guard, J.n + 1, 1, "ok", 102, 940, sx=min(.62, 130.0 / q["w"], 56.0 / q["h"]), sy=min(.62, 130.0 / q["w"], 56.0 / q["h"]),
                pele="ouro" if T.nivel >= 5 else "azul" if T.nivel >= 3 else None, a=.4 if J.mov and J.mov.trocou else 1.0)
            g.txt(__("Trocar"), 102, 978, 27, "#fff", maximo=150)

    ARTE["louca"] = ArteLouca()
