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

    def jogos_diante_do_leo():
        """Pontos de quem joga menos os do Léo de hoje: 720, ou o que ele fez na volta. Zero é empate."""
        return store.jogos_recorde.get("louca", 0) - (store.leo_revanche or 720)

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

    def jogos_rafa_deu_a_vez():
        """Depois da praça, a semana 6 é da primeira ida à padaria. A novidade da cozinha espera a 7 ou a 8."""
        memoria = store.convivencia_memoria
        return "rafa_praca" in memoria and memoria.get("rafa_padaria", 9) >= 6

    def jogos_rafa_novidade():
        """O label que Rafa puxa sozinho na cozinha, ou None."""
        semana = store.im_semana_atual
        novos = jogos_rafa_niveis()[0]
        # A volta do Léo estragaria a surpresa do 720: se ela ficou esperando, vem antes.
        if semana == 7 and not jogos_ja_falou("rafa") and not (4 in novos and jogos_rafa_deu_a_vez()):
            return "jogos_papo_rafa"
        if semana == 8 and not jogos_ja_falou("louca_escorredor"):
            return "louca_escorredor"
        if novos:
            return "louca_nivel_%d" % novos[0]
        if 4 <= semana <= 6 and not jogos_louca_jogou() and not jogos_ja_falou("louca_nunca"):
            return "louca_nunca"
        return None

    def jogos_rafa_mais():
        """O próximo assunto da mesma visita, para quem quiser ficar."""
        novos, antigos = jogos_rafa_niveis()
        if store.im_semana_atual == 8 and not novos and jogos_ja_falou("rafa_volta") and not jogos_ja_falou("rafa"):
            return "jogos_papo_rafa"
        if novos or antigos:
            return "louca_nivel_%d" % (novos + antigos)[0]
        if store.im_semana_atual >= 7 and not jogos_louca_jogou() and not jogos_ja_falou("louca_nunca"):
            return "louca_nunca"
        return None

    def jogos_rafa_na_cozinha():
        # Rafa está num lugar só. A semana 5 é do banco da praça, até esse passeio acontecer.
        if store.im_semana_atual == 5 and "rafa_praca" not in store.convivencia_memoria:
            return False
        if store.im_semana_atual == 6 and jogos_rafa_deu_a_vez():
            return False
        return jogos_rafa_novidade() is not None

    def jogos_recado_da_semana(semana, manha=None):
        """O label da mensagem de jogo que chega em casa no fim desta semana, ou None. É no máximo uma,
        contando o convite que alguém já tenha mandado. manha: True só as de cedo, False só as da noite."""
        # Na virada, tudo o que tinha lugar reservado nesta semana já veio ou não vem mais.
        chegaram = recados_da_semana()
        if recados_tem_jogo() or len(chegaram) >= RECADOS_POR_SEMANA:
            return None
        # De manhã, o que tem lugar reservado para mais tarde ainda não veio.
        if manha and not recados_cabe():
            return None
        escreveram = [cid for cid, _entrega in chegaram]
        # A revelação de Seu Ivo ou de Joana só cabe até a 7. Joice pode esperar a 8, e por isso vem por último.
        # Quem encontrou os dois antes de o jogo do pombo existir recebe o assunto pelo celular.
        for cid, passeio, marca in () if manha is False else (("saude_npc_ivo", "ivo_praca", "ivo"), ("st_npc_joana", "joana_cafe", "joana")):
            if (5 <= semana <= 7 and store.convivencia_memoria.get(passeio, 9) < 5 and not jogos_ja_falou(marca)
                    and getattr(store, "contato_" + cid, False) and cid not in escreveram):
                return "jogos_recado_" + marca
        if manha:
            return None
        if 5 <= semana <= 7 and current_route() == "startup" and not jogos_ja_falou("davi") and "st_mobile" not in escreveram:
            return "jogos_papo_davi"
        # Joice pode começar duas conversas na mesma semana (rodada 10). O convite é da noite seguinte ao apoio:
        # quando o apoio cai no domingo, já seria segunda, e ele espera a 8.
        if semana == 7 and joice_conhece() and not jogos_ja_falou("joice_frescobol") and not namoro_comecou_no_domingo():
            return "jogos_joice_frescobol"
        return None

    def jogos_convite_adiado(semana):
        """A semana 8 não tem virada: o convite de Joice que não coube na 7 espera no Papo desde o começo do tempo livre."""
        if semana != 8 or not joice_conhece() or jogos_ja_falou("joice_frescobol") or recados_tem_jogo():
            return
        marcados = [r for r in RECADOS if r.get("marcado") and r["semana"] == 8 and r["rota"] == current_route()
                    and not papo_entregue(r["de"], "chega:" + r["id"])]
        if len(recados_da_semana()) + len(marcados) + len(recados_reservas()) < RECADOS_POR_SEMANA:
            store.jogos_conversas.add("joice_frescobol")
            recados_entregar("jogos_joice")

    def jogos_joice_resposta():
        """O que quem joga respondeu ao convite de Joice, enquanto a rodada não aconteceu. None se não há rodada."""
        if papo_entregue("joice", "jogos_joice:4"):
            return None
        for oid in ("bora", "baixar", "depois"):
            if papo_entregue("joice", "roteiro:recado_jogos_joice:%s:assistant" % oid):
                return oid
        return None

    def jogos_passou_do_ivo():
        return store.jogos_recorde.get("pombo", 0) > jogos_ponto_de("saude_npc_ivo", "pombo")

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
