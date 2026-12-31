init 999 python in rw_voltas:
    import store
    rua = "favor_ladeira_largo"

    def preparar(semana, visitas=(), retorno=4, sala=3):
        store.im_iniciar(sala)
        store.favor_iniciar("robo")
        store.favor_retornar("robo", "preparar")
        store.im_iniciar(retorno)
        store.favor_retornar("robo", "retorno")
        store.favor_concluir("robo", "jogou")
        store.im_iniciar(semana)
        store.im_local = "favor_pontes_entrada"
        store.im_minutos = 150
        store.set_time(14, 0)
        store.favor_escolher("robo", "voltas_largo", list(visitas))

    def opcao():
        return store.rw_ld.opcao(rua, store.im_semana_atual)

    def historico():
        return store.favor_estado("robo")["escolhas"].get("voltas_largo", [])

    def foto(nome, maior):
        caminho = store.rw_robo.foto(nome + ("_maior" if maior else ""))
        with open(caminho, "wb") as arquivo:
            arquivo.write(store.renpy.screenshot_to_bytes((1280, 720)))

    def percurso(sala, retorno, semanas):
        preparar(retorno, retorno=retorno, sala=sala)
        for semana, esperada in zip(range(5, 9), semanas):
            store.im_semana_atual = semana
            store.rw_ld.igual(esperada, store.ladeira_proxima_volta())
            if esperada:
                entrada = {"semana": semana, "volta": esperada}
                store.favor_escolher("robo", "voltas_largo", historico() + [entrada])
                assert store.ladeira_proxima_volta() is None
        return True

    def compromisso():
        original = store.convivencia_agenda
        try:
            store.convivencia_agenda = lambda: {"aline_galeria": store.CONVIVENCIA_ENCONTROS["aline_galeria"]}
            assert not store.ladeira_com_aline() and not store.ladeira_pombo_pode()
            assert "ocupada" in opcao()["aviso"]
        finally:
            store.convivencia_agenda = original
        return True

    def anteriores(volta, a, b):
        return [{"semana":5, "volta":1, "conta":("tampas", "bolas")[a]},
                {"semana":6, "volta":2, "gol":("toca", "inteira")[a], "placar":("pontos", "seguidas")[b]},
                {"semana":7, "volta":3, "pista":("recuo", "dupla")[a], "pombo":("tirar", "perto")[b]}][:volta-1]

label rw_voltas_desafio:
    call ladeira_desafio
    $ rw_ld.desligar()
    $ rw_ld_fim = True
    "Fim do desafio de teste."
    return

