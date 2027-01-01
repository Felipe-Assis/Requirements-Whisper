# Cidade dos favores: lugares, salas, portas e objetos.
# Só dados. As regras (agenda, presença, posse) ficam em logic/favores_mundo.rpy e
# o roteiro de cada história em story/favores/. Arte que ainda não existe em
# disco simplesmente não aparece: nada aqui finge um objeto ausente.

image bg favor_academia_estudio = Transform("images/favores/bg/academia_estudio.png", xysize=(1920, 1080), fit="cover")
image bg favor_academia_recepcao_manha = Transform("images/favores/bg/academia_recepcao_manha.png", xysize=(1920, 1080), fit="cover")
image bg favor_academia_recepcao_tarde = Transform("images/favores/bg/academia_recepcao_tarde.png", xysize=(1920, 1080), fit="cover")
image bg favor_aterro_abrigo = Transform("images/favores/bg/aterro_abrigo.png", xysize=(1920, 1080), fit="cover")
image bg favor_aterro_abrigo_exposicao = Transform("images/favores/bg/aterro_abrigo_exposicao.png", xysize=(1920, 1080), fit="cover")
image bg favor_cine_foyer = bg_cobrir("images/favores/bg/cine_foyer_tarde.png")
image bg favor_cine_sala_acesa = bg_cobrir("images/favores/bg/cine_sala_acesa.png")
image bg favor_cine_sala_escura = bg_cobrir("images/favores/bg/cine_sala_escura.png")
image bg favor_galeria_balcao = Transform("images/favores/bg/galeria_balcao_tarde.png", xysize=(1920, 1080), fit="cover")
image bg favor_galeria_bancada = Transform("images/favores/bg/galeria_bancada.png", xysize=(1920, 1080), fit="cover")
image bg favor_galeria_corredor = Transform("images/favores/bg/galeria_corredor_tarde.png", xysize=(1920, 1080), fit="cover")
image bg favor_jardim_joice = Transform("images/favores/bg/jardim_joice.png", xysize=(1920, 1080), fit="cover")
image bg favor_mercado_atelie = bg_cobrir("images/favores/bg/mercado_atelie_tarde.png")
image bg favor_mercado_salao = Transform("images/favores/bg/mercado_salao.png", xysize=(1920, 1080), fit="cover")
image bg favor_orla_manha = Transform("images/favores/bg/orla_manha.png", xysize=(1920, 1080), fit="cover")
image bg favor_orla_tarde = Transform("images/favores/bg/orla_tarde.png", xysize=(1920, 1080), fit="cover")
image bg favor_pontes_entrada = Transform("images/favores/bg/pontes_exterior.png", xysize=(1920, 1080), fit="cover")
image bg favor_pontes_sala_fazer = bg_cobrir("images/favores/bg/pontes_sala_fazer.png")
image bg favor_pontes_sala_janela = Transform("images/favores/bg/pontes_sala_manha.png", xysize=(1920, 1080), fit="cover")
image bg favor_pontes_sala_plantao = Transform("images/favores/bg/pontes_sala_tarde.png", xysize=(1920, 1080), fit="cover")
image bg favor_praca_feira = Transform("images/favores/bg/praca_feira.png", xysize=(1920, 1080), fit="cover")
image bg favor_praca_manha = Transform("images/favores/bg/praca_manha.png", xysize=(1920, 1080), fit="cover")
image bg favor_praca_tarde = Transform("images/favores/bg/praca_tarde.png", xysize=(1920, 1080), fit="cover")
image bg favor_republica_cozinha = bg_cobrir("images/favores/bg/republica_cozinha_tarde.png")
image bg favor_republica_porta = Transform("images/favores/bg/republica_porta.png", xysize=(1920, 1080), fit="cover")

# Animais das cenas: uma tag só (favor_animal), trocando a pose. Ficam no chão, acima da caixa de diálogo.
image favor_animal gato = "images/favores/animais/gato_deitado.png"
image favor_animal pingo_deitado = "images/favores/animais/pingo_deitado.png"
image favor_animal pingo_guia = "images/favores/animais/pingo_guia.png"
image favor_animal pingo_sentado = "images/favores/animais/pingo_sentado.png"

# Dia nublado do jardim: o mesmo desenho, frio e escuro, sem sol no chão (tools/movimento/mascaras.py jardim).
image bg favor_jardim_joice_chuva = Transform("images/favores/bg/jardim_joice_chuva.webp", xysize=(1920, 1080), fit="cover")

# x do centro e y do pé em 1920x1080; zoom sobre o arquivo (1536 de largura). Não cobre texto nem portas.
# Animais pequenos e no piso, sempre no mesmo chão (não sobem nem descem com o tamanho do texto: parte do
# corpo pode ficar atrás da caixa de diálogo, como num cenário real). Cada pose tem a sua escala, porque os
# PNG têm o animal em proporções diferentes dentro do mesmo canvas.
transform favor_chao(x=640, y=735, z=0.13):
    xanchor 0.5
    yanchor 1.0
    xpos x
    ypos y
    zoom z

