# fotografo.rpy — copiado por capturar.py para game/tests/ de uma cópia descartável.
# Não fica em game/: o jogo de verdade não carrega este arquivo.
#
# Acompanha o autopiloto e grava um print do motor por interação (fala, menu, tela),
# com uma linha de contexto em quadros.jsonl: arquivo e linha do roteiro, quem fala,
# quem está em cena, fundo, semana e hora. Também exporta os dados do mundo que o
# guia usa (lugares, elenco, itens, favores), já traduzidos pelo motor.
#
#   RW_FOTO_DIR      pasta de saída
#   RW_FOTO_CONJUNTO grupo de favores ou "visitas", de rw_percursos.GRUPOS (opcional)
#   RW_FOTO_SO       trechos de caminho ou telas: só fotografa essas interações (opcional)

init 1001 python in rw_fotografo:
    import io
    import json
    import os
    import re
    import store
    from store import autopiloto

    renpy = store.renpy
    config = store.config

    PASTA = os.environ.get("RW_FOTO_DIR")
    SO = [t for t in os.environ.get("RW_FOTO_SO", "").split(",") if t]
    CONJUNTO = os.environ.get("RW_FOTO_CONJUNTO")
    # Emotes e entradas de tela duram uma fração de segundo; o tick é de 50 ms.
    ESPERA = 6
    TAMANHO = (1280, 720)

    estado = {"n": 0, "ultima": None, "ticks": 0, "pronto": False, "mundo": False}

    def _texto(valor):
        return renpy.filter_text_tags(renpy.substitute(str(valor)), allow=[]) if valor else None

    def _instantaneo():
        dizer = renpy.get_screen("say")
        menu = renpy.get_screen("choice")
        arquivo, linha = renpy.get_filename_line()
        cena = {}
        for tag in renpy.get_showing_tags("master"):
            cena[tag] = " ".join(renpy.get_attributes(tag) or ())
        return {
            "arquivo": arquivo, "linha": linha,
            "label": autopiloto.ap.labels[-1] if autopiloto.ap.labels else None,
            "labels": autopiloto.ap.labels[-6:],
            "semana": getattr(store, "im_semana_atual", None),
            "hora": "%02d:%02d" % (store.game_hour, store.game_minute),
            "quem": _texto(dizer.scope.get("who")) if dizer else None,
            "fala": _texto(dizer.scope.get("what")) if dizer else None,
            "menu": [_texto(i.caption) for i in menu.scope.get("items") or []] if menu else None,
            "cena": cena,
            "telas": sorted(renpy.get_showing_tags("screens")),
        }

    def _json(v):
        if isinstance(v, dict):
            return {str(k): _json(x) for k, x in v.items()}
        if isinstance(v, (list, tuple, set, frozenset)):
            return [_json(x) for x in v]
        if v is None or isinstance(v, (int, float, bool)):
            return v
        if isinstance(v, str):
            # [NOME_*] vira o nome do elenco; o Character dinâmico guarda só o nome da variável.
            v = re.sub(r"\[(NOME_\w+)\]", lambda m: getattr(store, m.group(1), m.group(0)), renpy.translation.translate_string(v))
            return getattr(store, v, v) if re.match(r"NOME_\w+$", v) else v
        return repr(v)

    def _mundo():
        nomes = ("ROUTES", "MAPA_LUGARES", "FAVORES", "FAVORES_HISTORIAS", "FAVORES_HISTORIAS_ITENS",
                 "ITENS_DESC", "ITENS_NOME", "AMIGOS_DATA", "CGS")
        dados = {n: _json(getattr(store, n)) for n in nomes if hasattr(store, n)}
        dados["personagens"] = {
            k: {"nome": _json(v.name), "tag": v.image_tag, "cor": str((v.who_args or {}).get("color"))}
            for k, v in vars(store).items()
            if isinstance(v, renpy.character.ADVCharacter) and isinstance(v.name, str)}
        dados["versao"] = config.version
        with io.open(os.path.join(PASTA, "mundo.json"), "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=1)

    def _fotografar(info):
        estado["n"] += 1
        info["quadro"] = "%05d.png" % estado["n"]
        with open(os.path.join(PASTA, info["quadro"]), "wb") as f:
            f.write(renpy.screenshot_to_bytes(TAMANHO))
        with io.open(os.path.join(PASTA, "quadros.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps(info, ensure_ascii=False) + "\n")

    def _passo():
        # Verdadeiro quando o piloto já pode agir.
        ap = autopiloto.ap
        if not estado["pronto"]:
            estado["pronto"] = True
            if CONJUNTO:
                store.rw_percursos.iniciar(ap.rota, CONJUNTO)
            _mundo()
        if not ap.ativo or ap.fim or not ap.labels or renpy.get_screen("main_menu") or renpy.context()._menu:
            return True
        info = _instantaneo()
        if SO and not any(t in info["arquivo"].replace("\\", "/") or t in info["telas"] for t in SO):
            return True
        assinatura = repr((info["arquivo"], info["linha"], info["fala"], info["menu"], info["telas"]))
        if assinatura != estado["ultima"]:
            estado["ultima"] = assinatura
            estado["ticks"] = 0
            # O piloto lê uma fala em meio segundo e os avisos do HUD se acumulariam em todos os
            # prints. Ficam registrados no contexto e saem da tela, como na leitura normal.
            fila = store.hud_fila.itens
            estado["avisos"] = [_json({k: v for k, v in a.items() if isinstance(v, (str, int, float))}) for a in fila]
            if fila:
                del fila[:]
                renpy.restart_interaction()
        estado["ticks"] += 1
        if estado["ticks"] < ESPERA:
            return False
        if estado["ticks"] == ESPERA:
            info["avisos"] = estado.get("avisos")
            _fotografar(info)
        return True

    def _tick():
        try:
            pode = _passo()
        except Exception:
            import traceback
            print(traceback.format_exc(), flush=True)
            renpy.quit(status=3)
        # Fora do try: o motor encerra a interação com exceções. rw_percursos (suíte da
        # revisão de dezembro) sabe percorrer os favores e as salas do mapa.
        if pode:
            store.rw_percursos.tick()

    def _assumir():
        # Na primeira volta do motor todos os init já rodaram: troca o tick do piloto por este.
        donos = ("store.autopiloto._tick", "store.rw_percursos.tick", "store.rw_fotografo._assumir")
        config.periodic_callbacks = [f for f in config.periodic_callbacks
                                     if "%s.%s" % (getattr(f, "__module__", ""), getattr(f, "__name__", "")) not in donos] + [_tick]

    if PASTA:
        config.periodic_callbacks.append(_assumir)
