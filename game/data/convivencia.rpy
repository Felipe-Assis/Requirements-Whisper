# Passeios públicos depois de conhecer a pessoa. Uma etapa exigida é um fato,
# não um compromisso novo nem uma conclusão implícita do favor.
init python:
    CONVIVENCIA_MENTORIAS = {
        "saude": {2: ("saude_npc_ivo",), 3: ("saude_npc_recepcao",), 5: ("saude_npc_celia",)},
        "startup": {1: ("st_npc_joana", "st_npc_rayane"), 2: ("st_npc_joana", "st_npc_rayane"),
                    3: ("st_npc_joana",), 4: ("st_npc_rayane", "st_npc_italo"),
                    5: ("st_npc_joana", "st_npc_rayane")},
    }
    # Estes registros só são concedidos depois da cena obrigatória de casa
    # de cada campanha; são prova de progresso para saves sem contato de Rafa.
    CONVIVENCIA_RAFA_REGISTROS = {"saude": "saude_reg_entrevista", "startup": "st_reg_elicitacao", "corporativo": "co_reg_legado"}
    CONVIVENCIA_DIURNA = {"rafa_praca", "guto_praca", "ivo_praca", "bento_aterro", "nara_aterro", "tomas_orla"}
    CONVIVENCIA_ENCONTROS = {}
    for _cv_id, _cv_cid, _cv_poi, _cv_ini, _cv_fim, _cv_favor, _cv_etapa, _cv_atividade in (
        ("nina_cafe", "favor_nina", "favor_cafe_esquina", 5, 6, "concurso_joice", "preparar", _("Escolhendo um lanche antes de sair")),
        ("nina_cine", "favor_nina", "favor_cine_foyer", 7, 8, "concurso_joice", None, _("Lendo a programação por vontade própria")),
        ("aline_galeria", "favor_aline", "favor_galeria_corredor", 6, 7, "voluntariado", "preparar", _("Procurando uma gravura para presentear")),
        ("aline_orla", "favor_aline", "favor_orla", 8, 8, "voluntariado", "retorno", _("Fazendo uma pausa junto à mureta")),
        ("guto_praca", "favor_guto", "favor_praca", 5, 6, "jantar", None, _("Lendo no banco da praça")),
        ("guto_cine", "favor_guto", "favor_cine_foyer", 7, 8, "jantar", None, _("Escolhendo um filme para ver")),
        ("ademar_galeria", "favor_ademar", "favor_galeria_corredor", 7, 8, "cineclube", "evento", _("Olhando uma gravura para sua casa")),
        ("antonio_orla", "favor_malu", "favor_orla", 5, 6, "academia", None, _("Fazendo uma pausa com seu lanche")),
        ("antonio_cafe", "favor_malu", "favor_cafe_esquina", 7, 8, "academia", None, _("Escolhendo uma música para ouvir depois")),
        ("sergio_feira", "favor_sergio", "favor_praca", 7, 8, "catalogo", None, _("Visitando as mesas da feira")),
        ("bento_aterro", "favor_bento", "favor_aterro", 7, 8, "animais", None, _("Passeando no parque sem pressa")),
        ("nara_aterro", "favor_nara", "favor_aterro", 5, 7, "portfolio", None, _("Desenhando a sombra das árvores")),
        ("dora_feira", "favor_dora", "favor_praca", 7, 8, "varal_chuva", None, _("Olhando os objetos das mesas")),
        ("iara_cine", "favor_iara", "favor_cine_foyer", 7, 8, "varal_chuva", None, _("Conferindo o horário da sessão")),
        ("lia_praca", "favor_lia", "favor_praca", 5, 8, "jantar", None, _("Parando para tomar uma água")),
        ("helena_cafe", "favor_helena", "favor_cafe_esquina", 5, 8, "mostra", None, _("Lendo um livro entre dois compromissos")),
        ("nair_galeria", "favor_nair", "favor_galeria_corredor", 8, 8, "feira", None, _("Procurando uma moldura para um desenho")),
        ("celina_praca", "favor_celina", "favor_praca", 7, 8, "cineclube", None, _("Descansando longe da cabine de projeção")),
        ("tomas_orla", "copa_tomas", "favor_orla", 5, 8, "copa_aterro", None, _("Caminhando sem a prancheta na mão")),
        ("danilo_cafe", "copa_danilo", "favor_cafe_esquina", 5, 8, "copa_aterro", None, _("Fazendo uma pausa para o café")),
        ("renato_galeria", "copa_renato", "favor_galeria_corredor", 5, 8, "copa_aterro", None, _("Olhando uma exposição sem produzir relato")),
    ):
        CONVIVENCIA_ENCONTROS[_cv_id] = {
            "id": _cv_id, "cid": _cv_cid, "poi": _cv_poi,
            "semana_min": _cv_ini, "semana_max": _cv_fim,
            "favor": _cv_favor, "etapa": _cv_etapa,
            "label": "convivencia_" + _cv_id, "atividade": _cv_atividade,
        }

    # Também há nova ocasião para quem concluiu os retornos antigos antes
    # da expansão do celular. Cada rota conserva as pessoas que apresentou.
    for _cv_id, _cv_cid, _cv_poi, _cv_rota, _cv_atividade in (
        ("rafa_praca", "npc_roommate", "favor_praca", "", _("Lendo no banco antes de voltar para casa")),
        ("sonia_cafe", "saude_npc_recepcao", "favor_cafe_esquina", "saude", _("Tomando um café fora do intervalo do balcão")),
        ("ivo_praca", "saude_npc_ivo", "favor_praca", "saude", _("Passeando e olhando as árvores")),
        ("celia_galeria", "saude_npc_celia", "favor_galeria_corredor", "saude", _("Escolhendo um cartão para presentear")),
        ("joana_cafe", "st_npc_joana", "favor_cafe_esquina", "startup", _("Fazendo uma pausa na leitura")),
        ("rayane_orla", "st_npc_rayane", "favor_orla", "startup", _("Descansando com a bicicleta ao lado")),
        ("italo_cafe", "st_npc_italo", "favor_cafe_esquina", "startup", _("Escolhendo um lanche depois da aula")),
    ):
        CONVIVENCIA_ENCONTROS[_cv_id] = {
            "id": _cv_id, "cid": _cv_cid, "poi": _cv_poi, "rota": _cv_rota,
            "semana_min": 4, "semana_max": 8, "favor": "", "etapa": None,
            "label": "convivencia_" + _cv_id, "atividade": _cv_atividade,
        }

    CONVIVENCIA_ENCONTROS["rosangela_praca"] = {
        "id": "rosangela_praca", "cid": "co_supervisora", "rota": "corporativo",
        "poi": "favor_praca", "semana_min": 5, "semana_max": 8, "favor": "", "etapa": None,
        "label": "convivencia_rosangela_praca", "atividade": _("Procurando um disco nas mesas da feira"),
    }

    # Despedidas que lembram o que a pessoa fez num favor. Uma lembrança por
    # encontro, só com variantes fechadas: texto digitado nunca entra aqui.
    # O assunto é compartilhado por quem tiver outro encontro sobre o mesmo fato.
    CONVIVENCIA_LEMBRANCAS = {
        "sergio_feira": {"assunto": "catalogo:atualizacao", "variantes": ("catalogo", "vitrine")},
        "nair_galeria": {"assunto": "feira:luminaria", "variantes": ("devolvida", "pendente")},
        "danilo_cafe": {"assunto": "copa_aterro:espera", "variantes": ("ordem_completos", "janela_sorteio")},
        # Segundo grupo: só entram fatos que o jogador viveu e que o favor registra.
        # Encontros da mesma pessoa compartilham o assunto, então ela o conta uma vez só.
        "nina_cafe": {"assunto": "concurso_joice:observacao", "variantes": ("repetir", "relato")},
        "nina_cine": {"assunto": "concurso_joice:observacao", "variantes": ("repetir", "relato")},
        "guto_praca": {"assunto": "jantar:cardapio", "variantes": ("prato", "partes", "turnos")},
        "guto_cine": {"assunto": "jantar:cardapio", "variantes": ("prato", "partes", "turnos")},
        "lia_praca": {"assunto": "jantar:tarefa", "variantes": ("mesa", "lavar")},
        "celina_praca": {"assunto": "cineclube:sessao", "variantes": ("curta", "comentada", "roda")},
        "nara_aterro": {"assunto": "portfolio:abertura", "variantes": ("tema", "processo")},
        "antonio_orla": {"assunto": "academia:pagina", "variantes": ("horarios", "pedido")},
        "antonio_cafe": {"assunto": "academia:visita", "variantes": ("observar", "conversa")},
        "bento_aterro": {"assunto": "animais:passeio", "variantes": ("caminhar", "curto", "banco")},
    }
