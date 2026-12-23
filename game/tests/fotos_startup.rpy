# Fotos da rota startup, cena a cena, com o piloto automático (fora do build). Só liga com
#   RW_FOTOS_DIR=<pasta>  RW_FOTOS_CENAS="st_02_reuniao_ciclo st_04_preparacao ..."
# Tira uma foto sempre que muda quem está em cena, a pose, o lugar ou o fundo, e grava
# <pasta>/falas.json: a foto que vale para cada fala, para comparar antes e depois.
default fotos_startup_cenas = []

init python:
    def fotos_startup_local(rotulo):
        """No tempo livre, abre antes o lugar em que a pessoa está naquela semana."""
        p = rotulo.split("_")
        if rotulo.startswith("im_startup_descansar_"):
            semana, poi = 5, p[-1]
        elif rotulo.startswith("im_startup_s") and p[2][1:].isdigit():
            semana, alvo = int(p[2][1:]), "_".join(p[4:])
            agenda = ROUTES["startup"]["intermissoes"][semana]["agenda"]
            poi = next((k for k, v in agenda.items() if alvo in v), alvo)
        elif rotulo.startswith("im_startup_mentoria_"):
            semana, poi = 2, "sala_vidro"
        else:
            return
        store.im_semana_atual = semana
        im_mostrar_local({"poi": poi})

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
        _fotos = types.SimpleNamespace(marca=None, desde=0.0, n=0, falas=[], arquivo=None)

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
                    store.persistent.vida_movimento = True
                    renpy.run(store.Start("fotos_startup"))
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
                    cena = next((l for l in reversed(ap.labels) if l in renpy.os.environ["RW_FOTOS_CENAS"].split()), "x")
                    _fotos.arquivo = "%s-%03d.png" % (cena[:5] if cena.startswith("st_") else cena, _fotos.n)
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
            # Depois de todos os init: revisao_percursos.rpy também troca o tick do piloto.
            config.periodic_callbacks = [c for c in config.periodic_callbacks if getattr(c, "__name__", "") not in ("_tick", "tick")] + [_tick_fotos]
        config.start_callbacks.append(_fotos_instala)
