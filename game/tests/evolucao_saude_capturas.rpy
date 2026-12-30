# Capturas do notebook da semana 6 (Saúde), em texto normal e maior. Desligada
# por padrão: roda só pelo nome, e as imagens vão para fora do repositório.
#   $env:RW_INSPECAO_DIR = "X:/dev-tmp/requirements-whisper/<tarefa>/capturas"
#   $env:RW_INSPECAO_FASE = "pc"   # ou "small", com $env:RENPY_VARIANT = "small touch"
#   & "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test evolucao_saude_capturas --savedir "<X:>/saves" --overwrite-screenshots

label rw_cap_evo_notebook:
    scene bg escritorio_interior_manha_ocupado
    call sa_evo_comparar_fichas
    "Fim da captura."
    return

testsuite evolucao_saude_capturas:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            renpy._rw_evo_cap_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            ts._test.timeout = 60
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_evo_cap_prefs
            del renpy._rw_evo_cap_prefs

    testcase ordem_insegura:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_cap_evo_notebook")
        advance until screen "choice"
        click "Só as duas fichas de antes: a recusa não deixa nada."
        pause until "Na cópia A, eu tentei cadastrar"
        pause 0.5
        screenshot rw_insp.cap("evo_nb_cena_insegura", maior)
        advance until screen "sa_evo_notebook"
        pause 0.5
        screenshot rw_insp.cap("evo_nb_insegura", maior)
        click id "sa_evo_nb_b_depois_f-demo-03"
        pause 0.3
        screenshot rw_insp.cap("evo_nb_insegura_detalhe", maior)
        click id "sa_evo_nb_continuar"
        pause 0.5
        screenshot rw_insp.cap("evo_nb_reacao_insegura", maior)

    testcase ordem_segura_com_bancada:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ sa_cadastro_aberta = True
        $ sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        $ sa_cadastro_ensaiar("nome_ausente")
        run Jump("rw_cap_evo_notebook")
        advance until screen "choice"
        click "Depende só do aviso que aparecer na tela."
        advance until screen "sa_evo_notebook"
        pause 0.5
        screenshot rw_insp.cap("evo_nb_segura", maior)
