# rota_startup.rpy
# Cadeia de cenas da rota Startup (chamada por label start em script.rpy
# quando chosen_job == "startup"). Uma label por arquivo, em ordem.
# Tempo livre: semanas 1 a 4 aqui, entre cenas; semanas 5 a 8 dentro da
# st_15 a st_18. Pontos de parada depois do fim de cada semana (1 a 7).
# docs/design/intermissoes-startup.md, seção 2.

label rota_startup:
    call st_01_chegada from _st_01_chegada
    call st_02_reuniao_ciclo from _st_02_reuniao_ciclo
    call im_intermissao(1) from _im_startup_s1
    call st_03_casa_sem1 from _st_03_casa_sem1
    call im_ponto_parada(1) from _pp_startup_s1
    $ agenda_entrar_semana(2)
    call st_04_preparacao from _st_04_preparacao
    call st_05_entrevista from _st_05_entrevista
    call st_06_classificacao from _st_06_classificacao
    call agenda_noite(2, "terca", mesmo_dia=True) from _agenda_startup_s2_terca
    call st_07_social from _st_07_social
    call agenda_noite(2, "quinta", mesmo_dia=True) from _agenda_startup_s2_quinta
    call im_intermissao(2) from _im_startup_s2
    call st_08_casa_sem2 from _st_08_casa_sem2
    call im_ponto_parada(2) from _pp_startup_s2
    $ agenda_entrar_semana(3)
    call st_09_historias from _st_09_historias
    call st_10_almoco from _st_10_almoco
    call agenda_noite(3, "terca", mesmo_dia=True) from _agenda_startup_s3_terca
    call st_11_inspecao from _st_11_inspecao
    call agenda_noite(3, "quinta", mesmo_dia=False) from _agenda_startup_s3_quinta
    call im_intermissao(3) from _im_startup_s3
    call st_12_casa_sem3 from _st_12_casa_sem3
    call im_ponto_parada(3) from _pp_startup_s3
    $ agenda_entrar_semana(4)
    $ rw_app_apresentar("portal_aluno", cel_rota(), cel_semana())
    call st_13_arquitetura from _st_13_arquitetura
    call agenda_noite(4, "terca", mesmo_dia=False) from _agenda_startup_s4_terca
    call agenda_noite(4, "quinta", mesmo_dia=False) from _agenda_startup_s4_quinta
    call im_intermissao(4) from _im_startup_s4
    call st_14_comemoracao from _st_14_comemoracao
    call st_sabado_semana4 from _st_sabado_semana4
    call im_ponto_parada(4) from _pp_startup_s4
    $ agenda_entrar_semana(5)
    call st_15_gestao from _st_15_gestao
    call im_ponto_parada(5) from _pp_startup_s5
    $ agenda_entrar_semana(6)
    call st_16_codificacao from _st_16_codificacao
    call im_ponto_parada(6) from _pp_startup_s6
    $ agenda_entrar_semana(7)
    call st_17_testes_seguranca from _st_17_testes_seguranca
    call im_ponto_parada(7) from _pp_startup_s7
    $ agenda_entrar_semana(8)
    call st_18_lancamento from _st_18_lancamento
    return
