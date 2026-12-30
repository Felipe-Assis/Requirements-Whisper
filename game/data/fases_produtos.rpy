init python:
    def rw_produto_publicado(rota):
        """O que a história já pôs no ar. A chegada da semana 8, sozinha, não publica nada."""
        if rota == "startup":
            return bool(st_versao_bia())
        return {"saude": "publicacao_byebyefumo", "corporativo": "implantacao_compasso"}[rota] in rw_apps_eventos

    def rw_fase_produto(rota, semana, outro_lado=False):
        """Amostra independente para cada lado da comparação. Não avança a história."""
        if semana not in range(1, 9):
            raise ValueError("Semana fora do estágio")
        desde = max(inicio for inicio in (1, 3, 6, 8) if inicio <= semana)
        if semana == 8 and not rw_produto_publicado(rota):
            desde = 6
        if outro_lado and (rota != "startup" or desde not in (6, 8)):
            raise ValueError("Comparação do GranaGo disponível nas semanas 6 a 8")
        if rota == "startup":
            fase = _st_fase(desde, semana, outro_lado)
        else:
            fase = {"saude": _sa_fase, "corporativo": _co_fase}[rota](desde, semana)
        return dict(fase, rota=rota, desde=desde, semana=semana)
