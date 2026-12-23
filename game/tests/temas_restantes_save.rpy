# Save da versão anterior (80b1ce68), gravado com a suíte abaixo naquela cópia:
#   parada da semana 5 da Saúde e começo da st_16, FileSave na página "restantes80b".
# Rode com o mesmo --savedir exclusivo. Os trechos novos precisam entrar no caminho do save antigo.
testsuite temas_restantes_save:
    enabled False
    setup:
        $ renpy._rw_tr_pular = persistent.im_pular
    teardown:
        $ persistent.im_pular = renpy._rw_tr_pular
        $ del renpy._rw_tr_pular
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0
        $ persistent.im_pular = True
    testcase saude:
        run FileLoad("saude", page="restantes80b", confirm=False)
        pause until screen "im_parada"
        assert eval momentos_vistos == [] and cartaz_sopa_pronto is None and mj_jogo == ""
        click id "im_parada_continuar"
        advance until "Senta aqui com a gente"
    testcase startup:
        run FileLoad("startup", page="restantes80b", confirm=False)
        pause until screen "say"
        assert eval momentos_vistos == [] and "st_vc_trava" not in aprendizagem
        # Ponto de retorno da cena de Joice, dentro da st_16 que o save trouxe.
        run Jump("_joice_projeto_startup")
        advance until "Boa tarde, pessoal! Para tudo"
