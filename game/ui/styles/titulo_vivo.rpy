# titulo_vivo.rpy
# -------------------------------
# TELA DE TÍTULO: a varanda se mexe, e cada opção acende um objeto da mesa
# -------------------------------
# A pintura não muda. Os recortes e as máscaras são feitos por tools/arte/titulo.py, nas medidas dela (1672 x 941).
# Sem movimento fica a pintura inteira, e o foco só troca a luz.

# O objeto de cada opção, pelo id do botão em navegacao_itens.
# onde e alcance: saída de tools/arte/titulo.py. ganho e soma: a luz dentro do objeto. tempo: segundos até ela chegar à borda.
define TITULO_OBJETOS = {
    "nav_comecar": dict(nome="mapa", onde=(362, 523, 589, 418), origem=(504, 868, 463), ganho=1.0, soma=(.10, .065, .01), tempo=1.25, papel=(.86, .80, .67), linha=1.),
    "nav_carregar": dict(nome="caderno", onde=(799, 507, 555, 332), origem=(911, 665, 447), ganho=1.02, soma=(.025, .01, -.02), tempo=1.15, papel=(.99, .90, .76), linha=.2),
    "nav_preferencias": dict(nome="notebook", onde=(1232, 280, 377, 287), origem=(1290, 480, 340), ganho=1.04, soma=(.09, .08, .05), tempo=.55),
    "nav_finais": dict(nome="esbocos", onde=(1261, 556, 411, 227), origem=(1310, 620, 381), ganho=1.03, soma=(.025, .01, -.02), tempo=.8),
    "nav_sobre": dict(nome="livros", onde=(755, 425, 373, 199), origem=(870, 540, 257), ganho=1.34, soma=(.12, .08, .01), tempo=.45),
    "nav_ajuda": dict(nome="celular", onde=(1352, 458, 195, 190), origem=(1420, 590, 151), ganho=1.0, soma=(.62, .54, .40), tempo=.4),
    "nav_sair": dict(nome="mochila", onde=(222, 501, 298, 411), origem=(385, 660, 256), ganho=1.38, soma=(.12, .075, .02), tempo=.5),
}
# No navegador a coluna recua para o botão da página e entra na mochila: o véu de lá é o largo, como no toque.
define TITULO_VEU = "gui/titulo/veu_toque.webp" if renpy.variant("touch") or renpy.variant("web") else "gui/titulo/veu.webp"
define TITULO_ENTRA = .3
define TITULO_SAI = .6
# Quanto o resto do quadro recua, e quanto espera para voltar: passar depressa pela lista não faz a tela piscar.
define TITULO_RECUA = .20
define TITULO_ESPERA = .2
# No toque, quanto a opção fica marcada antes de a tela trocar.
define TITULO_TOQUE = .15

# Recorte na pintura (x, y), até onde vai para cada lado, segundos de uma ponta à outra.
define TITULO_BARCOS = [
    ("vela1", 1382, 164, -26, 22, 170), ("vela2", 1540, 164, -14, 20, 190), ("vela3", 1274, 212, -16, 7, 120),
    ("vela4", 1120, 260, -5, 24, 130), ("barca", 1138, 278, -6, 76, 105), ("vela5", 1244, 307, -18, 14, 120)]

