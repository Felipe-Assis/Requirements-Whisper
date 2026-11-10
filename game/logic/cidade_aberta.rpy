default cidade_oficinas = {}

init python:
    def cidade_oficina_anterior(semana, rota=None):
        escolhas = store.cidade_oficinas.get(im_rota(rota), {})
        anteriores = [n for n in escolhas if n < semana]
        return escolhas[max(anteriores)] if anteriores else None

    def cidade_oficina_escolher(escolha):
        # A escolha acontece depois de o motor cobrar a ação; não há outro relógio.
        semana = store.im_semana_atual
        if (escolha not in ("escuta", "prototipo") or not semana or semana < 2
                or store.im_local != "cidade_oficina"
                or store.im_bloco_atual in ("terca", "quinta")):
            return False
        escolhas = store.cidade_oficinas.setdefault(current_route(), {})
        if semana in escolhas:
            return False
        escolhas[semana] = escolha
        return True
