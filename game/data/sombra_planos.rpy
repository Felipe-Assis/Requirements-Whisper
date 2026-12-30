# Deslocamento da ponta em pixels da pose (x, y), cor no piso e opacidade.
# No sol e sob os postes a sombra é mais marcada. Luz difusa pede projeção curta.
init 10 python hide:
    store.SOMBRA_PLANOS = {}

    def pisos(raio, cor, forca, nomes):
        for nome in nomes.split():
            store.SOMBRA_PLANOS[nome] = (raio, cor, forca)

    pisos((-790, 130), (68, 39, 45), .60, """
        escritorio_interior_tarde escritorio_interior_manha escritorio_interior_manha_ocupado
        escritorio_interior_tarde_ocupado escritorio_interior_vazio escritorio_interior_festa
    """)
    pisos((-285, 102), (48, 40, 45), .36, """
        escritorio_interior_noite escritorio_interior_noite_ocupado escritorio_manha_quadro
        escritorio_tarde_quadro escritorio_medica escritorio_chegada_perto
    """)
    pisos((-670, 155), (59, 36, 32), .60, """
        startup_coworking_aberto startup_coworking_manha startup_coworking_tarde
        startup_coworking_parede startup_coworking_parede_tarde
    """)
    pisos((-305, 96), (50, 36, 36), .36, "startup_coworking_noite casarao_reuniao_dia demo_day_coxia")
    pisos((-610, 168), (51, 45, 49), .60, "startup_terraco_dia")
    pisos((360, 122), (24, 20, 38), .36, "startup_terraco_noite startup_terraco_mureta startup_terraco_apagado")
    pisos((-385, 116), (26, 26, 38), .36, """
        compasso_escritorio_aberto compasso_escritorio_manha compasso_escritorio_tarde
        compasso_escritorio_manha_ocupado compasso_escritorio_tarde_ocupado compasso_escritorio_festa
        compasso_escritorio_quadro_manha compasso_escritorio_quadro_tarde
    """)
    pisos((-242, 90), (26, 26, 38), .36, """
        compasso_escritorio_noite compasso_escritorio_noite_ocupado torre_reuniao_dia
        torre_cab_noite sala_arquivo_tarde sala_servidores copa_torre_tarde
    """)
    pisos((242, 90), (26, 26, 38), .36, "torre_cab_dia")
    pisos((-240, 82), (38, 32, 42), .36, """
        central_atendimento_manha central_atendimento_tarde refeitorio_torre_tarde refeitorio_torre_tarde_ocupado
    """)
    pisos((240, 82), (38, 32, 42), .36, """
        central_atendimento_noite refeitorio_torre_noite refeitorio_torre_noite_ocupado
    """)
    pisos((590, 192), (21, 18, 35), .60, "ponto_noite ponto_noite_onibus")
    pisos((-128, 58), (66, 47, 42), .36, "cafe_torre_terreo_dia cafe_torre_terreo_noite")
    pisos((302, 103), (50, 36, 45), .36, """
        campus_sala_quadro campus_sala_quadro_noite campus_sala_dia mostra_palco mostra_auditorio atelie_livre atelie_livre_noite
        atelie_livre_camisas atelie_livre_camisas_noite favor_mercado_salao favor_mercado_salao_noite
        laboratorio_noite laboratorio_visita_noite laboratorio_noite_ativo
    """)
    pisos((-302, 103), (50, 36, 45), .36, "laboratorio_dia laboratorio_visita_dia laboratorio_dia_ativo")
    pisos((-555, 165), (49, 41, 52), .60, """
        favor_praca_feira_ocupada favor_praca_manha favor_praca_tarde favor_orla_manha favor_orla_tarde
        copa_aterro_dia cafe_esquina_exterior_dia pontes_rua pontes_calcada favor_jardim_joice
    """)
    pisos((480, 156), (23, 21, 36), .60, """
        favor_praca_feira_ocupada_noite favor_praca_noite favor_orla_noite copa_aterro_noite
        pontes_rua_noite pontes_calcada_noite favor_jardim_joice_noite
    """)
    pisos((-320, 110), (37, 33, 47), .36, """
        favor_aterro_abrigo favor_aterro_abrigo_exposicao favor_aterro_abrigo_noite
        varal_corda varal_corda_noite favor_jardim_joice_chuva favor_praca_feira favor_praca_feira_noite favor_pontes_entrada favor_pontes_entrada_noite
    """)
    pisos((220, 90), (53, 39, 43), .36, """
        refeitorio_tarde_ocupado refeitorio_noite_ocupado refeitorio_tarde refeitorio_noite
        cafe_casarao_dia cafe_casarao_tarde cafe_esquina_chuva_noite
        favor_mercado_atelie favor_mercado_atelie_noite favor_galeria_oficina_g3
    """)
    pisos((-220, 90), (53, 39, 43), .36, """
        saude_recepcao_dia saude_recepcao_noite saude_atendimento_dia saude_atendimento_noite
        empresa_cafe_manha empresa_cafe_tarde empresa_cafe_noite
        cafe_casarao_noite favor_pontes_sala_janela favor_pontes_sala_janela_noite
        favor_pontes_sala_fazer favor_pontes_sala_fazer_noite favor_galeria_artistas_g3 favor_galeria_artistas_g3_noite
        favor_pontes_fazer_g3 favor_pontes_fazer_g3_noite favor_galeria_oficina_g3_noite
        joice_casa_chuva_noite joice_casa_vela
    """)
    pisos((-210, 78), (53, 39, 43), .36, "cafe_esquina_manha cafe_esquina_tarde cafe_esquina_chuva")
    pisos((210, 78), (53, 39, 43), .36, """
        cafe_esquina_noite
        favor_galeria_corredor favor_galeria_corredor_noite favor_cine_foyer favor_cine_foyer_noite
        favor_republica_cozinha favor_republica_cozinha_noite favor_republica_porta favor_republica_porta_noite
        joice_casa_dia joice_casa_tarde joice_casa_noite joice_casa_chuva cozinha_noite cozinha_noite_mesa
        favor_academia_estudio favor_academia_estudio_noite favor_academia_recepcao_manha
        favor_academia_recepcao_tarde favor_academia_recepcao_noite
    """)
