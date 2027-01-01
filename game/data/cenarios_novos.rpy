image bg compasso_escritorio_manha = bg_cobrir("images/bg/compasso_escritorio_manha.png")
image bg compasso_escritorio_tarde = bg_cobrir("images/bg/compasso_escritorio_tarde.png")
image bg compasso_escritorio_noite = bg_cobrir("images/bg/compasso_escritorio_noite.png")
image bg compasso_escritorio_festa = bg_cobrir("images/bg/compasso_escritorio_festa.png")
image bg casarao_reuniao_dia = bg_cobrir("images/bg/casarao_reuniao_dia.png", largura=1672, altura=941)
image bg torre_reuniao_dia = bg_cobrir("images/bg/torre_reuniao_dia.png", largura=1672, altura=941)
image bg torre_cab_dia = bg_cobrir("images/bg/torre_cab_dia.png", largura=1672, altura=941)
image bg torre_cab_noite = bg_cobrir("images/bg/torre_cab_noite.png", largura=1672, altura=941)

init 5 python:
    CENARIOS_ACOES = {
        "biblioteca_ler": {"min": 15, "energia": 0, "nome": _("Leitura livre · 15 min"), "recompensa": _("Tempo para ler")},
        "biblioteca_consultar": {"min": 30, "energia": -1, "nome": _("Consultar fonte e hipótese"), "recompensa": _("Nota opcional no notebook")},
        "biblioteca_revisitar": {"min": 15, "energia": 0, "nome": _("Reler minha nota · 15 min"), "recompensa": _("Comparar ou conservar a primeira versão")},
        "biblioteca_companhia": {"min": 30, "energia": 0, "nome": _("Companhia silenciosa · 30 min combinados"), "recompensa": _("Encontro sem exercício ou prêmio")},
        "praia_curta": {"min": 15, "energia": 0, "nome": _("Ficar na areia · 15 min"), "recompensa": _("Pausa sem tarefa")},
        "praia_descanso": {"min": 30, "energia": 1, "nome": _("Descansar na areia · 30 min"), "recompensa": _("Um descanso por bloco")},
        "laboratorio_rever": {"min": 15, "energia": 0, "nome": _("Rever a amostra da bancada"), "recompensa": _("Sem presença ou nota de aula")},
        "laboratorio_rede": {"min": 30, "energia": 0, "nome": _("Painel da rede: feche a saída"), "recompensa": _("Minijogo opcional de segurança")},
    }
    IM_ACOES.update(CENARIOS_ACOES)
    IM_ORDEM_ACOES.extend(CENARIOS_ACOES)
    for _cn_acao in CENARIOS_ACOES:
        MAPA_ICONE_ACAO[_cn_acao] = "estudando" if _cn_acao.startswith(("biblioteca", "laboratorio")) else "observando"
    for _cn_rota in ("saude", "startup", "corporativo"):
        ROUTES[_cn_rota]["mapa"]["pois"].extend([
            {"id": "biblioteca", "nome": _("Biblioteca · consulta"), "lugar": "predio_projeto",
             "sub": _("térreo · leitura e consulta opcionais"), "abre": 2,
             "bg": "biblioteca_dia", "bg_noite": "biblioteca_noite", "icone": "estudando",
             "acoes": ["biblioteca_ler", "biblioteca_consultar", "biblioteca_revisitar", "biblioteca_companhia"]},
            {"id": "praia_areia", "nome": _("Orla · acesso à areia"), "lugar": "orla",
             "sub": _("mesmo acesso de volta ao calçadão · até 20 h"), "abre": 2,
             "bg": "praia_areia_tarde", "icone": "observando", "acoes": ["praia_curta", "praia_descanso"]},
            {"id": "laboratorio", "nome": _("Laboratório didático"), "lugar": "predio_projeto",
             "sub": _("revisita diurna · a aula mantém sua reserva"), "abre": 3,
             "bg": "laboratorio_dia", "bg_noite": "laboratorio_noite", "icone": "estudando",
             "acoes": ["laboratorio_rever"]},
        ])
    for _cn_local in ("biblioteca", "laboratorio", "saude_recepcao", "saude_atendimento"):
        for _cn_luz in ("dia", "noite"):
            _cn_pasta = "campus" if _cn_local in ("biblioteca", "laboratorio") else "interiores"
            renpy.image("bg " + _cn_local + "_" + _cn_luz,
                        Transform("images/evolucao/%s/%s_%s.png" % (_cn_pasta, _cn_local, _cn_luz), xysize=(1920, 1080), fit="cover"))
            if _cn_local == "laboratorio":
                renpy.image("bg laboratorio_" + _cn_luz + "_ativo",
                            Transform("images/evolucao/campus/laboratorio_%s_ativo.png" % _cn_luz, xysize=(1920, 1080), fit="cover"))
    for _cn_luz in ("manha", "tarde", "noite"):
        renpy.image("bg praia_areia_" + _cn_luz,
                    Transform("images/evolucao/cidade/praia_areia_%s.png" % _cn_luz, xysize=(1920, 1080), fit="cover"))

