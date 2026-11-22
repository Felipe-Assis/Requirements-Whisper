default interior_exploracao_notas = {}
default interior_exploracao_retornos = set()
default interior_joice_agua_autorizada = False
default interior_exploracao_selecoes = {}
# Objetos de cena (CENA_OLHAR): "cena:objeto" já olhado e "cena:gesto" já feito.
default cena_olhar_vistos = set()
default cena_olhar_gestos = set()

init python:
    def interior_pode_acessar(sala):
        dados = INTERIOR_SALAS.get(sala)
        if not dados or dados["rota"] not in (None, current_route()):
            return False
        if sala == "quarto":
            return bool(renpy.get_screen("quarto_ambiente"))
        semana = store.im_semana_atual
        if not semana or store.im_local != sala or im_dados(semana) is None:
            return False
        if sala == "joice_casa" and not (store.joice_convite_casa and joice_conhece() and joice_presente(semana, sala)):
            return False
        if getattr(store, "im_bloco_atual", "principal") in ("terca", "quinta") and sala != "campus_sala":
            return False
        return any(p["id"] == sala and p["estado"] == "aberto" for p in im_pois(semana))

    def interior_sala_atual():
        if renpy.get_screen("quarto_ambiente"):
            return "quarto"
        sala = store.im_local
        return sala if interior_pode_acessar(sala) else None

    def _interior_nota_chave(sala, rota=None):
        return ("pessoal" if sala == "quarto" else (rota or current_route())) + ":" + sala

    def interior_nota(sala, rota=None):
        return store.interior_exploracao_notas.get(_interior_nota_chave(sala, rota))

    def interior_fonte_disponivel(sala):
        dados = INTERIOR_SALAS.get(sala)
        if not dados or dados["rota"] not in (None, current_route()):
            return False
        if not dados["fonte"] or dados["fonte"] in store.interior_inspecoes:
            return True
        # Seguir sem guardar a nota não apaga a observação realmente feita.
        # O agregado existente também comprova a ocasião em saves antigos.
        evento = dados.get("evento_fonte")
        if not evento:
            return False
        semana, poi, acao = evento
        registro = getattr(store, "im_feitas", {}).get(current_route(), {}).get(semana, {})
        return any(p == poi and a == acao for p, a, alvo in registro.get("acoes", []))

    def interior_objeto_visivel(sala, objeto):
        if not interior_pode_acessar(sala) or objeto not in INTERIOR_SALAS[sala]["objetos"]:
            return False
        if objeto == "fonte":
            return interior_fonte_disponivel(sala)
        if objeto == "bloco":
            return store.item_bloco_de_notas
        if objeto == "garrafa":
            return store.item_garrafinha
        if objeto == "caneta":
            return bool(store.item_caneta or store.caneta_emprestada_para)
        return True

    def interior_objeto_nome(sala, objeto):
        if objeto == "fonte":
            return __(INTERIOR_EVIDENCIAS[INTERIOR_SALAS[sala]["fonte"]]["nome"])
        return {"bloco": __("Seu bloco de notas"), "garrafa": __("Sua garrafinha"),
                "caneta": __("Sua caneta"), "mural": __("Mural da faculdade"),
                "joice_caderno": __("Caderno de esboços de Joice"), "referencias_cores": __("Referências de cores")}.get(objeto, "")

    def interior_selecionar_objeto(sala, objeto):
        if not interior_objeto_visivel(sala, objeto):
            return False
        store.interior_exploracao_selecoes[sala] = objeto
        return True

    def interior_objeto_texto(sala, objeto):
        if not interior_objeto_visivel(sala, objeto):
            return __("Este objeto não está disponível nesta sala.")
        if objeto == "fonte":
            return __(INTERIOR_EVIDENCIAS[INTERIOR_SALAS[sala]["fonte"]]["corpo"])
        if objeto == "garrafa":
            if sala == "joice_casa":
                return objeto_estado("garrafinha") + __("\n\nSua garrafa fica longe dos desenhos. Peça água a Joice antes de reabastecer; ela precisa estar em casa para receber a visita.")
            return objeto_estado("garrafinha") + __("\n\nA garrafa continua na mochila depois de beber. Não há ganho de energia ou amizade por repetir este gesto.")
        if objeto == "joice_caderno":
            return __("Duas versões da mesma peça, com linhas e detalhes diferentes. O caderno é de Joice: você pode olhar os estudos juntos, sem levar o material para a mochila.")
        if objeto == "referencias_cores":
            return __("Ocre, terracota e verde nos estudos do caderno. A referência ajuda a comparar combinações; escolher cores no papel não revela como o tecido vai se comportar numa peça de verdade.")
        if objeto == "caneta":
            return objeto_estado("caneta") + __("\n\nO empréstimo só acontece se seu mentor estiver nesta sala. A caneta sai da mochila e volta quando for devolvida.")
        if objeto == "mural":
            docs = agenda_documentos(current_route())
            semana = agenda_semana_visivel()
            doc = next((d for d in docs if d["id"].endswith("_" + str(semana))), None)
            return (__("FACULDADE · SUA SEMANA\n\n") + (doc["corpo"] if doc else __("Nenhuma reserva foi registrada. O calendário está no notebook.\n\nConsultar o mural não reserva uma noite nem marca presença.")))
        if sala == "quarto":
            itens = [(__("Notebook"), store.item_notebook), (__("Celular"), store.item_celular),
                     (__("Bloco de notas"), store.item_bloco_de_notas), (__("Caneta"), store.item_caneta),
                     (__("Garrafinha"), store.item_garrafinha)]
            return __("CONFERÊNCIA DO KIT\n\n") + "\n".join(
                nome + ": " + (__("na mochila") if tem else __("ainda não está na mochila")) for nome, tem in itens)
        if not interior_fonte_disponivel(sala):
            return __("Seu bloco está pronto para uma pergunta. Primeiro, faça a observação ou o estudo deste material; você ainda não registrou essa experiência.")
        nota = interior_nota(sala)
        return nota["texto"] if nota else __(INTERIOR_SALAS[sala]["nota_corpo"])

    def interior_pode_anotar(sala):
        return bool(interior_pode_acessar(sala) and interior_fonte_disponivel(sala)
                    and "anotar" in INTERIOR_SALAS[sala]["acoes"]
                    and store.item_bloco_de_notas and store.item_notebook and store.item_caneta
                    and not interior_nota(sala))

    def interior_nota_guardar(sala):
        if not interior_pode_anotar(sala):
            return False
        dados = INTERIOR_SALAS[sala]
        texto = __(dados["nota_corpo"])
        if sala == "quarto":
            texto += "\n\n" + interior_objeto_texto(sala, "bloco")
        store.interior_exploracao_notas[_interior_nota_chave(sala)] = {
            "sala": sala, "rota": (None if sala == "quarto" else current_route()),
            "semana": (0 if sala == "quarto" else store.im_semana_atual), "texto": texto,
            "respostas": {},
        }
        return True

    def _interior_mentor():
        return AGENDA_MENTORES[current_route()]

    def interior_acao_disponivel(sala, acao):
        if not interior_pode_acessar(sala) or acao not in INTERIOR_SALAS[sala]["acoes"]:
            return False
        if acao == "anotar":
            return interior_pode_anotar(sala)
        if acao == "beber":
            return store.item_garrafinha and store.garrafinha_cheia
        if acao == "reabastecer":
            return pode_reabastecer_garrafinha()
        if acao == "pedir_agua":
            return sala == "joice_casa" and store.item_garrafinha and not store.interior_joice_agua_autorizada
        if acao == "emprestar":
            return pode_emprestar_caneta(_interior_mentor())
        if acao == "devolver":
            return (store.caneta_emprestada_para == _interior_mentor() and
                    _interior_mentor() in im_quem_esta(store.im_local, store.im_semana_atual))
        return interior_fonte_disponivel(sala)

    def interior_acao(sala, acao):
        if not interior_acao_disponivel(sala, acao):
            return False
        if acao == "anotar":
            return interior_nota_guardar(sala)
        if acao == "beber":
            return beber_agua()
        if acao == "reabastecer":
            return reabastecer_garrafinha()
        if acao == "emprestar":
            return emprestar_caneta(_interior_mentor())
        if acao == "devolver":
            return devolver_caneta(_interior_mentor())
        return False

    def interior_joice_permitir_agua():
        if not interior_acao_disponivel("joice_casa", "pedir_agua"):
            return False
        store.interior_joice_agua_autorizada = True
        return True

    def interior_joice_agua_disponivel():
        return bool(store.interior_joice_agua_autorizada and interior_pode_acessar("joice_casa"))

    def interior_joice_caderno_registrar():
        if not interior_pode_acessar("joice_casa"):
            return False
        antes = len(store.joice_caderno_visto)
        store.joice_caderno_visto.add(store.im_semana_atual)
        return len(store.joice_caderno_visto) != antes

    def _interior_destinatario(sala):
        if sala == "ambulatorio":
            return "doutora_1"
        if sala == "central":
            return "co_supervisora"
        if sala == "campus_sala":
            return campus_colega()
        return _interior_mentor()

    def interior_retornos_disponiveis(cid, campus=False):
        if campus:
            presente = (store.im_local == "campus_sala" and store.im_semana_atual
                        and cid == campus_colega())
        else:
            presente = bool(store.im_semana_atual and cid in im_quem_esta(store.im_local, store.im_semana_atual))
        if not presente:
            return []
        saida = []
        for sala, dados in INTERIOR_SALAS.items():
            nota = interior_nota(sala)
            chave = (_interior_nota_chave(sala), cid)
            if (nota and dados["rota"] in (None, current_route()) and _interior_destinatario(sala) == cid
                    and chave not in store.interior_exploracao_retornos):
                saida.append({"sala": sala, "cid": cid, "titulo": __(dados["nota_titulo"]), "fala": __(dados["resposta"])})
        return saida

    def interior_retomo_registrar(sala, cid, campus=False):
        retorno = next((r for r in interior_retornos_disponiveis(cid, campus) if r["sala"] == sala), None)
        if not retorno:
            return False
        store.interior_exploracao_retornos.add((_interior_nota_chave(sala), cid))
        interior_nota(sala)["respostas"][cid] = retorno["fala"]
        return True

    def interior_exploracao_documentos(rota):
        documentos = []
        for sala, dados in INTERIOR_SALAS.items():
            nota = interior_nota(sala, rota)
            if not nota or nota["rota"] not in (None, rota):
                continue
            texto = nota["texto"]
            respostas = [(cid, fala) for cid, fala in nota["respostas"].items()
                         if sala != "quarto" or cid == AGENDA_MENTORES[rota]]
            for cid, fala in respostas:
                texto += __("\n\nConversa posterior\n{nome}: {fala}").format(nome=im_nome(cid), fala=fala)
            documentos.append({"id": "interior_nota_" + sala, "titulo": dados["nota_titulo"],
                "origem": dados["nome"], "estado": (_("Retomada em conversa") if respostas else _("Pergunta guardada")), "corpo": texto})
        return documentos


