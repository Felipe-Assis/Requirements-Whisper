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

    def coworking_tela_material(etapa, largura=960):
        resumo = coworking_tela_resumo(etapa)
        if resumo is not None:
            titulo = _("1.0 · quarta\n") if etapa == "lancamento" else ""
            return Composite((largura, 900), (0, 0), Solid("#151827", xysize=(largura, 900)),
                (40, 35), Text(titulo + resumo, size=42, color="#ffffff", xmaximum=largura - 80))
        arquivos = {"metricas": "st_painel_metricas", "kanban": "st_quadro_kanban",
                    "lancamento": "st_quadro_kanban", "demonstracao": "st_app_gastos"}
        arquivo = "images/artifacts/" + arquivos[etapa] + ".png"
        if not renpy.loadable(arquivo):
            raise Exception("Artefato do coworking ausente: " + arquivo)
        partes = [(0, 0), Solid("#151827", xysize=(largura, 900)),
                  (0, 120), Fixed(Transform(arquivo, xysize=(largura, 660), fit="contain", align=(0.5, 0.5)), xysize=(largura, 660))]
        if etapa == "lancamento":
            partes += [(40, 25), Text(_("1.0 · quarta"), size=70, color="#ffffff")]
        elif etapa == "demonstracao":
            partes += [(40, 25), Text(_("Protótipo GranaGo"), size=60, color="#ffffff")]
        return Composite((largura, 900), *partes)

    def localidade_material_projetado(material, quad, tamanho=(1536, 1024)):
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
        partes = [(0, 0), Solid("#eee2c9", xysize=(600, 900)),
                  (35, 35), Text(titulo, size=42, color="#30291f", xmaximum=530, text_align=0.5)]
        if conteudo and conteudo.get("imagem"):
            partes += [(40, 240), Transform(conteudo["imagem"], xysize=(520, 600), fit="contain")]
        else:
            # Uma imagem de divulgação não confirma formato, licença ou sessão.
            partes += [(40, 240), Transform("images/favores/artefatos/cine_quadro_portao.png", xysize=(520, 480), fit="contain"),
                       (40, 770), Text(_("Imagem de divulgação\nPrograma a confirmar"), size=30, color="#30291f", xmaximum=520, text_align=0.5)]
        material = Composite((600, 900), *partes)
        quad = ((1221, 233), (1411, 172), (1411, 506), (1221, 500))
        return localidade_material_projetado(material, quad), None

    def foyer_cartaz_mostrar(etapa):
        atores = [tag for tag in renpy.get_showing_tags("master") if tag not in ("bg", "foyer_cartaz")]
        renpy.show("foyer_cartaz", what=DynamicDisplayable(foyer_cartaz_dinamico, etapa), behind=atores)
