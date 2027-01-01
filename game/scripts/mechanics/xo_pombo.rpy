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

# Nome na placa, frase da placa e nome curto na faixa.
define jogos.MESA = dict(
    pao=(_("Pão na chapa"), _("Não deixe levarem o pão"), _("pão na chapa")),
    coisas=(_("Mesa sem pão"), _("Coisa leve sobe mais rápido"), _("sem pão")),
    revoada=(_("Revoada"), _("Nada a perder. Molhe quem der"), _("revoada")),
    sindico=(_("O Síndico chegou!"), _("Guarda-chuva aberto protege"), _("o Síndico")),
    ultimo=(_("O último pão"), _("Todos querem o mesmo"), _("o último pão")))
define jogos.COISA = dict(pao=_("um pedaço de pão"), colher=_("a colher"), chave=_("a chave"), oculos=_("os óculos"), acucar=_("o açúcar"))
define jogos.PESO = dict(oculos=_("leves"), acucar=_("leve"), colher=_("pesada"), chave=_("pesada"))
define jogos.OFENSA = (_("Que falta de respeito!"), _("Eu ia pagar!"), _("Vou reclamar!"), _("Meu topete!"), _("Nem queria mesmo."),
    _("Volto com a família."), _("Era só uma provinha!"), _("Isso é jeito?"))
define jogos.SINDICO = (_("Vou abrir uma ata!"), _("Isso dá multa!"), _("Meu bigode!"), _("Olha o regimento!"))

