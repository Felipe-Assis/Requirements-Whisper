label rw_presenca_chamar:
    scene bg quarto_noite
    call presenca_elenco_conversa(pe_teste_semana)
    "Conversa encerrada."
    return

label rw_presenca_retrato_longo:
    scene bg quarto_noite
    show co_legado portrait at retrato_remoto
    co_legado "Quando você anotar uma regra, guarda o motivo junto. Quem chega depois precisa entender o que a equipe tentou proteger, quais alternativas discutiu e o que ficou de fora. Se alguma coisa não fizer sentido, pode perguntar: uma decisão antiga não vira lei só porque ninguém lembra de questionar."
    hide co_legado
    "Agora a fala volta a ocupar a largura habitual, sem retrato."
    return

testsuite presenca_elenco:
    enabled False

    before testcase:
        python hide:
            renpy._pe_prefs = (_preferences.text_cps, _preferences.transitions, persistent.texto_maior, persistent.im_pular)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ presenca_elenco_memoria = {}
        $ im_feitas = {}
        $ contacts = set()
        python:
            for ids in PRESENCA_ELENCO_CONTATOS.values():
                for cid in ids:
                    setattr(store, "contato_" + cid, False)
                    setattr(store, "disponivel_" + cid, False)
        $ pe_teste_semana = 3
        $ set_time(21, 10)
        $ pe_teste_custos = (game_hour, game_minute, energia_diaria, energia_semana)

    after testcase:
        python hide:
            _preferences.text_cps, _preferences.transitions, persistent.texto_maior, persistent.im_pular = renpy._pe_prefs
            del renpy._pe_prefs

    testcase vozes_e_retorno:
        parameter caso = [("saude", "developer_coding"), ("saude", "developer_test"), ("saude", "developer_ai"), ("saude", "developer_requirements"), ("startup", "st_mobile"), ("startup", "st_techlead"), ("startup", "st_qualidade"), ("corporativo", "co_dev"), ("corporativo", "co_legado"), ("corporativo", "co_mentora")]
        parameter maior = [False, True]
        $ chosen_job, pe_teste_cid = caso
        $ persistent.texto_maior = maior
        $ contacts = {pe_teste_cid}
        $ setattr(store, "disponivel_" + pe_teste_cid, True)
        $ pe_teste_amizade = get_friendship_point(pe_teste_cid)
        run Jump("rw_presenca_chamar")
        advance until screen "choice"
        click "Conversar um pouco"
        pause until eval renpy.showing("presenca_remota")
        assert eval retrato_remoto_na_fala() == pe_teste_cid + " portrait"
        assert eval presenca_elenco_memoria[chosen_job][3] == pe_teste_cid
        screenshot rw_insp.cap("presenca_" + pe_teste_cid, maior)
        if eval pe_teste_cid in ("developer_test", "st_mobile", "co_dev"):
            advance until screen "choice"
            if eval pe_teste_cid == "developer_test":
                click "Também fico com medo"
            elif eval pe_teste_cid == "st_mobile":
                click "Eu perguntaria"
            else:
                click "Começa por quem"
        advance until "Conversa encerrada."
        assert eval not renpy.showing("presenca_remota")
        assert eval pe_teste_custos == (game_hour, game_minute, energia_diaria, energia_semana)
        assert eval pe_teste_amizade == get_friendship_point(pe_teste_cid)

    testcase recusa_e_sem_contato:
        parameter aceitar_convite = [False, True]
        $ chosen_job = "saude"
        $ contacts = {"developer_test"} if aceitar_convite else set()
        $ disponivel_developer_test = True
        run Jump("rw_presenca_chamar")
        if eval aceitar_convite:
            advance until screen "choice"
            click "Deixar para outra hora"
        advance until "Conversa encerrada."
        assert eval presenca_elenco_memoria == {}
        assert eval pe_teste_custos == (game_hour, game_minute, energia_diaria, energia_semana)

    testcase save_load_rollback:
        $ chosen_job = "saude"
        $ contacts = {"developer_ai"}
        $ disponivel_developer_ai = True
        run Jump("rw_presenca_chamar")
        advance until screen "choice"
        run FileSave("convite", page="presenca", confirm=False)
        click "Conversar um pouco"
        pause until eval renpy.showing("presenca_remota")
        assert eval presenca_elenco_memoria == {"saude": {3: "developer_ai"}}
        run FileLoad("convite", page="presenca", confirm=False)
        pause until screen "choice"
        assert eval presenca_elenco_memoria == {}
        click "Conversar um pouco"
        pause until eval renpy.showing("presenca_remota")
        run Rollback()
        pause until screen "choice"
        assert eval presenca_elenco_memoria == {}
        click "Deixar para outra hora"
        advance until "Conversa encerrada."
        assert eval presenca_elenco_memoria == {}

    testcase consulta_e_aceite_unico:
        $ chosen_job = "saude"
        $ contacts = {"developer_test", "developer_coding", "developer_requirements"}
        $ set_available("all")
        $ im_feitas = {"saude": {2: {"acoes": [["escritorio", "ajudar", "developer_coding"]]}}}
        $ pe_teste_antes = (deepcopy(presenca_elenco_memoria), deepcopy(im_feitas), game_hour, game_minute)
        $ pe_teste_escolha = presenca_elenco_escolher(2)
        assert eval pe_teste_escolha == "developer_coding"
        assert eval presenca_elenco_escolher(2) == pe_teste_escolha
        assert eval pe_teste_antes == (presenca_elenco_memoria, im_feitas, game_hour, game_minute)
        $ pe_teste_aceite = presenca_elenco_registrar(2, pe_teste_escolha)
        assert eval pe_teste_aceite
        $ pe_teste_aceite = presenca_elenco_registrar(2, pe_teste_escolha)
        assert eval not pe_teste_aceite and presenca_elenco_memoria == {"saude": {2: "developer_coding"}}
        assert eval presenca_elenco_escolher(3) != "developer_coding"

    testcase consumidores_reais:
        parameter caso = [("saude", "scene_9_retorno_casa_sem2", 2, "developer_test"), ("saude", "scene_13_retorno_casa_sem3", 3, "developer_coding"), ("startup", "st_12_casa_sem3", 3, "st_mobile"), ("corporativo", "co_12_casa_sem3", 3, "co_dev")]
        $ chosen_job, pe_teste_label, pe_teste_semana, pe_teste_alvo = caso
        $ persistent.im_pular = True
        $ contacts = set(PRESENCA_ELENCO_CONTATOS[chosen_job])
        python:
            for cid in contacts:
                setattr(store, "amizade_" + cid, 0)
            setattr(store, "amizade_" + pe_teste_alvo, 4)
        $ st_escrita_concluida = True
        $ st_escrita_requisito = "Rascunho guardado"
        $ st_escrita_criterio = "Critério guardado"
        # O momento de Rafa, antes desta conversa, tem suíte própria (temas_restantes).
        $ momentos_vistos = ["numero"]
        run Jump(pe_teste_label)
        if eval chosen_job == "saude":
            advance until screen "av_documento_tela"
            keysym "K_ESCAPE"
        advance until screen "choice"
        if eval chosen_job == "corporativo":
            click "Curtir a foto."
            advance until screen "choice"
        assert eval pe_cid == pe_teste_alvo
        screenshot rw_insp.cap("consumidor_" + pe_teste_label)
        click "Deixar para outra hora"
        advance until screen "contacts_screen"
        assert eval presenca_elenco_memoria == {}

    testcase retrato_compartilhado_fala_longa:
        parameter maior = [False, True]
        parameter tamanho = [(1920, 1080), (1280, 720)]
        $ persistent.texto_maior = maior
        $ renpy.set_physical_size(tamanho)
        run Jump("rw_presenca_retrato_longo")
        advance until "Quando você anotar uma regra"
        assert eval retrato_remoto_na_fala() == "co_legado portrait"
        assert eval renpy.get_screen("say").scope["inicio_texto"] == 340
        run FileSave("retrato", page="presenca", confirm=False)
        run FileLoad("retrato", page="presenca", confirm=False)
        pause until screen "say"
        assert eval retrato_remoto_na_fala() == "co_legado portrait"
        $ cg_ativa = "teste_isolamento"
        assert eval retrato_remoto_na_fala() is None
        $ cg_ativa = None
        screenshot rw_insp.cap("jorge_longo_" + str(tamanho[0]), maior)
        advance until "Agora a fala volta"
        assert eval retrato_remoto_na_fala() is None
        assert eval renpy.get_screen("say").scope["inicio_texto"] == 180
        screenshot rw_insp.cap("sem_retrato_" + str(tamanho[0]), maior)