# Variantes de noite: arte própria, com a mesma composição e o mesmo corte do fundo de dia.
image bg favor_academia_estudio_noite = Transform("images/favores/bg/academia_estudio_noite.png", xysize=(1920, 1080), fit="cover")
image bg favor_academia_recepcao_noite = Transform("images/favores/bg/academia_recepcao_noite.png", xysize=(1920, 1080), fit="cover")
image bg favor_aterro_abrigo_noite = Transform("images/favores/bg/aterro_abrigo_noite.png", xysize=(1920, 1080), fit="cover")
image bg favor_cine_foyer_noite = bg_cobrir("images/favores/bg/cine_foyer_noite.png")
image bg favor_cine_sala_acesa_noite = bg_cobrir("images/favores/bg/cine_sala_acesa.png")
image bg favor_cine_sala_escura_noite = bg_cobrir("images/favores/bg/cine_sala_escura.png")
image bg favor_galeria_balcao_noite = Transform("images/favores/bg/galeria_balcao_noite.png", xysize=(1920, 1080), fit="cover")
image bg favor_galeria_bancada_noite = Transform("images/favores/bg/galeria_bancada_noite.png", xysize=(1920, 1080), fit="cover")
image bg favor_galeria_corredor_noite = Transform("images/favores/bg/galeria_corredor_noite.png", xysize=(1920, 1080), fit="cover")
image bg favor_jardim_joice_noite = Transform("images/favores/bg/jardim_joice_noite.png", xysize=(1920, 1080), fit="cover")
image bg favor_mercado_atelie_noite = bg_cobrir("images/favores/bg/mercado_atelie_noite.png")
image bg favor_mercado_salao_noite = Transform("images/favores/bg/mercado_salao_noite.png", xysize=(1920, 1080), fit="cover")
image bg favor_orla_noite = Transform("images/favores/bg/orla_noite.png", xysize=(1920, 1080), fit="cover")
image bg favor_pontes_entrada_noite = Transform("images/favores/bg/pontes_exterior_noite.png", xysize=(1920, 1080), fit="cover")
image bg favor_ladeira_largo = ladeira_quadro()
image bg favor_ladeira_largo_dourada = ladeira_quadro(dourada=True)
image bg favor_ladeira_largo_noite = ladeira_quadro(noite=True)
image bg favor_pontes_sala_fazer_noite = bg_cobrir("images/favores/bg/pontes_sala_fazer_noite.png")
image bg favor_pontes_sala_janela_noite = bg_cobrir("images/favores/bg/pontes_sala_manha_noite.png")
image bg favor_pontes_sala_plantao_noite = bg_cobrir("images/favores/bg/pontes_sala_tarde_noite.png")
image bg favor_praca_feira_ocupada = bg_cobrir("images/favores/bg/praca_feira_ocupada.png")
image bg favor_praca_feira_ocupada_noite = bg_cobrir("images/favores/bg/praca_feira_ocupada_noite.png")
image bg favor_praca_feira_noite = Transform("images/favores/bg/praca_feira_noite.png", xysize=(1920, 1080), fit="cover")
image bg favor_praca_noite = Transform("images/favores/bg/praca_noite.png", xysize=(1920, 1080), fit="cover")
image bg favor_republica_cozinha_noite = bg_cobrir("images/favores/bg/republica_cozinha_noite.png")
image bg favor_republica_porta_noite = Transform("images/favores/bg/republica_porta_noite.png", xysize=(1920, 1080), fit="cover")

# Mesa da Copa: o Aterro seco, sem a chuva do Varal. Só o relógio escolhe entre os três (favor_sala_bg).
image bg copa_aterro_dia = Transform("images/favores/bg/copa_aterro_dia.png", xysize=(1920, 1080), fit="cover")
image bg copa_aterro_poente = Transform("images/favores/bg/copa_aterro_poente.webp", xysize=(1920, 1080), fit="cover")
image bg copa_aterro_noite = Transform("images/favores/bg/copa_aterro_noite.png", xysize=(1920, 1080), fit="cover")

