# cenario_frente.rpy
# -------------------------------
# PRIMEIRO PLANO DOS CENÁRIOS (camada na frente dos personagens)
# -------------------------------
# Um cenário com entrada em CENARIO_FRENTE ganha a camada sozinho, em qualquer
# cena, e a perde quando o fundo muda. Ela some enquanto há CG ou artefato.
# As câmeras (cam_foco e cam25_foco) a movem junto; a 2.5D a trata como mais
# próxima que os personagens, então ela corre mais que eles.
#
# "arquivo" (opcional se houver "mesa"): imagem com transparência, 1920x1080, nas laterais da tela. A caixa
# de fala cobre os 40% de baixo; rosto e mãos dos personagens ficam livres.
# "perto": distância à frente dos personagens. "desfoque": só com a câmera ativa.
# "mesa" (opcional): móvel entre o personagem e o primeiro plano, que passa na
# frente do corpo dele; fica na camada "mesa".
# "tom" (opcional): multiplica as cores, para a mesma camada servir à noite.
init python:
    CENARIO_FRENTE = {}

    def frente_registra(arquivo, *cenarios, **ajustes):
        for nome in cenarios:
            CENARIO_FRENTE[nome] = dict({"arquivo": "images/frente/%s.webp" % arquivo, "perto": 250.0, "desfoque": 3.0}, **ajustes)

    # Sala da Saúde. A chegada, à tarde, é um plano aberto, sem nada na frente.
    frente_registra("escritorio_interior_equipe", "escritorio_interior_tarde_ocupado", "escritorio_interior_festa")
    frente_registra("escritorio_interior_equipe", "escritorio_interior_manha", "escritorio_interior_manha_ocupado", tom="#eeeef4")
    frente_registra("escritorio_interior_equipe", "escritorio_interior_noite", "escritorio_interior_noite_ocupado", tom="#8f7a66")

    # Coworking do Trocado: montante da porta de vidro, monstera e ráfia.
    frente_registra("startup_coworking", "startup_coworking_manha")
    frente_registra("startup_coworking", "startup_coworking_tarde", tom="#f0c49a")
    frente_registra("startup_coworking", "startup_coworking_noite", tom="#7d7278")

    # Compasso: só a coluna da entrada; à direita estão a mesa e a vista.
    frente_registra("compasso_escritorio", "compasso_escritorio_manha", "compasso_escritorio_manha_ocupado")
    frente_registra("compasso_escritorio", "compasso_escritorio_tarde", "compasso_escritorio_tarde_ocupado", tom="#dfe3ee")
    frente_registra("compasso_escritorio", "compasso_escritorio_festa", tom="#d6c4cc")
    frente_registra("compasso_escritorio", "compasso_escritorio_noite", "compasso_escritorio_noite_ocupado", tom="#9c9898")

    # Cenas em volta de um móvel: o fundo é outro enquadramento e só combina com
    # os transforms feitos para ele. O desfoque do primeiro plano já vem na arte
    # (tools/cenarios/planos.py). Não é padrão: só quando a conversa pede.
    CENARIO_FRENTE["campus_sala_dia"] = {"arquivo": "images/evolucao/campus/planos/sala_dia_frente.webp",
        "mesa": "images/evolucao/campus/planos/sala_dia_mesa.webp", "perto": 250.0, "desfoque": 0.0}
    CENARIO_FRENTE["escritorio_chegada_perto"] = {"mesa": "images/bg/planos/escritorio_chegada_mesa.webp",
        "perto": 250.0, "desfoque": 0.0}

    # Casa.
    frente_registra("quarto", "quarto_manha")
    frente_registra("quarto", "quarto_noite", tom="#8d86a0")
    frente_registra("cozinha", "cozinha_noite", tom="#e6d2b4")

    # Reuniões, copas, cafés e refeitórios.
    frente_registra("reuniao", "casarao_reuniao_dia", "sala_reunioes_manha", "sala_reunioes_tarde")
    frente_registra("reuniao", "sala_reunioes_noite", tom="#c0a88f")
    frente_registra("empresa_cafe", "empresa_cafe_manha", "empresa_cafe_tarde")
    frente_registra("empresa_cafe", "empresa_cafe_noite", tom="#a08a78")
    frente_registra("torre", "torre_reuniao_dia", "copa_torre_tarde", "cafe_torre_terreo_dia", "refeitorio_torre_tarde", "refeitorio_torre_tarde_ocupado")
    frente_registra("torre", "cafe_torre_terreo_noite", "refeitorio_torre_noite", "refeitorio_torre_noite_ocupado", tom="#8f8d94")
    frente_registra("casarao", "cafe_casarao_dia", "copa_casarao_almoco", "copa_casarao_tarde", "cafe_esquina_manha", "cafe_esquina_tarde")
    frente_registra("casarao", "cafe_casarao_tarde", tom="#f3d3a4")
    frente_registra("casarao", "cafe_esquina_chuva", tom="#b4aea6")
    frente_registra("casarao", "cafe_casarao_noite", "cafe_esquina_noite", "cafe_esquina_chuva_noite", tom="#8f7a66")
    frente_registra("refeitorio", "refeitorio_tarde", "refeitorio_tarde_ocupado")
    frente_registra("refeitorio", "refeitorio_noite", "refeitorio_noite_ocupado", tom="#8f8d94")

    # Rua e auditórios.
    frente_registra("rua", "transito_manha", "transito_botafogo_manha")
    frente_registra("rua", "transito_tarde", tom="#f3e4d0")
    frente_registra("rua", "transito_noite", tom="#59607c")
    frente_registra("auditorio", "demo_day_auditorio", "mostra_auditorio")

