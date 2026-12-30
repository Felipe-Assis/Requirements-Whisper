init python:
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
            // Mesmo no passo mais largo, reserve espaço para unir as pernas aos poucos.
            float quadril = max((pe.y + outro.y) * .5, max(pe.y, outro.y) - .14 * raio.y);
            float junta = clamp((p.y - pe.y - .30 * raio.y) / max(1., .22 * raio.y + quadril - pe.y), 0., 1.);
            float base = mix(pe.y, quadril, junta);
            float h = (p.y - base) / raio.y;
            float x = p.x - raio.x * h;
            if (h < -.04 || h > 1.06) return 0.;
            x += pe.w * clamp(4. * h, 0., 1.20) * (1. - smoothstep(0., 1., junta));
            x = centro + (x - centro) / (1. + .13 * h);
            // Cada recorte cobre a linha comum e se apaga aos poucos do outro lado.
            float borda = 1.;
            float lado = sign(pe.x - centro);
            if ((x - centro) * lado < 0.) {
                float linha = centro + raio.x * (p.y - quadril) / raio.y;
                float distancia = min((centro - x) * lado, (linha - p.x) * lado * raio.y / length(raio));
                borda = 1. - smoothstep(0., 6., distancia);
                if (borda <= 0.) return 0.;
                x = centro;
            }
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
            return a * borda * .147 * (1. - .45 * smoothstep(.0, 1.06, h));
        }
    """, fragment_300="""
        vec2 p = v_tex_coord * vec2(2048., 420.) + vec2(-512., 1340.);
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
            # Ao carregar, o ATL de fala_foco pode ser outra instância.
            contexto = getattr(getattr(imagem, "context", None), "context", {})
            if contexto.get("tag") != tag:
                posicao = imagem
            imagem = imagem.child
        imagem = getattr(imagem, "target", None) or imagem
        return getattr(imagem, "filename", None), posicao

    def sombra_projetar(arquivo, lugar, piso, solas):
        raio, cor, forca = piso
        desenho = Transform(arquivo, shader="rw.sombra_piso", mesh=True,
            pos=(-512, 1340), xysize=(2048, 420), u_pe_a=solas[0], u_pe_b=solas[1],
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
                solas = SOMBRA_SOLAS.get(arquivo) if piso and isinstance(arquivo, str) else None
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
