# A arte é a textura já enquadrada, inclusive quando a hora troca o arquivo.
# Coordenadas da tabela em 160 × 90. Vista, pano e água usam cantos opostos.
# Luz usa centro e raios. O vapor sai da boca indicada no desenho.
init 2 python:
    import json as _vida_json
    with renpy.file("data/vida_lugares.json") as _vida_dados:
        VIDA_LUGARES = _vida_json.load(_vida_dados)

    class RwRecorte(RwVivo):
        # Um sopro mais rápido no que já tem máscara própria. Usa o mesmo
        # recorte e a mesma fase nas duas pontas, sem outra camada de tela cheia.
        def __init__(self, original, dados):
            super(RwRecorte, self).__init__(original.arquivo, original.parado)
            self.lugar = dados["lugar"]
            self.eventos = {dados["acontecimento"]: 5.2}
            lista = RW_VIVOS[self.arquivo]
            tipos = {e[0] for e in lista}
            corte = next((e[3]["corte"] for e in lista if "corte" in e[3]),
                (.078125, .84375) if self.arquivo.endswith(".png") else (0., 1.))
            if "cidade" not in tipos:
                for x, y, rx, ry in dados.get("pontos", ()):
                    lista.append(("cidade", (x - rx, y - ry, 2 * rx, 2 * ry), (self.arquivo,), {"corte": corte}))
            # A máscara da copa também pode trazer a cortina; só então o tecido já anda.
            if "pano" in dados and not any(e[0] == "tecido" or e[0] == "copa" and e[3]["pano"][1] for e in lista):
                x, y, x1, y1 = dados["pano"]
                lista.append(("tecido", (10*x, 10*y, 10*(x1-x), 10*(y1-y)), (self.arquivo,), {"corte": corte}))
            if "vaos" in dados and tipos == {"vapor"}:
                x, y, x1, y1 = dados["vista"]
                lista.insert(0, ("vista", (10*x, 10*y, 10*(x1-x), 10*(y1-y)),
                    (self.arquivo, "images/movimento/mov_nuvens.webp"), dict(rw_vaos(dados), corte=corte)))

        def poe(self, rv, escala, tempo):
            nome, s = rw_ocasiao(self.lugar, self.eventos)
            self.acento = rw_liso(s / 1.4) * (1. - rw_liso((s - 2.4) / 2.8)) if nome else 0.
            if nome in ("rajada", "sopro", "reflexo"):
                tempo += .8 * self.acento
            super(RwRecorte, self).poe(rv, escala, tempo)

    class RwPlano(RwVivo):
        ate = 1e9

        def __init__(self, nome, original):
            super(RwPlano, self).__init__("plano/" + nome, original)
            dados = VIDA_LUGARES[nome]
            efeitos = dados["efeitos"]
            self.lugar = dados["lugar"]
            self.eventos = {dados["acontecimento"]: 5.2}
            self.automatico = dados.get("hora") == "automática"
            self.chuva_rua = nome == "transito_noite"
            self.mascara = dados.get("máscara")
            self.valores = {"copa": float(bool(self.mascara))}
            self.vaos = rw_vaos(dados) if "vaos" in dados else {}
            x, y, r, b = dados.get("vista", (0, 0, 0, 0))
            self.vaos["onde"] = (10.*x, 10.*y, 10.*(r-x), 10.*(b-y))
            for campo, chave in (("pano", "tecido"), ("água", "mar"), ("luz", "foco")):
                padrao = (80, 42, 76, 54) if campo == "luz" else (0, 0, 0, 0)
                self.valores[chave] = tuple(10. * x for x in dados.get(campo, padrao))
            self.valores["quente"] = tuple(10. * x for x in dados.get("vapor", (-20, -20)))
            vidros = dados.get("vidros", [])
            for i in range(2):
                vidro = vidros[i] if i < len(vidros) else (0, 0, 0, 0)
                self.valores["vidro%d" % i] = tuple(10. * x for x in vidro)
            # Centros e raios destes detalhes pequenos já estão em 1600 × 900.
            pontos = dados.get("pontos", [])
            for i in range(3):
                ponto = pontos[i] if i < len(pontos) else (-20, -20, 1, 1)
                self.valores["predio%d" % i] = tuple(map(float, ponto))
            # A janela diurna já anima céu e folhas. Só a sombra na
            # sala acompanha a hora aqui, junto da luz ambiente.
            if self.automatico and nome in _rw_janelas:
                self.valores["dia"] = (0., 0., 1., 0.)
            else:
                self.valores["dia"] = tuple(map(float, ("nuvens" in efeitos, "vento" in efeitos,
                    "sombra" in efeitos, dados.get("noite", False))))
            self.valores["vidro"] = tuple(map(float, ("gotas" in efeitos, "reflexo" in efeitos,
                "monitor" in efeitos, "brilho" in efeitos)))

        def figuras(self):
            nuvens = ["images/movimento/mov_nuvens.webp"]
            if self.mascara:
                nuvens.append("images/movimento/vivo_janela_%s.webp" % self.mascara)
            if self.chuva_rua:
                return nuvens + ["images/cidade/chuva_longe.webp", "images/cidade/chuva_perto.webp"]
            return nuvens

        def programas(self):
            return ["rw.plano"]

        def luz_atual(self):
            if self.automatico and time_period() == "noite":
                return (0., 0., 0., 1.)
            return self.valores["dia"]

        def poe(self, rv, escala, tempo):
            if self.modelos is None:
                self.modelos = Model(size=(rv.width, rv.height)).shader("rw.plano")
                figuras = self.figuras()
                self.modelos.texture(self.parado).texture(Image(figuras[0]))
                # O shader pede sempre as três texturas. Sem máscara, repete a das nuvens e não a lê.
                self.modelos.texture(Image(figuras[1 if self.mascara else 0]))
                for chave in ("vao0", "vao1", "bases", "onde"):
                    self.modelos.uniform("u_rw_" + chave, self.vaos.get(chave, (0., 0., 0., 0.)))
                for chave, valor in self.valores.items():
                    self.modelos.uniform("u_pl_" + chave, valor)
            if self.automatico:
                self.modelos.uniform("u_pl_dia", self.luz_atual())
            nome, s = rw_ocasiao(self.lugar, self.eventos)
            pico = rw_liso(s / .85) * (1. - rw_liso((s - 2.7) / 2.5))
            if nome == "chama":
                pico *= .64 + .36 * math.sin(s * 13.)
            self.modelos.uniform("u_ar_acaso", (s if nome in ("rajada", "sopro") else -9.,
                pico if nome in ("lâmpada", "chama") else 0.))
            self.modelos.uniform("u_pl_raro", tuple(pico if nome == k else 0. for k in ("janela", "reflexo", "vapor")))
            self.modelos.uniform("u_rw_tempo", tempo % RW_MOVIMENTO_CICLO)
            rv.blit(self.modelos.render(rv.width, rv.height, self.desde, self.desde), (0, 0))
            if self.chuva_rua:
                rw_chuva(rv, tempo)

    renpy.register_shader("rw.plano", private_uniforms=True, variables=RW_VIVO_VARIAVEIS + """
        uniform vec4 u_pl_tecido;
        uniform vec4 u_pl_mar;
        uniform vec2 u_pl_quente;
        uniform vec4 u_pl_dia;
        uniform float u_pl_copa;
        uniform vec4 u_pl_vidro;
        uniform vec4 u_pl_vidro0;
        uniform vec4 u_pl_vidro1;
        uniform vec4 u_pl_foco;
        uniform vec4 u_pl_predio0;
        uniform vec4 u_pl_predio1;
        uniform vec4 u_pl_predio2;
        uniform vec3 u_pl_raro;
        uniform vec2 u_ar_acaso;
        attribute vec2 a_tex_coord;
    """, vertex_200="""
        v_tex_coord = a_tex_coord;
    """, fragment_functions=RW_VIVO_FUNCOES + AR_FUNCOES + """
        float pl_dentro(vec2 p, vec4 limites, float margem) {
            vec2 d = min(p - limites.xy, limites.zw - p);
            return smoothstep(0., margem, min(d.x, d.y));
        }
        float pl_folha(vec3 c) {
            float verde = smoothstep(.02, .14, c.g - c.b) * smoothstep(-.06, .04, c.g - c.r);
            float flor = smoothstep(.18, .35, c.r - c.g) * smoothstep(.04, .18, c.b - c.g);
            return max(verde, flor);
        }
        float pl_janela(vec3 c, vec2 p, vec4 recorte, float t) {
            vec2 d = (p - recorte.xy) / recorte.zw;
            if (max(abs(d.x), abs(d.y)) >= 1.) return 0.;
            return rw_luz_predio(c, d, rw_grao(recorte.xy), t);
        }
    """, fragment_300="""
        vec2 n = v_tex_coord, tam = vec2(1600., 900.), p = n * tam;
        vec4 original = texture2D(tex0, n);
        vec3 c = original.rgb;
        float t = u_rw_tempo, noite = u_pl_dia.w, pico = u_ar_acaso.y;
        float v = rw_vidros(p, u_rw_vao0, u_rw_vao1, u_rw_bases);
        if (u_pl_copa > .5) {
            float m = texture2D(tex2, n).r;
            vec2 o = m * u_pl_dia.y * rw_folha(n, t) * .0023;
            o *= rw_da_copa(m, texture2D(tex2, n - 2. * o).r);
            c = mix(c, texture2D(tex0, n - o).rgb, smoothstep(0., .04, m));
        } else if (v > 0.) {
            vec2 vento = ar_balanca(p, vec2(.18, .36 + .28 * sin(p.x * .017 + p.y * .032)));
            vec3 f = texture2D(tex0, clamp(n - vento / tam, 0., 1.)).rgb;
            // A amostra de destino também deve ser folha. Assim o caixilho
            // e a parede não acompanham o galho quando muda o vento.
            float copa = u_pl_dia.y * pl_folha(c) * pl_folha(f) * rw_vidros(p - vento, u_rw_vao0, u_rw_vao1, u_rw_bases);
            c += v * copa * clamp(f - c, -.16, .16);
        }
        vec2 d = min(p - u_rw_onde.xy, u_rw_onde.xy + u_rw_onde.zw - p);
        float ceu = smoothstep(-48., 0., min(d.x, d.y));
        if (ceu > 0. && u_rw_onde.z > 0.) {
            float nuvem = texture2D(tex1, vec2(fract(p.x / 1630. - t * .0095492966), n.y * 1.25), -12.).r;
            float brilho = smoothstep(.86, 1., sin(n.x * 9. - t * .36));
            c += ceu * rw_ceu(c, u_pl_dia.x * nuvem, u_pl_vidro.w * brilho);
        }
        if (noite > .5) {
            float k = pl_janela(c, p, u_pl_predio0, t + 4. * u_pl_raro.x);
            k += pl_janela(c, p, u_pl_predio1, t) + pl_janela(c, p, u_pl_predio2, t);
            c *= 1. - .56 * min(k, 1.);
        }
        if (u_pl_vidro.x > 0.) {
            float chuva = pl_dentro(p, u_pl_vidro0, 12.) + pl_dentro(p, u_pl_vidro1, 12.);
            if (chuva > 0.) {
                vec3 gota = rw_gota(n, 11., .075, t) + rw_gota(n + vec2(.37, .2), 17., .05, t);
                c += chuva * (texture2D(tex0, n - gota.xy).rgb - original.rgb + gota.z * vec3(.65, .77, 1.));
            }
        }
        vec2 tecido = u_pl_tecido.zw - u_pl_tecido.xy;
        if (tecido.x > 0. && pl_dentro(p, u_pl_tecido, 1.) > 0.) {
            float pano = rw_bainha(p - u_pl_tecido.xy, tecido);
            float solto = smoothstep(u_pl_tecido.y, u_pl_tecido.w, p.y);
            vec2 o = ar_balanca(p, vec2(.13, 1.)) * (solto * pano);
            c = mix(c, texture2D(tex0, n - o / tam).rgb, smoothstep(0., .2, pano));
        }
        float mar = pl_dentro(p, u_pl_mar, 8.);
        if (mar > .0) {
            float a = sin(p.y * .48 + t * 1.8 + sin(p.x * .051 + t)) * sin(p.y * 1.9 - p.x * .02 + t);
            float azul = smoothstep(.015, .13, c.b - c.r);
            mar *= max(azul, step(145., u_pl_mar.w - u_pl_mar.y));
            c = mix(c, texture2D(tex0, n + vec2(a, 1.3 * a) / tam).rgb * (1. + .17 * a), mar);
        }
        vec2 q = (p - u_pl_foco.xy) / u_pl_foco.zw;
        float foco = 1. - smoothstep(.02, 1., dot(q,q));
        float fase = sin(t * .63 + q.x * .8 + q.y * .57);
        vec3 cor = mix(vec3(1., .87, .64), vec3(.46, .71, 1.), u_pl_vidro.z);
        c += cor * foco * (.032 * fase + .074 * pico) * (.35 + .65 * c.g);
        float sombra = smoothstep(-.4, .85, sin(p.x * .004 + p.y * .002 - t * .43));
        c *= 1. - u_pl_dia.z * .05 * sombra;
        float chao = smoothstep(.48, .86, n.y) * u_pl_vidro.y;
        c += chao * cor * (.024 + .024 * sin(p.x * .011 + p.y * .009 - t * .72) + .05 * u_pl_raro.y) * smoothstep(.05, .64, c.r);
        if (u_pl_quente.x > 0.) {
            float vapor = rw_vapor(p, vec4(u_pl_quente, 14., 128.), vec3(.50 + .38 * u_pl_raro.z, 2.8, .08), t);
            c = mix(c, vec3(.98, .97, .94), vapor);
        }
        // O conteúdo dos monitores tem contraste próprio, acima desta camada.
        if (u_pl_vidro.z > .5) c = original.rgb + clamp(c - original.rgb, -.065, .065);
        gl_FragColor = vec4(c, original.a);
    """)

    def rw_ocasiao(lugar, eventos):
        # O sorteio é comum, mas quem pausa e retoma este plano usa o tempo da imagem.
        if renpy.showing("cg"):
            return None, 0.
        agora = RW_RELOGIO.agora
        nome, tempo = ar_acontece(lugar, eventos)
        RW_RELOGIO.desenha(agora)
        return nome, tempo

    config.after_load_callbacks.append(AR_ACASO.limpa)

