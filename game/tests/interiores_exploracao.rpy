# Opt-in: mesmas salas e itens do jogo, sem recompensa criada pela inspeção.
init python:
    def rw_exploracao_preparar(sala, mostrar=True):
        rota = {"ambulatorio": "saude", "sala_vidro": "startup", "central": "corporativo"}.get(sala, "saude")
        store.chosen_job = rota
        renpy.hide_screen("quarto_ambiente")
        store.interior_exploracao_notas.clear()
        store.interior_exploracao_retornos.clear()
        store.interior_exploracao_selecoes.clear()
        store.caneta_emprestada_para = ""
        store.caneta_gestos.clear()
        store.interior_joice_agua_autorizada = False
        for item in ("notebook", "celular", "bloco_de_notas", "garrafinha", "caneta"):
            setattr(store, "item_" + item, True)
        store.garrafinha_cheia = True
        store.energia_semana = 8
        set_time(14, 0)
        semana = 3 if sala == "joice_casa" else 4
        if sala == "joice_casa":
            store.joice_conhecida = True
            store.contato_joice = True
            store.joice_convite_casa = True
            store.joice_entrada_semana = 1
            store.joice_visita_local = ""
        im_iniciar(semana)
        store.im_local = sala
        if sala == "quarto":
            renpy.show_screen("quarto_ambiente")
        elif mostrar:
            renpy.show_screen("im_interior", semana=semana)
        fonte = INTERIOR_SALAS[sala]["fonte"]
        if fonte:
            store.interior_inspecoes.add(fonte)

    def rw_exploracao_estado():
        return (store.im_local, store.im_minutos, store.game_hour, store.game_minute,
                store.energia_semana, set(store.registros), dict(store.aprendizagem))

default rw_exploracao_sala = "central"

label rw_exploracao_fluxo_real:
    $ rw_exploracao_preparar(rw_exploracao_sala, mostrar=False)
    $ im_mostrar_local({"poi": rw_exploracao_sala})
    # O interior é chamado pelo roteiro, como no fluxo da intermissão.
    # A inspeção parte do botão real; nenhuma tela modal extra fica por baixo.
    while True:
        call screen im_interior(im_semana_atual)
        if _return in ("mapa", "encerrar"):
            return

