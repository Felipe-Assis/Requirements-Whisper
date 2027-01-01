# Componente de deslocamento (scripts/mechanics/cidade_viva.rpy) e os planos da cidade.
label rw_cv_trajetos:
    "Antes do trajeto."
    call cidade_trajeto("republica", "torre_vertice")
    "Primeira chegada."
    call cidade_trajeto("republica", "torre_vertice")
    "Segunda chegada."
    call cidade_trajeto("republica", "torre_vertice")
    "Terceira chegada."
    call cidade_trajeto("republica", "torre_vertice")
    "Quarta chegada."
    return

label rw_cv_fala:
    call cidade_trajeto("republica", "casarao", fala="Fala da cena.", chegada="Chegada da cena.")
    "Fim do trajeto com fala."
    return

label rw_cv_pausa(plano):
    $ cidade_mostrar_plano(plano)
    "Rua andando."
    $ rw_pausa_comeca()
    "Rua parada."
    $ rw_pausa_termina()
    "Rua seguindo."
    return

testsuite cidade_viva:
    before testcase:
        $ renpy._rw_cv_prefs = (_preferences.transitions, _preferences.text_cps, persistent.vida_movimento)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ _preferences.text_cps = 0
        $ chosen_job = "corporativo"
        $ cidade_vistos = []
        $ cidade_viagens = {}
        $ set_time(8, 0)
    after testcase:
        $ _preferences.transitions, _preferences.text_cps, persistent.vida_movimento = renpy._rw_cv_prefs

    testcase todo_plano_tem_arte_som_e_fala:
        python:
            for rw_cv_id, rw_cv_p in CIDADE_PLANOS.items():
                assert renpy.loadable(cidade_arquivo(rw_cv_id)), rw_cv_id
                assert renpy.image_size(cidade_arquivo(rw_cv_id)) == (1920, 1080), rw_cv_id
                assert renpy.has_image("bg cidade_" + rw_cv_id, exact=True), rw_cv_id
                assert rw_cv_p["falas"] and set(rw_cv_p["luz"]) <= set(CIDADE_SEMPRE), rw_cv_id
                assert rw_cv_p.get("lugar") is None or rw_cv_p["lugar"] in MAPA_LUGARES, rw_cv_id
                assert all([0.0 <= v <= 1.0 for v in rw_cv_p["olhar"][:2] + rw_cv_p["olhar"][3:5]]), rw_cv_id
                assert min(rw_cv_p["olhar"][2], rw_cv_p["olhar"][5]) >= 1.0, rw_cv_id
                assert rw_audio_resolve("bg cidade_" + rw_cv_id, "saude", "scene_2_escritorio") is not None, rw_cv_id
            for rw_cv_p in CIDADE_PASSANTES.values():
                assert renpy.loadable("images/cidade/passante_%s.webp" % rw_cv_p[0])

    testcase empregos_tem_caminho_em_toda_hora:
        # Casa e trabalho das três rotas: sempre há trajeto e fachada para a hora.
        python:
            for rw_cv_l in ("predio_projeto", "casarao", "torre_vertice"):
                for rw_cv_h in CIDADE_SEMPRE:
                    for rw_cv_de, rw_cv_para in (("republica", rw_cv_l), (rw_cv_l, "republica")):
                        rw_cv_m = im_trajeto_lugares(rw_cv_de, rw_cv_para)[1]
                        assert cidade_opcoes(rw_cv_m, luz=rw_cv_h, de=rw_cv_de, para=rw_cv_para), (rw_cv_de, rw_cv_para, rw_cv_h)
                        assert cidade_opcoes("fachada", rw_cv_para, luz=rw_cv_h), (rw_cv_para, rw_cv_h)
            # A ponte só aparece para quem vai ao campus ou volta dele.
            assert "transito_ponte_manha" in cidade_opcoes("onibus", luz="manha", de="republica", para="predio_projeto")
            assert "transito_ponte_manha" not in cidade_opcoes("onibus", luz="manha", de="republica", para="casarao")
            assert not any([CIDADE_PLANOS[p].get("chuva") for p in cidade_opcoes("onibus", luz="manha")])

    testcase repetir_nao_repete_figura_nem_cansa:
        $ rw_cv_antes = (game_hour, game_minute, energia_diaria, im_minutos)
        run Jump("rw_cv_trajetos")
        pause until "Antes do trajeto."
        advance until "Primeira chegada."
        $ rw_cv_um = list(cidade_vistos)
        assert eval len(rw_cv_um) == 2 and rw_cv_um[1] == "torre_manha_gente"
        advance until "Segunda chegada."
        assert eval cidade_vistos[-2] != rw_cv_um[0] and CIDADE_PLANOS[cidade_vistos[-2]]["tipo"] == "metro"
        $ rw_cv_dois = list(cidade_vistos)
        advance until "Terceira chegada."
        assert eval CIDADE_PLANOS[cidade_vistos[-1]]["tipo"] == "metro" and cidade_vistos[-1] not in (rw_cv_um[0], rw_cv_dois[-2])
        advance until "Quarta chegada."
        assert eval cidade_vistos[-1] == "torre_manha_gente"
        assert eval (game_hour, game_minute, energia_diaria, im_minutos) == rw_cv_antes

    testcase fala_da_cena_entra_no_lugar_da_pronta:
        run Jump("rw_cv_fala")
        advance until "Fala da cena."
        assert eval CIDADE_PLANOS[renpy.get_attributes("bg")[0][7:]]["tipo"] == "metro" or CIDADE_PLANOS[renpy.get_attributes("bg")[0][7:]]["tipo"] == "onibus"
        advance until "Chegada da cena."
        assert eval renpy.showing("bg cidade_casarao_manha_gente")
        advance until "Fim do trajeto com fala."

    testcase salvar_carregar_e_voltar:
        parameter movimento = [True, False]
        $ persistent.vida_movimento = movimento
        $ _preferences.transitions = 2
        run Jump("rw_cv_trajetos")
        pause until "Antes do trajeto."
        advance until eval cidade_vistos
        pause 0.8
        $ renpy._rw_cv_vistos = list(cidade_vistos)
        run FileSave("rw_cidade", confirm=False)
        pause 0.3
        advance until "Primeira chegada."
        run FileLoad("rw_cidade", confirm=False)
        pause until screen "say"
        assert eval cidade_vistos == renpy._rw_cv_vistos and renpy.showing("bg cidade_" + cidade_vistos[-1])
        run Rollback()
        pause until "Antes do trajeto."
        assert eval cidade_vistos == [] and cidade_viagens == {}
        $ del renpy._rw_cv_vistos

    testcase pausa_segura_a_rua_e_ela_segue_de_onde_estava:
        parameter plano = ["metro_entrada_manha", "metro_vagao_cheio"]
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ rw_movimento_iniciar()
        run Call("rw_cv_pausa", plano)
        pause until "Rua andando."
        python:
            rw_cv_rua = rw_movimento_ativo()
            assert isinstance(rw_cv_rua, RwRua) and rw_cv_rua.pid == plano
        pause 0.6
        $ rw_cv_t = rw_cv_rua.lido
        pause 0.4
        assert eval rw_cv_rua.lido > rw_cv_t
        advance until "Rua parada."
        pause 0.5
        $ rw_cv_t = rw_cv_rua.lido
        # Mais do que os nove segundos da câmera: a volta não pode cair no fim do movimento.
        pause 10.0
        assert eval rw_cv_rua.lido == rw_cv_t and rw_cv_t < 4
        advance until "Rua seguindo."
        pause 0.3
        assert eval rw_cv_t < rw_cv_rua.lido < rw_cv_t + 1.5
        pause 0.4
        assert eval rw_cv_rua.lido > rw_cv_t + 0.3

    testcase rua_comeca_de_novo_e_para_no_fim:
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ rw_movimento_iniciar()
        run Call("rw_cv_pausa", "metro_entrada_manha")
        pause until "Rua andando."
        pause 9.5
        assert eval rw_movimento_ativo().acabou and rw_movimento_ativo().onde(rw_movimento_ativo().lido)[0] == CIDADE_PLANOS["metro_entrada_manha"]["olhar"][5]
        run Call("rw_cv_pausa", "metro_entrada_manha")
        pause 0.5
        assert eval rw_movimento_ativo().lido < 2

    testcase sem_plano_para_a_hora_usa_a_fachada_de_sempre:
        $ set_time(20, 0)
        $ cidade_mostrar("fachada", "aceleradora")
        assert eval renpy.showing("bg aceleradora_exterior_noite")
        assert eval cidade_mostrar("interno", "casarao") is None

    testcase cartao_da_semana_reveza_o_fundo:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ set_time(9, 0)
        python:
            rw_cv_fundo = im_cena_semana_seguinte(rota, 3)[2]
            rw_cv_quatro = [cidade_cartao(rw_cv_fundo) for _i in range(4)]
            assert None in rw_cv_quatro[:3] and len(set(rw_cv_quatro[:3])) == 3 and rw_cv_quatro[3] == rw_cv_quatro[0], rw_cv_quatro
            assert all([CIDADE_PLANOS[p]["lugar"] == CIDADE_TRABALHO[rota] for p in rw_cv_quatro if p])
            assert cidade_cartao("quarto_manha") is None

    # O trajeto usa o mesmo tempo que o alto do celular mostra.
    testcase chuva_do_mapa_e_a_do_celular:
        python:
            store.chosen_job = "startup"
            for rw_cv_s, rw_cv_para, rw_cv_chove in ((5, "casa_joice", True), (4, "casa_joice", False), (5, "casarao", False)):
                store.im_semana_atual = rw_cv_s
                assert cidade_chove_no_mapa({"de": "torre_vertice", "para": rw_cv_para, "hora_fim": 15 * 60}) == rw_cv_chove, (rw_cv_s, rw_cv_para, store.im_semana_atual)
                assert cidade_do_mapa("metro", "tarde", chuva=True), cidade_opcoes("metro", luz="tarde", chuva=True)
                rw_cv_m = im_trajeto_lugares("torre_vertice", rw_cv_para)[1]
                rw_cv_d = {"meio": rw_cv_m, "hora_fim": 15 * 60, "de": "torre_vertice", "para": rw_cv_para, "imagem": None}
                rw_cv_v = [im_preparar_variante(dict(rw_cv_d)) for _i in range(4)]
                assert all(["chuva" in v for v in rw_cv_v]) == rw_cv_chove and any(["chuva" in v for v in rw_cv_v]) == rw_cv_chove, (rw_cv_s, rw_cv_para, rw_cv_v)
            store.im_semana_atual = 0
            for rw_cv_rota, rw_cv_s, rw_cv_dia, rw_cv_h, rw_cv_chove in (
                    ("corporativo", 2, "terca", 18, True), ("corporativo", 2, "sexta", 18, False),
                    ("saude", 6, "terca", 19, True), ("saude", 6, "terca", 15, False), ("startup", 6, "terca", 19, False),
                    ("startup", 1, "sexta", 19, True), ("startup", 1, None, 19, False)):
                store.chosen_job, store.agenda_semana_atual = rw_cv_rota, rw_cv_s
                rw_tempo_dia(rw_cv_dia)
                assert cidade_chove_no_mapa({"de": "torre_vertice", "para": "republica", "hora_fim": rw_cv_h * 60}) == rw_cv_chove, (rw_cv_rota, rw_cv_s, rw_cv_dia, rw_cv_h)

    # Cada passagem posta na história: a figura certa, e a cena seguinte sem sobra dela.
    testcase passagens_da_historia:
        parameter caso = [
            ("saude", "scene_6_entrevista_stakeholders", (11, 45), ["instituto_corredor"], "No Instituto, uma secretária"),
            ("saude", "scene_10_criacao_casos_uso", (21, 0), ["predio_manha_gente"], "Quinta-feira da semana 3"),
            ("saude", "scene_18_2_codificacao_final", (19, 40), ["predio_manha_gente"], "Depois de uma boa noite"),
            ("startup", "st_02_reuniao_ciclo", (11, 30), ["casarao_manha_gente"], "Quarta-feira, dez da manhã"),
            ("startup", "st_11_inspecao", (21, 0), ["casarao_tarde_gente"], "Quarta à tarde"),
            ("startup", "st_14_comemoracao", (19, 10), ["casarao_noite_gente"], "Pouco depois das sete, você sobe"),
            ("corporativo", "co_05_entrevista", (17, 30), ["torre_manha_gente"], "Quarta-feira, 10h"),
            ("corporativo", "co_10_almoco", (11, 0), ["torre_elevador"], "Terça-feira, meio-dia e meia"),
            ("corporativo", "co_16b_incidente", (17, 0), ["metro_entrada_manha"], "Quinta-feira, sete e dez"),
            ("corporativo", "co_18_implantacao_avaliacao", (22, 50), ["torre_noite_gente"], "Semana 8. Sexta-feira, 23h30")]
        parameter movimento = [True, False]
        $ persistent.vida_movimento = movimento
        $ _preferences.transitions = 2 if movimento else 0
        $ chosen_job = caso[0]
        $ set_time(*caso[2])
        # Sem a ligação de Lorena, que toca na chegada à festa.
        $ ligacoes["lorena_s4"] = "atendida"
        run Jump(caso[1])
        advance until expression caso[4]
        assert eval cidade_vistos and cidade_vistos[-1] in caso[3] and len(cidade_vistos) <= 2
        assert eval not (renpy.get_attributes("bg") or ("",))[0].startswith("cidade_")

    testcase compra_do_bolo_devolve_quem_estava_na_sala:
        parameter opcao = [0, 1]
        $ chosen_job = "saude"
        $ persistent.im_pular = True
        run Jump("scene_15_aniversario_surpresa")
        advance until screen "choice"
        $ inventario = []
        if eval opcao == 0:
            click id "choice_opcao_0"
        else:
            click id "choice_opcao_1"
        advance until eval cidade_vistos and cidade_vistos[-1].startswith("campus")
        assert eval not renpy.showing("developer_requirements")
        advance until screen "choice"
        assert eval renpy.showing("bg escritorio_interior_tarde_ocupado") and renpy.showing("developer_requirements")
        assert eval inventario[0] == ("bolo" if opcao == 0 else "docinhos")
        assert eval bool(renpy.showing("developer_ai")) == (opcao == 0)
        $ persistent.im_pular = False