init python in jogos:
    CAFE, VERDE, CREME, OURO, TOMATE = "#3a2219", "#2f7a58", "#fff4dc", "#ffd36b", "#d9482b"

    def pesa(t):
        return regras.SOBE[t] > 2

    class ArtePombo(Arte):
        segura = True

        def nova(self, modo, par, s):
            return regras.pombo_novo(modo, s)

        def passo(self, m):
            regras.pombo_passo(m.J, m.ent, self.fixo)

        def inicio(self, m):
            t = __("Os pombos querem este pão.|Eles só andam quando|você borrifa") if m.modo == "calma" else __("Os pombos querem este pão.|Segure na tela, ou espaço,|e molhe antes que levem")
            m.T.dica = Estado(t=t, v=99)
            m.diz(t + ".")
            if m.modo == "calma":
                m.diz(self.frase(regras.pombo_ouve(m.J)))

        def ajuda(self, m):
            t = __("Setas movem, espaço borrifa, P ou Esc pausa.")
            return t + " " + __("De 1 a 7 vai para a coluna. O ouve as colunas.") if m.modo == "calma" else t

        def volta(self, m):
            return self.frase(regras.pombo_ouve(m.J)) if m.modo == "calma" else __("De volta ao jogo.")

        def botoes(self, m):
            if m.modo != "calma":
                return [botao("esq", 16, 130, icone="i-esq"), botao("acao", 160, 292, __("Borrifar"), pri=True), botao("dir", 466, 130, icone="i-dir")]
            return [botao("esq", 16, 104, icone="i-esq"), botao("acao", 130, 192, __("Borrifar"), pri=True, p=31), botao("dir", 332, 104, icone="i-dir"),
                botao("ouve", 446, 150, __("Ouvir as|colunas"), icone="i-som", p=27 if renpy.variant("touch") else 25)]

        def motivo(self, J):
            return dict(cafe=_("O café esfriou."), pao=_("Levaram tudo."), agua=_("Acabou a água."), xo=_("Mesa salva!"))[J.motivo]

        def numeros(self, J):
            return [(_("Pombos molhados"), J.molhou), (_("Maior sequência"), J.maior), (_("Fez devolver"), J.devolvidos), (_("Mesas limpas"), J.limpas)]

        def conselho(self, J):
            if J.perdas > J.devolvidos + 3:
                return _("Viu um subindo com pão no bico? Molhe esse primeiro. Ele devolve.")
            if J.molhou < .4 * max(1, J.tiros):
                return _("Menos água, mais mira. Do terceiro acerto seguido em diante, cada um vale mais.")
            return _("Contra o Síndico, espere embaixo do vão e borrife assim que o guarda-chuva fechar.")

        # ------------------------------------------------ jogar de ouvido, no Sem pressa
        def frase(self, o):
            """O que a voz diz quando o mundo para."""
            l = []
            if o["sindico"]:
                l.append(__("Síndico de guarda-chuva aberto.") if o["abre"] else __("Síndico molhável."))
            p = o["perto"]
            if p:
                l.append((__("Síndico, coluna %s.") if p["oque"] == "chefe" else __("Pombo, coluna %s.")) % p["col"])
            else:
                l.append(__("Nenhum pombo livre. Borrife para eles andarem."))
            l.append(__("Você, coluna %s.") % o["voce"])
            if o["mira"]:
                l.append(__("Na mira."))
            if o["k"] == "revoada":
                l.append(__("Revoada, nada a perder."))
            elif o["k"] == "coisas":
                l.append(__("Nada sumiu da mesa.") if o["tem"] == o["de"] else __("%s de %s coisas na mesa.") % (o["tem"], o["de"]))
            else:
                l.append(__("Pão inteiro.") if o["tem"] == o["de"] else __("Pão com %s de %s pedaços.") % (o["tem"], o["de"]))
            if o["leva"]:
                l.append(__("Tem um levando, coluna %s.") % o["leva"])
            l.append(self.jatos(o["jat"]))
            return " ".join(l)

        def jatos(self, n):
            return __("Resta 1 jato.") if n == 1 else __("Restam %s jatos.") % n

        def escrito(self, m):
            return m.escrito.replace(self.jatos(m.J.jat), "").strip(), "%s %s" % (self.jatos(m.J.jat), __("%s pontos.") % m.J.pts)

        def colunas(self, o):
            """Primeiro o seu lugar, batida dupla. Depois as colunas com pombo, da esquerda para a direita. A mais perto por último, comprida."""
            s = "audio/joguinhos/pombo-%s-%d.wav"
            l = [s % ("voce", o["voce"]), "<silence .3>"]
            for a in o["alvos"]:
                l += [s % ("coluna", a), "<silence .06>"]
            if o["perto"]:
                l += ["<silence .12>", s % ("perto", o["perto"]["col"])]
            # Quem pede para ouvir, ouve mesmo com o som do jogo desligado.
            renpy.music.play(l, channel="jogos_colunas")

        def ouve(self, m):
            cala()
            o = regras.pombo_ouve(m.J)
            m.diz(self.frase(o))
            m.fala_tudo()
            self.colunas(o)

        def coluna(self, m, c):
            """Já põe o borrifador na coluna, no ponto que acerta se houver. O jato seguinte sai dali."""
            J, T = m.J, m.T
            parado = regras.pombo_parado(J)
            a = [p for p in regras.pombo_ouve(J)["pontos"] if p["col"] == c] if parado else []
            m.dirs.clear()
            m.ent.x, m.ent.dir = None, 0
            J.x = float(a[0]["x"] if a else regras.coluna_x(c))
            m.diz(__("Coluna %s.") % c)
            if parado and T.pvn == J.tiros:
                T.pvx, T.pv, T.mira = J.x, regras.pombo_preve(J, J.x), bool(a)
                if a:
                    toca("pombo-mira-%d" % c)
                m.diz(__("Na mira.") if a else __("Ninguém na mira."))
            m.fala_tudo()

        def aperta(self, m, quem, k, x, y, toque):
            if k == "ouve":
                self.ouve(m)
                return True
            return False

        def tecla(self, m, k, baixou, repete):
            if m.modo != "calma":
                return False
            c = k - pygame.K_0 if pygame.K_1 <= k <= pygame.K_7 else k - pygame.K_KP1 + 1 if pygame.K_KP1 <= k <= pygame.K_KP7 else 0
            if c:
                if baixou and not repete:
                    self.coluna(m, c)
                return True
            if k == pygame.K_o:
                if baixou and not repete:
                    self.ouve(m)
                return True
            return False

        def eventos(self, m):
            J, T = m.J, m.T
            calma = m.modo == "calma"
            fila, J.ev = J.ev, []

            def diz(t):
                # No Sem pressa, tudo o que aconteceu no jato vira uma frase só, quando o mundo para.
                if calma and J.fase != "fim":
                    T.recado += (" " if T.recado else "") + t
                else:
                    m.diz(t)

            for e in fila:
                k, e = e[0], e[1:]
                if k == "comeca":
                    if T.dica and calma:
                        T.dica.v = 3
                    else:
                        T.dica = None
                elif k == "jato":
                    toca("pombo-jato")
                elif k == "onda":
                    n = MESA[e[1]]
                    T.placa = Estado(a=__(n[0]), b=__(n[1]), v=1.6)
                    if e[1] == "sindico":
                        T.sind0 = 1.7
                        toca("pombo-sindico-chega")
                        diz(__("O Síndico chegou. Molhe quando o guarda-chuva fechar."))
                    else:
                        toca("pombo-mesa")
                        diz(__("Mesa %s.") % e[0] + " %s. %s." % (__(n[0]), __(n[1])))
                elif k == "molhou":
                    x, y, g, ar, l, combo = e
                    fala = not J.molhou % 4 or ar and not J.molhou % 2
                    if fala:
                        for z in T.foge:
                            z.diz = None
                    T.foge.append(Estado(x=x, y=y, l=l, d=-1 if x < 306 else 1, v=1.7, chefe=0, seco=0,
                        diz=__(OFENSA[(J.molhou * 5 + J.onda) % len(OFENSA)]) if fala else None))
                    T.espalha(x, y, 9, ("#8fd3f0", "#4aaede"), redondo=True, f=260)
                    T.sobe((__("No ar! +%d") if ar else "+%d") % g, x, y - 36, 32 if ar else 26, OURO if ar else "#fff", CAFE)
                    toca("pombo-molhou-%d" % random.randrange(4))
                    if calma:
                        diz(__("Molhou um."))
                elif k == "aviso":
                    toca("pombo-aviso")
                    m.dica("desce", _("Asa aberta e “!”: esse vai|descer. A linha mostra onde"), 2.6)
                elif k == "pegou":
                    x, t = e
                    toca("pombo-pegou")
                    if t == "pao":
                        T.espalha(x, regras.P["YPAO"], 6, ("#e59a3c", "#ffe39a"))
                    T.sobe(__("Nhac!") if t == "pao" else __("Pesada!") if pesa(t) else __("Leves!") if t == "oculos" else __("Leve!"),
                        x, regras.P["YPAO"] + (-44 if t == "pao" else 12), 32, "#fff", TOMATE)
                    diz(__("Um pombo pegou %s.") % __(COISA[t]))
                    if t != "pao":
                        diz(__("Pesa, ele sobe devagar.") if pesa(t) else __("É leve, ele sobe rápido."))
                    diz(__("Molhe antes que ele suba."))
                    if t == "pao":
                        m.dica("devolve", _("Molhe quem está levando:|ele solta na hora"), 2.8)
                elif k == "levou":
                    toca("pombo-levou")
                    diz(__("Levaram %s. Restam %s.") % (__(COISA[e[2]]), e[1]))
                elif k == "devolveu":
                    x, y, t, x1 = e
                    if T.mov:
                        T.cai.append(Estado(t=t, x=x, y=y, x1=x1, v=.45))
                    T.sobe(__("Devolveu!"), x, y + 44, 30, "#fff", VERDE)
                    toca("comum-sino2")
                    diz(__("E devolveu %s.") % __(COISA[t]))
                elif k == "levaram":
                    for x, y, l in e[0]:
                        T.foge.append(Estado(x=x, y=y, l=l, seco=1, d=-1 if x < 306 else 1, v=1.4, chefe=0, diz=None))
                    if e[1]:
                        T.foge.append(Estado(x=e[1][0], y=e[1][1], l=0, seco=1, chefe=1, d=1, v=2, diz=__("Mesa interditada.")))
                    T.placa = Estado(a=__("Levaram tudo!"), b=__("Vem outra mesa aí"), v=.95)
                    diz(__("Levaram tudo da mesa."))
                elif k == "pousou":
                    T.sobe(__("Pousaram na mesa!"), 306, 640, 34, OURO, CAFE)
                elif k == "entupiu":
                    toca("pombo-entupiu")
                    T.sobe(__("Entupiu!"), e[0], 720, 34, OURO, CAFE)
                    diz(__("Entupiu. Espere um instante."))
                    m.dica("caroco", _("Caroço de azeitona entope.|Saia de baixo quando cair"))
                elif k == "guarda":
                    toca("pombo-guarda")
                    T.sobe(__("Ploc"), e[0], e[1] + 130, 26, "#fff", CAFE)
                    m.dica("gc", _("Espere o guarda-chuva fechar"))
                elif k == "chefe":
                    x, y, g, hp = e
                    T.susto = .3
                    T.espalha(x, y, 10, ("#8fd3f0", "#4aaede"), redondo=True)
                    T.sobe("+%d" % g, x + 70, y - 30, 28, "#fff", CAFE)
                    toca("pombo-sindico")
                    if hp % 2:
                        T.diz(SINDICO[(hp >> 1) % 4], 1.5)
                elif k == "chefeFoi":
                    x, y, g = e
                    T.fala = None
                    for z in T.foge:
                        z.diz = None
                    T.foge.append(Estado(x=x, y=y, l=0, seco=1, chefe=1, d=1, v=2.8, diz=__("Isso vai constar em ata.")))
                    T.sobe("+%d" % g, x, y + 80, 44, OURO, CAFE)
                    toca("comum-sino3")
                    diz(__("O Síndico foi embora."))
                elif k == "limpou":
                    T.placa = Estado(a=__("Foram embora") if e[2] else __("Xô!"), b=__("Mesa %s: +%s") % (e[0], e[1]), v=.95)
                    toca("comum-sino2")
                    diz(__("Mesa %s limpa. Mais %s.") % (e[0], e[1]))
                    if e[0] > 1:
                        m.dica("erra", _("Acertar em seguida vale mais.|Errar zera a conta"))
                elif k == "fim":
                    toca("comum-sino3")
                    T.dica, T.recado = None, ""
                    T.placa = Estado(a=__(self.motivo(J)).rstrip("."), b=__("1 mesa limpa") if J.limpas == 1 else __("%s mesas limpas") % J.limpas, v=9)

        def anima(self, m, dt):
            J, T = m.J, m.T
            if T.sind0 > 0:
                T.sind0 -= dt
                if T.sind0 <= 0 and J.chefe:
                    T.diz(_("Quem autorizou|esta mesa?"), 2.4)
            for p in T.cai:
                p.v -= dt
            T.cai = python_list(p for p in T.cai if p.v > 0)
            for p in T.foge:
                p.v -= dt
                p.x += p.d * (120 if p.chefe else 150) * dt
                p.y -= (40 if p.chefe else 150) * dt
            T.foge = python_list(p for p in T.foge if p.v > 0 and p.y > 60)
            if m.modo != "calma" or not regras.pombo_parado(J) or J.fase == "fim":
                T.pv = None
                return
            novo = T.pvn != J.tiros
            if T.pv is not None and not novo and abs(T.pvx - J.x) <= 3:
                return
            antes, T.pvx, T.pvn = T.mira, J.x, J.tiros
            T.pv = regras.pombo_preve(J, J.x)
            T.mira = bool(T.pv and T.pv[0] in regras.ACERTOS)
            if J.fase != "jogo":
                return
            if novo:
                m.diz(((T.recado + " ") if T.recado else "") + self.frase(regras.pombo_ouve(J)))
                T.recado = ""
            elif T.mira != antes:
                if T.mira:
                    toca("pombo-mira-%d" % regras.coluna_de(J.x))
                m.diz((__("Na mira, coluna %s.") if T.mira else __("Fora da mira, coluna %s.")) % regras.coluna_de(J.x))

        # ------------------------------------------------ desenho
        def pontilhado(self, g, n, x0, y0, x1, y1):
            """Linha de pontos de 18 em 18: réguas de oito e pontos soltos."""
            d = math.hypot(x1 - x0, y1 - y0)
            r = math.atan2(y1 - y0, x1 - x0) - math.pi / 2
            q, i = int(d // 18) + 1 if d > 0 else 0, 0
            while i < q:
                t = 8 if q - i >= 8 else 1
                s = (i + (t - 1) / 2.0) * 18 / max(d, 1)
                g.img("pombo/%s-%d" % (n, t), x0 + (x1 - x0) * s, y0 + (y1 - y0) * s, r=r)
                i += t

        def mesa(self, g, J):
            Y, paes = regras.P["YPAO"], {}
            for p in J.pecas:
                if p.t == "pao":
                    paes.setdefault(p.i, [p.x + 1.5 * regras.P["BOC"], ""])[1] += "1" if p.e == 1 else "0"
                elif p.e == 1:
                    g.img("pombo/prato", p.x, Y + 16)
                    g.img("pombo/peca-" + p.t, p.x, Y)
                    t, e = __(PESO[p.t]), pesa(p.t)
                    w = largura(t, g.corpo(24)) + 20
                    g.caixa(p.x - w / 2.0, 722, w, 34 if g.maior else 32, 8, CAFE if e else "#fff", CAFE, 4)
                    g.txt(t, p.x, 748 if g.maior else 746, 24, CREME if e else CAFE)
                else:
                    g.img("pombo/prato-vazio", p.x, Y + 16)
            for x, k in paes.values():
                g.img("pombo/pao-" + k, x, Y)

        def pombo(self, g, T, J, q):
            t, passo = T.t, int(T.t * 2.6) % 2 if T.mov else 0
            bate = int(round(abs(math.sin(t * 14)) * 5)) if T.mov else 3
            n = {"fila": "fila-%d" % passo, "aviso": "aviso-%d" % passo, "desce": "desce-%d" % bate}.get(q.est, "voa-%d" % bate)
            r = q.lado * .18 * math.cos(q.p * 3) if q.est == "desce" else 0
            g.img("pombo/p%d-%s" % (q.l, n), q.x, q.y, r=r)
            if q.l != 1:
                ox = lim((J.x - q.x) / 120.0, -2, 2)
                c, s = math.cos(r), math.sin(r)
                for d in (-7 + ox, 7 + ox):
                    g.img("pombo/pupila", q.x + d * c + 18.5 * s, q.y + d * s - 18.5 * c)
            if q.leva is not None:
                g.img("pombo/peca-" + J.pecas[q.leva].t, q.x, q.y + 10)
            if q.est == "aviso":
                g.img("pombo/exclama", q.x + 30, q.y - 40)

        def sindico(self, g, x, y, abre):
            g.img("pombo/sindico-%d" % abre, x, y)
            for d in (-7, 7):
                g.img("pombo/pupila", x + d * 1.62, y - 18.5 * 1.62, e=1.62)

        def desenha(self, g, m):
            J, T, P = m.J, m.T, regras.P
            calma, fim, mov = m.modo == "calma", J.fase == "fim", T.mov
            livre = J.esp <= 0
            g.img("pombo/padaria", 0, 0, canto=True)
            self.mesa(g, J)
            parado = calma and regras.pombo_parado(J)
            if parado and J.fase == "jogo" or J.fase == "pronto":
                self.pontilhado(g, "mira", J.x, P["YG"] - 20, J.x, T.pv[2] + 40 if T.pv and len(T.pv) > 2 else 170)
            if livre:
                # Quem vai descer mostra o que quer: linha até a peça e um círculo em volta dela.
                for q in J.pombos:
                    if q.est in ("aviso", "desce") and q.alvo is not None:
                        w = J.pecas[q.alvo]
                        r = 20 if w.t == "pao" else 36
                        self.pontilhado(g, "pontos", q.x, q.y + 40, w.x, P["YPAO"] - r)
                        g.img("pombo/quer-%d" % r, w.x, P["YPAO"])
                if J.k == "revoada":
                    # Bando que ainda não entrou: a seta diz de que lado vem e em que altura.
                    for b in range(3):
                        q = next((z for z in J.pombos if z.b == b), None)
                        if q:
                            l = sinal(q.vx)
                            f = -30 - q.x if l > 0 else q.x - 642
                            if 0 < f <= 1.4 * abs(q.vx):
                                g.img("pombo/de-lado", 34 if l > 0 else W - 34, q.y, e=l, ey=1)
                for q in J.pombos:
                    self.pombo(g, T, J, q)
                if J.chefe:
                    h = J.chefe
                    self.sindico(g, h.x + (math.sin(T.t * 50) * 5 if T.susto > 0 and mov else 0), h.y, h.abre)
                    g.caixa(h.x - 52, h.y - 90, 104, 16, 8, "#fff", CAFE, 4)
                    g.ret(h.x - 48, h.y - 86, max(10, 96.0 * h.hp / h.max), 8, 4, TOMATE)
            for p in T.cai:
                k = 1 - p.v / .45
                g.img("pombo/peca-" + p.t, p.x + (p.x1 - p.x) * k, p.y + (P["YPAO"] - p.y) * k - math.sin(math.pi * k) * 40)
            for q in T.foge:
                r = q.d * .12 if mov else 0
                if q.chefe:
                    self.sindico(g, q.x, q.y, 0)
                else:
                    i = int(round(abs(math.sin(T.t * 16)) * 5)) if mov else 3
                    g.img("pombo/p%d-%s-%d" % (q.l, "vai" if q.seco else "molhado", i), q.x, q.y, r=r)
            for w in J.jatos:
                g.img("pombo/jato", w.x, w.y)
            for c in J.caro:
                g.img("pombo/caroco", c.x, c.y, r=T.t * 6 if mov else 0)
            if parado and T.mira and T.pv and J.fase == "jogo":
                g.img("pombo/na-mira-%d" % (46 if T.pv[0] == "molhou" else 80), T.pv[1], T.pv[2] - 4)
            g.img("pombo/borrifador-%d-%d" % (5 if T.nivel >= 5 else 3 if T.nivel >= 3 else 1, 1 if J.cad > .2 else 0), J.x, P["YG"])
            if J.entup > 0:
                g.img("pombo/caroco-no-bico", J.x, P["YG"])
            soltos(g, T)
            faixa = J.fase == "jogo" and not J.chefe and livre
            for q in T.foge:
                if q.diz and q.y > (270 if J.chefe and not q.chefe else 150):
                    # Perto da faixa da mesa, a fala vai embaixo de quem reclama.
                    baixo = faixa and q.y < 270
                    g.balao(q.diz, q.x, q.y + (44 if baixo else -70 if q.chefe else -44), CAFE, "cafe", baixo=baixo)
            if T.fala and J.chefe:
                g.balao(T.fala.t, J.chefe.x, J.chefe.y + (124 if J.chefe.abre else 84), CAFE, "cafe", baixo=True)
            if faixa:
                g.faixa(__("Mesa %s: %s") % (J.onda, __(MESA[J.k][2])), 104, CREME, CAFE, CAFE)
            if J.fase == "pronto":
                g.img("pombo/seta", 306, 631)
            if T.placa and not m.parado:
                y = 506
                g.caixa(46, y - 64, 520, 118, 20, VERDE, CAFE, 6)
                g.txt(T.placa.a, W / 2, y - 6, 40, CREME, maximo=490)
                g.txt(T.placa.b, W / 2, y + 30, 26, CREME, maximo=490)
            if T.dica and not fim:
                g.aviso(T.dica.t, "#1f4a38", CREME, 604 if J.fase == "pronto" else 656)
            elif J.combo >= 3 and not T.placa and not fim:
                g.faixa(__("%s sem errar") % J.combo, 590, "#fff", CAFE, CAFE)
            g.ret(0, 0, W, 104, 0, "#1f4a38")
            g.ret(0, 848, W, 160, 0, "#1f4a38")
            if not m.parado:
                self.placar(g, J, T, calma)

        def placar(self, g, J, T, calma):
            placar(g, J, T, CREME, "#cfe3d3", OURO)
            f = 1 - J.jat / float(regras.P["JATOS"]) if calma else 1 - J.rel / float(regras.P["TEMPO"])
            # A xícara esfria: menos fumaça, menos barra.
            g.img("pombo/xicara-%d" % (3 if calma or f < .35 else 2 if f < .7 else 1), 216, 0, canto=True)
            g.ret(276, 38, 224, 16, 8, "#ffffff33")
            g.ret(276, 38, max(18, 224 * (1 - f)), 16, 8, "#6cc3e8" if calma else OURO)
            t = (__("1 jato") if J.jat == 1 else __("%s jatos") % J.jat) if calma else __("esfria em %s s") % int(math.ceil(J.rel))
            g.txt(t, 378, 92, 26, OURO if not calma and J.rel <= 10 else "#cfe3d3", maximo=260)

    ARTE["pombo"] = ArtePombo()
