# Ninguém em dois lugares, status igual no mapa e no celular, e relógio que anda com o trajeto.
label rw_mp_noite(semana, noite):
    call agenda_noite(semana, noite, mesmo_dia=True)
    "Fim da noite."
    return

label rw_mp_bloco(semana):
    call im_intermissao(semana)
    "Fim do bloco."
    return

label rw_mp_favor(poi, alvo):
    call im_executar(im_semana_atual, ("acao", poi, "favor", alvo))
    "Fim do favor."
    return

init python:
    def rw_mp_onde(cid):
        """Todos os POIs em que o mapa mostra a pessoa agora."""
        return [s["id"] for l in im_mapa_estado(store.im_semana_atual)["lugares"].values()
                for s in l["salas"] for p in s["gente"] if p["cid"] == cid]

    def rw_mp_etapas(favor, semana, *etapas):
        """Aceita o favor e cumpre as etapas como se fosse na semana dada."""
        depois = store.im_semana_atual
        store.im_semana_atual = semana
        favor_aceitar(favor)
        for etapa in etapas:
            favor_retornar(favor, etapa)
        store.im_semana_atual = depois

    def rw_mp_horas(desl):
        return (_im_hm(desl["hora_ini"]), _im_hm(desl["hora_fim"]))

testsuite mapa_presenca:
    before testcase:
        $ renpy._rw_mp_prefs = (persistent.im_pular, _preferences.transitions, _preferences.text_cps)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ persistent.im_pular = False
        $ _preferences.transitions = 0
        $ _preferences.text_cps = 0

    after testcase:
        $ persistent.im_pular, _preferences.transitions, _preferences.text_cps = renpy._rw_mp_prefs

    # Achado 1: a mostra e a prova abrem juntas na semana 4.
    testcase helena_num_lugar_so:
        $ chosen_job = "saude"
        $ im_iniciar(4)
        $ rw_mp_etapas("mostra", 3, "preparar")
        $ rw_mp_etapas("prova", 3, "preparar")
        assert eval favor_etapa_bloqueio(favor_alvo("mostra:evento")) is None and favor_etapa_bloqueio(favor_alvo("prova:evento")) is None
        assert eval rw_mp_onde("favor_helena") == ["cidade_oficina"]
        # A prova continua oferecida, e a cena avisa que ela vem.
        run Call("rw_mp_favor", "campus_sala", "prova:evento")
        advance until "Helena Duarte avisa pelo celular que está a caminho"
        assert eval rw_mp_onde("favor_helena") == ["campus_sala"]
        assert eval not chat_contato_disponivel("favor_helena")

    testcase helena_vai_para_a_prova_depois_da_mostra:
        $ chosen_job = "saude"
        $ im_iniciar(4)
        $ rw_mp_etapas("mostra", 3, "preparar")
        $ rw_mp_etapas("prova", 3, "preparar")
        $ favor_retornar("mostra", "evento")
        assert eval rw_mp_onde("favor_helena") == ["campus_sala"]
        assert eval favor_quem_vem(favor_alvo("prova:evento"), {"poi": "campus_sala"}) == []

    # Achado 2: a visita às camisas tira Danilo da mesa da copa.
    testcase danilo_num_lugar_so:
        parameter semana = [6, 7, 8]
        $ chosen_job, joice_conhecida = "saude", True
        $ im_iniciar(semana)
        assert eval rw_mp_onde("copa_danilo") == ["copa_mesa"]
        $ rw_mp_etapas("camisas", 4, "preparar", "retorno")
        $ favor_concluir("camisas", "sorteio")
        python:
            rw_mp_reg = _favor_ler("camisas")
            rw_mp_reg["escolhas"]["acesso"], rw_mp_reg["acesso_semana"] = True, 5
            _favor_gravar("camisas", rw_mp_reg)
        assert eval rw_mp_onde("copa_danilo") == ["favor_mercado_atelie"]
        assert eval favor_presentes("copa_mesa", semana) == ["copa_tomas", "copa_renato"]

    testcase copa_sem_danilo_na_mesa:
        $ chosen_job, joice_conhecida = "saude", True
        $ im_iniciar(7)
        $ rw_mp_etapas("copa_aterro", 5, "combinar", "conferir", "remarcar")
        $ rw_mp_etapas("camisas", 4)
        $ im_local = "copa_mesa"
        run Call("copa_visita_publica")
        advance until "O que você já revisou tá guardado"
        assert eval renpy.get_screen("say").scope["who"] == NOME_COPA_TOMAS

    testcase copa_com_a_mesa_vazia:
        $ chosen_job, joice_conhecida = "saude", True
        $ im_iniciar(7)
        $ rw_mp_etapas("copa_aterro", 3, "combinar")
        assert eval favor_presentes("copa_mesa", 7) == [] and rw_mp_onde("copa_tomas") == ["favor_orla"]
        $ im_local = "copa_mesa"
        run Call("copa_visita_publica")
        advance until "um recado do trio"
        advance until "O combinado que você ajudou a escrever tá valendo"

    # Achado 3: o painel do cineclube segue a mesma regra do fundo.
    testcase celina_na_praca_ou_no_foyer:
        $ chosen_job = "saude"
        $ im_iniciar(7)
        assert eval celina_no_foyer()
        $ rw_mp_etapas("cineclube", 5, "preparar", "evento")
        $ favor_concluir("cineclube", "sessao")
        $ favor_retornar("cineclube", "retorno")
        assert eval rw_mp_onde("favor_celina") and not celina_no_foyer()

    # Achado 4: quem responde no celular não aparece sem sinal no mapa.
    testcase solicitante_em_campo_com_celular:
        $ chosen_job = "corporativo"
        $ contato_co_solicitante = disponivel_co_solicitante = True
        $ im_iniciar(8)
        assert eval [p["frase"] for p in im_mapa_estado(8)["lugares"]["subestacao"]["pessoas"]] == ["em campo"]
        assert eval chat_contato_disponivel("co_solicitante")

    # Achado 5: a sala decide quem recebe mensagem; a cena volta como estava.
    testcase celular_segue_a_sala:
        $ chosen_job = "startup"
        $ set_available("st_mobile")
        $ im_iniciar(7)
        assert eval im_local == "mesa" and chat_contato_disponivel("st_mobile") and not chat_contato_disponivel("st_techlead")
        run Call("im_visitar", 7, "sala_vidro")
        pause until eval im_local == "sala_vidro" timeout 10
        pause 0.5
        assert eval chat_contato_disponivel("st_techlead") and not chat_contato_disponivel("st_mobile")
        $ im_encerrar(7)
        assert eval disponivel_st_mobile and not disponivel_st_techlead and im_disp_antes is None

    # Achado 6: a noite no campus começa depois do trajeto, e a agenda mostra a mesma hora.
    testcase chegada_ao_campus_depois_do_trajeto:
        parameter caso = [("corporativo", 3, "co_11_inspecao", (19, 25), "19:55–21:25"), ("startup", 2, "st_07_social", (19, 15), "19:45–21:15"), ("startup", 3, None, (13, 30), None), ("saude", 3, None, (18, 0), None)]
        $ chosen_job = caso[0]
        $ agenda_preparar_semana(caso[1])
        $ set_time(*caso[3])
        if eval caso[4]:
            assert eval agenda_janela(caso[1], "quinta") == caso[4]
        run Call("rw_mp_noite", caso[1], "quinta" if caso[4] else "terca")
        if eval caso[0] != "saude":
            advance until screen "im_transicao"
            assert eval renpy.get_screen("im_transicao").scope["desl"]["para"] == "predio_projeto"
            assert eval rw_mp_horas(renpy.get_screen("im_transicao").scope["desl"])[1] == ((19, 10) if not caso[4] else tuple(int(x) for x in caso[4][:5].split(":")))
        advance until "Você chega à sala de estudo"
        assert eval im_minutos == 90
        assert eval agenda_janela(caso[1], im_bloco_atual) == (caso[4] or "19:10–20:40")
        assert eval (game_hour, game_minute) == (tuple(int(x) for x in caso[4][:5].split(":")) if caso[4] else (19, 10))

    # Achado 7: a volta para casa e para o trabalho anda no relógio, sem gastar tempo livre.
    testcase volta_anda_o_relogio:
        parameter caso = [("startup", 2, (15, 40), "im_ir_para_casa"), ("corporativo", 4, (13, 30), "im_voltar_ao_trabalho"), ("saude", 4, (11, 30), "im_voltar_ao_trabalho")]
        $ chosen_job = caso[0]
        $ im_iniciar(caso[1])
        $ im_local = "campus_sala"
        $ rw_mp_minutos = im_minutos
        run Call(*((caso[3],) if caso[3] == "im_ir_para_casa" else (caso[3], caso[1])))
        if eval caso[0] != "saude":
            pause until screen "im_transicao"
            assert eval rw_mp_horas(renpy.get_screen("im_transicao").scope["desl"])[1] == caso[2]
        pause until eval (game_hour, game_minute) == caso[2] timeout 10
        assert eval im_minutos == rw_mp_minutos

    testcase destino_da_ultima_tarde:
        parameter rota = ["startup", "corporativo"]
        $ chosen_job = rota
        $ im_iniciar(8)
        # Tainá ainda espera no casarão. Na Vértice, o casaco ficou em casa.
        assert eval bool(im_volta_ao_trabalho(8)) == (rota == "startup")

    testcase volta_atrasada_nao_recua_a_hora:
        $ chosen_job = "corporativo"
        $ im_iniciar(4)
        $ im_local = "campus_sala"
        $ set_time(16, 0)
        run Call("im_voltar_ao_trabalho", 4)
        advance until "Passa das quatro"
        assert eval (game_hour, game_minute) == (16, 30)
        # A cena começa às 17h, mas não recua o relógio de quem voltou depois disso.
        $ set_time(17, 20)
        run Jump("co_14_comemoracao")
        advance until "Sexta-feira, fim da semana 4"
        assert eval (game_hour, game_minute) == (17, 20)

    testcase almoco_longo_ainda_chega_ao_teste:
        $ chosen_job = "startup"
        $ im_iniciar(7)
        $ im_local = "campus_sala"
        $ set_time(14, 30)
        run Call("im_voltar_ao_trabalho", 7)
        advance until "O almoço termina"
        assert eval (game_hour, game_minute) == (15, 0)