# Fotos para olhar: RW_EV_DIR recebe os PNG; RW_CV_IDS escolhe os planos e
# RW_CV_TEMPOS, os segundos de cada quadro (padrão: um quadro a 1,6 s, com a narração).
label rw_cv_fotos:
    $ renpy.dynamic("rw_cv_fila", "rw_cv_tempos", "rw_cv_id", "rw_cv_n")
    $ rw_cv_fila = (_ev_os.environ.get("RW_CV_IDS") or " ".join(CIDADE_PLANOS)).split()
    $ rw_cv_tempos = [float(x) for x in (_ev_os.environ.get("RW_CV_TEMPOS") or "1.6").split()]
    while rw_cv_fila:
        $ rw_cv_id = rw_cv_fila.pop(0)
        $ set_time({"manha": 8, "tarde": 16, "noite": 20}[CIDADE_PLANOS[rw_cv_id]["luz"][0]], 10)
        $ renpy.scene()
        $ renpy.show("bg cidade_" + rw_cv_id)
        with None
        $ rw_cv_n = 0
        while rw_cv_n < len(rw_cv_tempos):
            $ renpy.say(None, "{i}" + CIDADE_PLANOS[rw_cv_id]["falas"][0] + "{/i}{w=%.2f}{nw}" % rw_cv_tempos[rw_cv_n])
            $ ev_foto("%s_%d" % (rw_cv_id, rw_cv_n))
            $ rw_cv_n += 1
    "Fim das fotos."
    return

