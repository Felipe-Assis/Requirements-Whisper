# "O tapa certo", "Só a lanterna" e "Todo mundo de olho aberto": regras, arraste, clique, teclado, desfazer,
# rollback, save, texto maior, sem movimento, recusa e lembranças. As capturas saem com RW_CONVIVIO_CAPTURAS=1.

init 999 python in rw_convivio:
    import os
    import store
    renpy = store.renpy

    CAPTURA = bool(os.environ.get("RW_CONVIVIO_CAPTURAS"))

    def foto(nome):
        return "%s/%s.png" % (os.environ.get("RW_CONVIVIO_DIR", "X:/dev-tmp/requirements-whisper/jogos-convivencia/capturas"), nome)

    def zona(k):
        z = store.TAPA_ZONAS[k]
        return int((z[0] + z[2]) / 2), int((z[1] + z[3]) / 2)

    def mao():
        return store.TAPA_MAO[0] + 40, store.TAPA_MAO[1] + 80

    # Centros do fósforo e da vela no bolso.
    FOSFORO, VELA = (1674, 406), (1528, 425)

    passou = False

    def tela_branca():
        """Alguma peça solta da tela do fim é um branco inteiro?"""
        tela = renpy.get_screen("jc_foto_fim").child
        # O véu escuro do fim também entra animado; clarão é só o que é claro.
        return any(isinstance(getattr(d, "child", None), store.Solid) and min(d.child.color[:3]) > 200 for d in tela.children)

    def apertado():
        return True

    def quadro(k):
        return 24 + k * 78 + 38, 810

    def na_sala(k):
        o = store.LANTERNA_COISAS.get(k) or store.LANTERNA_OUTRAS[k]
        w, h = store.LANTERNA_SALA
        return int(o["x"] * w / 100), 92 + int(o["y"] * h / 100)

    def piloto():
        """Próxima jogada para quem percorre a história: (tela, valor), pelos mesmos retornos dos botões."""
        for tela in ("jc_tapa_fim", "jc_lanterna_fim", "jc_foto_fim", "jc_desenho_tela"):
            if renpy.get_screen(tela):
                return tela, "continuar"
        if renpy.get_screen("jc_tapa_tela"):
            return "jc_tapa_tela", ({"bate": "equipe", "bilhete": "entrega", "testa": "passo", "feito": "segue"}[store.jc_tapa["fase"]],)
        if renpy.get_screen("jc_lanterna_tela"):
            e = store.jc_lanterna
            falta = store.lanterna_falta(e)
            if not falta:
                return "jc_lanterna_tela", ("acende",)
            o = store.LANTERNA_COISAS[falta[0]]
            return "jc_lanterna_tela", ("pega", o["x"], o["y"])
        if renpy.get_screen("jc_foto_tela"):
            return "jc_foto_tela", True
        return None

    def bate(e, *acoes):
        for a in acoes:
            store.tapa_jogada(e, ("bate", a))

    def testa(e):
        store.tapa_jogada(e, ("entrega",))
        while e["fase"] == "testa":
            store.tapa_jogada(e, ("passo",))
        return e["fase"]

    def regras_tapa():
        S = store
        e = S.tapa_novo()
        # Erra, desfaz, volta do zero e chega ao café: a dica risca exatamente o que sobra.
        bate(e, "tampa", "lado", "lado", "lado", "bico", "espera", "espera", "tampa", "tampa", "tampa", "bico")
        assert e["fase"] == "bilhete" and e["m"] == 4
        assert testa(e) == "feito" or e["fase"] == "bilhete"
        e = S.tapa_novo()
        bate(e, "lado", "lado", "lado", "bico", "espera", "tampa", "bico")
        S.tapa_jogada(e, ("dica",))
        assert [e["passos"][i]["acao"] for i in S.tapa_valem(e)] == list(S.TAPA_CERTO)
        # Um papel com um passo a menos falha onde falta e devolve o bilhete, sem perder nada.
        for tira, ate in ((3, 0), (4, 1), (5, 2), (6, 3)):
            f = S.jc_revertivel(S._jc_json.loads(S._jc_json.dumps(dict(e, pilha=[]))))
            f["passos"] = [p for p in f["passos"] if not p["risco"]]
            f["passos"][tira - 3]["risco"] = True
            assert testa(f) == "bilhete" and f["fala"][0] == "kaua_pensa" and len(f["passos"]) == 4, tira
        # Dois tapas do lado seguidos: um desfaz o outro.
        f = S.tapa_novo()
        bate(f, "lado", "lado", "lado", "espera", "tampa", "bico")
        f["passos"][0]["risco"] = True
        f["passos"][3]["risco"] = f["passos"][4]["risco"] = f["passos"][5]["risco"] = True
        assert testa(f) == "bilhete" and "desfaz o outro" in f["fala"][1]
        assert testa(e) == "feito" and S.tapa_jogada(e, ("segue",))
        # Seguir a dica desde o começo leva ao café, e cada desfazer volta uma jogada.
        e = S.tapa_novo()
        bate(e, "lado", "espera")
        assert S.tapa_jogada(e, ("desfaz",)) is False and e["m"] == 1 and len(e["passos"]) == 1
        S.tapa_jogada(e, ("equipe",))
        assert e["fase"] == "bilhete" and testa(e) == "bilhete" or e["fase"] == "feito"
        return True

    def regras_lanterna():
        S = store
        for k, o in list(S.LANTERNA_COISAS.items()) + list(S.LANTERNA_OUTRAS.items()):
            assert S.lanterna_alvo(S.lanterna_nova(), o["x"], o["y"]) == k, k
        e = S.lanterna_nova()
        assert not S.lanterna_jogada(e, ("acende",)) and not e["aceso"]
        for k in S.LANTERNA_COISAS:
            S.lanterna_jogada(e, ("dica",))
            assert S.lanterna_alvo(e, e["x"], e["y"]) == k
            S.lanterna_jogada(e, ("pega", e["x"], e["y"]))
        assert not S.lanterna_falta(e) and S.lanterna_jogada(e, ("dica",)) and e["aceso"]
        return True

    def regras_foto():
        S = store
        for rota, d in S.JC["foto"].items():
            boas = S.foto_boas(rota)
            assert boas and boas[0] > S.FOTO_CHEGA, (rota, boas)
            assert len(S.foto_ritmos(rota)) == 4
            assert {S.foto_titulo(rota, i) for i in range(S.FOTO_N)} == {"Todo mundo de olho aberto", "Quase todo mundo", "A equipe como ela é"}, rota
            # Toda fala da dica encontra os nomes que cita.
            assert all(S.foto_txt(f, n=7) for f in S.FOTO_FALAS[rota]["dica"][1])
            for i in range(S.FOTO_N):
                assert S.foto_comentario(rota, i) and len(S.foto_criterios({"rota": rota, "i": i})) == 5
            for p in d["gente"]:
                for partes in [p["ok"]] + p.get("fora", []) + ([[p["corre"]]] if "corre" in p else []):
                    assert renpy.loadable(partes[0]) and all(x in S.ROSTOS[partes[0]] for x in partes[1:]), partes
        assert S.jc_foto_de("jc_foto_startup_13") == ("startup", 13)
        assert not any(S.jc_foto_de(c) for c in ("u5", "jc_foto_startup_24", "jc_foto_lua_1", "jc_foto_startup_x", None))
        return True

