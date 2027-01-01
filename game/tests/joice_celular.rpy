# Os contatos de Joice pelo celular (game/story/joice_celular.rpy), no fundo e com quem a cena deixa em volta.
# Com RW_JC_FOTOS=<pasta>, a suíte joice_celular_fotos grava os quadros de cada contato.
default rw_jc = {}

init python:
    import os
    # id: rota, semana, hora, fundo, escolhas do menu e quem reage na sala.
    RW_JC = {
        "sa_s2": ("saude", 2, (15, 20), "escritorio_tarde_bancada", ("Sugerir que ela", "Responder que é"), None),
        "sa_s3": ("saude", 3, (16, 30), "escritorio_interior_tarde_ocupado", ("Tem. Para quando", "Não tem."), None),
        "sa_s5": ("saude", 5, (14, 30), "escritorio_interior_tarde_ocupado", ("O que está escrito", "Qual é o tamanho"), "developer_coding"),
        "sa_s6": ("saude", 6, (15, 17), "escritorio_manha_bancada", ("Votar no lençol", "Votar em cortar"), None),
        "st_s2": ("startup", 2, (11, 30), "startup_coworking_manha", ("Perguntar o que elas", "Responder que amigas"), None),
        "st_s3": ("startup", 3, (12, 0), "startup_coworking_parede", ("Um alfinete", "Um risco de giz"), "st_mobile"),
        "st_s4": ("startup", 4, (11, 5), "startup_coworking_parede", ("É de um dos três", "Divide o centímetro"), "st_techlead"),
        "st_s5": ("startup", 5, (15, 40), "startup_coworking_tarde", ("Perguntar qual dos", "Comemorar as"), None),
        "co_s2": ("corporativo", 2, (16, 0), "sala_arquivo_mesa", ("pergunta primeiro", "Testa numa manga"), "co_legado"),
        "co_s3": ("corporativo", 3, (15, 0), "compasso_escritorio_telas_tarde", ("fala pra ela", "É só uma festa"), "co_dev"),
        "co_s4": ("corporativo", 4, (16, 50), "compasso_escritorio_telas_poente", ("Mandar uma foto", "Perguntar se a faixa"), None),
        "co_s5": ("corporativo", 5, (15, 0), "compasso_escritorio_tarde_ocupado", ("Sempre que desse", "Só se a cliente"), "co_legado"),
    }

    def rw_jc_avaliacao():
        amizades = {k: getattr(store, k) for k in dir(store) if k.startswith("amizade_")}
        return repr((aprendizagem, registros, amizades, favores_dados, energia_semana))

    def rw_jc_preparar(mid):
        rota, semana, hora, fundo, escolhas, colega = RW_JC[mid]
        store.player_name, store.chosen_job, store.joice_conhecida = "Ana", rota, True
        store.im_semana_atual, store.joice_celular = semana, {}
        # Como em toda cena: quem está na sala não recebe mensagem.
        set_available(*[c for c in route_contact_ids() if c != colega])
        set_time(*hora)
        renpy.scene()
        renpy.show("bg " + fundo)
        # Nestas três já há gente em cena quando a mensagem chega.
        if mid == "co_s2":
            renpy.show("co_legado serious", at_list=[corp_pos(800, 0.62)])
            renpy.show("co_mentora thinking", at_list=[corp_pos(1190, 0.56)])
        elif mid == "sa_s6":
            renpy.show("developer_coding mesa positive", at_list=[sa_lugar(left_zoom)])
            renpy.show("developer_test enthusiastic", at_list=[sa_lugar(right_zoom)])
        elif mid == "co_s3":
            renpy.show("co_dev mesa_neutral", at_list=[corp_mesa(1000, 375, 0.44)])
            renpy.show("co_mentora neutral", at_list=[corp_pos(660, 0.56)])

    def rw_jc_retrato():
        """Tag do retrato na caixa de fala, ou None."""
        falante = renpy.get_say_image_tag()
        return falante if retrato_remoto_na_fala() else None

    def rw_jc_foto(nome):
        renpy.screenshot(os.path.join(os.environ["RW_JC_FOTOS"], nome + ".png"))