init 5 python:
    FAVORES_SEMANA_INICIAL = 3
    FAVORES_BLOCOS = ("principal", "legado")
    # "Um convite" é combinado pelo celular (logic/namoro.rpy) e não ocupa lugar no mapa.
    FAVORES_ORDEM = [f for f in FAVORES if f != "convite_joice"]
    FAVORES_COM_JOICE = ("concurso_joice", "campus_avesso", "foto_joice", "versoes_joice", "pagina_joice", "camisas", "plaquinha")
    # A continuidade destes é uma conversa ("achou um canto para o presente?", o bilhete no mural), não uma visita
    # reservada: as histórias não oferecem reserva e é ali que o presente vai para o quarto ou a mochila.
    FAVORES_CONTINUIDADE_CONVERSA = ("varal_chuva", "foto_joice", "robo")
    # Ficam no mural e na lembrança do epílogo: não contam para nota, final nem aparelho de música.
    FAVORES_SO_LEMBRANCA = ("robo",)

    # Posições conferidas sobre cidade_base.png (docs/design/regioes-favores.md).
    # A Biblioteca das Palmeiras ficou fora: os roteiros 02 e 08 usam a sala de
    # estudo que já existe e a arte do prédio não foi produzida.
    MAPA_LUGARES.update({
        "mercado": {"nome": _("Mercado das Oficinas"), "bairro": "botafogo", "ancora": (1055, 1195),
                    "largura": 200, "balao": "abaixo", "voce": "esquerda", "interno": None, "predio": True},
        "cineclube": {"nome": _("Cineclube do Centro"), "bairro": "centro", "ancora": (950, 660),
                      "largura": 230, "balao": "esquerda", "voce": "direita", "interno": None, "predio": True},
        "galeria": {"nome": _("Galeria Estação"), "bairro": "centro", "ancora": (1125, 760),
                    "largura": 240, "balao": "abaixo", "voce": "esquerda", "interno": None, "predio": True},
        "academia": {"nome": _("Academia Passo Livre"), "bairro": "laranjeiras", "ancora": (700, 1000),
                     "largura": 230, "balao": "direita", "voce": "esquerda", "interno": None, "predio": True},
        "pontes": {"nome": _("Centro Comunitário Pontes"), "bairro": "laranjeiras", "ancora": (350, 570),
                   "largura": 240, "balao": "direita", "voce": "esquerda", "interno": None, "predio": True},
    })

    # lugar: de onde vem o local no mapa; "reservada": só aparece quando a visita
    # combinada está de fato aberta (reserva confirmada, pessoa presente).
    FAVORES_SALAS = {
        "copa_mesa": {"nome": _("Mesa da Copa do Aterro"), "lugar": "aterro",
                      "sub": _("mesa lateral da organização · sem ocupar a exposição"), "icone": "conversando"},
        "favor_praca": {"nome": _("Praça das Palmeiras"), "lugar": "praca_campus",
                        "sub": _("alameda e bancos · mesas ao ar livre quando há feira"), "icone": "observando"},
        "favor_republica_cozinha": {"nome": _("República · cozinha coletiva"), "lugar": "republica",
                                    "sub": _("cozinha e prateleira compartilhada"), "icone": "conversando"},
        "favor_aterro": {"nome": _("Aterro · abrigo coberto"), "lugar": "aterro",
                         "sub": _("abrigo do parque depois da chuva"), "icone": "observando"},
        "favor_orla": {"nome": _("Orla de Botafogo · mureta"), "lugar": "orla",
                       "sub": _("calçadão, bancos e a vitrine ao lado"), "icone": "descansando"},
        "favor_cafe_esquina": {"nome": _("Café da esquina · mesa da janela"), "lugar": "cafe_esquina",
                               "sub": _("mesa combinada para dias de chuva"), "icone": "cafe"},
        "favor_mercado_atelie": {"nome": _("Mercado das Oficinas · ateliê"), "lugar": "mercado",
                                 "sub": _("banca compartilhada, manequim e araras"), "icone": "conversando"},
        "favor_mercado_salao": {"nome": _("Mercado das Oficinas · salão da mostra"), "lugar": "mercado",
                                "sub": _("praticável baixo e painéis de exposição"), "icone": "reuniao"},
        "favor_cine_foyer": {"nome": _("Cineclube · foyer"), "lugar": "cineclube",
                             "sub": _("bilheteria fechada e porta da sala"), "icone": "conversando"},
        "favor_cine_sala": {"nome": _("Cineclube · sala de projeção"), "lugar": "cineclube",
                            "sub": _("plateia e tela da sessão"), "icone": "observando"},
        "favor_cine_cabine": {"nome": _("Cineclube · cabine de projeção"), "lugar": "cineclube",
                              "sub": _("só na visita combinada com Celina"), "icone": "observando", "reservada": True},
        "favor_galeria_corredor": {"nome": _("Galeria Estação · corredor"), "lugar": "galeria",
                                   "sub": _("exposição de gravuras e mural"), "icone": "observando"},
        "favor_galeria_balcao": {"nome": _("Galeria Estação · balcão da loja"), "lugar": "galeria",
                                 "sub": _("prateleiras, telefone e tampo do balcão"), "icone": "conversando"},
        "favor_galeria_mesa": {"nome": _("Galeria Estação · mesa de artistas"), "lugar": "galeria",
                               "sub": _("mesa dobrável no corredor · só na oficina combinada"), "icone": "estudando",
                               "reservada": True},
        "favor_galeria_bancada": {"nome": _("Galeria Estação · bancada de reparos"), "lugar": "galeria",
                                  "sub": _("sala dos fundos · só com visita combinada"), "icone": "programando",
                                  "reservada": True},
        "favor_academia_recepcao": {"nome": _("Academia Passo Livre · recepção"), "lugar": "academia",
                                    "sub": _("balcão, mural e banco de apoio"), "icone": "conversando"},
        "favor_academia_estudio": {"nome": _("Academia Passo Livre · estúdio do grupo"), "lugar": "academia",
                                   "sub": _("só com visita confirmada"), "icone": "descansando", "reservada": True},
        "favor_pontes_entrada": {"nome": _("Centro Pontes · entrada"), "lugar": "pontes",
                                 "sub": _("rampa, mural de avisos e rua da ladeira"), "icone": "observando"},
        "favor_pontes_sala": {"nome": _("Centro Pontes · sala comunitária"), "lugar": "pontes",
                              "sub": _("mesa grande e mural"), "icone": "reuniao"},
        "favor_pontes_fazer": {"nome": _("Centro Pontes · sala de fazer"), "lugar": "pontes",
                               "sub": _("só na sessão reservada"), "icone": "estudando", "reservada": True},
        "favor_ladeira_largo": {"nome": _("Rua da Ladeira · largo"), "lugar": "pontes",
                                "sub": _("alto da ladeira · birosca aberta, com ou sem visita marcada"), "icone": "observando",
                                "acoes": ["visita_publica"]},
        "favor_joice_mesa": {"nome": _("Casa da Joice · escrivaninha"), "lugar": "casa_joice",
                             "sub": _("só na visita combinada"), "icone": "programando", "reservada": True},
    }
    # Lugar da casa: o quarto só aparece quando há algo seu para deixar ou guardar.
    FAVORES_SALAS["favor_quarto"] = {"nome": _("Seu quarto · mesa, parede e criado-mudo"), "lugar": "republica",
                                      "sub": _("o que você escolheu deixar à vista"), "icone": "descansando",
                                      "quando": "quarto"}
    FAVORES_POIS = [
        {"id": pid, "nome": s["nome"], "lugar": s["lugar"], "sub": s["sub"], "bg": "favor_praca_tarde",
         "abre": 1, "acoes": list(s.get("acoes", ())), "icone": s["icone"]}
        for pid, s in FAVORES_SALAS.items()
    ]
    # Fundo estático de cada sala (os que variam com a história são decididos em favor_sala_bg).
    FAVORES_BG = {
        "copa_mesa": "favor_aterro_abrigo",
        "favor_praca": "favor_praca_tarde", "favor_republica_cozinha": "favor_republica_cozinha",
        "favor_aterro": "favor_aterro_abrigo", "favor_orla": "favor_orla_tarde",
        "favor_cafe_esquina": "cafe_esquina_tarde", "favor_mercado_atelie": "favor_mercado_atelie",
        "favor_mercado_salao": "favor_mercado_salao", "favor_cine_foyer": "favor_cine_foyer",
        "favor_cine_sala": "favor_cine_sala_escura", "favor_cine_cabine": "favor_cine_sala_escura",
        "favor_galeria_mesa": "favor_galeria_corredor", "favor_quarto": "quarto_manha", "favor_galeria_corredor": "favor_galeria_corredor",
        "favor_galeria_balcao": "favor_galeria_balcao", "favor_galeria_bancada": "favor_galeria_bancada",
        "favor_academia_recepcao": "favor_academia_recepcao_tarde", "favor_academia_estudio": "favor_academia_estudio",
        "favor_pontes_entrada": "favor_pontes_entrada", "favor_pontes_sala": "favor_pontes_sala_plantao",
        "favor_pontes_fazer": "favor_pontes_sala_fazer",
        "favor_joice_mesa": "joice_escrivaninha", "favor_ladeira_largo": "favor_ladeira_largo",
    }
    for _fv_poi in FAVORES_POIS:
        _fv_poi["bg"] = FAVORES_BG[_fv_poi["id"]]
    for _fv_rota in ("saude", "startup", "corporativo"):
        ROUTES[_fv_rota]["mapa"]["pois"].extend(dict(p) for p in FAVORES_POIS)

    IM_ACOES["favor"] = {"min": 0, "energia": 0, "nome": _("Favor opcional"), "recompensa": _("Favor opcional")}
    IM_ORDEM_ACOES.append("favor")
    MAPA_ICONE_ACAO["favor"] = "conversando"

    # Onde cada etapa acontece. O lugar do mapa vem de FAVORES_HISTORIAS (Astra);
    # aqui só se escolhe a sala. Rotas e semanas não mudam o endereço.
    FAVORES_ETAPA_POI = {
        "copa_aterro": {e: "copa_mesa" for e in ("combinar", "conferir", "remarcar", "retorno")},
        "mostra": {"preparar": "campus_sala", "evento": "cidade_oficina", "retorno": "campus_sala", "continuidade": "cidade_oficina"},
        "prova": {"preparar": "campus_sala", "evento": "campus_sala", "retorno": "campus_sala", "continuidade": "campus_sala"},
        "concurso_joice": {"preparar": "favor_mercado_atelie", "confirmar": "campus_sala", "evento": "favor_mercado_salao",
                           "relato": "campus_sala", "retorno": "campus_sala", "continuidade": "favor_mercado_atelie"},
        "feira": {"preparar": "favor_praca", "retorno": "favor_praca"},
        "jantar": {"preparar": "favor_republica_cozinha", "retorno": "favor_republica_cozinha", "continuidade": "favor_republica_cozinha"},
        "cineclube": {"preparar": "favor_cine_foyer", "evento": "favor_cine_sala", "retorno": "favor_cine_foyer", "continuidade": "favor_cine_cabine"},
        "varal_chuva": {"preparar": "favor_aterro", "retorno": "favor_aterro", "continuidade": "favor_aterro"},
        "campus_avesso": {"preparar": "campus_sala", "evento": "campus_sala", "selecionar": "campus_sala",
                          "retorno": "campus_sala", "continuidade": "campus_sala"},
        "foto_joice": {"preparar": "favor_orla", "retorno": "campus_sala", "continuidade": "campus_sala"},
        "portfolio": {"preparar": "favor_galeria_corredor", "retorno": "favor_galeria_corredor", "continuidade": "favor_galeria_mesa"},
        "catalogo": {"preparar": "favor_galeria_balcao", "retorno": "favor_galeria_balcao", "continuidade": "favor_galeria_bancada"},
        "academia": {"preparar": "favor_academia_recepcao", "retorno": "favor_academia_recepcao", "continuidade": "favor_academia_estudio"},
        "voluntariado": {"preparar": "favor_pontes_sala", "retorno": "favor_pontes_sala", "continuidade": "favor_pontes_fazer"},
        "animais": {"preparar": "favor_pontes_sala", "retorno": "favor_pontes_sala", "continuidade": "favor_pontes_entrada"},
        "versoes_joice": {"preparar": "campus_sala", "retorno": "favor_cafe_esquina", "continuidade": "favor_joice_mesa"},
        "pagina_joice": {"preparar": "campus_sala", "catalogo": "favor_cafe_esquina", "cor": "favor_joice_mesa", "bilhetes": "campus_sala",
                         "painel": "campus_sala", "robo": "favor_joice_mesa", "continuidade": "favor_pontes_entrada"},
        "conta_sopa": {"preparar": "favor_republica_cozinha", "retorno": "favor_republica_cozinha", "continuidade": "favor_republica_cozinha"},
        "camisas": {"preparar": "favor_mercado_atelie", "retorno": "favor_aterro", "continuidade": "favor_mercado_atelie"},
        "plaquinha": {"preparar": "favor_pontes_sala", "retorno": "favor_pontes_entrada", "continuidade": "favor_pontes_sala"},
        "robo": {"preparar": "favor_pontes_sala", "retorno": "favor_ladeira_largo", "continuidade": "favor_pontes_entrada"},
    }
    # Etapas que Astra escreveu mas que não estão na lista de FAVORES_HISTORIAS.
    FAVORES_ETAPAS_EXTRA = {
        ("concurso_joice", "relato"): {"titulo": _("Receber o relato da Joice"), "semana_min": 8, "semana_max": 8,
                                      "lugar": "predio_projeto", "minutos": 15, "energia": 0},
    }
    # Sessões independentes: a missão e a visita da cabine continuam únicas.
    for filme, titulo in (("mare_estrelas", _("Maré de Estrelas")),
                          ("ponte_nuvens", _("A Ponte das Nuvens")),
                          ("cidade_orbital", _("Cidade Orbital"))):
        etapa = "filme_" + filme
        FAVORES_ETAPAS_EXTRA[("cineclube", etapa)] = {
            "titulo": _("Sessão alternativa · ") + titulo,
            "semana_min": 7, "semana_max": 8, "lugar": "cineclube", "minutos": 20, "energia": 0}
        FAVORES_ETAPA_POI["cineclube"][etapa] = "favor_cine_sala"
    # Sem esperar uma semana depois da anterior (15 min separados na mesma ocasião).
    FAVORES_SEM_ESPERA = (("campus_avesso", "selecionar"), ("concurso_joice", "retorno"), ("pagina_joice", "bilhetes"))
    FAVORES_JARDIM = {
        "conhecer": {"titulo": _("Jardim do prédio da Joice · conhecer o gato"), "minutos": 15, "energia": 0},
        "tigela": {"titulo": _("Jardim do prédio da Joice · entregar a tigela"), "minutos": 15, "energia": 0},
        "retorno": {"titulo": _("Jardim do prédio da Joice · voltar ao banco"), "minutos": 15, "energia": 0},
    }
    # Foto de Joice: antes da viagem o jogador escolhe a saída curta ou o café.
    FAVORES_FOTO_VARIANTES = {
        "": {"minutos": 45, "poi": "favor_orla", "duracao": 45, "local": "orla", "sufixo": ""},
        "curto": {"minutos": 30, "poi": "favor_orla", "duracao": 30, "local": "orla", "sufixo": _(" (saída curta, 30 min)")},
        "cafe": {"minutos": 45, "poi": "favor_cafe_esquina", "duracao": 45, "local": "cafe", "sufixo": _(" (no café, se chover)")},
    }

    FAVORES_ITEM_FAVOR = {
        "copa_casos": "copa_aterro", "copa_cartao": "copa_aterro",
        "cartoes_mostra": "mostra", "passe_colaborador": "mostra", "folha_prova": "prova",
        "amostra_tecido": "concurso_joice", "feira_luminaria": "feira", "feira_caixa_costura": "feira",
        "feira_porta_retrato": "feira", "feira_desenho": "feira", "feira_receita": "feira",
        "jantar_receita": "jantar", "jantar_panela_funda": "jantar", "cine_cartao_programa": "cineclube",
        "varal_impressao": "varal_chuva", "campus_suporte_fotos": "campus_avesso", "campus_camera": "campus_avesso",
        "foto_joice_moldura": "foto_joice", "foto_joice_bilhete": "foto_joice", "jardim_tigela": "foto_joice",
        "nara_zine": "portfolio", "sergio_folha_catalogo": "catalogo", "academia_cartao": "academia",
        "pontes_chave": "voluntariado", "pontes_caderno": "voluntariado", "bento_caderno_campo": "animais",
        "versoes_etiqueta": "versoes_joice", "pagina_peca": "pagina_joice",
        "guto_conta_lapis": "conta_sopa", "danilo_etiqueta_a0": "camisas", "bento_plaquinha_teste": "plaquinha",
        "convite_desenho": "convite_joice",
    }
    # Só o que é seu e não tem destino reservado pode sair numa troca.
    FAVORES_ITENS_TROCAVEIS = ("passe_colaborador", "amostra_tecido", "cine_cartao_programa",
                               "campus_suporte_fotos", "nara_zine")

    # Passagens entre salas do mesmo prédio, de dois tipos (não gastam minutos):
    #  - hotspot de porta: retângulo sobre uma porta ou abertura que existe na arte do fundo (conferido nos
    #    PNG; fica na área livre, longe do painel da sala em x > 1260 e da lista de salas em y > 610);
    #  - atalho de saída: a passagem não tem porta visível e livre no ângulo do fundo (a porta pintada está
    #    atrás do painel, ou é janela, estante, ferramenta ou tela). Vira uma pílula rotulada logo acima da
    #    lista de salas, nunca um clique sobre a arte. Dois encaixes por sala.
    _FAV_ATALHO_A = (40, 536, 440, 64)
    _FAV_ATALHO_B = (500, 536, 440, 64)
    FAVORES_ATALHOS = (_FAV_ATALHO_A, _FAV_ATALHO_B)
    FAVORES_PORTAS = {
        "favor_aterro": [("copa_mesa", _FAV_ATALHO_A, _("Mesa da copa"))],
        "copa_mesa": [("favor_aterro", _FAV_ATALHO_A, _("Voltar ao abrigo e à exposição"))],
        "favor_galeria_corredor": [("favor_galeria_balcao", _FAV_ATALHO_A, _("Balcão da loja de Sérgio")),
                                   ("favor_galeria_mesa", (700, 400, 220, 200), _("Mesa de artistas"))],
        "favor_galeria_mesa": [("favor_galeria_corredor", _FAV_ATALHO_A, _("Corredor da galeria"))],
        "favor_galeria_balcao": [("favor_galeria_corredor", _FAV_ATALHO_A, _("Corredor da galeria")),
                                 ("favor_galeria_bancada", _FAV_ATALHO_B, _("Bancada de reparos"))],
        "favor_galeria_bancada": [("favor_galeria_balcao", _FAV_ATALHO_A, _("Balcão da loja"))],
        "favor_academia_recepcao": [("favor_academia_estudio", (780, 200, 300, 400), _("Estúdio do grupo"))],
        "favor_academia_estudio": [("favor_academia_recepcao", _FAV_ATALHO_A, _("Recepção"))],
        "favor_cine_foyer": [("favor_cine_sala", (770, 230, 420, 370), _("Sala de projeção"))],
        "favor_cine_sala": [("favor_cine_foyer", _FAV_ATALHO_A, _("Foyer")),
                            ("favor_cine_cabine", _FAV_ATALHO_B, _("Cabine de projeção"))],
        "favor_cine_cabine": [("favor_cine_sala", _FAV_ATALHO_A, _("Sala de projeção"))],
        "favor_mercado_atelie": [("favor_mercado_salao", _FAV_ATALHO_A, _("Salão da mostra"))],
        "favor_mercado_salao": [("favor_mercado_atelie", _FAV_ATALHO_A, _("Ateliê"))],
        "favor_pontes_entrada": [("favor_pontes_sala", (560, 430, 240, 170), _("Sala comunitária")),
                                 ("favor_ladeira_largo", _FAV_ATALHO_A, _("Subir a ladeira até o largo"))],
        "favor_ladeira_largo": [("favor_pontes_entrada", _FAV_ATALHO_A, _("Descer até o Centro Pontes"))],
        "favor_pontes_sala": [("favor_pontes_entrada", _FAV_ATALHO_A, _("Entrada e rua")),
                              ("favor_pontes_fazer", (900, 270, 300, 280), _("Sala de fazer"))],
        "favor_pontes_fazer": [("favor_pontes_sala", _FAV_ATALHO_A, _("Sala comunitária"))],
    }

    # Arte real por item, só onde o arquivo existe: o nome do catálogo de Astra nem sempre
    # é o do arquivo produzido. Uma tupla mostra as peças lado a lado; None = sem arte.
    FAVORES_ITEM_ARTE = {
        "folha_prova": [("artefatos", "folha_prova_corrigida")],
        "cine_cartao_programa": [("objetos", "cine_cartao_participante"), ("objetos", "cine_programa")],
        "varal_impressao": [("artefatos", "varal_impressao_tarde")],
        "pontes_chave": [("objetos", "pontes_gancho_com_chave")],
    }
    # Escolhas das histórias que decidem onde um presente fica: (favor, chave) -> itens possíveis.
    FAVORES_DESTINO_CHAVES = {
        ("foto_joice", "destino_presente"): ("foto_joice_moldura", "foto_joice_bilhete"),
        ("varal_chuva", "destino_impressao"): ("varal_impressao",),
    }
    # O que pode ficar à vista no quarto: objetos próprios com arte. "parede" ou "mesa".
    FAVORES_QUARTO_TIPO = {
        "copa_cartao": "mesa",
        "foto_joice_moldura": "mesa", "foto_joice_bilhete": "mesa", "varal_impressao": "parede", "convite_desenho": "parede",
        "nara_zine": "mesa", "passe_colaborador": "mesa", "amostra_tecido": "mesa",
        "cine_cartao_programa": "mesa", "academia_cartao": "mesa", "campus_suporte_fotos": "parede",
        "bento_caderno_campo": "mesa", "pontes_caderno": "mesa",
        "versoes_etiqueta": "mesa", "pagina_peca": "mesa",
        "guto_conta_lapis": "mesa", "danilo_etiqueta_a0": "mesa", "bento_plaquinha_teste": "mesa",
    }
    FAVORES_QUARTO_TAM = {"convite_desenho": (150, 195), "foto_joice_bilhete": (150, 105),
                          "varal_impressao": (140, 95), "campus_suporte_fotos": (140, 95),
                          "cine_cartao_programa": (240, 110)}
    # (x do centro, y do pé, escala; na mesa, também a altura do objeto deitado, em fração) sobre a imagem do quarto em 1920x1080, manhã e noite.
    # Mesa: ao lado do travesseiro, criado-mudo e colcha. Na cama, sempre à esquerda de x = 836: a camada
    # do quarto fica por cima das pessoas, e alguém pode parar em qualquer ponto dali até a escrivaninha.
    # Parede: o canto direito do mural é da foto do epílogo. Na escrivaninha, a cadeira e o notebook tomam o lugar.
    # Cavalete em pé: guarda a vaga de parede, mas é desenhado apoiado na escrivaninha.
    FAVORES_QUARTO_FIXO = {"campus_suporte_fotos": (1300, 578, 0.55)}
    FAVORES_QUARTO_SLOTS = {
        "mesa": [(716, 656, 0.42, 0.34), (292, 670, 0.38, 0.26), (796, 660, 0.42, 0.34)],
        "parede": [(225, 355, 1.0), (1650, 205, 1.0), (405, 355, 1.0), (1630, 430, 1.0)],
    }
    # Quem aparece nos balões do mapa enquanto uma etapa do favor está aberta no local.
    # Somente pessoas com retrato produzido; as demais falam sem aparecer.
    FAVORES_PESSOAS = {
        "npc_roommate": {"nome": _("Rafa"), "arquivo": "images/characters/amigo/neutral.png", "favores": ("jantar",)},
        "copa_tomas": {"nome": NOME_COPA_TOMAS, "arquivo": "images/characters/copa_tomas/a_prancheta.png", "favores": ("copa_aterro",)},
        "copa_danilo": {"nome": NOME_COPA_DANILO, "arquivo": "images/characters/copa_danilo/a_papel.png", "favores": ("copa_aterro", "camisas")},
        "copa_renato": {"nome": NOME_COPA_RENATO, "arquivo": "images/characters/copa_renato/a_notebook.png", "favores": ("copa_aterro",)},
        "favor_celina": {"nome": NOME_FAVOR_CELINA, "arquivo": "images/favores/personagens/celina_portrait.png", "crop": (0, 0, 1254, 1254), "favores": ("cineclube",)},
        "favor_helena": {"nome": NOME_FAVOR_HELENA, "arquivo": "images/characters/helena/neutral.png", "favores": ("mostra", "prova")},
        "favor_nara": {"nome": NOME_FAVOR_NARA, "arquivo": "images/characters/nara/neutral.png", "favores": ("portfolio",)},
        "favor_sergio": {"nome": NOME_FAVOR_SERGIO, "arquivo": "images/characters/sergio/neutral.png", "favores": ("catalogo",)},
        "favor_malu": {"nome": NOME_FAVOR_MALU, "arquivo": "images/characters/malu/neutral.png", "favores": ("academia",)},
        "favor_aline": {"nome": NOME_FAVOR_ALINE, "arquivo": "images/characters/aline/neutral.png", "favores": ("voluntariado", "robo")},
        "favor_bento": {"nome": NOME_FAVOR_BENTO, "arquivo": "images/characters/bento/neutral.png", "favores": ("animais", "plaquinha", "robo")},
        "favor_nina": {"nome": NOME_FAVOR_NINA, "arquivo": "images/characters/favor_nina/portrait.png", "crop": (0, 0, 1254, 1254), "favores": ("concurso_joice",), "etapas": ("preparar", "continuidade")},
        "favor_nair": {"nome": NOME_FAVOR_NAIR, "arquivo": "images/characters/favor_nair/portrait.png", "crop": (0, 0, 1254, 1254), "favores": ("feira",)},
        "favor_lia": {"nome": NOME_FAVOR_LIA, "arquivo": "images/characters/favor_lia/portrait.png", "crop": (0, 0, 1254, 1254), "favores": ("jantar", "conta_sopa")},
        "favor_guto": {"nome": NOME_FAVOR_GUTO, "arquivo": "images/characters/favor_guto/portrait.png", "crop": (0, 0, 1254, 1254), "favores": ("jantar", "conta_sopa")},
        "favor_ademar": {"nome": NOME_FAVOR_ADEMAR, "arquivo": "images/characters/favor_ademar/portrait.png", "crop": (0, 0, 1254, 1254), "favores": ("cineclube",), "etapas": ("preparar", "evento", "retorno")},
        "favor_dora": {"nome": NOME_FAVOR_DORA, "arquivo": "images/characters/favor_dora/portrait.png", "crop": (0, 0, 1254, 1254), "favores": ("varal_chuva",)},
        "favor_iara": {"nome": NOME_FAVOR_IARA, "arquivo": "images/characters/favor_iara/portrait.png", "crop": (0, 0, 1254, 1254), "favores": ("varal_chuva",)},
    }

    # Folhas das histórias que pedem um "composto" que não existe como arquivo, mas cujas peças
    # existem: o composto é a reunião das peças reais, lado a lado, nunca uma imagem nova.
    FAVORES_ASSET_COMPOSTOS = {
        "academia_folha_mural": ("artefatos", ["academia_folha_mural_aberta", "academia_folha_mural_confirmacao"]),
        "bento_folhetos": ("artefatos", ["bento_folheto_primeiro_contato", "bento_folheto_rotina", "bento_folheto_perguntas"]),
        "campus_fotos_serie": ("artefatos", ["campus_foto_banco", "campus_foto_corredor", "campus_foto_bebedouro"]),
        "cine_cartaz": ("artefatos", ["cine_cartaz_corrigido", "cine_cartaz_corte_curto", "cine_cartaz_roda"]),
        "cine_quadros_filme": ("artefatos", ["cine_quadro_portao", "cine_quadro_toalha", "cine_quadro_frutas", "cine_quadro_onibus"]),
        "ficha_regulamento": ("artefatos", ["concurso_ficha", "concurso_regulamento"]),
        "folha_prova": ("artefatos", ["folha_prova_corrigida"]),
        "foto_joice_versoes": ("artefatos", ["foto_joice_banco_riso", "foto_joice_mureta_tranquila"]),
        "jujuba_fotos": ("artefatos", ["jujuba_foto_bola", "jujuba_foto_focinho", "jujuba_foto_retrato"]),
        "nara_obras": ("artefatos", ["nara_obra_ave", "nara_obra_janela", "nara_obra_casa"]),
        "pontes_cartoes_disponibilidade": ("artefatos", ["pontes_disponibilidade_aline", "pontes_disponibilidade_rosa", "pontes_disponibilidade_davi", "pontes_disponibilidade_extra"]),
        "sergio_cartoes": ("artefatos", ["sergio_cartao_luminaria", "sergio_cartao_caixa", "sergio_cartao_vaso"]),
        "varal_impressoes": ("artefatos", ["varal_impressao_manha", "varal_impressao_tarde", "varal_impressao_noite"]),
    }
    # Quando o passeio da foto foi combinado no café, as versões são as do café.
    FAVORES_ASSET_COMPOSTOS_CAFE = {
        "foto_joice_versoes": ("artefatos", ["foto_joice_cafe_cadeira_riso", "foto_joice_cafe_reflexo_tranquila"]),
        "foto_joice_versoes_seco": ("artefatos", ["foto_joice_cafe_cadeira_riso_seco", "foto_joice_cafe_reflexo_tranquila_seco"]),
    }
