# Fotos da rota startup, cena a cena, com o piloto automático (fora do build). Só liga com
#   RW_FOTOS_DIR=<pasta>  RW_FOTOS_CENAS="st_02_reuniao_ciclo st_04_preparacao ..."
# Tira uma foto sempre que muda quem está em cena, a pose, o lugar ou o fundo, e grava
# <pasta>/falas.json: a foto que vale para cada fala, para comparar antes e depois.
# Com RW_FOTOS_ANIMA=1 grava, em vez de fotos, os trechos em que a câmera anda ou o plano muda:
# <pasta>/<cena>-<trecho>-<quadro>.png e anima.json com o tempo de cada quadro.
default fotos_startup_cenas = []

init python:
    def fotos_startup_local(rotulo):
        """No tempo livre, abre antes o lugar em que a pessoa está naquela semana."""
        p = rotulo.split("_")
        # A ficha que a st_18 abre no palco nasce deste registro, da st_15.
        if rotulo == "st_18_lancamento":
            store.registros.add("st_reg_metricas")
        if rotulo.startswith("im_startup_descansar_"):
            semana, poi = 5, p[-1]
        elif rotulo.startswith("im_startup_s") and p[2][1:].isdigit():
            semana, alvo = int(p[2][1:]), "_".join(p[4:])
            agenda = ROUTES["startup"]["intermissoes"][semana]["agenda"]
            poi = next((k for k, v in agenda.items() if alvo in v), alvo)
        elif rotulo.startswith("im_startup_mentoria_"):
            semana, poi = 6, "terraco"
        else:
            return
        store.im_semana_atual = semana
        store.im_op = {"poi": poi, "alvo": None, "acao": "conversar"}
        im_mostrar_local(store.im_op)

label fotos_startup:
    $ chosen_job = "startup"
    $ player_name = "Alex"
    $ fotos_startup_cenas = renpy.os.environ["RW_FOTOS_CENAS"].split()
    while fotos_startup_cenas:
        $ fotos_startup_local(fotos_startup_cenas[0])
        call expression fotos_startup_cenas.pop(0) from _fotos_startup_cena
    $ autopiloto._finalizar("ok")
    "fim"
    return

init 999 python in autopiloto:
    _fotos_dir = os.environ.get("RW_FOTOS_DIR")
    if _fotos_dir:
        _fotos = types.SimpleNamespace(marca=None, desde=0.0, n=0, falas=[], arquivo=None, trecho=0, ate=0.0, ultimo=0.0, bg=None, quadros=[])
        _fotos_anima = bool(os.environ.get("RW_FOTOS_ANIMA"))

        def _fotos_cena():
            cena = next((l for l in reversed(ap.labels) if l in os.environ["RW_FOTOS_CENAS"].split()), "x")
            return cena[:5] if cena.startswith("st_") else cena

        def _fotos_filma(segundos):
            """Abre um trecho; o piloto espera enquanto ele roda."""
            agora = time.time()
            if agora > _fotos.ate:
                _fotos.trecho += 1
            _fotos.ate = max(_fotos.ate, agora + segundos)

        def _fotos_camera(funcao, padrao):
            def chama(*args, **kwargs):
                t = kwargs.get("t", args[0] if padrao == 1.0 and args else padrao)
                _fotos_filma(min(t, 3.4) + 0.7)
                return funcao(*args, **kwargs)
            return chama

        def _fotos_quadro():
            """True enquanto há um trecho em gravação."""
            bg = " ".join(renpy.get_attributes("bg", "master") or ())
            if bg != _fotos.bg:
                _fotos.bg = bg
                _fotos_filma(1.5)
            agora = time.time()
            if agora > _fotos.ate:
                return False
            if agora - _fotos.ultimo >= 0.09:
                _fotos.ultimo = agora
                nome = "%s-%03d-%04d.png" % (_fotos_cena(), _fotos.trecho, len(_fotos.quadros))
                with open(os.path.join(_fotos_dir, nome), "wb") as f:
                    f.write(renpy.screenshot_to_bytes((640, 360)))
                _fotos.quadros.append((nome, agora))
                with open(os.path.join(_fotos_dir, "anima.json"), "w") as f:
                    json.dump(_fotos.quadros, f)
            return True

        def _fotos_marca():
            """O que está desenhado; None numa interação que não é fala nem escolha."""
            if store.cg_ativa or not (renpy.get_screen("say") or renpy.get_screen("choice")):
                return None
            quem = []
            for tag in sorted(renpy.get_showing_tags("master")):
                ats = [str(getattr(getattr(t, "context", None), "context", "")) + str(getattr(getattr(t, "atl", None), "loc", "")) for t in renpy.get_at_list(tag, "master") or []]
                quem.append((tag, renpy.get_attributes(tag, "master"), tuple(ats)))
            return repr((quem, bool(renpy.get_screen("choice")), getattr(store, "cam_ativo", False), getattr(store, "quadro_cena_etapa", 0), repr(getattr(store, "_fotos_camera", ""))))

        def _tick_fotos():
            if renpy.get_screen("main_menu"):
                if not ap.iniciou:
                    ap.iniciou = True
                    _aplicar_prefs()
                    if _fotos_anima:
                        store._preferences.transitions = 2
                    store.persistent.vida_movimento = True
                    renpy.run(store.Start("fotos_startup"))
                return
            if _fotos_anima:
                if ap.ativo and not ap.fim and _fotos_quadro():
                    return
                _tick()
                return
            marca = _fotos_marca()
            if ap.ativo and not ap.fim and marca:
                if marca != _fotos.marca:
                    _fotos.marca, _fotos.desde, _fotos.arquivo = marca, time.time(), None
                    return
                if _fotos.arquivo is None:
                    if time.time() - _fotos.desde < 0.45:
                        return
                    _fotos.n += 1
                    _fotos.arquivo = "%s-%03d.png" % (_fotos_cena(), _fotos.n)
                    with open(os.path.join(_fotos_dir, _fotos.arquivo), "wb") as f:
                        f.write(renpy.screenshot_to_bytes((1280, 720)))
                w = renpy.get_widget("say", "what")
                texto = w.text[0] if w is not None and w.text else ""
                if not _fotos.falas or _fotos.falas[-1][:2] != [str(texto), _fotos.arquivo]:
                    _fotos.falas.append([str(texto), _fotos.arquivo, " ".join(renpy.get_attributes("bg", "master") or ())])
                    with open(os.path.join(_fotos_dir, "falas.json"), "w", encoding="utf-8") as f:
                        json.dump(_fotos.falas, f, ensure_ascii=False, indent=0)
            _tick()

        def _fotos_instala():
            if _fotos_anima:
                store.cam25_foco = _fotos_camera(store.cam25_foco, 1.4)
                store.cam25_sai = _fotos_camera(store.cam25_sai, 1.0)
            # Depois de todos os init: revisao_percursos.rpy também troca o tick do piloto.
            config.periodic_callbacks = [c for c in config.periodic_callbacks if getattr(c, "__name__", "") not in ("_tick", "tick")] + [_tick_fotos]
        config.start_callbacks.append(_fotos_instala)
