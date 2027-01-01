# fotos_guia.rpy — copiado por suites.py para game/tests/ de uma cópia descartável.
# Prints do guia que nenhuma suíte do jogo tira.

init 1002 python:
    def guia_sem_avisos():
        if hud_fila.itens:
            del hud_fila.itens[:]
            renpy.restart_interaction()

    if __import__("os").environ.get("RW_GUIA_SEM_AVISOS"):
        config.periodic_callbacks.append(guia_sem_avisos)

testsuite guia_titulo:
    enabled False
    testcase varanda:
        pause until screen "main_menu"
        $ rw_ti_so_mouse_do_teste(True)
        $ persistent.rw_finais = None
        $ persistent.vida_movimento = True
        run Language(None)
        run ShowMenu("main_menu")
        move pos (1000, 30)
        pause 2.0
        screenshot rw_insp.cap("titulo")
        $ persistent.rw_finais = {"carreira": ["convite"], "vida": ["turma"], "faixas": {"saude": "S"}}
        $ renpy.restart_interaction()
        pause until id "nav_finais"
        move id "nav_finais"
        pause 1.6
        screenshot rw_insp.cap("titulo_foco")
        click id "nav_finais"
        pause until screen "finais_album"
        pause 0.8
        screenshot rw_insp.cap("titulo_album")
        click id "album_fechar"
        $ rw_ti_so_mouse_do_teste(False)

testsuite guia_celular:
    enabled False
    testcase preferencias:
        pause until screen "main_menu"
        run ShowMenu("preferences", pagina="texto")
        pause until screen "preferences"
        pause 0.8
        screenshot rw_insp.cap("celular_texto")
        keysym "K_ESCAPE"

    testcase em_pe:
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        assert eval celular_pe_tem() and renpy.variant("touch")
        $ rw_celular_preparar("startup")
        $ rw_cel_pessoas("startup")
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        $ rw_pe_abrir("app_papo")
        pause until screen "app_papo"
        pause 0.8
        assert eval celular_pe_estado()["centro"] == 0.5
        screenshot rw_insp.cap("celular_pe")

label guia_foto_largo:
    $ favor_cena_limpar()
    $ cam25_corta()
    $ _luz = ladeira_luz()
    $ _vista = ladeira_fundo("favor_ladeira_largo", _luz, giz="metade" if _luz == "_noite" else None)
    $ renpy.show("bg favor_ladeira_largo" + _luz, what=_vista)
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

    testcase foto_e_mural:
        $ rw_final.com_filme("saude")
        $ rw_final.mural()
        run Call("rw_convivio_jogo", "foto", "saude")
        advance until screen "jc_foto_tela" timeout 30
        click id "jc_quadro_5"
        pause 0.6
        screenshot rw_insp.cap("equipe_tira")
        click id ("jc_quadro_%d" % foto_boas("saude")[0])
        pause 0.6
        screenshot rw_insp.cap("equipe_junta")
        click id "jc_fica"
        pause until screen "jc_foto_fim"
        pause 1.0
        screenshot rw_insp.cap("equipe_escolhida")
        click id "jc_continuar"
        pause until screen "say"
        run Jump("rw_teste_final_quarto")
        advance until screen "epilogo_quarto" timeout 30
        click id "epi_mural"
        pause until screen "epilogo_painel"
        click id ("epi_foto_" + jc_foto_id("saude", jc_feitos["foto"]))
        click id "epi_lembranca_guardar"
        pause 0.8
        screenshot rw_insp.cap("equipe_mural")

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
        parameter (hora, nome) = [(15, "ladeira_largo"), (19, "favor_robo_vista")]
        $ set_time(hora, 0)
        run Hide("quarto_ambiente")
        run Jump("guia_foto_largo")
        pause until eval renpy.showing("bg favor_ladeira_largo" + ladeira_luz())
        pause 1.0
        screenshot rw_insp.cap(nome)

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