# Quem chega à areia pelo mapa vê o mesmo mar da história (im_fundo_vivo).
image vivo praia_areia_manha = mar_vivo("manha")
image vivo praia_areia_tarde = mar_vivo("tarde")
image vivo praia_areia_poente = mar_vivo("poente")
image vivo praia_areia_noite = mar_vivo("noite")

image bg mostra_auditorio = bg_cobrir("images/bg/mostra_auditorio.png")
image bg cafe_esquina_manha = bg_cobrir("images/bg/cafe_esquina_manha.png")
image bg cafe_esquina_tarde = bg_cobrir("images/bg/cafe_esquina_tarde.png")
image bg cafe_esquina_noite = bg_cobrir("images/bg/cafe_esquina_noite.png")
image bg cafe_esquina_chuva = bg_cobrir("images/bg/cafe_esquina_chuva.png")
image bg cafe_casarao_tarde = bg_cobrir("images/bg/cafe_casarao_tarde.png")
image bg cafe_casarao_dia = bg_cobrir("images/bg/cafe_casarao_dia.png")
image bg cafe_casarao_noite = bg_cobrir("images/bg/cafe_casarao_noite.png")
image bg cafe_torre_terreo_dia = bg_cobrir("images/bg/cafe_torre_terreo_dia.png")
image bg cafe_torre_terreo_noite = bg_cobrir("images/bg/cafe_torre_terreo_noite.png")
image bg transicao_elevador = bg_cobrir("images/bg/transicao_elevador.png")
image bg copa_torre_tarde = bg_cobrir("images/bg/copa_torre_tarde.png")

image bg refeitorio_noite = bg_cobrir("images/bg/refeitorio_noite.png", largura=1671, altura=941)
image bg refeitorio_torre_tarde = bg_cobrir("images/bg/refeitorio_torre_tarde.png", largura=1672, altura=941)
image bg refeitorio_torre_noite = bg_cobrir("images/bg/refeitorio_torre_noite.png", largura=1672, altura=941)
image bg bandejao_universitario_tarde = bg_cobrir("images/bg/bandejao_universitario_tarde.png", largura=1672, altura=941)
image bg bandejao_universitario_noite = bg_cobrir("images/bg/bandejao_universitario_noite.png", largura=1672, altura=941)
image bg refeitorio_tarde_ocupado = bg_cobrir("images/bg/refeitorio_tarde_ocupado.png", largura=1672, altura=941)
image bg refeitorio_noite_ocupado = bg_cobrir("images/bg/refeitorio_noite_ocupado.png", largura=1671, altura=941)
image bg refeitorio_torre_tarde_ocupado = bg_cobrir("images/bg/refeitorio_torre_tarde_ocupado.png", largura=1672, altura=941)
image bg refeitorio_torre_noite_ocupado = bg_cobrir("images/bg/refeitorio_torre_noite_ocupado.png", largura=1672, altura=941)
image bg bandejao_universitario_tarde_ocupado = bg_cobrir("images/bg/bandejao_universitario_tarde_ocupado.png", largura=1672, altura=941)
image bg bandejao_universitario_noite_ocupado = bg_cobrir("images/bg/bandejao_universitario_noite_ocupado.png", largura=1672, altura=941)
image bg copa_casarao_tarde = bg_cobrir("images/bg/copa_casarao_tarde.png", largura=1672, altura=941)
image bg empresa_cafe_noite = bg_cobrir("images/bg/empresa_cafe_noite.png")
image bg sala_reunioes_noite = bg_cobrir("images/bg/sala_reunioes_noite.png")
image bg aterro_parque_dia = bg_cobrir("images/bg/aterro_parque_dia.png")
image bg aterro_parque_tarde = bg_cobrir("images/bg/aterro_parque_tarde.png")
image bg aterro_parque_noite = bg_cobrir("images/bg/aterro_parque_noite.png")
image bg transito_botafogo_manha = bg_cobrir("images/bg/transito_botafogo_manha.png")
image bg escritorio_interior_manha_ocupado = bg_cobrir("images/bg/escritorio_interior_manha_ocupado.png")
image bg escritorio_interior_tarde_ocupado = bg_cobrir("images/bg/escritorio_interior_tarde_ocupado.png")
image bg escritorio_interior_noite_ocupado = bg_cobrir("images/bg/escritorio_interior_noite_ocupado.png")
image bg compasso_escritorio_manha_ocupado = bg_cobrir("images/bg/compasso_escritorio_manha_ocupado.png")
image bg compasso_escritorio_tarde_ocupado = bg_cobrir("images/bg/compasso_escritorio_tarde_ocupado.png")
image bg compasso_escritorio_noite_ocupado = bg_cobrir("images/bg/compasso_escritorio_noite_ocupado.png")

# Variante do almoço coletivo; a copa vazia permanece nas outras visitas.
image bg copa_casarao_almoco = bg_cobrir("images/bg/copa_casarao_almoco.png", largura=1672, altura=941)
