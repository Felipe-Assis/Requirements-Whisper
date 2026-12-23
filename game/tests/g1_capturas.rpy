# Fotografa cenas inteiras, uma foto por fala ou menu (fora do build).
#   python tools/evolucao25d/capturar_g1.py <pasta> [cena ...]
# Sem RW_G1_DIR no ambiente, nada aqui roda. O roteiro é um JSON com uma lista de cenas:
#   {"id", "chamar": label, "args": [], "poi", "semana", "hora", "antes": código, "escolhas": [textos]}
init 998 python in g1cap:
    import json
    import os
    import time
    import types
    import store
    renpy = store.renpy
    ANIMA = bool(os.environ.get("RW_G1_ANIMA"))
    g = types.SimpleNamespace(tq=0.0, nq=0, cenas=[], n=-1, foto=0, t0=0.0, dito=None, livre=False)

    def prepara():
        """Próxima cena; False quando acabaram."""
        g.n += 1
        if g.n >= len(g.cenas):
            return False
        c = g.cenas[g.n]
        g.foto, g.dito, g.nq = 0, None, 0
        g.escolhas = list(c.get("escolhas", ()))
        s = store
        s.player_name, s.chosen_job = "Alex", c.get("rota", "saude")
        s.im_semana_atual, s.im_bloco_atual, s.im_local = c["semana"], c.get("bloco", "principal"), c["poi"]
        s.joice_conhecida, s.joice_convite_casa, s.joice_encontros = c.get("conhecida", True), c["poi"] == "joice_casa", {}
        s.favores_aceitos, s.favores_dados, s.favores_itens = {}, {}, {}
        for cid in s.AMIGOS_DATA:
            setattr(s, "contato_" + cid, True)
        s.set_time(c.get("hora", 15), 0)
        exec(c.get("antes", ""), s.__dict__)
        s.hud_avisos_limpar()
        s.im_mostrar_local({"poi": c["poi"]})
        s.cg_retirar()
        return True

    def cena():
        return g.cenas[g.n]

    def _foto(sufixo=""):
        g.foto += 1
        nome = "%s-%02d%s.png" % (cena()["id"], g.foto, sufixo)
        with open(os.path.join(os.environ["RW_G1_DIR"], nome), "wb") as f:
            f.write(renpy.screenshot_to_bytes(None))

    def _quadro():
        """Um quadro pequeno a cada 0,1 s, para o webp animado (RW_G1_ANIMA)."""
        if time.time() - g.tq < 0.1:
            return
        g.tq = time.time()
        g.nq += 1
        with open(os.path.join(os.environ["RW_G1_DIR"], "%s__%04d.png" % (cena()["id"], g.nq)), "wb") as f:
            f.write(renpy.screenshot_to_bytes((960, 540)))

    def _tique():
        if renpy.context()._menu and not renpy.get_screen("main_menu"):
            return
        if ANIMA and 0 <= g.n < len(g.cenas):
            _quadro()
        if renpy.get_screen("main_menu"):
            if not g.livre:
                g.livre = True
                store._preferences.text_cps = 0
                store._preferences.transitions = int(os.environ.get("RW_G1_TRANSICOES", "2"))
                store.persistent.vida_movimento = True
                store.persistent.texto_maior = bool(os.environ.get("RW_G1_TEXTO_MAIOR"))
                renpy.set_physical_size((1920, 1080))
                renpy.run(store.Start("g1cap_inicio"))
            return
        if g.n < 0 or g.n >= len(g.cenas):
            return
        # Cada fala, menu ou tela conta uma vez; o relógio recomeça quando muda.
        telas = tuple(t for t in ("choice", "say", "favor_folha", "mostra_mesa_cartoes", "campus_mesa_montagem", "prova_mesa", "prova_questao", "joice_caderno", "universidade_aula", "input") if renpy.get_screen(t))
        if not telas:
            # Tela sem retorno conhecido: depois de um tempo, fotografa e segue.
            telas = ("outra",)
        agora = (telas, getattr(store, "_last_say_what", None), len(g.escolhas), g.foto)
        if agora != g.dito:
            g.dito, g.t0 = agora, time.time()
            return
        espera = 6.0 if telas == ("outra",) else 2.4 if ANIMA else cena().get("espera", 0.9)
        if time.time() - g.t0 < (espera + 1.8 if g.foto == 0 else espera):
            return
        if not ANIMA:
            _foto()
        g.dito = None
        valor = True
        if "choice" in telas:
            itens = renpy.get_screen("choice").scope["items"]
            alvo = next((i for e in g.escolhas for i in itens if e in str(i.caption)), itens[0])
            g.escolhas = [e for e in g.escolhas if e not in str(alvo.caption)]
            valor = alvo.action()
        elif "universidade_aula" in telas:
            valor = "adiada"
        elif telas[-1] not in ("say", "joice_caderno", "outra"):
            escopo = renpy.get_screen(telas[-1]).scope
            opcoes = [o[0] for o in escopo.get("opcoes", ())]
            valor = next((e for e in g.escolhas if e in opcoes), opcoes[0] if opcoes else False)
            if "campus_mesa_montagem" in telas:
                valor = tuple(escopo["ordem"])
        renpy.end_interaction(valor)

    if os.environ.get("RW_G1_DIR"):
        with open(os.environ["RW_G1_ROTEIRO"], encoding="utf-8") as f:
            g.cenas = json.load(f)
        store.config.periodic_callbacks.append(_tique)

label g1cap_inicio:
    while g1cap.prepara():
        call expression g1cap.cena()["chamar"] pass (*g1cap.cena().get("args", [])) from _g1cap_cena
        $ cam25_sai(0)
        hide screen informacoes_mostra
    $ renpy.quit()
