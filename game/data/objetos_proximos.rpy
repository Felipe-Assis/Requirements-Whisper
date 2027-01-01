# Recortes de 1920 × 1080 com desfoque na arte. Só entram no plano escolhido,
# sem registrar o fundo inteiro em CENARIO_FRENTE.
define OBJETOS_PROXIMOS = {
    "luminaria": 300, "flores": 345, "bandeirinhas": 330, "folhagem": 310,
    "compasso": 305, "lampadas": 320, "jiboia": 300, "pregador": 320,
}

transform objeto_trecho(t):
    pause t
    linear 0.2 alpha 0.0

init python:
    def objeto_foco(objeto, x, y, z, t, desfoque=2.0, deslocamento=0):
        """Como cam25_foco. Ao encerrar o plano, retire objeto_perto da camada frente."""
        cam25_foco(x, y, z, t=t, desfoque=desfoque)
        # Sem transição, a frente do lugar anterior ainda está aqui, e a troca dela na próxima fala levaria o objeto junto.
        frente_sincroniza()
        arte = Image("images/perto/%s.png" % objeto)
        if deslocamento:
            arte = Composite((1920, 1080), (deslocamento, 0), arte)
        if plano_nome().endswith("_noite") and objeto != "lampadas":
            arte = Transform(arte, matrixcolor=TintMatrix("#aeb0cb"))

        # A mochila pode abrir durante a própria fala, sem avançar o roteiro.
        detalhe = ConditionSwitch("hud_avisos_esperam()", Null(), "True", arte)
        tempo = cam_tempo(t) if persistent.vida_movimento else 0
        renpy.show(("objeto_perto", objeto), what=detalhe, layer="frente",
                   at_list=[objeto_trecho(tempo)] if tempo else [])
        if persistent.vida_movimento:
            # Mesma projeção de frente_camera25, só para a frente deste plano.
            px, py, pz = cam25_posicao(x, y, z)
            d = config.perspective[1]
            ate = d - OBJETOS_PROXIMOS[objeto] + pz
            movimento = frente_move(-px * d / ate, -py * d / ate, (ate - pz) / ate, 0.0, tempo)
            renpy.show_layer_at([movimento], layer="frente", camera=True)
