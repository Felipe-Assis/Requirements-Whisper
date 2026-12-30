init python:
    def rw_fase_produto(rota, semana, outro_lado=False):
        """Amostra independente para cada lado da comparação. Não avança a história."""
        if semana not in range(1, 9):
            raise ValueError("Semana fora do estágio")
        desde = max(inicio for inicio in (1, 3, 6, 8) if inicio <= semana)
        if rota == "corporativo" and semana == 8 and "implantacao_compasso" not in rw_apps_eventos:
            desde = 6
        if outro_lado and (rota != "startup" or semana not in (6, 8)):
            raise ValueError("Comparação do GranaGo disponível nas semanas 6 e 8")
        if rota == "startup":
            fase = _st_fase(desde, semana, outro_lado)
        else:
            fase = {"saude": _sa_fase, "corporativo": _co_fase}[rota](desde, semana)
        return dict(fase, rota=rota, desde=desde, semana=semana)
