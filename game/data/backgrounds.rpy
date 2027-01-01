# Arquivo: backgrounds.rpy
# Os fundos são 1536x1024 (3:2). Antes eram esticados para 1920x1080 (cerca de
# 18% na horizontal). bg_cobrir recorta a faixa central 16:9 e só então escala,
# como um fit "cover" centralizado, sem distorcer. O recorte é explícito para
# não depender de como a scene posiciona uma imagem maior que a tela.

init -1 python:
    def bg_cobrir(arquivo, foco_y=0.5, largura=1536, altura=1024):
        # foco_y escolhe a faixa vertical que fica: 0 = topo, 0.5 = centro, 1 = base.
        alt_16x9 = int(largura * 9 / 16)
        if alt_16x9 <= altura:
            crop = (0, int((altura - alt_16x9) * foco_y), largura, alt_16x9)
        else:
            larg_16x9 = int(altura * 16 / 9)
            crop = (int((largura - larg_16x9) / 2), 0, larg_16x9, altura)
        return Transform(arquivo, crop=crop, xysize=(config.screen_width, config.screen_height))

    # Os dois ângulos do arquivo conservam o nome do plano e a mesma mesa em cada horário.
    def arquivo_luz(dia, poente, noite):
        return ConditionSwitch("time_period() == 'noite'", noite, "sol_baixo()", poente, "True", dia)

image bg tela_conquistas = bg_cobrir("images/bg/tela_conquistas.png")
image bg creditos = bg_cobrir("images/bg/tela_conquistas.png")

image bg fachada_instituto_manha = bg_cobrir("images/bg/fachada_instituto_manha.png")
image bg fachada_instituto_tarde = bg_cobrir("images/bg/fachada_instituto_tarde.png")
image bg fachada_instituto_noite = bg_cobrir("images/bg/fachada_instituto_noite.png")

image bg escritorio_medica = bg_cobrir("images/evolucao/interiores/saude_consultorio_dia.png", largura=1672, altura=941)
image bg saude_consultorio_noite = bg_cobrir("images/evolucao/interiores/saude_consultorio_noite.png", largura=1672, altura=941)

image bg empresa_cafe_manha = bg_cobrir("images/bg/empresa_cafe_manha.png")
image bg empresa_cafe_tarde = bg_cobrir("images/bg/empresa_cafe_tarde.png")


image bg refeitorio_tarde = bg_cobrir("images/bg/refeitorio_tarde.png", largura=1672, altura=941)

image bg cozinha_noite = bg_cobrir("images/bg/cozinha_noite.png")

image bg transito_manha = bg_cobrir("images/bg/transito_manha.png")
image bg transito_tarde = bg_cobrir("images/bg/transito_tarde.png")
image bg transito_noite = bg_cobrir("images/bg/planos/transito_noite.webp", largura=1672, altura=941)
# O mesmo ponto, sem fila: vazio e com o ônibus parado (encontro_ponto, em 22_um_convite.rpy).
image bg ponto_noite = bg_cobrir("images/bg/planos/ponto_noite.webp", largura=1672, altura=941)
image bg ponto_noite_onibus = bg_cobrir("images/bg/planos/ponto_noite_onibus.webp", largura=1672, altura=941)

image bg sala_reunioes_manha = bg_cobrir("images/bg/sala_reunioes_manha.png")
image bg sala_reunioes_tarde = bg_cobrir("images/bg/sala_reunioes_tarde.png")

# Quartos
image bg quarto_manha = bg_cobrir("images/bg/planos/quarto_manha.webp", largura=1672, altura=941)
image bg quarto_manha_cabeceira = bg_cobrir("images/bg/planos/quarto_manha_cabeceira.webp", largura=1672, altura=941)
image bg quarto_noite = bg_cobrir("images/evolucao/quarto/quarto_noite_base.png", largura=1672, altura=941)

# Empresa/Escritório - Exterior
image bg empresa_exterior_manha = bg_cobrir("images/bg/empresa_exterior_manha.png")
image bg empresa_exterior_tarde = bg_cobrir("images/bg/empresa_exterior_tarde.png")
image bg empresa_exterior_noite = bg_cobrir("images/bg/empresa_exterior_noite.png")