# Objetos de uma cena da campanha (sem mapa). Só o gesto altera a sala; olhar
# não concede item, amizade, registro nem minutos.
init python:
    def cena_olhar_escala(cena):
        # Padrão: arte 1536x1024 coberta em 1920x1080 (escala 1,25, 80 px cortados em cima).
        dados = CENA_OLHAR.get(cena, {})
        return dados.get("escala", 1.25), dados.get("corte", (0, 80))

    def cena_olhar_tela(x, y, cena=None):
        escala, (cx, cy) = cena_olhar_escala(cena)
        return (int(round((x - cx) * escala)), int(round((y - cy) * escala)))

    def cena_olhar_objetos(cena):
        dados = CENA_OLHAR.get(cena)
        return list(dados["ordem"]) if dados else []

    def _cena_olhar_obj(cena, obj):
        return CENA_OLHAR[cena]["objetos"][obj]

    def cena_olhar_feito(cena, gesto):
        return (cena + ":" + gesto) in store.cena_olhar_gestos

    def cena_olhar_depois(cena, obj):
        gesto = _cena_olhar_obj(cena, obj).get("apos")
        return bool(gesto and cena_olhar_feito(cena, gesto))

    def _cena_olhar_campo(cena, obj, campo):
        dado = _cena_olhar_obj(cena, obj)
        if cena_olhar_depois(cena, obj) and (campo + "_feito") in dado:
            return dado[campo + "_feito"]
        return dado.get(campo)

    def cena_olhar_area(cena, obj):
        """Retângulo tocável na sala (coordenadas de tela) ou None se só aparece na lista."""
        area = _cena_olhar_campo(cena, obj, "area")
        if not area:
            return None
        x, y, w, h = area
        tx, ty = cena_olhar_tela(x, y, cena)
        escala = cena_olhar_escala(cena)[0]
        return (tx, ty, int(round(w * escala)), int(round(h * escala)))

    def cena_olhar_nome(cena, obj):
        return __(_cena_olhar_campo(cena, obj, "nome"))

    def cena_olhar_texto(cena, obj):
        return __(_cena_olhar_campo(cena, obj, "texto"))

    def cena_olhar_visto(cena, obj):
        return (cena + ":" + obj) in store.cena_olhar_vistos

    def cena_olhar_examinar(cena, obj):
        if obj not in cena_olhar_objetos(cena):
            return False
        store.cena_olhar_vistos.add(cena + ":" + obj)
        return True

    def cena_olhar_gesto(cena, obj):
        """Gesto ainda disponível neste objeto (dict com id e botão) ou None."""
        gesto = _cena_olhar_obj(cena, obj).get("gesto")
        if not gesto or cena_olhar_feito(cena, gesto["id"]):
            return None
        return gesto

    def cena_olhar_fazer(cena, gesto):
        if cena not in CENA_OLHAR or cena_olhar_feito(cena, gesto):
            return False
        if not any((d.get("gesto") or {}).get("id") == gesto for d in CENA_OLHAR[cena]["objetos"].values()):
            return False
        store.cena_olhar_gestos.add(cena + ":" + gesto)
        return True
