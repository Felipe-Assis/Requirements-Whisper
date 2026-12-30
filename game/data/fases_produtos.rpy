init python:
    def rw_fase_produto(rota, semana):
        """Amostra independente para cada lado da comparação. Não avança a história."""
        if semana not in range(1, 9):
            raise ValueError("Semana fora do estágio")
        desde = max(inicio for inicio in (1, 3, 6, 8) if inicio <= semana)
        montar = {"startup": _st_fase, "saude": _sa_fase, "corporativo": _co_fase}[rota]
        return dict(montar(desde, semana), rota=rota, desde=desde, semana=semana)