# As telas e os móveis mantêm a própria camada e os próprios testes de máscara.
init 910 python hide:
    for nome, dados in VIDA_LUGARES.items():
        if dados["grupo"] != "interiores":
            continue
        bg = "bg " + nome
        original = renpy.get_registered_image(bg)
        # Uma arte de monitor pode ter vários nomes na história. A luz da sala
        # já fica atrás das telas, inclusive nos planos da chegada e da baia.
        if isinstance(original, RwTelas) or nome in RW_TELAS["artes"] or nome in ("compasso_escritorio_aberto", "startup_coworking_aberto",
                "central_atendimento_manha", "central_atendimento_tarde", "central_atendimento_noite"):
            continue
        if isinstance(original, RwRua):
            original.parado = RwPlano(nome, original.parado)
        elif nome == "cidade_onibus_janela_tarde":
            # A palmeira passa uma vez. O reflexo e a água atrás dela continuam.
            original.parado = RwPlano(nome, original.parado)
        elif type(original) is RwVivo:
            renpy.image(bg, RwRecorte(original, dados))
        elif nome == "escritorio_chegada_perto":
            # É um recorte de escritorio_interior_tarde que já tem a vista.
            continue
        else:
            renpy.image(bg, RwPlano(nome, original))
            # O fundo que entra com a câmera tem a mesma janela.
            for plano in (CENARIO_FRENTE.get(nome, {}), CENARIO_PLANOS.get(nome, {})):
                for chave in {"limpo", "atras"} & set(plano):
                    plano[chave] = RwPlano(nome, plano[chave])
