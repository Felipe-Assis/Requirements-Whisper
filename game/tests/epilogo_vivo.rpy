# Epílogo vivo: quarto final (notebook, celular, mural, tocador), luz, convite
# de outra vaga e a foto opcional entre partidas.

label rw_epi_quarto:
    call epilogo_quarto from _rw_epi_quarto
    "Fim do teste do quarto."
    return

testsuite epilogo_vivo:
    before testcase:
        python hide:
            renpy._rw_epi_prefs = (persistent.texto_maior, persistent.rw_mural_foto, persistent.rw_finais)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    after testcase:
        $ autopiloto.desligar()
        python hide:
            persistent.texto_maior, persistent.rw_mural_foto, persistent.rw_finais = renpy._rw_epi_prefs
            del renpy._rw_epi_prefs

    # O piloto de ponta a ponta abre o resumo como consulta e ainda o lê.
    testcase piloto_le_resumo_no_quarto:
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"
        $ registrar(route_records()[0]["id"])
        $ autopiloto.ligar("startup", "primeira")
        run Jump("scene_epilogo_conquistas_final")
        pause until eval autopiloto.terminou() timeout 60
        assert eval autopiloto.relatorio()["motivo"] == "ok"
        assert eval autopiloto.relatorio()["resumo_registros"] == "Notebook: %d de 8 registros" % registros_contagem()[0]
        assert eval autopiloto.relatorio()["telas"].get("epilogo_quarto", 0) > 0
        assert not screen "resumo_rota"

    testcase nota_nos_quatro_estados:
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"
        assert eval epi_nota()["status"] == "nao_avaliado"
        assert eval "bancada ficou sem registro" in epi_nota()["frase"]
        python hide:
            original = store.projeto_avaliar
            casos = {"a": {"titulo": "Cancelar exclusão", "resultado": "aprovado", "critica": False},
                     "b": {"titulo": "Desfazer exclusão", "resultado": "falhou", "critica": True}}
            try:
                for status, trecho in (("consistente", "passaram no ensaio"),
                                       ("pendente", "Desfazer exclusão: Falha observada"),
                                       ("revisao", "falha crítica ficou registrada em Desfazer exclusão")):
                    store.projeto_avaliar = (lambda rota=None, candidato=False, st=status, cs=casos: {
                        "status": st, "casos": cs, "pendencias": ["Desfazer exclusão: Falha observada"], "revisao": 2})
                    nota = epi_nota("startup")
                    assert nota["status"] == status, nota
                    assert trecho in nota["frase"], nota
                    assert nota["evidencia"] == "1 de 2 casos aprovados no ensaio, revisão 2.", nota
                    assert nota["rotulo"] == projeto_status_texto(status), nota
            finally:
                store.projeto_avaliar = original

    testcase celular_so_dez_real_de_contato_conhecido:
        run Start()
        pause until screen "say"
        python hide:
            store.chosen_job = "startup"
            for c in ("st_mentora", "st_techlead", "joice"):
                setattr(store, "contato_" + c, True)
            store.contato_st_mobile = False
            store.amizade_st_mentora = 10.0
            store.amizade_st_techlead = 9.5
            store.amizade_st_mobile = 10.0
            store.amizade_joice = 10.0
            msgs = epi_mensagens()
            nomes = [m[0] for m in msgs]
            assert nomes == [AMIGOS_DATA["st_mentora"]["name"], AMIGOS_DATA["joice"]["name"]], msgs
            assert all(m[1] in EPI_MENSAGENS_10 for m in msgs), msgs
            # Abaixo de 10: um recado da pessoa conhecida mais próxima, nunca de desconhecido.
            store.amizade_st_mentora = 9.0
            store.amizade_st_techlead = 8.0
            store.amizade_joice = 9.5
            store.amizade_st_mobile = 10.0
            msgs = epi_mensagens()
            assert msgs == [(AMIGOS_DATA["joice"]["name"], EPI_MENSAGEM_PERTO)], msgs
            for c in ("st_mentora", "st_techlead", "joice"):
                setattr(store, "contato_" + c, False)
            assert epi_mensagens() == []
            assert "lista de contatos ainda está vazia" in epi_celular_sem_mensagem()

    testcase mural_e_lembranca_so_com_ids_seguros:
        run Start()
        pause until screen "say"
        # Cortiça vazia: as fotos de antes ficam, menores, ao lado da nova.
        $ persistent.rw_mural_foto = None
        python hide:
            store.chosen_job = "startup"
            store.cg_vistas = []
            assert epi_fotos_vistas() == ["quarto"]
            store.cg_vistas = ["j3", "u5", "s1", "favor_jantar"]
            assert epi_fotos_vistas() == ["u5"]
            store.epi_mural_cg = "u5"
            epi_guardar_lembranca()
            assert persistent.rw_mural_foto == {"rota": "startup", "cg": "u5"}
            assert epi_lembranca() == {"rota": "startup", "cg": "u5"}
            for invalido in ({"rota": "startup", "cg": "j3"}, {"rota": "outra", "cg": "u5"},
                             {"rota": "startup", "cg": "s1"}, "u5", {"rota": "startup"}):
                persistent.rw_mural_foto = invalido
                assert epi_lembranca() is None, invalido
            # Foto de favor nunca vai para o mural, mesmo se pedida.
            store.epi_mural_cg = "favor_jantar"
            persistent.rw_mural_foto = None
            epi_guardar_lembranca()
            assert persistent.rw_mural_foto is None
            epi_prender("favor_jantar")
            epi_tirar_lembranca()
            assert persistent.rw_mural_foto is None

    testcase quarto_gestos_teclado_e_toque:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ persistent.rw_mural_foto = None
        run Start()
        pause until screen "say"
        python hide:
            store.chosen_job = "startup"
            store.cg_vistas = ["u5"]
            store.contato_st_mentora = True
            store.amizade_st_mentora = 10.0
            store.epi_mural_cg = None
            store.rw_player_owned = False
        run Jump("rw_epi_quarto")
        advance until screen "epilogo_quarto"
        assert eval renpy.get_widget("epilogo_quarto", "epi_tocador") is None
        if eval rw_dc_capturar:
            pause 0.3
            screenshot rw_insp.cap("epi_quarto", maior)
        click id "epi_notebook"
        pause until screen "epilogo_painel"
        assert eval renpy.get_widget("epilogo_painel", "epi_nota_status").text[0] == "Ainda sem avaliação"
        if eval rw_dc_capturar:
            pause 0.3
            screenshot rw_insp.cap("epi_notebook", maior)
        # O resumo abre como consulta e fecha sem encerrar o quarto.
        click id "epi_resumo"
        pause until screen "resumo_rota"
        click id "retro_avancar"
        pause 0.1
        click id "retro_avancar"
        pause until eval renpy.get_widget("resumo_rota", "resumo_registros") is not None
        assert eval "de 8 registros" in renpy.get_widget("resumo_rota", "resumo_registros").text[0]
        click id "resumo_continuar"
        pause until not screen "resumo_rota"
        assert screen "epilogo_quarto"
        assert screen "epilogo_painel"
        # O botão abre na Mesa mesmo para quem deixou o notebook em Documentos, e fechar volta ao painel.
        click id "epi_mesa"
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        pause 0.2
        assert eval rw_notebook_lugar["aba"] == "documentos"
        keysym "K_ESCAPE"
        pause until not screen "notebook_registros"
        assert screen "epilogo_painel"
        click id "epi_mesa"
        pause until screen "notebook_registros"
        assert eval renpy.get_screen("notebook_registros").scope["aba"] == "mesa"
        keysym "K_ESCAPE"
        pause until not screen "notebook_registros"
        assert screen "epilogo_painel"
        click id "epi_demonstracao"
        pause until screen "projeto_painel"
        keysym "K_ESCAPE"
        pause until not screen "projeto_painel"
        assert screen "epilogo_painel"
        click id "epi_painel_fechar"
        pause until not screen "epilogo_painel"
        click id "epi_celular"
        pause until screen "epilogo_painel"
        assert eval renpy.get_widget("epilogo_painel", "epi_celular_vazio") is None
        assert eval len(epi_mensagens()) == 1
        if eval rw_dc_capturar:
            pause 0.3
            screenshot rw_insp.cap("epi_celular", maior)
        keysym "K_ESCAPE"
        pause until not screen "epilogo_painel"
        assert screen "epilogo_quarto"
        click id "epi_mural"
        pause until screen "epilogo_painel"
        click id "epi_foto_u5"
        assert eval epi_mural_cg == "u5"
        if eval rw_dc_capturar:
            pause 0.3
            screenshot rw_insp.cap("epi_mural", maior)
        click id "epi_moldura_abrir"
        pause until screen "epilogo_moldura"
        if eval rw_dc_capturar:
            pause 0.3
            screenshot rw_insp.cap("epi_moldura", maior)
        keysym "K_ESCAPE"
        pause until not screen "epilogo_moldura"
        assert screen "epilogo_painel"
        click id "epi_moldura_abrir"
        pause until screen "epilogo_moldura"
        click id "epi_moldura_fechar"
        pause until not screen "epilogo_moldura"
        click id "epi_moldura_abrir"
        pause until screen "epilogo_moldura"
        keysym "K_RETURN"
        pause until not screen "epilogo_moldura"
        click id "epi_lembranca_guardar"
        assert eval persistent.rw_mural_foto == {"rota": "startup", "cg": "u5"}
        click id "epi_lembranca_tirar"
        assert eval persistent.rw_mural_foto is None
        click id "epi_painel_fechar"
        pause until not screen "epilogo_painel"
        click id "epi_luz"
        pause until eval renpy.showing("epi_escuro")
        assert not screen "epilogo_quarto"
        advance until "Fim do teste do quarto."

    testcase apagar_luz_direto_com_tocador:
        run Start()
        pause until screen "say"
        python hide:
            store.chosen_job = "corporativo"
            store.rw_player_owned = True
        run Jump("rw_epi_quarto")
        advance until screen "epilogo_quarto"
        assert eval renpy.get_widget("epilogo_quarto", "epi_tocador") is not None
        # Aparelho real (origem="epilogo"): Esc só o esconde, e o quarto continua.
        click id "epi_tocador"
        pause until screen "music_player"
        assert eval renpy.get_screen("music_player").scope["origem"] == "epilogo"
        keysym "K_ESCAPE"
        pause until not screen "music_player"
        assert screen "epilogo_quarto"
        $ rw_player_found = ["epilogo_reflexivo"]
        $ rw_player_select("epilogo_reflexivo")
        assert eval rw_player_selected == "epilogo_reflexivo"
        $ renpy.set_focus("epilogo_quarto", "epi_notebook")
        keysym "K_RETURN"
        pause until screen "epilogo_painel"
        keysym "K_ESCAPE"
        pause until not screen "epilogo_painel"
        click id "epi_luz"
        advance until "Fim do teste do quarto."
        assert eval renpy.showing("epi_escuro")
        # Apagar a luz devolve a trilha ao roteiro.
        assert eval rw_player_selected is None

    testcase fluxo_completo_titulo_convite_e_creditos:
        run Start()
        pause until screen "say"
        $ chosen_job = "corporativo"
        run Jump("scene_epilogo_conquistas_final")
        advance until "Parabéns"
        assert screen "epilogo_titulo"
        assert eval renpy.get_widget("epilogo_titulo", "epi_titulo_estado").text[0] == "Ainda sem avaliação"
        if eval rw_dc_capturar:
            pause 0.3
            screenshot rw_insp.cap("epi_titulo", False)
        # Painel e demonstração não são obrigatórios; o desfecho e a retrospectiva passam com avanços.
        advance until screen "choice"
        click "Agradecer e guardar o plano"
        advance until screen "epilogo_quarto"
        assert not screen "epilogo_titulo"
        assert not screen "projeto_painel"
        assert not screen "resumo_rota"
        click id "epi_luz"
        advance until "o celular acende"
        assert screen "epilogo_convite"
        assert eval renpy.showing("epi_escuro")
        assert eval renpy.get_widget("epilogo_convite", "epi_convite_nome").text[0] == "ByeByeFumo · ISR-UG"
        if eval rw_dc_capturar:
            pause 0.3
            screenshot rw_insp.cap("epi_convite", False)
        advance until screen "choice"
        # O cartão sai antes do menu; a pergunta da vaga fica na fala do menu.
        assert not screen "epilogo_convite"
        assert eval "O que uma equipe precisa entender do atendimento" in renpy.get_screen("say").scope["what"]
        if eval rw_dc_capturar:
            pause 0.3
            screenshot rw_insp.cap("epi_menu_final", False)
        click "Ver os créditos"
        advance until "Projeto desenvolvido"
        assert eval not renpy.showing("epi_escuro")
        advance until screen "choice"
        assert eval renpy.showing("epi_escuro")
        click "Começar nova partida"
        advance until screen "main_menu"

    testcase encerrar_por_hoje:
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        $ epi_vaga = epi_outra_vaga()
        assert eval epi_vaga["rota"] == "startup"
        run Jump("epilogo_menu_final")
        pause until screen "choice"
        click "Encerrar por hoje"
        pause until not screen "choice"
        assert eval not renpy.showing("epi_escuro")
        assert not screen "epilogo_convite"

    testcase lembranca_na_abertura_e_remocao:
        $ persistent.rw_mural_foto = {"rota": "saude", "cg": "s4"}
        run Start()
        advance until screen "choice"
        click "Ir direto ao currículo"
        advance until "Você liga o notebook"
        pause 0.2
        assert screen "quarto_ambiente"
        assert eval epi_lembranca() == {"rota": "saude", "cg": "s4"}
        assert eval renpy.get_widget("quarto_ambiente", "quarto_foto_tirar") is not None
        if eval rw_dc_capturar:
            pause 0.3
            screenshot rw_insp.cap("epi_lembranca_abertura", False)
        click id "quarto_foto_tirar"
        assert eval persistent.rw_mural_foto is None
        pause 0.1
        assert eval renpy.get_widget("quarto_ambiente", "quarto_foto_tirar") is None
