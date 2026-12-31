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

# O dia de cada cena, para o alto do celular. Primeiro, o dia em que a cena começa; depois, a hora em que ela
# mesma chama set_time já em outro dia, e que dia é. None: a história não diz.
# Quem muda a hora ou o dia de uma cena acerta aqui também (o caso dias_das_cenas de tests/evo_tempo.rpy confere).
define RW_TEMPO_CENAS = {
    "scene_2_escritorio": ("primeiro_dia",),
    "scene_3_reuniao_inicial": ("primeiro_dia",),
    "scene_4_retorno_casa": ("primeiro_dia",),
    "scene_5_preparacao_entrevista": ("sexta",),
    "scene_6_entrevista_stakeholders": ("sexta",),
    "scene_7_avaliacao_requisitos": ("sexta",),
    "scene_8_cafe_informal": ("sexta",),
    "scene_9_retorno_casa_sem2": ("sexta",),
    "scene_10_criacao_casos_uso": ("quinta",),
    "scene_11_almoco_equipe": ("quinta",),
    "scene_12_especificacao_requisitos": ("quinta",),
    "scene_13_retorno_casa_sem3": ("sexta",),
    "scene_14_discussao_arquitetura": ("segunda",),
    "scene_15_aniversario_surpresa": ("sexta",),
    "scene_16_reuniao_gerenciamento": ("sexta",),
    "scene_17_tarde_estudos_tecnicos": ("sexta",),
    "scene_17b_resumos_ia": ("segunda",),
    # Às 3h10 da virada ainda é a noite de terça.
    "scene_18_codificacao_implementacao": ("terca", ((7, 0), "quarta")),
    "scene_18_2_codificacao_final": ("quarta",),
    "joice_projeto_saude": (None,),
    "scene_19_testes_seguranca": ("testes",),
    "scene_20_deploy_final": (None,),
    "scene_21_avaliacao_final": ("ultimo_dia",),

    "st_01_chegada": ("segunda",),
    "st_02_reuniao_ciclo": ("quarta",),
    "st_03_casa_sem1": ("sexta", ((9, 0), "sabado")),
    "st_04_preparacao": ("segunda",),
    "st_05_entrevista": ("segunda",),
    "st_06_classificacao": ("terca",),
    "st_07_social": ("quinta",),
    "st_08_casa_sem2": ("sexta",),
    "st_09_historias": ("segunda",),
    "st_10_almoco": ("terca",),
    "st_11_inspecao": ("quarta",),
    "st_12_casa_sem3": ("sexta",),
    "st_13_arquitetura": ("segunda",),
    "st_14_comemoracao": ("sexta",),
    "st_15_gestao": ("segunda",),
    "st_16_codificacao": ("terca",),
    "joice_projeto_startup": ("quinta", ((10, 0), "sexta")),
    "st_16b_duas_noites": ("sexta",),
    "st_17_testes_seguranca": ("quarta",),
    "st_17_envio_quinta": ("quinta",),
    "st_18_lancamento": ("segunda", ((12, 0), "quarta"), ((14, 20), "quinta")),

    "co_01_chegada": ("segunda",),
    "co_02_ciclo_legado": ("segunda",),
    "co_03_casa_sem1": ("sexta",),
    "co_04_preparacao": ("segunda",),
    "co_05_entrevista": ("quarta",),
    "co_06_avaliacao": ("quinta",),
    "co_07_cafe": ("sexta",),
    "co_08_casa_sem2": ("sexta",),
    "co_09_historias": ("segunda",),
    "co_10_almoco": ("terca",),
    "co_11_inspecao": ("quinta",),
    "co_12_casa_sem3": ("sexta",),
    "co_13_arquitetura": ("terca",),
    "co_14_comemoracao": ("sexta",),
    "co_15_gestao": ("segunda", ((22, 30), "quarta"), ((15, 0), "sexta")),
    "co_16_codificacao": ("segunda", ((16, 30), "quarta")),
    "co_16b_incidente": ("quinta",),
    # As cinco da tarde de terça são de co_17b_arquivo.
    "co_17_testes_seguranca": ("segunda", ((17, 0), "terca"), ((14, 30), "quarta"), ((11, 40), "quinta")),
    "co_18_implantacao_avaliacao": ("sexta", ((0, 5), "sabado"), ((15, 0), "segunda")),

    "im_ponto_parada": (None,),
    "momento_a_lista": ("domingo",),
    "momento_tres_mangas": ("domingo",),
    "momento_mudei_de_numero": (None,),
    "momento_louca_de_hoje": ("domingo",),
    "momento_o_pudim": ("sabado",),
    "momento_a_formula": ("domingo",),
    "momento_o_aviso": ("sabado",),
    "cartaz_sopa": ("domingo",),
    "scene_epilogo_conquistas_final": (None,),
}

# As horas da cena atual que ainda viram o dia.
default rw_tempo_viradas = ()

init python:
    def rw_tempo_dia(dia):
        store.cel_dia = (cel_semana(), dia) if dia else None

    def rw_tempo_label(name, abnormal):
        if name == "im_intermissao":
            # Depois do tempo livre, a cena segue no dia dele.
            rw_tempo_dia(RW_TEMPO_DIA_LIVRE[current_route()][cel_semana() - 1])
        elif name in RW_TEMPO_CENAS:
            rw_tempo_dia(RW_TEMPO_CENAS[name][0])
            store.rw_tempo_viradas = RW_TEMPO_CENAS[name][1:]

    def rw_tempo_hora(hour, minute):
        # No tempo livre o relógio é do passeio, não da cena.
        if store.rw_tempo_viradas and not store.im_semana_atual and store.rw_tempo_viradas[0][0] == (hour, minute):
            rw_tempo_dia(store.rw_tempo_viradas[0][1])
            store.rw_tempo_viradas = store.rw_tempo_viradas[1:]

    config.label_callbacks.append(rw_tempo_label)

    def rw_tempo(rota, semana, dia, hora=None, lugar=None):
        """Previsão do dia para o celular e chuva no local e hora da cena."""
        graus, icone, texto = RW_TEMPO_SEMANAS[semana]
        livre = RW_TEMPO_DIA_LIVRE[rota][semana - 1]
        if dia == "livre":
            dia = livre
        if dia not in ("segunda", "terca", "quarta", "quinta", "sexta", "sabado", "domingo", livre):
            raise ValueError("Dia narrativo desconhecido")
        if hora is None:
            hora = game_hour
        chove = False
        if semana == 1 and dia in ("sexta", "primeiro_dia"):
            icone, texto = "nuvem", _("Abafado, chuva à noite")
            chove = hora >= 18
        elif (semana, dia) in ((2, "terca"), (6, "segunda")):
            icone, texto = "chuva", _("Chuva")
            chove = True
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
