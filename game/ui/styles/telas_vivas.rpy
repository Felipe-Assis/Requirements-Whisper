# telas_vivas.rpy
# -------------------------------
# MONITORES ACESOS: o conteúdo de cada tela e a luz que ela joga para a frente
# -------------------------------
# A arte não é retocada. Por cima dela vão a luz das telas e, só dentro da máscara de cada aparelho, o quadro
# do que ele mostra (RW_TELAS_MOMENTOS, data/telas_vivas.rpy). A cor da luz é a cor média do que está na tela.
# Sem movimento, os monitores mostram um quadro fixo da etapa atual.
init python:
    import json as _rw_telas_json
    RW_TELAS = _rw_telas_json.loads(renpy.file("data/telas_vivas.json").read().decode("utf-8"))
    RW_TELAS_PASTA = "images/movimento/telas/"
    # O dono pediu a luz a 150% do esboço, só para a frente.
    RW_TELAS_FORCA = 1.5

    def rw_telas_formato(cena, tela):
        if tela == "tv":
            return "tv"
        if tela == "g":
            return "frente"
        if cena == "startup7" and tela[0] == "c":
            return "fone"
        return "central" if cena == "central7" else "comum"

    def rw_telas_conteudo(cena, momento, tela):
        """[(chave do quadro, segundos ou None)] do aparelho neste momento; vazio se ele está desligado."""
        tabela = RW_TELAS_MOMENTOS[cena][momento]
        # Na central, cada posição tem a tela dos chamados (1 ou a) e a do telefone (2 ou b).
        texto = tabela[tela] if tela in tabela else tabela["1" if tela[-1] in "1a" else "2"]
        partes = [] if texto == "-" else [p.partition("@") for p in texto.split("|")]
        return [(rw_telas_formato(cena, tela) + "/" + p, float(s) if s else None) for p, _arroba, s in partes]

    def rw_telas_sorte(n):
        x = math.sin(n * 91.345 + 7.1) * 47453.5453
        return x - math.floor(x)

    def rw_telas_quadro(conteudo, i, tempo):
        """Chave e número do quadro da tela i neste instante. Cada tela começa e anda em passo diferente."""
        if len(conteudo) > 1:
            tempo = (tempo + rw_telas_sorte(i + 3) * 20) % sum(s for _chave, s in conteudo)
            for chave, dura in conteudo:
                if tempo < dura:
                    break
                tempo -= dura
        else:
            chave = conteudo[0][0]
        dados = RW_TELAS["quadros"][chave]
        ordem, volta = dados["ordem"], dados["volta"]
        n = int(tempo / (dados["passo"] * (.86 + rw_telas_sorte(i + 20) * .34)) + rw_telas_sorte(i * 11 + 2) * 3) if dados["passo"] else 0
        return chave, ordem[n if n < len(ordem) else volta + (n - volta) % (len(ordem) - volta)]

    def rw_telas_homografia(cantos):
        """Quatro cantos da tela na arte -> ponto de 0 a 1 dentro dela. Três linhas da matriz."""
        (a, b), (c, d), (e, f), (g, h) = cantos
        sx, sy, x1, x2, y1, y2 = a - c + e - g, b - d + f - h, c - e, g - e, d - f, h - f
        det = x1 * y2 - x2 * y1
        u, v = (sx * y2 - x2 * sy) / det, (x1 * sy - sx * y1) / det
        A, B, C, D, E, F = c - a + u * c, g - a + v * g, a, d - b + u * d, h - b + v * h, b
        m = (E - F * v, C * v - B, B * F - C * E, F * u - D, A - C * u, C * D - A * F, D * v - E * u, B * u - A * v, A * E - B * D)
        escala = abs(m[8]) or 1.0
        return [tuple(float(n / escala) for n in m[i:i + 3]) for i in (0, 3, 6)]

    def rw_telas_escrita(chave, n):
        """As frases da figura n, do tamanho do desenho e na língua do jogo; None se ela não tem o que ler."""
        q = RW_TELAS["quadros"][chave]
        frases = q["textos"][q["texto_de"][n]] if "textos" in q else ()
        if not frases:
            return None
        partes = []
        for texto, x, y, tam, larg, cor, lado in frases:
            # A frase traduzida pode crescer um pouco para o lado livre; além disso, encolhe.
            cabe = min(larg * 1.3, q["pagina"][0] - 16)
            linha = Text(__(texto), font=LETREIRO_FONTE, size=int(tam), color=cor, layout="nobreak")
            ancora = {"left": 0.0, "center": .5, "right": 1.0}[lado]
            partes.append(Transform(linha, xysize=(int(cabe), int(tam * 1.4)), fit="scale-down", xpos=int(x + larg * ancora), xanchor=ancora,
                ypos=int(y - tam * .36), yanchor=.5))
        return Fixed(*partes, xysize=tuple(q["pagina"]))

    class RwTelas(RwVivo):
        nosave = RwVivo.nosave + ["momento", "comeco"]
        momento = None
        comeco = 0.0
        # As telas mudam aos saltos: quinze desenhos por segundo bastam para a troca suave da luz.
        cada = 1 / 15.0
        ate = 1e9

        def __init__(self, arte, parado, **properties):
            super(RwTelas, self).__init__("telas/" + arte, parado, **properties)
            self.arte = arte
            self.dados = RW_TELAS["artes"][arte]
            # O que mais se mexe nesta sala, fora dos monitores.
            self.sala = RwVivo(self.dados["arquivo"]) if self.dados["arquivo"] in RW_VIVOS else None

        def tem_conteudo(self):
            return True

        def conteudos(self):
            cena = self.dados["cena"]
            momento = rw_telas_momento(cena, "_noite" in self.arte)
            # O aviso da história ocupa a TV da central (cenario_servico_mostrar): as filas esperam ele sair.
            aviso = renpy.showing("servico_local") and cenario_informacao_servico()
            return momento, [[] if tela == "tv" and aviso else rw_telas_conteudo(cena, momento, tela) for tela, _cantos, _luz in self.dados["telas"]]

        def programas(self):
            return ["rw.telas_luz", "rw.telas_conteudo", "rw.telas_escrita"] + (self.sala.programas() if self.sala else [])

        def mapa(self, fim):
            """Máscara (k) ou luz (l1 a l3). A mesma sala em outra hora usa o mesmo arquivo."""
            return RW_TELAS_PASTA + "%s_%s.webp" % (self.dados.get("mapas", {}).get(fim, self.arte), fim)

        def mapas(self):
            quantos = max(luz for _tela, _cantos, luz in self.dados["telas"]) // 3 + 1
            return [self.mapa("l%d" % min(n, quantos)) for n in (1, 2, 3)]

        def figuras(self):
            chaves = {chave for conteudo in self.conteudos()[1] for chave, _dura in conteudo}
            return (self.sala.figuras() if self.sala else []) + [self.dados["arquivo"], self.mapa("k")] + sorted(set(self.mapas())) + sorted(
                RW_TELAS_PASTA + RW_TELAS["quadros"][chave]["folha"] for chave in chaves)

        def poe(self, rv, escala, tempo):
            momento, conteudos = self.conteudos()
            if self.modelos is None or momento != self.momento:
                self.modelos, self.momento, self.comeco = {}, momento, tempo or 0.
            tempo = (tempo - self.comeco) % RW_MOVIMENTO_CICLO if self.ligado else 0.
            largura, altura = rv.get_size()
            x0, y0, w, h = self.dados["recorte"]
            noite = 1.0 if "_noite" in self.arte else 0.0

            cores = [[0.0] * 3 for i in range(9)]
            luzes = [luz for _tela, _cantos, luz in self.dados["telas"]]
            for i, conteudo in enumerate(conteudos):
                # Média do último terço de segundo: a luz troca de cor com suavidade.
                for k in range(5 if conteudo else 0):
                    chave, n = rw_telas_quadro(conteudo, i, max(0.0, tempo - k * .07))
                    for j, cor in enumerate(RW_TELAS["quadros"][chave]["cores"][n]):
                        cores[luzes[i]][j] += cor * RW_TELAS_FORCA / 5 / luzes.count(luzes[i])
            luz = self.modelos.get("luz")
            if luz is None:
                iw, ih = self.dados["tamanho"]
                luz = self.modelos["luz"] = Model(size=(int(largura), int(altura))).shader("rw.telas_luz").texture(Image(self.dados["arquivo"]))
                for mapa in self.mapas():
                    luz.texture(Image(mapa))
                luz.uniform("u_rw_recorte", (x0 / float(iw), y0 / float(ih), w / float(iw), h / float(ih))).uniform("u_rw_noite", noite)
            for i, cor in enumerate(cores):
                luz.uniform("u_rw_cor%d" % i, tuple(cor))
            rv.blit(luz.render(int(largura), int(altura), 0, 0), (0, 0))

            k = largura / float(w)
            for i, (tela, cantos, _luz) in enumerate(self.dados["telas"]):
                if not conteudos[i]:
                    continue
                chave, n = rw_telas_quadro(conteudos[i], i, tempo)
                q = RW_TELAS["quadros"][chave]
                px, py = max(0, int(min(x for x, y in cantos)) - 2), max(0, int(min(y for x, y in cantos)) - 2)
                pw, ph = min(w, int(max(x for x, y in cantos)) + 3) - px, min(h, int(max(y for x, y in cantos)) + 3) - py
                modelo = self.modelos.get((i, chave))
                if modelo is None:
                    modelo = self.modelos[i, chave] = Model(size=(int(pw * k + .5), int(ph * k + .5))).shader("rw.telas_conteudo")
                    modelo.texture(Image(RW_TELAS_PASTA + q["folha"])).texture(Image(self.mapa("k")))
                    modelo.uniform("u_rw_onde", (float(px), float(py), float(pw), float(ph))).uniform("u_rw_arte", (float(w), float(h)))
                    modelo.uniform("u_rw_noite", noite).uniform("u_rw_tela", float(i))
                    for nome, linha in zip("xyz", rw_telas_homografia(cantos)):
                        modelo.uniform("u_rw_h" + nome, linha)
                (fw, fh), (cw, ch), (dw, dh), m = q["tamanho"], q["celula"], q["dentro"], q["margem"]
                modelo.uniform("u_rw_celula", ((n % (fw // cw) * cw + m) / float(fw), (n // (fw // cw) * ch + m) / float(fh), dw / float(fw), dh / float(fh)))
                rv.blit(modelo.render(int(pw * k + .5), int(ph * k + .5), 0, 0), (px * k, py * k))
                qual = (i, chave, q["texto_de"][n], _preferences.language) if "textos" in q else None
                if qual and qual not in self.modelos:
                    escrita = rw_telas_escrita(chave, n)
                    self.modelos[qual] = escrita and Model(size=(int(pw * k + .5), int(ph * k + .5))).shader("rw.telas_escrita").texture(escrita).texture(
                        Image(self.mapa("k")))
                    if escrita:
                        self.modelos[qual].uniform("u_rw_onde", (float(px), float(py), float(pw), float(ph))).uniform("u_rw_arte", (float(w), float(h))).uniform("u_rw_tela", float(i))
                        for nome, linha in zip("xyz", rw_telas_homografia(cantos)):
                            self.modelos[qual].uniform("u_rw_h" + nome, linha)
                if qual and self.modelos[qual]:
                    rv.blit(self.modelos[qual].render(int(pw * k + .5), int(ph * k + .5), 0, 0), (px * k, py * k))
            if self.ligado and self.sala:
                self.sala.nasceu, self.sala.desde = self.nasceu, self.desde
                self.sala.poe(rv, largura / 1600.0, tempo)

    def rw_telas(arte, parado=None):
        dados = RW_TELAS["artes"][arte]
        if parado is None:
            parado = bg_cobrir(dados["arquivo"], largura=dados["tamanho"][0], altura=dados["tamanho"][1])
            # O plano de fundo fica atrás dos monitores nas duas alternativas
            # de ConditionSwitch, inclusive ao mudar para a luz do poente.
            nome = arte
            if arte.startswith("farol_central_"):
                nome = "central_atendimento_" + ("noite" if "noite" in arte else "tarde")
            if nome in VIDA_LUGARES:
                parado = RwPlano(nome, parado)
        return RwTelas(arte, parado)

    # A luz soma à arte: sai sem cobertura (alfa zero). Os mapas guardam a raiz da luz, e o -.04 zera o
    # ruído da compressão onde não há luz.
    renpy.register_shader("rw.telas_luz", private_uniforms=True, variables="""
        uniform sampler2D tex0;
        uniform sampler2D tex1;
        uniform sampler2D tex2;
        uniform sampler2D tex3;
        uniform vec4 u_rw_recorte;
        uniform float u_rw_noite;
        """ + "".join("uniform vec3 u_rw_cor%d;\n" % i for i in range(9)) + """
        attribute vec2 a_tex_coord;
        varying vec2 v_tex_coord;
    """, vertex_200="""
        v_tex_coord = a_tex_coord;
    """, fragment_functions=RW_VIVO_PRECISAO + """
        vec3 rw_mapa(vec3 a) { return pow(max(a - 0.04, 0.0) / 0.96, vec3(1.6)); }
    """, fragment_300="""
        vec3 a = rw_mapa(texture2D(tex1, v_tex_coord).rgb), b = rw_mapa(texture2D(tex2, v_tex_coord).rgb), d = rw_mapa(texture2D(tex3, v_tex_coord).rgb);
        vec3 l = u_rw_cor0 * a.r + u_rw_cor1 * a.g + u_rw_cor2 * a.b + u_rw_cor3 * b.r + u_rw_cor4 * b.g + u_rw_cor5 * b.b
            + u_rw_cor6 * d.r + u_rw_cor7 * d.g + u_rw_cor8 * d.b;
        vec3 c = texture2D(tex0, u_rw_recorte.xy + v_tex_coord * u_rw_recorte.zw).rgb;
        gl_FragColor = vec4((c * mix(0.26, 1.05, u_rw_noite) + mix(0.004, 0.055, u_rw_noite)) * l * (1.0 - 0.75 * c), 0.0);
    """)
    # tex0 = quadros do conteúdo; tex1 = máscara: r onde a tela aparece, b de qual tela é.
    renpy.register_shader("rw.telas_conteudo", private_uniforms=True, variables="""
        uniform sampler2D tex0;
        uniform sampler2D tex1;
        uniform vec4 u_rw_onde;
        uniform vec4 u_rw_celula;
        uniform vec2 u_rw_arte;
        uniform vec3 u_rw_hx;
        uniform vec3 u_rw_hy;
        uniform vec3 u_rw_hz;
        uniform float u_rw_tela;
        uniform float u_rw_noite;
        attribute vec2 a_tex_coord;
        varying vec2 v_tex_coord;
    """, vertex_200="""
        v_tex_coord = a_tex_coord;
    """, fragment_functions=RW_VIVO_PRECISAO, fragment_300="""
        vec3 p = vec3(u_rw_onde.xy + v_tex_coord * u_rw_onde.zw, 1.0);
        vec3 k = texture2D(tex1, p.xy / u_rw_arte, -12.0).rgb;
        vec2 s = clamp(vec2(dot(u_rw_hx, p), dot(u_rw_hy, p)) / dot(u_rw_hz, p), -0.01, 1.01);
        vec3 t = texture2D(tex0, u_rw_celula.xy + s * u_rw_celula.zw, -0.6).rgb * (1.0 - 0.22 * dot(s - 0.5, s - 0.5));
        gl_FragColor = vec4(mix(t * 0.90 + 0.035, t, u_rw_noite), 1.0) * k.r * step(abs(floor(k.b * 255.0 / 12.0) - u_rw_tela), 0.5);
    """)

    # As frases por cima do quadro, na mesma perspectiva e atrás das mesmas cabeças. tex0 = o texto; tex1 = máscara.
    renpy.register_shader("rw.telas_escrita", private_uniforms=True, variables="""
        uniform sampler2D tex0;
        uniform sampler2D tex1;
        uniform vec4 u_rw_onde;
        uniform vec2 u_rw_arte;
        uniform vec3 u_rw_hx;
        uniform vec3 u_rw_hy;
        uniform vec3 u_rw_hz;
        uniform float u_rw_tela;
        attribute vec2 a_tex_coord;
        varying vec2 v_tex_coord;
    """, vertex_200="""
        v_tex_coord = a_tex_coord;
    """, fragment_functions=RW_VIVO_PRECISAO, fragment_300="""
        vec3 p = vec3(u_rw_onde.xy + v_tex_coord * u_rw_onde.zw, 1.0);
        vec3 k = texture2D(tex1, p.xy / u_rw_arte, -12.0).rgb;
        vec2 s = vec2(dot(u_rw_hx, p), dot(u_rw_hy, p)) / dot(u_rw_hz, p);
        gl_FragColor = texture2D(tex0, clamp(s, 0.0, 1.0), -0.6) * k.r * step(abs(floor(k.b * 255.0 / 12.0) - u_rw_tela), 0.5);
    """)

# Depois de todas as imagens do jogo: o nome continua o mesmo e nenhuma cena muda.
init 900 python:
    RW_TELAS_MOVEIS = {}
    for _rw_arte, _rw_dados in RW_TELAS["artes"].items():
        if _rw_arte.endswith("_meio"):
            RW_TELAS_MOVEIS[_rw_dados["arquivo"]] = _rw_arte
        elif not _rw_arte.startswith("farol_"):
            renpy.image("bg " + _rw_arte, rw_telas(_rw_arte))
    renpy.image("bg central_atendimento_baia", rw_telas("central_atendimento_baia_tarde"))
    for _rw_nome in ("compasso_escritorio_chegada", "compasso_escritorio_telas_manha"):
        renpy.image("bg " + _rw_nome, rw_telas("compasso_escritorio_telas_tarde"))
    renpy.image("bg startup_coworking_aberto", rw_telas("startup_coworking_manha"))
    renpy.image("bg compasso_escritorio_aberto", Composite((1920, 1080), (0, 0), rw_telas("compasso_escritorio_manha_ocupado"),
        (871, 262), "images/planos/calendario.webp"))
    for _rw_hora in ("manha", "tarde", "noite"):
        renpy.image("bg central_atendimento_" + _rw_hora, rw_telas("farol_central_%s_ocupado" % ("noite" if _rw_hora == "noite" else "dia")))
    # À tarde, o plano aberto acompanha o relógio, como a sala do arquivo e a baia. Quem fica depois das 19h não vê o dia voltar.
    for _rw_nome, _rw_dia, _rw_poente in (
        ("central_atendimento_tarde", "farol_central_dia_ocupado", "farol_central_poente_ocupado"),
        ("compasso_escritorio_tarde", "compasso_escritorio_tarde", "compasso_escritorio_poente"),
        ("compasso_escritorio_tarde_ocupado", "compasso_escritorio_tarde_ocupado", "compasso_escritorio_poente_ocupado"),
        ("escritorio_interior_tarde_ocupado", "escritorio_interior_tarde_ocupado", "escritorio_interior_poente_ocupado"),
    ):
        renpy.image("bg " + _rw_nome, ConditionSwitch("sol_baixo() or time_period() == 'noite'", rw_telas(_rw_poente), "True", rw_telas(_rw_dia)))
