# Seleção de luz e visitas usam o relógio e o registro do bloco existente.
default cenarios_fachadas_vistas = []
default biblioteca_nota = ""
default laboratorio_observado = False
default laboratorio_defeito_visto = False
default biblioteca_convite = None
default biblioteca_companhia_vista = False
default cenario_local_ativo = None

init python:
    def cenario_cafe_luz(bg):
        if bg.startswith(("empresa_exterior_", "fachada_instituto_", "favor_orla_", "praia_areia_")):
            return bg.rsplit("_", 1)[0] + "_" + cenario_luz_externa()
        if bg.startswith("aterro_parque_"):
            return "aterro_parque_" + ("noite" if time_period() == "noite" else "tarde" if sol_baixo() else "dia")
        if bg.startswith("startup_coworking_"):
            return "startup_coworking_" + ("noite" if time_period() == "noite" else "tarde" if sol_baixo() else "manha")
        if bg.startswith("startup_terraco_"):
            return "startup_terraco_" + ("noite" if time_period() == "noite" else "poente" if sol_baixo() else "dia")
        if bg.startswith("cafe_esquina_") and bg != "cafe_esquina_chuva":
            return "cafe_esquina_" + ("noite" if time_period() == "noite" else "tarde" if sol_baixo() else "manha")
        if bg.startswith("cafe_casarao_"):
            return "cafe_casarao_" + ("noite" if time_period() == "noite" else "tarde" if sol_baixo() else "dia")
        if bg.startswith("cafe_torre_terreo_"):
            return "cafe_torre_terreo_" + ("noite" if time_period() == "noite" else "dia")
        return None

    def compasso_posicao(padrao):
        atributos = renpy.get_attributes("bg") or ()
        if not any(a.startswith("compasso_escritorio_") for a in atributos):
            return padrao
        if padrao is left_zoom:
            return compasso_esquerda
        if padrao is right_zoom:
            return compasso_direita
        if padrao is left_zoom_2:
            return compasso_meio_esquerda
        if padrao is right_zoom2:
            return compasso_meio_direita
        return compasso_centro

    def cenario_cobrir(arquivo):
        if not arquivo or not renpy.loadable(arquivo):
            raise Exception("Cenário ainda não entregue: %s" % arquivo)
        return Transform(rw_vivo(arquivo), xysize=(1920, 1080), fit="cover")

    def cenario_mostrar(fundo, montar=None):
        """Troca a cena sem perder os atributos de bg lidos pelo piso, pela câmera e pelo mapa."""
        imagem = montar(fundo) if montar else None
        if fundo.startswith("images/cidade/"):
            # As artes da rua são registradas com este prefixo, já com movimento e som.
            fundo, imagem = "bg cidade_" + _cidade_nome(fundo), None
        elif fundo.startswith("images/"):
            fundo = "bg " + fundo.rsplit("/", 1)[-1].rsplit(".", 1)[0]
        renpy.scene()
        renpy.show(fundo, what=imagem)

    def clinica_enquadramento(padrao):
        return clinica_profissional if store.cenario_local_ativo in ("saude_recepcao", "saude_atendimento") else padrao

    def clinica_recepcionista():
        return recepcao_balcao if store.cenario_local_ativo == "saude_recepcao" else left_zoom

    def campus_na_mesa():
        """True na sala de estudo vista da mesa, de dia ou à noite."""
        return any(renpy.showing("bg campus_sala_" + luz) for luz in ("dia", "noite", "estudo"))

    def campus_enquadramento():
        if campus_na_mesa():
            return campus_sentado
        return center_zoom

    def cenarios_poi_estado(poi):
        if poi["id"] == "laboratorio" and rede_aberta():
            poi["acoes"] = poi["acoes"] + ["laboratorio_rede"]
        if poi["id"] not in ("praia_areia", "biblioteca", "laboratorio") or poi["estado"] != "aberto":
            return poi
        h = store.game_hour
        if poi["id"] == "praia_areia" and not 6 <= h < 20:
            poi.update(estado="fechado", motivo=_("Acesso à areia entre 6 h e 20 h"))
        elif poi["id"] == "laboratorio" and not 6 <= h < (22 if rede_aberta() else 18):
            poi.update(estado="fechado", motivo=_("À noite, acesso pela aula reservada"))
        elif poi["id"] == "biblioteca" and not 6 <= h < 20:
            poi.update(estado="fechado", motivo=_("Biblioteca fechada após 20 h"))
        return poi

    def cenarios_motivo(acao, chegada, termino):
        if acao == "biblioteca_consultar" and store.biblioteca_nota:
            return _("Sua primeira nota já está guardada; escolha a revisita de 15 min")
        if acao == "biblioteca_revisitar" and not store.biblioteca_nota:
            return _("Disponível depois de guardar uma nota na consulta")
        if acao == "biblioteca_companhia":
            convite = store.biblioteca_convite
            if not convite or convite != (current_route(), store.im_semana_atual, store.im_bloco_atual):
                return _("Combine uma visita com o colega durante o grupo de estudos")
        if acao.startswith("praia_"):
            if chegada < 360 or termino > 1200:
                return _("A visita e a volta ao acesso precisam terminar até 20 h")
            if acao == "praia_descanso" and termino > 1080:
                return _("À noite, escolha a visita curta de 15 min")
            reg = im_registro_bloco(criar=False) or {}
            if acao == "praia_descanso" and any(a in ("descansar", "praia_descanso") for p, a, t in reg.get("acoes", [])):
                return _("O descanso deste bloco já foi usado")
        if acao.startswith("biblioteca_") and termino > 1200:
            return _("A biblioteca fecha às 20 h")
        if acao == "laboratorio_rever" and termino > 1080:
            return _("A revisão livre é diurna; a aula noturna mantém sua reserva")
        if acao == "descansar":
            reg = im_registro_bloco(criar=False) or {}
            if any(a == "praia_descanso" for p, a, t in reg.get("acoes", [])):
                return _("O descanso deste bloco já foi usado na praia")
        return None

    def cenario_voltar_campus():
        store.im_local = "campus_sala"
        im_mostrar_local({"poi": "campus_sala"})

    def cenario_periodo(minutos=None):
        hora = store.game_hour if minutos is None else (minutos // 60) % 24
        return time_period(hora)

    def cenario_arquivo(local, minutos=None):
        periodo = cenario_periodo(minutos)
        if local == "praia_areia":
            if sol_baixo(minutos):
                return "images/evolucao/cidade/praia_areia_poente.webp"
            return "images/evolucao/cidade/praia_areia_%s.png" % periodo
        periodo = "noite" if periodo == "noite" else "dia"
        pasta = "campus" if local in ("biblioteca", "laboratorio") else "interiores"
        if local == "laboratorio":
            return "images/evolucao/campus/laboratorio_%s_ativo.png" % periodo
        return "images/evolucao/%s/%s_%s.png" % (pasta, local, periodo)

    def cenario_exibir(local):
        arquivo = cenario_arquivo(local)
        if not renpy.loadable(arquivo):
            raise Exception("Cenário ainda não entregue: " + arquivo)
        cenario_mostrar(arquivo)
        store.cenario_local_ativo = local
        cenario_servico_mostrar()

    def cenario_transicao(meio, inicio, fim, origem=None, destino=None):
        # Entre andares, o hall térreo daria uma localização falsa.
        if meio == "elevador" and origem is not None and origem == destino:
            return None
        if meio == "calcada" and origem and destino:
            bairros = {MAPA_LUGARES.get(l, {}).get("bairro") for l in (origem, destino)}
            if not bairros <= {"botafogo", "laranjeiras"}:
                return None
        if not meio:
            return None
        periodo = cenario_periodo(fim)
        sufixo = ""
        if meio in ("onibus", "escada"):
            sufixo = "_noite" if periodo == "noite" else ("" if sol_baixo(fim) else "_dia")
        elif meio in ("calcada", "campus", "elevador") and periodo == "noite":
            sufixo = "_noite"
        return "images/bg/transicao_%s%s.png" % (meio, sufixo)

    def cenario_luz_externa():
        return "poente" if sol_baixo() else time_period()

    def cenario_fachada(lugar):
        # Fachadas diurnas compartilhadas entre manhã/tarde; noite tem arte própria.
        if lugar in ("republica", "aceleradora", "bandejao", "cafe_esquina", "mercado", "cineclube", "galeria", "academia"):
            if lugar != "republica" and sol_baixo():
                return "images/bg/%s_exterior_poente.webp" % lugar
            periodo = "noite" if time_period() == "noite" else ("dia" if lugar != "republica" else "tarde" if sol_baixo() else "manha")
            return "images/bg/%s_exterior_%s.png" % (lugar, periodo)
        if lugar == "praca_campus" and "feira" in _favor_sala_bg_dia("favor_praca", store.im_semana_atual):
            return None
        if lugar == "orla" and sol_baixo():
            return "images/favores/bg/orla_poente.webp"
        if lugar in ("praca_campus", "orla"):
            return "images/favores/bg/%s_%s.png" % (lugar.split("_")[0], time_period())
        if lugar == "aterro":
            # A mesma luz da chegada até a saída: a arte da tarde é de sol baixo.
            return "images/bg/%s.png" % cenario_cafe_luz("aterro_parque_dia")
        base = {"predio_projeto": "empresa_exterior", "instituto": "fachada_instituto",
                "torre_vertice": "torre_vertice_exterior", "casarao": "casarao_exterior"}.get(lugar)
        if base and lugar != "casarao" and sol_baixo():
            return "images/bg/%s_poente.webp" % base
        # A arte da tarde do casarão é de pôr do sol.
        periodo = "manha" if lugar == "casarao" and time_period() == "tarde" and not sol_baixo() else time_period()
        return "images/bg/%s_%s.png" % (base, periodo) if base else None

    def cenario_clinico(op):
        if current_route() != "saude":
            return None
        if op["acao"] == "observar" and op["poi"] == "ambulatorio":
            if store.im_semana_atual in (2, 5):
                return "saude_recepcao"
            if store.im_semana_atual in (3, 4, 6, 8):
                return "saude_atendimento"
        return None

    def cenarios_documentos(rota=None):
        docs = []
        visitas = []
        descricoes = {
            "praia_curta": _("Areia · 15 min de silêncio · volta pelo acesso da orla"),
            "praia_descanso": _("Areia · 30 min de descanso · volta pelo acesso da orla"),
            "biblioteca_ler": _("Biblioteca · 15 min de leitura livre · retorno ao campus"),
            "biblioteca_companhia": _("Biblioteca · 30 min de leitura em companhia · retorno ao campus"),
        }
        for semana, blocos in sorted(store.im_blocos.get(im_rota(rota), {}).items()):
            for bloco, registro in blocos.items():
                for poi, acao, alvo in registro.get("acoes", []):
                    if acao in descricoes:
                        visitas.append(__("Semana {n}: {visita}").format(n=semana, visita=__(descricoes[acao])))
        if visitas:
            docs.append({"id": "cenarios_visitas", "titulo": _("Pausas e leituras"),
                         "origem": _("Tempo livre"), "estado": _("Memória das visitas, sem avaliação"),
                         "corpo": "\n".join(visitas)})
        if store.biblioteca_nota:
            docs.append({"id": "biblioteca_fonte", "titulo": _("Fonte / interpretação / pergunta"),
                         "origem": _("Biblioteca · consulta"), "estado": _("Nota pessoal, sem nota de prova"),
                         "corpo": store.biblioteca_nota})
        if store.laboratorio_observado:
            docs.append({"id": "laboratorio_comparacao", "titulo": _("Comparação na bancada didática"),
                         "origem": _("Laboratório universitário"), "estado": _("Exemplo fictício observado"),
                         "corpo": _("Mensagem: Cancelado. Lista: três itens antes, dois depois. A mensagem sozinha não prova que o estado foi preservado. A aplicação no estágio continua no caderno da aula e depende de uma operação real.")})
        return docs
