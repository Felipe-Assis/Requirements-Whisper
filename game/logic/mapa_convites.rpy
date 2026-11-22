# Pista de favor no endereço do mapa: uma palavra por lugar, tirada só das
# ações de favor que a consulta do mapa (im_opcoes) já marca como possíveis
# agora. Nunca vem de retrato, texto de botão, sala reservada, encontro de
# passagem ou ação bloqueada; por isso mapa e lista mostram a mesma pista.
init 7 python:

    # Ordem de prioridade: um combinado pesa mais que um retorno, que pesa
    # mais que um convite ainda não aceito.
    IM_PISTAS_ORDEM = ("combinado", "retorno", "convite")
    IM_PISTAS_ROTULO = {
        "combinado": _("Combinado"),
        "retorno": _("Voltar para conversar"),
        "convite": _("Convite"),
    }

    def im_pista_tipo(alvo):
        """Tipo da etapa pelo estado do favor (aceite e etapa), nunca pelo rótulo."""
        a = favor_alvo(alvo)
        if a is None:
            return None
        if a["jardim"]:
            return "retorno" if a["arg"] == "retorno" else "combinado"
        favor_id, etapa = a["favor"], a["etapa"]
        if not favor_aceito(favor_id):
            return "convite"
        if etapa == "retorno" or (favor_id, etapa) == ("concurso_joice", "relato"):
            return "retorno"
        if etapa == "continuidade" and favor_id in FAVORES_CONTINUIDADE_CONVERSA:
            return "retorno"
        return "combinado"

    def im_pista_lugar(ops):
        """Tipo da pista de um lugar a partir das opções das salas dele, ou None."""
        tipos = set()
        for o in ops:
            if o.get("acao") != "favor" or not o.get("ok"):
                continue
            # Sala reservada é combinada em particular: não ganha aviso público.
            if FAVORES_SALAS.get(o.get("poi"), {}).get("reservada"):
                continue
            tipo = im_pista_tipo(o.get("alvo"))
            if tipo:
                tipos.add(tipo)
        for tipo in IM_PISTAS_ORDEM:
            if tipo in tipos:
                return tipo
        return None

    def im_pista_rotulo(tipo):
        return __(IM_PISTAS_ROTULO[tipo]) if tipo in IM_PISTAS_ROTULO else ""

    def im_pista_tamanho():
        return 18 + (4 if texto_maior_ativo() else 0) + (4 if renpy.variant("small") else 0)

    def im_pista_caixa(rotulo, pos_nome):
        """
        Retângulo (x, y, w, h) da etiqueta, logo abaixo do nome do lugar.
        Fica entre a barra de cima e o rodapé e dentro da largura da tela;
        se não cabe abaixo, sobe para cima do nome.
        """
        tam = im_pista_tamanho()
        # Estimativa para texto em negrito, com folga (a predição não mede texto).
        w = int(len(rotulo) * tam * 0.7) + 40
        h = tam + 18
        x = int(pos_nome[0] - w / 2)
        x = max(8, min(x, config.screen_width - 8 - w))
        y = pos_nome[1] + 26
        if y + h > IM_RODAPE - 6:
            y = pos_nome[1] - h - 4
        y = max(IM_TOPO + 6, y)
        return (x, y, w, h)

    def im_pista_folga(lg):
        """Espaço que um balão aberto para baixo deixa para a etiqueta do lugar."""
        if not lg.get("pista"):
            return 0
        return im_pista_caixa(lg["pista_rotulo"], (0, 0))[3] + 6
