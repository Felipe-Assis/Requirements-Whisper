# Saves feitos antes dos planos do campus e das histórias de Joice. Mesmo preparo de
# compatibilidade_planos.rpy: copie este arquivo para 26e1753e, compile e rode g1_saves_base;
# passe o jogo atual por cima, mantendo os .rpyc, e rode g1_saves_carregado com o mesmo --savedir.
label rw_compat_g1:
    $ player_name, chosen_job, im_semana_atual, im_local = "Ana", "saude", rw_cg1_semana, rw_cg1_poi
    $ im_bloco_atual, joice_conhecida, joice_convite_casa = "principal", True, True
    python:
        for cid in AMIGOS_DATA:
            setattr(store, "contato_" + cid, True)
    $ joice_encontros, joice_entrada_semana, joice_visita_local = {}, 1, ""
    $ set_time(rw_cg1_hora, 0)
    $ im_mostrar_local({"poi": rw_cg1_poi})
    "Antes da cena."
    $ favor_iniciar(rw_cg1_favor) if rw_cg1_favor else None
    $ favor_escolher("prova", "estudo", "simulado") if rw_cg1_id == "prova_evento" else None
    call expression rw_cg1_label pass (*([rw_cg1_etapa] if rw_cg1_etapa else [])) from _rw_compat_g1
    "Depois da cena."
    return

define RW_CG1_CASOS = [
    ("mostra_preparar", "favor_historia_mostra", "preparar", "mostra", 3, "campus_sala", 15, "Semana que vem, na Mar"),
    ("mostra_evento", "favor_historia_mostra", "evento", "mostra", 4, "cidade_oficina", 15, "Ainda temos os cart"),
    ("prova_dia", "favor_historia_prova", "preparar", "prova", 3, "campus_sala", 15, "Dois casos curtos"),
    ("prova_noite", "favor_historia_prova", "preparar", "prova", 3, "campus_sala", 19, "Dois casos curtos"),
    ("prova_evento", "favor_historia_prova", "evento", "prova", 4, "campus_sala", 11, "No topo do seu resumo"),
    ("concurso_continuidade", "favor_historia_concurso_joice", "continuidade", "concurso_joice", 8, "favor_mercado_atelie", 15, "Olha como a dobra"),
    ("campus_preparar", "favor_historia_campus_avesso", "preparar", "campus_avesso", 4, "campus_sala", 15, "Agora o cartaz"),
    ("campus_evento", "favor_historia_campus_avesso", "evento", "campus_avesso", 6, "campus_sala", 15, "Ele recebeu decora"),
    ("foto_preparar", "favor_historia_foto_joice", "preparar", "foto_joice", 6, "favor_orla", 15, "Queria uma foto em que"),
    ("jardim", "favor_jardim_joice", "conhecer", None, 3, "joice_casa", 15, "Pode vir comigo"),
    ("joice_cafe", "joice_encontro", None, None, 2, "joice_cafe", 15, "Agora me conta: quer falar"),
    ("joice_casa", "joice_encontro", None, None, 3, "joice_casa", 15, "Estou tentando fazer uma pe"),
]

testsuite g1_saves_base:
    enabled False
    before testcase:
        $ _test.timeout = 45.0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0
        run Start()
        pause until screen "say"

    testcase grava:
        # O parâmetro é lido antes dos defines: aqui só cabe o número do caso.
        parameter n = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
        $ rw_cg1_id, rw_cg1_label, rw_cg1_etapa, rw_cg1_favor, rw_cg1_semana, rw_cg1_poi, rw_cg1_hora, rw_cg1_fala = RW_CG1_CASOS[n]
        run Jump("rw_compat_g1")
        advance until eval rw_cg1_fala in (_last_say_what or "")
        run FileSave(rw_cg1_id, page="g1", confirm=False)
        pause 0.3
        assert eval renpy.can_load("g1-" + rw_cg1_id)

testsuite g1_saves_carregado:
    enabled False
    before testcase:
        $ _test.timeout = 45.0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    testcase abre:
        parameter n = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
        run FileLoad(RW_CG1_CASOS[n][0], page="g1", confirm=False)
        pause until eval RW_CG1_CASOS[n][7] in (_last_say_what or "")
        pause 1.0
        $ rw_planos_foto("g1-" + RW_CG1_CASOS[n][0] + "-0")
        advance until eval renpy.get_screen("choice") or RW_CG1_CASOS[n][7] not in (_last_say_what or "")
        pause 1.0
        $ rw_planos_foto("g1-" + RW_CG1_CASOS[n][0] + "-1")
        if screen "choice":
            click id "choice_opcao_0"
            pause 1.0
            $ rw_planos_foto("g1-" + RW_CG1_CASOS[n][0] + "-2")
