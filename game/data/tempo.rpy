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

init python:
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