testsuite cidade_viva_fotos:
    enabled False
    testcase fotos:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 900
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 2
        $ persistent.vida_movimento = True
        run Jump("rw_cv_fotos")
        pause until "Fim das fotos." timeout 900

# Antes e depois nas cenas: cada caso fotografa a passagem e a abertura que antes vinha direto.
label rw_cv_cartao(semana):
    scene bg quarto_noite
    call im_ponto_parada(semana)
    return

# A chegada à aceleradora, como em st_18_lancamento. Antes dela há bancadas que esperam resposta; as partidas do autopiloto passam por elas.
label rw_cv_aceleradora:
    $ cena_dia("quinta")
    $ set_time(15, 0)
    call cidade_passagem("fachada", "aceleradora")
    "Depois da porta."
    return

testsuite cidade_viva_cenas:
    enabled False
    testcase cena:
        parameter caso = [
            ("saude", "scene_5_preparacao_entrevista", (9, 0), [("Vocês atravessam", 1), ("Alguns minutos depois", 2)]),
            ("saude", "scene_6_entrevista_stakeholders", (11, 45), [("ambulatório", 1), ("uma secretária leva", 2)]),
            ("saude", "scene_10_criacao_casos_uso", (21, 0), [("ônibus", 1), ("Na entrada do prédio", 2), ("Quinta-feira da semana 3", 3)]),
            ("saude", "scene_18_2_codificacao_final", (19, 40), [("Na entrada do prédio", 1), ("boa noite de sono", 2)]),
            ("startup", "st_02_reuniao_ciclo", (11, 30), [("{i}", 1), ("portão verde", 2), ("Quarta-feira, dez", 3)]),
            ("startup", "st_07_social", (17, 0), [("sobe a rua até o ponto", 1)]),
            ("startup", "st_11_inspecao", (21, 0), [("amarela do casarão", 1), ("Quarta à tarde", 2)]),
            ("startup", "st_14_comemoracao", (19, 10), [("Da calçada", 1), ("Pouco depois das sete, você sobe", 2)]),
            ("corporativo", "co_05_entrevista", (17, 30), [("{i}", 1), ("Na porta da torre", 2), ("Quarta-feira, 10h", 3)]),
            ("corporativo", "co_10_almoco", (11, 0), [("o elevador para", 1), ("Terça-feira, meio-dia", 2)]),
            ("corporativo", "co_16b_incidente", (17, 0), [("Seis e meia", 1), ("sete e dez", 2)]),
            ("corporativo", "co_18_implantacao_avaliacao", (22, 50), [("a torre parece dormir", 1), ("Semana 8. Sexta", 2)])]
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 120
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 2
        $ persistent.vida_movimento = True
        $ player_name = "Alex"
        $ chosen_job = caso[0]
        # Os menus antes do ponto escolhem sozinhos.
        $ config.auto_choice_delay = 0.3
        $ set_time(*caso[2])
        # Sem a ligação de Lorena, que toca na chegada à festa.
        $ ligacoes["lorena_s4"] = "atendida"
        run Jump(caso[1])
        if eval len(caso[3]) > 0:
            advance until eval renpy.get_screen("say") and caso[3][0][0] in renpy.get_screen("say").scope["what"]
            pause 3.8
            $ ev_foto("%s_%d" % (caso[1], caso[3][0][1]))
        if eval len(caso[3]) > 1:
            advance until eval renpy.get_screen("say") and caso[3][1][0] in renpy.get_screen("say").scope["what"]
            pause 3.8
            $ ev_foto("%s_%d" % (caso[1], caso[3][1][1]))
        if eval len(caso[3]) > 2:
            advance until eval renpy.get_screen("say") and caso[3][2][0] in renpy.get_screen("say").scope["what"]
            pause 3.8
            $ ev_foto("%s_%d" % (caso[1], caso[3][2][1]))
        $ config.auto_choice_delay = None

    testcase compra_do_bolo:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 2
        $ persistent.vida_movimento = True
        $ persistent.im_pular = True
        $ player_name = "Alex"
        $ chosen_job = "saude"
        run Jump("scene_15_aniversario_surpresa")
        advance until screen "choice"
        pause 1.0
        $ ev_foto("scene_15_1")
        click id "choice_opcao_0"
        advance until eval renpy.get_screen("say") and "padaria da esquina" in renpy.get_screen("say").scope["what"]
        pause 3.8
        $ ev_foto("scene_15_2")
        advance until screen "choice"
        pause 1.0
        $ ev_foto("scene_15_3")
        $ persistent.im_pular = False

    testcase finais:
        parameter caso = [("saude", "scene_21_avaliacao_final", "uma avó interrompe"), ("startup", "rw_cv_aceleradora", "credenciamento")]
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 2
        $ persistent.vida_movimento = True
        $ persistent.im_pular = True
        $ player_name = "Alex"
        $ chosen_job = caso[0]
        $ config.auto_choice_delay = 0.3
        run Jump(caso[1])
        advance until eval renpy.get_screen("say") and caso[2] in renpy.get_screen("say").scope["what"]
        pause 3.8
        $ ev_foto(caso[1] + "_1")
        advance
        pause 2.0
        $ ev_foto(caso[1] + "_2")
        $ config.auto_choice_delay = None
        $ persistent.im_pular = False

    testcase cartao:
        parameter rota = ["saude", "startup", "corporativo"]
        python hide:
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ _preferences.transitions = 2
        $ persistent.vida_movimento = True
        $ chosen_job = rota
        $ set_time(9, 0)
        run Call("im_indicador_dia", "segunda", 4, im_cena_semana_seguinte(rota, 3)[2], "Escritório")
        pause until screen "im_indicador_dia"
        pause 1.5
        $ ev_foto("cartao_" + rota)
        keysym "K_RETURN"
        pause until not screen "im_indicador_dia"
