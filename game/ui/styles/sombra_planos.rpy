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

    # Quem traz o próprio assento: a área entre os pés do banco segue a luz até a altura do
    # assento, junto com o corpo e os calçados.
    renpy.register_shader("rw.sombra_assento", variables="""
        varying vec2 v_tex_coord;
        uniform vec4 u_frente;
        uniform vec4 u_fundo;
        uniform vec4 u_corpo;
        uniform vec4 u_pe_a;
        uniform vec4 u_pe_b;
        uniform vec2 u_raio;
        uniform vec2 u_canto;
        uniform float u_alto;
        uniform vec4 u_piso;
    """, fragment_functions="""
        float dentro(vec2 p, vec2 a, vec2 b) {
            vec2 e = b - a;
            return (e.y * (p.x - a.x) - e.x * (p.y - a.y)) / length(e);
        }
        float canela(vec2 p, vec3 pe, vec2 raio) {
            float a = 0.;
            for (int i = 0; i < 5; ++i) {
                float t = float(i) / 4.;
                vec2 v = (p - pe.xy - raio * 330. * t) / vec2(pe.z * (1. - .2 * t), pe.z * .30);
                a = max(a, (1. - smoothstep(.5, 1.35, length(v))) * (1. - .25 * t));
            }
            return a;
        }
        float toque(vec2 p, vec2 c, vec2 r) {
            vec2 v = (p - c) / r;
            return exp(-dot(v, v));
        }
    """, fragment_300="""
        vec2 p = v_tex_coord * vec2(2048., 860.) + u_canto;
        float a = max(canela(p, u_pe_a.xyz, u_raio), canela(p, u_pe_b.xyz, u_raio));
        for (int i = 0; i < 9; ++i) {
            float t = float(i) / 8.;
            vec2 q = p - u_raio * u_alto * t;
            float d = min(min(dentro(q, u_frente.xy, u_frente.zw), dentro(q, u_frente.zw, u_fundo.xy)),
                          min(dentro(q, u_fundo.xy, u_fundo.zw), dentro(q, u_fundo.zw, u_frente.xy)));
            float s = 14. + 20. * t;
            a = max(a, smoothstep(-s, s, d) * (1. - .12 * t));
        }
        if (u_corpo.z > 0.) {
            for (int i = 0; i < 13; ++i) {
                float t = float(i) / 12.;
                float w = u_corpo.z * (1. - .45 * t) * (1. + .25 * t);
                vec2 v = (p - u_corpo.xy - u_raio * u_corpo.w * t) / vec2(w, w * .30);
                a = max(a, (1. - smoothstep(.55, 1.25, length(v))) * (1. - .45 * t));
            }
        }
        float contato = max(toque(p, u_pe_a.xy, vec2(u_pe_a.z, 16.)), toque(p, u_pe_b.xy, vec2(u_pe_b.z, 16.)));
        vec2 base = vec2(46., 15.);
        contato = max(contato, .8 * max(max(toque(p, u_frente.xy, base), toque(p, u_frente.zw, base)),
                                        max(toque(p, u_fundo.xy, base), toque(p, u_fundo.zw, base))));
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

    def sombra_piso_do_plano(plano):
        return SOMBRA_PLANOS.get(plano) if luz_com_shader(renpy.get_renderer_info()) else None

    def sombra_assento(arquivo, piso, vazio=False):
        """Sombra do assento e de quem está nele, na escala e a partir do canto da arte."""
        raio, cor, forca = piso
        pes, alto, corpo, calcados = SOMBRA_ASSENTOS[arquivo]
        if vazio or not corpo:
            corpo, calcados = (0, 0, 0, 0), (pes[0] + (46,), pes[1] + (46,))
        largura, altura = renpy.image_size(arquivo)
        canto = (largura // 2 - 1024, altura - 636)
        return Transform(Solid("#fff"), shader="rw.sombra_assento", mesh=True,
            pos=canto, xysize=(2048, 860), u_canto=canto, u_frente=pes[0] + pes[1], u_fundo=pes[2] + pes[3],
            u_corpo=corpo, u_pe_a=calcados[0] + (0,), u_pe_b=calcados[1] + (0,), u_alto=float(alto),
            u_raio=(raio[0] / 1500., raio[1] / 1500.), u_piso=tuple(c / 255. for c in cor) + (forca,))

    def sombra_projetar(arquivo, lugar, piso, solas):
        if arquivo in SOMBRA_ASSENTOS:
            caixa = renpy.image_size(arquivo)
            desenho = sombra_assento(arquivo, piso)
        else:
            raio, cor, forca = piso
            caixa = renpy.image_size(arquivo)
            # O recorte menor é medido e projetado na altura das outras poses, centrado na folha.
            escala = 1536. / caixa[1]
            folha = arquivo if caixa == (1024, 1536) else Composite(
                (1024, 1536), (int(512 - caixa[0] * escala / 2), 0), Transform(arquivo, zoom=escala))
            desenho = Transform(folha, shader="rw.sombra_piso", mesh=True,
                pos=(-512, 1340), xysize=(2048, 420), u_pe_a=solas[0], u_pe_b=solas[1],
                u_raio=raio, u_piso=tuple(c / 255. for c in cor) + (forca,))
            if folha is not arquivo:
                desenho = Transform(Fixed(desenho, xysize=(1024, 1536)), zoom=1 / escala, xpos=int(caixa[0] / 2 - 512 / escala))
        # A mesma caixa e o mesmo movimento da pessoa.
        sombra = lugar(child=Fixed(desenho, xysize=caixa))
        # Quem já estava andando não volta à porta quando entra outra pessoa.
        sombra.take_state(lugar)
        sombra.take_execution_state(lugar)
        return sombra

    def sombra_sincroniza(plano, mancha):
        piso = sombra_piso_do_plano(plano)
        itens = []
        if piso or mancha:
            for tag in sorted(renpy.get_showing_tags("master")):
                arquivo, lugar = sombra_pose(tag)
                arquivo = arquivo if isinstance(arquivo, str) else None
                # No telefone e atrás do balcão os pés não aparecem.
                if lugar is None or getattr(lugar, "atl", None) in (retrato_remoto.atl, sa_balcao_perto.atl, recepcao_balcao.atl):
                    continue
                pos = getattr(getattr(lugar, "context", None), "context", {})
                antigo = mancha and set(pos) == {"x", "y", "z"}
                medidas = SOMBRA_ASSENTOS if arquivo in SOMBRA_ASSENTOS else SOMBRA_SOLAS
                solas = medidas.get(arquivo) if piso else None
                if solas and medidas is SOMBRA_SOLAS:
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
                x, y, largo = 0, -30, 1.6
                if arquivo in SOMBRA_ASSENTOS:
                    # Sem a projeção, a mancha fica entre os pés do banco.
                    pes = SOMBRA_ASSENTOS[arquivo][0]
                    largura, altura = renpy.image_size(arquivo)
                    x, y = sum(p[0] for p in pes) / 4. - largura / 2., sum(p[1] for p in pes) / 4. - altura
                    largo = 1.3 * (max(p[0] for p in pes) - min(p[0] for p in pes)) / renpy.image_size("images/planos/sombra.webp")[0]
                sombras.append(Transform("images/planos/sombra.webp", zoom=z * largo, anchor=(0.5, 0.5),
                    pos=(int(pos["x"] + x * z), int(pos["y"] + y * z))))
        grupo = Fixed(*sombras, xysize=(config.screen_width, config.screen_height))
        renpy.show("planos_sombra", what=grupo,
                   behind=[t for t in renpy.get_showing_tags("master") if t not in CAM25_NO_FUNDO])
        renpy.game.context().scene_lists.get_displayable_by_tag("master", "planos_sombra").piso_chave = chave
