# Opt-in. Capturas da partida real com o botão "Objetos desta sala" (portal, currículo,
# trajeto), em texto normal e maior. Rodar uma vez em cada versão (RW_INSPECAO_FASE=antes|depois):
#   $env:RW_INSPECAO_DIR = "X:/dev-tmp/Requirements-Whisper/<pasta>"; $env:RW_INSPECAO_FASE = "depois"
testsuite objetos_sala_modal_capturas:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            renpy._rw_omc_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            ts._test.timeout = 90
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_omc_prefs
            del renpy._rw_omc_prefs

    testcase partida_real:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        advance until screen "quarto_objetos"
        click id "quarto_pegar"
        advance until screen "quarto_objetos"
        click id "quarto_pegar"
        advance until screen "curriculo_inicial"
        pause 0.4
        screenshot rw_insp.cap("curriculo", maior)
        type "Ana"
        click id "curriculo_genero_Outro"
        click id "curriculo_continuar"
        advance until screen "choice"
        click "Responder depois"
        advance until screen "portal_vagas"
        pause 0.4
        screenshot rw_insp.cap("portal_lista", maior)
        click id "portal_comparar"
        pause 0.3
        screenshot rw_insp.cap("portal_comparar", maior)
        click id "portal_comparar_voltar"
        click id "portal_detalhes_corporativo"
        pause 0.3
        screenshot rw_insp.cap("portal_detalhe", maior)
        click id "portal_candidatar"
        pause 0.3
        screenshot rw_insp.cap("portal_confirmacao", maior)
        click id "portal_confirmar"
        advance until screen "convite_resposta"
        pause 0.3
        screenshot rw_insp.cap("convite", maior)
        click id "convite_continuar"
        advance until screen "tutorial_passo"
        pause 0.3
        screenshot rw_insp.cap("guia_passo", maior)
        click id "tutorial_pular"
        advance until eval item_garrafinha
        pause 0.5
        screenshot rw_insp.cap("sala_depois_do_portal", maior)
        advance until screen "im_transicao" timeout 60
        pause 0.4
        screenshot rw_insp.cap("trajeto_cartao", maior)
        keysym "K_RETURN"
        pause until not screen "im_transicao"