testsuite interiores_exploracao:
    before testcase:
        python hide:
            renpy._rw_exploracao_prefs = (persistent.texto_maior, _preferences.text_cps)
            persistent.texto_maior = False
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps = renpy._rw_exploracao_prefs
            del renpy._rw_exploracao_prefs

    testcase seis_salas_fecham_sem_voltar_ao_mapa:
        parameter sala = ["ambulatorio", "sala_vidro", "central", "quarto", "campus_sala", "cafe"]
        $ rw_exploracao_preparar(sala)
        $ rw_exploracao_antes = rw_exploracao_estado()
        run Show("interior_explorar", sala=sala)
        pause until screen "interior_explorar"
        click id "interior_lista_bloco"
        click id "interior_ler_folha"
        assert eval renpy.get_screen("interior_explorar").scope["folha"]
        assert eval renpy.get_widget("interior_explorar", "interior_lista_bloco") is None
        keysym "K_ESCAPE"
        assert screen "interior_explorar"
        assert eval not renpy.get_screen("interior_explorar").scope["folha"]
        assert eval renpy.get_widget("interior_explorar", "interior_lista_bloco") is not None
        keysym "K_ESCAPE"
        pause until not screen "interior_explorar"
        assert not screen "im_mapa"
        assert eval rw_exploracao_estado() == rw_exploracao_antes

    testcase nota_repetida_nao_faz_farm:
        $ rw_exploracao_preparar("central")
        $ rw_exploracao_antes = rw_exploracao_estado()
        run Show("interior_explorar", sala="central")
        pause until screen "interior_explorar"
        click id "interior_lista_bloco"
        click id "interior_guardar_pergunta"
        assert eval len(interior_exploracao_documentos("corporativo")) == 1
        assert eval not interior_pode_anotar("central")
        assert eval rw_exploracao_estado() == rw_exploracao_antes

    testcase garrafa_tem_estado_real:
        $ rw_exploracao_preparar("cafe")
        $ rw_exploracao_antes = rw_exploracao_estado()
        run Show("interior_explorar", sala="cafe")
        pause until screen "interior_explorar"
        click id "interior_lista_garrafa"
        click id "interior_acao_beber"
        assert eval item_garrafinha and not garrafinha_cheia
        assert screen "interior_explorar"
        click id "interior_acao_reabastecer"
        assert eval item_garrafinha and garrafinha_cheia
        assert eval rw_exploracao_estado() == rw_exploracao_antes

    testcase caneta_sai_e_volta_uma_vez:
        $ rw_exploracao_preparar("sala_vidro")
        # O checkpoint precisa conter a chamada real. Show por uma ação do
        # teste sobre a primeira fala da abertura não é uma entrada do roteiro.
        run Call("interior_explorar_sala", "sala_vidro")
        pause until screen "interior_explorar"
        click id "interior_lista_caneta"
        click id "interior_acao_emprestar"
        assert eval not item_caneta and caneta_emprestada_para == "st_mentora"
        run FileSave("rw_exploracao_emprestimo", confirm=False)
        pause 0.3
        $ caneta_emprestada_para = ""
        $ item_caneta = True
        run FileLoad("rw_exploracao_emprestimo", confirm=False)
        pause until screen "interior_explorar"
        assert eval not item_caneta and caneta_emprestada_para == "st_mentora"
        click id "interior_acao_devolver"
        assert eval item_caneta and not caneta_emprestada_para
        assert eval not interior_acao_disponivel("sala_vidro", "emprestar")

    testcase entrada_real_volta_a_mesma_sala:
        $ rw_exploracao_sala = "central"
        run Jump("rw_exploracao_fluxo_real")
        pause until screen "im_interior"
        $ rw_exploracao_antes = rw_exploracao_estado()
        click id "interior_explorar_entrada"
        pause until screen "interior_explorar"
        click id "interior_explorar_voltar"
        pause until screen "im_interior"
        assert not screen "im_mapa"
        assert eval rw_exploracao_estado() == rw_exploracao_antes

    testcase fonte_maior_preserva_folha_e_saida:
        $ rw_exploracao_preparar("campus_sala")
        $ persistent.texto_maior = True
        run Show("interior_explorar", sala="campus_sala")
        pause until screen "interior_explorar"
        click id "interior_lista_mural"
        click id "interior_ler_folha"
        assert eval renpy.get_widget("interior_explorar", "interior_explorar_fechar_folha") is not None
        keysym "K_ESCAPE"
        click id "interior_explorar_voltar"
        assert screen "im_interior"
        assert eval im_local == "campus_sala"

    testcase casa_caderno_abre_e_retorna_a_inspecao:
        $ rw_exploracao_sala = "joice_casa"
        run Jump("rw_exploracao_fluxo_real")
        pause until screen "im_interior"
        $ rw_exploracao_antes = rw_exploracao_estado()
        click id "interior_explorar_entrada"
        pause until screen "interior_explorar"
        click id "interior_hotspot_joice_caderno"
        pause until screen "joice_caderno"
        click id "joice_caderno_fechar"
        pause until screen "interior_explorar"
        assert eval 3 in joice_caderno_visto
        assert eval rw_exploracao_estado() == rw_exploracao_antes
        click id "interior_lista_referencias_cores"
        assert eval renpy.get_screen("interior_explorar").scope["selecionado"] == "referencias_cores"

    testcase casa_agua_exige_pedido_e_preserva_posse:
        $ rw_exploracao_sala = "joice_casa"
        run Jump("rw_exploracao_fluxo_real")
        pause until screen "im_interior"
        $ rw_exploracao_antes = rw_exploracao_estado()
        $ rw_exploracao_amizade = amizade_joice
        click id "interior_explorar_entrada"
        pause until screen "interior_explorar"
        click id "interior_lista_garrafa"
        click id "interior_acao_beber"
        assert eval not garrafinha_cheia and not pode_reabastecer_garrafinha()
        click id "interior_joice_pedir_agua"
        # window show pode criar uma janela vazia antes da fala. Esperar o
        # texto prova a resposta real, em vez de capturar essa transição.
        advance until "Pode encher sua garrafinha. Só deixa os desenhos deste lado da mesa, longe da água."
        assert not screen "im_interior"
        assert eval renpy.get_widget("say", "who") is not None
        screenshot rw_insp.cap("joice_casa_pedido_agua_real")
        advance until screen "interior_explorar"
        assert eval interior_joice_agua_autorizada
        click id "interior_acao_reabastecer"
        assert eval item_garrafinha and garrafinha_cheia
        assert eval amizade_joice == rw_exploracao_amizade
        assert eval rw_exploracao_estado() == rw_exploracao_antes