label rw_joice_celular:
    $ rw_jc_preparar(rw_jc["id"])
    "Antes do contato."
    $ rw_jc["antes"] = rw_jc_avaliacao()
    call expression "joice_cel_" + rw_jc["id"] from _rw_joice_celular
    "Depois do contato."
    # De novo, na mesma partida: não acontece nada.
    call expression "joice_cel_" + rw_jc["id"] from _rw_joice_celular_2
    "Segunda vez."
    return

testsuite joice_celular:
    setup:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        python hide:
            renpy._rw_jc_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento)
        $ _preferences.text_cps = 0
        $ _test.timeout = 25.0

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False, False)
        run Hide("quarto_ambiente")

    teardown:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento = renpy._rw_jc_prefs

    testcase cada_contato_uma_vez:
        parameter caso = [("sa_s2", 0), ("sa_s2", 1), ("sa_s3", 0), ("sa_s3", 1), ("sa_s5", 0), ("sa_s5", 1), ("sa_s6", 0), ("sa_s6", 1), ("st_s2", 0), ("st_s2", 1), ("st_s3", 0), ("st_s3", 1), ("st_s4", 0), ("st_s4", 1), ("st_s5", 0), ("st_s5", 1), ("co_s2", 0), ("co_s2", 1), ("co_s3", 0), ("co_s3", 1), ("co_s4", 0), ("co_s4", 1), ("co_s5", 0), ("co_s5", 1)]
        $ rw_jc = {"id": caso[0], "opcao": caso[1]}
        run Jump("rw_joice_celular")
        pause until "Antes do contato."
        # Todo contato tem uma resposta de quem joga.
        advance until screen "choice"
        assert eval disponivel_joice
        # Na da bainha, quem joga responde a Joice antes de Jorge entrar.
        if eval rw_jc["id"] == "co_s5":
            click id ("choice_opcao_%d" % rw_jc["opcao"])
            advance until screen "choice"
        click expression RW_JC[rw_jc["id"]][4][rw_jc["opcao"]]
        if eval RW_JC[rw_jc["id"]][5]:
            advance until eval renpy.get_say_image_tag() == RW_JC[rw_jc["id"]][5]
            # Quem está na sala fala com o próprio corpo, sem o retrato de Joice, e não aceita mensagem.
            assert eval renpy.showing(RW_JC[rw_jc["id"]][5]) and rw_jc_retrato() is None
            assert eval not getattr(store, "disponivel_" + RW_JC[rw_jc["id"]][5]) and disponivel_joice
        advance until "Depois do contato."
        assert eval joice_celular == {rw_jc["id"]: True} and rw_jc_avaliacao() == rw_jc["antes"]
        assert eval not renpy.showing("joice") and not cam_ativo and not renpy.get_screen("chamada_recebida_aviso")
        advance
        assert "Segunda vez."

    testcase joice_desconhecida_nao_escreve:
        $ joice_conhecida, joice_celular = False, {}
        assert eval not any(joice_celular_pode(m) for m in RW_JC)
        $ joice_conhecida = True
        assert eval all(joice_celular_pode(m) for m in RW_JC)

    testcase retrato_dela_na_caixa:
        parameter mid = ["sa_s3", "sa_s5", "co_s2"]
        $ rw_jc = {"id": mid}
        run Jump("rw_joice_celular")
        pause until "Antes do contato."
        advance until eval renpy.get_say_image_tag() == "joice"
        assert eval rw_jc_retrato() == "joice" and renpy.get_screen("say")

    testcase ligacao_sem_som_de_mensagem:
        $ rw_jc = {"id": "sa_s5"}
        run Jump("rw_joice_celular")
        pause until "Antes do contato."
        python hide:
            renpy._rw_jc_som, renpy._rw_jc_original = [], inventario_feedback
            store.inventario_feedback = lambda *a, **k: renpy._rw_jc_som.append(a)
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until "Depois do contato."
        $ inventario_feedback = renpy._rw_jc_original
        assert eval renpy._rw_jc_som == []

    testcase salvar_carregar_e_desfazer:
        parameter caso = [("sa_s5", "Ela tá tentando"), ("st_s4", "Esse centímetro"), ("co_s3", "É assim que começa")]
        $ rw_jc = {"id": caso[0]}
        $ rw_jc_fala, rw_jc_colega = caso[1], RW_JC[caso[0]][5]
        run Jump("rw_joice_celular")
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until eval rw_jc_fala in (_last_say_what or "")
        run FileSave("rw_jc", confirm=False)
        advance
        run FileLoad("rw_jc", confirm=False)
        pause until eval rw_jc_fala in (_last_say_what or "")
        assert eval renpy.showing(rw_jc_colega) and joice_celular == {rw_jc["id"]: True}
        run Rollback()
        pause until eval rw_jc_fala not in (_last_say_what or "")
        advance until eval rw_jc_fala in (_last_say_what or "")
        advance until "Depois do contato."
        assert eval joice_celular == {rw_jc["id"]: True} and not cam_ativo

    testcase sem_transicoes_nem_movimento:
        parameter mid = ["sa_s5", "st_s3", "co_s5"]
        $ _preferences.transitions, persistent.vida_movimento, persistent.texto_maior = 0, False, True
        $ rw_jc = {"id": mid}
        run Jump("rw_joice_celular")
        advance until screen "choice"
        click id "choice_opcao_1"
        if eval rw_jc["id"] == "co_s5":
            advance until screen "choice"
            click id "choice_opcao_1"
        advance until "Depois do contato."
        assert eval not renpy.showing("joice") and not cam_ativo
        python hide:
            persistent.texto_maior, _cps, _preferences.transitions, persistent.vida_movimento = renpy._rw_jc_prefs

