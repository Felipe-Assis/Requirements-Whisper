# Estado dos favores. Tudo aqui só muda depois de um acontecimento jogado:
# abrir notebook, mochila ou mapa nunca aceita, conclui ou entrega nada.
# Registros são substituídos por cópias (nunca alterados no lugar) para que
# o rollback restaure escolha, item e conclusão juntos.
default favores_aceitos = {}
# {favor: {escolhas, etapas {etapa: quando}, concluido, resultado, itens, cobradas, acesso_semana}}
default favores_dados = {}
# {item: {favor, estado, tipo, semana, dono, prazo, destino}}; a posse é única.
default favores_itens = {}
# Etapa em andamento no despachante (agenda, mapa): ambiente a restaurar na saída.
default favores_ctx = None

init python:
    import copy as _favor_copy

    FAVORES_SEMANA_FINAL = 8
    # Ouvintes de feedback: f(evento, favor_id, item_id) depois de cada mudança real
    # de posse; aceito e concluido chegam com item_id None. Eventos: aceito, concluido, recebido, emprestado, devolvido, entregue, saiu. Fora do save;
    # carregar ou desfazer não repete aviso, só uma nova mudança de verdade.
    FAVORES_EVENTOS = []

    def _favor_evento(evento, favor_id, item_id):
        if not FAVORES_EVENTOS and evento == "recebido":
            renpy.notify(__("Recebido: {nome}").format(nome=__(FAVORES_HISTORIAS_ITENS[item_id]["nome"])))
        for ouvinte in list(FAVORES_EVENTOS):
            ouvinte(evento, favor_id, item_id)

    def _favor_dados():
        if getattr(store, "favores_dados", None) is None:
            store.favores_dados = {}
        return store.favores_dados

    def _favor_itens():
        if getattr(store, "favores_itens", None) is None:
            store.favores_itens = {}
        return store.favores_itens

    def _favor_registro_novo():
        return {"escolhas": {}, "etapas": {}, "concluido": False, "resultado": None,
                "conclusao_semana": None, "itens": [], "cobradas": [], "acesso_semana": None}

    def _favor_ref(favor_id):
        """Leitura sem cópia: nunca altere o resultado."""
        return _favor_dados().get(favor_id) or _favor_registro_novo()

    def _favor_ler(favor_id):
        return _favor_copy.deepcopy(_favor_ref(favor_id))

    def _favor_gravar(favor_id, registro):
        novo = dict(_favor_dados())
        novo[favor_id] = registro
        store.favores_dados = novo

    def _favor_gravar_item(item_id, registro):
        novo = dict(_favor_itens())
        novo[item_id] = registro
        store.favores_itens = novo

    def _favor_agora():
        return {"semana": getattr(store, "im_semana_atual", 0),
                "bloco": getattr(store, "im_bloco_atual", "principal"),
                "hora": getattr(store, "game_hour", 0), "minuto": getattr(store, "game_minute", 0)}

    def favor_aceito(favor_id):
        return favor_id in store.favores_aceitos

    def favor_aceitar(favor_id):
        """Chamada somente depois de uma escolha explícita, nunca ao abrir uma tela."""
        if favor_id not in FAVORES or favor_id in store.favores_aceitos:
            return False
        # Substituir o registro preserva o snapshot anterior no rollback.
        aceitos = dict(store.favores_aceitos)
        aceitos[favor_id] = {
            "semana": store.im_semana_atual,
            "rota": current_route(),
            "hora": store.game_hour,
            "minuto": store.game_minute,
        }
        store.favores_aceitos = aceitos
        registro = _favor_ler(favor_id)
        registro["escolhas"]["convite"] = "aceito"
        _favor_gravar(favor_id, registro)
        # Com ouvinte (HUD), o aviso entra na fila única dele; sem ouvinte, a tela própria.
        if FAVORES_EVENTOS:
            _favor_evento("aceito", favor_id, None)
        else:
            renpy.show_screen("favor_aceito_aviso", favor_id=favor_id)
        if "rw_audio_ui" in globals():
            rw_audio_ui("favor_accept", 3)
        else:
            renpy.sound.play("audio/effects/feedback_positive.ogg")
        return True

    def favor_iniciar(favor_id):
        """Aceite explícito dentro de uma cena. Repetir não toca som nem muda a memória."""
        return favor_aceitar(favor_id)

    def favor_estado(favor_id):
        """Cópia para consulta: alterar o resultado não altera a partida."""
        registro = _favor_ler(favor_id)
        return {"escolhas": registro["escolhas"], "etapas": list(registro["etapas"]),
                "semanas": {e: q.get("semana") for e, q in registro["etapas"].items()},
                "concluido": registro["concluido"], "resultado": registro["resultado"],
                "itens": list(registro["itens"]), "acesso_semana": registro["acesso_semana"],
                "aceito": favor_id in store.favores_aceitos}

    def favor_escolher(favor_id, chave, valor):
        if favor_id not in FAVORES or not isinstance(chave, str):
            return False
        itens_destino = globals().get("FAVORES_DESTINO_CHAVES", {}).get((favor_id, chave), ())
        if itens_destino:
            if valor not in ("quarto", "mochila"):
                return False
            for item_id in itens_destino:
                item = _favor_itens().get(item_id, {})
                if item.get("estado") == "posse":
                    if item.get("destino") != valor and not favor_item_destino(item_id, valor):
                        return False
                    break
            else:
                return False
        registro = _favor_ler(favor_id)
        registro["escolhas"][chave] = valor
        if chave == "acesso" and valor is True and registro["acesso_semana"] is None:
            # A janela da visita extra é sempre posterior ao combinado.
            registro["acesso_semana"] = _favor_agora()["semana"]
        _favor_gravar(favor_id, registro)
        return True

    def favor_retornar(favor_id, etapa):
        """Confirma uma etapa realizada. Não implica conclusão nem presença em outro evento."""
        if favor_id not in FAVORES or not isinstance(etapa, str):
            return False
        registro = _favor_ler(favor_id)
        if etapa in registro["etapas"]:
            return False
        registro["etapas"][etapa] = _favor_agora()
        _favor_gravar(favor_id, registro)
        _favor_evento("atualizado", favor_id, None)
        return True

    def favor_concluir(favor_id, resultado):
        if favor_id not in FAVORES or favor_id not in store.favores_aceitos:
            return False
        registro = _favor_ler(favor_id)
        if registro["concluido"]:
            return False
        registro["concluido"] = True
        registro["resultado"] = resultado
        registro["conclusao_semana"] = _favor_agora()["semana"]
        _favor_gravar(favor_id, registro)
        if FAVORES_EVENTOS:
            _favor_evento("concluido", favor_id, None)
        else:
            renpy.show_screen("favor_concluido_aviso", favor_id=favor_id)
        # Evento semântico único: o manifesto mantém favor_complete e a fila
        # de prioridade evita que um item na mesma etapa corte a conclusão.
        if "rw_audio_feedback" in globals():
            rw_audio_feedback("conclusao")
        elif "rw_audio_ui" in globals():
            rw_audio_ui("favor_complete", 3)
        else:
            renpy.sound.play("audio/effects/recompensa.ogg")
        return True

    # ---------------- itens: posse, empréstimo, troca ----------------

    def favor_item_dados(item_id):
        return FAVORES_HISTORIAS_ITENS.get(item_id)

    def favor_item_dono(item_id):
        return FAVORES_ITEM_FAVOR.get(item_id)

    def _favor_item_valido(favor_id, item_id):
        return (favor_id in FAVORES and item_id in FAVORES_HISTORIAS_ITENS
                and FAVORES_ITEM_FAVOR.get(item_id) == favor_id)

    def _favor_registrar_item(favor_id, item_id, estado, extra=None):
        dados = FAVORES_HISTORIAS_ITENS[item_id]
        registro = {"favor": favor_id, "estado": estado, "tipo": dados["tipo"],
                    "semana": _favor_agora()["semana"], "dono": None, "prazo": None, "destino": None}
        registro.update(extra or {})
        _favor_gravar_item(item_id, registro)
        favor = _favor_ler(favor_id)
        if item_id not in favor["itens"]:
            favor["itens"].append(item_id)
            _favor_gravar(favor_id, favor)

    def favor_entregar(favor_id, item_id):
        """Presente aceito: documento ou objeto próprio. Idempotente e sem duplicar posse."""
        if (not _favor_item_valido(favor_id, item_id) or favor_id not in store.favores_aceitos
                or item_id in _favor_itens()):
            return False
        tipo = FAVORES_HISTORIAS_ITENS[item_id]["tipo"]
        if tipo in ("emprestimo", "transferencia"):
            return False
        _favor_registrar_item(favor_id, item_id, "documento" if tipo == "documento" else "posse")
        _favor_evento("recebido", favor_id, item_id)
        return True

    def favor_emprestar(favor_id, item_id, dono, prazo):
        """Retirada confirmada de um empréstimo. Só existe se a devolução cabe no calendário."""
        if not _favor_item_valido(favor_id, item_id) or item_id in _favor_itens():
            return False
        if FAVORES_HISTORIAS_ITENS[item_id]["tipo"] not in ("emprestimo", "transferencia"):
            return False
        semana = _favor_agora()["semana"]
        if not isinstance(prazo, int) or prazo < semana or prazo > FAVORES_SEMANA_FINAL:
            return False
        _favor_registrar_item(favor_id, item_id, "emprestado", {"dono": str(dono), "prazo": prazo})
        _favor_evento("emprestado", favor_id, item_id)
        return True

    def favor_devolver(favor_id, item_id):
        registro = _favor_itens().get(item_id)
        if not registro or registro["favor"] != favor_id or registro["estado"] != "emprestado":
            return False
        novo = dict(registro)
        novo["estado"] = "entregue" if registro["tipo"] == "transferencia" else "devolvido"
        novo["semana_devolucao"] = _favor_agora()["semana"]
        _favor_gravar_item(item_id, novo)
        _favor_evento(novo["estado"], favor_id, item_id)
        return True

    def favor_quarto_cabe(item_id):
        """Índice livre no tipo de lugar do objeto (mesa ou parede), ou None se o quarto encheu."""
        tipo = FAVORES_QUARTO_TIPO.get(item_id)
        if tipo is None:
            return None
        usados = {r.get("slot") for i, r in _favor_itens().items()
                  if r.get("destino") == "quarto" and r["estado"] == "posse" and FAVORES_QUARTO_TIPO.get(i) == tipo}
        livres = [n for n in range(len(FAVORES_QUARTO_SLOTS[tipo])) if n not in usados]
        # Papel mais alto que largo cobriria a lista do mural: vai para a parede livre.
        w, h = FAVORES_QUARTO_TAM.get(item_id, (150, 110))
        return (livres[-1] if h > w else livres[0]) if livres else None

    def favor_item_destino(item_id, destino):
        """Mover entre mochila e quarto troca o lugar do mesmo objeto; nunca cria outro."""
        registro = _favor_itens().get(item_id)
        if not registro or registro["estado"] != "posse" or destino not in ("mochila", "quarto"):
            return False
        novo = dict(registro)
        if destino == "quarto":
            if registro.get("destino") == "quarto":
                return False
            slot = favor_quarto_cabe(item_id)
            if slot is None:
                return False
            novo["slot"] = slot
        elif registro.get("destino") != "quarto":
            novo["destino"] = "mochila"
            _favor_gravar_item(item_id, novo)
            return True
        else:
            novo["slot"] = None
        novo["destino"] = destino
        _favor_gravar_item(item_id, novo)
        return True

    def favor_trocas_disponiveis():
        """Objetos próprios que podem sair numa troca; estágio, empréstimos e retratos ficam de fora."""
        return [(item_id, __(FAVORES_HISTORIAS_ITENS[item_id]["nome"]))
                for item_id, registro in _favor_itens().items()
                if registro["estado"] == "posse" and item_id in FAVORES_ITENS_TROCAVEIS]

    def favor_trocar(favor_id, oferecido, recebido):
        if favor_id not in store.favores_aceitos or not _favor_item_valido(favor_id, recebido):
            return False
        if (FAVORES_HISTORIAS_ITENS[recebido]["tipo"] != "proprio" or recebido in _favor_itens()
                or oferecido not in [i for i, _n in favor_trocas_disponiveis()]):
            return False
        # Uma troca por visita: a mesa não repõe o que já saiu.
        if any(_favor_itens().get(i, {}).get("origem") == "troca" for i in _favor_ler(favor_id)["itens"]):
            return False
        antigo = dict(_favor_itens()[oferecido])
        antigo["estado"] = "trocado"
        antigo["por"] = recebido
        _favor_gravar_item(oferecido, antigo)
        _favor_registrar_item(favor_id, recebido, "posse", {"origem": "troca"})
        _favor_evento("saiu", favor_id, oferecido)
        _favor_evento("recebido", favor_id, recebido)
        return True

    def favores_lista_dados():
        """Consultar não revela convites futuros nem altera o estado da partida."""
        resultado = []
        for favor_id, memoria in store.favores_aceitos.items():
            if favor_id in FAVORES:
                item = dict(FAVORES[favor_id])
                item.update(memoria)
                item["id"] = favor_id
                resultado.append(item)
        return resultado
