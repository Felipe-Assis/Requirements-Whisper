# Teste opt-in com capturas isoladas da mochila e do painel da garrafa.
testsuite edson_garrafa_20261115:
    enabled False
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"
        $ item_garrafinha = True
        $ garrafinha_cheia = True
        $ im_semana_atual = 1
        $ im_local = "cafe"

    testcase garrafa_mochila_e_painel:
        run Show("inventory_screen")
        pause until screen "inventory_screen"
        screenshot rw_insp.cap("mochila_cheia")
        click id "inv_garrafinha"
        pause until screen "objeto_uso"
        screenshot rw_insp.cap("garrafa_cheia")
        click id "objeto_beber"
        assert eval not garrafinha_cheia and item_garrafinha
        screenshot rw_insp.cap("garrafa_vazia")
        click id "objeto_voltar"
        pause until screen "inventory_screen"
        screenshot rw_insp.cap("mochila_vazia")
        click id "inv_garrafinha"
        pause until screen "objeto_uso"
        click id "objeto_reabastecer"
        assert eval garrafinha_cheia and item_garrafinha
        screenshot rw_insp.cap("garrafa_reabastecida")
