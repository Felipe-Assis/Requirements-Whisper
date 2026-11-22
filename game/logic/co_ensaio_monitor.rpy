# co_ensaio_monitor.rpy
# Leitura do ensaio da semana 5 no monitor da janela (co_18) e consulta do chamado do
# Wellington depois da reabertura. Só lê o store: não grava ensaio, não avança o relógio
# e não mexe em nota, conquistas ou co_ensaio_dados_vistos.

define CO_MONITOR_REVERSOES = ("restauracao", "marca", "pausa")
# Cores do monitor sobre o papel do Compasso. Borda e listras ficam acima de 3:1 contra o
# fundo, para a pendência e a coluna se lerem também em cinza.
define CO_MONITOR_CORES = {"tinta": "#29232c", "meta": "#655164", "papel": "#f4f1f4", "cartao": "#ffffff",
                           "ameixa": "#42283f", "borda": "#8f7c8d", "listra": "#8f7c8d", "moldura": "#2b2730"}

init python:
    def co_ensaio_comparacao(papel=None, reversao=None, vistos=None):
        """O que o monitor pode mostrar de cada reversão, conforme o papel na quarta.

        estado da coluna: "observado" (a pessoa leu o registro), "relatado" (veio pela
        mensagem de Ingrid) ou "pendente" (não há dado nesta partida). Nada é inventado:
        o que o registro ou a mensagem não trouxe fica como None."""
        papel = store.co_ensaio_papel if papel is None else papel
        reversao = store.co_ensaio_reversao if reversao is None else reversao
        vistos = store.co_ensaio_dados_vistos if vistos is None else vistos
        if reversao not in CO_MONITOR_REVERSOES:
            return {"estado": "sem_registro", "fonte": None, "reversao": "", "colunas": []}

        dados = co_ensaio_registro_dados()
        # A restauração desfaz tudo o que a rotina gravou durante a carga: o que ela apagou
        # é o total de linhas da rotina na cópia.
        total = dados["restauracao"]["linhas_rotina_apagadas"]
        fonte = "registro" if papel in ("ensaio", "rollback") else "mensagem"
        colunas = []
        for rid in CO_MONITOR_REVERSOES:
            col = {"id": rid, "escolhida": rid == reversao, "estado": "pendente",
                   "minutos": None, "antes": None, "depois": None, "motivo": None}
            if rid == "pausa":
                col["motivo"] = "nao_ensaiada"
            elif fonte == "registro" and rid not in vistos:
                col["motivo"] = "nao_aberta"
            else:
                col["estado"] = "observado" if fonte == "registro" else "relatado"
                col["antes"] = total
                col["depois"] = total - dados[rid]["linhas_rotina_apagadas"]
                if fonte == "registro":
                    col["minutos"] = dados[rid]["minutos"]
            colunas.append(col)
        return {"estado": "ok", "fonte": fonte, "papel": papel, "reversao": reversao, "colunas": colunas}

    def co_consulta_wellington():
        """O chamado 48213 como o solicitante vê no sábado, depois de reabrir pelo celular.
        Texto fixo: é o relato de produção, separado da amostra da bancada."""
        return {
            "id": "48213",
            "titulo": _("VPN do Wellington"),
            "solicitante": NOME_CO_SOLICITANTE,
            "estado": _("Em atendimento"),
            "historico": [
                {"quando": _("Sexta"), "autor": _("central"), "evento": _("Resolvido, com a solução registrada."),
                 "solucao_anterior": _("VPN configurada; confira a conexão na subestação.")},
                {"quando": _("Sábado à tarde"), "autor": NOME_CO_SOLICITANTE, "evento": _("Reaberto pelo celular."),
                 "motivo": _("O notebook do Wellington voltou a perder a VPN na porta da subestação.")},
            ],
        }

    class CoHachura(renpy.Displayable):
        """Listras diagonais para dado pendente. A forma marca a pendência sem depender da cor."""

        def __init__(self, cor=None, fundo=None, passo=22, **kwargs):
            super(CoHachura, self).__init__(**kwargs)
            self.cor = cor or CO_MONITOR_CORES["listra"]
            self.fundo = fundo or CO_MONITOR_CORES["papel"]
            self.passo = passo

        def render(self, width, height, st, at):
            w, h = int(width), int(height)
            r = renpy.Render(w, h)
            r.fill(self.fundo)
            c = r.canvas()
            for x in range(-h, w, self.passo):
                c.line(self.cor, (x, h), (x + h, 0), width=3)
            return r
