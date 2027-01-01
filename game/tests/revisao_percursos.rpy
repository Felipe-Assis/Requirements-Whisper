# Percursos naturais: Start -> campanha -> mapa -> viagem -> história.
# Sem fabricar aceites, etapas, visitas ou recompensas. Desligado no teste global.
init 999 python in rw_percursos:
    import json
    import os
    import store

    renpy = store.renpy
    piloto = store.autopiloto
    GRUPOS = {
        "jantar": ["jantar"],
        "A": ["jantar", "mostra", "prova"],
        "B": ["portfolio", "catalogo", "academia", "feira", "varal_chuva"],
        "C": ["voluntariado", "animais", "cineclube"],
        "D": ["concurso_joice", "campus_avesso", "jardim"],
        "E": ["foto_joice"],
        "F": ["copa_aterro"],
        "G": ["jardim"],
        "H": ["versoes_joice"],
        "I": ["conta_sopa", "camisas", "plaquinha"],
        "J": ["pagina_joice"],
        "K": ["robo"],
    }
    ativo = False
    grupo = None
    visitas = {}
    ofertas = []
    comandos = []
    energia_eventos = []
    _tick_original = piloto._tick
    _mapa_original = piloto._escolher_mapa
    _ofertas_original = piloto._favores_ofertados

    def pasta():
        p = os.environ["RW_COBERTURA_DIR"]
        os.makedirs(p, exist_ok=True)
        return p

    def iniciar(rota, conjunto):
        global ativo, grupo, visitas, ofertas, comandos, preferencias, energia_eventos
        grupo = conjunto
        visitas, ofertas, comandos = {}, [], []
        energia_eventos = []
        preferencias = (store.persistent.im_pular, store.persistent.texto_maior)
        # Isolar preferências é preparação do teste, sem mudar o estado de quests.
        store.persistent.im_pular = False
        ativo = True
        ids = GRUPOS.get(conjunto, [])
        alvos = [a for a in piloto.alvos_de(ids) if not a.split(":")[-1].startswith("filme_")]
        if "concurso_joice" in ids:
            alvos = [a for a in alvos if a != "concurso_joice:relato"]
        piloto.ligar(rota, "primeira", mapa="favores" if conjunto != "visitas" else "prioridade",
            favores=alvos, joice=conjunto in ("D", "E", "G", "H", "I", "J"),
            forcar=["Aceitar este favor", "Quero ver se dá pra marcar", "Aceitar a lembrança",
                    "Aceitar combinar uma visita", "Ajudo. Futebol", "Pode usar meu nome",
                    # Joice só na segunda visita da sopa: o guia mostra a mesa com e sem ela.
                    "Quem olha de fora ajuda"])

    def encerrar():
        global ativo
        if ativo:
            gravar()
            piloto.desligar()
            store.persistent.im_pular, store.persistent.texto_maior = preferencias
        ativo = False

    def registrar_visita():
        pid = store.im_local
        if pid not in visitas:
            visitas[pid] = {"lugar": store.im_lugar_do_poi(pid), "semana": store.im_semana_atual,
                "bloco": store.im_bloco_atual, "hora": [store.game_hour, store.game_minute],
                "fundo": list(renpy.get_attributes("bg") or ()),
                "portas": [list(p) for p in store.favor_portas(pid, store.im_semana_atual)] if pid in store.FAVORES_SALAS else []}

    def ofertados(semana):
        resultado = _ofertas_original(semana)
        if ativo:
            chave = (semana, store.im_bloco_atual, store.game_hour, store.game_minute, store.im_minutos)
            if not ofertas or ofertas[-1]["chave"] != list(chave):
                ofertas.append({"chave": list(chave), "pular": store.persistent.im_pular,
                    "energia": store.energia_semana,
                    "ofertados": [o["alvo"] for o in resultado],
                    "favores": [{k: o[k] for k in ("poi", "alvo", "ok", "motivo", "minutos")}
                                for o in store.im_opcoes(semana, todas=True) if o["acao"] == "favor"]})
        return resultado

    def escolher_visita():
        sem = store.im_semana_atual
        candidatos = [p for p in store.im_pois(sem) if p["id"] not in visitas
                      and store.im_visita_disponivel(p["id"], sem)]
        if not candidatos:
            return "encerrar"
        destino = min(candidatos, key=lambda p: (store.im_trajeto(store.im_local, p["id"])["minutos"], p["id"]))
        return ("visitar", destino["id"])

    def escolher_mapa():
        if ativo and grupo == "visitas":
            return escolher_visita()
        if ativo and grupo == "K" and store.ladeira_proxima_volta():
            for op in store.im_opcoes(store.im_semana_atual):
                if (op["acao"] == "visita_publica" and op["poi"] == "favor_ladeira_largo"
                        and store.ladeira_com_aline(store._im_minutos_do_dia() + op["min_desloc"])):
                    piloto.ap.mapa_escolhas.append([store.im_semana_atual, op["poi"], op["acao"], op["alvo"]])
                    return op["valor"]
        valor = _mapa_original()
        if ativo and valor == "encerrar" and "favor_quarto" not in visitas:
            # Só entra se a própria partida já tornou o quarto com objetos acessível.
            if any(p["id"] == "favor_quarto" for p in store.im_pois(store.im_semana_atual)) and store.im_visita_disponivel("favor_quarto", store.im_semana_atual):
                return ("visitar", "favor_quarto")
        return valor

    def comando_copa():
        tela = renpy.get_screen("copa_site")
        etapa = tela.scope.get("etapa")
        site = store.copa_estado()
        if etapa == "conferir":
            faltam = [c for c in store.COPA_CASOS if c not in site["casos"]]
            if faltam:
                return ("teste", faltam[0])
            if site["segundo_horario"] != 870:
                return ("horario", 870)
            return ("publicar", 1)
        if etapa == "remarcar":
            if not site["formato"]:
                return ("formato", "comparacao_curta")
            if site["recebimentos"].get("D") == "pendente":
                return ("recebimento", "Avisos")
            return ("publicar", 2)
        return ("guardar", "Avisos")

    def tick():
        if not ativo or not piloto.ap.ativo or piloto.ap.fim or piloto.ap.pausado:
            return _tick_original()
        if grupo == "K" and renpy.get_screen("ladeira_chao"):
            tela = renpy.get_screen("ladeira_chao").scope
            opcoes = store.ladeira_jogada(tela["tipo"], tela["escolha"], tela["passo"])[2]
            renpy.end_interaction(opcoes[0][0])
            return
        if renpy.get_screen("copa_site"):
            acao = comando_copa()
            comandos.append([store.im_semana_atual, list(acao)])
            renpy.end_interaction(acao)
            return
        if renpy.get_screen("im_interior"):
            registrar_visita()
            if grupo == "visitas":
                renpy.end_interaction(escolher_visita())
                return
        return _tick_original()

    def gravar():
        if not grupo:
            return
        dados = {"rota": piloto.ap.rota, "grupo": grupo, "visitas": visitas,
            "ofertas": ofertas, "comandos_copa": comandos, "cobertura": piloto.cobertura(),
            "energia_eventos": energia_eventos, "blocos": store.im_blocos,
            "relatorio": piloto.relatorio(), "locais_cadastrados": list(store.MAPA_LUGARES),
            "estado_mapa": store.im_mapa_estado(max(1, store.im_semana_atual)),
            "favores": {f: store.favor_estado(f) for f in store.FAVORES}}
        with open(os.path.join(pasta(), "%s-%s.json" % (piloto.ap.rota, grupo)), "w", encoding="utf-8") as arq:
            json.dump(dados, arq, ensure_ascii=False, indent=1, default=str)

    def faltando():
        if grupo == "visitas":
            return []
        return [f for f in GRUPOS[grupo] if f != "jardim" and not store.favor_estado(f)["concluido"]]

    def energia_mudou(antes, depois, motivo):
        if ativo:
            energia_eventos.append({"semana": store.im_semana_atual, "bloco": store.im_bloco_atual,
                "antes": antes, "depois": depois, "motivo": motivo})

    def consolidar():
        from pathlib import Path
        arquivos = []
        for nome in ("saude-visitas", "startup-visitas", "corporativo-visitas", "saude-A", "startup-B", "corporativo-C", "saude-D", "startup-E", "corporativo-F", "startup-G", "saude-H", "corporativo-I", "saude-J", "startup-K"):
            caminho = Path(pasta()) / (nome + ".json")
            arquivos.append(json.loads(caminho.read_text(encoding="utf-8")))
        lugares = {v["lugar"] for d in arquivos for v in d["visitas"].values()}
        salas = {p for d in arquivos for p in d["visitas"]}
        concluidos = {f for d in arquivos for f, estado in d["favores"].items() if estado["concluido"]}
        esperados = set(store.MAPA_LUGARES) - {"subestacao"}
        condicionais = {"joice_casa", "favor_cine_cabine", "favor_galeria_mesa", "favor_galeria_bancada",
            "favor_academia_estudio", "favor_pontes_fazer", "favor_quarto", "favor_joice_mesa"}
        lacunas_tour = {}
        for rota in ("saude", "startup", "corporativo"):
            tour = next(d for d in arquivos if d["rota"] == rota and d["grupo"] == "visitas")
            livres = {p["id"] for p in store.im_mapa_dados(rota)["pois"] if p["id"] not in condicionais}
            lacunas_tour[rota] = sorted(livres - set(tour["visitas"]))
        caju = next(d for d in arquivos if d["rota"] == "corporativo" and d["grupo"] == "visitas")["estado_mapa"]["lugares"]["subestacao"]
        dados = {"lugares_esperados": sorted(esperados), "lugares_visitados": sorted(lugares),
            "lugares_faltantes": sorted(esperados - lugares), "salas_visitadas": sorted(salas),
            "condicionais_esperados": sorted(condicionais), "condicionais_faltantes": sorted(condicionais - salas),
            "favores_esperados": sorted(store.FAVORES), "favores_concluidos": sorted(concluidos),
            "favores_faltantes": sorted(set(store.FAVORES) - concluidos), "lacunas_tour": lacunas_tour,
            "caju": {k: caju[k] for k in ("estado_lugar", "focavel", "estado", "n_ok", "salas")}}
        Path(pasta(), "alcance-consolidado.json").write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
        return dados

    # Extensão exclusiva do harness; os comandos são os mesmos retornados pelas telas.
    piloto._escolher_mapa = escolher_mapa
    piloto._favores_ofertados = ofertados
    store.config.periodic_callbacks[store.config.periodic_callbacks.index(_tick_original)] = tick
    store.ENERGIA_EVENTOS.append(energia_mudou)


