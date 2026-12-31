# atelie.rpy
# -------------------------------
# O ATELIÊ: PINTAR POR CIMA DO TRAÇO DE JOICE
# -------------------------------
# Cada versão guarda só a lista de gestos (balde, pincel, borracha) e os ajustes. A imagem é
# refeita a partir deles, então o save fica pequeno e desfazer é tirar o último gesto.
# As duas camadas de cor são pintadas em memória; um shader junta traço, camadas e filtros.
# O desenho original nunca é alterado. As máscaras saem de tools/portfolio/areas.py.

init -2 python:
    import math
    import pygame

    ATELIE_ARTE = "images/evolucao/portfolio/atelie/"
    ATELIE_LARGURA = 600
    ATELIE_LIMITE = 150
    # A cada tantos gestos o papel guarda uma cópia, para desfazer sem repintar tudo.
    ATELIE_MARCO = 10

    # (nome, altura, ((área, como se lê), ...)) na ordem dos números do mapa.
    ATELIE_OBRAS = {
        "bruxa_lua": (_("Bruxa na lua"), 865, (("ceu", _("céu")), ("lua", _("lua")), ("vassoura", _("vassoura")), ("saia", _("saia")),
            ("cabelo", _("cabelo")), ("pele", _("pele")), ("meias", _("meias")), ("sapatos", _("sapatos")), ("roupa", _("roupa")),
            ("luvas", _("luvas")), ("chapeu", _("chapéu")), ("fita", _("fita do chapéu")))),
        "moda_colete": (_("Croqui de colete"), 923, (("fundo", _("fundo")), ("botas", _("botas")), ("pele", _("pele")), ("cabelo", _("cabelo")),
            ("oculos", _("óculos")), ("camisa", _("camisa")), ("saia", _("saia")), ("colete", _("colete")))),
        "moda_jaqueta": (_("Croqui de jaqueta"), 958, (("fundo", _("fundo")), ("sapatos", _("sapatos")), ("cabelo", _("cabelo")), ("pele", _("pele")),
            ("blusa", _("blusa")), ("saia", _("saia")), ("cinto", _("cinto")), ("jaqueta", _("jaqueta")))),
        "tulipas_processo": (_("Tulipas em andamento"), 866, (("fundo", _("fundo")), ("hastes", _("hastes")), ("tulipa", _("tulipa")),
            ("pontas", _("pontas do laço")), ("laco", _("laço")))),
    }
    ATELIE_TINTAS = (("vermelho", _("vermelho"), "#c8202f"), ("amarelo", _("amarelo"), "#f4bd14"), ("azul", _("azul"), "#1f55b0"),
                     ("rosa", _("rosa"), "#dc5088"), ("ocre", _("ocre"), "#b5742a"), ("branco", _("branco"), "#ffffff"), ("preto", _("preto"), "#1d1a22"))
    ATELIE_MESCLAS = ("normal", "multiplicar", "tela", "sobrepor")
    ATELIE_FILTROS = ("nada", "duotone", "sepia", "traco", "pixel")

    def atelie_rgb(cor):
        return tuple(int(cor[i:i + 2], 16) for i in (1, 3, 5))

    def atelie_hex(rgb):
        return "#%02x%02x%02x" % tuple(int(max(0, min(255, round(v)))) for v in rgb)

    def atelie_mistura(gotas):
        """Mistura de tinta: média geométrica da luz que cada cor devolve. Azul com amarelo dá verde."""
        if not gotas:
            return None
        cores = dict((k, atelie_rgb(c)) for k, _nome, c in ATELIE_TINTAS)
        return atelie_hex([255 * math.exp(sum(math.log(max(.035, cores[g][i] / 255.0)) for g in gotas) / len(gotas)) for i in range(3)])

    def _atelie_linear(cor):
        return [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in [c / 255.0 for c in atelie_rgb(cor)]]

    def atelie_luz(cor):
        r, g, b = _atelie_linear(cor)
        return .2126 * r + .7152 * g + .0722 * b

    def atelie_contraste(a, b):
        """Razão de contraste da WCAG."""
        a, b = sorted((atelie_luz(a), atelie_luz(b)))
        return (b + .05) / (a + .05)

    def _atelie_lab(cor):
        r, g, b = _atelie_linear(cor)
        eixos = ((.4124 * r + .3576 * g + .1805 * b) / .9505, .2126 * r + .7152 * g + .0722 * b, (.0193 * r + .1192 * g + .9505 * b) / 1.089)
        x, y, z = [t ** (1 / 3.0) if t > .008856 else 7.787 * t + 16 / 116.0 for t in eixos]
        return 116 * y - 16, 500 * (x - y), 200 * (y - z)

    def atelie_distancia(a, b):
        return math.sqrt(sum((p - q) ** 2 for p, q in zip(_atelie_lab(a), _atelie_lab(b))))

    def atelie_rumo(cor, alvo):
        """O que falta para a cor chegar perto da pedida."""
        d = [q - p for p, q in zip(_atelie_lab(cor), _atelie_lab(alvo))]
        i = max(range(3), key=lambda n: abs(d[n]))
        return ((_("Falta clarear."), _("Falta escurecer.")), (_("Falta vermelho."), _("Tem vermelho demais.")), (_("Falta amarelo."), _("Falta azul.")))[i][0 if d[i] > 0 else 1]

    def atelie_nome_cor(cor):
        r, g, b = atelie_rgb(cor)
        maior, menor = max(r, g, b), min(r, g, b)
        luz, s = (maior + menor) / 510.0, maior - menor
        if s < 26:
            return "branco" if luz > .85 else "preto" if luz < .25 else "cinza"
        if maior == r:
            h = ((g - b) / float(s)) % 6
        elif maior == g:
            h = (b - r) / float(s) + 2
        else:
            h = (r - g) / float(s) + 4
        h *= 60
        if luz < .2:
            return "escuro"
        if h < 14 or h >= 345:
            return "rosa" if luz > .62 else "vermelho"
        if h < 42:
            return "marrom" if luz < .5 else "laranja"
        return "amarelo" if h < 68 else "verde" if h < 165 else "azul" if h < 255 else "roxo" if h < 300 else "rosa"

    def atelie_nova(obra):
        """Uma versão em branco: só o traço dela."""
        return {"obra": obra, "gestos": [], "lapis": 100, "forca": [100, 100], "mescla": ["normal", "multiplicar"], "editar": atelie_edicao_nova()}

    def atelie_edicao_nova():
        return {"filtro": "nada", "duo": ("#2b1b4d", "#ffd9a0"), "brilho": 0, "contraste": 0, "saturacao": 0,
                "corte": "inteiro", "giro": 0, "espelho": False, "moldura": "nada", "cor": "#8c2340", "texto": ""}

    def atelie_usadas(v):
        """As cores que ainda valem: o que foi limpo, apagado ou coberto por balde não conta."""
        return set(c for g in atelie_vivos(v) for c in (g.get("cor"), g.get("cor2")) if c)

    def atelie_pintadas(v):
        return set(g["area"] for g in atelie_vivos(v) if g["area"])

    def atelie_vivos(v):
        vivos = []
        for g in v["gestos"]:
            if g["tipo"] in ("balde", "limpar"):
                vivos = [o for o in vivos if o["camada"] != g["camada"] or (g["area"] and o["area"] != g["area"])]
            if g["tipo"] in ("balde", "pincel"):
                vivos.append(g)
        if any(g["tipo"] == "borracha" for g in v["gestos"]):
            return atelie_papel(v).sobram(v["gestos"], vivos)
        return vivos

    def atelie_cor_da_area(v, area):
        """A última cor de balde naquela área; pincel solto não responde a pedido de cliente."""
        baldes = [g for g in atelie_vivos(v) if g["tipo"] == "balde" and g["area"] == area]
        return baldes[-1]["cor"] if baldes else None

    class AteliePapel(object):
        """As duas camadas de cor de um desenho, já com os gestos aplicados. Não vai para o save."""

        def __init__(self, obra, na_mesa=True):
            self.na_mesa = na_mesa
            self.vistos = None
            self.obra, self.altura = obra, ATELIE_OBRAS[obra][1]
            self.tam = (ATELIE_LARGURA, self.altura)
            self.areas = [a[0] for a in ATELIE_OBRAS[obra][2]]
            # Máscaras e texturas são do desenho; versões do mesmo desenho dividem.
            if obra not in _atelie_moldes:
                _atelie_moldes[obra] = ({}, {}, renpy.load_surface(ATELIE_ARTE + obra + "_areas.png"),
                    {"aquarela": renpy.load_surface(ATELIE_ARTE + obra + "_agua.png"), "acrilica": renpy.load_surface(ATELIE_ARTE + "acrilica.png")})
            self.mascaras, self.pinceis, self.mapa, self.texturas = _atelie_moldes[obra]
            self.zera()

        def nova(self, cor=(0, 0, 0, 0), tam=None):
            s = pygame.Surface(tam or self.tam, pygame.SRCALPHA, 32)
            s.fill(cor)
            return s

        def zera(self):
            self.camadas = [self.nova(), self.nova()]
            self.feitos, self.marcos = [], {}

        def area_em(self, x, y):
            """Nome da área no ponto, ou None na parte que ela já pintou."""
            x, y = max(0, min(ATELIE_LARGURA - 1, int(x))), max(0, min(self.altura - 1, int(y)))
            n = int(round(self.mapa.get_at((x, y))[0] / 20.0))
            return self.areas[n - 1] if 1 <= n <= len(self.areas) else None

        def mascara(self, area):
            if area not in self.mascaras:
                if area:
                    self.mascaras[area] = renpy.load_surface(ATELIE_ARTE + "%s_%s.png" % (self.obra, area))
                else:
                    # A folha toda, menos o que ela já pintou.
                    tudo = self.nova()
                    for a in self.areas:
                        tudo.blit(self.mascara(a), (0, 0), special_flags=pygame.BLEND_RGBA_MAX)
                    self.mascaras[area] = tudo
            return self.mascaras[area]

        def contra(self, forma):
            """Branco opaco menos a forma: multiplicar por isto apaga."""
            so_alfa = forma.copy()
            so_alfa.blit(self.nova((0, 0, 0, 255)), (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
            r = self.nova((255, 255, 255, 255))
            r.blit(so_alfa, (0, 0), special_flags=pygame.BLEND_RGBA_SUB)
            return r

        def tinta(self, g):
            if g.get("cor2"):
                a, b = atelie_rgb(g["cor"]) + (255,), atelie_rgb(g["cor2"]) + (255,)
                x, y, w, h = self.mascara(g["area"]).get_bounding_rect()
                par = self.degrade(a, b, g.get("direcao", "baixo"))
                s = self.nova(b)
                s.blit(pygame.transform.smoothscale(par, (max(2, w), max(2, h))), (x, y))
            else:
                # Um passe de aquarela com o pincel deixa ver o que está embaixo.
                s = self.nova(atelie_rgb(g["cor"]) + (155 if g["tipo"] == "pincel" and g["textura"] == "aquarela" else 255,))
            if g["textura"] in self.texturas:
                s.blit(self.texturas[g["textura"]], (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
            return s

        def degrade(self, a, b, direcao):
            """O degradê em miniatura; quem chama estica até o tamanho da área."""
            n = 33
            s = self.nova(a, {"baixo": (1, n), "lado": (n, 1), "centro": (n, n)}[direcao])
            for x in range(s.get_width()):
                for y in range(s.get_height()):
                    k = {"baixo": y, "lado": x}.get(direcao, 0) / float(n - 1)
                    if direcao == "centro":
                        k = min(1.0, math.hypot(x - n // 2, y - n // 2) / (n // 2))
                    s.set_at((x, y), tuple(int(p + (q - p) * k) for p, q in zip(a, b)))
            return s

        def cor_em(self, x, y):
            """A cor que está no papel naquele ponto, para o conta-gotas."""
            x, y = max(0, min(ATELIE_LARGURA - 1, int(x))), max(0, min(self.altura - 1, int(y)))
            cor = [255, 253, 246]
            for camada in self.camadas:
                p = camada.get_at((x, y))
                cor = [c + (p[i] - c) * p[3] / 255.0 for i, c in enumerate(cor)]
            return atelie_hex(cor)

        def pincel(self, largura):
            if largura not in self.pinceis:
                s = self.nova((255, 255, 255, 0), (160, 160))
                pygame.draw.circle(s, (255, 255, 255, 255), (80, 80), 76)
                self.pinceis[largura] = pygame.transform.smoothscale(s, (largura + 2, largura + 2))
            return self.pinceis[largura]

        def forma(self, g, base=None, de=0):
            """Onde o pincel passou. Com base, só acrescenta os pontos novos."""
            m = base or self.nova((255, 255, 255, 0))
            p, w = self.pincel(g["largura"]), g["largura"]
            pontos = g["pontos"]
            for i in range(max(0, de - 1), len(pontos)):
                x, y = pontos[i]
                x0, y0 = pontos[i - 1] if i else (x, y)
                n = max(1, int(math.hypot(x - x0, y - y0) / max(1.0, w / 6.0)))
                for k in range(1, n + 1):
                    m.blit(p, (int(x0 + (x - x0) * k / n - w / 2.0), int(y0 + (y - y0) * k / n - w / 2.0)), special_flags=pygame.BLEND_RGBA_MAX)
            return m

        def onde(self, g, forma=None):
            """A parte da folha que o gesto alcança."""
            if g["tipo"] not in ("pincel", "borracha"):
                return self.mascara(g["area"])
            onde = (forma or self.forma(g)).copy()
            onde.blit(self.mascara(g["area"]), (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
            return onde

        def alcance(self, g):
            """Um retângulo que contém o gesto, sem pintar nada."""
            r = pygame.Rect(self.mascara(g["area"]).get_bounding_rect())
            if g["tipo"] in ("pincel", "borracha"):
                xs, ys, folga = [p[0] for p in g["pontos"]], [p[1] for p in g["pontos"]], g["largura"] // 2 + 2
                r = r.clip(pygame.Rect(min(xs) - folga, min(ys) - folga, max(xs) - min(xs) + 2 * folga, max(ys) - min(ys) + 2 * folga))
            return r

        def sobram(self, gestos, vivos):
            """Tira dos vivos o que a borracha apagou inteiro depois, na mesma camada."""
            if self.vistos and self.vistos[0] == gestos:
                return list(self.vistos[1])
            apagado, fica, ids = {}, [], set(id(g) for g in vivos)
            for g in reversed(gestos):
                c = g["camada"]
                if g["tipo"] == "borracha":
                    onde, r = self.onde(g), self.alcance(g)
                    if c in apagado:
                        onde.blit(apagado[c][0], (0, 0), special_flags=pygame.BLEND_RGBA_MAX)
                        r = r.union(apagado[c][1])
                    apagado[c] = (onde, r)
                elif id(g) in ids:
                    # O retângulo descarta quase tudo sem comparar ponto a ponto.
                    if c in apagado and apagado[c][1].inflate(8, 8).contains(self.alcance(g)):
                        resto = self.onde(g).copy()
                        resto.blit(self.contra(apagado[c][0]), (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
                        # Na beira macia do pincel sempre fica um resto fraco, que não se vê como cor.
                        if not resto.get_bounding_rect(min_alpha=80).width:
                            continue
                    fica.append(g)
            fica.reverse()
            self.vistos = (list(gestos), fica)
            return list(fica)

        def aplica(self, camada, g, forma=None):
            onde = self.onde(g, forma)
            if g["tipo"] != "pincel":
                camada.blit(self.contra(onde), (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
                if g["tipo"] != "balde":
                    return
            s = self.tinta(g)
            s.blit(onde, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
            camada.blit(s, (0, 0))

        def acerta(self, gestos):
            """Traz as camadas para a lista de gestos: acrescenta o que falta ou volta ao último marco igual."""
            gestos = list(gestos)
            iguais = 0
            for a, b in zip(self.feitos, gestos):
                if a is not b and a != b:
                    break
                iguais += 1
            if iguais < len(self.feitos):
                marcos = dict((n, c) for n, c in self.marcos.items() if n <= iguais)
                self.zera()
                iguais = max(marcos) if marcos else 0
                if marcos:
                    self.camadas = [c.copy() for c in marcos[iguais]]
                self.marcos = marcos
            for n in range(iguais, len(gestos)):
                g = gestos[n]
                self.aplica(self.camadas[g["camada"]], g)
                if self.na_mesa and (n + 1) % ATELIE_MARCO == 0:
                    self.marcos[n + 1] = [c.copy() for c in self.camadas]
                    # Só os cinco últimos marcos: são cerca de 4 MB cada um.
                    self.marcos.pop(n + 1 - 5 * ATELIE_MARCO, None)
            self.feitos = gestos

    _atelie_moldes, _atelie_papeis = {}, {}

    def atelie_papel(v):
        """Um papel por versão: a da mesa usa o nome do desenho; cada peça guardada tem a sua chave."""
        chave = v.get("chave", v["obra"])
        p = _atelie_papeis.get(chave)
        if p is None:
            if len(_atelie_papeis) > 7:
                _atelie_papeis.clear()
            p = _atelie_papeis[chave] = AteliePapel(v["obra"], chave == v["obra"])
        return p

    renpy.register_shader("rw.atelie", variables="""
        uniform sampler2D tex0;
        uniform sampler2D tex1;
        uniform sampler2D tex2;
        uniform sampler2D tex3;
        uniform sampler2D tex4;
        attribute vec2 a_tex_coord;
        varying vec2 v_tex_coord;
        uniform vec4 u_rw_forca;
        uniform vec4 u_rw_ajuste;
        uniform vec3 u_rw_modo;
        uniform vec3 u_rw_duo0;
        uniform vec3 u_rw_duo1;
        uniform vec2 u_rw_papel;
    """, vertex_300="""
        v_tex_coord = a_tex_coord;
    """, fragment_functions="""
        vec3 rw_mescla(vec3 fundo, vec4 tinta, float forca, float modo) {
            float a = tinta.a * forca;
            if (a <= 0.0) return fundo;
            vec3 s = tinta.rgb / tinta.a;
            vec3 z = s;
            if (modo > 2.5) z = mix(2.0 * s * fundo, 1.0 - 2.0 * (1.0 - s) * (1.0 - fundo), step(0.5, fundo));
            else if (modo > 1.5) z = 1.0 - (1.0 - s) * (1.0 - fundo);
            else if (modo > 0.5) z = s * fundo;
            return mix(fundo, z, a);
        }
    """, fragment_300="""
        vec2 uv = v_tex_coord;
        float filtro = u_rw_modo.z;
        if (filtro > 3.5) uv = (floor(uv * u_rw_papel / 9.0) + 0.5) * 9.0 / u_rw_papel;
        vec3 cor = vec3(1.0, 0.992, 0.965);
        if (filtro < 2.5 || filtro > 3.5) {
            cor = rw_mescla(cor, texture2D(tex1, uv), u_rw_forca.x, u_rw_modo.x);
            cor = rw_mescla(cor, texture2D(tex2, uv), u_rw_forca.y, u_rw_modo.y);
        }
        vec3 traco = texture2D(tex0, uv).rgb;
        float livre = step(0.03, texture2D(tex4, uv).r);
        cor *= mix(traco, 1.0 - (1.0 - traco) * u_rw_forca.z, livre);
        float cinza = dot(cor, vec3(0.3, 0.59, 0.11));
        if (filtro > 2.5 && filtro < 3.5) cor = vec3(cinza < 0.776 ? 0.118 : 1.0);
        else if (filtro > 1.5 && filtro < 2.5) cor = vec3(cinza * 1.07 + 0.047, cinza * 0.92 + 0.023, cinza * 0.72);
        else if (filtro > 0.5 && filtro < 1.5) cor = mix(u_rw_duo0, u_rw_duo1, cinza);
        else cor = vec3(cinza) + (cor - vec3(cinza)) * u_rw_ajuste.z;
        cor = (cor - 0.5) * u_rw_ajuste.y + 0.5 + u_rw_ajuste.x;
        if (v_tex_coord.x < u_rw_ajuste.w) cor = texture2D(tex3, v_tex_coord).rgb;
        gl_FragColor = vec4(clamp(cor, 0.0, 1.0), 1.0);
    """)

    class Atelie(renpy.Displayable):
        """O papel. Com `mao`, também recebe o pincel do mouse, do dedo ou das setas."""

        def __init__(self, versao, mao=None, comparar=0.0, **propriedades):
            super(Atelie, self).__init__(**propriedades)
            self.v, self.mao, self.comparar = versao, mao, comparar
            self.gesto = self.previa = None
            obra = versao["obra"]
            self.fixas = [renpy.displayable(i) for i in (ATELIE_ARTE + obra + "_traco.webp",
                          Transform(PAGINA_ARTE + "obras/%s.webp" % obra, xysize=(ATELIE_LARGURA, ATELIE_OBRAS[obra][1])), ATELIE_ARTE + obra + "_areas.png")]

        def __eq__(self, outro):
            return type(self) is type(outro) and self.v is outro.v and self.mao is outro.mao and self.comparar == outro.comparar

        def visit(self):
            return self.fixas

        def per_interact(self):
            # A pintura muda por botão também, e o objeto da tela é reaproveitado.
            renpy.redraw(self, 0)

        def textura(self, i, superficie, tam):
            r = renpy.Render(*tam)
            r.blit(renpy.display.draw.load_texture(superficie), (0, 0))
            return r

        def render(self, largura, altura, st, at):
            v, e = self.v, self.v["editar"]
            papel = atelie_papel(v)
            papel.acerta(v["gestos"])
            w, h = papel.tam
            r = renpy.Render(w, h)
            r.mesh = True
            r.add_shader("rw.atelie")
            traco, original, mapa = [renpy.render(d, w, h, st, at) for d in self.fixas]
            camadas = []
            for i, s in enumerate(papel.camadas):
                if self.gesto and self.gesto["camada"] == i:
                    s = s.copy()
                    papel.aplica(s, self.gesto, self.previa)
                camadas.append(self.textura(i, s, papel.tam))
            for filho in [traco] + camadas + [original, mapa]:
                r.absolute_blit(filho, (0, 0))
            r.add_uniform("u_rw_forca", (v["forca"][0] / 100.0, v["forca"][1] / 100.0, v["lapis"] / 100.0, 0.0))
            sem_cor = e["filtro"] in ("duotone", "sepia", "traco")
            r.add_uniform("u_rw_ajuste", (e["brilho"] / 230.0, 1 + e["contraste"] / 100.0, 1.0 if sem_cor else 1 + e["saturacao"] / 100.0, float(self.comparar)))
            r.add_uniform("u_rw_modo", (float(ATELIE_MESCLAS.index(v["mescla"][0])), float(ATELIE_MESCLAS.index(v["mescla"][1])), float(ATELIE_FILTROS.index(e["filtro"]))))
            for nome, cor in zip(("u_rw_duo0", "u_rw_duo1"), e["duo"]):
                r.add_uniform(nome, tuple(c / 255.0 for c in atelie_rgb(cor)))
            r.add_uniform("u_rw_papel", (float(w), float(h)))
            if not self.mao:
                return r
            fora = renpy.Render(w, h)
            fora.blit(r, (0, 0))
            if self.mao["teclado"]:
                c = fora.canvas()
                p, raio = self.mao["cursor"], self.mao["largura"] // 2 + 6
                c.circle("#ffffff", p, raio + 3, 3)
                c.circle("#26191c", p, raio, 3)
            return fora

        def comeca(self, x, y):
            m, papel = self.mao, atelie_papel(self.v)
            area = papel.area_em(x, y)
            if area is None:
                m["recusa"] = True
                return renpy.restart_interaction()
            m["recusa"] = False
            if m["ferramenta"] == "balde":
                return atelie_balde(self.v, m, area)
            if m["ferramenta"] == "conta":
                m["cor"], m["ultimo"] = papel.cor_em(x, y), {"tipo": "conta"}
                return renpy.restart_interaction()
            self.gesto = {"tipo": m["ferramenta"], "camada": m["camada"], "area": area if m["dentro"] else "", "largura": m["largura"],
                          "textura": m["textura"], "pontos": [(int(x), int(y))]}
            if m["ferramenta"] == "pincel":
                self.gesto["cor"] = m["cor"]
            self.previa = papel.forma(self.gesto)

        def anda(self, x, y):
            pontos = self.gesto["pontos"]
            if math.hypot(x - pontos[-1][0], y - pontos[-1][1]) < 3 or len(pontos) >= 1500:
                return
            pontos.append((int(x), int(y)))
            atelie_papel(self.v).forma(self.gesto, self.previa, len(pontos) - 1)

        def solta(self):
            g, self.gesto, self.previa = self.gesto, None, None
            atelie_faz(self.v, self.mao, g)

        def event(self, ev, x, y, st):
            m = self.mao
            if not m or m["parado"]:
                return
            w, h = ATELIE_LARGURA, ATELIE_OBRAS[self.v["obra"]][1]
            tecla = None
            if m["teclado"]:
                for nome, dx, dy in (("focus_left", -1, 0), ("focus_right", 1, 0), ("focus_up", 0, -1), ("focus_down", 0, 1)):
                    if renpy.map_event(ev, nome):
                        tecla = (dx, dy)
            if tecla:
                cx, cy = m["cursor"]
                m["cursor"] = (max(4, min(w - 4, cx + tecla[0] * 18)), max(4, min(h - 4, cy + tecla[1] * 18)))
                if self.gesto:
                    self.anda(*m["cursor"])
                m["sobre"] = atelie_papel(self.v).area_em(*m["cursor"])
                renpy.restart_interaction()
            elif m["teclado"] and renpy.map_event(ev, "button_select") and ev.type == pygame.KEYDOWN:
                if self.gesto:
                    self.solta()
                else:
                    self.comeca(*m["cursor"])
            elif renpy.map_event(ev, "mousedown_1") and 0 <= x < w and 0 <= y < h:
                m["teclado"] = False
                self.comeca(x, y)
            elif self.gesto and ev.type == pygame.MOUSEMOTION and not m["teclado"]:
                self.anda(x, y)
            elif self.gesto and ev.type == pygame.MOUSEBUTTONUP and not m["teclado"]:
                self.solta()
            else:
                return
            renpy.redraw(self, 0)
            raise renpy.IgnoreEvent()

    def atelie_mao():
        """O que está na mão: ferramenta, tinta, lugar do pincel do teclado."""
        return {"ferramenta": "balde", "cor": "#8c2340", "cor2": None, "direcao": "baixo", "gotas": [], "guardadas": ["#8c2340", "#2c5aa0", "#e6a91a", "#3f7a3a"],
                "textura": "aquarela", "largura": 26, "dentro": True, "camada": 0, "teclado": False, "parado": False, "cursor": (300, 400),
                "sobre": None, "recusa": False, "desfeitos": [], "ultimo": None}

    def atelie_faz(v, m, gesto):
        if len(v["gestos"]) >= ATELIE_LIMITE:
            m["ultimo"] = {"tipo": "cheio"}
        else:
            v["gestos"].append(gesto)
            m["desfeitos"], m["ultimo"] = [], gesto
        m["recusa"] = False
        renpy.restart_interaction()

    def atelie_balde(v, m, area):
        g = {"tipo": "balde", "camada": m["camada"], "area": area, "cor": m["cor"], "textura": m["textura"]}
        if m["cor2"]:
            g["cor2"], g["direcao"] = m["cor2"], m["direcao"]
        atelie_faz(v, m, g)

    def atelie_limpa(v, m, area):
        atelie_faz(v, m, {"tipo": "limpar", "camada": m["camada"], "area": area or "", "textura": ""})

    def atelie_desfaz(v, m):
        if v["gestos"]:
            m["desfeitos"].append(v["gestos"].pop())

    def atelie_refaz(v, m):
        if m["desfeitos"]:
            v["gestos"].append(m["desfeitos"].pop())

    def atelie_gota(m, tinta):
        if len(m["gotas"]) < 8:
            m["gotas"].append(tinta)
        m["cor"] = atelie_mistura(m["gotas"])

    ATELIE_CORTES = {"inteiro": None, "quadrado": (0, 40, 600, 600), "busto": (84, 0, 432, 516), "detalhe": (150, 260, 300, 300)}
    ATELIE_MOLDURAS = {"nada": (0, 0), "fina": (14, 14), "foto": (34, 80), "colorida": (44, 44)}

    def atelie_pode_espelhar(v):
        """A assinatura não pode sair ao contrário: só o detalhe e as tulipas não têm nome."""
        return v["editar"]["corte"] == "detalhe" or v["obra"] == "tulipas_processo"

    def atelie_recorta(v, corte):
        v["editar"]["corte"] = corte
        if not atelie_pode_espelhar(v):
            v["editar"]["espelho"] = False

    def atelie_pronta(v):
        """(imagem final, largura, altura): corte, giro, espelho, moldura e texto."""
        e = v["editar"]
        w, h = ATELIE_LARGURA, ATELIE_OBRAS[v["obra"]][1]
        corte = ATELIE_CORTES[e["corte"]] or (0, 0, w, h)
        if e["corte"] == "quadrado" and v["obra"] == "moda_jaqueta":
            corte = (0, 0, 600, 600)
        cw, ch = corte[2:]
        arte = Transform(Atelie(v), crop=corte, xzoom=(-1 if e["espelho"] else 1))
        if e["giro"]:
            arte = Transform(arte, rotate=e["giro"], rotate_pad=False)
        if e["giro"] % 180:
            cw, ch = ch, cw
        lado, pe = ATELIE_MOLDURAS[e["moldura"]]
        tw, th = cw + 2 * lado, ch + lado + pe
        partes = [(0, 0), Solid({"nada": "#ffffff", "fina": "#26191c", "foto": "#fffdf6", "colorida": e["cor"]}[e["moldura"]], xysize=(tw, th)),
                  (lado, lado), Fixed(Transform(arte, align=(0.5, 0.5)), xysize=(cw, ch))]
        if e["texto"]:
            foto = e["moldura"] == "foto"
            texto = Text(e["texto"], size=34, bold=True, substitute=False, color="#26191c" if foto else "#fff8e6", layout="nobreak")
            partes += [(0, th - (74 if foto else lado + 64)), Fixed(Window(texto, background=None if foto else Solid("#26191cdd"), padding=(16, 6), xalign=0.5, xfill=False, yminimum=0, style="default"), xysize=(tw, 60))]
        return Composite((tw, th), *partes), tw, th

    class AtelieDisco(renpy.Displayable):
        """Um círculo cheio, para recortar o adesivo."""

        def __init__(self, tamanho, cor="#ffffff", **propriedades):
            super(AtelieDisco, self).__init__(**propriedades)
            self.tamanho, self.cor = tamanho, cor

        def __eq__(self, outro):
            return type(self) is type(outro) and (self.tamanho, self.cor) == (outro.tamanho, outro.cor)

        def render(self, largura, altura, st, at):
            r = renpy.Render(self.tamanho, self.tamanho)
            r.canvas().circle(self.cor, (self.tamanho // 2, self.tamanho // 2), self.tamanho // 2)
            return r

    def atelie_peca_imagem(p):
        """A peça pronta em 760x760, sempre com o crédito e o aviso de variação impressos."""
        arte, w, h = atelie_pronta(p["versao"])
        letra, tipo = ATELIE_LETRAS[p["letra"]][1], p["tipo"]

        def cobre(x, y, lw, lh, topo=True):
            k = max(lw / float(w), lh / float(h))
            sw, sh = lw / k, lh / k
            return [(x, y), Transform(arte, crop=(int((w - sw) / 2), 0 if topo else int((h - sh) / 2), int(sw), int(sh)), xysize=(lw, lh))]

        def escrito(x, y, lw, tam):
            tam = max(15, min(tam, int(1.75 * lw / max(1, len(p["titulo"])))))
            linhas = VBox(Text(p["titulo"], size=tam, bold=True, color=letra, substitute=False, layout="nobreak", xalign=0.5),
                          Text(_("desenho de Joice"), size=17, color=letra, layout="nobreak", xalign=0.5),
                          Text(_("variação feita com ferramenta"), size=17, color=letra, layout="nobreak", xalign=0.5), xalign=0.5, yalign=0.5)
            return [(x, y), Fixed(linhas, xysize=(lw, 110))]

        if tipo == "marcador":
            partes = [(250, 30), Solid(p["fundo"], xysize=(260, 700)), (368, 50), AtelieDisco(24)] + cobre(264, 90, 232, 490) + escrito(252, 600, 256, 28)
        elif tipo == "adesivo":
            miolo = Composite((632, 632), *(cobre(0, 0, 632, 470) + [(0, 470), Solid(p["fundo"], xysize=(632, 162))]))
            partes = [(40, 40), AtelieDisco(680), (64, 64), AlphaMask(miolo, AtelieDisco(632))] + escrito(190, 540, 380, 30)
        elif tipo == "postal":
            partes = [(140, 20), Solid(p["fundo"], xysize=(480, 720))] + cobre(160, 40, 440, 570) + escrito(160, 622, 440, 32)
        else:
            camisa = tipo == "camiseta"
            lw, lh, x, y = (230, 300, 265, 170) if camisa else (280, 330, 165, 190)
            k = min(lw / float(w), lh / float(h))
            partes = [(0, 0), Transform(PAGINA_ARTE + tipo + ".webp", xysize=(760, 760)),
                      (int(x + (lw - w * k) / 2), y), Transform(arte, xysize=(int(w * k), int(h * k)))]
            partes += escrito(250 if camisa else 175, 480 if camisa else 525, 260, 24)
        return Composite((760, 760), *partes)
