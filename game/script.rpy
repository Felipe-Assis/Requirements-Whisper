label start:
    if user_id is None:
        $ user_id = generate_user_id()
    # scene_1_quarto salta para scene_2_escritorio, que volta (return) para cá.
    # Na saúde a chegada ao escritório acontece ali; nas outras rotas, na
    # primeira cena da própria cadeia.
    call scene_1_quarto from _scene_1_quarto
    if chosen_job == "startup":
        call rota_startup from _rota_startup
    elif chosen_job == "corporativo":
        call rota_corporativo from _rota_corporativo
    else:
        #call scene_2_escritorio from _scene_2_escritorio
        call scene_3_reuniao_inicial from _scene_3_reuniao_inicial
        call scene_4_retorno_casa from _scene_4_retorno_casa
        call im_ponto_parada(1) from _pp_saude_s1
        $ agenda_entrar_semana(2)
        call scene_5_preparacao_entrevista from _scene_5_preparacao_entrevista
        call scene_6_entrevista_stakeholders from _scene_6_entrevista_stakeholders
        call scene_7_avaliacao_requisitos from _scene_7_avaliacao_requisitos
        call scene_8_cafe_informal from _scene_8_cafe_informal
        call scene_9_retorno_casa_sem2 from _scene_9_retorno_casa_sem2
        call im_ponto_parada(2) from _pp_saude_s2
        $ agenda_entrar_semana(3)
        call agenda_noite(3, "terca") from _agenda_saude_s3_terca
        call scene_10_criacao_casos_uso from _scene_10_criacao_casos_uso
        call scene_11_almoco_equipe from _scene_11_almoco_equipe
        call scene_12_especificacao_requisitos from _scene_12_especificacao_requisitos
        call agenda_noite(3, "quinta", mesmo_dia=True) from _agenda_saude_s3_quinta
        call scene_13_retorno_casa_sem3 from _scene_13_retorno_casa_sem3
        call im_ponto_parada(3) from _pp_saude_s3
        $ agenda_entrar_semana(4)
        $ rw_app_apresentar("portal_aluno", cel_rota(), cel_semana())
        call scene_14_discussao_arquitetura from _scene_14_discussao_arquitetura
        call agenda_noite(4, "terca", mesmo_dia=False) from _agenda_saude_s4_terca
        call agenda_noite(4, "quinta", mesmo_dia=False) from _agenda_saude_s4_quinta
        call scene_15_aniversario_surpresa from _scene_15_aniversario_surpresa
        call im_ponto_parada(4) from _pp_saude_s4
        $ agenda_entrar_semana(5)
        call scene_16_reuniao_gerenciamento from _scene_16_reuniao_gerenciamento
        call scene_17_tarde_estudos_tecnicos from _scene_17_tarde_estudos_tecnicos
        call im_ponto_parada(5) from _pp_saude_s5
        $ agenda_entrar_semana(6)
        call scene_17b_resumos_ia from _scene_17b_resumos_ia
        call scene_18_codificacao_implementacao from _scene_18_codificacao_implementacao
        call im_ponto_parada(6) from _pp_saude_s6
        $ agenda_entrar_semana(7)
        call scene_19_testes_seguranca from _scene_19_testes_seguranca
        call im_ponto_parada(7) from _pp_saude_s7
        $ agenda_entrar_semana(8)
        call scene_20_deploy_final from _scene_20_deploy_final
        call scene_21_avaliacao_final from _scene_21_avaliacao_final
    call scene_epilogo_conquistas_final from _scene_epilogo_conquistas_final
    # "Encerrar por hoje" já fecha a noite no quarto; daqui volta ao menu principal.
    return
