# jogos_conversas.rpy
# Quando cada conversa sobre os joguinhos pode acontecer. As cenas ficam em story/jogos/.
# jogos_conversas (data/joguinhos.rpy) guarda o que já foi dito. Nada aqui dá amizade, registro ou conquista.

init python:
    # Rafa e a louça: nível -> primeira semana da conversa.
    JOGOS_RAFA_SEMANA = {1: 4, 2: 4, 3: 5, 4: 6, 5: 6}

    def jogos_ja_falou(marca):
        return marca in store.jogos_conversas

    def jogos_louca_jogou():
        return store.louca_rodadas > 0 or "louca" in store.jogos_recorde

    def jogos_rafa_niveis():
        """(o que é novidade, o que ficou para trás): níveis ainda não conversados que já cabem na semana."""
        if not jogos_louca_jogou():
            return [], []
        abertos = [n for n in range(1, jogos.nivel("louca") + 1) if store.im_semana_atual >= JOGOS_RAFA_SEMANA[n]]
        topo = max(abertos) if abertos else 0
        # Depois da volta do Léo, a surpresa do 720 já passou.
        faltam = [n for n in abertos if not jogos_ja_falou("louca_nivel_%d" % n) and not (n >= 4 and jogos_ja_falou("rafa_leo"))]
        novos = [n for n in faltam if n == topo or (topo == 5 and n == 4)]
        return novos, sorted((n for n in faltam if n not in novos), reverse=True)

    def jogos_rafa_novidade():
        """O label que Rafa puxa sozinho na cozinha, ou None."""
        semana = store.im_semana_atual
        if semana == 7 and not jogos_ja_falou("rafa"):
            return "jogos_papo_rafa"
        if semana == 8 and not jogos_ja_falou("louca_escorredor"):
            return "louca_escorredor"
        novos = jogos_rafa_niveis()[0]
        if novos:
            return "louca_nivel_%d" % novos[0]
        if 4 <= semana <= 6 and not jogos_louca_jogou() and not jogos_ja_falou("louca_nunca"):
            return "louca_nunca"
        return None

    def jogos_rafa_mais():
        """O próximo assunto da mesma visita, para quem quiser ficar."""
        novos, antigos = jogos_rafa_niveis()
        return "louca_nivel_%d" % (novos + antigos)[0] if novos or antigos else None

    def jogos_rafa_na_cozinha():
        # Rafa está num lugar só. A semana 5 é do banco da praça, até esse passeio acontecer.
        if store.im_semana_atual == 5 and "rafa_praca" not in store.convivencia_memoria:
            return False
        return jogos_rafa_novidade() is not None

    def jogos_recado_da_semana(semana):
        """O label da mensagem de jogo que chega em casa no fim desta semana, ou None. É no máximo uma."""
        if semana == 7 and joice_conhece() and not jogos_ja_falou("joice_frescobol"):
            return "jogos_joice_frescobol"
        if semana == 5 and current_route() == "startup" and not jogos_ja_falou("davi"):
            return "jogos_papo_davi"
        # Quem encontrou os dois antes de o jogo do pombo existir recebe o assunto pelo celular.
        for cid, passeio, marca in (("saude_npc_ivo", "ivo_praca", "ivo"), ("st_npc_joana", "joana_cafe", "joana")):
            if (5 <= semana <= 7 and store.convivencia_memoria.get(passeio, 9) < 5 and not jogos_ja_falou(marca)
                    and getattr(store, "contato_" + cid, False)):
                return "jogos_recado_" + marca
        return None

    def jogos_guardar(cid, entrega, resposta=None):
        """Leva ao Papo a mensagem que a cena acabou de mostrar, ou a resposta escolhida."""
        if resposta:
            return conversa_entregar(cid, entrega, "user", __(resposta), lida=True)
        texto = renpy.substitute(store._last_say_what, translate=False)
        return conversa_entregar(cid, entrega, cid, texto.split(") ", 1)[-1] if texto.startswith("(") else texto, lida=True)

    def jogos_pausa_pode(op):
        """A pausa do trabalho aceita uma rodada de quem já tem algum jogo."""
        return (op["acao"] == "descansar" and op["poi"] != "campus_sala" and "sem_jogo" not in op
                and bool(store.jogos_tem) and store.im_semana_atual >= 3)

    def jogos_colega_da_pausa():
        """Quem comenta o Cabe Mais Um na pausa, uma vez, só com quem já jogou."""
        colega = {"saude": ("developer_test", 5), "startup": ("st_mobile", 6), "corporativo": ("co_dev", 5)}[current_route()]
        if store.im_semana_atual == colega[1] and jogos_louca_jogou() and not jogos_ja_falou("segunda_" + colega[0]):
            return "louca_segunda_" + current_route()
        return None

    def jogos_comenta_partida(cid):
        """Se esta pessoa foi sua dupla no Frescobol e ainda não falou disso."""
        return "frescobol:" + cid in store.jogos_recorde and not jogos_ja_falou("depois_" + cid)

# O encontro da cozinha entra na mesma lista dos passeios: aparece no mapa e na sala, sem custo.
init 3 python:
    CONVIVENCIA_ENCONTROS["rafa_cozinha"] = {
        "id": "rafa_cozinha", "cid": "npc_roommate", "poi": "favor_republica_cozinha",
        "semana_min": 4, "semana_max": 8, "favor": "", "etapa": None, "quando": "jogos_rafa_na_cozinha",
        "label": "convivencia_rafa_cozinha", "atividade": _("Na cozinha, de celular na mão"),
    }
    G2_PASSEIOS["rafa_cozinha"] = (1180, 0.76, ((0.60, 0.34, 1.06), (0.60, 0.32, 1.12), (0.58, 0.34, 1.08)))

# O piso da cozinha nasce em favores_joice_trio, depois da lista de passeios.
init 9 python:
    G2_PISOS_PASSEIO["favor_republica_cozinha"] = G1_PISO["favor_republica_cozinha"]
