# O bloco livre nem sempre cai na sexta. A Saúde também tem dias sem data.
define RW_TEMPO_DIA_LIVRE = {
    "saude": ("primeiro_dia", "sexta", "sexta", "sexta", "sexta", "terca", "testes", "ultimo_dia"),
    "startup": ("sexta", "sexta", "sexta", "sexta", "segunda", "terca", "quarta", "quarta"),
    "corporativo": ("sexta", "sexta", "sexta", "sexta", "sexta", "sexta", "quinta", "sexta"),
}

define RW_TEMPO_SEMANAS = {
    1: (30, "sol", _("Sol")),
    2: (27, "nuvem", _("Sol entre nuvens")),
    3: (28, "sol", _("Sol, com vento")),
    4: (30, "sol", _("Sol")),
    5: (25, "chuva", _("Pancadas de chuva")),
    6: (26, "sol", _("Sol, depois da chuva da terça")),
    7: (27, "sol", _("Sol, sem nuvem")),
    8: (24, "lua", _("Céu limpo")),
}

# O dia em que começa cada cena chamada pelas rotas, para o alto do celular. None: a história não diz.
# Quando o dia muda no meio, ou numa cena de fora desta lista, a própria cena avisa: $ cena_dia("quarta").
# O caso dias_das_cenas de tests/evo_tempo.rpy acusa a cena que faltar e o dia que a narração contradiz.
define RW_TEMPO_CENAS = {
    "scene_1_quarto": "segunda",
    "scene_2_escritorio": "primeiro_dia",
    "scene_3_reuniao_inicial": "primeiro_dia",
    "scene_4_retorno_casa": "primeiro_dia",
    "scene_5_preparacao_entrevista": "sexta",
    "scene_6_entrevista_stakeholders": "sexta",
    "scene_7_avaliacao_requisitos": "sexta",
    "scene_8_cafe_informal": "sexta",
    "scene_9_retorno_casa_sem2": "sexta",
    "scene_10_criacao_casos_uso": "quinta",
    "scene_11_almoco_equipe": "quinta",
    "scene_12_especificacao_requisitos": "quinta",
    "scene_13_retorno_casa_sem3": "sexta",
    "scene_14_discussao_arquitetura": "segunda",
    "scene_15_aniversario_surpresa": "sexta",
    "scene_16_reuniao_gerenciamento": "sexta",
    "scene_17_tarde_estudos_tecnicos": "sexta",
    "scene_17b_resumos_ia": "segunda",
    "scene_18_codificacao_implementacao": "terca",
    "scene_19_testes_seguranca": "testes",
    "scene_20_deploy_final": None,
    "scene_21_avaliacao_final": "ultimo_dia",

    "st_01_chegada": "segunda",
    "st_02_reuniao_ciclo": "quarta",
    "st_03_casa_sem1": "sexta",
    "st_04_preparacao": "segunda",
    "st_05_entrevista": "segunda",
    "st_06_classificacao": "terca",
    "st_07_social": "quinta",
    "st_08_casa_sem2": "sexta",
    "st_09_historias": "segunda",
    "st_10_almoco": "terca",
    "st_11_inspecao": "quarta",
    "st_12_casa_sem3": "sexta",
    "st_13_arquitetura": "segunda",
    "st_14_comemoracao": "sexta",
    "st_sabado_semana4": "sabado",
    "st_15_gestao": "segunda",
    "st_16_codificacao": "terca",
    "st_17_testes_seguranca": "quarta",
    "st_18_lancamento": "segunda",

    "co_01_chegada": "segunda",
    "co_02_ciclo_legado": "segunda",
    "co_03_casa_sem1": "sexta",
    "co_04_preparacao": "segunda",
    "co_05_entrevista": "quarta",
    "co_06_avaliacao": "quinta",
    "co_07_cafe": "sexta",
    "co_08_casa_sem2": "sexta",
    "co_09_historias": "segunda",
    "co_10_almoco": "terca",
    "co_11_inspecao": "quinta",
    "co_12_casa_sem3": "sexta",
    "co_13_arquitetura": "terca",
    "co_14_comemoracao": "sexta",
    "co_15_gestao": "segunda",
    "co_16_codificacao": "segunda",
    "co_17_testes_seguranca": "segunda",
    "co_18_implantacao_avaliacao": "sexta",

    "scene_epilogo_conquistas_final": None,
}

init python:
    def cena_dia(dia):
        """O dia da história até o fim do label chamado; na volta, vale de novo o de antes. None: a história não diz."""
        renpy.dynamic("cel_dia")
        rw_tempo_dia(dia)

    def cena_hora(hora, minuto=0):
        """A hora da cena até o fim do label chamado; na volta, vale de novo a de antes."""
        renpy.dynamic(game_hour=hora, game_minute=minuto)

    def rw_tempo_dia(dia):
        store.cel_dia = (cel_semana(), dia) if dia else None

    def rw_tempo_label(name, abnormal):
        if name in RW_TEMPO_CENAS:
            rw_tempo_dia(RW_TEMPO_CENAS[name])

    config.label_callbacks.append(rw_tempo_label)

    def rw_tempo(rota, semana, dia, hora=None, lugar=None):
        """Previsão do dia para o celular e chuva no local e hora da cena."""
        graus, icone, texto = RW_TEMPO_SEMANAS[semana]
        if dia == "livre":
            dia = RW_TEMPO_DIA_LIVRE[rota][semana - 1]
        if dia not in CEL_DIAS:
            raise ValueError("Dia narrativo desconhecido")
        if hora is None:
            hora = game_hour
        chove = False
        # Na Saúde, a segunda-feira da abertura é o próprio primeiro dia.
        if semana == 1 and (dia in ("sexta", "primeiro_dia") or (rota, dia) == ("saude", "segunda")):
            icone, texto = "nuvem", _("Abafado, chuva à noite")
            chove = hora >= 18
        elif (semana, dia) in ((2, "terca"), (6, "segunda")):
            icone, texto = "chuva", _("Chuva")
            chove = True
        elif (rota, semana, dia) == ("startup", 4, "domingo"):
            # A chuva da tarde leva você ao abrigo do Aterro (st_sabado_domingo).
            icone, texto = "chuva", _("Pancadas de chuva")
            chove = hora >= 14
        elif semana == 5:
            # A conversa pode ser na casa ou no campus. O Aterro e a praça estão secos.
            chove = lugar in ("joice_casa", "casa_joice", "joice_campus", "predio_projeto")
            if lugar == "jardim_joice":
                icone, texto = "nuvem", _("Intervalo entre pancadas")
        elif semana == 6 and rota == "startup":
            texto = _("Sol")
        elif semana == 6 and dia == "terca":
            icone, texto = "chuva", _("Chuva à noite")
            # A virada das 3h10 ainda pertence à terça. Quarta é outro dia narrativo.
            chove = hora >= 18 or hora < 6
        return dict(dia=dia, graus=graus, icone=icone, texto=texto, chove=chove)