testsuite revisao_percursos:
    enabled False

    before testcase:
        python hide:
            renpy._rw_percursos_preferencia_antes = persistent.im_pular
            renpy._rw_percursos_texto_antes = persistent.texto_maior
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    after testcase:
        $ rw_percursos.encerrar()
        $ autopiloto.desligar()
        $ persistent.im_pular = renpy._rw_percursos_preferencia_antes
        $ persistent.texto_maior = renpy._rw_percursos_texto_antes

    testcase preferencia_de_pular_e_isolada:
        $ persistent.im_pular = True
        $ autopiloto.ligar("saude", "primeira", mapa="favores", favores=["jantar:preparar"])
        assert eval not persistent.im_pular
        $ autopiloto.desligar()
        assert eval persistent.im_pular

    testcase historias_pela_campanha:
        parameter caso = [("saude", "A"), ("startup", "B"), ("corporativo", "C"), ("saude", "D"), ("startup", "E"), ("corporativo", "F")]
        $ rw_percursos.iniciar(*caso)
        run Start()
        pause until eval autopiloto.terminou() timeout 900
        $ rw_percursos.gravar()
        assert eval autopiloto.relatorio()["motivo"] == "ok"
        assert eval autopiloto.relatorio()["erros"] == []
        assert eval rw_percursos.faltando() == []
        assert eval autopiloto.relatorio()["imagens_nao_encontradas"] == []
        assert eval autopiloto.relatorio()["imagens_ausentes"] == []
        if eval caso[1] == "F":
            assert eval copa_estado()["publica"] == 2 and len(copa_estado()["casos"]) == 10
            assert eval favor_estado("copa_aterro")["etapas"] == ["combinar", "conferir", "remarcar", "retorno"]

    testcase localidades_pelo_mapa:
        parameter rota = ["saude", "startup", "corporativo"]
        $ rw_percursos.iniciar(rota, "visitas")
        run Start()
        pause until eval autopiloto.terminou() timeout 900
        $ rw_percursos.gravar()
        assert eval autopiloto.relatorio()["motivo"] == "ok" and autopiloto.relatorio()["erros"] == []
        assert eval "favor_galeria_corredor" in rw_percursos.visitas and "cidade_oficina" in rw_percursos.visitas
        assert eval "subestacao" not in {v["lugar"] for v in rw_percursos.visitas.values()}
        assert eval "favor_cine_cabine" not in rw_percursos.visitas

    testcase casos_complementares:
        parameter caso = [("saude", "A"), ("startup", "G"), ("saude", "H"), ("corporativo", "I"), ("saude", "J"), ("startup", "K")]
        $ rw_percursos.iniciar(*caso)
        run Start()
        pause until eval autopiloto.terminou() timeout 900
        $ rw_percursos.gravar()
        assert eval autopiloto.relatorio()["motivo"] == "ok" and autopiloto.relatorio()["erros"] == []
        assert eval autopiloto.relatorio()["imagens_nao_encontradas"] == []
        assert eval rw_percursos.faltando() == []
        if eval caso[1] == "G":
            assert eval {"jardim_conhecer", "jardim_tigela", "jardim_retorno"} <= set(favor_estado("foto_joice")["etapas"])

    testcase imagem_ausente_predita_e_depois_renderizada:
        run Start()
        pause until screen "say"
        $ autopiloto.ligar("saude", mapa="pular")
        $ autopiloto.ap.pausado = True
        python hide:
            ref = renpy.display.image.ImageReference(("rw_guard_imagem_inexistente",))
            debug_antes = config.debug
            predicao_antes = renpy.display.predict.predicting
            try:
                config.debug = False
                renpy.display.predict.predicting = True
                ref.find_target()
                ref._duplicatable = False
            finally:
                config.debug = debug_antes
                renpy.display.predict.predicting = predicao_antes
            renpy._rw_guard_ref = ref
        assert eval autopiloto.ap.imagens_preditas_nao_encontradas and not autopiloto.ap.imagens_nao_encontradas
        run Function(renpy.show, "rw_guard", what=renpy._rw_guard_ref)
        pause 0.3
        assert eval any(e["imagem"] == "rw_guard_imagem_inexistente" and e.get("fase") == "render" for e in autopiloto.ap.imagens_nao_encontradas)
        run Function(renpy.hide, "rw_guard")

    testcase cabecalho_oficina_saude:
        parameter maior = [False, True]
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        $ persistent.texto_maior = maior
        run Show("sa_oficina_cadastro_tela")
        pause until screen "sa_oficina_cadastro_tela"
        pause 0.3
        screenshot rw_insp.cap("alcance_oficina_isr_ug", maior)
        run Hide("sa_oficina_cadastro_tela")

    testcase consulta_agenda_nao_inventa_passagem:
        parameter rota = ["saude", "startup", "corporativo"]
        run Start()
        pause until screen "say"
        $ chosen_job = rota
        $ im_noites_inicio.clear()
        $ im_semana_atual = 3
        $ rw_consulta_antes = (game_hour, game_minute, energia_semana, dict(im_feitas), dict(im_blocos))
        run Show("agenda_semanal", semana=3)
        pause until screen "agenda_semanal"
        assert eval not agenda_editavel(3, "terca") and not agenda_noite_disponivel(3, "terca")
        assert eval rw_consulta_antes == (game_hour, game_minute, energia_semana, dict(im_feitas), dict(im_blocos))
        keysym "K_ESCAPE"
        pause until not screen "agenda_semanal"
        $ agenda_preparar_semana(4)
        assert eval agenda_noite_disponivel(4, "terca") and not agenda_noite_disponivel(3, "terca")

    testcase cobertura_consolidada:
        $ rw_alcance = rw_percursos.consolidar()
        assert eval rw_alcance["lugares_faltantes"] == []
        assert eval rw_alcance["condicionais_faltantes"] == []
        assert eval rw_alcance["favores_faltantes"] == []
        assert eval all(not v for v in rw_alcance["lacunas_tour"].values())
        assert eval rw_alcance["caju"]["n_ok"] == 0 and rw_alcance["caju"]["salas"] == [] and rw_alcance["caju"]["estado_lugar"] == "fechado"
