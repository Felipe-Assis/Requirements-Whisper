# camera25d.rpy
# -------------------------------
# CÂMERA 2.5D (3D Stage do Ren'Py): paralaxe entre fundo e personagens
# -------------------------------
# Nada aqui muda uma cena até ser chamado. Uso (processo e medidas em
# docs/camera25d/processo.md):
#     scene bg escritorio_interior_tarde
#     show developer_requirements neutral at left_zoom
#     $ cam25_foco(0.2)      # aproxima de quem está à esquerda
#     ...
#     $ cam25_foco(0.8)      # desliza para a direita
#     ...
#     $ cam25_sai()          # obrigatório na mesma cena, antes de artefato
#
# O fundo vai para longe e os personagens continuam no plano da tela (z = 0).
# Com a câmera parada no centro o quadro é igual ao da cena 2D, por isso ligar
# e desligar não dá salto. Vale para fundo de tela cheia com a tag bg.
# Usa o mesmo cam_ativo de cam_foco. Trocar de câmera sem sair da anterior
# funciona, mas com um corte seco para o neutro.

# True quando a última câmera usada foi esta, inclusive enquanto ela volta.
default cam25_camera = False

# O zzoom devolve ao fundo o tamanho que a distância tirou. O motor só o aplica
# se o fundo for desenhado com a perspectiva já ligada; por isso cam25_foco
# mostra o fundo de novo em vez de a cena declarar a profundidade.
transform cam25_fundo(prof, b, t):
    subpixel True
    xalign 0.5 yalign 0.5
    zpos -prof zzoom True
    ease t blur b

# Volta ao plano da tela antes de a perspectiva sair (cam25_volta espera mais).
transform cam25_fundo_volta(t):
    subpixel True
    xalign 0.5 yalign 0.5
    ease t blur 0.0
    zpos 0.0 zzoom False

# xoffset/yoffset em vez de xpos/ypos: partem de 0, não de None.
transform cam25_move(x, y, z, t):
    subpixel True
    perspective True
    ease t xoffset x yoffset y zpos z

transform cam25_volta(t):
    subpixel True
    ease t xoffset 0.0 yoffset 0.0 zpos 0.0
    pause 0.1
    perspective None

# O fundo e o que é desenhado sobre ele numa imagem do tamanho da tela: os dois
# recuam juntos. Fora daqui, um objeto se move com os personagens.
define CAM25_NO_FUNDO = ("bg", "cena_olhar_adereco", "quadro_cena", "coworking_conteudo",
                         "polo_pauta", "saude_entrevista", "campus_aula_material")

init python:

    def cam25_posicao(x, y, z):
        """Posição da câmera (pixels) para ampliar os personagens z vezes
        mirando (x, y), em frações da tela."""
        d = config.perspective[1]
        # Com o fundo do tamanho da tela, este é o maior deslocamento sem borda
        # vazia, seja qual for a profundidade do fundo.
        limite = 0.5 * (1.0 - 1.0 / z)
        px = min(limite, max(-limite, x - 0.5)) * config.screen_width
        py = min(limite, max(-limite, y - 0.5)) * config.screen_height
        return px, py, d / z - d

    def cam25_mostra_fundo(transform):
        # Fundo com "at" próprio tem enquadramento da cena: fica como está,
        # sem paralaxe. Os transforms daqui são reconhecidos pelo arquivo.
        for t in renpy.get_at_list("bg", layer="master") or []:
            if "camera25d" not in str(getattr(getattr(t, "atl", None), "loc", "")):
                return
        # Num plano com móvel, o adereço está pousado nele, e não no fundo. Quadro e telão são da parede.
        for tag in (("bg", "quadro_cena", "demoday_slide") if cenario_meio() else CAM25_NO_FUNDO):
            # O nome não basta: várias cenas usam what= ou scene expression ... as bg.
            # Tira os transforms e reaproveita o próprio fundo que está na tela.
            fundo = renpy.game.context().scene_lists.get_displayable_by_tag("master", tag)
            lugar = fundo.get_placement() if fundo is not None else None
            while isinstance(fundo, renpy.display.motion.Transform):
                fundo = fundo.child
            if fundo is not None:
                if tag == "bg":
                    fundo = frente_fundo_limpo() or fundo
                if not isinstance(fundo, renpy.display.layout.MultiBox):
                    # Há fundo mais alto que a tela, preso ao topo ou embaixo; a caixa do
                    # tamanho da tela o mantém onde a cena o desenhou.
                    fundo = Fixed(Transform(fundo, ypos=lugar[1] or 0, yanchor=lugar[3] or 0))
                renpy.show((tag,) + (renpy.get_attributes(tag, layer="master") or ()), what=fundo, at_list=[transform])

    def cam25_corta():
        """Desliga na hora, mesmo no meio da volta. Sem efeito se a última
        câmera usada foi a 2D."""
        if store.cam25_camera:
            cam_mostra([])
            fundo = renpy.game.context().scene_lists.get_displayable_by_tag("master", "bg")
            # Com a volta já terminada o fundo está no lugar: não mexe nele.
            if store.cam_ativo or (isinstance(fundo, renpy.display.motion.Transform) and fundo.state.zpos):
                cam25_mostra_fundo(cam25_fundo_volta(0))
            store.cam_ativo = False
        store.cam25_camera = False

    def cam25_foco(x=0.5, y=0.3, z=1.10, t=1.4, prof=1200.0, desfoque=2.0):
        """Aproxima ou desliza a câmera. Par de cam25_sai(). Segue as
        preferências de movimento e de transições."""
        if not persistent.vida_movimento:
            cam25_sai(0)
            return
        t = cam_tempo(t)
        if not store.cam25_camera:
            # Sem isto a perspectiva herdaria o zoom e o deslocamento da 2D.
            cam_mostra([])
        px, py, pz = cam25_posicao(x, y, z)
        renpy.show_layer_at([cam25_move(px, py, pz, t=t)], layer="master", camera=True)
        frente_camera25(px, py, pz, t, prof, desfoque)
        cam25_mostra_fundo(cam25_fundo(prof, desfoque, t))
        store.cam_ativo = store.cam25_camera = True

    def cam25_sai(t=1.0):
        """Volta ao neutro e desliga a perspectiva. Pode ser chamada sem cam25_foco."""
        t = cam_tempo(t)
        if store.cam_ativo and not store.cam25_camera:
            cam_reset(t)
        elif not t:
            cam25_corta()
        elif store.cam_ativo:
            renpy.show_layer_at([cam25_volta(t)], layer="master", camera=True)
            for camada in ("quarto", "meio", "frente"):
                renpy.show_layer_at([frente_volta(t)], layer=camada, camera=True)
            cam25_mostra_fundo(cam25_fundo_volta(t))
        store.cam_ativo = False
