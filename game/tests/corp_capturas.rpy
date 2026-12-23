# Fotos das cenas corporativas para o antes e depois. Fora do build e das suítes comuns.
# O piloto automático joga cada cena e para a cada mudança de encenação (fundo, pessoas,
# lugares ou câmera) para fotografar com a fala na tela.
#   RW_CORP_CENAS   labels separados por vírgula (cenas ou im_corporativo_*)
#   RW_EV_DIR       pasta das fotos
#   RW_CORP_MODO    primeira, ultima ou aleatorio:n (escolhas do piloto)
#   RW_CORP_FILME   pasta dos quadros (cerca de 12 por segundo, inclusive no meio das transições)
#   RW_CORP_PREFS   "texto_maior", "sem_transicoes" ou vazio
init 999 python in corp_fotos:
    import os
    import time
    import store
    from store import renpy, config

    ligado, avisou, marca, desde, n, cena = False, False, None, 0.0, 0, ""
    filme, inicio, ultimo, com_fala = os.environ.get("RW_CORP_FILME", ""), 0.0, 0.0, 0.0

    def quadro():
        global ultimo
        agora = time.time()
        if agora - ultimo < 0.08:
            return
        ultimo = agora
        pasta = "%s/%s" % (filme, cena)
        if not os.path.isdir(pasta):
            os.makedirs(pasta)
        with open("%s/%07d.jpg" % (pasta, int((agora - inicio) * 1000)), "wb") as f:
            f.write(renpy.screenshot_to_bytes((640, 360)))

    def encenacao():
        lugares = []
        for tag in sorted(renpy.get_showing_tags("master")):
            if tag == "planos_sombra":
                continue
            at = [(getattr(t, "atl", None) and id(t.atl), str(sorted((k, str(v)) for k, v in
                  getattr(getattr(t, "context", None), "context", {}).items())))
                  for t in renpy.get_at_list(tag, layer="master") or []]
            lugares.append((tag, renpy.get_attributes(tag, layer="master"), str(at)))
        return (tuple(lugares), store.cam25_camera, bool(getattr(store, "cg_ativa", None)))

    def tique():
        global marca, desde, n, avisou, com_fala
        ap = store.autopiloto.ap
        if not ligado or not ap.ativo:
            return
        if filme:
            quadro()
        if ap.fim and not avisou:
            # O piloto desistiu (laço ou erro): diz por quê em vez de esperar o tempo acabar.
            avisou = True
            with open("%s/piloto-parou.txt" % os.environ["RW_EV_DIR"], "w", encoding="utf-8") as f:
                f.write("%s\n%r\n%r" % (cena, ap.relatorio, ap.erros))
        if not (renpy.get_screen("say") or renpy.get_screen("choice")):
            # Uma tela de atividade não tem foto: solta o piloto.
            if ap.pausado and time.time() - com_fala > 3.0:
                ap.pausado = False
            return
        com_fala = time.time()
        agora = encenacao()
        if agora != marca:
            marca, desde = agora, time.time()
            ap.pausado = True
        elif ap.pausado and time.time() - desde > float(os.environ.get("RW_CORP_ESPERA", "2.0")):
            n += 1
            with open("%s/%s-%02d.jpg" % (os.environ["RW_EV_DIR"], cena, n), "wb") as f:
                f.write(renpy.screenshot_to_bytes((1280, 720)))
            ap.pausado = False

    config.periodic_callbacks.insert(0, tique)  # antes do piloto, que já avançaria a fala

    def comeca(nome):
        global ligado, marca, n, cena, inicio
        ligado, marca, n, cena, inicio = True, None, 0, nome.split(".")[0], time.time()

    def pedidas():
        return [c for c in os.environ.get("RW_CORP_CENAS", "").split(",") if c]

    def tempo_livre(nome):
        """Prepara semana, hora e lugar como o mapa faria antes da conversa."""
        p = nome.split("_")
        semana = int(p[-1]) if "abertura" in p else int(p[2][1:]) if p[2][1:].isdigit() else 3
        store.im_semana_atual = semana
        dados = store.im_dados(semana, "corporativo")
        store.set_time(*dados["inicio"])
        alvo = "co_legado" if "mentoria" in p else "_".join(p[4:])
        store.im_local = next((poi for poi, ids in dados["agenda"].items() if alvo in ids),
                              alvo if store.im_poi(alvo, "corporativo") else "baia")
        if "abertura" not in p:
            store.im_mostrar_local({"poi": store.im_local}, "corporativo")

label rw_corp_sem_mapa(*args, **kwargs):
    return

label rw_corp_fotos:
    $ config.label_overrides["im_intermissao"] = "rw_corp_sem_mapa"
    $ rw_corp_fila = corp_fotos.pedidas()
    while rw_corp_fila:
        $ rw_corp_cena = rw_corp_fila.pop(0)
        if rw_corp_cena.startswith("im_corporativo_"):
            $ corp_fotos.tempo_livre(rw_corp_cena)
            with dissolve
        $ corp_fotos.comeca(rw_corp_cena)
        call expression rw_corp_cena from _rw_corp_fotos
        $ cam25_corta()
    $ corp_fotos.ligado = False
    $ del config.label_overrides["im_intermissao"]
    scene black
    "Fotos prontas."
    "Fim."
    return

testsuite corp_capturas:
    enabled False
    testcase fotos:
        python hide:
            import os
            import renpy.test.testsettings as ts
            ts._test.timeout = 1700
            prefs = os.environ.get("RW_CORP_PREFS", "")
            persistent.vida_movimento = True
            persistent.texto_maior = "texto_maior" in prefs
            _preferences.text_cps = 0
            _preferences.transitions = 0 if "sem_transicoes" in prefs else 2
            renpy.set_physical_size((1280, 720))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "corporativo"
        $ player_name = "Ravi"
        python hide:
            import os
            autopiloto.ligar("corporativo", os.environ.get("RW_CORP_MODO", "primeira"), mapa="pular")
            _preferences.transitions = 0 if "sem_transicoes" in os.environ.get("RW_CORP_PREFS", "") else 2
        run Jump("rw_corp_fotos")
        pause until "Fotos prontas." timeout 1650
        $ autopiloto.desligar()
