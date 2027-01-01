# fotos_guia.rpy — copiado por suites.py para game/tests/ de uma cópia descartável.
# Prints do guia que nenhuma suíte do jogo tira.

init 1002 python:
    def guia_sem_avisos():
        if hud_fila.itens:
            del hud_fila.itens[:]
            renpy.restart_interaction()

    if __import__("os").environ.get("RW_GUIA_SEM_AVISOS"):
        config.periodic_callbacks.append(guia_sem_avisos)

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
        # A câmera leva três segundos para abrir o quarto.
        pause 5.0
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

    testcase idioma:
        $ rw_lig_preparar("corporativo", 6)
        $ show_clock, inventory_enabled = True, True
        run Language("english")
        run Jump("co_16b_regra")
        advance until screen "choice"
        pause 3.0
        screenshot rw_insp.cap("idioma_ingles")
        run Language(None)
        # Com a pergunta aberta, o motor de testes passa e não fecha.
        run MainMenu(confirm=False)
        pause until screen "main_menu"