init 3 python:
    class TituloVida(python_object):
        """Relógio da varanda, fora do save: voltar das Preferências não devolve os barcos ao começo."""
        inicio = None
        # Os testes prendem o instante aqui.
        preso = None
        # O traço dourado só se desenha na primeira vez que o menu aparece, não a cada volta de um submenu.
        desenhado = False
        # (opção, ação) do dedo que acabou de soltar; a tela abre a ação em seguida.
        toque = None

        def agora(self):
            if self.preso is not None:
                return self.preso
            if self.inicio is None:
                self.inicio = renpy.display.core.get_time()
            return renpy.display.core.get_time() - self.inicio

        def recomeca(self):
            self.desenhado, self.toque = False, None

    titulo_vida = TituloVida()
    config.start_callbacks.append(titulo_vida.recomeca)

    def titulo_foco():
        """A opção em que o mouse, o teclado, o controle ou o dedo está."""
        if titulo_vida.toque:
            return titulo_vida.toque[0]
        quem = renpy.display.focus.get_focused()
        if quem is None or not renpy.get_screen("main_menu"):
            return None
        # O id de um textbutton é o da letra, que fica dentro do botão.
        return next((i for i in TITULO_OBJETOS if renpy.get_widget("main_menu", i) in (quem, getattr(quem, "child", quem))), None)

    def titulo_avisa():
        """O foco entrou numa opção ou saiu dela. Com a varanda parada, só isto pede outro desenho."""
        renpy.redraw(titulo_varanda, 0)

    class TituloToque(Action, FieldEquality):
        """Ao soltar o dedo o motor já tira o foco: a opção fica escolhida por um instante, e só então a ação acontece."""
        identity_fields = ["acao"]
        equality_fields = ["quem"]

        def __init__(self, quem, acao):
            self.quem, self.acao, self.alt = quem, acao, getattr(acao, "alt", None)

        def __call__(self):
            if not renpy.get_screen("main_menu"):
                return renpy.run(self.acao)
            if not titulo_vida.toque:
                titulo_vida.toque = (self.quem, self.acao)
                renpy.restart_interaction()

        def get_selected(self):
            return titulo_vida.toque[0] == self.quem if titulo_vida.toque else renpy.is_selected(self.acao)

        def get_sensitive(self):
            return renpy.is_sensitive(self.acao)

    def titulo_acao(quem, acao):
        return TituloToque(quem, acao) if main_menu and renpy.variant("touch") else acao

    def titulo_abre():
        acao = titulo_vida.toque and titulo_vida.toque[1]
        titulo_vida.toque = None
        return renpy.run(acao)

    # Quantas unidades do jogo o botão ≡ cobre a partir da borda esquerda do quadro, contando a área segura.
    # Em pé o botão sobe para fora do quadro e não cobre nada. Ao girar o aparelho, a página pede outra medida.
    TITULO_PAGINA = """(function () {
        if (!window.rwTituloOuve) {
            let espera = 0;
            window.rwTituloOuve = () => { clearTimeout(espera); espera = setTimeout(() => renpy_exec("renpy.store.titulo_pagina_mudou()"), 200); };
            window.addEventListener('resize', window.rwTituloOuve);
        }
        const botao = document.getElementById('ContextButton'), canvas = document.getElementById('canvas');
        if (!botao || !canvas) return 0;
        const b = botao.getBoundingClientRect(), c = canvas.getBoundingClientRect();
        const w = Math.min(c.width, c.height * 16 / 9), h = w * 9 / 16, x = c.left + (c.width - w) / 2, y = c.top + (c.height - h) / 2;
        if (!w || !b.width || b.bottom <= y || b.top >= y + h) return 0;
        return Math.max(0, Math.ceil((b.right - x) * 1920 / w));
    })()"""

    def titulo_pagina_mudou():
        if renpy.get_screen("main_menu"):
            renpy.restart_interaction()

    def titulo_botao_pagina():
        if not renpy.emscripten:
            return 0
        import emscripten
        return emscripten.run_script_int(TITULO_PAGINA)

    def titulo_margem():
        """Onde começa a coluna das opções."""
        return max(120 if renpy.variant("web") and renpy.variant("touch") else 46, titulo_botao_pagina() + 4)

    def titulo_orelhas(tempo):
        """Ângulo de cada orelha. A cada 9 a 15 segundos uma delas dá dois toques rápidos."""
        n, s = divmod(tempo, 12.0)
        sorte = math.sin(n * 12.9898 + 4.1) * 43758.5453 % 1
        s = (s - 2 - 6 * sorte) / .62
        giro = .36 * abs(math.sin(2 * math.pi * s)) * (1 - .45 * s) if 0 < s < 1 else 0.
        return (-.7 * giro, 0.) if sorte > .62 else (0., giro)

    def titulo_barco(tempo, antes, depois, leva):
        """Quanto o barco andou e para que lado está: 1 como na pintura, -1 de volta. Vira devagar em cada ponta."""
        vira = 7.0
        volta = 2 * (leva + vira)
        w = (tempo - antes * leva / (depois - antes)) % volta
        ida = w < leva + vira
        w = w if ida else w - leva - vira
        andou, lado = min(1., w / leva), math.cos(math.pi * rw_liso((w - leva) / vira))
        return (antes + (depois - antes) * andou, lado) if ida else (depois - (depois - antes) * andou, -lado)

    class RwTitulo(renpy.Displayable):
        """A pintura inteira, do tamanho da tela."""
        def __init__(self, arte, **properties):
            super(RwTitulo, self).__init__(**properties)
            self.arte = Image(arte)
            self.parado = Transform(arte, fit="cover", xysize=(config.screen_width, config.screen_height), align=(.5, .5))
            self.modelo, self.focos, self.luzes, self.aceso, self.visto, self.anda = None, {}, {}, None, None, False
            self.escuro, self.solto = 0., 0.
            self.mascaras = [Image("gui/titulo/%s.webp" % f) for f in ("mexe", "longe", "agua_limpa", "manchas")]
            self.barcos = {b[0]: Image("gui/titulo/%s.webp" % b[0]) for b in TITULO_BARCOS}
            self.luz = {quem: [Image("gui/titulo/%s_%s.webp" % (f, d["nome"])) for f in (("luz", "risco") if "papel" in d else ("luz", "luz"))]
                for quem, d in TITULO_OBJETOS.items()}

        def visit(self):
            # Parada, a tela não carrega o que só serve ao movimento.
            move = self.mascaras + list(self.barcos.values()) if im_animacoes_ligadas() and RW_MOVIMENTO_PROGRAMAS.get("rw.titulo", True) else []
            return [self.parado, self.arte] + move + [i for par in self.luz.values() for i in par]

        def per_interact(self):
            # A tela acabou de chegar, ou uma preferência mudou: o primeiro desenho confere de novo.
            renpy.redraw(self, 0)

        def acende(self, anda):
            """Passa o tempo na luz de cada objeto: {id: [até onde a luz chegou, força]}."""
            agora = titulo_vida.agora()
            passo = max(0., min(.1, agora - (agora if self.visto is None else self.visto)))
            self.visto, self.aceso = agora, titulo_foco()
            if self.aceso:
                self.luzes.setdefault(self.aceso, [0., 0.])
            self.solto = 0. if self.aceso else self.solto + passo
            if not anda:
                self.escuro = float(bool(self.aceso))
            elif self.aceso:
                self.escuro = min(1., self.escuro + passo / TITULO_ENTRA)
            elif self.solto > TITULO_ESPERA:
                self.escuro = max(0., self.escuro - passo / TITULO_ENTRA)
            for quem, luz in list(self.luzes.items()):
                foco = quem == self.aceso
                if not anda:
                    luz[:] = [1., float(foco)]
                elif foco:
                    luz[:] = [min(1., luz[0] + passo / TITULO_OBJETOS[quem]["tempo"]), min(1., luz[1] + passo / TITULO_ENTRA)]
                else:
                    luz[1] -= passo / TITULO_SAI
                if luz[1] <= 0. and not foco:
                    del self.luzes[quem]

        def render(self, width, height, st, at):
            largura, altura = config.screen_width, config.screen_height
            anda = self.anda = bool(im_animacoes_ligadas()) and rw_movimento_programa("rw.titulo")
            rv = renpy.Render(largura, altura)
            self.acende(anda)
            escala = largura / 1672.
            tempo = titulo_vida.agora()
            if anda:
                if self.modelo is None:
                    self.modelo = Model(size=(largura, altura)).shader("rw.titulo").texture(self.arte)
                    for figura in self.mascaras:
                        self.modelo.texture(figura)
                self.modelo.uniform("u_rw_tempo", tempo % RW_MOVIMENTO_CICLO).uniform("u_ti_orelhas", titulo_orelhas(tempo))
                rv.blit(self.modelo.render(largura, altura, 0, 0), (0, 0))
                for barco in TITULO_BARCOS:
                    self.navega(rv, tempo, escala, *barco)
            else:
                rv.blit(renpy.render(self.parado, largura, altura, st, at), (0, 0))
            # Sem o programa da luz nada se acende, e então o resto também não recua: a marca fica só na opção.
            if (self.luzes or self.escuro) and rw_movimento_programa("rw.titulo_luz"):
                self.ilumina(rv, escala)
            if anda:
                renpy.redraw(self, 0)
            return rv

        def navega(self, rv, tempo, escala, nome, x, y, antes, depois, leva):
            desenho = renpy.render(self.barcos[nome], 200, 200, 0, 0)
            w, h = desenho.get_size()
            dx, lado = titulo_barco(tempo, antes, depois, leva)
            lado = math.copysign(max(.12, abs(lado)), lado)
            sobe = .45 * math.sin(tempo * 1.1 + x)
            # O recorte tem dois pixels para cada um da pintura.
            peca = ar_gira(desenho, (w / 2., h / 2.), lado * escala / 2, 0., 0., escala / 2)
            rv.subpixel_blit(peca, ((x + w / 4. + dx) * escala, (y + h / 4. + sobe) * escala))

        def ilumina(self, rv, escala):
            # O resto do quadro recua um pouco: sem isso, papel claro aceso sobre papel claro não se vê.
            sombra = renpy.render(Solid("#03141a"), rv.width, rv.height, 0, 0)
            escuro = renpy.Render(rv.width, rv.height)
            escuro.blit(sombra, (0, 0))
            escuro.add_shader("renpy.alpha")
            escuro.add_uniform("u_renpy_alpha", TITULO_RECUA * rw_liso(self.escuro))
            escuro.add_uniform("u_renpy_over", 1.0)
            rv.blit(escuro, (0, 0))
            for quem, (abre, forca) in self.luzes.items():
                d = TITULO_OBJETOS[quem]
                x, y, w, h = d["onde"]
                tam = int(w * escala + .5), int(h * escala + .5)
                if quem not in self.focos:
                    m = Model(size=tam).shader("rw.titulo_luz").texture(self.arte)
                    m.texture(self.luz[quem][0]).texture(self.luz[quem][1])
                    m.uniform("u_rw_onde", tuple(map(float, d["onde"]))).uniform("u_ti_origem", tuple(map(float, d["origem"])))
                    m.uniform("u_ti_soma", d["soma"] + (d["ganho"],)).uniform("u_ti_papel", d.get("papel", (0., 0., 0.)) + (d.get("linha", 0.),))
                    self.focos[quem] = m
                self.focos[quem].uniform("u_ti_luz", (float(abre), float(rw_liso(forca))))
                rv.subpixel_blit(self.focos[quem].render(tam[0], tam[1], 0, 0), (x * escala, y * escala))

    class RwLetreiro(renpy.Displayable):
        """O nome do jogo: letras creme sob o mesmo sol da parede, e o traço dourado que se desenha na entrada."""
        TAM = (600, 169)

        def __init__(self, x, y, **properties):
            super(RwLetreiro, self).__init__(**properties)
            self.lugar, self.modelos, self.desde = (x, y), None, -9.

            self.figuras = [Image("gui/titulo/%s.webp" % f) for f in ("traco", "nome")]
            self.manchas = Image("gui/titulo/manchas.webp")

        def visit(self):
            return self.figuras + ([self.manchas] if im_animacoes_ligadas() and RW_MOVIMENTO_PROGRAMAS.get("rw.titulo_nome", True) else [])

        def per_interact(self):
            renpy.redraw(self, 0)

        def render(self, width, height, st, at):
            largura, altura = self.TAM
            rv = renpy.Render(largura, altura)
            if not im_animacoes_ligadas() or not rw_movimento_programa("rw.titulo_nome"):
                titulo_vida.desenhado = True
                for figura in self.figuras:
                    rv.blit(renpy.render(Transform(figura, xysize=self.TAM), largura, altura, 0, 0), (0, 0))
                return rv
            if not titulo_vida.desenhado:
                self.desde, titulo_vida.desenhado = titulo_vida.agora(), True
            if self.modelos is None:
                k = 1672. / config.screen_width
                self.modelos = [Model(size=self.TAM).shader("rw.titulo_nome").texture(f).texture(
                    self.manchas).uniform("u_rw_onde", (self.lugar[0] * k, self.lugar[1] * k, largura * k, altura * k))
                    for f in self.figuras]
            for i, modelo in enumerate(self.modelos):
                modelo.uniform("u_rw_tempo", titulo_vida.agora() % RW_MOVIMENTO_CICLO)
                modelo.uniform("u_ti_traco", 2. if i else .20 + .70 * rw_liso((titulo_vida.agora() - self.desde - .45) / .95))
                rv.blit(modelo.render(largura, altura, 0, 0), (0, 0))
            renpy.redraw(self, 0)
            return rv

    TITULO_VARIAVEIS = """
        uniform sampler2D tex0;
        uniform sampler2D tex1;
        uniform sampler2D tex2;
        uniform sampler2D tex3;
        uniform sampler2D tex4;
        uniform float u_rw_tempo;
        uniform vec2 u_ti_orelhas;
        uniform vec4 u_rw_onde;
        uniform vec3 u_ti_origem;
        uniform vec4 u_ti_soma;
        uniform vec4 u_ti_papel;
        uniform vec2 u_ti_luz;
        uniform float u_ti_traco;
        uniform vec2 u_model_size;
        attribute vec4 a_position;
        varying vec2 v_tex_coord;
    """
    TITULO_VERTICE = "v_tex_coord = a_position.xy / u_model_size;"
    # A copa que filtra o sol é uma só: parede, mesa e letreiro leem daqui.
    TITULO_SOL = RW_VIVO_FUNCOES + """
        vec2 ti_copa(vec2 p, float t) {
            float g = rw_vento1(p.x, t);
            return vec2(6.5 * sin(t * 0.53 + p.y * 0.004) + 3.0 * sin(t * 1.27 + p.y * 0.011) + 5.0 * g,
                3.6 * sin(t * 0.41 + p.x * 0.005) + 1.6 * sin(t * 1.09 + p.x * 0.012));
        }
        float ti_mancha(vec2 p, vec2 o, float t, sampler2D folhas) {
            // Duas camadas de folha, uma mais longe: a luz passa onde as duas deixam.
            float a = texture2D(folhas, fract((p - o * 1.6) / 384.0), -12.0).r;
            float b = texture2D(folhas, fract((p * 0.71 - o * 0.8 + vec2(140.0 + 9.0 * sin(t * 0.23), 60.0)) / 384.0), -12.0).r;
            return max(a, 0.8 * b) * (0.72 + 0.28 * sin(t * 0.37 + p.x * 0.008 + p.y * 0.005));
        }
    """
    renpy.register_shader("rw.titulo", private_uniforms=True, variables=TITULO_VARIAVEIS, vertex_200=TITULO_VERTICE,
        fragment_functions=TITULO_SOL + """
        vec2 ti_gira(vec2 p, vec2 base, vec2 ponta, float giro) {
            // Presa na cabeça, a orelha gira cada vez mais até a ponta. Devolve de onde ler.
            vec2 d = p - base, eixo = ponta - base;
            float comprida = length(eixo), sobe = dot(d, eixo) / comprida;
            float k = giro * smoothstep(0.0, comprida, sobe) * (1.0 - smoothstep(0.55 * comprida, 0.95 * comprida, length(d - eixo * 0.55)));
            return vec2(d.y, -d.x) * k;
        }
    """, fragment_300="""
        vec2 tam = vec2(1672.0, 941.0), p = v_tex_coord * tam, q = p;
        float t = u_rw_tempo, g = rw_vento1(p.x, t);
        vec3 m = texture2D(tex1, v_tex_coord).rgb, l = texture2D(tex2, v_tex_coord).rgb;
        float brilho = 1.0;
        if (m.r > 0.004) {
            float f = p.x * 0.013 + p.y * 0.021;
            vec2 d = vec2(0.45 * g + (0.35 + 0.55 * g) * sin(t * 1.15 + f) + 0.20 * (0.4 + g) * sin(t * 2.7 + p.y * 0.06 + p.x * 0.04),
                (0.12 + 0.28 * g) * sin(t * 1.5 + f * 1.4) + 0.10 * (0.4 + g) * sin(t * 3.1 + p.x * 0.07));
            q -= d * m.r * 6.0;
            brilho += min(m.r * 3.0, 1.0) * g * 0.10 * sin(p.x * 0.05 - t * 2.3 + p.y * 0.03);
        }
        if (p.x > 540.0 && p.x < 760.0 && p.y > 436.0 && p.y < 535.0) {
            // O gato: o lombo sobe e desce, a cabeça quase nada. A barriga no muro não sai do lugar.
            vec2 e = (p - vec2(622.0, 482.0)) / vec2(56.0, 34.0), c = (p - vec2(706.0, 492.0)) / vec2(30.0, 26.0);
            float ar = 0.5 + 0.5 * sin(t * 1.90 + 0.35 * sin(t * 1.90));
            q.y += (2.3 * ar * exp(-dot(e, e)) + 0.7 * ar * exp(-dot(c, c))) * (1.0 - smoothstep(492.0, 522.0, p.y));
            q += ti_gira(p, vec2(695.0, 476.0), vec2(695.5, 451.0), u_ti_orelhas.x) + ti_gira(p, vec2(725.0, 483.0), vec2(740.0, 468.0), u_ti_orelhas.y);
        }
        // A mancha de sol pintada desliza com a copa. Na madeira ela anda no rumo dos veios, e o desvio não aparece.
        float madeira = step(300.0, p.x) * step(548.0, p.y);
        if (m.b > 0.0) q -= ti_copa(p, t) * m.b * vec2(1.0, mix(1.0, 0.3, madeira));
        float z = clamp((p.y - 148.0) / 130.0, 0.35, 1.0);
        if (l.r > 0.01) q += vec2(sin(p.y * 0.9 / z + t * 1.3) * 1.1, sin(p.x * 0.05 / z + p.y * 0.35 + t * 1.1) * 0.8) * z * l.r;
        // Toda leitura de imagem fica fora dos "if": dentro deles a placa erra a resolução na beira e risca a tela.
        vec3 c = texture2D(tex0, q / tam, -12.0).rgb * brilho;
        vec2 u = (q - vec2(1108.0, 156.0)) / vec2(456.0, 186.0), copa = ti_copa(p, t);
        vec4 limpa = texture2D(tex3, clamp(u, 0.0, 1.0), -12.0);
        // Duas passadas da mesma nuvem se revezam: ela anda sempre para o mesmo lado e nunca salta.
        float ida = fract(t / 62.8318531), volta = fract(ida + 0.5);
        vec2 anda = vec2(30.0 * l.b, 0.0);
        vec3 nuvem = mix(texture2D(tex0, (p - anda * (ida - 0.5)) / tam, -12.0).rgb,
            texture2D(tex0, (p - anda * (volta - 0.5)) / tam, -12.0).rgb, abs(2.0 * ida - 1.0));
        float folhas = ti_mancha(p, copa, t, tex4), s = texture2D(tex1, q / tam, -12.0).g;
        if (l.r > 0.01) {
            // Sem os barcos pintados, que navegam por cima.
            if (u.x > 0.0 && u.y > 0.0 && u.x < 1.0 && u.y < 1.0) c = limpa.rgb + c * (1.0 - limpa.a);
            vec2 a = vec2(p.x / (24.0 * z), (p.y - 148.0) / (2.6 * z));
            c *= 1.0 + 0.20 * l.r * (rw_mancha(a + vec2(t * 0.30, -t * 0.34) + 40.0) - rw_mancha(a * vec2(0.63, 0.8) + vec2(90.0 - t * 0.22, 97.0 - t * 0.25)));
            // Faísca: um traço deitado que acende e some, cada um na sua hora. Mais deles na esteira do sol.
            vec2 b = vec2(p.x / (9.0 * z), (p.y - 148.0) / (3.2 * z)), i = floor(b), f = fract(b) - 0.5;
            float sorte = rw_grao(i + 0.5), pisca = pow(max(0.0, sin(t * (0.7 + floor(rw_grao(i + 11.5) * 110.0) * 0.01) + sorte * 44.0)), 16.0);
            c += vec3(1.0, 0.86, 0.58) * l.r * step(0.965 - 0.60 * l.g, sorte) * pisca * (1.0 - smoothstep(0.10, 0.46, length(f * vec2(1.0, 1.7)))) * (0.45 + 0.55 * l.g);
        }
        if (l.b > 0.01) c = nuvem;
        if (m.b > 0.0) {
            // Clareia onde uma folha abriu e escurece um pouco a mancha pintada quando outra passa na frente.
            vec3 ganho = mix(vec3(7.3, 1.75, 0.47), vec3(1.55, 1.15, 0.5), madeira);
            c *= 1.0 + m.b * (ganho * max(0.0, folhas * mix(0.20, 0.16, madeira) - s) - s * mix(0.30, 0.34, madeira) * (1.0 - folhas));
        }
        // As duas luminárias e o sol no horizonte.
        vec2 a = (p - vec2(604.5, 348.5)) / 26.0, b = (p - vec2(851.0, 303.0)) / 38.0, h = (p - vec2(1620.0, 92.0)) / vec2(120.0, 60.0);
        float luz = 0.74 + 0.24 * sin(t * 0.83) + 0.08 * sin(t * 3.1) + 0.04 * sin(t * 7.7);
        c += vec3(1.0, 0.74, 0.34) * (0.20 * luz * exp(-dot(a, a)) + 0.20 * luz * exp(-dot(b, b)) + 0.10 * (0.5 + 0.5 * sin(t * 0.47)) * exp(-dot(h, h)));
        gl_FragColor = vec4(clamp(c, 0.0, 1.0), 1.0);
    """)

    # tex1: r = o objeto, g = a luz que sobra em volta. tex2: r = quando a luz chega a cada ponto da linha, g = a linha, b = o brilho dela.
    renpy.register_shader("rw.titulo_luz", private_uniforms=True, variables=TITULO_VARIAVEIS, vertex_200=TITULO_VERTICE,
        fragment_functions=RW_VIVO_PRECISAO, fragment_300="""
        vec2 p = u_rw_onde.xy + v_tex_coord * u_rw_onde.zw;
        vec3 c = texture2D(tex0, p / vec2(1672.0, 941.0)).rgb, r = texture2D(tex2, v_tex_coord).rgb * step(0.01, u_ti_papel.a);
        vec2 m = texture2D(tex1, v_tex_coord).rg;
        float d = length(p - u_ti_origem.xy) / u_ti_origem.z, frente = u_ti_luz.x * 1.4 - d;
        float k = smoothstep(0.0, 0.4, frente) * u_ti_luz.y;
        float chegou = smoothstep(0.0, 0.03, u_ti_luz.x - r.r), ponta = (u_ti_luz.x - r.r) * 22.0;
        c = mix(c, u_ti_papel.rgb, 0.80 * r.g * (1.0 - chegou));
        vec3 quente = vec3(1.0, 0.76, 0.36);
        vec3 claro = c * u_ti_soma.a + u_ti_soma.rgb * (0.4 + 0.6 * c.g);
        // A linha já percorrida fica acesa, e a ponta corre na frente.
        claro = mix(claro, c * (1.0 + 0.25 * u_ti_papel.a) + quente * 0.16 * u_ti_papel.a, r.g * chegou);
        claro += quente * (0.24 * u_ti_papel.a * r.b * (1.0 - r.g) * chegou + (0.35 + 0.5 * u_ti_papel.a) * r.b * exp(-ponta * ponta) * (1.0 - smoothstep(0.96, 1.0, u_ti_luz.x)));
        // Uma beira mais quente abre caminho do objeto para fora.
        claro += quente * 0.16 * smoothstep(0.0, 0.25, frente) * (1.0 - smoothstep(0.25, 0.6, frente));
        vec3 volta = (c * 1.5 + 0.10) * quente * m.g * (1.0 - m.r) * 1.05;
        gl_FragColor = vec4(min(claro, vec3(1.0)) * m.r * k + volta * k, m.r * k);
    """)

    renpy.register_shader("rw.titulo_nome", private_uniforms=True, variables=TITULO_VARIAVEIS, vertex_200=TITULO_VERTICE,
        fragment_functions=TITULO_SOL, fragment_300="""
        vec2 p = u_rw_onde.xy + v_tex_coord * u_rw_onde.zw;
        float t = u_rw_tempo, sol = smoothstep(0.05, 0.75, ti_mancha(p, ti_copa(p, t), t, tex1));
        vec4 c = texture2D(tex0, v_tex_coord) * (1.0 - smoothstep(u_ti_traco - 0.03, u_ti_traco, v_tex_coord.x));
        // Na sombra a tinta esfria um pouco; no sol ela volta à cor da capa.
        gl_FragColor = vec4(min(c.rgb * mix(vec3(0.90, 0.91, 0.91), vec3(1.05, 1.02, 0.97), sol), vec3(c.a)), c.a);
    """)

    # Um de cada: a tela é refeita a cada foco, e a luz e o traço continuam de onde estavam.
    titulo_varanda = RwTitulo(gui.main_menu_background)
    titulo_letreiro = RwLetreiro(48, 50)
