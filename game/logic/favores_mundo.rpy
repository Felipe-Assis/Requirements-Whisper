# Favores no mundo: quando uma etapa aparece no mapa, o que ela custa, o que as
# salas mostram e o que a mochila e o notebook guardam. As regras de posse e de
# conclusão estão em logic/favores.rpy; o roteiro de cada etapa, em story/favores/.
#
# Nada aqui concede ou conclui por consulta. O mapa só oferece uma etapa quando
# o calendário, a ordem e a presença de quem convida permitem; o jogador escolhe
# se vai, e a ordem entre favores diferentes nunca é imposta.
init 6 python:
    import types as _fv_types

    # ---------------- etapas ----------------

    def favor_etapas_ids(favor_id):
        ids = [e["id"] for e in FAVORES_HISTORIAS[favor_id]["etapas"]]
        return ids + [e for (f, e) in FAVORES_ETAPAS_EXTRA if f == favor_id]

    def favor_alvo(alvo):
        """'favor:etapa[:variante]' -> dados da etapa, ou None. O jardim é independente do retrato."""
        partes = str(alvo).split(":")
        if len(partes) < 2:
            return None
        favor_id, etapa = partes[0], partes[1]
        variante = partes[2] if len(partes) > 2 else ""
        if favor_id == "jardim_joice":
            if etapa not in FAVORES_JARDIM:
                return None
            return {"favor": "foto_joice", "etapa": "jardim_" + etapa, "arg": etapa,
                    "label": "favor_jardim_joice", "variante": "", "jardim": True}
        if favor_id not in FAVORES_HISTORIAS or etapa not in favor_etapas_ids(favor_id):
            return None
        if variante and not (favor_id == "foto_joice" and etapa == "preparar" and variante in FAVORES_FOTO_VARIANTES):
            return None
        return {"favor": favor_id, "etapa": etapa, "arg": etapa, "label": FAVORES_HISTORIAS[favor_id]["label"],
                "variante": variante, "jardim": False}

    def favor_etapa_info(a):
        if a["jardim"]:
            dados = FAVORES_JARDIM[a["arg"]]
            return {"titulo": dados["titulo"], "minutos": dados["minutos"], "energia": dados["energia"],
                    "poi": "joice_casa", "semana_min": 1, "semana_max": FAVORES_SEMANA_FINAL, "lugar": "casa_joice"}
        favor_id, etapa = a["favor"], a["etapa"]
        dados = FAVORES_ETAPAS_EXTRA.get((favor_id, etapa))
        if dados is None:
            dados = next(e for e in FAVORES_HISTORIAS[favor_id]["etapas"] if e["id"] == etapa)
        info = {"titulo": dados["titulo"], "minutos": dados["minutos"], "energia": dados["energia"],
                "poi": FAVORES_ETAPA_POI[favor_id][etapa], "semana_min": dados["semana_min"],
                "semana_max": dados["semana_max"], "lugar": dados["lugar"]}
        if a["variante"]:
            variante = FAVORES_FOTO_VARIANTES[a["variante"]]
            info["minutos"], info["poi"] = variante["minutos"], variante["poi"]
            info["lugar"] = FAVORES_SALAS[variante["poi"]]["lugar"]
        return info


    def _favor_anterior(favor_id, etapa):
        if (favor_id, etapa) == ("concurso_joice", "relato"):
            return "confirmar"
        ids = [e["id"] for e in FAVORES_HISTORIAS[favor_id]["etapas"] if e["id"] != "continuidade"]
        if etapa not in ids or ids.index(etapa) == 0:
            return None
        return ids[ids.index(etapa) - 1]

    def _favor_jardim_bloqueio(a, semana, registro):
        if not (store.joice_convite_casa and joice_conhece() and joice_presente(semana, "joice_casa")):
            return "presenca"
        feitas = registro["etapas"]
        ultima = max([q["semana"] for e, q in feitas.items() if e.startswith("jardim_")] or [0])
        if a["arg"] == "conhecer":
            return None
        if "jardim_conhecer" not in feitas or not registro["escolhas"].get("jardim_encontro"):
            return "ordem"
        if semana <= ultima:
            return "espera"
        if a["arg"] == "tigela" and "jardim_retorno" in feitas:
            return "ordem"
        return None

    def favor_etapa_bloqueio(a, semana=None):
        """None se a etapa pode ser oferecida agora; senão o motivo. "bloco": só falta não ser noite."""
        motivo = _favor_etapa_regra(a, semana)
        if motivo is None and getattr(store, "im_bloco_atual", "principal") not in FAVORES_BLOCOS:
            return "bloco"
        return motivo

    def _favor_etapa_regra(a, semana):
        """As regras do tempo livre principal. Não olha minutos nem energia disponíveis."""
        semana = store.im_semana_atual if semana is None else semana
        favor_id, etapa = a["favor"], a["etapa"]
        info = favor_etapa_info(a)
        if not info["semana_min"] <= semana <= info["semana_max"]:
            return "janela"
        registro = _favor_ref(favor_id)
        if etapa in registro["etapas"]:
            return "feita"
        if favor_id == "cineclube" and etapa.startswith("filme_"):
            if "continuidade" not in registro["etapas"]:
                return "visita"
            if registro["escolhas"].get(etapa[6:] + "_assistido"):
                return "assistido"
            return None
        if a["jardim"]:
            return _favor_jardim_bloqueio(a, semana, registro)
        if registro["escolhas"].get("convite") == "recusado":
            return "recusado"
        if favor_id in FAVORES_COM_JOICE and not joice_conhece():
            return "joice"
        if (favor_id, etapa) == ("foto_joice", "preparar") and len(store.joice_encontros) < 2:
            return "encontros"
        if etapa == "continuidade":
            if not registro["concluido"]:
                return "conclusao"
            if favor_id in FAVORES_CONTINUIDADE_CONVERSA:
                # Conversa de acompanhamento (onde o presente ganha lugar): sem reserva, só depois do retorno.
                retorno = registro["etapas"].get("retorno")
                if retorno is None or not (retorno["semana"] < semana or semana == info["semana_max"]):
                    return "retorno"
                return None
            if registro["escolhas"].get("acesso") is not True or registro["acesso_semana"] is None:
                return "acesso"
            if not (registro["acesso_semana"] < semana or semana == info["semana_max"]):
                return "janela_acesso"
            return None
        anterior = _favor_anterior(favor_id, etapa)
        if anterior:
            alternativas = ("evento", "relato") if (favor_id, etapa) == ("concurso_joice", "retorno") else (anterior,)
            feitas = [registro["etapas"][e] for e in alternativas if e in registro["etapas"]]
            if not feitas:
                return "ordem"
            # O robô pode fazer as duas visitas no mesmo dia, mas só na última semana.
            ultima = favor_id == "robo" and semana == info["semana_max"]
            if (favor_id, etapa) not in FAVORES_SEM_ESPERA and not ultima and not any(q["semana"] < semana for q in feitas):
                return "espera"
        if (favor_id, etapa) == ("concurso_joice", "confirmar") and 6 not in store.joice_encontros:
            return "joice_semana_6"
        if (favor_id, etapa) == ("concurso_joice", "relato") and "evento" in registro["etapas"]:
            return "evento_feito"
        return None

    def _favor_montar_alvos():
        alvos = []
        for favor_id in FAVORES_ORDEM:
            for etapa in favor_etapas_ids(favor_id):
                if (favor_id, etapa) == ("foto_joice", "preparar"):
                    for variante, dados in FAVORES_FOTO_VARIANTES.items():
                        alvos.append(("%s:%s:%s" % (favor_id, etapa, variante) if variante else "%s:%s" % (favor_id, etapa), dados["poi"]))
                else:
                    alvos.append(("%s:%s" % (favor_id, etapa), FAVORES_ETAPA_POI[favor_id][etapa]))
        for etapa in FAVORES_JARDIM:
            alvos.append(("jardim_joice:" + etapa, "joice_casa"))
        return alvos

    FAVORES_ALVOS = _favor_montar_alvos()

    def favor_pares(poi_id, semana, rota=None):
        """Etapas que podem aparecer neste local, no formato de im_opcoes."""
        if store.im_semana_atual != semana or getattr(store, "im_bloco_atual", "principal") not in FAVORES_BLOCOS:
            return []
        return [("favor", alvo) for alvo, poi in FAVORES_ALVOS if poi == poi_id
                and favor_etapa_bloqueio(favor_alvo(alvo), semana) is None]

    def favor_base(alvo):
        """Custo da etapa. Uma etapa iniciada é cobrada uma vez, mesmo que seja retomada."""
        a = favor_alvo(alvo)
        info = favor_etapa_info(a)
        paga = a["etapa"] in _favor_ref(a["favor"])["cobradas"]
        titulo = FAVORES[a["favor"]]["titulo"]
        return {"min": 0 if paga else info["minutos"], "energia": 0 if paga else info["energia"],
                "nome": info["titulo"], "recompensa": __("Favor · {titulo}").format(titulo=__(titulo))}

    def favor_rotulo(alvo):
        a = favor_alvo(alvo)
        if a is None:
            return __("Favor opcional")
        info = favor_etapa_info(a)
        if not a["jardim"] and not favor_aceito(a["favor"]) and a["etapa"] in ("preparar", "confirmar"):
            # Um convite ainda não é um combinado: só a conversa o transforma em favor.
            return __("Convite · {titulo}").format(titulo=__(FAVORES[a["favor"]]["titulo"]))
        rotulo = __(info["titulo"])
        if a["variante"]:
            rotulo += __(FAVORES_FOTO_VARIANTES[a["variante"]]["sufixo"])
        return rotulo

    # ---------------- salas ----------------

    def _favor_etapa_aberta(favor_id, etapas, semana):
        return any(favor_etapa_bloqueio(favor_alvo("%s:%s" % (favor_id, e)), semana) is None for e in etapas)

    def _favor_noturno(bg):
        """À noite, o fundo escurecido. Nomes com _manha/_tarde já trocam de período em im_poi_bg."""
        if (time_period() == "noite" and not bg.endswith(("_manha", "_tarde", "_noite"))
                and renpy.has_image("bg " + bg + "_noite")):
            return bg + "_noite"
        return bg

    def favor_sala_bg(poi_id, semana):
        seco = _copa_mesa_bg_seco(poi_id)
        if poi_id == "favor_ladeira_largo":
            return poi_id + ladeira_luz()
        return seco or _favor_noturno(_favor_sala_bg_dia(poi_id, semana))

    def _copa_mesa_bg_seco(poi_id):
        """Fundo seco da mesa da Copa. Só segue o relógio: a chuva e a exposição do Varal não o trocam
        (a exposição entra como camada, em localidade_camadas_visita)."""
        if poi_id != "copa_mesa":
            return None
        return "copa_aterro_" + ("noite" if time_period() == "noite" else "poente" if sol_baixo() else "dia")

    def _favor_sala_bg_dia(poi_id, semana):
        if poi_id in ("favor_aterro", "copa_mesa") and time_period() != "noite" and favor_estado("varal_chuva")["concluido"]:
            return "favor_aterro_abrigo_exposicao"
        if poi_id == "favor_quarto":
            return "quarto_manha"
        if poi_id == "favor_praca":
            if semana in (7, 8):
                return "favor_praca_feira_ocupada" if store.im_bloco_atual in FAVORES_BLOCOS else "favor_praca_feira"
            return "favor_praca_tarde"
        if poi_id == "favor_pontes_sala":
            return ("favor_pontes_sala_janela" if _favor_etapa_aberta("voluntariado", ("preparar", "retorno"), semana)
                    else "favor_pontes_sala_plantao")
        if poi_id == "favor_cine_sala":
            return ("favor_cine_sala_acesa" if _favor_etapa_aberta("cineclube", ("evento",), semana)
                    else "favor_cine_sala_escura")
        return FAVORES_BG[poi_id]

    def _favor_sala_reservada_aberta(poi_id, semana):
        return bool(favor_pares(poi_id, semana))

    def favor_poi_estado(poi, semana, rota=None):
        """Estado de uma sala dos favores: None esconde a sala reservada até a visita ser possível."""
        sala = FAVORES_SALAS.get(poi["id"])
        if sala is None:
            return poi
        saida = dict(poi)
        estando_aqui = poi["id"] == getattr(store, "im_local", "")
        if semana < FAVORES_SEMANA_INICIAL and not estando_aqui:
            return None
        if sala.get("quando") == "quarto" and not estando_aqui and not favor_quarto_itens():
            return None
        if getattr(store, "im_bloco_atual", "principal") not in FAVORES_BLOCOS:
            saida["estado"] = "fechado"
            saida["motivo"] = __("Fechado à noite")
        elif sala.get("reservada") and not estando_aqui and not _favor_sala_reservada_aberta(poi["id"], semana):
            return None
        saida["bg"] = favor_sala_bg(poi["id"], semana)
        if poi["id"] == "favor_ladeira_largo":
            saida["sub"] = ladeira_sub(sala)
        return saida

    def favor_portas(poi_id, semana):
        """Passagens desta sala para salas do mesmo prédio que estão abertas agora (0 min).
        (destino, retângulo, rótulo); o retângulo de um atalho é um dos encaixes de FAVORES_ATALHOS."""
        abertas = {p["id"] for p in im_salas_predio(semana)}
        return [(destino, rect, __(rotulo)) for destino, rect, rotulo in FAVORES_PORTAS.get(poi_id, [])
                if destino in abertas and destino != poi_id]

    def favor_porta_atalho(rect):
        """Atalho de saída (pílula fora da arte) ou hotspot sobre uma porta que existe no fundo."""
        return tuple(rect) in FAVORES_ATALHOS

    # ---------------- objetos das salas ----------------

    def _fe(favor_id, chave, padrao=None):
        return _favor_ref(favor_id)["escolhas"].get(chave, padrao)

    def _fetapa(favor_id, etapa):
        return etapa in _favor_ref(favor_id)["etapas"]

    def _fitem(item_id):
        return _favor_itens().get(item_id, {}).get("estado")

    def _nara_placa(descricao):
        if favor_aceito("portfolio") and _fe("portfolio", "aprovado") is True:
            legenda = _fe("portfolio", "legenda")
            if legenda == "sombra":
                return descricao + "\n\n" + _("“Às seis, a sombra recolhe a roupa”.")
            if legenda == "zine":
                return descricao + "\n\n" + _("“Janela às seis — do zine As casas acordadas”.")
        return descricao

    # (id, arquivo, pasta, (x do centro, y do pé), (largura, altura), nome, visível, texto)
    # Posição: (x do centro, y da base) do desenho sobre o móvel; tamanho do desenho, sem a margem do PNG.
    FAVORES_OBJETOS = {
        "favor_galeria_corredor": [
            ("expositor", "nara_banca", "objetos", (650, 905), (430, 307), _("Expositor das gravuras de Nara"),
             lambda: True,
             lambda: (_("As três obras autorizadas de Nara continuam na ordem que ela decidiu: ave grande, janela com sombra de varal e uma terceira. Olhar a exposição não muda a vitrine.")
                      if not _fetapa("portfolio", "preparar") else
                      _("A vitrine segue a abertura combinada com Nara. Ela decide o que expor; sua parte foi a revisão que ela aceitou."))),
            # A folha pendurada na banca, no lugar exato da que já está desenhada nela.
            ("placa", "nara_folha_tema", "objetos", (573, 725), (142, 104), _("Placa da abertura"),
             lambda: _fetapa("portfolio", "preparar") and _fe("portfolio", "abertura") == "tema",
             lambda: _nara_placa(_("Placa da abertura por tema: as histórias pequenas aparecem primeiro, antes da seção de encomendas."))),
            ("placa", "nara_folha_processo", "objetos", (573, 725), (142, 104), _("Placa da abertura"),
             lambda: _fetapa("portfolio", "preparar") and _fe("portfolio", "abertura") not in (None, "tema"),
             lambda: _nara_placa(_("Placa da abertura pelo processo: duas impressões abrem a conversa sobre como as histórias de Nara são feitas."))),
        ],
        "favor_galeria_balcao": [
            ("luminaria", "sergio_luminaria", "objetos", (650, 940), (236, 290), _("Luminária reservada"),
             lambda: not _fetapa("catalogo", "retorno"),
             lambda: _("Luminária de haste flexível, reservada. Olhar não guarda outra igual nem compra: a loja combina tudo por telefone ou no balcão.")),
            # Depois do retorno, o expositor ocupa o lugar da luminária com o arranjo da abertura confirmada.
            ("expositor", "sergio_expositor_catalogo", "objetos", (620, 950), (320, 220), _("Expositor de cartões"),
             lambda: _fetapa("catalogo", "retorno") and _fe("catalogo", "formato") == "catalogo",
             lambda: _("Na frente, os cartões do que dá para consultar hoje. No outro compartimento, Reservados e Peças que passaram por aqui. Sérgio troca um cartão de lugar quando a peça muda.")),
            ("expositor", "sergio_expositor_vitrine", "objetos", (620, 950), (320, 220), _("Expositor de cartões"),
             lambda: _fetapa("catalogo", "retorno") and _fe("catalogo", "formato") == "vitrine",
             lambda: _("Cada peça tem o cartão grande e uma tira com a história e o estado. ‘Já entregue’ fica escrito, não escondido.")),
            ("caixa", "sergio_caixa", "objetos", (950, 954), (215, 147), _("Caixa de costura"),
             lambda: True,
             lambda: {"visivel": _("Na etiqueta da caixa: ‘Risco visível na tampa; ver foto’. A palavra ‘pequeno’ saiu."),
                      "detalhe_pendente": _("Na etiqueta da caixa: ‘Foto de detalhe pendente’. Sérgio não finge que já tirou.")}.get(
                          _fe("catalogo", "risco") if _fetapa("catalogo", "retorno") else None,
                          _("Caixa de costura com um risco na tampa. Perguntar sobre ela é uma conversa com Sérgio."))),
            ("vaso", "sergio_vaso", "objetos", (1140, 936), (122, 183), _("Vaso reparado"),
             lambda: True,
             lambda: _("Vaso com uma emenda visível. A condição fica escrita, não escondida.")),
        ],
        "favor_academia_recepcao": [
            ("banco", "academia_banco", "objetos", (1450, 1000), (560, 345), _("Banco de apoio"),
             lambda: True,
             lambda: (_("Banco de apoio, agora livre da passagem. O cartão do grupo só ganha marca depois de comparecer ao estúdio.")
                      if _fetapa("academia", "retorno") else
                      _("Banco de apoio, fora da porta. Um pedido recebido continua sendo diferente de uma vaga."))),
        ],
        "favor_mercado_atelie": [
            # A imagem inclui outra cadeira; mostrar na leitura evita duplicar o móvel do fundo.
            ("peca", "peca_cadeira_original", "objetos", None, (190, 240), _("Peça da Joice sobre a cadeira"),
             lambda: favor_aceito("concurso_joice") and not _fetapa("concurso_joice", "confirmar"),
             lambda: _("A peça da Joice como estava: o recorte que puxava ao sentar continua aí. A peça é dela.")),
            ("peca", "peca_cadeira_simplificada", "objetos", None, (190, 240), _("Peça da Joice sobre a cadeira"),
             lambda: favor_aceito("concurso_joice") and _fetapa("concurso_joice", "confirmar"),
             lambda: _("A versão simplificada da Joice, sem o recorte removido. A decisão final foi dela.")),
            ("manequim", "manequim_peca", "objetos", None, (260, 400), _("Manequim com a peça"),
             lambda: _fetapa("concurso_joice", "confirmar"),
             lambda: _("O manequim mostra a peça simplificada para a apresentação combinada. Autorização de retrato não foi necessária.")),
            ("carretel", "carretel_coral", "objetos", (872, 446), (26, 26), _("Carretel coral"),
             lambda: favor_aceito("concurso_joice"),
             lambda: _("Carretel coral com uma ponta de linha solta, deixado na mesa de corte.")),
        ],
        "favor_cine_foyer": [
            ("envelope", "cine_envelope", "objetos", (430, 585), (56, 60), _("Envelope da montadora"),
             lambda: favor_aceito("cineclube") and not _fetapa("cineclube", "evento"),
             lambda: _("Envelope com a descrição das duas cópias: a curta, de doze minutos, e a longa, que não chegou.")),
        ],
        "favor_pontes_sala": [
            ("tigela", "bento_tigela", "objetos", (700, 900), (96, 60), _("Tigela de água"),
             lambda: favor_aceito("animais"),
             lambda: _("Tigela de água ao lado da cadeira de Bento. Pingo conhece o caminho e segue deitado fora da passagem.")),
        ],
        "favor_praca": [
            ("luminaria", "feira_luminaria", "objetos", (1458, 658), (45, 66), _("Luminária de Nair"),
             lambda: favor_aceito("feira") and _fitem("feira_luminaria") not in ("emprestado",),
             lambda: _("Luminária à mostra. Como empréstimo, sai com dono e prazo; olhar não a leva embora.")),
            ("caixa", "feira_caixa_costura", "objetos", (1762, 700), (60, 44), _("Caixa de costura"),
             lambda: favor_aceito("feira") and _fitem("feira_caixa_costura") is None,
             lambda: _("Caixa de costura com a tampa riscada. Só troca por um objeto próprio que Nair aceite.")),
            ("radio", "feira_radio", "objetos", (1672, 690), (70, 57), _("Rádio remendado"),
             lambda: favor_aceito("feira"),
             lambda: _("Rádio remendado, sem garantia. Funciona; a estação é por sua conta.")),
            ("retrato", "feira_porta_retrato", "objetos", (1530, 664), (62, 50), _("Porta-retrato restaurado"),
             lambda: favor_aceito("feira") and _fitem("feira_porta_retrato") is None,
             lambda: _("Porta-retrato restaurado, vazio. Fica em pé sozinho.")),
            ("caderno", "feira_caderno_receitas", "objetos", (1594, 687), (70, 22), _("Caderno de receitas"),
             lambda: favor_aceito("feira"),
             lambda: _("Caderno de receitas de Nair. Não sai da mesa; dá para copiar uma receita, com a lacuna anotada.")),
        ],
        "favor_republica_cozinha": [
            ("salgado", "salgado_saco", "objetos", (230, 641), (159, 159), _("Saco de salgado em cima da mesa"),
             lambda: ladeira_salgado_em_casa(),
             lambda: __("Um saco de papel da birosca do largo, com meia dúzia de salgados. No bilhete de {nome}: ‘Falei que não era pra espalhar. Espalhei.’").format(nome=NOME_NPC_ROOMMATE)),
            ("panela", "jantar_panela_funda", "objetos", (602, 505), (104, 86), _("Panela funda"),
             lambda: favor_aceito("jantar") and _fitem("jantar_panela_funda") != "emprestado",
             lambda: _("Panela funda do colega de República, lavada e no lugar dela.")),
            ("bilhete", "jantar_bilhete_tigela", "objetos", (806, 493), (80, 64), _("Bilhete da cozinha"),
             lambda: _favor_ref("jantar")["concluido"],
             lambda: _("Bilhete preso na cozinha com as contribuições confirmadas do jantar.")),
        ],
    }
    # (x, y, largura, altura) do painel de leitura; padrão à direita. Escolhido para não cobrir os objetos.
    FAVORES_OBJETOS_PAINEL = {"favor_academia_recepcao": (40, 150, 620, 760), "favor_praca": (40, 150, 620, 760), "favor_quarto": (40, 500, 820, 420)}

    def favor_objetos_visiveis(sala):
        if sala == "favor_quarto":
            return favor_quarto_objetos()
        saida = []
        fundo = im_poi_bg(sala, store.im_semana_atual) or ""
        if sala == "favor_praca" and "_feira" not in fundo:
            return saida  # Sem a mesa da feira, os objetos de Nair ficariam no ar.
        for oid, asset, pasta, pos, tam, nome, visivel, texto in FAVORES_OBJETOS.get(sala, []):
            caminho = favor_historia_asset(asset, pasta)
            if caminho and visivel():
                if sala == "favor_praca":
                    # Recortes pintados sobre a mesa da feira, já com a sombra.
                    caminho = "images/planos_g2/feira/%s%s.webp" % (asset, "_noite" if time_period() == "noite" else "")
                    if "_ocupada" not in fundo:
                        pos = (pos[0], pos[1] + 100)  # A praça vazia entra na tela 100 px mais baixa.
                saida.append({"id": oid, "caminho": caminho, "pos": pos, "tam": tam, "nome": __(nome), "texto": texto})
        if sala == "favor_republica_cozinha" and store.cartaz_sopa_pronto:
            # Montado pelo jogador (cartaz_sopa): imagem composta na hora, na porta do armário.
            saida.append({"id": "cartaz_sopa", "caminho": cartaz_sopa_imagem(store.cartaz_sopa_pronto), "pos": (822, 262), "tam": (96, 91), "nome": __("Cartaz da sopa"),
                          "texto": lambda: __("O cartaz que você montou com Joice e Guto, preso na porta do armário. O nome dos dois está nele.")})
        return saida

    def favor_sala_com_objetos(sala):
        return bool(favor_objetos_visiveis(sala))

    def favor_sala_atual():
        sala = getattr(store, "im_local", "")
        return sala if sala in FAVORES_SALAS else None

    # ---------------- despacho no tempo livre ----------------

    def favor_op_preparar(op):
        """Valida de novo a etapa e grava as escolhas de duração e lugar antes do encontro."""
        a = favor_alvo(op["alvo"])
        if a is None or favor_etapa_bloqueio(a, store.im_semana_atual) is not None:
            return None
        if a["etapa"] == "preparar" and a["favor"] == "foto_joice" and not a["jardim"]:
            dados = FAVORES_FOTO_VARIANTES[a["variante"]]
            favor_escolher("foto_joice", "duracao", dados["duracao"])
            favor_escolher("foto_joice", "local", dados["local"])
        return a

    def favor_op_abrir(a, op):
        """Guarda o ambiente de origem e cobra a etapa se o favor já foi aceito."""
        antes = {cid: bool(getattr(store, "disponivel_" + cid, False)) for cid in route_contact_ids()}
        store.favores_ctx = {"favor": a["favor"], "etapa": a["etapa"], "disp": antes}
        if a["jardim"] or favor_aceito(a["favor"]):
            _favor_pagar(a, op)

    def _favor_pagar(a, op):
        if a["etapa"] in _favor_ler(a["favor"])["cobradas"]:
            return
        registro = _favor_ler(a["favor"])
        registro["cobradas"].append(a["etapa"])
        _favor_gravar(a["favor"], registro)
        im_pagar_acao(op)

    def favor_op_fechar(a, op, resultado):
        """Sempre restaura contatos e personagens; cobra a etapa iniciada uma vez e registra o tempo."""
        ctx = store.favores_ctx
        if ctx:
            for cid, ligado in ctx["disp"].items():
                setattr(store, "disponivel_" + cid, ligado)
        store.favores_ctx = None
        favor_cena_limpar()
        if resultado is True:
            favor_retornar(a["favor"], a["etapa"])
        iniciada = a["jardim"] or favor_aceito(a["favor"])
        if iniciada:
            _favor_pagar(a, op)
            im_aplicar_recompensa(op)
        return iniciada

    # ---------------- consulta: mochila, documentos, notebook ----------------

    def favor_asset_composto(nome):
        """Peças reais de uma folha composta (tupla de caminhos) ou None se alguma peça faltar."""
        composto = FAVORES_ASSET_COMPOSTOS.get(nome)
        if composto is None:
            return None
        if _fe("foto_joice", "local") == "cafe" and nome in FAVORES_ASSET_COMPOSTOS_CAFE:
            # A folha guarda o tempo do passeio. Saves anteriores só tinham a janela com chuva.
            if _fe("foto_joice", "cg_cafe") in ("j2_cafe_seco", "j2_cafe_seco_noite"):
                nome += "_seco"
            composto = FAVORES_ASSET_COMPOSTOS_CAFE[nome]
        pasta, pecas = composto
        caminhos = tuple(_favor_caminho(pasta, peca) for peca in pecas)
        return caminhos if all(caminhos) else None

    def _favor_caminho(pasta, nome):
        caminho = "images/favores/%s/%s.png" % (pasta, nome)
        return caminho if renpy.loadable(caminho) else None

    def favor_item_imagem(item_id):
        """Arquivo real do item (ou tupla de peças); None se a arte ainda não existe."""
        if item_id == "copa_cartao":
            return "images/favores/objetos/copa_cartao.svg"
        if item_id == "pagina_peca":
            # A imagem é a peça que o jogador fez; ela só existe depois do ateliê.
            peca = next((p for p in atelie_pecas if p["versao"]["chave"] == _fe("pagina_joice", "peca")), None)
            return atelie_peca_imagem(peca) if peca else None
        pecas = FAVORES_ITEM_ARTE.get(item_id)
        if item_id == "folha_prova" and _fe("prova", "nota_revisada") is not None:
            pecas = [("artefatos", "folha_prova_revisada")]
        elif item_id == "academia_cartao":
            carimbado = bool(_fe("academia", "carimbo"))
            pecas = [("objetos", "academia_cartao_com_carimbos" if carimbado else "academia_cartao_sem_carimbos")]
        if pecas:
            caminhos = [_favor_caminho(pasta, nome) for pasta, nome in pecas]
            if not all(caminhos):
                return None
            return caminhos[0] if len(caminhos) == 1 else tuple(caminhos)
        dados = FAVORES_HISTORIAS_ITENS[item_id]
        return favor_historia_asset(dados["asset"], dados.get("pasta", "objetos")) if dados.get("asset") else None

    def favor_item_estado_texto(item_id):
        registro = _favor_itens()[item_id]
        estado = registro["estado"]
        if estado == "emprestado":
            atraso = store.im_semana_atual and store.im_semana_atual > registro["prazo"]
            texto = __("Emprestado por {dono} · devolver até a semana {n}").format(dono=registro["dono"], n=registro["prazo"])
            return texto + (__(" · prazo vencido, ainda pendente") if atraso else "")
        if estado == "devolvido":
            return __("Devolvido na semana {n}").format(n=registro.get("semana_devolucao", "?"))
        if estado == "entregue":
            return __("Entregue na semana {n}").format(n=registro.get("semana_devolucao", "?"))
        if estado == "trocado":
            return __("Trocado por outro objeto")
        if estado == "documento":
            return __("Guardado em Documentos do notebook")
        destino = registro.get("destino")
        return {"quarto": __("Na mesa do quarto, por escolha sua"), "mochila": __("Na mochila")}.get(destino, __("Seu, recebido na semana {n}").format(n=registro["semana"]))

    def favores_mochila_dados():
        """Objetos que estão com você agora, uma linha por item; histórico fica no notebook."""
        saida = []
        for item_id, registro in _favor_itens().items():
            if (registro["estado"] in ("posse", "emprestado") and item_id in FAVORES_HISTORIAS_ITENS
                    and registro.get("destino") != "quarto"):
                saida.append({"id": item_id, "nome": __(FAVORES_HISTORIAS_ITENS[item_id]["nome"]),
                              "estado": favor_item_estado_texto(item_id),
                              "favor": __(FAVORES[registro["favor"]]["titulo"]),
                              "imagem": favor_item_imagem(item_id),
                              "emprestimo": registro["estado"] == "emprestado"})
        return saida

    def favor_documento_corpo(item_id):
        registro = _favor_itens()[item_id]
        base = gente_item_nome(item_id)
        if item_id == "feira_receita" and gente_visto("receita_guto"):
            return gente_receita_corpo(base)
        if item_id == "copa_casos":
            return copa_documento()
        if item_id == "folha_prova":
            e = _favor_ler("prova")["escolhas"]
            return __("{base}\n\nSua primeira resposta ficou registrada ao lado dos comentários de Helena.\nNota da primeira entrega: {a} de 10. Nota depois da revisão: {b} de 10.\n\nA nota vale só para esta optativa. Não substitui nenhuma avaliação do estágio.").format(
                base=base, a=e.get("nota_original", "?"), b=e.get("nota_revisada", "—"))
        if item_id == "feira_desenho":
            return __("{base}\n\nDesenho feito na mesa da feira. A luminária continua com Nair.").format(base=base)
        if item_id == "feira_receita":
            return __("{base}\n\nCópia da receita, com a lacuna do tempo do forno marcada: conferir antes de cozinhar.").format(base=base)
        if item_id == "jantar_receita":
            return __("{base}\n\nReceita do que foi servido, com as quantidades. Ela não produz ingredientes.").format(base=base)
        if item_id == "sergio_folha_catalogo":
            e = _favor_ler("catalogo")["escolhas"]
            abertura = {"catalogo": __("Abertura: pelo que dá para consultar agora. Caixa primeiro, luminária em Reservados, vaso no arquivo de reparos."),
                        "vitrine": __("Abertura: peças e histórias juntas, com o estado escrito ao lado de cada uma.")}.get(e.get("formato"), "")
            return __("{base}\n\n{abertura}\n\nFolha dobrada com as anotações da revisão. A atualização da loja é feita por Sérgio; esta folha não reserva nenhuma peça.").format(
                base=base, abertura=abertura).replace("\n\n\n\n", "\n\n")
        return base

    def favores_documentos(rota=None):
        documentos = []
        for item_id, registro in _favor_itens().items():
            if registro["estado"] == "documento" and item_id in FAVORES_HISTORIAS_ITENS:
                documentos.append({"id": "favor_doc_" + item_id, "titulo": gente_item_nome(item_id),
                                   "origem": __(FAVORES[registro["favor"]]["titulo"]),
                                   "estado": __("Recebido na semana {n}").format(n=registro["semana"]),
                                   "corpo": favor_documento_corpo(item_id)})
        return documentos

    def favor_semana_aberta():
        """A primeira semana que ainda tem tempo livre para um favor: esta ou, se o dela já acabou, a próxima."""
        semana = max(1, store.im_semana_atual or agenda_semana_visivel())
        return semana + (not store.im_semana_atual and im_bloco_concluido(semana, "principal"))

    def favor_etapa_situacao(favor_id, etapa, encerrado=False):
        """Texto honesto da etapa: feita, por fazer ou fora da janela. "encerrado": sem uma etapa
        anterior, que já passou, esta não abre mais."""
        a = favor_alvo("%s:%s" % (favor_id, etapa))
        info = favor_etapa_info(a)
        registro = _favor_ler(favor_id)
        janela = __("semana {a}").format(a=info["semana_min"]) if info["semana_min"] == info["semana_max"] else __("semanas {a} a {b}").format(a=info["semana_min"], b=info["semana_max"])
        if etapa in registro["etapas"]:
            return __("feita na semana {n}").format(n=registro["etapas"][etapa]["semana"])
        if favor_semana_aberta() > info["semana_max"]:
            return __("já passou · {j}").format(j=janela)
        if encerrado:
            return __("não abre mais · {j}").format(j=janela)
        return __("pendente · {j}").format(j=janela)

    def favor_quem(favor_id):
        """Quem pediu o favor. Quem só entra em algumas etapas fica de fora: a pessoa pode ainda não ter aparecido."""
        gente = ["joice"] if favor_id in FAVORES_COM_JOICE + ("convite_joice",) else []
        gente += [cid for cid, p in FAVORES_PESSOAS.items() if favor_id in p["favores"] and "etapas" not in p]
        return mapa_lista_nomes([im_nome(cid) for cid in gente]) if gente else ""

    def favores_painel_dados():
        """Cartões do notebook: aceitos, andamento, objetos e devoluções. Só leitura."""
        cartoes = []
        for item in favores_lista_dados():
            favor_id = item["id"]
            registro = _favor_ler(favor_id)
            etapas = encontro_etapas_texto() if favor_id == "convite_joice" else []
            visiveis = []
            for etapa in (favor_etapas_ids(favor_id) if favor_id in FAVORES_HISTORIAS else ()):
                if etapa == "relato" and "relato" not in registro["etapas"]:
                    continue
                if etapa == "continuidade" and registro["escolhas"].get("acesso") is not True:
                    continue
                # Com o favor concluído, a visita extra é convite no alto do cartão, não pendência.
                if etapa == "continuidade" and registro["concluido"] and etapa not in registro["etapas"]:
                    continue
                visiveis.append(etapa)
            # Perdeu uma etapa e nenhuma outra pode abrir.
            encerrado = (not registro["concluido"] and favor_proxima(favor_id) is None
                         and any(e not in registro["etapas"] and favor_semana_aberta() > favor_etapa_info(favor_alvo("%s:%s" % (favor_id, e)))["semana_max"] for e in visiveis))
            for etapa in visiveis:
                titulo = next((e["titulo"] for e in FAVORES_HISTORIAS[favor_id]["etapas"] if e["id"] == etapa), None) or FAVORES_ETAPAS_EXTRA[(favor_id, etapa)]["titulo"]
                etapas.append((__(titulo), favor_etapa_situacao(favor_id, etapa, encerrado)))
            objetos = [(gente_item_nome(i), favor_item_estado_texto(i)) for i in registro["itens"]
                       if i in _favor_itens() and i in FAVORES_HISTORIAS_ITENS]
            item.update({"concluido": registro["concluido"], "etapas": etapas, "objetos": objetos, "quem": favor_quem(favor_id),
                         "situacao": __("concluído") if registro["concluido"] else __("já passou") if encerrado else __("em andamento")})
            cartoes.append(item)
        return cartoes

    def favor_jardim_dados():
        """Linha do jardim de Joice, que existe sem aceitar o retrato."""
        registro = _favor_ler("foto_joice")
        passos = [e for e in registro["etapas"] if e.startswith("jardim_")]
        if not passos:
            return None
        nome = registro["escolhas"].get("gato_nome", "")
        return {"passos": len(passos), "nome": nome, "tigela": bool(registro["escolhas"].get("jardim_tigela_entregue"))}

    # ---------------- quarto ----------------

    def favor_quarto_itens():
        """Objetos próprios com arte que podem ficar à vista, na mochila ou já no quarto."""
        return [i for i, r in _favor_itens().items()
                if r["estado"] == "posse" and i in FAVORES_QUARTO_TIPO and favor_item_imagem(i)]

    def favor_quarto_lugar(item_id, n):
        """(posição, tamanho) do objeto no quarto."""
        w, h = FAVORES_QUARTO_TAM.get(item_id, (150, 110))
        slot = FAVORES_QUARTO_FIXO.get(item_id) or FAVORES_QUARTO_SLOTS[FAVORES_QUARTO_TIPO[item_id]][n]
        x, y, escala = slot[:3]
        deitado = (slot[3:] or (1.0,))[0]
        return (x, y), (int(w * escala), int(h * escala * deitado))

    def favor_quarto_desenho():
        """Peças à vista no quarto: (imagem, posição, tamanho). Só quem está em posse e foi deixado lá."""
        saida = []
        for item_id in favor_quarto_itens():
            registro = _favor_itens()[item_id]
            if registro.get("destino") == "quarto" and registro.get("slot") is not None:
                saida.append((favor_item_imagem(item_id),) + favor_quarto_lugar(item_id, registro["slot"]))
        return saida

    def favor_quarto_texto(item_id):
        registro = _favor_itens()[item_id]
        nome = __(FAVORES_HISTORIAS_ITENS[item_id]["nome"])
        if registro.get("destino") == "quarto":
            return __("{nome}\n\nFica à vista no quarto e volta a aparecer sempre que você chega. É o mesmo objeto: guardá-lo na mochila o tira daqui.").format(nome=nome)
        if favor_quarto_cabe(item_id) is None:
            return __("{nome}\n\nEstá na mochila. Não há mais lugar livre à vista; guarde outro objeto para abrir espaço.").format(nome=nome)
        return __("{nome}\n\nEstá na mochila. Você pode deixá-lo à vista no quarto, sem criar outra cópia.").format(nome=nome)

    def favor_item_mover(item_id, destino):
        if favor_item_destino(item_id, destino):
            renpy.notify(__("Deixado à vista no quarto.") if destino == "quarto" else __("Guardado na mochila."))
        elif destino == "quarto":
            renpy.notify(__("O quarto não tem mais lugar livre à vista."))

    def favor_quarto_objetos():
        saida = []
        for item_id in favor_quarto_itens():
            registro = _favor_itens()[item_id]
            no_quarto = registro.get("destino") == "quarto" and registro.get("slot") is not None
            pos, tam = favor_quarto_lugar(item_id, registro["slot"]) if no_quarto else (None, FAVORES_QUARTO_TAM.get(item_id, (150, 110)))
            saida.append({"id": item_id, "caminho": favor_item_imagem(item_id),
                          "pos": pos,
                          "tam": tam,
                          "nome": __(FAVORES_HISTORIAS_ITENS[item_id]["nome"]),
                          "texto": (lambda i=item_id: favor_quarto_texto(i)),
                          "mover": "mochila" if no_quarto else "quarto"})
        return saida

    # ---------------- pessoas nos balões do mapa ----------------

    COPA_TRIO = ("copa_tomas", "copa_danilo", "copa_renato")

    def favor_pessoa_participa(cid, alvo):
        pessoa = FAVORES_PESSOAS[cid]
        return alvo["favor"] in pessoa["favores"] and ("etapas" not in pessoa or alvo["etapa"] in pessoa["etapas"])

    def favor_convivencia_ocupados(semana, sem_mural=False):
        ocupados = set()
        for alvo, poi in FAVORES_ALVOS:
            a = favor_alvo(alvo)
            if a["jardim"] or not favor_aceito(a["favor"]) or favor_etapa_bloqueio(a, semana) is not None:
                continue
            if sem_mural and alvo == "robo:continuidade":
                continue
            ocupados.update(cid for cid in FAVORES_PESSOAS if favor_pessoa_participa(cid, a))
        return ocupados

    def _favor_montar_alvos_pessoas():
        saida = []
        for alvo, poi in FAVORES_ALVOS:
            a = favor_alvo(alvo)
            pessoas = [cid for cid in FAVORES_PESSOAS if favor_pessoa_participa(cid, a)]
            if pessoas and not a["jardim"] and a["favor"] != "copa_aterro":
                saida.append((a, poi, pessoas))
        return saida

    FAVORES_ALVOS_PESSOAS = _favor_montar_alvos_pessoas()

    def favor_locais(semana, sem_mural=False):
        """{pessoa: POI} dos favores aceitos com etapa aberta. Cada pessoa fica num lugar só: durante uma
        etapa, onde ela acontece; fora dela, na primeira etapa aberta (a mostra vem antes da prova). O trio
        da copa fica na mesa quando nada o chama para outro lugar."""
        if store.im_semana_atual != semana:
            return {}
        locais = {}
        ctx = store.favores_ctx
        if ctx and store.im_local:
            for cid, pessoa in FAVORES_PESSOAS.items():
                if ctx["favor"] in pessoa["favores"] and ("etapas" not in pessoa or ctx["etapa"] in pessoa["etapas"]):
                    locais[cid] = store.im_local
        for a, poi, pessoas in FAVORES_ALVOS_PESSOAS:
            if sem_mural and a["favor"] == "robo" and a["etapa"] == "continuidade":
                continue
            # O mapa consulta isto por sala: só os favores aceitos chegam à verificação da etapa.
            if favor_aceito(a["favor"]) and favor_etapa_bloqueio(a, semana) is None:
                for cid in pessoas:
                    locais.setdefault(cid, poi)
        if 3 <= semana <= 8 and store.im_bloco_atual in FAVORES_BLOCOS:
            for cid in COPA_TRIO:
                locais.setdefault(cid, "copa_mesa")
        return locais

    def favor_presentes_missao(poi_id, semana, locais=None):
        """Quem está no local agora por causa de um favor já aceito e de uma etapa aberta.
        Ter o nome no registro não conta como encontro: sem aceite e sem etapa aberta, ninguém aparece."""
        locais = favor_locais(semana) if locais is None else locais
        if poi_id == "copa_mesa":
            return [cid for cid in COPA_TRIO if locais.get(cid) == poi_id]
        return [cid for cid in FAVORES_PESSOAS if locais.get(cid) == poi_id]

    def favor_quem_vem(a, op):
        """Nomes de quem participa da etapa e está em outro lugar da cidade: chega depois do jogador."""
        if not favor_aceito(a["favor"]):
            return []
        locais = favor_locais(store.im_semana_atual)
        aqui = im_lugar_do_poi(op["poi"])
        return [im_nome(cid) for cid in FAVORES_PESSOAS if favor_pessoa_participa(cid, a) and cid in locais
                and im_lugar_do_poi(locais[cid]) != aqui]

    def favor_presentes(poi_id, semana, locais=None, agenda=None):
        """O mapa pergunta por sala e passa `locais` e `agenda` prontos, para não refazer a conta em cada uma."""
        presentes = favor_presentes_missao(poi_id, semana, locais)
        if store.im_semana_atual != semana or "convivencia_agenda" not in globals():
            return presentes
        agenda = list((convivencia_agenda() if agenda is None else agenda).values())
        passeando = {cid: e["poi"] for e in agenda for cid in (e["cid"],) + e.get("junto", ())}
        presentes = [cid for cid in presentes if cid not in passeando]
        presentes.extend(cid for cid, poi in passeando.items() if poi == poi_id)
        return presentes

    def favor_atividade(cid, poi_id, semana):
        """(ícone, frase) do balão: o título da primeira etapa aberta dessa pessoa no local."""
        if "convivencia_elegiveis" in globals():
            for encontro in convivencia_elegiveis(poi_id):
                if cid in (encontro["cid"],) + encontro.get("junto", ()):
                    return ("conversando", __(encontro["atividade"]))
        for alvo, poi in FAVORES_ALVOS:
            a = favor_alvo(alvo)
            if (poi == poi_id and not a["jardim"] and favor_pessoa_participa(cid, a)
                    and favor_aceito(a["favor"]) and favor_etapa_bloqueio(a, semana) is None):
                return (FAVORES_SALAS.get(poi_id, {}).get("icone", "conversando"), __(favor_etapa_info(a)["titulo"]))
        return ("conversando", None)

    def favor_retrato(cid, lado):
        """Retrato do balão: recorte do sprite aprovado, sem arte nova."""
        if cid in COPA_POSES:
            return copa_retrato(cid, lado)
        caminho = FAVORES_PESSOAS[cid]["arquivo"]
        if not renpy.loadable(caminho):
            raise Exception("Retrato de favor ausente: " + caminho)
        return Transform(caminho, crop=FAVORES_PESSOAS[cid].get("crop", (200, 0, 580, 580)), xysize=(lado, lado))

    # ---------------- apresentação das cenas: sprites, fundos e limpeza ----------------

    # Tudo que uma história de favor pode deixar na tela. Cada label termina limpando estas tags,
    # inclusive em recusa, adiamento e saída antecipada, para nada vazar para a cena seguinte.
    FAVORES_TAGS_CENA = ("copa_tomas", "copa_danilo", "copa_renato", "favor_dora", "favor_iara", "favor_lia", "favor_guto", "favor_nair", "favor_ademar", "favor_nina", "favor_pessoa", "favor_banco", "favor_animal", "joice", "npc_roommate", "celina", "yasmin", "samuel")

    # Último sprite de Joice e fundo escolhidos pelos ajudantes abaixo, para os testes conferirem a
    # decisão (`show expression` não guarda atributos). Fica fora do save.
    FAVORES_DIAG = _fv_types.SimpleNamespace(joice=None, bg=None)

    def favor_cena_limpar():
        """Despachante: ao sair da etapa, esconde tudo que uma história de favor pode ter deixado."""
        for tag in FAVORES_TAGS_CENA:
            renpy.hide(tag)

    def favor_cena_guardar():
        """Antes da história: o que já estava na tela (tags e fundo) e que o chamador espera ver depois."""
        return {"tags": {tag: bool(renpy.showing(tag)) for tag in FAVORES_TAGS_CENA},
                "bg": tuple(renpy.get_attributes("bg") or ())}

    def favor_cena_restaurar(antes):
        """Depois da história: some só o que a história trouxe e devolve o fundo de antes, sem mexer
        nas imagens do chamador (um sprite que já estava na tela continua lá)."""
        for tag, havia in antes["tags"].items():
            if not havia:
                renpy.hide(tag)
        if antes["bg"] and tuple(renpy.get_attributes("bg") or ()) != antes["bg"]:
            renpy.show(("bg",) + antes["bg"])

    def favor_joice_roupa(semana=None):
        """Roupa da rotina de Joice naquela semana. Fora de casa, a roupa de casa vira a do campus."""
        semana = store.im_semana_atual if semana is None else semana
        roupa = JOICE_ROTINA.get(semana, {}).get("roupa", "campus")
        if roupa == "casa" and getattr(store, "im_local", "") != "joice_casa":
            roupa = "campus"
        return roupa

    def favor_joice_imagem(estado="neutral"):
        """'joice <roupa>_<estado>' só se a imagem existe; senão a pose neutra da mesma roupa."""
        roupa = favor_joice_roupa()
        for candidato in (estado, "neutral"):
            nome = "joice %s_%s" % (roupa, candidato)
            if renpy.has_image(nome, exact=True):
                FAVORES_DIAG.joice = nome
                return nome
        FAVORES_DIAG.joice = "joice campus_neutral"
        return "joice campus_neutral"

    def favor_bg_externo(base):
        """Fundo ao ar livre pela hora do relógio (manhã, tarde, noite), com a tarde como padrão."""
        for candidato in ("%s_%s" % (base, time_period()), base + "_tarde"):
            if renpy.has_image("bg " + candidato):
                FAVORES_DIAG.bg = candidato
                return candidato
        FAVORES_DIAG.bg = base + "_tarde"
        return base + "_tarde"

    def favor_bg_jardim():
        """Jardim de Joice: nublado na semana de chuva da rotina, escuro à noite, senão o de dia."""
        if JOICE_ROTINA.get(store.im_semana_atual, {}).get("roupa") == "chuva":
            FAVORES_DIAG.bg = "favor_jardim_joice_chuva"
        else:
            FAVORES_DIAG.bg = "favor_jardim_joice_noite" if time_period() == "noite" else "favor_jardim_joice"
        return FAVORES_DIAG.bg