# Sol baixo em lugares abertos, com o mesmo recorte da arte diurna.
image bg academia_exterior_poente = bg_cobrir("images/bg/academia_exterior_poente.webp")
image bg aceleradora_exterior_poente = bg_cobrir("images/bg/aceleradora_exterior_poente.webp")
image bg bandejao_exterior_poente = bg_cobrir("images/bg/bandejao_exterior_poente.webp")
image bg cafe_esquina_exterior_poente = bg_cobrir("images/bg/cafe_esquina_exterior_poente.webp")
image bg cineclube_exterior_poente = bg_cobrir("images/bg/cineclube_exterior_poente.webp")
image bg galeria_exterior_poente = bg_cobrir("images/bg/galeria_exterior_poente.webp")
image bg mercado_exterior_poente = bg_cobrir("images/bg/mercado_exterior_poente.webp")
image bg empresa_exterior_poente = bg_cobrir("images/bg/empresa_exterior_poente.webp")
image bg fachada_instituto_poente = bg_cobrir("images/bg/fachada_instituto_poente.webp")
image bg torre_vertice_exterior_poente = bg_cobrir("images/bg/torre_vertice_exterior_poente.webp")
image bg favor_orla_poente = Transform("images/favores/bg/orla_poente.webp", xysize=(1920, 1080), fit="cover")
image bg praia_areia_poente = Transform("images/evolucao/cidade/praia_areia_poente.webp", xysize=(1920, 1080), fit="cover")

# Escritório - Interior
image bg escritorio_interior_festa = bg_cobrir("images/bg/escritorio_interior_festa.png")
image bg escritorio_interior_manha = bg_cobrir("images/bg/escritorio_interior_manha.png")
# A chegada em dois planos do mesmo lugar (docs/evolucao25d/processo.md): o aberto e
# um recorte dele, com o quadro e a estante, para a conversa em volta do balcão.
image bg escritorio_interior_tarde = "images/bg/planos/escritorio_chegada_fundo.webp"
# Função com nome: uma lambda no fundo em cena impede salvar o jogo.
init python:
    def escritorio_chegada_adereco(st, at):
        return cena_olhar_adereco_dd(st, at, "saude_escritorio")

image bg escritorio_chegada_perto = Transform(
    Fixed("bg escritorio_interior_tarde", DynamicDisplayable(escritorio_chegada_adereco), xysize=(1920, 1080)),
    crop=(130, 90, 1371, 771), xysize=(1920, 1080))
image bg escritorio_interior_noite = bg_cobrir("images/bg/escritorio_interior_noite.png")
image bg escritorio_interior_vazio = bg_cobrir("images/bg/escritorio_interior_vazio.png")
# Rotas Startup e Corporativo (arte gerada com o Codex em 2026-11-02; ver docs/rotas/*-assets.json)
image bg startup_coworking_manha = bg_cobrir("images/bg/startup_coworking_manha.png")
image bg startup_coworking_tarde = bg_cobrir("images/bg/startup_coworking_tarde.png")
image bg startup_coworking_noite = bg_cobrir("images/bg/startup_coworking_noite.png")
image bg startup_terraco_noite = bg_cobrir("images/bg/startup_terraco_noite.png")
image bg startup_terraco_dia = bg_cobrir("images/evolucao/interiores/startup_terraco_dia.png")
image bg startup_terraco_poente = bg_cobrir("images/evolucao/interiores/startup_terraco_poente.webp")
image bg demo_day_auditorio = bg_cobrir("images/bg/demo_day_auditorio.png")
image bg central_atendimento_manha = bg_cobrir("images/evolucao/interiores/farol_central_dia_ocupado.png", largura=1672, altura=941)
image bg central_atendimento_tarde = bg_cobrir("images/evolucao/interiores/farol_central_dia_ocupado.png", largura=1672, altura=941)
image bg central_atendimento_noite = bg_cobrir("images/evolucao/interiores/farol_central_noite_ocupado.png", largura=1672, altura=941)
image bg startup_sala_vidro_dia = bg_cobrir("images/evolucao/interiores/trocado_entrevista_dia.png", largura=1672, altura=941)
image bg startup_sala_vidro_noite = bg_cobrir("images/evolucao/interiores/trocado_entrevista_noite.png", largura=1672, altura=941)
image bg sala_servidores = bg_cobrir("images/bg/sala_servidores.png")
# Só na co_16b: a mesma arte, com a luz vermelha de movimento_ambientes.rpy.
image bg sala_servidores_alerta = bg_cobrir("images/bg/sala_servidores.png")
image bg sala_arquivo_tarde = arquivo_luz(bg_cobrir("images/bg/sala_arquivo_dia.png"), bg_cobrir("images/bg/sala_arquivo_tarde.png"), bg_cobrir("images/bg/sala_arquivo_noite.png"))