testsuite joice_celular_fotos:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False, False)
        run Hide("quarto_ambiente")
        $ _preferences.text_cps = 0

    testcase quadros:
        enabled bool(os.environ.get("RW_JC_FOTOS"))
        parameter mid = ["sa_s2", "sa_s3", "sa_s5", "sa_s6", "st_s2", "st_s3", "st_s4", "st_s5", "co_s2", "co_s3", "co_s4", "co_s5"]
        $ rw_jc = {"id": mid}
        run Jump("rw_joice_celular")
        pause until "Antes do contato."
        advance until eval renpy.get_say_image_tag() == "joice"
        pause 1.0
        $ rw_jc_foto(rw_jc["id"] + "-joice")
        advance until screen "choice"
        pause 2.5
        $ rw_jc_foto(rw_jc["id"] + "-escolha")
        click id "choice_opcao_0"
        pause until screen "say"
        pause 1.0
        $ rw_jc_foto(rw_jc["id"] + "-resposta")
        if eval RW_JC[rw_jc["id"]][5]:
            advance until eval renpy.get_say_image_tag() == RW_JC[rw_jc["id"]][5]
            pause 3.0
            $ rw_jc_foto(rw_jc["id"] + "-colega")
            if eval rw_jc["id"] in ("sa_s5", "st_s3"):
                $ persistent.texto_maior = True
                advance until eval renpy.get_say_image_tag() == "joice"
                pause 1.0
                $ rw_jc_foto(rw_jc["id"] + "-texto-maior")
                $ persistent.texto_maior = False

    # As poses e ilustrações registradas para os outros lotes.
    testcase arte_registrada:
        python hide:
            for nome in ("favor_guto mesa_thinking", "favor_guto mesa_positive", "copa_danilo camisa_maos", "copa_danilo camisa23_neutral",
                         "copa_danilo camisa23_positive", "developer_coding bracos_cruzados", "developer_coding panela",
                         "st_ceo caderno_neutral", "st_ceo caderno_thinking", "joice fita_neutral", "joice colher_thinking",
                         "favor_lia mesa_conta_neutral", "favor_lia mesa_conta_positive"):
                assert isinstance(renpy.get_registered_image(tuple(nome.split())), RostoVivo), nome
            for pose in ("guia_neutral", "telefone"):
                assert isinstance(rosto_vivo("images/characters/bento/%s.png" % pose), RostoVivo), pose
            for cid in ("favor_conta_sopa", "favor_conta_sopa_noite", "favor_conta_sopa_joice", "favor_conta_sopa_joice_noite",
                        "j11", "j11_rafa", "j11_lia", "j11_rafa_lia", "favor_camisas", "favor_camisas_noite", "favor_plaquinha",
                        "favor_plaquinha_noite", "encontro_sonia", "st_vinicius_palco"):
                assert cg_disponivel(cid), cid
