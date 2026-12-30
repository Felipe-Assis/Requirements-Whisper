# movimento_ambientes.rpy
# -------------------------------
# LUGARES QUE SE MEXEM: vento, nuvem, sombra, folhas soltas e a chegada
# -------------------------------
# Uso: renpy.show("bg nome", what=rw_ambiente(arquivo)). Sem entrada em RW_AMBIENTES_ARTE,
# com o movimento desligado ou se algo falhar, aparece a ilustração de sempre.
#
# A arte não é redesenhada nem esticada: parede, telhado, poste e letreiro são lidos
# sempre no mesmo ponto. Só o que a máscara marca muda de lugar, e atrás dele há fundo pintado.
#
# Parar e seguir: rw_movimento_parar("motivo") e rw_movimento_seguir("motivo"). O menu de
# escolhas já para sozinho (RW_MOVIMENTO_TELAS).

# Telas que param o lugar enquanto estão abertas.
define RW_MOVIMENTO_TELAS = ("choice",)

init python:
    import math
    # Sorteio próprio: o global tem semente nas partidas automáticas.
    from random import Random as _RwSorteio

    class RwRelogio(python_object):
        """Último instante desenhado. Fica fora do save."""
        agora = 0.0

    RW_RELOGIO = RwRelogio()

    def rw_movimento_ativo():
        for item in renpy.game.context().scene_lists.layers["master"]:
            fundo = item.displayable
            while isinstance(fundo, renpy.display.motion.Transform):
                fundo = fundo.child
            if isinstance(fundo, RwAmbiente):
                return fundo
        return None

    # Todo seno do shader tem frequência em centésimos: a cada 200 pi segundos eles recomeçam juntos.
    RW_MOVIMENTO_CICLO = 200 * math.pi

    def rw_movimento_parar(motivo):
        # Sem lugar vivo não há o que parar, e a pausa iria à toa para o save.
        return bool(rw_movimento_ativo()) and rw_movimento_pausar(motivo, RW_RELOGIO.agora)

    def rw_movimento_seguir(motivo):
        mudou = rw_movimento_retomar(motivo, RW_RELOGIO.agora)
        fundo = rw_movimento_ativo()
        if mudou and fundo:
            renpy.redraw(fundo, 0)
        return mudou

    def rw_movimento_telas():
        for tela in RW_MOVIMENTO_TELAS:
            if renpy.get_screen(tela):
                rw_movimento_parar("tela " + tela)
            else:
                rw_movimento_seguir("tela " + tela)

    config.start_interact_callbacks.append(rw_movimento_telas)

    RW_MOVIMENTO_PROGRAMAS = {}

    def rw_movimento_programa(nome):
        """O motor só compila ao desenhar, quando já não dá para trocar pela ilustração."""
        if nome not in RW_MOVIMENTO_PROGRAMAS:
            try:
                renpy.display.draw.shader_cache.get((nome,))
                RW_MOVIMENTO_PROGRAMAS[nome] = True
            except Exception as erro:
                renpy.display.log.write("Programa %s recusado: %r", nome, erro)
                RW_MOVIMENTO_PROGRAMAS[nome] = False
        return RW_MOVIMENTO_PROGRAMAS[nome]

    def rw_liso(x):
        x = max(0.0, min(1.0, x))
        return x * x * (3 - 2 * x)

    def rw_vento(x, tempo, rajada):
        """A mesma rajada do shader, para as folhas soltas irem com as árvores."""
        a = tempo * .62 - x * .0021
        return max(.05, min(2.0, .46 + .36 * math.sin(a) + .24 * math.sin(tempo * 1.43 - x * .0048 + 1) + rajada))

    class RwSolta(python_object):
        """Uma folha ou pétala: cai, pousa, descansa e recomeça."""
        def __init__(self, sorteio, regra, i):
            self.s, self.regra, self.i = sorteio, regra, i
            self.recomeca()
            self.y += sorteio.random() * (self.fim - self.y)
            self.x += sorteio.random() * 160
            if i % 3 == 0:
                self.y = self.fim
                self.chao = sorteio.uniform(.01, 5)

        def recomeca(self):
            r = self.s.random
            figura, (x0, y0, x1, y1), (chao0, chao1), quantas, (r0, r1) = self.regra
            self.celula = {"petala": 0, "folha": 3, "amarela": 6}[figura] + self.i % 3
            self.x, self.y = x0 + r() * (x1 - x0), y0 + r() * (y1 - y0)
            self.fim = chao0 + r() * (chao1 - chao0)
            # Quem pousa mais perto da câmera é maior.
            self.raio = (r0 + r() * (r1 - r0)) * (.72 + .5 * (self.fim - chao0) / (chao1 - chao0 + 1))
            self.cai, self.fase, self.giro = 46 + r() * 38, r() * 6.28, r() * 6.28
            self.gira = (-1 if r() < .5 else 1) * (.7 + r() * 1.3)
            self.chao = self.nasce = 0.0
            self.dura = 5 + r() * 6

        def anda(self, dt, tempo, rajada):
            w = rw_vento(self.x, tempo, rajada)
            if not self.chao:
                self.nasce = min(1.0, self.nasce + dt * 2)
                self.fase += dt * (1.7 + w * .8)
                self.x += dt * (14 + 58 * w + 34 * math.sin(self.fase))
                self.y += dt * self.cai * (1.05 - .35 * math.cos(self.fase * 2) - (.25 if w > 1.1 else 0))
                self.giro += dt * self.gira * (1 + w * .9)
                if self.y >= self.fim:
                    self.y, self.chao = self.fim, .001
            else:
                self.chao += dt
                if w > 1.02:
                    self.x += dt * (w - 1.02) * 70
                    self.giro += dt * (w - 1.02) * 2
                if self.chao > self.dura or self.x > 1570:
                    self.recomeca()

    class RwBando(python_object):
        def __init__(self, sorteio, faixa, x):
            r = sorteio.random
            self.x, self.y, self.v = x, faixa[0] + r() * (faixa[1] - faixa[0]) + 30, 92 + r() * 24
            self.aves = [(-((i + 1) // 2) * (30 + r() * 12), (-1 if i % 2 else 1) * ((i + 1) // 2) * (9 + r() * 7),
                          r() * 6, 9 + r() * 4) for i in range(5 + int(r() * 3))]

    class RwAmbiente(renpy.Displayable):
        """Um lugar com vento. O tempo vem de rw_movimento_tempo, que para com escolha e bancada."""

        nosave = ["modelo", "imagens", "atraso", "ligado", "falhou", "ultimo", "soltas", "bando", "proximo_bando", "sorteio", "chegando", "primeiro", "vez", "lido", "salto"]
        lido = vez = modelo = imagens = ligado = ultimo = soltas = bando = sorteio = None
        falhou = chegando = primeiro = False
        atraso = proximo_bando = salto = 0.0

        def __init__(self, lugar, noite, arquivo, **properties):
            super(RwAmbiente, self).__init__(**properties)
            self.lugar, self.noite, self.arquivo = lugar, noite, arquivo
            self.parado = cenario_cobrir(arquivo)
            # Fora do save: quem carrega ou volta a fala encontra o lugar já no enquadramento final.
            self.chegando = not (renpy.in_rollback() or renpy.is_skipping())

        def _equals(self, outro):
            return self is outro

        def camadas(self):
            if self.imagens is None:
                hora = "noite" if self.noite else "dia"
                pasta = "images/movimento/mov_%s_" % self.lugar
                # Oito, o que todo WebGL garante. A ordem é a do shader.
                self.imagens = [Image(self.arquivo)] + [Image(pasta + nome + ".webp") for nome in
                    ("tras_" + hora, "camadas", "vento", "longe", "ceu_" + hora, "nuvens", "luzes")]
                self.imagens.append(Image("images/movimento/mov_soltas.webp"))
            return self.imagens

        def visit(self):
            return [self.parado] + (self.camadas() if im_animacoes_ligadas() else [])

        def per_interact(self):
            # Outra instrução na vez é quem joga avançando: a chegada acaba ali, já na entrada da janela de texto.
            # A transição que traz o próprio lugar não conta.
            vez = renpy.game.context().current
            if self.vez not in (None, vez):
                self.chegando = False
            if renpy.get_mode() != "with":
                self.vez = vez
            # Sem isto, ligar o movimento em Preferências só valeria no lugar seguinte.
            if self.ligado != bool(im_animacoes_ligadas()):
                renpy.redraw(self, 0)

        def render(self, width, height, st, at):
            # Ao carregar, st recomeça do zero e o marco salvo ficaria no futuro.
            if st + self.atraso < rw_movimento_marco[0]:
                self.atraso = rw_movimento_marco[0] - st
            agora = RW_RELOGIO.agora = st + self.atraso
            tempo = rw_movimento_tempo(agora)
            # Uma pausa não pode segurar a chegada no meio: a câmera já fica no lugar dela.
            if rw_movimento_pausas:
                self.chegando = False
            self.ligado = tempo is not None
            if self.ligado and not self.falhou and not self.aceito():
                self.falhou = True
            if self.ligado and not self.falhou:
                try:
                    # Aba escondida ou travada: tudo segue de onde estava, no mesmo tempo.
                    if self.lido is not None and tempo - self.lido > .25:
                        self.salto += tempo - self.lido - .05
                    self.lido = tempo
                    rv = self.anima(tempo - self.salto)
                    if not (rw_movimento_pausas and agora - rw_movimento_marco[0] > RW_MOVIMENTO_RAMPA):
                        renpy.redraw(self, 0)
                    return rv
                except Exception as erro:
                    self.falhou = True
                    renpy.display.log.write("Movimento de %s: %r", self.lugar, erro)
            return renpy.render(self.parado, width, height, st, at)

        def programa(self):
            return "rw.movimento_" + RW_AMBIENTES[self.lugar].get("luz", "comum")

        def aceito(self):
            nomes = (self.programa(), "rw.movimento_ave")
            return all([rw_movimento_programa(nome) for nome in nomes])

        def anima(self, tempo):
            dados = RW_AMBIENTES[self.lugar]
            largura, altura = config.screen_width, config.screen_height
            # A chegada: sai de perto e para no enquadramento final.
            passo = min(1.0, tempo / dados["chega"]) if self.chegando else 1.0
            falta = 1 - rw_liso(1 - (1 - passo) ** 1.35)
            cam = tuple(b + (a - b) * falta for a, b in zip(dados["cam"], dados["fim"]))
            rajada = .55 * (1 - rw_liso((tempo - .6) / 2.6))
            self.passa_tempo(dados, tempo, rajada)

            if self.modelo is None:
                self.modelo = Model(size=(largura, altura)).shader(self.programa())
                for imagem in self.camadas()[:8]:
                    self.modelo.texture(imagem)
                for nome, valor in (("fim", dados["fim"]), ("sombra", dados["sombra"]), ("noite", 1.0 if self.noite else 0.0)):
                    self.modelo.uniform("u_rw_" + nome, valor)
            for nome in ("perto", "alto"):
                tamanho, altura, vel, inicio = dados[nome]
                self.modelo.uniform("u_rw_" + nome, (tamanho, altura, vel, (inicio - tempo * vel) % (2048 * tamanho)))
            self.modelo.uniform("u_rw_cam", cam).uniform("u_rw_tempo", tempo % RW_MOVIMENTO_CICLO).uniform("u_rw_rajada", rajada)
            rv = renpy.Render(largura, altura)
            rv.blit(self.modelo.render(largura, altura, 0, 0), (0, 0))

            zoom = float(largura) / cam[2]
            tela = lambda x, y: (largura / 2.0 + (x - cam[0]) * zoom, altura / 2.0 + (y - cam[1]) * zoom)
            if self.bando:
                self.desenha_bando(rv, tempo, zoom, tela)
            self.desenha_soltas(rv, dados, tempo, zoom, tela)
            return rv

        def passa_tempo(self, dados, tempo, rajada):
            if self.ultimo is None or tempo < self.ultimo:
                self.sorteio = _RwSorteio(int(tempo * 60) + len(self.lugar))
                self.soltas = [RwSolta(self.sorteio, regra, i) for regra in dados["solta"] for i in range(regra[3])]
                self.bando, self.proximo_bando, self.ultimo = None, tempo + .8, tempo
                self.primeiro = True
            dt = tempo - self.ultimo
            self.ultimo = tempo
            if not dt:
                return
            for folha in self.soltas:
                folha.anda(dt, tempo, rajada)
            if self.bando:
                self.bando.x += self.bando.v * dt
                if self.bando.x > 1900:
                    self.bando, self.proximo_bando = None, tempo + 9 + self.sorteio.random() * 8
            elif "aves" in dados and not self.noite and tempo >= self.proximo_bando:
                # Quem só lê o nome do lugar e avança também precisa ver o bando.
                self.bando = RwBando(self.sorteio, dados["aves"], dados["aves"][2] if self.primeiro else -60.0)
                self.primeiro = False

        def desenha_soltas(self, rv, dados, tempo, zoom, tela):
            folhas = renpy.render(self.camadas()[8], 704, 192, 0, 0)
            linha = 64 if self.noite else 0
            celulas = {}

            def poe(celula, x, y, matriz, alfa):
                if celula not in celulas:
                    celulas[celula] = folhas.subsurface((celula * 64, linha, 64, 64))
                a, b, c, d = (n * zoom for n in matriz)
                peca = renpy.Render(64, 64)
                peca.subpixel_blit(celulas[celula], (-32, -32))
                peca.reverse = renpy.display.matrix.Matrix2D(a, b, c, d)
                det = a * d - b * c
                peca.forward = renpy.display.matrix.Matrix2D(d / det, -b / det, -c / det, a / det)
                peca.alpha = alfa
                peca.over = 1.0
                peca.add_shader("renpy.alpha")
                peca.add_uniform("u_renpy_alpha", alfa)
                peca.add_uniform("u_renpy_over", 1.0)
                rv.subpixel_blit(peca, tela(x, y))

            for p in self.soltas:
                alfa = min(1.0, (p.dura - p.chao) / 1.2) if p.chao else p.nasce
                if alfa <= .01:
                    continue
                perto = 1.0 if p.chao else 1 - (p.fim - p.y) / 50
                if perto > 0:
                    poe(9, p.x + 2 + (p.fim - p.y) * .25, p.fim + p.raio * .22,
                        (p.raio * .95 / 24, 0, 0, p.raio * .32 / 24), alfa * perto * (.18 if self.noite else .30))
                # De frente e de perfil enquanto cai; deitada quando pousa.
                largo, fino = p.raio / 27, p.raio / 27 * (.46 if p.chao else .30 + .70 * abs(math.cos(p.fase * 1.25 + p.i)))
                deita = .62 if p.chao else 1.0
                s, c = math.sin(p.giro), math.cos(p.giro)
                poe(p.celula, p.x, p.y, (c * largo, -s * fino, s * largo * deita, c * fino * deita), alfa)
            if self.noite:
                for j, (x, y, alcance) in enumerate(dados.get("luzinhas", ())):
                    for i in range(4):
                        t = tempo * (1.5 + .35 * i) + i * 2.1 + j
                        brilho = .55 + .45 * math.sin(t * 2.7)
                        poe(10, x + math.sin(t * 1.3) * alcance * (.55 + .2 * i) + math.sin(t * 3.7) * 5,
                            y + math.cos(t * 1.7 + i) * alcance * .42, (1.5 / 24, 0, 0, 1.5 / 24), brilho * .85)

        def desenha_bando(self, rv, tempo, zoom, tela):
            imagens = self.camadas()
            for dx, dy, fase, raio in self.bando.aves:
                x = self.bando.x + dx
                y = self.bando.y + dy + math.sin(tempo * .8 + fase) * 5 - self.bando.x * .018
                # Bate as asas por um tempo e plana.
                asa = math.sin(tempo * 8.5 + fase) if math.sin(tempo * .55 + fase) > -.2 else .25
                lado = 64 * raio / 28
                peca = Model(size=(lado * zoom, lado * zoom)).texture(imagens[8]).texture(imagens[2]).shader("rw.movimento_ave")
                peca.uniform("u_rw_celula", float(round((1 - asa) * 4))).uniform("u_rw_onde", (x - lado / 2, y - lado / 2, lado))
                rv.subpixel_blit(peca.render(0, 0, 0, 0), tela(x - lado / 2, y - lado / 2))

    def rw_movimento_adiantar():
        """Carrega as camadas do destino enquanto o trajeto está na tela."""
        desl = getattr(store, "im_desl", None)
        arte = cenario_fachada(desl["para"]) if desl else None
        if not arte or not im_animacoes_ligadas():
            return
        # O relógio só anda depois do trajeto: vale a luz da hora de chegar.
        for periodo in (time_period(desl["hora_fim"] // 60 % 24), "dia"):
            arte = arte.rsplit("_", 1)[0] + "_" + periodo + ".png"
            if arte in RW_AMBIENTES_ARTE:
                lugar = RwAmbiente(*(RW_AMBIENTES_ARTE[arte] + (arte,)))
                if lugar.aceito():
                    renpy.display.predict.displayable(lugar)
                return

    config.predict_callbacks.append(rw_movimento_adiantar)

    def rw_ambiente(arquivo):
        """O fundo de um lugar: vivo, se ele tiver camadas; senão, a ilustração de sempre."""
        if arquivo not in RW_AMBIENTES_ARTE:
            return cenario_cobrir(arquivo)
        rw_movimento_iniciar()
        lugar, noite = RW_AMBIENTES_ARTE[arquivo]
        return RwAmbiente(lugar, noite, arquivo)

    # O que muda de claridade, escolhido por "luz" nos dados do lugar: um programa para cada entrada daqui.
    # p em pixels da arte, x = camada "luzes".
    RW_MOVIMENTO_LUZ = {
        "comum": "vec3 rw_luz(vec3 c, vec2 p, vec3 x) { return c; }",
        # A luminária da entrada balança: a luz vai e volta na porta de enrolar, no piso e nas bancas.
        "luminaria": """
        vec3 rw_luz(vec3 c, vec2 p, vec3 x) {
            float s = sin(u_rw_tempo * 1.7);
            return c * (1.0 + u_rw_noite * (x.r * (0.20 * s * (p.x - 640.0) / 220.0 + 0.05 * sin(u_rw_tempo * 3.1))
                + x.g * 0.10 * sin(u_rw_tempo * 0.8 + p.x * 0.004)));
        }""",
    }

    # tex0 arte; tex1 o que há atrás do que balança; tex2 r copas, g céu, b galho perto da câmera;
    # tex3 r peso do vento, g fase, b onde usar tex1; tex4 r peso e g fase das árvores de longe, b sombra
    # das folhas no chão; tex5 céu sem nuvem; tex6 nuvens; tex7 luzes.
    RW_MOVIMENTO_FORA = """
#if defined(GL_ES) && !defined(GL_FRAGMENT_PRECISION_HIGH)
#error Sem precisao para as coordenadas da arte: fica a ilustracao.
#endif
        float rw_rajada(float x) {
            float a = u_rw_tempo * 0.62 - x * 0.0021;
            return clamp(0.46 + 0.36 * sin(a) + 0.24 * sin(u_rw_tempo * 1.43 - x * 0.0048 + 1.0) + u_rw_rajada, 0.05, 2.0);
        }
        vec2 rw_uv(vec2 p) { return 1.0 - abs(1.0 - abs(p / vec2(1536.0, 1024.0))); }
        vec2 rw_vento(vec2 p, vec2 w) {
            if (w.x < 0.004) return vec2(0.0);
            float g = rw_rajada(p.x), f = w.y * 6.2832, k = w.x * 16.0;
            // Fase no alto da escala: peça pendurada, que só vai de um lado para o outro.
            if (w.y > 0.94) return vec2(sin(u_rw_tempo * 1.7) * (0.55 + 0.45 * g), 0.0) * k;
            vec2 d = vec2(0.50 * g + (0.32 + 0.62 * g) * sin(u_rw_tempo * 1.35 + f + p.y * 0.004),
                (0.10 + 0.34 * g) * sin(u_rw_tempo * 1.75 + f * 1.7 + p.x * 0.013));
            d += vec2(sin(u_rw_tempo * 4.3 + p.y * 0.15 + p.x * 0.05 + f), cos(u_rw_tempo * 3.9 + p.x * 0.16 + f)) * 0.15 * (0.4 + g);
            return d * k;
        }
        vec2 rw_nuvem(vec2 p, vec4 n) {
            float y = (p.y - n.y) / (512.0 * n.x);
            // Sem mipmap: na emenda do fract ele risca uma coluna no céu.
            vec2 c = texture2D(tex6, vec2(fract((p.x + n.w) / (2048.0 * n.x)), clamp(y, 0.0, 1.0)), -12.0).rg;
            return vec2(max(0.0, c.r - 0.045) * 1.05 * step(0.004, y) * step(y, 0.996), c.g);
        }
        vec3 rw_ceu(vec2 p, vec2 q) {
            vec3 s = texture2D(tex5, q).rgb;
            vec2 b = rw_nuvem(p, u_rw_alto), a = rw_nuvem(p, u_rw_perto);
            vec3 cb = mix(mix(vec3(0.80, 0.875, 0.96), vec3(0.99, 0.995, 1.0), b.y), s + vec3(0.050, 0.070, 0.125), u_rw_noite);
            vec3 ca = mix(mix(vec3(0.80, 0.87, 0.95), vec3(1.0), a.y), s + vec3(0.075, 0.10, 0.165) * (0.55 + 0.6 * a.y), u_rw_noite);
            s = mix(s, cb, b.x * mix(0.80, 0.75, u_rw_noite));
            return mix(s, ca, a.x * mix(1.0, 0.85, u_rw_noite));
        }
        float rw_sombra(vec2 p) {
            float u = (p.x + p.y * 0.45 + u_rw_sombra) / 330.0;
            return smoothstep(0.10, 0.80, sin(u - u_rw_tempo * 0.29) + 0.28 * sin(u * 2.7 - u_rw_tempo * 0.78 + p.y * 0.011) + 0.12 * sin(p.x * 0.031 + p.y * 0.02)) * (1.0 - u_rw_noite);
        }
        vec3 rw_folhas(vec2 p, vec2 w, vec2 q) {
            return texture2D(tex0, q).rgb * (1.0 + (1.0 - 0.4 * u_rw_noite) * min(w.x * 2.2, 1.0) * rw_rajada(p.x)
                * (0.11 * sin(p.x * 0.034 - u_rw_tempo * 2.3 + p.y * 0.019) + 0.05 * sin(p.x * 0.11 + p.y * 0.09 - u_rw_tempo * 3.7)));
        }
        vec2 rw_olhar(vec2 v, vec3 k) { return k.xy + (v - 0.5) * vec2(k.z, k.z * 0.5625); }
    """

init 1 python:
    for _rw_luz in RW_MOVIMENTO_LUZ:
        renpy.register_shader("rw.movimento_" + _rw_luz, private_uniforms=True, variables="""
            uniform sampler2D tex0;
            uniform sampler2D tex1;
            uniform sampler2D tex2;
            uniform sampler2D tex3;
            uniform sampler2D tex4;
            uniform sampler2D tex5;
            uniform sampler2D tex6;
            uniform sampler2D tex7;
            uniform float u_rw_tempo;
            uniform float u_rw_rajada;
            uniform float u_rw_noite;
            uniform float u_rw_sombra;
            uniform vec3 u_rw_cam;
            uniform vec3 u_rw_fim;
            uniform vec4 u_rw_perto;
            uniform vec4 u_rw_alto;
            attribute vec2 a_tex_coord;
            varying vec2 v_tex_coord;
        """, vertex_200="""
            v_tex_coord = a_tex_coord;
        """, fragment_functions=RW_MOVIMENTO_FORA + RW_MOVIMENTO_LUZ[_rw_luz], fragment_300="""
            // O motor só declara o que aparece aqui: tex5 tex6 u_rw_tempo u_rw_rajada u_rw_sombra u_rw_perto u_rw_alto
            vec2 p = rw_olhar(v_tex_coord, u_rw_cam);
            // O galho junto da câmera está a outra distância e anda mais na chegada.
            vec2 z = rw_olhar(v_tex_coord, vec3(u_rw_fim.xy + (u_rw_cam.xy - u_rw_fim.xy) * 1.16, u_rw_fim.z * pow(u_rw_cam.z / u_rw_fim.z, 1.5)));
            vec2 u = rw_uv(p);
            vec3 l = texture2D(tex4, u).rgb, w = texture2D(tex3, u).rgb;
            vec2 q = rw_uv(p - rw_vento(p, l.rg));
            vec3 m = texture2D(tex2, q).rgb;
            float k = texture2D(tex3, q).b;
            vec3 c = mix(texture2D(tex0, q).rgb, texture2D(tex1, q).rgb, k);
            vec2 o = rw_rajada(p.x) * vec2(6.5 * sin(u_rw_tempo * 1.35 + p.x * 0.006) + 3.0, 3.0 * sin(u_rw_tempo * 1.1 + p.x * 0.009));
            c *= mix(clamp(texture2D(tex4, rw_uv(p - o)).b / max(l.b, 0.2), 0.55, 1.75), 1.0, u_rw_noite);
            c = rw_luz(c, p, texture2D(tex7, u).rgb);
            float sb = 1.0 - 0.26 * rw_sombra(p);
            vec3 ts = vec3(sb, mix(1.0, sb, 0.94), mix(1.0, sb, 0.80));
            c *= ts;
            c = mix(c, rw_ceu(p, u), m.g);
            vec2 qm = rw_uv(p - rw_vento(p, w.rg));
            c = mix(c, rw_folhas(p, w.rg, qm) * ts, texture2D(tex2, qm).r);
            vec2 wz = texture2D(tex3, rw_uv(z)).rg, qz = rw_uv(z - rw_vento(z, wz));
            c = mix(c, rw_folhas(z, wz, qz) * mix(vec3(1.0), ts, 0.6), texture2D(tex2, qz).b);
            gl_FragColor = vec4(c, 1.0);
        """)

    # A ave só aparece no céu: a máscara apaga o que passaria na frente do prédio ou da copa.
    renpy.register_shader("rw.movimento_ave", private_uniforms=True, variables="""
        uniform sampler2D tex0;
        uniform sampler2D tex1;
        uniform float u_rw_celula;
        uniform vec3 u_rw_onde;
        attribute vec2 a_tex_coord;
        varying vec2 v_tex_coord;
    """, vertex_200="""
        v_tex_coord = a_tex_coord;
    """, fragment_300="""
        vec3 m = texture2D(tex1, clamp((u_rw_onde.xy + v_tex_coord * u_rw_onde.z) / vec2(1536.0, 1024.0), 0.0, 1.0)).rgb;
        gl_FragColor = texture2D(tex0, vec2((u_rw_celula + v_tex_coord.x) / 11.0, (2.0 + v_tex_coord.y) / 3.0))
            * 0.86 * m.g * (1.0 - max(m.r, m.b));
    """)
