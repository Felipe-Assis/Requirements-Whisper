# Memória de convivência; nunca aprova ensaios nem muda uma nota técnica.
default joice_conhecida = False
default joice_intro_vista = False
default joice_entrada_semana = None
default joice_convite_casa = False
default joice_prefere_fora = False
default joice_encontros = {}
default joice_fatos = {}
default joice_visita_local = ""
default joice_caderno_visto = set()

init python:
    def joice_conhece():
        return store.joice_conhecida

    def joice_apresentar():
        if store.joice_conhecida:
            return False
        store.joice_conhecida = True
        store.joice_entrada_semana = store.im_semana_atual or 1
        add_contact("joice")
        return True

    def joice_preparar_legado(semana):
        if not store.joice_conhecida and store.joice_entrada_semana is None:
            # A nova pessoa não é uma lembrança implícita de um save antigo.
            store.joice_entrada_semana = semana + 1

    def joice_local(semana):
        if semana not in JOICE_ROTINA:
            return None
        entrada = store.joice_entrada_semana
        if entrada is None or semana < entrada:
            return None
        visita = getattr(store, "joice_visita_local", "")
        if visita and semana == store.im_semana_atual:
            return visita
        if semana in store.joice_encontros:
            return store.joice_encontros[semana]["local"]
        if not store.joice_conhecida:
            return "joice_campus"
        pid = JOICE_ROTINA[semana]["poi"]
        if pid == "joice_casa" and not store.joice_convite_casa:
            return "joice_campus"
        return pid

    def joice_presente(semana=None, poi=None):
        semana = store.im_semana_atual if semana is None else semana
        poi = store.im_local if poi is None else poi
        return (getattr(store, "im_bloco_atual", "principal") == "principal"
                and poi == joice_local(semana) and poi is not None)

    def joice_poi_estado(poi, semana, rota=None):
        if not poi["id"].startswith("joice_"):
            return poi
        saida = dict(poi)
        if poi["id"] != joice_local(semana) or getattr(store, "im_bloco_atual", "principal") != "principal":
            saida["estado"] = "fechado"
            saida["motivo"] = (_("Visita somente com convite e na ocasião combinada") if poi["id"] == "joice_casa"
                               else _("Joice está em outro lugar nesta ocasião"))
        elif poi["id"] == "joice_casa":
            hora = getattr(store, "game_hour", 15)
            luz = ("chuva_noite" if hora >= 18 or hora < 6 else "chuva") if semana == 5 else ("noite" if hora >= 18 or hora < 6 else "dia" if hora < 12 else "tarde")
            saida["bg"] = "joice_casa_" + luz
        return saida

    def joice_roupa(semana=None, poi=None):
        semana = store.im_semana_atual if semana is None else semana
        poi = store.im_local if poi is None else poi
        # O look vale para o encontro inteiro: depende só de semana e local, que não mudam dentro da cena.
        novo = JOICE_ROUPA_ENCONTRO.get((semana, poi))
        if novo in JOICE_LOOKS_ATIVOS:
            return novo
        if poi == "joice_campus" and JOICE_ROTINA.get(semana, {}).get("poi") != "joice_campus":
            return "celebracao" if semana == 8 else "campus"
        return JOICE_ROTINA.get(semana, {}).get("roupa", "campus")

    def joice_sprite(estado="neutral"):
        look = joice_roupa()
        # Sentada no café, no tapete ou no sofá: a pose é a do lugar (cenarios_g1.rpy).
        if store.joice_lugar:
            for candidato in (estado, "positive" if estado in ("caring", "laugh") else "neutral", "neutral"):
                if renpy.has_image("joice %s_%s" % (store.joice_lugar, candidato), exact=True):
                    return "joice %s_%s" % (store.joice_lugar, candidato)
        if look == "campus" and campus_na_mesa() and renpy.has_image("joice mesa_" + estado, exact=True):
            return "joice mesa_" + estado
        return "joice " + look + "_" + JOICE_ESTADO_NO_LOOK.get(look, {}).get(estado, estado)

    def joice_encontro_disponivel(semana=None):
        semana = store.im_semana_atual if semana is None else semana
        return joice_presente(semana) and semana not in store.joice_encontros

    def joice_encontro_concluir(semana, escolha):
        if not joice_encontro_disponivel(semana):
            return False
        store.joice_encontros[semana] = {"rota": current_route(), "escolha": escolha, "local": store.im_local}
        return True

    def joice_fato_disponivel():
        fatos = [f for f in CHAT_FATOS.get(current_route(), []) if f["id"] in store.registros]
        return fatos[-1] if fatos else None

    def joice_compartilhar(fid):
        fatos = [f for f in CHAT_FATOS.get(current_route(), [])
                 if f["id"] == fid and fid in store.registros]
        if not store.joice_conhecida or not fatos:
            return False
        ids = store.joice_fatos.setdefault(current_route(), [])
        if fid in ids:
            return False
        ids.append(fid)
        joice_pontos_acertar()
        return True

    def joice_fatos_compartilhados(rota=None):
        rota = rota or current_route()
        ids = store.joice_fatos.get(rota, [])
        return [dict(f) for f in CHAT_FATOS.get(rota, []) if f["id"] in ids]

    def joice_emprestar_caneta():
        if (not store.joice_conhecida or not joice_presente() or not store.item_caneta
                or store.caneta_emprestada_para or "joice" in store.caneta_gestos):
            return False
        store.item_caneta = False
        store.caneta_emprestada_para = "joice"
        joice_pontos_acertar()
        return True

    def joice_devolver_caneta():
        return joice_presente() and devolver_caneta("joice")

    def joice_chat_resumo():
        if not store.joice_conhecida:
            return _("Um encontro possível no campus")
        fatos = joice_fatos_compartilhados()
        return (_("Conversa compartilhada · {tema}").format(tema=__(fatos[-1]["titulo"]))
                if fatos else _("Amizade, criação e vida no campus"))

    def joice_chat_resposta(mensagem):
        if not store.joice_conhecida:
            return _("Podemos nos apresentar no campus quando você tiver tempo.")
        texto = mensagem.casefold()
        if any(p in texto for p in ("caneta", "emprest")):
            if store.caneta_emprestada_para == "joice":
                return _("Sua caneta está comigo, guardada no estojo. Levo no nosso próximo encontro. Obrigada por emprestar.")
            if "joice" in store.caneta_gestos:
                return _("A caneta já voltou para sua mochila. Salvou meu rascunho naquele dia; eu lembrei de separar uma minha depois.")
            return _("Hoje estou com meu estojo. Só falta a companhia para olhar esses rascunhos comigo. Tem um que ainda está me dando trabalho.")
        # "Onde vejo na tela?" pergunta sobre a cópia, antes de procurar a pessoa.
        if any(p in texto for p in ("interface", "tela", "design", "visual")):
            previa = joice_previa_memoria()
            if previa:
                return _("Na revisão {revisao} que você me mostrou, comentei: {comentario} Você chegou a mudar alguma coisa depois?").format(
                    revisao=previa["revisao"], comentario=previa["comentario"])
            return _("Quero ver como está ficando. Quando a gente se encontrar, você pode me mostrar a tela e contar o que quer destacar.")
        if any(p in texto for p in ("casa", "visita", "onde", "encontr")):
            local = joice_local(store.im_semana_atual)
            if local == "joice_casa" and store.joice_convite_casa:
                return _("Nesta semana, combinamos lá em casa. Vou separar os desenhos. Se ficar corrido para você, a gente marca outro dia.")
            return _("Dá uma olhada no mapa quando tiver um intervalo. Assim você me encontra no lugar combinado; tenho andado de um lado para o outro com essa pasta.")
        if any(p in texto for p in ("projeto", "teste", "trabalho", "requis", "estág", "estag")):
            fatos = joice_fatos_compartilhados()
            if fatos:
                return _("Você me contou sobre ‘{tema}’. Como ficou isso para você? Se quiser, me conta o que a equipe achou também.").format(tema=__(fatos[-1]["titulo"]))
            return _("Você ainda não me contou o que aconteceu nesse projeto. Me conta por alto; fiquei curiosa.")
        if any(p in texto for p in ("cans", "trist", "medo", "preocup", "difícil", "dificil")):
            return _("Estou aqui. Quer me contar o que pegou, ou prefere falar de outra coisa um pouco?")
        escolhas = list(store.joice_encontros.values())
        if escolhas and escolhas[-1]["escolha"] in ("abraco", "companhia"):
            return _("Lembrei de quando a gente ficou ali, só fazendo companhia. Foi bom ter você por perto. Como você está hoje?")
        if escolhas and escolhas[-1]["escolha"] == "ouvir":
            return _("Lembrei da nossa conversa. Obrigada por ouvir meu projeto também. Hoje estou mexendo nas combinações de tecido; quer ver os rascunhos quando a gente se encontrar?")
        return _("Oi! Estou entre um rascunho e uma pausa. Me conta como você está; pode ser sobre o estágio ou só uma coisa boa do seu dia.")
