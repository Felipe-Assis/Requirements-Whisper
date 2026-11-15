# Opt-in. Capturas de portal, currículo, guia e dispositivos (E3/E4) no motor,
# em texto normal e maior. Saída fora do repositório (RW_INSPECAO_DIR).
#   $env:RW_INSPECAO_DIR = "X:/dev-tmp/Requirements-Whisper/<pasta>"
testsuite dispositivos_capturas:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            renpy._rw_disp_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            ts._test.timeout = 60
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ player_name = "Ana"
        $ player_gender = "Feminino"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_disp_prefs
            del renpy._rw_disp_prefs

    testcase abertura:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_curriculo_teste")
        pause until screen "curriculo_inicial"
        pause 0.3
        screenshot rw_insp.cap("curriculo_vazio", maior)
        type "Ana Beatriz"
        click id "curriculo_genero_Feminino"
        pause 0.2
        screenshot rw_insp.cap("curriculo_preenchido", maior)
        run Jump("rw_portal_teste")
        pause until screen "portal_vagas"
        pause 0.3
        screenshot rw_insp.cap("portal_lista", maior)
        click id "portal_detalhes_saude"
        pause 0.3
        screenshot rw_insp.cap("portal_detalhe_saude", maior)
        click id "portal_detalhe_voltar"
        click id "portal_detalhes_startup"
        pause 0.3
        screenshot rw_insp.cap("portal_detalhe_startup", maior)
        click id "portal_detalhe_voltar"
        click id "portal_detalhes_corporativo"
        pause 0.3
        screenshot rw_insp.cap("portal_detalhe_corporativo", maior)
        click id "portal_candidatar"
        pause 0.3
        screenshot rw_insp.cap("portal_confirmacao", maior)
        click id "portal_confirm_voltar"
        click id "portal_comparar"
        pause 0.3
        screenshot rw_insp.cap("portal_comparar", maior)

    testcase guia:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ add_to_inventory("mochila")
        $ add_to_inventory("notebook")
        $ add_to_inventory("celular")
        $ add_to_inventory("caneta")
        $ add_to_inventory("bloco_de_notas")
        $ renpy.show_screen("inventory_button")
        run Jump("rw_tutorial_teste")
        pause until screen "tutorial_passo"
        pause 0.4
        screenshot rw_insp.cap("guia_1_mochila", maior)
        click id "tutorial_proximo"
        pause 0.4
        screenshot rw_insp.cap("guia_2_kit", maior)
        click id "tutorial_proximo"
        pause 0.4
        screenshot rw_insp.cap("guia_3_celular", maior)
        click id "tutorial_proximo"
        pause 0.4
        screenshot rw_insp.cap("guia_4_disponibilidade", maior)
        click id "tutorial_proximo"
        pause 0.4
        screenshot rw_insp.cap("guia_5_notebook", maior)
        click id "tutorial_proximo"
        pause 0.4
        screenshot rw_insp.cap("guia_6_retorno", maior)
