# fotos_guia.rpy — copiado por suites.py para game/tests/ de uma cópia descartável.
# Três prints do guia que nenhuma suíte do jogo tira.

label guia_foto_largo:
    $ favor_cena_limpar()
    $ cam25_corta()
    $ renpy.show("bg favor_ladeira_largo", what=ladeira_quadro(animar=True))
    window hide
    $ renpy.pause(60, hard=True)
    return

testsuite guia_fotos:
    enabled False
    before testcase:
        $ _test.timeout = 120
        $ persistent.texto_maior = False
        $ _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ player_name = "Ana"

    after testcase:
        $ _test.timeout = 5

    testcase quarto:
        run Jump("abertura_manha")
        advance until screen "choice"
        click "Desligar o despertador"
        pause until "Você pediu pra eu te acordar"
        pause 3.5
        screenshot rw_insp.cap("quarto_contraplano")

    testcase sair:
        run Quit(confirm=True)
        pause until screen "confirm"
        pause 0.5
        screenshot rw_insp.cap("sair_confirmar")
        run Hide("confirm")

    testcase largo:
        $ set_time(15, 0)
        run Hide("quarto_ambiente")
        run Jump("guia_foto_largo")
        pause until eval renpy.showing("bg favor_ladeira_largo")
        pause 1.0
        screenshot rw_insp.cap("ladeira_largo")
