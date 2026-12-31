default chat_roteiro_progresso = {}
default chat_conhecidos = set()
default chat_conhecidos_semana = {}
# Campo antigo preservado para saves; não altera o modo roteirizado.
default chat_remoto_ativado = False
# Disponibilidade da equipe antes do tempo livre; None fora dele.
default im_disp_antes = None
# Você se despediu nesta conversa: sem assunto novo até abrir o celular de novo.
default chat_despediu = False

init python:
    def chat_conhecer(cid):
        if cid not in AMIGOS_DATA:
            return False
        store.chat_conhecidos.add(cid)
        if cid not in store.chat_conhecidos_semana:
            store.chat_conhecidos_semana[cid] = chat_semana_contexto()
        return True

    def chat_contato_pode_trocar(cid):
        return (cid in AMIGOS_DATA and cid in store.chat_conhecidos
                and not getattr(store, "contato_" + cid, False))

    def chat_pessoa_conhecida(cid):
        return (cid in AMIGOS_DATA and (cid in store.chat_conhecidos
                or getattr(store, "contato_" + cid, False)))

    def chat_contatos_ordem():
        ordem = list(route_contacts_order())
        for cid, info in CONTATOS_CIDADE.items():
            if (cid not in ordem and info["rota"] in ("", current_route())
                    and getattr(store, "contato_" + cid, False)):
                ordem.append(cid)
        if namorando() and "joice" in ordem:
            # Namorando, Joice abre a lista. Sem namoro, a ordem é a de sempre.
            ordem = ["joice"] + [c for c in ordem if c != "joice"]
        return ordem

    def chat_atualizar_disponibilidade_cidade(presentes=()):
        presentes = set(presentes)
        semana = getattr(store, "im_semana_atual", 0)
        local = getattr(store, "im_local", "")
        if semana and local and "convivencia_compromissos_no_local" in globals():
            presentes.update(convivencia_compromissos_no_local(local, semana))
        for cid in CONTATOS_CIDADE:
            setattr(store, "disponivel_" + cid, cid not in presentes)

    def chat_equipe_do_bloco():
        """No tempo livre, a agenda do mapa decide: quem está na sala do jogador não recebe mensagem,
        e quem está em outra sala, sim. As flags da cena ficam guardadas até o bloco encerrar."""
        if store.im_bloco_atual not in ("principal", "legado") or not store.im_semana_atual:
            return
        agenda = (im_dados(store.im_semana_atual) or {}).get("agenda", {})
        if store.im_disp_antes is None:
            store.im_disp_antes = {}
        for poi, pessoas in agenda.items():
            for cid in pessoas:
                store.im_disp_antes.setdefault(cid, bool(getattr(store, "disponivel_" + cid, False)))
                setattr(store, "disponivel_" + cid, cid not in agenda.get(store.im_local, ()))

    def chat_equipe_devolver():
        for cid, ligado in (store.im_disp_antes or {}).items():
            setattr(store, "disponivel_" + cid, ligado)
        store.im_disp_antes = None

    def chat_contato_disponivel(cid):
        if not getattr(store, "disponivel_" + cid, False):
            return False
        semana = getattr(store, "im_semana_atual", 0)
        local = getattr(store, "im_local", "")
        if semana and local and "favor_presentes" in globals():
            if cid in favor_presentes(local, semana):
                return False
        # A consulta também protege saves abertos durante uma cena presencial,
        # antes de uma nova atualização das flags de deslocamento.
        if semana and local and "convivencia_compromissos_no_local" in globals():
            if cid in convivencia_compromissos_no_local(local, semana):
                return False
        return True

    def chat_roteiro_acessivel(cid):
        if (cid not in AMIGOS_DATA or not getattr(store, "contato_" + cid, False)
                or not chat_contato_disponivel(cid)):
            return False
        if cid in CONTATOS_CIDADE:
            return CONTATOS_CIDADE[cid]["rota"] in ("", current_route())
        return cid == "vo" or cid in route_contacts_order()

    def _chat_roteiro_estado(cid):
        return store.chat_roteiro_progresso.get(cid, {"concluidos": set(), "atual": None})

    def chat_roteiro_pendente(cid):
        # A releitura não inicia o timer de resposta nem concede amizade.
        if chat_roteiro_acessivel(cid):
            return _chat_roteiro_estado(cid).get("pendente")
        return None

    def chat_roteiro_entregar(cid, pendente):
        # O timer pertence ao contato e à escolha que o criaram. Fechar,
        # carregar ou trocar de contato não transfere a resposta a outra pessoa.
        anterior = _chat_roteiro_estado(cid)
        if (cid != store.chat_contato_ativo or not pendente
                or chat_roteiro_pendente(cid) != pendente):
            return False
        estado = dict(anterior)
        estado.pop("pendente")
        store.chat_roteiro_progresso[cid] = estado
        entrega = _chat_roteiro_id(pendente, "assistant")
        if not chat_guardar(cid, "assistant", pendente["resposta"], entrega):
            return False
        if pendente["amizade"] and cid not in store.chat_amizade_dada:
            store.chat_amizade_dada.add(cid)
            add_friendship_point(cid, 1)
        renpy.restart_interaction()
        return True

    def _chat_roteiro_id(pendente, autor):
        return "roteiro:%s:%s:%s" % (pendente["assunto"], pendente["escolha"] or "", autor)

    def _chat_roteiro_gate(cid, assunto):
        if assunto.get("semana", 1) > chat_semana_contexto():
            return False
        if assunto.get("semana_ate", 8) < chat_semana_contexto():
            return False
        if assunto.get("fato"):
            fatos = chat_contexto_publico(cid)["fatos"]
            if assunto["fato"] not in [f["id"] for f in fatos]:
                return False
        if assunto.get("favor"):
            estado = favor_estado(assunto["favor"])
            if assunto.get("etapa") not in estado.get("etapas", {}):
                return False
        return True

    def chat_roteiro_assuntos(cid, limite=4):
        if not chat_roteiro_acessivel(cid):
            return []
        estado = _chat_roteiro_estado(cid)
        if store.chat_despediu or estado["atual"] or estado.get("pendente"):
            return []
        assuntos = CHAT_ROTEIROS.get(cid, [])
        if "apresentacao" not in estado["concluidos"]:
            return [a for a in assuntos if a["id"] == "apresentacao"]
        elegiveis = [a for a in assuntos if a["id"] not in estado["concluidos"]
                     and _chat_roteiro_gate(cid, a)]
        # Conversas da semana e acontecimentos vividos vêm antes das antigas.
        elegiveis.sort(key=lambda a: (bool(a.get("fato") or a.get("favor")), a.get("semana", 1)), reverse=True)
        return elegiveis if limite is None else elegiveis[:limite]

    def chat_roteiro_opcoes(cid):
        if not chat_roteiro_acessivel(cid) or chat_roteiro_pendente(cid):
            return []
        atual = _chat_roteiro_estado(cid)["atual"]
        if not atual:
            # Recado sem resposta não prende a conversa: as respostas dele aparecem junto dos assuntos.
            return [] if store.chat_despediu else recado_respostas(cid)
        assunto = next((a for a in CHAT_ROTEIROS.get(cid, []) if a["id"] == atual), None)
        if not assunto:
            return []
        return [dict(opcao, assunto_id=atual) for opcao in assunto["opcoes"]]

    def chat_roteiro_escolher(cid, assunto_id, escolha_id=None):
        if cid != store.chat_contato_ativo or not chat_roteiro_acessivel(cid):
            return False
        anterior = _chat_roteiro_estado(cid)
        if anterior.get("pendente"):
            return False
        assunto = next((a for a in CHAT_ROTEIROS.get(cid, []) if a["id"] == assunto_id), None)
        if not assunto or assunto_id in anterior["concluidos"]:
            return False
        estado = {"concluidos": set(anterior["concluidos"]), "atual": anterior["atual"]}
        if escolha_id is None:
            if estado["atual"] or assunto not in chat_roteiro_assuntos(cid, limite=None):
                return False
            estado["atual"] = assunto_id
            mensagens = (assunto["pergunta"], assunto["resposta"])
        else:
            opcao = next((o for o in chat_roteiro_opcoes(cid) if (o["assunto_id"], o["id"]) == (assunto_id, escolha_id)), None)
            if not opcao:
                return False
            # O recado de jogo pode ter outra resposta depois; quem controla isso é recado_respostas.
            if not assunto_id.startswith("recado_"):
                estado["concluidos"].add(assunto_id)
            estado["atual"] = None
            store.chat_despediu = escolha_id == "encerrar"
            mensagens = (opcao.get("envia") or opcao["texto"], opcao["resposta"])
            if not mensagens[1]:
                # Quem só viu a mensagem não escreve de volta.
                store.chat_roteiro_progresso[cid] = estado
                chat_guardar(cid, "user", __(mensagens[0]), _chat_roteiro_id({"assunto": assunto_id, "escolha": escolha_id}, "user"))
                renpy.restart_interaction()
                return True
        estado["pendente"] = {"assunto": assunto_id, "escolha": escolha_id,
                              "resposta": __(mensagens[1]), "amizade": escolha_id is not None and assunto.get("amizade", True)}
        store.chat_roteiro_progresso[cid] = estado
        chat_guardar(cid, "user", __(mensagens[0]), _chat_roteiro_id(estado["pendente"], "user"))
        renpy.restart_interaction()
        return True
