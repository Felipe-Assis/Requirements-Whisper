# cenario_casa_rua.rpy
# Casa e rua em planos separados: fundo, meio e primeiro plano desfocado.
# Montagem e prompts em docs/evolucao25d/casa-rua/; formato em cenario_frente.rpy.
init 1 python:
    # Meio = cama e criado-mudo. O fundo do jogo já traz os dois; sem a câmera, o
    # recorte coincide com ele.
    CENARIO_FRENTE["quarto_manha"] = {
        "arquivo": "images/frente/quarto_manha.webp", "perto": 320.0, "desfoque": 0.0,
        "meio": "images/frente/quarto_manha_meio.webp", "meio_perto": -150.0,
        "limpo": bg_cobrir("images/bg/planos/quarto_manha_limpo.webp", largura=1672, altura=941),
        "chega": (0.0, 0.0, 1.16),
    }
    # Meio = quem embarca. O fundo não tem ninguém na calçada.
    CENARIO_FRENTE["transito_noite"] = {
        "arquivo": "images/frente/transito_noite.webp", "perto": 320.0, "desfoque": 0.0,
        "meio": "images/frente/transito_noite_meio.webp", "meio_perto": -250.0,
        "chega": (0.0, 0.0, 1.16),
    }

    # Mural do quarto da manhã, em 1920x1080.
    QUARTO_MURAL_FOTO = (526, 142)
    QUARTO_MURAL_LISTA = (522, 170)