testsuite evo_voltas:
    setup:
        $ renpy._rw_voltas_tamanho = renpy.get_physical_size()
        if eval rw_robo.PASTA:
            $ renpy.set_physical_size((1280, 720))

    teardown:
        if eval rw_robo.PASTA:
            $ renpy.set_physical_size(renpy._rw_voltas_tamanho)

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False, False)
        run Hide("quarto_ambiente")
        $ renpy._rw_voltas_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
        $ player_name = "Ana"
        $ chosen_job = "startup"
        $ joice_conhecida, contato_joice, joice_intro_vista = True, True, True
        $ joice_entrada_semana = 1
        $ rw_player_reward_offered = True
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0
        $ rw_ld_fim = False

    after testcase:
        $ rw_ld.desligar()
        $ hud_avisos_limpar()
        if eval hasattr(renpy, "_rw_voltas_ingles"):
            $ renpy.game.script.translator.strings["english"].translations = renpy._rw_voltas_ingles
            $ del renpy._rw_voltas_ingles
            run Language(None)
        python hide:
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._rw_voltas_prefs

    testcase quadro_em_ingles:
        python hide:
            ingles = renpy.game.script.translator.strings["english"]
            renpy._rw_voltas_ingles = ingles.translations
            ingles.translations = ingles.translations.copy()
            ingles.translations["Pula uma vez e bate três palmas. Palmas dadas: {n}."] = "Jump once and clap three times. Claps: {n}."
            ingles.translations["Repete três vezes: pula, bate uma palma e marca. Pares feitos: {n}."] = "Repeat three times. Pairs: {n}."
        run Language("english")
        assert eval ladeira_jogada("pulo", None, 3)[1] == "Jump once and clap three times. Claps: 2."
        assert eval ladeira_jogada("pulo", "bolas", 6)[1] == "Repeat three times. Pairs: 2."

    testcase semanas:
        parameter (sala, retorno, tabela) = [(3,4,(1,2,3,4)), (4,5,(None,1,2,4)), (5,6,(None,None,1,4)), (6,7,(None,None,None,1)), (7,8,(None,None,None,1)), (8,8,(None,None,None,1)), (3,6,(None,None,1,4))]
        assert eval not ladeira_proxima_volta()
        assert eval rw_voltas.percurso(sala, retorno, tabela)

    testcase mural:
        $ rw_voltas.preparar(5)
        $ contato_favor_bento = True
        $ jogos_recorde = {"pombo": 11}
        assert eval rw_ld.igual("Brincar no largo · Três de quê?", rw_voltas.opcao()["rotulo"])
        assert eval ladeira_pombo_pode() and "favor_aline" in favor_locais(5)
        assert eval rw_voltas.compromisso()
        $ rw_ld.ligar(("O Pingo fez", "Vou brincar!"))
        run Jump("rw_ld_passeio")
        pause until eval rw_ld_fim timeout 60
        assert eval ladeira_pombo_falado and rw_ld.ouviu("Ele vai querer revanche")
        assert eval ladeira_encontros.get("favor_ademar") == 5 and rw_ld.ouviu("última vez")
        assert eval not rw_ld.ouviu("que eu te desafio") and "jogo" not in rw_voltas.historico()[0]
        assert eval not _fetapa("robo", "continuidade") and rw_voltas.opcao()["feita"]
        assert eval foto_restricao is None and rw_ld.estado.fotos == {"pedido"}

    testcase horario:
        $ rw_voltas.preparar(5)
        $ im_local = "campus_sala"
        $ rw_custo = rw_voltas.opcao()
        assert eval rw_custo["minutos"] == 15 + rw_custo["min_desloc"] and rw_custo["min_desloc"] > 0 and rw_custo["energia"] == 0
        $ im_minutos = rw_custo["minutos"] - 1
        assert eval "Falta tempo" in rw_voltas.opcao()["motivo"] and "trajeto" in rw_voltas.opcao()["motivo"]
        $ im_minutos += 1
        $ set_time(*_im_hm(19 * 60 - rw_custo["min_desloc"]))
        assert eval "Brincar" not in rw_voltas.opcao()["rotulo"]
        $ set_time(*_im_hm(19 * 60 - 1 - rw_custo["min_desloc"]))
        assert eval "Brincar" in rw_voltas.opcao()["rotulo"]
        $ rw_ld.ligar(("Hoje eu só vim",))
        run Jump("rw_ld_passeio")
        pause until eval rw_ld_fim timeout 60
        assert eval rw_ld.ouviu("trocar de pé") and not rw_voltas.historico()
        assert eval not im_minutos and rw_voltas.opcao()["feita"] and "usado" in rw_voltas.opcao()["motivo"]

    testcase parar:
        parameter volta = [1, 4]
        $ rw_voltas.preparar(volta + 4, rw_voltas.anteriores(volta, 0, 0))
        $ rw_ld.ligar(para="chao")
        run Jump("rw_ld_passeio")
        pause until eval not rw_ld.estado.ativo and renpy.get_screen("ladeira_chao") timeout 60
        if eval volta == 1:
            click id "ld_seguir"
            pause until eval ld_passo == 1
        click id "ld_parar"
        pause until screen "say"
        $ rw_ld.estado.ativo = True
        pause until eval rw_ld_fim timeout 30
        assert eval rw_ld.ouviu("pedacinho de giz aqui") and foto_restricao is None
        assert eval rw_voltas.historico() == rw_voltas.anteriores(volta, 0, 0)
        assert eval rw_voltas.opcao()["feita"] and "usado" in rw_voltas.opcao()["motivo"]

    testcase brincadeiras:
        parameter (volta, a, b) = [(1,0,0),(1,1,0),(2,0,0),(2,1,1),(3,0,0),(3,0,1),(3,1,0),(3,1,1),(4,0,0),(4,0,1),(4,1,0),(4,1,1)]
        $ rw_voltas.preparar(volta+4, rw_voltas.anteriores(volta, a, b))
        $ persistent.texto_maior = bool(a)
        $ persistent.vida_movimento = not a
        if eval a:
            $ set_time(18, 0)
        $ rw_ld.ligar(("Vou parar por aqui", "bolas", "inteira", "seguidas", "dupla", "perto", "lugares") if a else ("Vou parar por aqui",), para="chao")
        run Jump("rw_ld_passeio")
        pause until eval not rw_ld.estado.ativo and renpy.get_screen("ladeira_chao") timeout 60
        assert eval foto_bloqueio() == "pedido"
        if eval rw_robo.PASTA and (a == b or volta == 1):
            $ hud_avisos_limpar()
            pause 0.3
            $ rw_voltas.foto("volta_%s" % volta, a)
        if eval volta == 1:
            assert eval renpy.get_widget("ladeira_chao", "ld_gesto_1").get_all_text() == "BATE PALMA ×3"
            click pos (5, 5)
            run Function(renpy.set_focus, "ladeira_chao", "ld_seguir")
            keysym "K_RETURN"
            pause until eval ld_passo == 1
            click id "ld_seguir"
            pause until eval ld_passo == 2
            click id "ld_seguir"
            pause until eval ld_passo == 3
            click id "ld_seguir"
            $ rw_ld.estado.para = "chao"
            $ rw_ld.estado.ativo = True
            pause until eval not rw_ld.estado.ativo and renpy.get_screen("ladeira_chao") and renpy.get_screen("ladeira_chao").scope["tipo"] == "conta"
            if eval rw_robo.PASTA:
                $ rw_voltas.foto("conta", a)
            if eval a:
                click id "ld_bolas"
            else:
                click id "ld_tampas"
            pause until eval renpy.get_screen("ladeira_chao") and renpy.get_screen("ladeira_chao").scope["tipo"] == "pulo"
            assert eval renpy.get_widget("ladeira_chao", "ld_gesto_1").get_all_text() == "BATE PALMA"
            assert eval renpy.get_widget("ladeira_chao", "ld_vezes").get_all_text() == "3 VEZES"
            if eval rw_robo.PASTA:
                $ rw_voltas.foto("pares", a)
        if eval volta in (2, 3) and a == b:
            if eval volta == 2:
                if eval a:
                    click id "ld_inteira"
                else:
                    click id "ld_toca"
            else:
                if eval a:
                    click id "ld_dupla"
                else:
                    click id "ld_recuo"
            $ rw_ld.estado.ativo = True
            pause until eval not rw_ld.estado.ativo and renpy.get_screen("ladeira_chao") and renpy.get_screen("ladeira_chao").scope["tipo"] in ("placar", "pombo") timeout 30
            if eval rw_robo.PASTA:
                $ rw_voltas.foto("placar" if volta == 2 else "pombo", a)
        $ rw_ld.estado.para = None
        $ rw_ld.estado.ativo = True
        pause until eval rw_ld_fim timeout 60
        assert eval rw_voltas.historico()[-1]["volta"] == volta and not robo_estado
        assert eval "jogo" not in rw_voltas.historico()[-1] and rw_ld.ouviu("pedacinho de giz aqui")
        assert eval rw_ld.ouviu("que eu te desafio") == (volta in (1,3)) and rw_ld.ouviu("Agora quem desafia") == (volta in (2,4))
        assert eval foto_restricao is None and rw_ld.estado.fotos == {"pedido"}
        if eval volta == 1:
            assert eval rw_ld.ouviu("risca uma bolinha") == bool(a) and rw_ld.ouviu("uma das três tampinhas") != bool(a)
        if eval volta == 2:
            assert eval rw_ld.ouviu("Agora eu não me perco") and rw_ld.ouviu("Fica 2.") == bool(a)
        if eval volta == 3:
            assert eval rw_ld.ouviu("tem que entrar toda") == bool(a) and rw_ld.ouviu("tava com sete") == bool(b)
        if eval volta == 4:
            assert eval rw_ld.ouviu("cabe uma mão") == bool(a) and rw_ld.ouviu("caixinha de giz") == bool(b)
            assert eval ("muda de lugar" in favor_historia_recordacao("robo")) == bool(a)
            assert eval ("trocam de mão" in favor_historia_recordacao("robo")) != bool(a)

    testcase ultima_semana:
        parameter anterior = [False, True]
        $ rw_voltas.preparar(8, rw_voltas.anteriores(2,0,0) if anterior else [], retorno=4 if anterior else 8)
        $ jogos_recorde = {"pombo": 10}
        $ contato_favor_bento = True
        $ rw_ld.ligar(("Vim brincar", "Vou parar por aqui"))
        run Jump("rw_ld_passeio")
        pause until eval rw_ld_fim timeout 60
        assert eval [v["volta"] for v in rw_voltas.historico()] == ([1,4] if anterior else [1])
        assert eval rw_ld.ouviu("O nome ocupa") == anterior and not rw_ld.ouviu("Ninguém bate mais")
        assert eval ladeira_pombo_falado and not rw_ld.ouviu("Quer brincar?") and rw_ld.ouviu("pedacinho de giz aqui")

    testcase desafios:
        parameter (jogo, nome, meta, ganhou) = [("louca","Cabe Mais Um",450,"Empilha uma"), ("frescobol","Frescobol",600,"torcida vai"), ("pombo","Xô, Pombo!",900,"Faz de novo, Samuca")]
        parameter margem = [None, -1, 0, 1]
        $ im_iniciar(7)
        $ ld_volta = 3
        $ ld_vez = {}
        $ rw_valor = None if margem is None else meta+margem
        $ jogos_recorde = {} if rw_valor is None else ({"frescobol:a": (rw_valor, 1), "frescobol:b": (2, 90)} if jogo == "frescobol" else {jogo: rw_valor})
        $ favor_escolher("robo", "voltas_largo", [{"jogo":jogo,"pontos":meta-1},{"jogo":"outro","pontos":5}])
        $ rw_ld.ligar((nome, "Vou contar"))
        run Jump("rw_voltas_desafio")
        pause until eval rw_ld_fim timeout 30
        assert eval rw_ld.ouviu(ganhou) == (margem in (0,1))
        assert eval rw_ld.ouviu("Tu treinou escondido") == (margem in (0,1))
        assert eval ld_vez == ({} if margem is None else {"jogo":jogo,"pontos":rw_valor})

    testcase salvar_e_mudar:
        $ rw_voltas.preparar(8, rw_voltas.anteriores(2,0,0))
        $ rw_ld.ligar(para="chao")
        run Jump("rw_ld_passeio")
        pause until eval not rw_ld.estado.ativo and renpy.get_screen("ladeira_chao") timeout 60
        run FileSave("voltas", confirm=False)
        click id "ld_lugares"
        pause until screen "say"
        run FileLoad("voltas", confirm=False)
        pause until screen "ladeira_chao"
        assert eval foto_bloqueio() == "pedido"
        click id "ld_lugares"
        pause until screen "say"
        run Rollback()
        pause until screen "ladeira_chao"
        click id "ld_peças"
        $ rw_ld.ligar(para="quatrocentos e cinquenta")
        pause until eval not rw_ld.estado.ativo timeout 30
        run FileSave("voltas", confirm=False)
        advance until screen "choice"
        run FileLoad("voltas", confirm=False)
        pause until screen "say"
        assert eval foto_bloqueio() == "pedido"
        $ rw_ld.ligar(("hoje eu vou guardar segredo",))
        pause until eval rw_ld_fim timeout 60
        assert eval len(rw_voltas.historico()) == 2 and rw_voltas.historico()[-1]["troca"] == "peças" and "jogo" not in rw_voltas.historico()[-1]
        assert eval foto_restricao is None
        $ renpy.unlink_save("voltas")
