# Ícones de traço branco em gui/icones, tingidos na hora. ✓ e ▶ vêm daqui para não
# dependerem da fonte. Quem usa um ícone sozinho num botão precisa dar o alt.
init -1 python:
    def rw_icone(nome, cor="#ffffff", tam=38, **posicao):
        return Transform("gui/icones/" + nome + ".svg", matrixcolor=TintMatrix(cor),
                         xysize=(tam, tam), fit="contain", **posicao)

    # Placa e contorno saem de uma peça só. Com peças separadas, o canto do contorno engordava
    # e as emendas apareciam em janelas de escala quebrada.
    renpy.register_shader("rw.placa", variables="""
        uniform vec4 u_rw_cor;
        uniform vec4 u_rw_borda;
        uniform float u_rw_grossura;
        uniform vec2 u_model_size;
        uniform vec2 u_virtual_size;
        uniform vec2 u_drawable_size;
        attribute vec4 a_position;
        varying vec2 v_rw_ponto;
    """, vertex_300="""
        v_rw_ponto = a_position.xy;
    """, fragment_300="""
        vec2 rw_metade = u_model_size * 0.5;
        float rw_raio = min(16.0, min(rw_metade.x, rw_metade.y));
        vec2 rw_q = abs(v_rw_ponto - rw_metade) - rw_metade + rw_raio;
        float rw_fora = length(max(rw_q, 0.0)) + min(max(rw_q.x, rw_q.y), 0.0) - rw_raio;
        float rw_ponto_tela = u_virtual_size.x / u_drawable_size.x;
        float rw_miolo = clamp(0.5 - (rw_fora + u_rw_grossura) / rw_ponto_tela, 0.0, 1.0);
        vec4 rw_tinta = mix(u_rw_borda, u_rw_cor, rw_miolo);
        gl_FragColor = vec4(rw_tinta.rgb * rw_tinta.a, rw_tinta.a) * clamp(0.5 - rw_fora / rw_ponto_tela, 0.0, 1.0);
    """)

    def rw_placa(cor, borda=None, foco=False):
        """Fundo de cantos arredondados que estica com o conteúdo."""
        # Sem shader (renderizador de reserva), sobra a cor lisa, sem cantos.
        return Transform(Solid(cor), mesh=True, shader="rw.placa",
                         u_rw_cor=Color(cor).rgba, u_rw_borda=Color(borda or cor).rgba,
                         u_rw_grossura=(6.0 if foco else 3.0) if borda else 0.0)

    def rw_marcas(cor, foco=False, marcado=False, x=14):
        """✓ do que está escolhido, na altura da letra e junto dela, e ▶ de quem está com o foco.
        O ✓ ocupa 28 pixels a partir de x: o botão abre esse espaço com selected_padding."""
        partes = []
        if marcado:
            partes.append(rw_icone("visto", cor, 28, xpos=x, yalign=0.5))
        if foco:
            partes.append(rw_icone("foco", cor, 11, xpos=4, yalign=0.5))
        return Fixed(*partes)
