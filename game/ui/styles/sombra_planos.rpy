init python:
    from functools import lru_cache as _sombra_cache

    @_sombra_cache(maxsize=256)
    def sombra_solas(arquivo):
        # Só as poses de corpo inteiro têm o piso nesta faixa da arte.
        pose = renpy.load_surface(arquivo)
        if pose.get_size() != (1024, 1536):
            return None
        base = 1380 + pose.subsurface((0, 1380, 1024, 156)).get_bounding_rect(min_alpha=128).bottom
        if not 1380 < base < 1536:
            return None

        # Procura o vão entre os sapatos. Um pé pode estar mais alto que o outro.
        for altura in (54, 78, 36, 100):
            faixa = [x for x in range(0, 1024, 4) if pose.get_at((x, base - altura))[3] >= 128]
            vao, meio = max(((b - a, (a + b) // 2) for a, b in zip(faixa, faixa[1:])), default=(0, 0))
            if vao >= 12:
                break
        else:
            return None

        pes = []
        for inicio, largura in ((0, meio), (meio, 1024 - meio)):
            parte = pose.subsurface((inicio, base - 94, largura, 94))
            sola = parte.get_bounding_rect(min_alpha=128)
            if not 42 <= sola.width <= 236 or sola.height < 36:
                return None
            x = inicio + sola.centerx
            y = base - 94 + sola.bottom - 6
            # A inclinação da canela na arte não muda a direção da luz no piso.
            esquerda = max(inicio, int(x) - 150)
            direita = min(inicio + largura, int(x) + 150)
            perna = pose.subsurface((esquerda, y - 380, direita - esquerda, 8)).get_bounding_rect(min_alpha=128)
            desvio = esquerda + perna.centerx - x if 32 < perna.width < 175 else 0
            pes.append((x, y, sola.width * .54, desvio))
        return tuple(pes)

    renpy.register_shader("rw.sombra_piso", variables="""
        uniform sampler2D tex0;
        varying vec2 v_tex_coord;
        uniform vec4 u_pe_a;
        uniform vec4 u_pe_b;
        uniform vec2 u_raio;
        uniform vec4 u_piso;
    """, fragment_functions="""
        float apoio(vec2 p, vec4 pe) {
            vec2 v = (p - pe.xy) / vec2(pe.z, 16.);
            return exp(-dot(v, v));
        }
        float projeta(vec2 p, vec4 pe, vec4 outro, vec2 raio, sampler2D pose) {
            // As duas solas partem de alturas próprias e se unem no quadril.
            float centro = (pe.x + outro.x) * .5;
            float quadril = (pe.y + outro.y) * .5;
            float junta = clamp((p.y - pe.y - .30 * raio.y) / max(1., .22 * raio.y + quadril - pe.y), 0., 1.);
            float base = mix(pe.y, quadril, junta);
            float h = (p.y - base) / raio.y;
            float x = p.x - raio.x * h;
            x += pe.w * clamp(4. * h, 0., 1.20) * (1. - smoothstep(0., 1., junta));
            x = centro + (x - centro) / (1. + .13 * h);
            if (h < -.04 || h > 1.06 || (x - centro) * (pe.x - centro) < 0.) return 0.;
            vec2 uv = vec2(x, base - h * 1500.) / vec2(1024., 1536.);
            if (uv.x < 0. || uv.x > 1. || uv.y < 0. || uv.y > 1.) return 0.;
            vec2 r = vec2(.001, .0015) + max(h, 0.) * vec2(.013, .0225);
            float a = 0.;
            for (int i = -2; i <= 2; ++i) {
                for (int j = -2; j <= 2; ++j) {
                    vec2 d = vec2(float(i), float(j));
                    a += texture2D(pose, uv + r * d).a * exp(-.45 * dot(d,d));
                }
            }
            return a * .147 * (1. - .45 * smoothstep(.0, 1.06, h));
        }
    """, fragment_300="""
        vec2 p = v_tex_coord * vec2(2048., 380.) + vec2(-512., 1380.);
        float a = max(projeta(p, u_pe_a, u_pe_b, u_raio, tex0),
                      projeta(p, u_pe_b, u_pe_a, u_raio, tex0));
        float contato = max(apoio(p, u_pe_a), apoio(p, u_pe_b));
        float peso = min(.86, u_piso.a * (a + 1.55 * contato));
        gl_FragColor = vec4(u_piso.rgb * (1. - .52 * contato) * peso, peso);
    """)

    def sombra_pose(tag):
        # Um show sem "at" conserva a posição na imagem, mas esvazia get_at_list.
        posicao = None
        imagem = renpy.game.context().scene_lists.get_displayable_by_tag("master", tag)
        while isinstance(imagem, renpy.display.motion.Transform):
            posicao = imagem
            imagem = imagem.child
        imagem = getattr(imagem, "target", None) or imagem
        return getattr(imagem, "filename", None), posicao

    def sombra_projetar(arquivo, lugar, piso, solas):
        raio, cor, forca = piso
        desenho = Transform(arquivo, shader="rw.sombra_piso", mesh=True,
            pos=(-512, 1380), xysize=(2048, 380), u_pe_a=solas[0], u_pe_b=solas[1],
            u_raio=raio, u_piso=tuple(c / 255. for c in cor) + (forca,))
        # A mesma caixa de 1024 × 1536 e o mesmo movimento da pessoa.
        sombra = lugar(child=Fixed(desenho, xysize=(1024, 1536)))
        # Quem já estava andando não volta à porta quando entra outra pessoa.
        sombra.take_state(lugar)
        sombra.take_execution_state(lugar)
        return sombra

    def sombra_sincroniza(plano, mancha):
        piso = SOMBRA_PLANOS.get(plano)
        if piso and not luz_com_shader(renpy.get_renderer_info()):
            piso = None
        itens = []
        if piso or mancha:
            for tag in sorted(renpy.get_showing_tags("master")):
                arquivo, lugar = sombra_pose(tag)
                if lugar is None or getattr(lugar, "atl", None) is retrato_remoto.atl:
                    continue
                pos = getattr(getattr(lugar, "context", None), "context", {})
                antigo = mancha and set(pos) == {"x", "y", "z"}
                solas = None
                if piso and isinstance(arquivo, str) and arquivo.startswith(("images/characters/", "images/planos_g2/pessoas/")):
                    solas = sombra_solas(arquivo)
                if solas:
                    z = pos.get("z")
                    if getattr(lugar, "atl", None) is chegada_a.atl:
                        if 335 + (min(p[1] for p in solas) - 200) * z > config.screen_height:
                            continue
                    elif getattr(lugar, "atl", None) is planos_pessoa.atl:
                        if pos["y"] - (1536 - min(p[1] for p in solas)) * z > config.screen_height:
                            solas = None
                if solas or antigo:
                    itens.append((tag, arquivo, lugar, solas))

        anterior = renpy.game.context().scene_lists.get_displayable_by_tag("master", "planos_sombra")
        chave = (piso, itens)
        if anterior is not None and getattr(anterior, "piso_chave", None) == chave:
            return
        if anterior is not None:
            renpy.hide("planos_sombra")
        if not itens:
            return
        sombras = []
        for tag, arquivo, lugar, solas in itens:
            if solas:
                sombras.append(sombra_projetar(arquivo, lugar, piso, solas))
            else:
                pos = lugar.context.context
                z = pos["z"]
                sombras.append(Transform("images/planos/sombra.webp", zoom=z * 1.6, anchor=(0.5, 0.5),
                    pos=(pos["x"], int(pos["y"] - 30 * z))))
        grupo = Fixed(*sombras, xysize=(config.screen_width, config.screen_height))
        renpy.show("planos_sombra", what=grupo,
                   behind=[t for t in renpy.get_showing_tags("master") if t not in CAM25_NO_FUNDO])
        renpy.game.context().scene_lists.get_displayable_by_tag("master", "planos_sombra").piso_chave = chave
