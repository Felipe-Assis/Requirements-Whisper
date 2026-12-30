init -1 python:
    from functools import lru_cache as _luz_cache

    # Na textura da pose já composta, olhos e boca recebem a mesma luz da pele.
    # A cor é pré-multiplicada pelo alfa. O recorte nunca aumenta a silhueta.
    renpy.register_shader("rw.luz", variables="""
        uniform sampler2D tex0;
        varying vec2 v_tex_coord;
        uniform vec4 u_luz_tom;
        uniform vec3 u_luz_fonte;
        uniform vec4 u_luz_plano;
        uniform vec4 u_luz_rosto;
    """, fragment_250="""
        vec2 uv = v_tex_coord;
        float lado = u_luz_plano.x;
        float y = clamp((uv.y - .015) / .97, 0., 1.);
        float x = lado * (uv.x - u_luz_tom.w) * 2.4;
        x = clamp(mix(x, 1. - 3. * y, u_luz_plano.w), -1., 1.);
        float luz = (.15 + .85 * pow(clamp(.5 + x * .68, 0., 1.), 1.7)) * (1. - .52 * y);
        float sombra = u_luz_plano.y * clamp(.18 - .9 * x + .42 * y, 0., 1.);
        vec3 original = gl_FragColor.rgb;
        float a = gl_FragColor.a;
        float brilho = clamp(dot(original, vec3(255. / 264.)), .1 * a, a);
        vec3 cor = original * u_luz_tom.rgb * (1. - sombra) + u_luz_fonte * luz * brilho;
        vec2 d = (uv - u_luz_rosto.xy) / u_luz_rosto.zw;
        cor = mix(cor, original, .62 * exp(-.87 * dot(d, d)));
        if (u_luz_plano.z > 0.) {
            float borda = max(0., a - texture2D(tex0, uv + vec2(lado * .003, -.001)).a);
            float peso = u_luz_plano.z * borda * clamp(.6 + x * .82, 0., 1.) * pow(1. - y, 1.2);
            vec3 reflexo = u_luz_fonte.b > u_luz_fonte.r ? vec3(.65, .84, 1.) : vec3(1., .78, .45);
            cor += max(reflexo * a - cor, vec3(0.)) * peso;
        }
        gl_FragColor.rgb = min(cor, vec3(a));
    """)

    @_luz_cache(maxsize=128)
    def luz_rosto(arquivo):
        olhos = ROSTOS.get(arquivo, {}).get("olhos")
        if not olhos:
            return (.5, .12, .18, .15)
        x, y = olhos["pos"]
        w, h = renpy.image_size(olhos["arquivo"])
        return ((x + w / 2) / 1024, (y + h / 2) / 1536, .93 * w / 1024, 1.16 * w / 1536)

    def luz_com_shader(info):
        # O gl2 do SDK 8.5.3 informa "models", apesar do singular no manual.
        gpu = info.get("gpu_name", "").lower()
        return info.get("models", info.get("model", False)) and not any(
            s in gpu for s in ("llvmpipe", "softpipe", "swiftshader", "basic render"))

    def luz_aplicar(trans, tag):
        dados = LUZ_PLANOS.get(plano_nome())
        if dados and (dados[0] is None or retrato_remoto in (renpy.get_at_list(tag, layer="master") or [])):
            dados = None
        shader = dados and luz_com_shader(renpy.get_renderer_info())
        if not shader and trans.shader == "rw.luz":
            trans.shader = None
            trans.mesh = False
            trans.nearest = None
        if not dados:
            return

        tom, lado, fonte, sombra, recorte, teto, forca = dados
        if not shader:
            mat = TintMatrix(Color(rgb=tuple(1.0 - .5 * (1.0 - c) for c in tom)))
            trans.matrixcolor = trans.matrixcolor * mat if trans.matrixcolor else mat
            return

        pose = trans.child
        while isinstance(pose, Transform):
            pose = pose.child
        pose = getattr(pose, "target", pose)
        # A posição já reduziu o desenho. Não interpolar os traços outra vez.
        trans.nearest = True
        trans.mesh = True
        trans.shader = "rw.luz"
        arquivo = getattr(pose, "filename", None)
        trans.u_luz_rosto = luz_rosto(arquivo)
        # Na pose apoiada, o corpo e o braço ocupam x=226..987 no desenho de 1024.
        eixo = .592 if arquivo == "images/characters/co_legado/apoiado.png" else .5
        trans.u_luz_tom = tuple(1.0 - (1.0 - c) * forca for c in tom) + (eixo,)
        trans.u_luz_fonte = tuple(c * forca / 255.0 for c in fonte)
        trans.u_luz_plano = (float(lado), sombra * forca, recorte * (1.35 if forca > 1 else 1), teto)
