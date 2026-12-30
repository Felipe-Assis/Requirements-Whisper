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

# O que cada pessoa diz na rodada. A barra quebra a linha do balão.
define jogos.DIZ = dict(
    npc_roommate={"ini": _("Vai batendo|que eu vou contando."), 10: _("Dez! Onde eu parei?"), 20: _("Vinte. E nem|terminei a história."),
        30: _("Trinta! Pô, perdi|o fio da conversa."), 50: _("Cinquenta.|Me belisca."), "voce": _("Tranquilo. Onde|eu tava mesmo?"),
        "par": _("Pô, eu tava falando!"), "forte": _("Opa! Que foi isso?")},
    developer_management={"ini": _("Começamos no horário."), 10: _("Dez. Dentro do prazo."), 20: _("Vinte. Acima da meta."),
        30: _("Trinta! Vou remarcar|o almoço."), 50: _("Cinquenta.|Isso não estava previsto."), "voce": _("Sem problema.|Retomamos agora."),
        "par": _("Essa fugiu do escopo."), "forte": _("Adiantou a entrega!")},
    developer_ai={"ini": _("Bora testar uma coisa?"), 10: _("Dez! O efeito|era de propósito."), 20: _("Vinte! Nem eu|acreditava."),
        30: _("Trinta! Bora|pra quarenta!"), 50: _("Cinquenta! Quem|vai acreditar?"), "voce": _("Foi mal!|Inventei demais."),
        "par": _("Quase! Eu tinha|uma teoria."), "forte": _("E aí, hein! Gostei!")},
    st_estudante={"ini": _("Manda que eu corro!"), 10: _("Dez! Gente!"), 20: _("Vinte! Tá, agora|ficou sério."), 30: _("Égua! Trinta!"),
        50: _("Cinquenta!|Conta de novo."), "voce": _("Essa fez curva, né?|Desculpa."), "par": _("Quase! Tem areia|até no meu bolso."),
        "forte": _("Ei! Avisa antes!")},
    st_ceo={"ini": _("Vou bater fraquinho.|Prometo."), 10: _("Dez! Pessoal,|olha isso!"), 20: _("Vinte! Meu,|a gente é bom."),
        30: _("Trinta! Isso dá|uma apresentação."), 50: _("Cinquenta!|Fiquei sem fala."), "voce": _("Foi forte, né?|Desculpa!"),
        "par": _("Meu, fui pro|lado errado."), "forte": _("Boa! Agora eu posso?")},
    co_qualidade={"ini": _("Pode mandar.|Estou conferindo."), 10: _("Dez. Conferi."), 20: _("Vinte. Nenhuma falha."),
        30: _("Trinta. Vamos repetir|para ter certeza."), 50: _("Cinquenta.|Está registrado."), "voce": _("Uma queda.|De novo."),
        "par": _("Essa não estava|no roteiro."), "forte": _("Carga alta. Passou.")},
    co_dev={"ini": _("Se eu acelerar, fala."), 10: _("Dez. Tô de boa."), 20: _("Vinte. Acelerei?|Nem vi."), 30: _("Trinta! Dá até|pena de parar."),
        50: _("Cinquenta! O Jorge|não vai acreditar."), "voce": _("Foi rápida, né?|Culpa minha."), "par": _("Pô, essa eu|nem vi passar."),
        "forte": _("Aí sim!")},
    favor_lia={"ini": _("Posso sacar?"), 10: _("Dez. Quem está|contando além de mim?"), 20: _("Vinte. Meu livro|pode esperar."),
        30: _("Trinta! Ninguém me|avisou que era sério."), 50: _("Cinquenta!|Agora eu conto|pra todo mundo."), "voce": _("Essa eu mandei torto?|Me diz."),
        "par": _("Essa era minha?|Era. Era minha."), "forte": _("Você avisou alguém|antes dessa?")},
    favor_guto={"ini": _("Hoje a gente faz cem.|Pode anotar."), 10: _("Dez! Faltam|só noventa."), 20: _("Vinte! Eu falei|que dava."),
        30: _("Trinta! Isso|merece uma sopa."), 50: _("Cinquenta! Eu nem|contava com isso."), "voce": _("Fez curva, né?|Não era pra fazer."),
        "par": _("Essa eu prometi|e não entreguei."), "forte": _("Eita! Me diz antes!")},
    copa_danilo={"ini": _("Valendo desde|a primeira."), 10: _("Dez. Aquecemos."), 20: _("Vinte. Agora|sim, jogo."), 30: _("Trinta! Isso já|passa de amistoso."),
        50: _("Cinquenta! Vai|pra súmula."), "voce": _("Foi aberta demais.|Culpa minha."), "par": _("Essa eu devia|ter buscado."), "forte": _("Boa! Pode vir|mais uma.")},
    joice={"ini": _("Eu corro bem.|Só não sei pra onde."), 10: _("Dez! Não para|que eu desmancho."), 20: _("Vinte! Eu tô|até bonita nisso."),
        30: _("Trinta! Alguém|tira uma foto!"), 50: _("Cinquenta? Com|a minha raquete?"), "voce": _("Era pra ser reta.|Eu juro."),
        "par": _("Corri pra bola|errada de novo!"), "forte": _("Ai! Gostei. Faz|outra vez.")})
