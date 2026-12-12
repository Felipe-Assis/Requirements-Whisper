# Ações físicas usam os mesmos itens e o mesmo calendário do jogo.
# O runner avalia assert eval duas vezes; ações são executadas antes da asserção.
label rw_teste_emprestimo_caneta:
    call objeto_emprestimo_caneta("st_mentora")
    "Anotação do encontro."
    call objeto_devolver_caneta("st_mentora")
    "Fim do teste do empréstimo."
    return

testsuite objetos_uso:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"
        $ item_caneta = True
        $ item_garrafinha = True

    testcase agua_nao_da_recompensa:
        $ rw_antes = (energia_semana, amizade_st_mentora, game_hour, game_minute, im_minutos)
        $ rw_acao_resultado = garrafinha_cheia and beber_agua()
        assert eval rw_acao_resultado
        assert eval not garrafinha_cheia and item_garrafinha
        $ rw_acao_resultado = not beber_agua()
        assert eval rw_acao_resultado
        assert eval rw_antes == (energia_semana, amizade_st_mentora, game_hour, game_minute, im_minutos)

    testcase reabastecer_so_no_cafe_aberto_da_semana:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ garrafinha_cheia = False
        $ im_local = "cafe"
        $ rw_acao_resultado = not reabastecer_garrafinha()
        assert eval rw_acao_resultado
        $ im_semana_atual = 1
        assert eval pode_reabastecer_garrafinha()
        $ rw_acao_resultado = reabastecer_garrafinha() and garrafinha_cheia
        assert eval rw_acao_resultado
        $ rw_acao_resultado = not reabastecer_garrafinha()
        assert eval rw_acao_resultado
        $ beber_agua()
        $ im_local = "mesa" if rota != "corporativo" else "baia"
        $ rw_acao_resultado = not reabastecer_garrafinha()
        assert eval rw_acao_resultado
        $ im_local = "cafe"
        $ im_semana_atual = 99
        $ rw_acao_resultado = not reabastecer_garrafinha()
        assert eval rw_acao_resultado

    testcase emprestimo_presencial_sem_duplicata:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ rw_destinatario, rw_local = {"saude": ("developer_requirements", "mesa"), "startup": ("st_mentora", "sala_vidro"), "corporativo": ("co_mentora", "cafe")}[rota]
        $ im_semana_atual = 1
        $ im_local = "inexistente"
        $ rw_acao_resultado = not emprestar_caneta(rw_destinatario)
        assert eval rw_acao_resultado
        $ im_local = rw_local
        $ rw_antes = (energia_semana, get_friendship_point(rw_destinatario), game_hour, game_minute, im_minutos)
        $ rw_acao_resultado = emprestar_caneta(rw_destinatario)
        assert eval rw_acao_resultado
        assert eval not item_caneta and caneta_emprestada_para == rw_destinatario
        $ rw_acao_resultado = not emprestar_caneta(rw_destinatario)
        assert eval rw_acao_resultado
        $ rw_acao_resultado = not devolver_caneta("st_mobile")
        assert eval rw_acao_resultado
        $ rw_acao_resultado = devolver_caneta(rw_destinatario)
        assert eval rw_acao_resultado
        assert eval item_caneta and not caneta_emprestada_para
        assert eval caneta_gestos == {rw_destinatario}
        $ rw_acao_resultado = not devolver_caneta(rw_destinatario) and not emprestar_caneta(rw_destinatario)
        assert eval rw_acao_resultado
        assert eval rw_antes == (energia_semana, get_friendship_point(rw_destinatario), game_hour, game_minute, im_minutos)

    testcase recusa_preserva_item:
        $ im_semana_atual = 1
        $ im_local = "sala_vidro"
        run Jump("rw_teste_emprestimo_caneta")
        advance until screen "choice"
        click "Continuar com a minha caneta"
        advance until "Fim do teste do empréstimo."
        assert eval item_caneta and not caneta_emprestada_para and not caneta_gestos

    testcase emprestimo_sobrevive_save_e_devolve:
        $ im_semana_atual = 1
        $ im_local = "sala_vidro"
        run Jump("rw_teste_emprestimo_caneta")
        advance until screen "choice"
        click "Emprestar a caneta"
        advance until "Anotação do encontro."
        assert eval not item_caneta
        run FileSave("rw_objetos_emprestimo", confirm=False)
        pause 0.3
        $ devolver_caneta("st_mentora")
        run FileLoad("rw_objetos_emprestimo", confirm=False)
        pause until screen "say"
        assert eval not item_caneta and caneta_emprestada_para == "st_mentora"
        advance until "Fim do teste do empréstimo."
        assert eval item_caneta and not caneta_emprestada_para and "st_mentora" in caneta_gestos

    testcase caneta_da_copa_volta_na_implantacao:
        $ chosen_job = "corporativo"
        $ im_iniciar(8)
        $ im_local = "cafe"
        $ rw_acao_resultado = interior_acao("cafe", "emprestar")
        assert eval rw_acao_resultado and not item_caneta and caneta_emprestada_para == "co_mentora"
        run Jump("co_18_implantacao_avaliacao")
        advance until "Você guarda a caneta na mochila."
        assert eval item_caneta and not caneta_emprestada_para and caneta_gestos == {"co_mentora"}

    testcase garrafa_modal_volta_para_mochila:
        run Show("inventory_screen")
        click id "inv_garrafinha"
        pause until screen "objeto_uso"
        click id "objeto_beber"
        assert screen "objeto_uso"
        assert eval not garrafinha_cheia and item_garrafinha
        keysym "K_ESCAPE"
        assert not screen "objeto_uso"
        assert screen "inventory_screen"
        keysym "K_ESCAPE"
        assert not screen "inventory_screen"

    testcase devolver_aceita_rollback:
        $ im_semana_atual = 1
        $ im_local = "sala_vidro"
        run Jump("rw_teste_emprestimo_caneta")
        advance until screen "choice"
        click "Emprestar a caneta"
        advance until "Você guarda a caneta na mochila."
        assert eval item_caneta and caneta_gestos == {"st_mentora"}
        run Rollback()
        pause until eval caneta_emprestada_para == "st_mentora"
        assert eval not item_caneta and not caneta_gestos
        advance until "Fim do teste do empréstimo."
        assert eval item_caneta and caneta_gestos == {"st_mentora"}

    testcase caneta_modal_nao_oferece_npc_distante:
        run Show("inventory_screen")
        click id "inv_caneta"
        pause until screen "objeto_uso"
        assert eval renpy.get_widget("objeto_uso", "objeto_beber") is None
        assert eval not caneta_emprestada_para and item_caneta
        keysym "K_i"
        assert screen "inventory_screen"
