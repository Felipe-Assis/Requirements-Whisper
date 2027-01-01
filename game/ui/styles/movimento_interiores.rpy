# movimento_interiores.rpy
# -------------------------------
# INTERIORES QUE SE MEXEM: vapor, árvore atrás do vidro, sol na mesa
# -------------------------------
# A arte fica parada. Por cima dela entram só os quadros de RW_VIVOS (data/movimento_ambientes.rpy), presos
# ao mesmo desenho: a câmera leva os dois juntos. Param com as mesmas pausas dos lugares de fora.
#
# Uso: rw_vivo(arquivo). Sem movimento, o conteúdo da cena permanece no primeiro quadro.
init python:
    class RwVivo(renpy.Displayable):
        nosave = ["modelos", "atraso", "falhou", "ligado", "nasceu", "folga", "acento", "fase", "visto"]
        acento = fase = visto = 0.
        modelos = ligado = None
        falhou = chegando = vista = False
        atraso = desde = 0.0
        # Segundos entre um desenho e outro. Zero acompanha a tela.
        cada = 0.0
        # O que acontece uma vez só (confete, palmeira que passa) para de ser redesenhado depois de "ate" segundos.
        ate = property(lambda self: max(e[3].get("ate", 1e9) for e in RW_VIVOS[self.arquivo]))
        nasceu = None
        # A luz de alerta continua pulsando sob uma tela aberta. O resto para como sempre.
        alerta_segue = False

        def __init__(self, arquivo, parado=None, **properties):
            super(RwVivo, self).__init__(**properties)
            self.arquivo = arquivo
            self.parado = parado or (bg_cobrir(arquivo) if arquivo.startswith(("images/bg/", "images/evolucao/jogos/bg/")) else Image(arquivo))

        def _equals(self, outro):
            return type(self) is type(outro) and self.arquivo == outro.arquivo

        def para_camera(self):
            pass

        def programas(self):
            return ["rw.vivo_" + efeito[0] for efeito in RW_VIVOS[self.arquivo]]

        def figuras(self):
            return [f for efeito in RW_VIVOS[self.arquivo] for f in efeito[2]]

        def tem_conteudo(self):
            # A figura do café servido pertence à xícara mesmo sem o fio de vapor. O alerta aceso também é conteúdo.
            return any(e[0] in ("figura", "alerta") for e in RW_VIVOS.get(self.arquivo, ()))

        def visit(self):
            mostrar = im_animacoes_ligadas() or self.tem_conteudo()
            return [self.parado] + ([Image(f) for f in self.figuras()] if mostrar else [])

        def per_interact(self):
            # Fundo e móvel da frente podem estar vivos ao mesmo tempo: cada um recomeça depois da pausa.
            self.folga = 3
            renpy.redraw(self, 0)

        def render(self, width, height, st, at):
            if st + self.atraso < rw_movimento_marco[0]:
                self.atraso = rw_movimento_marco[0] - st
            agora = RW_RELOGIO.desenha(st + self.atraso)
            tempo = rw_movimento_tempo(agora)
            self.desde = st
            if self.nasceu is None:
                self.nasceu = renpy.display.core.get_time()
            self.ligado = tempo is not None
            base = renpy.render(self.parado, width, height, st, at)
            if self.falhou or not (self.ligado or self.tem_conteudo()):
                return base
            largura, altura = base.get_size()
            rv = renpy.Render(largura, altura)
            rv.blit(base, (0, 0))
            try:
                if not all([rw_movimento_programa(nome) for nome in self.programas()]):
                    raise Exception("programa recusado")
                self.poe(rv, largura / 1600.0, tempo)
            except Exception as erro:
                self.falhou = True
                renpy.display.log.write("Movimento de %s: %r", self.arquivo, erro)
                return base
            parou = rw_movimento_pausas and agora - rw_movimento_marco[0] > RW_MOVIMENTO_RAMPA
            if self.ligado and st < self.ate and (self.alerta_segue or not parou):
                rw_movimento_pede(self, self.cada)
            return rv

        def pulso(self, tempo, ciclo):
            """De 0 a 1 e de volta, sem canto. Sem movimento, a luz fica acesa num ponto só."""
            if tempo is None:
                return .75
            # Um quadro atrasado ou uma pausa não adianta a luz de uma vez: ela nunca dá um salto.
            agora = renpy.display.core.get_time()
            self.fase, self.visto = self.fase + min(.08, agora - self.visto), agora
            return .5 - .5 * math.cos(2 * math.pi * self.fase / ciclo)

        def poe(self, rv, escala, tempo):
            """As medidas dos efeitos são pixels dos esboços, 1600x900."""
            if self.modelos is None:
                self.modelos = []
                for nome, onde, figuras, valores in RW_VIVOS[self.arquivo]:
                    x, y, w, h = [n * escala for n in onde]
                    modelo = Model(size=(int(w), int(h))).shader("rw.vivo_" + nome)
                    for figura in figuras:
                        modelo.texture(Image(figura))
                    modelo.uniform("u_rw_onde", tuple(float(n) for n in onde))
                    for chave, valor in valores.items():
                        if chave not in ("ate", "gestos", "bonde", "pulso"):
                            modelo.uniform("u_rw_" + chave, valor)
                    self.modelos.append((modelo, int(x), int(y), int(w), int(h), valores))
            for i, (modelo, x, y, w, h, valores) in enumerate(self.modelos):
                if tempo is None and RW_VIVOS[self.arquivo][i][0] not in ("figura", "alerta"):
                    continue
                if "pulso" in valores:
                    modelo.uniform("u_rw_gesto", (self.pulso(tempo, valores["pulso"]), 0.))
                if "gestos" in valores:
                    modelo.uniform("u_rw_gesto", tuple(rw_gesto_desde(g, self.nasceu) for g in valores["gestos"]))
                if "bonde" in valores:
                    modelo.uniform("u_rw_vapor", (rw_bondinho(tempo),) + valores["bonde"])
                # O ruído do vapor não fecha ciclo: recomeça uma vez por hora, e não a cada dez minutos.
                modelo.uniform("u_rw_tempo", (tempo or 0.) % 3600)
                modelo.uniform("u_rw_desde", self.desde)
                modelo.uniform("u_rw_acento", self.acento)
                rv.blit(modelo.render(w, h, 0, 0), (x, y))

    class RwChuva(RwVivo):
        """Só as gotas, por cima de um plano da cidade."""
        ate = 1e9

        def __init__(self, **properties):
            super(RwChuva, self).__init__("chuva", parado=Null(1920, 1080), **properties)

        def programas(self):
            return ()

        def figuras(self):
            return ["images/cidade/chuva_longe.webp", "images/cidade/chuva_perto.webp"]

        def poe(self, rv, escala, tempo):
            rw_chuva(rv, tempo)

    def rw_vivo(arquivo):
        if arquivo in RW_TELAS_MOVEIS:
            return RwTelas(RW_TELAS_MOVEIS[arquivo], Image(arquivo))
        return RwVivo(arquivo) if arquivo in RW_VIVOS else Image(arquivo)

    RW_VIVO_VARIAVEIS = """
        uniform sampler2D tex0;
        uniform sampler2D tex1;
        uniform sampler2D tex2;
        uniform float u_rw_tempo;
        uniform vec4 u_rw_onde;
        uniform vec4 u_rw_boca;
        uniform vec3 u_rw_vapor;
        uniform vec3 u_rw_cor;
        uniform float u_rw_noite;
        uniform float u_rw_desde;
        uniform float u_rw_acento;
        uniform vec2 u_rw_corte;
        uniform vec4 u_rw_vao0;
        uniform vec4 u_rw_vao1;
        uniform vec4 u_rw_bases;
        uniform vec2 u_rw_pano;
        uniform vec2 u_rw_gesto;
        uniform vec4 u_rw_feixe;
        uniform float u_rw_densidade;
        uniform vec2 u_model_size;
        attribute vec4 a_position;
        varying vec2 v_tex_coord;
    """
    # Sem alta precisão o ruído do vapor vira quadrado: o programa é recusado e fica a ilustração.
    RW_VIVO_PRECISAO = """
#if defined(GL_ES) && !defined(GL_FRAGMENT_PRECISION_HIGH)
#error Sem precisao para o movimento: fica a ilustracao.
#endif
"""
    RW_VIVO_FUNCOES = RW_VIVO_PRECISAO + """
        float rw_vao(vec2 p, vec4 topo, vec2 base) {
            float x = (p.x - topo.x) / max(1., topo.z - topo.x);
            float dx = min(p.x - topo.x, topo.z - p.x);
            float dy = min(p.y - mix(topo.y, topo.w, x), mix(base.y, base.x, x) - p.y);
            return smoothstep(0., 6., min(dx, dy));
        }
        float rw_vidros(vec2 p, vec4 a, vec4 b, vec4 bases) {
            return max(rw_vao(p, a, bases.xy), rw_vao(p, b, bases.zw));
        }
        // A dobra volta à posição pintada antes da borda. Em faixas
        // estreitas, limite a amplitude para não dobrar a prega sobre si.
        float rw_bainha(vec2 local, vec2 tam) {
            vec2 d = min(local, tam - local) - vec2(1.);
            vec2 peso = smoothstep(vec2(0.), .35 * tam, d);
            return peso.x * peso.y * min(1., tam.x / 85.);
        }
        // O caixilho é a fronteira do céu. Os polígonos internos só
        // limitam as folhas, que precisam buscar outra amostra da arte.
        vec3 rw_ceu(vec3 c, float nuvem, float brilho) {
            float azul = max(0., c.b - c.r - .055);
            float dia = min(azul, max(0., c.b - .68));
            vec3 luz = vec3(1., .84, .62) * min(.043, .16 * dia) * nuvem
                 + vec3(.7, .8, 1.) * min(.018, .075 * azul) * brilho;
            return min(luz, .3 * (1. - c));
        }
        float rw_vento1(float x, float t) {
            float a = t * 0.62 - x * 0.0021;
            return clamp(.46 + .36 * sin(a) + .24 * sin(t * 1.43 - x * .0048 + 1.), .05, 2.);
        }
        float rw_grao(vec2 p) { p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
        float rw_mancha(vec2 p) {
            vec2 i = floor(p), f = fract(p);
            f = f * f * (3.0 - 2.0 * f);
            return mix(mix(rw_grao(i), rw_grao(i + vec2(1.0, 0.0)), f.x), mix(rw_grao(i + vec2(0.0, 1.0)), rw_grao(i + vec2(1.0, 1.0)), f.x), f.y);
        }
        float rw_nuvem(vec2 p) { return rw_mancha(p) * 0.55 + rw_mancha(p * 2.03 + 7.1) * 0.28 + rw_mancha(p * 4.1 + 3.7) * 0.17; }
        // boca: centro, meia largura e altura. vapor: força, semente, e quanto a força oscila com a máquina.
        float rw_vapor(vec2 p, vec4 boca, vec3 v, float t0) {
            float h = (boca.y - p.y) / boca.w, x = (p.x - boca.x) / boca.z, k = v.y;
            if (h < -0.05 || h > 1.25 || abs(x) > 4.6) return 0.0;
            h = max(h, 0.0);
            float t = t0 + k * 13.0, w = mod(t0 + 2.0, 8.5);
            float jato = smoothstep(0.0, 0.5, w) * (1.0 - smoothstep(3.2, 5.2, w));
            x -= (rw_nuvem(vec2(k, h * 1.7 - t * 0.34)) - 0.5) * 3.6 * h + (rw_nuvem(vec2(k + 9.0, h * 4.4 - t * 0.62)) - 0.5) * 1.5 * h
                + 0.55 * h * h * (rw_vento1(boca.x, t0) - 0.4);
            float e = exp(-pow(abs(x) / mix(0.80, 1.75, h), 2.4) * 1.5);
            vec2 q = vec2(x * 1.05 + k * 3.0, h * 2.5 - t * 0.55);
            q += (vec2(rw_nuvem(q * 1.3 + t * 0.10), rw_nuvem(q * 1.3 + 5.2)) - 0.5) * 1.5;
            float a = rw_nuvem(q), fio = pow(max(0.0, 1.0 - abs(2.0 * rw_nuvem(q * vec2(1.5, 0.62) + 11.0) - 1.0)), 4.0);
            float d = smoothstep(0.26, 0.70, a) * 0.80 + fio * 0.70 * smoothstep(0.0, 0.16, h) + 0.30 * exp(-h * 16.0) * smoothstep(0.25, 0.6, a);
            return clamp(d * e * smoothstep(0.0, 0.035, h) * (1.0 - smoothstep(0.34, 1.12, h + (a - 0.5) * 0.5)) * (v.x + v.z * jato), 0.0, 1.0);
        }
        // Daqui para baixo, as oito cenas da rodada 4. n vai de 0 a 1 no quadro; corte = faixa da arte que o jogo mostra.
        vec2 rw_na_arte(vec2 n, vec2 corte) { return vec2(n.x, corte.x + n.y * corte.y); }
        // Só a tinta quente da janela, dentro do recorte medido. Fase por
        // janela, nunca por uma grade sobre o vidro inteiro.
        float rw_luz_predio(vec3 c, vec2 d, float grupo, float t) {
            float vidro = 1. - smoothstep(.72, 1., max(abs(d.x), abs(d.y)));
            float brilho = smoothstep(.17, .48, c.r) * smoothstep(.03, .16, c.r - c.b);
            float luz = smoothstep(.71, .93, sin(t * (.19 + .12 * grupo) + grupo * 31.));
            return brilho * vidro * luz;
        }
        float rw_brisa(float t) { return 0.4 + 0.6 * smoothstep(-0.4, 1.0, sin(t * 0.42) + 0.4 * sin(t * 0.17 + 1.0)); }
        vec2 rw_folha(vec2 n, float t) {
            float f = n.x * 8.0 + n.y * 5.0;
            return rw_brisa(t) * vec2(sin(t * 1.15 + f) + 0.45 * sin(t * 2.7 + f * 2.3), 0.45 * sin(t * 1.5 + f * 1.4));
        }
        // A folha só copia folha. Perto do caixilho ela anda cada vez menos, e nenhuma cor dele entra no vidro.
        // fonte = a máscara no dobro do deslocamento.
        float rw_da_copa(float aqui, float fonte) {
            return clamp(fonte / max(aqui, 0.04), 0.0, 1.0);
        }
        // Gota que desce, para e deixa um fio. xy = desvio da imagem, z = brilho.
        vec3 rw_gota(vec2 n, float quantas, float anda, float t) {
            vec2 q = vec2(n.x * 1.78 * quantas, n.y);
            float r = rw_grao(vec2(floor(q.x) + quantas, 3.1)), s = t * anda * (0.5 + r) + r * 7.0;
            float y = fract(s + 0.06 * sin(s * 18.0 + r * 9.0)) * 1.25 - 0.1;
            float x = fract(q.x) - 0.5 - (r - 0.5) * 0.55 - 0.09 * sin(n.y * 34.0 + r * 20.0) * step(n.y, y);
            vec2 d = vec2(x / quantas, n.y - y);
            float raio = 0.0075 + 0.004 * rw_grao(vec2(floor(q.x), 8.3));
            float g = 1.0 - smoothstep(raio * 0.35, raio, length(d * vec2(1.0, 0.72)));
            float fio = (1.0 - smoothstep(0.0, raio * 0.45, abs(d.x))) * smoothstep(y - 0.30, y, n.y) * step(n.y, y) * 0.55;
            float k = step(0.35, rw_grao(vec2(floor(q.x) * 1.7, floor(s))));
            return vec3(d * g * -3.2 + vec2(d.x * fio * -1.5, 0.0), g * 0.34 * (1.0 - smoothstep(-raio * 0.7, 0.0, d.y + d.x)) + fio * 0.13) * k;
        }
    """
    # Todos devolvem cor já multiplicada pela transparência.
    RW_VIVO_EFEITOS = {
        # A luz atravessa a janela na direção das sombras já pintadas. A poeira só
        # aparece onde o facho a ilumina. Os caixilhos e os móveis ficam imóveis.
        "facho": """
            vec2 uv = v_tex_coord;
            float t = u_rw_tempo;
            float eixo = mix(u_rw_feixe.x, u_rw_feixe.y, uv.y);
            float x = (p.x - eixo) / u_rw_feixe.z;
            vec2 borda = smoothstep(vec2(0.), vec2(.12, .20), min(uv, 1. - uv));
            float faixa = borda.x * borda.y * (1. - smoothstep(.62, 1., abs(x)));
            float luz = .55 + .45 * sin(.34 * t - .002 * p.x);
            float vao = .55 + .45 * smoothstep(.05, .24, abs(fract(1.6 * x) - .5));
            float sol = faixa * vao * (.035 + .105 * luz) * u_rw_feixe.w;
            float sombra = faixa * (1. - luz) * .13 * u_rw_feixe.w;
            vec2 q = p / u_rw_densidade, cel = floor(q);
            vec2 g = vec2(rw_grao(cel), rw_grao(cel + 3.1));
            vec2 pos = .24 + .52 * g + vec2(.16, .09) * sin(vec2(.41, .53) * t + g * 6.28);
            float raio = 1.65 + 1.85 * g.x;
            float grao = 1. - smoothstep(.35 * raio, 1.3 * raio, length(fract(q) - pos) * u_rw_densidade);
            float a = .70 * sol + faixa * grao * (.56 + .36 * sin(t * .74 + 9. * g.y));
            gl_FragColor = vec4(vec3(1., .91, .71) * a + vec3(.10, .14, .23) * sombra, a + sombra);""",
        # O verde das venezianas é o mesmo da copa. Os dois pontos da
        # amostra precisam cair no vidro antes de se distinguir a cor.
        "vista": """
            vec2 uv = rw_na_arte(p / vec2(1600., 900.), u_rw_corte);
            vec3 c = texture2D(tex0, uv).rgb;
            float t = u_rw_tempo, g = rw_vento1(p.x, t);
            vec2 m = smoothstep(vec2(0.), vec2(.05), min(v_tex_coord, 1. - v_tex_coord));
            vec2 nuvem = texture2D(tex1, vec2(fract((p.x - t * 31.) / 1420.), v_tex_coord.y), -12.).rg;
            float folha = smoothstep(.025, .14, c.g - c.b) * smoothstep(-.12, .045, c.g - c.r);
            vec2 d = vec2(4. * g + (2. + 4. * g) * sin(t * 1.35 + p.y * .012 + p.x * .009),
                (1. + 2. * g) * sin(t * 1.75 + p.x * .016));
            vec3 f = texture2D(tex0, rw_na_arte((p - d) / vec2(1600., 900.), u_rw_corte)).rgb;
            float flor = smoothstep(.18, .35, c.r - c.g) * smoothstep(.04, .18, c.b - c.g);
            folha = rw_vidros(p - d, u_rw_vao0, u_rw_vao1, u_rw_bases) * max(folha * smoothstep(.01, .08, f.g - f.b),
                flor * smoothstep(.04, .18, f.b - f.g));
            f *= 1. + .19 * g * sin(p.x * .05 + p.y * .03 - t * 2.3);
            float a = rw_vidros(p, u_rw_vao0, u_rw_vao1, u_rw_bases) * m.x * m.y * folha;
            vec2 borda = min(v_tex_coord * u_rw_onde.zw + 9. * step(u_rw_onde.xy, vec2(0.)),
                (1. - v_tex_coord) * u_rw_onde.zw + 9. * step(vec2(1600.,900.), u_rw_onde.xy + u_rw_onde.zw));
            float ceu = clamp(min(borda.x, borda.y) / 9., 0., 1.);
            gl_FragColor = vec4(f * a + ceu * rw_ceu(c, nuvem.r, 0.), a);""",
        # A nuvem escurece a parede e o sol pintado juntos.
        "projecao": """
            float t = u_rw_tempo - .23;
            float nuvem = smoothstep(-.35, .8, sin(p.x * .003 - t * .45 + p.y * .001));
            vec2 borda = min(v_tex_coord, 1. - v_tex_coord) * u_rw_onde.zw;
            vec2 m = smoothstep(vec2(0.), vec2(100.), borda);
            gl_FragColor = vec4(0., 0., 0., .05 * nuvem * m.x * m.y);""",
        "tecido": """
            vec2 n = v_tex_coord;
            float margem = rw_bainha(n * u_rw_onde.zw, u_rw_onde.zw);
            float vento = rw_vento1(p.x, u_rw_tempo - .15) * (1. + .6 * u_rw_acento);
            vec2 d = vec2(1.6, .35) * vento * n.y * margem;
            vec3 c = texture2D(tex0, rw_na_arte((p - d) / vec2(1600., 900.), u_rw_corte)).rgb;
            gl_FragColor = vec4(c, 1.) * margem;""",
        "cidade": """
            vec3 c = texture2D(tex0, rw_na_arte(p / vec2(1600., 900.), u_rw_corte)).rgb;
            float grupo = rw_grao(u_rw_onde.xy);
            float luz = rw_luz_predio(c, v_tex_coord * 2. - 1., grupo, u_rw_tempo + u_rw_acento * grupo * 3.);
            gl_FragColor = vec4(c * .44, 1.) * luz;""",
        # Reflexo difuso no vidro ou no piso. A mancha não ultrapassa o recorte.
        "claridade": """
            vec2 d = v_tex_coord * 2. - 1.;
            float t = u_rw_tempo;
            float a = 1. - smoothstep(.0, 1., dot(d, d));
            float luz = .5 + .5 * sin(t * .61 + d.x * 1.5 + d.y * .4);
            gl_FragColor = vec4(u_rw_cor * (a * (luz + .32 * u_rw_acento)), 0.);""",
        "vapor": "float f = rw_vapor(p, u_rw_boca, u_rw_vapor, u_rw_tempo); gl_FragColor = vec4(u_rw_cor, 1.0) * min(1., f * (1. + .5 * u_rw_acento));",
        # Três fios finos, do esboço da Copa.
        "fio": """
            float h = u_rw_boca.y - p.y, u = h / u_rw_boca.w, s = 0.0;
            if (h > -3.0 && u < 1.0) {
                for (int i = 0; i < 3; i++) {
                    float k = float(i), x = (k - 1.0) * u_rw_boca.z * (1.0 - u * 0.6) + sin(h * 0.030 - u_rw_tempo * 1.15 + k * 2.1) * (3.0 + 20.0 * u)
                        + sin(h * 0.071 - u_rw_tempo * 1.9 + k * 4.0) * (1.0 + 5.0 * u), d = (p.x - u_rw_boca.x - x) / (3.4 + 13.0 * u);
                    s += exp(-d * d) * (0.55 + 0.45 * sin(h * 0.052 - u_rw_tempo * 2.2 + k * 1.7)) * (k > 0.5 && k < 1.5 ? 1.0 : 0.6);
                }
                s *= smoothstep(-3.0, 9.0, h) * pow(1.0 - u, 1.6);
            }
            gl_FragColor = vec4(u_rw_cor, 1.0) * clamp(s * 0.8, 0.0, 0.62);""",
        "figura": "gl_FragColor = texture2D(tex0, v_tex_coord);",
        # A copa balança atrás do caixilho. tex0 = a rua inteira, sem a janela; tex1 = vidro e quanto cada ponto balança.
        "janela": """
            vec2 m = texture2D(tex1, v_tex_coord).rg;
            float g = rw_vento1(p.x, u_rw_tempo), k = m.g * 8.0;
            vec2 d = vec2(0.45 * g + (0.35 + 0.55 * g) * sin(u_rw_tempo * 1.35 + p.y * 0.007 + p.x * 0.004), (0.12 + 0.3 * g) * sin(u_rw_tempo * 1.75 + p.x * 0.016)) * k;
            d += vec2(sin(u_rw_tempo * 4.1 + p.y * 0.13 + p.x * 0.05), cos(u_rw_tempo * 3.7 + p.x * 0.15)) * 0.16 * (0.4 + g) * k;
            vec2 u = (p - d - u_rw_onde.xy) / u_rw_onde.zw;
            vec3 c = texture2D(tex0, vec2(u.x, abs(u.y))).rgb;
            c *= 1.0 + (1.0 - 0.4 * u_rw_noite) * min(m.g * 1.6, 1.0) * g * 0.10 * sin(p.x * 0.05 - u_rw_tempo * 2.3 + p.y * 0.03);
            gl_FragColor = vec4(c, 1.0) * m.r;""",
        # A rua vista de dentro do ônibus e do metrô. tex0 = a rua sem o veículo; tex1 = o vidro. feixe = a fuga, a parte da
        # distância até ela que passa por segundo, e os segundos de cada passada. Duas passadas se revezam, sem emenda.
        "corre": """
            float a = fract(u_rw_tempo / u_rw_feixe.w), b = fract(a + 0.5), k = smoothstep(0.0, 1.0, abs(2.0 * a - 1.0)), v = u_rw_feixe.z * u_rw_feixe.w;
            vec2 q = p - u_rw_feixe.xy, tela = vec2(1600.0, 900.0);
            // Lida sempre para o lado da fuga. Com a fuga à esquerda da arte (metrô à noite), a rua se espelha na borda.
            vec2 ua = (u_rw_feixe.xy + q * exp(-v * a)) / tela, ub = (u_rw_feixe.xy + q * exp(-v * b)) / tela;
            vec3 c = mix(texture2D(tex0, vec2(abs(ua.x), ua.y)).rgb, texture2D(tex0, vec2(abs(ub.x), ub.y)).rgb, k);
            gl_FragColor = vec4(c, 1.0) * texture2D(tex1, p / tela).b;""",
        # As manchas de sol andam com a copa. tex0 = a própria imagem; tex1 = claridade do sol e onde ela vale.
        "sol": """
            float g = rw_vento1(p.x, u_rw_tempo);
            vec2 o = vec2(7.0 * sin(u_rw_tempo * 1.1 + p.x * 0.004) + 5.0 * g, 4.0 * sin(u_rw_tempo * 0.9 + p.x * 0.007));
            vec2 s = texture2D(tex1, v_tex_coord).rg;
            float r = clamp(texture2D(tex1, v_tex_coord - o / u_rw_onde.zw).r / max(s.r, 0.2), 0.55, 1.7);
            vec4 c = texture2D(tex0, rw_na_arte(p / vec2(1600.0, 900.0), u_rw_corte));
            gl_FragColor = vec4(min(c.rgb * r, vec3(c.a)), c.a) * s.g;""",
        # Nos cinco abaixo, tex0 = a própria arte e tex1 = a máscara do esboço (tools/movimento/vivos.py).
        # pano: quanto a folha e o tecido andam.
        "copa": """
            vec2 n = p / vec2(1600.0, 900.0);
            vec3 m = texture2D(tex1, n).rgb;
            vec2 o = m.r * rw_folha(n, u_rw_tempo) * u_rw_pano.x + vec2(m.g * rw_brisa(u_rw_tempo) * sin(u_rw_tempo * 0.9 + n.y * 5.0) * u_rw_pano.y, 0.0);
            vec3 f = texture2D(tex1, n - 2.0 * o).rgb;
            o *= rw_da_copa(max(m.r, m.g), max(f.r, f.g));
            gl_FragColor = vec4(texture2D(tex0, rw_na_arte(n - o, u_rw_corte)).rgb, 1.0) * smoothstep(0.0, 0.04, max(m.r, m.g));""",
        # Varal de lâmpadas, plantas e o reflexo da cidade na água.
        "terraco": """
            vec2 n = p / vec2(1600.0, 900.0);
            vec3 m = texture2D(tex1, n).rgb;
            float t = u_rw_tempo, k = floor(n.x * 23.0), alto = step(n.y, 0.3) * step(0.2, n.x);
            // O topo aceso do morro fica entre duas colunas do varal: pisca por inteiro.
            k = distance(p, vec2(1155.0, 205.0)) < 50.0 ? 16.0 : k;
            vec2 o = m.r * rw_folha(n, t) * mix(0.0023, 0.0016, alto);
            o.y += m.r * alto * rw_brisa(t) * 0.0035 * sin(t * 0.9 + n.x * 5.0);
            o.x += m.g * (1.0 - smoothstep(0.515, 0.527, n.y)) * (sin(n.y * 420.0 + t * 1.8) + 0.6 * sin(n.y * 190.0 - t * 1.1)) * 0.0014;
            if (m.r > m.g) o *= rw_da_copa(m.r, texture2D(tex1, n - 2.0 * o).r);
            vec3 c = texture2D(tex0, rw_na_arte(n - o, u_rw_corte)).rgb;
            c *= 1.0 + m.g * smoothstep(0.0, 0.25, c.b - c.r * 0.6) * 0.30 * sin(n.x * 150.0 + t * 1.4 + 3.0 * sin(n.y * 120.0 - t * 0.9));
            c += m.b * vec3(0.30, 0.19, 0.05) * (0.15 + 0.5 * sin(t * (0.6 + rw_grao(vec2(k, 1.0))) + rw_grao(vec2(k, 2.0)) * 9.0));
            gl_FragColor = vec4(c, 1.0) * smoothstep(0.0, 0.04, max(m.r, max(m.g, m.b)));""",
        # As luzes acendem do rack mais perto para o do fundo e depois piscam cada uma no seu tempo.
        "servidores": """
            vec2 n = p / vec2(1600.0, 900.0);
            vec3 c = texture2D(tex0, rw_na_arte(n, u_rw_corte)).rgb;
            float m = texture2D(tex1, n).b, dela = step(0.148, n.x) * step(n.x, 0.212);
            // No contraplano o computador antigo está no móvel da frente.
            // Os LEDs verdes e azuis destacam-se do aço pela saturação.
            if (u_rw_corte.y == 1.) {
                dela = 0.;
                float rack = step(p.y, 850. - p.x * .64) * step(106. + p.x * 1.18, p.y);
                rack += step(446. + p.y * .055, p.x) * step(453. - p.x * .19, p.y);
                float led = max(c.g - max(c.r, c.b), c.b - c.r - .26);
                m = rack * smoothstep(.035, .15, led) * smoothstep(.25, .46, max(c.b, c.g));
            }
            vec2 q = floor(n * vec2(120.0, 68.0));
            float r = rw_grao(q), on = mix(step(0.28, fract(r * 7.0 + u_rw_tempo * (0.18 + r * 0.5))), 0.5 + 0.5 * sin(u_rw_tempo * 1.25), dela);
            on = mix(on, 1., u_rw_acento * step(.62, r) * (1. - dela));
            float longe = 1.0 - abs(n.x - 0.5) * 2.0;
            on *= smoothstep(0.0, 0.4, u_rw_desde - 0.4 - longe * 2.2 - 0.5 * step(0.5, n.x));
            c = mix(c * (0.25 + on * 1.15), vec3(1.0, 0.62, 0.14) * (0.35 + on * 0.9), dela);
            gl_FragColor = vec4(c, 1.0) * m;""",
        # O incidente (co_16b): parte dos LEDs fica vermelha, e a luz bate nos racks e no piso. gesto.x = pulso;
        # pano = quanto o vermelho soma e quanto a sala escurece. O desenho continua por baixo, e os outros LEDs, piscando.
        "alerta": """
            vec2 n = p / vec2(1600.0, 900.0);
            vec3 c = texture2D(tex0, rw_na_arte(n, u_rw_corte)).rgb;
            float m = texture2D(tex1, n).b, pulso = u_rw_gesto.x;
            // Grupos do tamanho de um equipamento, para não partir um LED em duas cores.
            float vermelho = m * step(rw_grao(floor((p + vec2(20.0, 60.0)) / vec2(70.0, 72.0))), 0.45);
            // Ficam como estão o equipamento antigo, âmbar, e os cabos do alto, que a máscara também marca.
            vermelho *= 1.0 - step(0.148, n.x) * step(n.x, 0.212);
            vermelho *= 1.0 - step(520.0, p.x) * step(p.x, 1095.0) * step(p.y, 315.0);
            float esq = 1.0 - smoothstep(560.0, 690.0, p.x), dir = smoothstep(930.0, 1060.0, p.x);
            float perto = abs(n.x - 0.5) * 2.0;
            float rack = (esq + 0.62 * dir) * smoothstep(40.0, 330.0, p.y + perto * 260.0) * (0.45 + 0.55 * perto);
            // O piso começa no pé dos racks; a mesa e a cadeira ficam de fora.
            float chao = smoothstep(557.0, 640.0, p.y) * smoothstep(0.0, 70.0, p.x - 651.0 + (p.y - 557.0) * 1.24)
                * (1.0 - smoothstep(1000.0, 1100.0, p.x));
            float desce = max(p.y - 557.0, 0.0), lado = (p.x - 651.0 + desce * 0.62) / (90.0 + desce * 0.45), faixa = exp(-lado * lado);
            float luz = rack * (1.0 - chao) + chao * (0.22 + 0.50 * faixa);
            float claro = dot(c, vec3(0.30, 0.59, 0.11));
            vec3 soma = vec3(0.62, 0.085, 0.06) * luz * (0.10 + claro) * (0.10 + 0.90 * pulso) * u_rw_pano.x;
            vec3 led = vec3(1.0, 0.17, 0.12) * (0.42 + 0.58 * pulso);
            // Onde o vermelho bate, o azul recua: sem isto a parede clara ficaria rosa.
            float escuro = min(0.6, u_rw_pano.y + 0.34 * luz * pulso * u_rw_pano.x) * (1.0 - m);
            gl_FragColor = vec4(mix(soma, led, vermelho), mix(escuro, 1.0, vermelho));""",
        # Ônibus parado na chuva: quem anda é a água no vidro. O passageiro, o banco e o caixilho ficam de fora.
        "chuva": """
            vec2 n = p / vec2(1600.0, 900.0);
            vec3 m = texture2D(tex1, n).rgb;
            float t = u_rw_tempo, v = smoothstep(0.55, 0.95, m.g) * (1.0 - smoothstep(0.1, 0.5, m.r));
            vec3 a = rw_gota(n, 11.0, 0.075, t) + rw_gota(n + vec2(0.37, 0.2), 17.0, 0.05, t) + rw_gota(n + vec2(0.11, 0.6), 24.0, 0.034, t) * 0.7;
            vec3 c = texture2D(tex0, rw_na_arte(n - a.xy * v, u_rw_corte)).rgb;
            c = c * (1.0 + m.b * 0.35 * sin(t * 0.8 + floor(n.x * 9.0) * 2.0)) + a.z * vec3(0.9, 0.95, 1.0);
            gl_FragColor = vec4(c, 1.0) * v;""",
        # Papel picado: cai uma vez, por trás de quem está na foto. tex0 = onde ele pode passar.
        "confete": """
            vec4 s = vec4(0.0);
            for (int i = 0; i < 9; i++) {
                float k = float(i), c = floor(p.x / 66.0) + mod(k, 3.0) - 1.0, j = floor(k / 3.0) + c * 7.0;
                float r = rw_grao(vec2(c + 0.5, j + 0.5)), f = rw_grao(vec2(j, c)) * 6.28, y = -20.0 - fract(r * 13.0) * 700.0 + (170.0 + fract(r * 29.0) * 120.0) * u_rw_desde;
                vec2 d = p - vec2((c + r) * 66.0 + sin(u_rw_desde * 2.0 + f) * 14.0, y);
                float g = u_rw_desde * 2.0 + f, lado = 9.0 + fract(r * 7.0) * 8.0;
                d = vec2(d.x * cos(g) + d.y * sin(g), d.y * cos(g) - d.x * sin(g));
                vec2 meia = vec2(lado, lado * (abs(cos(u_rw_desde * 3.0 + f)) * 0.55 + 0.1)) * 0.5;
                float a = clamp(meia.x - abs(d.x) + 0.5, 0.0, 1.0) * clamp(meia.y - abs(d.y) + 0.5, 0.0, 1.0), h = fract(r * 5.0) * 5.0;
                vec3 cor = h < 1.0 ? vec3(0.96, 0.62, 0.78) : h < 2.0 ? vec3(0.47, 0.70, 0.96) : h < 3.0 ? vec3(1.0, 0.83, 0.37) : h < 4.0 ? vec3(1.0, 0.54, 0.36) : vec3(0.79, 0.95, 0.48);
                s = mix(s, vec4(cor * 0.92, 1.0), a);
            }
            gl_FragColor = s * texture2D(tex0, v_tex_coord).r;""",
        # Poeira na faixa de sol, no ar de quem olha.
        "poeira": """
            vec2 q = vec2(p.x, p.y + 5.0 * sin(u_rw_tempo * 0.5 + floor(p.x / 142.0)));
            float linha = floor(q.y / 142.0), r0 = rw_grao(vec2(linha, 4.7)) ;
            q.x -= u_rw_tempo * (4.0 + 7.0 * r0) - r0 * 900.0;
            vec2 cel = vec2(mod(floor(q.x / 142.0), 97.0), linha), g = vec2(rw_grao(cel + 0.3), rw_grao(cel + 6.1));
            float raio = 1.0 + 1.9 * fract(g.x * 9.0), a = 1.0 - smoothstep(raio * 0.6, raio * 1.3, length(q - (floor(q / 142.0) + 0.1 + 0.8 * g) * 142.0));
            a *= max(0.0, sin((p.x + p.y * 1.7) / 170.0)) * (0.5 + 0.5 * sin(u_rw_tempo * 0.8 + g.y * 6.0));
            gl_FragColor = vec4(1.0, 0.94, 0.78, 1.0) * a * u_rw_pano.x;""",
        # Momentos de história (M03): cada um acontece uma vez. gesto = segundos desde que a cena o pediu, ou -1.
        # A palmeira de perto sai devagar; o Pão de Açúcar fica. tex0 = o que havia atrás dela; tex1 = ela; tex2 = o vidro.
        "palmeira": """
            vec4 k = texture2D(tex1, v_tex_coord + vec2(0.0469 * smoothstep(0.3, 3.3, u_rw_desde), 0.0));
            gl_FragColor = vec4(texture2D(tex0, v_tex_coord).rgb * (1.0 - k.a) + k.rgb, 1.0) * texture2D(tex2, v_tex_coord).r;""",
        # As duas cabines do Pão de Açúcar no cabo que a arte já tem. boca e feixe = as duas vias; pano.x = 1 com a luz acesa.
        "bondinho": """
            float noite = u_rw_pano.x;
            vec4 c = rw_cabine(p, u_rw_boca, 1.0 - u_rw_vapor.x, u_rw_vapor.y, u_rw_vapor.z, noite);
            gl_FragColor = rw_sobre(c, rw_cabine(p, u_rw_feixe, u_rw_vapor.x, u_rw_vapor.y, u_rw_vapor.z, noite));""",
        # Gota no piso molhado: dois anéis em perspectiva.
        "gota": """
            float r = length((p - u_rw_boca.xy) * vec2(1.0, 2.9)), a = 0.0;
            for (int i = 0; i < 2; i++) {
                float u = (u_rw_desde - 0.8 - float(i) * 0.35) / 1.6, d = (r - mix(2.0, 26.0 - float(i) * 9.0, u)) / 1.7;
                a += step(0.0, u) * step(u, 1.0) * (1.0 - u) * exp(-d * d);
            }
            gl_FragColor = vec4(0.80, 0.86, 0.95, 1.0) * a * 0.42;""",
        # A festa perde luz enquanto a conversa baixa na mureta, e a ganha de volta.
        "penumbra": "gl_FragColor = vec4(0.0, 0.0, 0.0, 0.16) * texture2D(tex0, v_tex_coord).r * smoothstep(0.0, 2.0, u_rw_gesto.x) * (1.0 - smoothstep(0.0, 1.0, u_rw_gesto.y));",
        # O sol recua no piso. tex0 = onde ele bate.
        "sol_recua": """
            float s = texture2D(tex0, v_tex_coord).r, d = 12.0 * smoothstep(0.0, 1.0, u_rw_gesto.x);
            gl_FragColor = vec4(0.10, 0.07, 0.16, 1.0) * 0.30 * clamp(s - texture2D(tex0, v_tex_coord - vec2(d, 0.0) / u_rw_onde.zw).r, 0.0, 1.0);""",
        # O equipamento antigo da sala de servidores: dois LEDs que se revezam e o brilho das grades, que respira.
        # gesto = "bateu": os dois piscam juntos três vezes.
        "rack": """
            float t = u_rw_tempo, junto = step(0.0, u_rw_gesto.x) * step(u_rw_gesto.x, 2.4), pisca = step(0.0, sin(u_rw_gesto.x * 7.85));
            float a = 1.0 - smoothstep(6.0, 8.5, length(p - u_rw_boca.xy)), b = 1.0 - smoothstep(6.0, 8.5, length(p - u_rw_boca.zw));
            float la = mix(step(0.0, sin(t * 1.7)), pisca, junto), lb = mix(step(0.0, -sin(t * 1.7)), pisca, junto);
            float ha = exp(-pow(length(p - u_rw_boca.xy) / 15.0, 2.0)) * la, hb = exp(-pow(length(p - u_rw_boca.zw) / 15.0, 2.0)) * lb;
            float quente = exp(-pow(length((p - vec2(1086.0, 378.0)) / vec2(62.0, 34.0)), 2.0)) + exp(-pow(length((p - vec2(1086.0, 698.0)) / vec2(56.0, 60.0)), 2.0));
            gl_FragColor = vec4(0.13, 0.17, 0.11, 1.0) * 0.8 * (a * (1.0 - la) + b * (1.0 - lb))
                + vec4(vec3(0.25, 0.55, 0.12) * (ha + hb) * (0.6 + junto * 0.5) + vec3(0.30, 0.16, 0.03) * quente * (0.5 + 0.5 * sin(t * 0.9)), 0.0);""",
        # Fim de tarde: a claridade do céu anda devagar no vidro. tex0 = o vidro, sem os montantes.
        "vidraca": """
            float a = sin((p.x + p.y * 0.55) * 0.011 - u_rw_tempo * 0.24) * 0.5 + 0.5;
            gl_FragColor = vec4(vec3(1.0, 0.80, 0.58) * 0.17 * pow(a, 5.0) * texture2D(tex0, v_tex_coord).r, 0.0);""",
        # Um reflexo corre no vidro do celular.
        "reflexo": """
            float u = (u_rw_desde - 0.6) / 0.8, x = p.x - u_rw_boca.x + (p.y - u_rw_boca.y) * 0.35 - mix(-30.0, 30.0, u);
            gl_FragColor = vec4(1.0) * 0.20 * exp(-x * x / 256.0) * smoothstep(0.0, 0.2, u) * (1.0 - smoothstep(0.7, 1.0, u));""",
    }
    # Versão leve, no navegador: sem as gotas miúdas, com dois terços do papel picado e metade da poeira.
    if renpy.variant("web"):
        for _rw_efeito, _rw_tudo, _rw_leve in (("chuva", " + rw_gota(n + vec2(0.11, 0.6), 24.0, 0.034, t) * 0.7", ""),
                                               ("confete", "i < 9", "i < 6"), ("poeira", "142.0", "200.0")):
            RW_VIVO_EFEITOS[_rw_efeito] = RW_VIVO_EFEITOS[_rw_efeito].replace(_rw_tudo, _rw_leve)
    for _rw_efeito, _rw_corpo in RW_VIVO_EFEITOS.items():
        renpy.register_shader("rw.vivo_" + _rw_efeito, private_uniforms=True, variables=RW_VIVO_VARIAVEIS, vertex_200="""
            // Pela posição: efeito sem imagem própria não recebe coordenada de textura.
            v_tex_coord = a_position.xy / u_model_size;
        """, fragment_functions=RW_VIVO_FUNCOES + (RW_BONDINHO if _rw_efeito == "bondinho" else ""), fragment_300="""
            vec2 p = u_rw_onde.xy + v_tex_coord * u_rw_onde.zw;
        """ + _rw_corpo)

# Depois de todas as imagens do jogo: o nome continua o mesmo e nenhuma cena muda.
init 900 python:
    for _rw_nome, _rw_arquivo in RW_VIVOS_FUNDOS.items():
        # Parada, é a imagem que já estava com esse nome. As da cidade passeavam pelo quadro: ficam na ilustração.
        renpy.image("bg " + _rw_nome, RwVivo(_rw_arquivo,
            None if _rw_nome.startswith("cidade_") else renpy.get_registered_image("bg " + _rw_nome)))
    for _rw_rota in ("saude", "startup", "corporativo"):
        _rw_nome = "final_equipe_" + _rw_rota
        renpy.image("cg_" + _rw_nome, RwVivo(CGS[_rw_nome]["arquivo"], cg_cobrir(CGS[_rw_nome]["arquivo"])))
    renpy.image("cg_j1_chuva", RwVivo(CGS["j1_chuva"]["arquivo"], cg_cobrir(CGS["j1_chuva"]["arquivo"])))
    renpy.image("cg_detalhe_celular", RwVivo("images/cgs/st_vinicius_palco.png",
        Transform("images/cgs/st_vinicius_palco.png", crop=(826, 303, 543, 305), xysize=(1920, 1080))))