define jogos.VEM = dict(
    cao=(_("Au! Au!"), _("De focinho! +25"), _("O caramelo tocou na bola. Mais 25."), _("Se a bola tocar no caramelo,|são mais 25 pontos"), _("Caramelo passando.")),
    mate=(_("Olha o mate!"), _("No galão! +25"), _("Bateu no galão de mate. Mais 25."), _("Se bater no galão do mate,|são mais 25 pontos"), _("Vendedor de mate passando.")),
    boia=(_("Dá licença!"), _("Na boia! +25"), _("Quicou na boia. Mais 25."), _("Se quicar na boia,|são mais 25 pontos"), _("Menino com boia passando.")))
# O nome de cada momento e a frase que fica riscada na areia quando ele chega.
define jogos.MOMENTO = dict(
    manha=(_("Manhã calma"), _("Só bater e conversar")), vento=(_("Vento"), ""), mare=(_("Maré alta"), _("Menos areia, mais rápido")),
    cheia=(_("Praia cheia"), _("Quem passa rebate: +25")), sol=(_("Pôr do sol"), _("Bola alta, tudo em dobro")))

init python in jogos:
    TRACO = "#1f2a44"

    def membro(g, n, x, y, bx, by, vx, vy, lado, e=1.0):
        """Braço preso no ombro (x, y), esticado até (vx, vy). bx, by: para onde a imagem aponta sem giro."""
        vx *= lado
        r = math.atan2(vy, vx) - math.atan2(by, bx)
        k = math.hypot(vx, vy) / math.hypot(bx, by)
        g.img(n, x, y, e=k * lado, ey=k, r=r * lado)

    def pessoa(g, cid, x, y, e, mx=44, my=-72, passo=0.0, giro=0.0, cara="ok", ox=0.0):
        """Corpo inteiro de frente, com os pés em (x, y). mx, my: onde está a mão da raquete."""
        l = -1 if mx < 0 else 1
        f = "frescobol/"
        g.img(f + "sombra-gente", x, y + 2 * e, e=e)
        for s in (-1, 1):
            sobe = max(0, -s * passo) * 10
            g.img(f + "perna-" + cid, x + 13 * s * e, y - (49 + sobe) / 2.0 * e, e=-s * e, ey=e * (39 - sobe) / 39.0)
        g.img(f + "corpo-" + cid, x, y - 74 * e, e=e)
        g.img(f + "solto-" + cid, x - 35 * l * e, y - 82 * e, e=e * l, ey=e)
        g.img(f + "cabeca-%s-%s" % (cid, cara), x, y - 136 * e, e=e)
        if cara != "riso":
            for s in (-10, 10):
                g.img(f + "olho", x + (s + ox) * e, y - 135 * e, e=e)
        g.img(f + "raquete", x + (mx + l * 6) * e, y + (my - 10) * e, e=e, r=l * .5 + giro)
        membro(g, f + "braco-" + cid, x + 24 * l * e, y - 100 * e, 15, 58, (mx - 24 * l) * e, (my + 120) * e, l)

    def altura_bola(b):
        return math.sin(math.pi * (b.q0 + (1 - b.q0) * min(1, b.p))) * (150 if b.alto else 92)

    def praia(g, f, t, dy, mov):
        """Duas imagens misturadas dão a cor exata da hora."""
        k = "frescobol/"
        a, b = (0, f / .55) if f < .55 else (1, (f - .55) / .45)
        # O céu foi guardado na metade do tamanho: é só um degradê.
        g.img(k + "ceu-%d" % a, 0, 104, e=2, canto=True)
        g.img(k + "ceu-%d" % (a + 1), 0, 104, e=2, a=min(1, b), canto=True)
        y = 104 + 102 * (.22 + f * .95)
        g.img(k + "sol-0", 430, y)
        g.img(k + "sol-1", 430, y, a=f)
        c, d, q = ("a", "b", f / .45) if f <= .45 else ("c", "d", (f - .45) / .55)
        g.img(k + "cidade-" + c, 0, 104, canto=True)
        g.img(k + "cidade-" + d, 0, 104, a=min(1, q), canto=True)
        g.img(k + "chao-0", 0, 204, canto=True)
        g.img(k + "chao-1", 0, 204, a=lim((f - .35) / .65, 0, 1), canto=True)
        m = 790 + dy + (math.sin(t * .9) * 7 if mov else 0)
        g.img(k + "mar-0", 0, m, canto=True)
        g.img(k + "mar-1", 0, m, a=f, canto=True)

    class ArteFrescobol(Arte):
        def nova(self, modo, par, s):
            return regras.frescobol_novo(modo, PARCEIRO[par][0], s)

        def passo(self, m):
            regras.frescobol_passo(m.J, m.ent, self.fixo)

        def inicio(self, m):
            t = __("Toque ou aperte espaço|para a dupla sacar")
            m.T.dica = Estado(t=t, v=99)
            m.diz(t)

        def tela_age(self, m, toque):
            # Na areia, o dedo só move. Quem bate é o botão.
            return m.J.fase == "pronto" or not toque

        def ajuda(self, m):
            return __("Setas movem, espaço rebate, P ou Esc pausa.") if m.modo == "calma" else __("Setas movem, espaço bate forte, P ou Esc pausa.")

        def botoes(self, m):
            J = m.J
            calma = J.modo == "calma"
            if J.fase == "pronto":
                t, on = __("Começar"), False
            elif calma:
                t, on = __("Rebater"), bool(J.bola and J.bola.para == "voce" and J.bola.p >= 1)
            else:
                t, on = __("Vai forte!") if J.arma else __("Forte"), bool(J.arma)
            return [botao("esq", 16, 130, icone="i-esq"), botao("acao", 160, 292, t, pri=True, aceso=on), botao("dir", 466, 130, icone="i-dir")]

        def motivo(self, J):
            return _("O sol se pôs. Aplausos na areia.")

        def numeros(self, J):
            return [(_("Maior sequência"), __("%s trocas") % J.maior), (_("Na medida"), __("%s de %s") % (J.medida, J.trocas)),
                (_("Bola no chão"), J.quedas), (_("Caramelo, mate e boia"), J.toques)]

        def conselho(self, J):
            if J.quedas >= 4:
                return _("Olhe para onde a bola vai, não para a raquete. Chegue antes e espere.")
            if J.fortes < 3 and J.modo != "calma":
                return _("Já está firme? Use o Forte quando a dupla estiver no meio da areia.")
            if J.medida < .6 * max(1, J.trocas):
                return _("Pare com a bolinha branca da raquete embaixo da bola. Cinco seguidas na medida valem mais 10 por troca.")
            return _("Mire no caramelo. Ele adora, e são 25 pontos.")

        def eventos(self, m):
            J, T, diz = m.J, m.T, m.diz
            D, n, dy = DIZ[m.par], nome(m.par), J.yv - regras.F["YV"]
            fila, J.ev = J.ev, []
            for e in fila:
                k, e = e[0], e[1:]
                if k == "comeca":
                    T.dica = None
                    T.diz(D["ini"], 2.4)
                    toca("frescobol-comeca")
                elif k == "par":
                    toca("frescobol-par-forte" if e[2] else "frescobol-par")
                    T.bp, T.caida, T.rastro = .25, None, python_list()
                    if e[1]:
                        T.sobe(__("Efeito!"), e[0], 250, 28, "#e6d5ff")
                    if not J.trocas and m.modo == "tempo":
                        m.dica("vai", _("Ponha a raquete no caminho da bola"), 2.6)
                    if m.modo == "calma" and J.bola:
                        d = J.bola.alvo - J.x
                        diz((__("%s devolveu. A bola cai perto de você.") if abs(d) < 30 else __("%s devolveu. A bola cai à direita.") if d > 0
                            else __("%s devolveu. A bola cai à esquerda.")) % n)
                elif k == "bate":
                    g, seq, medida, forte, x = e
                    toca("frescobol-bate-forte" if forte else "frescobol-bate")
                    T.bv, T.rastro = .25, python_list()
                    if medida:
                        T.sobe(__("Na medida ×%s") % min(medida, 5) if medida > 1 else __("Na medida!"), x, 662 + dy, 30, "#ffc94d")
                        toca("frescobol-medida-%d" % min(medida, 8))
                    T.sobe("+%d" % g, x + (-76 if x > 480 else 76), 718 + dy, 27)
                    if forte:
                        T.sobe(__("Forte!"), x, 626 + dy, 34, "#fff")
                        if J.fortes == 1 or not J.fortes % 6:
                            T.diz(D["forte"], 1.5)
                    if seq in (10, 20, 30, 50):
                        T.diz(D[seq])
                        T.alegre = 2
                        toca("comum-sino3")
                        diz(__("%s trocas seguidas.") % seq)
                        T.espalha(306, 420, 20, ("#ffc94d", "#ff6b57", "#fff6e0", "#2aa39a"), l=260, f=420, s=340)
                    if J.trocas == 3:
                        m.dica("meio", _("No meio da raquete vale mais"))
                    if J.trocas == 8 and m.modo == "tempo":
                        m.dica("forte", _("Forte dá mais 10 pontos,|e a volta vem mais rápida"))
                elif k == "caiu":
                    quem, x, seq = e
                    toca("frescobol-caiu")
                    T.triste, T.quem = 1.4, quem
                    T.caida = Estado(x=x, y=788 + dy if quem == "voce" else 330, t=0.0)
                    T.espalha(x, 790 + dy if quem == "voce" else 335, 12, ("#e8bd84", "#d9a45f"))
                    T.diz(D[quem], 2)
                    diz(__("A bola caiu. Foram %s seguidas.") % seq)
                    if quem == "par":
                        diz(__("Ficou longe para %s.") % n)
                        m.dica("ponta", _("Na ponta da raquete a bola abre.|No meio, ela vai reta"))
                elif k in ("momento", "virou"):
                    if k == "virou" or e[0] == "vento":
                        a = __("O vento virou") if k == "virou" else __(MOMENTO["vento"][0])
                        b = __("A bola vai para a direita") if e[-1] > 0 else __("A bola vai para a esquerda")
                        toca("frescobol-vento")
                    else:
                        a, b = [__(t) for t in MOMENTO[e[0]]]
                        toca("frescobol-mare" if e[0] == "mare" else "comum-sino2")
                    T.anun = Estado(a=a, b=b, v=2.4)
                    diz("%s. %s." % (a, b))
                elif k == "vem":
                    toca("frescobol-cao" if e[0] == "cao" else "frescobol-vem")
                    diz(__(VEM[e[0]][4]))
                    m.dica(e[0], VEM[e[0]][3], 2.4)
                elif k == "toque":
                    T.pulo, T.rastro = .45, python_list()
                    T.sobe(__(VEM[e[0]][1]), e[1], 400, 34, "#ffc94d")
                    toca("comum-sino2")
                    diz(__(VEM[e[0]][2]))
                elif k == "arma":
                    toca("frescobol-arma" if e[0] else "frescobol-desarma")
                elif k == "longe":
                    m.dica("longe", _("A raquete precisa ficar|embaixo da bola"), 2)
                    diz(__("A bola está mais à direita.") if e[0] > 0 else __("A bola está mais à esquerda."))
                    toca("frescobol-longe")
                elif k == "fim":
                    toca("comum-sino3")
                    T.dica = None
                    T.diz(_("Vinte ou mais!|Amanhã de novo?") if J.maior >= 20 else _("Amanhã tem mais."), 3)

        def anima(self, m, dt):
            J, T = m.J, m.T
            if T.caida:
                T.caida.t += dt
            if J.bola and T.mov:
                T.rastro.append((J.bola.x, J.bola.y - altura_bola(J.bola)))
                if len(T.rastro) > 9:
                    del T.rastro[0]
            # O corpo troca de lado perto das beiradas, para caber na tela.
            if J.x > 430:
                T.la = -1
            elif J.x < 180:
                T.la = 1
            T.ld = lim(T.ld + (T.la - T.ld) * min(1, dt * 9), -1, 1) if T.mov else T.la

        def desenha(self, g, m):
            J, T, F, k = m.J, m.T, regras.F, "frescobol/"
            fim, mov, b = J.fase == "fim", T.mov, J.bola
            f = lim(1 - J.rel / float(F["TEMPO"]) if J.modo == "tempo" else 1 - max(0, J.falta) / float(F["TROCAS"]), 0, 1)
            dy = J.yv - F["YV"]
            praia(g, f, T.t, dy, mov)
            # A contagem fica riscada na areia e sobe com a maré.
            n = J.maior if fim else J.seq
            avisa = T.anun if T.anun and not fim else None
            if avisa:
                g.txt(avisa.a, W / 2, 510 + dy, 54 if len(avisa.a) > 11 else 64, "#6b3d12", borda="#fff1cf", maximo=560)
                g.txt(avisa.b, W / 2, 560 + dy, 28, "#4a2a0c", maximo=580)
            else:
                p = 170 if n > 99 else 210
                g.txt(str(n), W / 2 + 3, 541 + dy, p, "#fff1cf")
                g.txt(str(n), W / 2, 536 + dy, p, "#dfaf6c")
                g.txt(__("troca seguida") if n == 1 else __("trocas seguidas"), W / 2, 582 + dy, 27, "#5f3813")
            if T.dica and not fim:
                g.aviso(T.dica.t, TRACO, "#fff6e0", 684 + dy)
            if J.vento:
                l = sinal(J.vento.f)
                for i in range(7):
                    x = ((T.t * 260 if mov else 0) * l + i * 149) % 760 - 70
                    g.img(k + "vento", x + 35 * l, 296 + i * 66, e=l, ey=1)
            self.dupla(g, m)
            s = J.passa
            if s:
                self.passa(g, T, s)
            if b and b.para == "voce" and (J.modo == "calma" or b.marca):
                g.img(k + "alvo", b.alvo, J.yv)
            if T.caida:
                c = T.caida
                g.img(k + "sombra-caida", c.x, c.y + 14)
                g.img(k + "bola", c.x, c.y - (abs(math.sin(c.t * 7)) * 30 * max(0, 1 - c.t * 1.4) if mov else 0), e=17 / 18.0, r=c.t * 3 if mov else 0)
            if b:
                h = altura_bola(b)
                e = (.84 + .3 * ((b.y - F["YP"]) / float(F["YV"] - F["YP"]))) * (1 + h / 600 if b.alto else 1)
                g.img(k + "sombra-bola", b.x, b.y + 52, e=e)
                for i, r in enumerate(T.rastro):
                    g.img(k + "rastro-" + ("f" if b.forte else "c" if b.cur else "n"), r[0], r[1], e=(7 + i * 1.1) / 16, a=(i + 1.0) / len(T.rastro) * .45)
                g.img(k + "bola", b.x, b.y - h, e=e, r=T.t * (14 if b.cur else 5) if mov else 0)
                if b.cur and b.p < .75:
                    g.img(k + "efeito", b.x, b.y - h, e=e, r=T.t * 12 if mov else 0)
            self.voce(g, m, dy)
            soltos(g, T, lambda p: T.dica and 600 + dy < p.y < 700 + dy or avisa and 450 + dy < p.y < 610 + dy)
            if T.fala and not avisa:
                g.balao(T.fala.t, J.px, 392, TRACO, "azul", baixo=True)
            if J.fase == "jogo":
                t = (__("Vento para a direita ▶") if J.vento.f > 0 else __("◀ Vento para a esquerda")) if J.vento else __("Pôr do sol: vale em dobro") if J.mom == "sol" else __(MOMENTO[J.mom][0])
                g.faixa(t, 112, "#ffc94d" if T.anun or J.mom == "sol" else "#fff", TRACO, TRACO)
            g.ret(0, 0, W, 104, 0, TRACO)
            g.ret(0, 848, W, 160, 0, TRACO)
            if not m.parado:
                self.placar(g, J, T, f)

        def dupla(self, g, m):
            J, T, b = m.J, m.T, m.J.bola
            px = J.px
            vem = b and b.para == "par"
            al = b.alvo - px if vem else b.x0 - px if b and b.p < .2 else 40
            mx = lim(al * (1 if vem and b.p > .45 else .8), -52, 52)
            ax = mx if abs(mx) >= 26 else -26 if mx < 0 else 26
            corre = math.sin(T.t * 20) if vem and abs(b.alvo - px) > 6 and J.vpar and T.mov else 0
            pessoa(g, m.par, px, 352, .98, mx=ax, my=-62, passo=corre, giro=-2.4 * T.bp * (-1 if ax < 0 else 1) if T.mov else 0,
                cara="riso" if T.alegre > 0 else "susto" if T.triste > 0 and T.quem == "par" else "ok", ox=lim((b.x - px) / 60.0, -3, 3) if b else 0)

        def passa(self, g, T, s):
            l, k = sinal(s.v), "frescobol/"
            pulo = math.sin(T.pulo / .45 * math.pi) * 46 if T.pulo > 0 and T.mov else 0
            z = lambda v: int(round((math.sin(T.t * v) if T.mov else 0) * 2)) + 2
            if s.aviso > 0:
                g.balao(__(VEM[s.k][0]), 14 if l > 0 else W - 14, s.y - 40, TRACO, "azul")
            elif s.k == "cao":
                y = s.y + 36
                g.img(k + "sombra-cao", s.x, y + 2)
                g.img(k + ("cao-pulo" if pulo else "cao-%d" % z(18)), s.x, y - 38 - pulo, e=l, ey=1)
            elif s.k == "mate":
                g.img(k + "mate-%d" % z(10), s.x, s.y + 46 - 72 - pulo * .4)
            else:
                y = s.y + 42
                g.img(k + "menino-%d" % z(9), s.x, y - 70)
                g.img(k + "boia", s.x, y - 126.7 - pulo * .36)

        def voce(self, g, m, dy):
            """Você, de costas, na beira da água."""
            J, T, k = m.J, m.T, "frescobol/"
            x, l = J.x + T.ld * 54, -1 if T.ld < 0 else 1
            t = T.bv * 4 if T.bv > 0 and T.mov else 0
            yv = regras.F["YV"] + dy
            g.img(k + "voce", x + 4, 836 + dy)
            g.img(k + "voce-solto", x + l * 55, 867 + dy, e=l, ey=1)
            g.img(k + "minha-raquete-%d" % (5 if T.nivel >= 5 else 3 if T.nivel >= 3 else 1), J.x, yv - t * 6, r=-l * (.35 + t * .2))
            membro(g, k + "voce-braco", x - l * 30, 852 + dy, 2, -41, J.x + l * 26 - (x - l * 30), yv + 76 - (852 + dy), l)
            if J.arma:
                g.img(k + "raios-%d" % (int(T.t * 9) % 4 if T.mov else 1), J.x, yv)
            if dy < -10:
                g.img(k + "agua-pe", x + 4, 892 + dy)

        def placar(self, g, J, T, f):
            placar(g, J, T, "#fff6e0", "#c5d0e6", "#ffc94d")
            a, z = 250.0, 500.0
            tempo = J.modo == "tempo"
            g.ret(a, 52, z - a, 8, 4, "#ffffff33")
            g.ret(a, 52, max(10, (z - a) * f), 8, 4, "#ffc94d")
            for v in regras.F["INI"][J.modo][1:]:
                g.ret(a + (z - a) * v / regras.F["TEMPO" if tempo else "TROCAS"] - 2, 46, 4, 20, 0, "#fff6e0")
            for u, h in ((z - 20, 22), (z - 4, 34), (z + 12, 26)):
                g.ret(u, 60 - h, 14, h, 0, "#8fa3cc")
            g.img("frescobol/solzinho", a + (z - a - 20) * f, 40)
            t = __("Última bola") if tempo and J.rel <= 0 else __("%s s de sol") % int(math.ceil(J.rel)) if tempo else __("faltam %s") % max(0, J.falta)
            g.txt(t, (a + z) / 2, 92, 26, "#ffc94d" if tempo and J.rel <= 10 else "#c5d0e6", maximo=250)

    ARTE["frescobol"] = ArteFrescobol()
