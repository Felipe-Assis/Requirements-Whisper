# rota_corporativo.rpy
# Cadeia de cenas da rota Corporativo (chamada por label start em script.rpy
# quando chosen_job == "corporativo"). Uma label por arquivo, em ordem.
# Tempo livre (docs/design/intermissoes-corporativo.md, seção 2.0): as semanas
# 1 a 4 e 8 entram aqui na cadeia; as semanas 5, 6 e 7 entram dentro de
# co_15, co_16 e co_17, antes do cartão "Fim da Semana". O ponto de parada vem
# logo depois da cena que mostra o cartão de cada semana (1 a 7).

label rota_corporativo:
    call co_01_chegada from _co_01_chegada
    call co_02_ciclo_legado from _co_02_ciclo_legado
    call im_intermissao(1) from _im_corporativo_s1
    call co_03_casa_sem1 from _co_03_casa_sem1
    call im_ponto_parada(1) from _pp_corporativo_s1
    $ agenda_entrar_semana(2)
    call co_04_preparacao from _co_04_preparacao
    call agenda_noite(2, "terca", mesmo_dia=False) from _agenda_corporativo_s2_terca
    call co_05_entrevista from _co_05_entrevista
    call co_06_avaliacao from _co_06_avaliacao
    call agenda_noite(2, "quinta", mesmo_dia=True) from _agenda_corporativo_s2_quinta
    call co_07_cafe from _co_07_cafe
    call im_intermissao(2) from _im_corporativo_s2
    call co_08_casa_sem2 from _co_08_casa_sem2
    call im_ponto_parada(2) from _pp_corporativo_s2
    $ agenda_entrar_semana(3)
    call co_09_historias from _co_09_historias
    call co_10_almoco from _co_10_almoco
    call agenda_noite(3, "terca", mesmo_dia=True) from _agenda_corporativo_s3_terca
    call co_11_inspecao from _co_11_inspecao
    call agenda_noite(3, "quinta", mesmo_dia=True) from _agenda_corporativo_s3_quinta
    call im_intermissao(3) from _im_corporativo_s3
    call co_12_casa_sem3 from _co_12_casa_sem3
    call im_ponto_parada(3) from _pp_corporativo_s3
    $ agenda_entrar_semana(4)
    $ rw_app_apresentar("portal_aluno", cel_rota(), cel_semana())
    call co_13_arquitetura from _co_13_arquitetura
    call agenda_noite(4, "terca", mesmo_dia=True) from _agenda_corporativo_s4_terca
    call agenda_noite(4, "quinta", mesmo_dia=False) from _agenda_corporativo_s4_quinta
    call im_intermissao(4) from _im_corporativo_s4
    call co_14_comemoracao from _co_14_comemoracao
    call im_ponto_parada(4) from _pp_corporativo_s4
    $ agenda_entrar_semana(5)
    call co_15_gestao from _co_15_gestao
    call im_ponto_parada(5) from _pp_corporativo_s5
    $ agenda_entrar_semana(6)
    call co_16_codificacao from _co_16_codificacao
    call im_ponto_parada(6) from _pp_corporativo_s6
    $ agenda_entrar_semana(7)
    call co_17_testes_seguranca from _co_17_testes_seguranca
    call im_ponto_parada(7) from _pp_corporativo_s7
    $ agenda_entrar_semana(8)
    call im_intermissao(8) from _im_corporativo_s8
    call co_18_implantacao_avaliacao from _co_18_implantacao_avaliacao
    return