# Camada própria, e não master: várias telas contam quem está em cena pelas
# tags de master. Fica abaixo da camada "cg" (scripts/mechanics/cgs.rpy).
init -1 python:
    renpy.add_layer("mesa", above="master", menu_clear=True, sticky=False)
    renpy.add_layer("frente", above="mesa", menu_clear=True, sticky=False)

transform frente_move(x, y, z, b, t):
    subpixel True
    xalign 0.5 yalign 0.5
    ease t zoom z xoffset x yoffset y blur b

transform frente_volta(t):
    subpixel True
    xalign 0.5 yalign 0.5
    ease t zoom 1.0 xoffset 0.0 yoffset 0.0 blur 0.0
    blur None

init python:

    def frente_cenario():
        """Nome do cenário cuja camada deve estar à mostra, ou None."""
        nome = " ".join(renpy.get_attributes("bg", layer="master") or ())
        if not nome:
            # scene expression "bg x" as bg: o nome só existe na referência à
            # imagem, dentro dos transforms (e da caixa da câmera 2.5D).
            fundo = renpy.game.context().scene_lists.get_displayable_by_tag("master", "bg")
            while isinstance(fundo, (renpy.display.motion.Transform, renpy.display.layout.MultiBox)):
                fundo = fundo.child if isinstance(fundo, renpy.display.motion.Transform) else (fundo.children or [None])[0]
            referencia = getattr(fundo, "name", None)
            if isinstance(referencia, tuple) and referencia[:1] == ("bg",):
                nome = " ".join(referencia[1:])
        if nome not in CENARIO_FRENTE or getattr(store, "cg_ativa", None):
            return None
        if CENARIO_FRENTE[nome].get("some_ao_olhar") and renpy.get_screen("cena_olhar"):
            return None
        for tag in renpy.get_showing_tags("master"):
            if artefato_tela in (renpy.get_at_list(tag, layer="master") or []):
                return None
        return nome

    def cenario_plano(nome, qual):
        dados = CENARIO_FRENTE[nome]
        imagem = Image(dados[qual])
        return Transform(imagem, matrixcolor=TintMatrix(dados["tom"])) if "tom" in dados else imagem

    def cenario_inteiro(nome):
        """O cenário para telas que cobrem a cena: com a mesa, se ele tiver uma."""
        if "mesa" not in CENARIO_FRENTE.get(nome, {}):
            return "bg " + nome
        planos = [cenario_plano(nome, qual) for qual in ("mesa", "arquivo") if qual in CENARIO_FRENTE[nome]]
        return Fixed("bg " + nome, *planos, xysize=(config.screen_width, config.screen_height))

    def frente_sincroniza():
        # No começo de cada interação, inclusive das transições: a camada entra
        # e sai no mesmo efeito que troca o fundo ou abre a CG.
        nome = frente_cenario()
        atual = " ".join(renpy.get_attributes("frente", layer="frente") or renpy.get_attributes("mesa", layer="mesa") or ()) or None
        if nome == atual:
            return
        for camada, arquivo in (("mesa", "mesa"), ("frente", "arquivo")):
            renpy.scene(layer=camada)
            if nome and arquivo in CENARIO_FRENTE[nome]:
                renpy.show((camada, nome), what=cenario_plano(nome, arquivo), layer=camada)

    config.start_interact_callbacks.append(frente_sincroniza)

    def frente_camera25(px, py, pz, t):
        """Acompanha cam25_move (deslocamento e distância da câmera, em pixels)
        com a mesma projeção do motor, para um plano mais próximo."""
        dados = CENARIO_FRENTE.get(frente_cenario(), {"perto": 250.0, "desfoque": 0.0})
        d = config.perspective[1]
        for camada, perto, desfoque in (("mesa", 110.0, 0.0),
                                        ("frente", dados["perto"], dados["desfoque"])):
            ate = d - perto + pz
            renpy.show_layer_at([frente_move(-px * d / ate, -py * d / ate, (ate - pz) / ate, desfoque, t)],
                                layer=camada, camera=True)
