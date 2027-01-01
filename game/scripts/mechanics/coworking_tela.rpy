# Projeta o material existente na tela inclinada, sem editar a arte original.
# Coordenadas da câmera 1536x1024; bg_cobrir remove 80 px em cima e embaixo.
init python:
    COWORKING_TELA_QUAD = ((1161, 582), (1253, 594), (1227, 690), (1142, 669))

    def coworking_projecao(quad, tamanho=(1536, 1024)):
        """Homografia inversa: ponto da cena -> UV do conteúdo da tela."""
        linhas = []
        largura, altura = tamanho
        altura_util = min(altura, int(largura * 9 / 16))
        largura_util = min(largura, int(altura * 16 / 9))
        corte_x, corte_y = int((largura - largura_util) / 2), int((altura - altura_util) / 2)
        for (px, py), (u, v) in zip(quad, ((0, 0), (1, 0), (1, 1), (0, 1))):
            x, y = (px - corte_x) / float(largura_util), (py - corte_y) / float(altura_util)
            linhas.append([x, y, 1, 0, 0, 0, -u*x, -u*y, u])
            linhas.append([0, 0, 0, x, y, 1, -v*x, -v*y, v])
        for coluna in range(8):
            pivo = max(range(coluna, 8), key=lambda i: abs(linhas[i][coluna]))
            linhas[coluna], linhas[pivo] = linhas[pivo], linhas[coluna]
            divisor = linhas[coluna][coluna]
            if abs(divisor) < 1e-10:
                raise ValueError("Tela do coworking sem perspectiva válida")
            linhas[coluna] = [valor / divisor for valor in linhas[coluna]]
            for i in range(8):
                if i != coluna:
                    fator = linhas[i][coluna]
                    linhas[i] = [a - fator*b for a, b in zip(linhas[i], linhas[coluna])]
        h = [linha[8] for linha in linhas] + [1.0]
        return tuple(h[:3]), tuple(h[3:6]), tuple(h[6:])

    renpy.register_shader("rw.coworking_tela", variables="""
        uniform sampler2D tex0;
        varying vec2 v_tex_coord;
        uniform vec3 u_rw_project0;
        uniform vec3 u_rw_project1;
        uniform vec3 u_rw_project2;
    """, fragment_300="""
        vec3 point = vec3(v_tex_coord, 1.0);
        float divisor = dot(u_rw_project2, point);
        vec2 uv = vec2(dot(u_rw_project0, point), dot(u_rw_project1, point)) / divisor;
        if (uv.x < 0.0 || uv.x > 1.0 || uv.y < 0.0 || uv.y > 1.0) {
            gl_FragColor = vec4(0.0);
        } else {
            gl_FragColor = texture2D(tex0, uv);
        }
    """)

    def coworking_tela_resumo(etapa):
        if etapa in ("kanban", "lancamento"):
            dados = artefato_vivo("startup")
            if not dados:
                return _("Quadro do ciclo\nPlanejamento ainda não registrado.")
            texto = _("Pronto para desenvolver\n") + "\n".join(dados["no_ciclo"])
            texto += _("\n\nFora deste ciclo\n") + "\n".join(dados["adiados"])
            texto += _("\n\nCasos atuais da bancada: ") + str(len(dados["casos"]))
            return texto
        if etapa == "demonstracao":
            entrega = projeto_entrega("startup")
            if not entrega:
                return _("GranaGo\nAinda não há revisão incorporada à demonstração.")
            configuracao = entrega["configuracao"]
            return (_("Prévia · dados de ensaio\n") + "\n".join(__(ST_INTERFACE_MODULOS[m]) for m in configuracao["ordem"])
                    + _("\n\nTotal da amostra: ") + st_gastos_dinheiro(sum(l["valor"] for l in configuracao["linhas"])))
        return None

    def coworking_tela_granago(entrega, largura):
        """O app da revisão incorporada, com a etiqueta verde e os ícones da bancada."""
        configuracao = entrega["configuracao"]
        linhas = configuracao["linhas"]
        dentro = largura - 80
        partes = [(0, 0), Solid("#f7f5ff", xysize=(largura, 900)),
                  (0, 0), Solid("#5b3bc4", xysize=(largura, 138)),
                  (40, 21), Solid("#ffffff", xysize=(96, 96)),
                  (46, 27), Transform("images/brands/granago_icon.png", xysize=(84, 84), fit="contain"),
                  (160, 14), letreiro_texto("GranaGo", dentro - 120, 68, 62, "#ffffff", False, True),
                  (160, 80), letreiro_texto(_("Prévia · dados de ensaio"), dentro - 120, 46, 38, "#ffffff", False, True)]
        y = 154
        for modulo in configuracao["ordem"]:
            if modulo == "total":
                total = st_gastos_dinheiro(sum(l["valor"] for l in linhas))
                partes += [(40, y), Fixed(rw_placa("#c9f27a"), xysize=(dentro, 168)),
                           (76, y + 10), letreiro_texto(_("Total do mês"), dentro - 72, 48, 40, "#241b3d", False, True),
                           (76, y + 54), letreiro_texto(total, dentro - 72, 104, 92, "#241b3d", False, True)]
                y += 180
            elif modulo == "lancamentos":
                for linha in linhas:
                    nome = __(linha["nome"]).partition(" · ")[0]
                    partes += [(40, y), Fixed(rw_placa("#ffffff", "#c9f27a"), xysize=(dentro, 100)),
                               (54, y + 12), Fixed(rw_placa("#c9f27a"), xysize=(76, 76)),
                               (68, y + 26), rw_icone(st_gastos_icone(linha["id"]), "#241b3d", 48),
                               (150, y + 10), letreiro_texto(nome, dentro - 450, 80, 52, "#241b3d", False, True),
                               (dentro - 270, y + 10), letreiro_texto(st_gastos_dinheiro(linha["valor"]), 220, 80, 50, "#241b3d", False, True),
                               (dentro - 30, y + 24), rw_icone("lixo", "#5b3bc4", 52)]
                    y += 108
            else:
                partes += [(40, y), Fixed(rw_placa("#ffffff", "#5b3bc4"), xysize=(dentro, 92)),
                           (62, y + 20), rw_icone("volta", "#5b3bc4", 52),
                           (134, y + 8), letreiro_texto(_("Desfazer última alteração"), dentro - 130, 76, 46, "#241b3d", False, True)]
                y += 104
        return Composite((largura, 900), *partes)

    def coworking_tela_material(etapa, largura=960):
        entrega = projeto_entrega("startup") if etapa == "demonstracao" else None
        if entrega:
            return coworking_tela_granago(entrega, largura)
        resumo = coworking_tela_resumo(etapa)
        if resumo is not None:
            # A faixa do Kanban traz a marca sem os dados de exemplo dos cartões.
            marca = Crop((86, 34, 450, 93), "images/artifacts/st_quadro_kanban.png")
            titulo, separador, conteudo = __(resumo).partition("\n")
            if not separador:
                titulo, conteudo = "GranaGo", titulo
            if etapa == "lancamento":
                titulo = __(_("1.0 · quarta")) + " · " + titulo
            elif etapa == "demonstracao" and titulo == "GranaGo":
                titulo = _("Demonstração da entrega")
            return Composite((largura, 900),
                (0, 0), Solid("#322554", xysize=(largura, 900)),
                (24, 24), Solid("#f3effc", xysize=(largura - 48, 852)),
                (64, 48), marca,
                (24, 162), Solid("#6841ba", xysize=(largura - 48, 12)),
                (24, 174), Solid("#ded0fb", xysize=(largura - 48, 156)),
                (68, 178), letreiro_texto(titulo, largura - 136, 140, 82, "#372055", False),
                (64, 360), Solid("#ffffff", xysize=(largura - 128, 470)),
                (64, 360), Solid("#9fc654", xysize=(20, 470)),
                (114, 375), letreiro_texto(conteudo, largura - 215, 420, 77, "#352552"))
        arquivos = {"metricas": "st_painel_metricas", "kanban": "st_quadro_kanban",
                    "lancamento": "st_quadro_kanban", "demonstracao": "st_app_gastos"}
        arquivo = "images/artifacts/" + arquivos[etapa] + ".png"
        if not renpy.loadable(arquivo):
            raise Exception("Artefato do coworking ausente: " + arquivo)
        partes = [(0, 0), Solid("#151827", xysize=(largura, 900)),
                  (0, 120), Fixed(Transform(arquivo, xysize=(largura, 660), fit="contain", align=(0.5, 0.5)), xysize=(largura, 660))]
        if etapa == "lancamento":
            partes += [(40, 25), Text(_("1.0 · quarta"), font="DejaVuSans.ttf", size=70, color="#ffffff")]
        elif etapa == "demonstracao":
            partes += [(40, 25), Text(_("Protótipo GranaGo"), font="DejaVuSans.ttf", size=60, color="#ffffff")]
        return Composite((largura, 900), *partes)

    def _localidade_sem_shader(material, quad, tamanho):
        # Sem GPU, o motor ignora o shader e esticaria o papel sobre a cena toda.
        # Inscreve a peça no plano pelo eixo médio das bordas de cima e de baixo.
        import math
        a, b, c, d = quad
        escala = max(1920.0 / tamanho[0], 1080.0 / tamanho[1])
        cx = 960 + (sum(p[0] for p in quad) / 4 - tamanho[0] / 2) * escala
        cy = 540 + (sum(p[1] for p in quad) / 4 - tamanho[1] / 2) * escala
        giro = math.atan2(b[1] - a[1] + c[1] - d[1], b[0] - a[0] + c[0] - d[0])
        largura = min(math.dist(a, b), math.dist(d, c))
        altura = min((q[1] - p[1]) * math.cos(giro) - (q[0] - p[0]) * math.sin(giro)
                     for p, q in ((a, d), (b, c)))
        tam = max(1, int(largura * escala)), max(1, int(altura * escala))
        peca = Transform(material, xysize=tam, rotate=math.degrees(giro) or None,
                         pos=(round(cx), round(cy)), anchor=(0.5, 0.5))
        return Fixed(peca, xysize=(1920, 1080))

    def _localidade_projecao_dd(st, at, material, quad, tamanho):
        return localidade_material_projetado(material, quad, tamanho), None

    def localidade_material_projetado(material, quad, tamanho=(1536, 1024)):
        # Imagens declaradas no init antecedem a escolha do renderizador.
        if renpy.is_init_phase():
            return DynamicDisplayable(_localidade_projecao_dd, material, quad, tamanho)
        if renpy.display.draw and renpy.get_renderer_info()["renderer"] == "sw":
            return _localidade_sem_shader(material, quad, tamanho)
        h0, h1, h2 = coworking_projecao(quad, tamanho)
        return Transform(material, mesh=True,
            shader="rw.coworking_tela", xysize=(1920, 1080),
            u_rw_project0=h0, u_rw_project1=h1, u_rw_project2=h2)

    def coworking_tela_dinamica(st, at, etapa, plano=None):
        # O plano vem de quando a tela foi mostrada: num corte, a imagem que sai fica no lugar.
        dados = CENARIO_PLANOS.get(plano, {})
        quad, tamanho, largura = dados.get("tela", (COWORKING_TELA_QUAD, (1536, 1024), 960))
        tela = localidade_material_projetado(coworking_tela_material(etapa, largura), quad, tamanho)
        if dados.get("aberto"):
            tela = Fixed(Image(dados["aberto"]), tela, xysize=(1920, 1080))
        return tela, None

    def coworking_tela_mostrar(etapa):
        material = DynamicDisplayable(coworking_tela_dinamica, etapa, plano_nome())
        # O conteúdo pertence ao notebook: personagens continuam na frente dele.
        if cenario_meio():
            # O notebook está sobre a mesa, que fica na frente dos personagens.
            renpy.show("coworking_conteudo", what=material, zorder=NO_MEIO_ZORDER)
            return
        atores = [tag for tag in renpy.get_showing_tags("master") if tag not in ("bg", "coworking_conteudo")]
        renpy.show("coworking_conteudo", what=material, behind=atores)

    def foyer_cartaz_dinamico(st, at, etapa):
        conteudo = localidades_conteudo("foyer", etapa)
        escolhas = favor_estado("cineclube")["escolhas"]
        formato = escolhas.get("formato")
        titulo = {"curta": _("Quando a rua acorda\n12 minutos"),
                  "roda": _("Roda de relatos\nLonga sem data"),
                  "comentada": (_("Sessão comentada\nTrecho autorizado") if escolhas.get("trecho_autorizado") else _("Sessão comentada\nAguardando autorização"))}.get(formato, _("Cineclube\nPrograma em preparação"))
        # A moldura já traz o papel iluminado pelo saguão.
        partes = [(36, 22), letreiro_texto(titulo, 528, 191, 49, "#633321")]
        if conteudo and conteudo.get("imagem"):
            partes += [(40, 240), Transform(conteudo["imagem"], xysize=(520, 600), fit="contain")]
        else:
            # Uma imagem de divulgação não confirma formato, licença ou sessão.
            partes += [(40, 240), Transform("images/favores/artefatos/cine_quadro_portao.png", xysize=(520, 480), fit="contain"),
                       (40, 747), letreiro_texto(_("Imagem de divulgação\nPrograma a confirmar"), 520, 126, 35, "#523828")]
        material = Composite((600, 900), *partes)
        quad = ((1221, 233), (1411, 172), (1411, 506), (1221, 500))
        return localidade_material_projetado(material, quad), None

    def foyer_cartaz_mostrar(etapa):
        atores = [tag for tag in renpy.get_showing_tags("master") if tag not in ("bg", "foyer_cartaz")]
        renpy.show("foyer_cartaz", what=DynamicDisplayable(foyer_cartaz_dinamico, etapa), behind=atores)