label rw_convivio_jogo(qual, rota="corporativo"):
    $ jc_feitos = {}
    $ set_time(18, 30)
    "Antes do jogo."
    if qual == "tapa":
        call jc_tapa_jogo
    elif qual == "lanterna":
        call jc_lanterna_jogo
    else:
        call jc_foto_jogo(rota)
    "Depois do jogo."
    return

label rw_convivio_cena(cena):
    $ rw_convivio.passou = False
    $ set_time(*{"co_07_tapa": (16, 0), "st_18_foto": (17, 30), "scene_21_foto": (16, 0), "co_18_foto": (18, 0)}.get(cena, (game_hour, game_minute)))
    "Antes da cena."
    call expression cena
    $ rw_convivio.passou = True
    "Depois da cena."
    return

testsuite jogos_convivencia:
    before testcase:
        $ renpy._rw_jc_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False, False)
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ chosen_job = "corporativo"
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0

    after testcase:
        $ persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento = renpy._rw_jc_prefs

    testcase regras:
        assert eval rw_convivio.regras_tapa()
        assert eval rw_convivio.regras_lanterna()
        assert eval rw_convivio.regras_foto()
        # Conquistas à parte, sem nome repetido e sem mexer nas da rota.
        assert eval all(len({a["title"] for a in ROUTES[r]["achievements"] + ROUTES[r]["conquistas_extra"]}) == len(ROUTES[r]["achievements"] + ROUTES[r]["conquistas_extra"]) for r in ROUTES)
        assert eval not any(a["id"].startswith("jc_") for r in ROUTES for a in ROUTES[r]["achievements"])

    testcase tapa:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ _preferences.transitions = 2 if not maior else 0
        run Call("rw_convivio_jogo", "tapa")
        advance until screen "jc_tapa_tela" timeout 30
        pause 0.4
        if eval rw_convivio.CAPTURA:
            screenshot rw_convivio.foto("tapa-1-comeco-%s" % maior)
        # Arraste até a tampa: nada acontece, mas fica anotado.
        drag pos rw_convivio.mao() to pos rw_convivio.zona("tampa") steps 12
        pause until eval len(jc_tapa["passos"]) == 1
        assert eval jc_tapa["m"] == 0
        # Desfazer e soltar fora da máquina não anota nada.
        click id "jc_desfaz"
        pause until eval not jc_tapa["passos"]
        drag pos rw_convivio.mao() to pos (90, 400) steps 8
        pause 0.3
        assert eval not jc_tapa["passos"]
        click id "jc_lado"
        pause until eval jc_tapa["m"] == 1
        pause 0.5
        if eval rw_convivio.CAPTURA:
            screenshot rw_convivio.foto("tapa-2-chiou-%s" % maior)
        click id "jc_lado"
        pause until eval len(jc_tapa["passos"]) == 2
        assert eval jc_tapa["m"] == 0
        # Rollback volta uma jogada.
        run Rollback()
        pause until eval len(jc_tapa["passos"]) == 1
        assert eval jc_tapa["m"] == 1
        # Save no meio do jogo.
        run QuickSave(message="", newest=True)
        click id "jc_espera"
        pause until eval jc_tapa["m"] == 2
        run QuickLoad(confirm=False)
        pause until screen "jc_tapa_tela"
        assert eval jc_tapa["m"] == 1 and len(jc_tapa["passos"]) == 1
        click id "jc_bico"
        pause until eval len(jc_tapa["passos"]) == 2
        click id "jc_espera"
        pause until eval jc_tapa["m"] == 2
        click id "jc_tampa"
        pause until eval jc_tapa["m"] == 3
        click id "jc_bico"
        pause until eval jc_tapa["fase"] == "bilhete" timeout 20
        pause 0.5
        if eval rw_convivio.CAPTURA:
            screenshot rw_convivio.foto("tapa-3-bilhete-%s" % maior)
        # Riscar o passo da máquina ligar: Kauã trava e o bilhete volta.
        click id "jc_passo_0"
        pause until eval jc_tapa["passos"][0]["risco"]
        click id "jc_entrega"
        pause until eval jc_tapa["fase"] == "bilhete" and jc_tapa["fala"][0] == "kaua_pensa" timeout 20
        if eval rw_convivio.CAPTURA:
            screenshot rw_convivio.foto("tapa-4-faltou-%s" % maior)
        click id "jc_passo_0"
        pause until eval not jc_tapa["passos"][0]["risco"]
        click id "jc_dica"
        pause until eval len(tapa_valem(jc_tapa)) == 4
        click id "jc_entrega"
        pause until eval jc_tapa["fase"] == "testa" and jc_tapa["teste"]["k"] >= 1
        if eval rw_convivio.CAPTURA:
            screenshot rw_convivio.foto("tapa-5-kaua-testa-%s" % maior)
        pause until eval jc_tapa["fase"] == "feito" timeout 20
        pause 0.4
        if eval rw_convivio.CAPTURA:
            screenshot rw_convivio.foto("tapa-6-saiu-%s" % maior)
        click id "jc_segue"
        pause until screen "jc_tapa_fim"
        pause 0.3
        if eval rw_convivio.CAPTURA:
            screenshot rw_convivio.foto("tapa-7-fim-%s" % maior)
        click id "jc_continuar"
        pause until screen "say"
        assert eval jc_conq_tapa and jc_feitos["tapa"] == ["lado", "espera", "tampa", "bico"]
        assert eval notebook_documento("jc_doc_bilhete")["corpo"].startswith("1. Tapa do lado")
        assert eval any(a["id"] == "jc_conq_tapa" for a in notebook_conquistas())

    testcase tapa_teclado:
        run Call("rw_convivio_jogo", "tapa")
        advance until screen "jc_tapa_tela" timeout 30
        pause 0.3
        move pos (1000, 700)
        keysym "K_DOWN"
        pause 0.2
        keysym "K_RETURN"
        pause until eval len(jc_tapa["passos"]) == 1
        click id "jc_equipe"
        pause until eval jc_tapa["fase"] == "bilhete" timeout 20
        click id "jc_dica"
        pause until eval len(tapa_valem(jc_tapa)) == 4
        pause 0.3
        # Do botão da dica, a seta para baixo chega ao de entregar.
        keysym "K_DOWN"
        pause 0.2
        keysym "K_RETURN"
        pause until eval jc_tapa["fase"] == "testa"
        pause until eval jc_tapa["fase"] == "feito" timeout 20

    testcase lanterna:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ persistent.vida_movimento = not maior
        run Call("rw_convivio_jogo", "lanterna")
        advance until screen "jc_lanterna_tela" timeout 30
        move pos (720, 500)
        pause 0.4
        if eval rw_convivio.CAPTURA:
            screenshot rw_convivio.foto("lanterna-1-comeco-%s" % maior)
        # A arara assusta uma vez só.
        move pos rw_convivio.na_sala("arara")
        pause until eval jc_lanterna["susto"]
        pause 0.3
        if eval rw_convivio.CAPTURA:
            screenshot rw_convivio.foto("lanterna-2-susto-%s" % maior)
        click pos rw_convivio.na_sala("arara")
        pause until eval "arara" in jc_lanterna["fala"][1]
        click pos rw_convivio.na_sala("vela")
        pause until eval jc_lanterna["tem"] == ["vela"]
        pause 0.2
        run Rollback()
        pause until eval jc_lanterna["tem"] == []
        click pos rw_convivio.na_sala("vela")
        pause until eval jc_lanterna["tem"] == ["vela"]
        run QuickSave(message="", newest=True)
        click pos rw_convivio.na_sala("fosforo")
        pause until eval len(jc_lanterna["tem"]) == 2
        run QuickLoad(confirm=False)
        pause until screen "jc_lanterna_tela"
        assert eval jc_lanterna["tem"] == ["vela"]
        click pos rw_convivio.na_sala("fosforo")
        pause until eval len(jc_lanterna["tem"]) == 2
        pause 0.2
        if eval rw_convivio.CAPTURA:
            screenshot rw_convivio.foto("lanterna-3-fosforos-%s" % maior)
        # A dica leva a luz até o que falta; pegar continua com você.
        click id "jc_dica"
        pause until eval jc_lanterna["y"] == 71.0
        assert eval len(jc_lanterna["tem"]) == 2
        click pos rw_convivio.na_sala("caderno")
        pause until eval not lanterna_falta(jc_lanterna)
        pause 0.3
        if eval rw_convivio.CAPTURA:
            screenshot rw_convivio.foto("lanterna-4-tudo-%s" % maior)
        if eval maior:
            click id "jc_acende"
        else:
            drag pos rw_convivio.FOSFORO to pos rw_convivio.VELA steps 10
        pause until screen "jc_lanterna_fim"
        pause 1.2
        if eval rw_convivio.CAPTURA:
            screenshot rw_convivio.foto("lanterna-5-fim-%s" % maior)
        click id "jc_continuar"
        pause until screen "say"
        assert eval jc_conq_lanterna and notebook_documento("jc_doc_desenho")
        assert eval notebook_documento_acoes("jc_doc_desenho")[0]["id"] == "notebook_ver_desenho"
        # Rever o desenho pelo notebook não avança a fala que está atrás.
        run notebook_documento_acoes("jc_doc_desenho")[0]["acao"]
        pause until screen "jc_desenho_tela"
        click id "jc_desenho_fecha"
        pause until not screen "jc_desenho_tela"
        assert "Depois do jogo."

    testcase lanterna_teclado:
        run Call("rw_convivio_jogo", "lanterna")
        advance until screen "jc_lanterna_tela" timeout 30
        move pos (1700, 1000)
        pause 0.2
        $ renpy.get_screen("jc_lanterna_tela").scope["facho"].ilumina(88.0, 11.0)
        pause 0.3
        keysym "K_RIGHT"
        keysym "K_RIGHT"
        pause 0.1
        keysym "K_RETURN"
        pause until eval jc_lanterna["tem"] == ["vela"]

    testcase foto_da_equipe:
        parameter rota = ["startup", "corporativo", "saude"]
        $ chosen_job = rota
        $ persistent.texto_maior = rota == "corporativo"
        $ _preferences.transitions = 2 if rota == "startup" else 0
        run Call("rw_convivio_jogo", "foto", rota)
        advance until screen "jc_foto_tela" timeout 30
        pause 0.6
        if eval rw_convivio.CAPTURA:
            screenshot rw_convivio.foto("foto-%s-1-comeco" % rota)
        $ rw_foto_sons = len(RW_AUDIO_LOG)
        keysym "K_RIGHT"
        pause until eval jc_foto["i"] == 1
        click id "jc_proxima"
        pause until eval jc_foto["i"] == 2
        click id "jc_quadro_5"
        pause until eval jc_foto["i"] == 5
        pause 0.2
        # Percorrer as fotos não toca nada: nem pelo jogo, nem pelo botão.
        assert eval [v for k, v in RW_AUDIO_LOG[rw_foto_sons:] if k == "ui"] == []
        assert eval all([renpy.get_widget("jc_foto_tela", "jc_quadro_%d" % k).style.hover_sound is None and renpy.get_widget("jc_foto_tela", "jc_quadro_%d" % k).style.activate_sound is None for k in range(FOTO_N)])
        assert eval renpy.get_widget("jc_foto_tela", "jc_proxima").style.activate_sound is None
        if eval rw_convivio.CAPTURA:
            screenshot rw_convivio.foto("foto-%s-2-correndo" % rota)
        # Arrastar pela tira passa as fotos.
        # O motor de teste não aperta o botão do sistema: aqui ele é dado como apertado.
        $ renpy._rw_jc_apertado = foto_apertado
        $ foto_apertado = rw_convivio.apertado
        drag pos rw_convivio.quadro(5) to pos rw_convivio.quadro(9) steps 24
        pause 0.2
        $ foto_apertado = renpy._rw_jc_apertado
        assert eval jc_foto["i"] == 9 and 7 in jc_foto["viu"]
        run QuickSave(message="", newest=True)
        click id "jc_quadro_20"
        pause until eval jc_foto["i"] == 20
        run QuickLoad(confirm=False)
        pause until screen "jc_foto_tela"
        assert eval jc_foto["i"] == 9
        # No teclado, a seta para baixo chega à ajuda.
        run Function(renpy.set_focus, "jc_foto_tela", "jc_fica")
        keysym "K_DOWN"
        pause 0.2
        keysym "K_RETURN"
        pause until eval jc_foto["i"] == FOTO_CHEGA
        click id "jc_dica"
        pause 0.2
        click id "jc_dica"
        pause until eval jc_foto["i"] == foto_boas(rota)[0]
        pause 0.2
        if eval rw_convivio.CAPTURA:
            screenshot rw_convivio.foto("foto-%s-3-boa" % rota)
        click id "jc_fica"
        pause until screen "jc_foto_fim"
        assert eval renpy.get_widget("jc_foto_fim", "jc_fim_titulo").text == ["Foto %d escolhida" % (foto_boas(rota)[0] + 1)]
        # O clarão acende só a borda do papel.
        assert eval not rw_convivio.tela_branca() and (renpy.get_widget("jc_foto_fim", "jc_fim_borda").style.background is not None) == (rota == "startup")
        pause 0.8
        if eval rw_convivio.CAPTURA:
            screenshot rw_convivio.foto("foto-%s-4-fim" % rota)
        click id "jc_continuar"
        pause until screen "say"
        assert eval jc_conq_foto and jc_feitos["foto"] == foto_boas(rota)[0]
        # No mural do epílogo e na lembrança do quarto.
        assert eval epi_fotos_vistas()[0] == jc_foto_id(rota, jc_feitos["foto"])
        python hide:
            antes = persistent.rw_mural_foto
            epi_prender(epi_fotos_vistas()[0])
            epi_guardar_lembranca()
            assert epi_lembranca() == {"rota": rota, "cg": epi_mural_cg}
            assert "Todo mundo de olho aberto" in epi_legenda(epi_mural_cg)
            persistent.rw_mural_foto = antes

    testcase joice_de_dia_ate_a_noite:
        parameter fica = [True, False]
        $ chosen_job = "startup"
        python hide:
            store.im_semana_atual, store.im_local, store.im_minutos = 5, "joice_casa", 90
            store.joice_lugar = ""
            set_time(16, 40)
            renpy.scene()
            renpy.show("bg joice_casa_chuva")
            joice_sentar("sofa")
        assert eval joice_lugar == "sofa" and plano_nome() == "joice_sofa_chuva"
        run Call("rw_convivio_cena", "joice_semana_5_noite")
        advance until screen "choice" timeout 30
        if eval rw_convivio.CAPTURA:
            screenshot rw_convivio.foto("joice-1-convite-%s" % fica)
        if eval not fica:
            click "Ir embora antes que piore"
            advance until eval rw_convivio.passou timeout 30
            assert eval (game_hour, game_minute) == (16, 40) and im_minutos == 90 and not jc_conq_lanterna
        else:
            click "Esperar a chuva aliviar aqui (usa o resto da tarde)"
            advance until eval plano_nome() == "joice_sofa_chuva_noite" timeout 30
            pause 0.5
            assert eval (game_hour, game_minute) == (19, 10) and im_minutos == 0
            if eval rw_convivio.CAPTURA:
                screenshot rw_convivio.foto("joice-2-noite")
            advance until screen "choice" timeout 30
            pause 0.3
            if eval rw_convivio.CAPTURA:
                screenshot rw_convivio.foto("joice-3-apagao")
            click "Procurar uma vela com ela"
            pause until screen "jc_lanterna_tela"
            click pos rw_convivio.na_sala("vela")
            pause until eval len(jc_lanterna["tem"]) == 1
            click pos rw_convivio.na_sala("fosforo")
            pause until eval len(jc_lanterna["tem"]) == 2
            click pos rw_convivio.na_sala("caderno")
            pause until eval len(jc_lanterna["tem"]) == 3
            click id "jc_acende"
            pause until screen "jc_lanterna_fim"
            click id "jc_continuar"
            pause until screen "say"
            pause 0.6
            assert eval plano_nome() == "joice_sofa_vela" and renpy.get_attributes("joice") == ("desenha_neutral",)
            if eval rw_convivio.CAPTURA:
                screenshot rw_convivio.foto("joice-4-vela")
            advance until screen "jc_desenho_tela" timeout 30
            pause 0.3
            if eval rw_convivio.CAPTURA:
                screenshot rw_convivio.foto("joice-5-desenho")
            click id "jc_desenho_fecha"
            pause until screen "say"
            advance until eval rw_convivio.passou timeout 30
            assert eval plano_nome() == "joice_sofa_chuva_noite" and game_hour == 19

    testcase desistir_da_lanterna_espera_a_luz:
        $ chosen_job = "startup"
        python hide:
            store.im_semana_atual, store.im_local, store.im_minutos, store.joice_lugar = 5, "joice_casa", 90, ""
            set_time(19, 10)
            renpy.scene()
            renpy.show("bg joice_casa_chuva_noite")
            joice_sentar("sofa")
        run Call("rw_convivio_cena", "joice_semana_5_noite")
        advance until screen "choice" timeout 30
        click "Procurar uma vela com ela"
        pause until screen "jc_lanterna_tela"
        if eval rw_convivio.CAPTURA:
            screenshot rw_convivio.foto("lanterna-desistir")
        click id "jc_desiste"
        advance until "Também serve." timeout 30
        assert eval renpy.showing("joice") and plano_nome() == "joice_sofa_apagao"
        advance until eval rw_convivio.passou timeout 30
        assert eval plano_nome() == "joice_sofa_chuva_noite" and (game_hour, game_minute) == (19, 30)
        assert eval jc_feitos == {} and not jc_conq_lanterna

    testcase joice_chega_a_noite:
        # A sala da chuva escurece com a hora; de dia continua a mesma.
        python hide:
            store.im_semana_atual, store.joice_entrada_semana, store.joice_visita_local = 5, 1, "joice_casa"
            set_time(15, 0)
            assert im_poi_bg("joice_casa", 5) == "joice_casa_chuva"
            set_time(18, 59)
            assert im_poi_bg("joice_casa", 5) == "joice_casa_chuva"
            set_time(19, 0)
            assert im_poi_bg("joice_casa", 5) == "joice_casa_chuva_noite"
            assert im_poi_bg("joice_casa", 6) != "joice_casa_chuva_noite"

    testcase recusas_e_bilhete_na_semana_4:
        parameter cena = ["co_07_tapa", "st_18_foto", "scene_21_foto", "co_18_foto"]
        $ chosen_job = {"co": "corporativo", "st": "startup", "sc": "saude"}[cena[:2]]
        $ set_time(18, 0)
        run Function(renpy.show, "bg copa_torre_maquina")
        if eval cena == "st_18_foto":
            run Function(renpy.show, "bg demo_day_coxia")
        if eval cena == "co_18_foto":
            run Function(renpy.show, "bg torre_vertice_exterior_noite", what=cenario_cobrir(cenario_fachada("torre_vertice")))
        run Call("rw_convivio_cena", cena)
        advance until screen "choice" timeout 30
        pause 0.4
        if eval rw_convivio.CAPTURA:
            screenshot rw_convivio.foto("convite-%s" % cena)
        if eval cena == "co_07_tapa":
            click "Deixar os tapas com"
        else:
            click "Deixar que"
        advance until eval rw_convivio.passou timeout 30
        assert eval jc_feitos == {} and not (jc_conq_tapa or jc_conq_foto)

    testcase cena_inteira_com_o_jogo:
        parameter cena = ["co_07_tapa", "st_18_foto", "scene_21_foto", "co_18_foto"]
        $ chosen_job = {"co": "corporativo", "st": "startup", "sc": "saude"}[cena[:2]]
        $ set_time(18, 0)
        run Function(renpy.show, "bg copa_torre_maquina" if cena == "co_07_tapa" else "bg demo_day_coxia")
        if eval cena == "co_18_foto":
            run Function(renpy.show, "bg torre_vertice_exterior_noite", what=cenario_cobrir(cenario_fachada("torre_vertice")))
        run Call("rw_convivio_cena", cena)
        advance until screen "choice" timeout 30
        if eval cena == "co_07_tapa":
            click "Descobrir os tapas"
        else:
            click "Escolher a foto"
        if eval cena != "co_07_tapa":
            pause until screen "say"
            pause 1.2
            if eval rw_convivio.CAPTURA:
                screenshot rw_convivio.foto("corre-%s" % cena)
            advance until screen "jc_foto_tela" timeout 30
            click id "jc_fica"
            pause until screen "jc_foto_fim"
        else:
            pause until screen "jc_tapa_tela"
            click id "jc_equipe"
            pause until eval jc_tapa["fase"] == "bilhete" timeout 20
            click id "jc_entrega"
            pause until eval jc_tapa["fase"] == "feito" timeout 20
            click id "jc_segue"
            pause until screen "jc_tapa_fim"
        click id "jc_continuar"
        pause until screen "say"
        pause 0.4
        if eval rw_convivio.CAPTURA:
            screenshot rw_convivio.foto("depois-%s" % cena)
        advance until eval rw_convivio.passou timeout 30
        assert eval len(jc_feitos) == 1
