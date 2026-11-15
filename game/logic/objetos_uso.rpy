# Estado separado da posse: beber não tira a garrafa da mochila.
default garrafinha_cheia = True
default caneta_emprestada_para = ""
default caneta_gestos = set()

init python:
    def beber_agua():
        if not store.item_garrafinha or not store.garrafinha_cheia:
            return False
        store.garrafinha_cheia = False
        return True

    def pode_reabastecer_garrafinha():
        # im_local fica vazio fora do tempo livre; não inferir presença pelo fundo.
        semana = store.im_semana_atual
        if not store.item_garrafinha or store.garrafinha_cheia:
            return False
        if store.im_local == "joice_casa":
            return interior_joice_agua_disponivel()
        if store.im_local != "cafe" or not im_dados(semana):
            return False
        return any(p["id"] == "cafe" and p["estado"] == "aberto"
                   for p in im_pois(semana))

    def reabastecer_garrafinha():
        if not pode_reabastecer_garrafinha():
            return False
        store.garrafinha_cheia = True
        return True

    def pode_emprestar_caneta(destinatario):
        # Só os três encontros escritos têm empréstimo. Disponibilidade no
        # celular significa estar longe, por isso a presença vem da agenda.
        encontro = {"saude": "developer_requirements", "startup": "st_mentora",
                    "corporativo": "co_mentora"}.get(current_route())
        return (destinatario == encontro and store.item_caneta
                and not store.caneta_emprestada_para
                and destinatario not in store.caneta_gestos
                and bool(im_dados(store.im_semana_atual))
                and any(p["id"] == store.im_local and p["estado"] == "aberto"
                        for p in im_pois(store.im_semana_atual))
                and destinatario in im_quem_esta(store.im_local, store.im_semana_atual))

    def caneta_evento(tipo, quem):
        # Só depois de uma mutação verdadeira: o aviso e o som saem uma vez.
        for ouvinte in list(INVENTARIO_MOVIMENTOS):
            ouvinte(tipo, "caneta", quem)
        inventario_feedback("item_emprestado" if tipo == "emprestada" else "item_devolvido",
                            "item_lend" if tipo == "emprestada" else "item_return")

    def emprestar_caneta(destinatario):
        if not pode_emprestar_caneta(destinatario):
            return False
        store.item_caneta = False
        store.caneta_emprestada_para = destinatario
        caneta_evento("emprestada", destinatario)
        return True

    def devolver_caneta(destinatario):
        if not destinatario or store.caneta_emprestada_para != destinatario:
            return False
        store.item_caneta = True
        store.caneta_emprestada_para = ""
        store.caneta_gestos.add(destinatario)
        caneta_evento("devolvida", destinatario)
        return True

    def objeto_estado(item_id):
        if item_id == "garrafinha":
            return __("Cheia · pronta para beber") if store.garrafinha_cheia else __("Vazia · reabasteça no café ou na copa")
        if item_id == "caneta":
            if store.caneta_emprestada_para:
                return __("Emprestada para {nome}").format(nome=im_nome(store.caneta_emprestada_para))
            return __("Na mochila · pronta para anotar")
        return ""
