# cenario_casa_rua.rpy
# Casa e rua em planos separados: fundo, meio e primeiro plano desfocado.
# Montagem e prompts em docs/evolucao25d/casa-rua/; formato em cenario_frente.rpy.
init 1 python:
    # Meio = cama e criado-mudo. O fundo do jogo já traz os dois; sem a câmera, o
    # recorte coincide com ele. Mesma disposição e mesmo ângulo de quarto_noite.
    CENARIO_FRENTE["quarto_manha"] = {
        "perto": 250.0, "desfoque": 0.0,
        "meio": "images/frente/quarto_manha_meio.webp", "meio_perto": -150.0,
        "limpo": bg_cobrir("images/bg/planos/quarto_manha_limpo.webp", largura=1672, altura=941),
        "chega": (0.0, 0.0, 1.16),
    }
    # O quarto visto por trás da cabeceira: perspectiva alternativa, fora das cenas por enquanto.
    CENARIO_FRENTE["quarto_manha_cabeceira"] = {
        "arquivo": "images/frente/quarto_manha_cabeceira.webp", "perto": 320.0, "desfoque": 0.0,
        "meio": "images/frente/quarto_manha_cabeceira_meio.webp", "meio_perto": -150.0,
        "limpo": bg_cobrir("images/bg/planos/quarto_manha_cabeceira_limpo.webp", largura=1672, altura=941),
        "chega": (0.0, 0.0, 1.16),
    }
    # Meio = quem embarca. O fundo não tem ninguém na calçada.
    CENARIO_FRENTE["transito_noite"] = {
        "arquivo": "images/frente/transito_noite.webp", "perto": 320.0, "desfoque": 0.0,
        "meio": "images/frente/transito_noite_meio.webp", "meio_perto": -250.0,
        "chega": (0.0, 0.0, 1.16),
    }

    # Mural do quarto, em 1920x1080.
    QUARTO_MURAL_FOTO = (152, 146)
    QUARTO_MURAL_LISTA = (146, 177)
