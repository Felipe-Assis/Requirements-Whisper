# Tom ambiente, lado da fonte (-1 esquerda), luz em RGB, sombra, recorte,
# contribuição do teto e intensidade (1.8 e 1.3 fortes, 1.0 suave onde a forte escurece a pessoa).
# Direção e cor saem da arte, iguais entre os planos do mesmo lugar. Plano novo entra aqui e em
# tests/luz.tsv, que também guarda o motivo de quem fica sem luz.
init 10 python hide:
    store.LUZ_PLANOS = {
        # As seis cenas da rodada 12 e os outros planos do mesmo lugar.
        "escritorio_noite_bancada":          ((.81, .84, .94),  1, (27, 18,  7), .13, .00, .65, 1.0),
        "startup_terraco_noite":             ((.92, .86, .87), -1, (31, 21,  6), .16, .28, .00, 1.0),
        "startup_coworking_noite":           ((.89, .83, .85),  1, (30, 21,  9), .16, .14, .45, 1.8),
        "compasso_escritorio_janela_poente": ((.97, .91, .89), -1, (34, 21,  6), .10, .42, .00, 1.8),
        "sala_servidores_neide":             ((.90, .93, .98), -1, (11, 19, 25), .11, .20, .00, 1.3),
        "joice_sofa_chuva_noite":            ((.98, .92, .89), -1, (17, 11,  4), .12, .16, .00, 1.8),
        "cozinha_noite_mesa":                ((.99, .95, .90), -1, (21, 15,  6), .07, .00, .55, 1.8),
        "cozinha_noite":                     ((.99, .95, .90), -1, (21, 15,  6), .07, .00, .55, 1.8),
        "cozinha_risoto_noite":              ((.99, .96, .92),  1, (15, 11,  5), .06, .00, .65, 1.8),
        "startup_mesa_visita_noite":         ((.93, .89, .92),  1, (25, 17,  7), .10, .00, .50, 1.8),
        "startup_coworking_mesa_noite":      ((.93, .89, .92),  1, (25, 17,  7), .10, .00, .50, 1.8),
        "cafe_casarao_mesinha_noite":        ((.99, .93, .86),  1, (25, 14,  4), .08, .00, .60, 1.8),
        "joice_casa_chuva_noite":            ((.98, .92, .89), -1, (17, 11,  4), .12, .16, .00, 1.8),
        "compasso_escritorio_janela_noite":  ((.88, .90, .97),  1, (14, 15, 20), .08, .00, .65, 1.0),
        "compasso_escritorio_noite_ocupado": ((.93, .94, .98),  1, (11, 12, 16), .07, .00, .75, 1.3),
        "compasso_escritorio_telas_noite":   ((.88, .90, .97), -1, (14, 15, 20), .08, .00, .65, 1.0),
    }

    def luzes(tom, lado, fonte, sombra, recorte, teto, forca, nomes):
        for nome in nomes.split():
            store.LUZ_PLANOS[nome] = (tom, lado, fonte, sombra, recorte, teto, forca)

    # Instituto à tarde: sol dourado pelas janelas da direita.
    luzes((.985, .955, .925), 1, (32, 21, 7), .11, .36, 0, 1.8, """
        escritorio_tarde_bancada escritorio_tarde_quadro escritorio_interior_tarde
        escritorio_interior_tarde_ocupado escritorio_interior_festa escritorio_festa_bolo
        empresa_cafe_tarde empresa_cafe_tarde_balcao
    """)
    # A mesma tarde, com a janela à esquerda.
    luzes((.985, .955, .925), -1, (32, 21, 7), .11, .36, 0, 1.8, """
        sala_reunioes_mesa_tarde
    """)
    # Refeitório à tarde: piso azulado, sol das venezianas à esquerda.
    luzes((.975, .965, .965), -1, (29, 21, 10), .11, .34, 0, 1.8, """
        refeitorio_tarde refeitorio_tarde_ocupado refeitorio_tarde_perto refeitorio_almoco_sonia
    """)
    luzes((.985, .955, .925), 1, (28, 20, 9), .1, .28, 0, 1.8, """
        sala_reunioes_tarde favor_galeria_corredor copa_torre_maquina copa_torre_tarde
        refeitorio_torre_tarde refeitorio_torre_tarde_ocupado refeitorio_torre_mesa
    """)
    luzes((.985, .955, .925), -1, (28, 20, 9), .1, .28, 0, 1.8, """
        refeitorio_torre_mesa_meio sala_reunioes_tarde_equipe
    """)
    # GranaGo à tarde: laranja forte.
    luzes((.965, .9, .875), 1, (38, 21, 5), .13, .42, 0, 1.8, """
        startup_coworking_tarde startup_coworking_mesa_tarde startup_coworking_parede_tarde
    """)
    luzes((.965, .9, .875), -1, (38, 21, 5), .13, .42, 0, 1.8, """
        startup_coworking_janela_tarde
    """)
    # Compasso à tarde: sala azulada, sol da direita.
    luzes((.965, .965, .98), 1, (29, 21, 10), .11, .34, 0, 1.8, """
        compasso_escritorio_tarde compasso_escritorio_tarde_ocupado compasso_escritorio_telas_tarde
        compasso_escritorio_quadro_tarde
    """)
    luzes((.965, .965, .98), -1, (29, 21, 10), .11, .34, 0, 1.8, """
        compasso_escritorio_janela_tarde
    """)
    # Compasso no poente.
    luzes((.97, .92, .9), 1, (34, 20, 7), .11, .42, 0, 1.8, """
        compasso_escritorio_telas_poente compasso_escritorio_festa compasso_escritorio_festa_bolo
    """)
    # Farol e arquivo à tarde.
    luzes((.965, .965, .97), 1, (28, 21, 9), .11, .32, 0, 1.8, """
        central_atendimento_tarde sala_arquivo_tarde
    """)
    luzes((.955, .89, .87), 1, (38, 21, 5), .14, .42, 0, 1.8, """
        central_atendimento_baia_poente
    """)
    # Bandejão: a luz entra pelas venezianas da esquerda.
    luzes((.97, .975, .955), -1, (28, 23, 11), .11, .32, 0, 1.8, """
        bandejao_universitario_tarde bandejao_universitario_tarde_ocupado
    """)
    # Cafés à tarde.
    luzes((.985, .955, .91), 1, (32, 21, 6), .11, .38, 0, 1.8, """
        cafe_esquina_tarde copa_casarao_tarde copa_casarao_mesa copa_casarao_almoco
    """)
    luzes((.985, .95, .9), -1, (32, 21, 6), .11, .38, 0, 1.8, """
        cafe_casarao_tarde cafe_casarao_mesinha
    """)
    # Ônibus e auditório no fim da tarde.
    luzes((.975, .93, .9), -1, (34, 20, 6), .12, .4, 0, 1.8, """
        onibus_tarde demo_day_coxia demo_day_auditorio mostra_auditorio mostra_palco
    """)
    # Casa da Joice à tarde.
    luzes((.965, .895, .87), 1, (37, 20, 6), .13, .4, 0, 1.8, """
        joice_casa_tarde joice_chao_tarde joice_tapete_tarde joice_escrivaninha_tarde
    """)
    # Porta da república no fim da tarde.
    luzes((.98, .935, .9), 1, (33, 20, 7), .11, .38, 0, 1.8, """
        favor_republica_porta
    """)
    luzes((.985, .945, .9), -1, (32, 20, 6), .1, .34, 0, 1.8, """
        favor_cozinha_mesa_g3
    """)
    # Recepções e galeria à tarde, sol da esquerda.
    luzes((.985, .95, .915), -1, (32, 21, 7), .11, .36, 0, 1.8, """
        favor_academia_recepcao_tarde favor_galeria_artistas_g3 favor_galeria_balcao
        favor_galeria_balcao_g3 gente_padaria_tarde gente_padaria_salao_dia gente_padaria_balcao
        gente_padaria_mesa favor_cine_foyer
    """)
    # Ar livre no fim da tarde.
    luzes((.975, .945, .925), 1, (33, 21, 8), .13, .4, .1, 1.8, """
        favor_praca_tarde favor_orla_tarde startup_terraco_poente cidade_calcada_centro_tarde empresa_exterior_tarde
        favor_orla_poente empresa_exterior_poente cafe_esquina_exterior_poente copa_aterro_poente copa_mesa_poente
        academia_exterior_poente bandejao_exterior_poente galeria_exterior_poente fachada_instituto_poente
    """)
    luzes((.975, .94, .92), -1, (33, 21, 8), .13, .4, .1, 1.8, """
        praia_areia_tarde aterro_parque_tarde gente_campo_mar ladeira_laje_dourada
        praia_areia_poente
        aceleradora_exterior_poente cineclube_exterior_poente mercado_exterior_poente torre_vertice_exterior_poente
    """)
    # Ladeira dourada: o sol vem de trás do morro, no meio do largo. A escada e a birosca ficam à direita dele; a janela, à esquerda.
    luzes((.95, .885, .885), -1, (34, 19, 7), .15, .42, .1, 1.3, """
        favor_ladeira_largo_dourada ladeira_escada_dourada ladeira_balcao_dourada
    """)
    luzes((.95, .885, .885), 1, (34, 19, 7), .15, .42, .1, 1.3, """
        ladeira_janela_dourada ladeira_rente_dourada
    """)
    # Salas de aula e laboratório à noite: lâmpadas claras no teto.
    luzes((.95, .935, .925), 1, (18, 15, 11), .08, 0, .7, 1.8, """
        saude_recepcao_noite saude_atendimento_noite saude_consultorio_noite
        saude_consultorio_mesa_noite sala_reunioes_noite sala_reunioes_mesa_noite
    """)
    luzes((.95, .935, .925), -1, (18, 15, 11), .08, 0, .7, 1.8, """
        laboratorio_noite laboratorio_noite_ativo laboratorio_visita_noite biblioteca_noite
        campus_sala_noite campus_sala_quadro_noite refeitorio_noite refeitorio_noite_ocupado
        refeitorio_torre_noite refeitorio_torre_noite_ocupado bandejao_universitario_noite
        bandejao_universitario_noite_ocupado central_atendimento_noite
    """)
    # Cozinha da república à noite.
    luzes((.99, .95, .9), -1, (21, 15, 6), .07, 0, .55, 1.8, """
        favor_republica_cozinha_noite favor_cozinha_mesa_g3_noite favor_republica_porta_noite
    """)
    # Quarto à noite: abajur à esquerda.
    luzes((.84, .8, .89), -1, (28, 18, 7), .13, .2, .25, 1.0, """
        quarto_noite quarto_noite_mesa
    """)
    # Instituto e Compasso à noite.
    luzes((.95, .915, .9), 1, (24, 15, 6), .09, 0, .65, 1.8, """
        escritorio_interior_noite escritorio_interior_noite_ocupado empresa_cafe_noite
    """)
    luzes((.93, .94, .98), 1, (11, 12, 16), .07, 0, .75, 1.3, """
        compasso_escritorio_noite
    """)
    luzes((.94, .925, .925), 1, (19, 15, 10), .08, 0, .7, 1.8, """
        torre_cab_noite cafe_torre_terreo_noite cafe_torre_mesa_noite
    """)
    # GranaGo à noite, com luminárias quentes.
    luzes((.93, .89, .92), 1, (25, 17, 7), .1, 0, .5, 1.8, """
        startup_coworking_janela_noite startup_sala_vidro_noite
    """)
    # Terraço e praça à noite: lampiões.
    luzes((.92, .86, .87), -1, (31, 21, 6), .16, .28, 0, 1.0, """
        startup_terraco_apagado startup_terraco_mureta
    """)
    # Cafés e padaria à noite.
    luzes((.985, .93, .87), -1, (25, 15, 5), .09, .1, .45, 1.8, """
        cafe_esquina_noite cafe_esquina_chuva_noite
    """)
    luzes((.985, .93, .87), 1, (25, 15, 5), .09, .1, .45, 1.8, """
        cafe_casarao_noite gente_padaria_noite gente_padaria_salao_noite
    """)
    # Noite em lugar de bairro, lâmpada quente no teto.
    luzes((.965, .925, .89), 1, (22, 15, 7), .09, 0, .6, 1.8, """
        favor_galeria_artistas_g3_noite favor_pontes_sala_fazer_noite favor_galeria_bancada_noite
        favor_pontes_sala_janela_noite favor_pontes_sala_plantao_noite favor_pontes_fazer_g3_noite
        animais_sala_noite favor_aterro_abrigo_noite feira_mesa_noite copa_mesa_noite
        favor_galeria_oficina_g3_noite varal_corda_noite
    """)
    luzes((.965, .925, .89), -1, (22, 15, 7), .09, 0, .6, 1.8, """
        copa_aterro_noite favor_galeria_corredor_noite favor_academia_estudio_noite
        favor_academia_recepcao_noite atelie_livre_noite atelie_livre_camisas_noite
        atelie_mesa_noite atelie_mesa_camisas_noite favor_mercado_atelie_noite
        favor_mercado_salao_noite favor_galeria_balcao_noite favor_galeria_balcao_g3_noite
        favor_cine_foyer_noite
    """)
    # Cineclube de luz acesa: arandelas.
    luzes((.95, .9, .87), -1, (24, 14, 5), .1, 0, .5, 1.8, """
        favor_cine_sala_acesa favor_cine_sala_acesa_noite favor_cine_sala_acesa_publico
        favor_cine_plateia_g3 favor_cine_cabine_g3
    """)
    # Cineclube no escuro: só a tela.
    luzes((.88, .85, .9), 1, (19, 17, 18), .12, .12, .2, 1.0, """
        favor_cine_sala_escura favor_cine_sala_escura_noite favor_cine_sala_escura_publico
        favor_cine_sala_projecao favor_cine_sala_projecao_publico
    """)
    # Rua à noite: poste à esquerda.
    luzes((.86, .83, .9), -1, (31, 20, 7), .15, .28, .1, 1.0, """
        ponto_noite ponto_noite_onibus pontes_rua_noite praia_areia_noite ladeira_janela_noite
        torre_vertice_exterior_noite
    """)
    luzes((.86, .83, .9), 1, (31, 20, 7), .15, .28, .1, 1.0, """
        favor_orla_noite aterro_parque_noite favor_pontes_entrada_noite
    """)
    # Rua à noite com luz quente em volta: praça, jardim e largo.
    luzes((.93, .865, .84), -1, (31, 21, 6), .15, .24, .15, 1.0, """
        favor_praca_noite cidade_calcada_noite favor_praca_feira_noite empresa_exterior_noite
        favor_praca_feira_ocupada_noite favor_jardim_joice_noite pontes_calcada_noite
    """)
    luzes((.93, .865, .84), 1, (31, 21, 6), .15, .24, .15, 1.0, """
        favor_ladeira_largo_noite ladeira_balcao_noite ladeira_escada_noite ladeira_laje_noite ladeira_rente_noite
    """)
    # Ônibus e metrô de lâmpada acesa.
    luzes((.95, .92, .89), 1, (20, 15, 8), .08, 0, .7, 1.8, """
        onibus_noite
    """)
    luzes((.94, .955, .975), 1, (13, 15, 17), .07, 0, .75, 1.3, """
        gente_metro
    """)
    # Casa da Joice à noite: abajur à esquerda.
    luzes((.98, .92, .89), -1, (17, 11, 4), .12, .16, 0, 1.8, """
        joice_casa_noite joice_chao_noite joice_tapete_noite
    """)
    luzes((.97, .9, .87), 1, (24, 14, 4), .13, .2, 0, 1.8, """
        joice_escrivaninha_noite
    """)
    # Casa da Joice com vela.
    luzes((.86, .77, .77), 1, (33, 19, 5), .16, .24, 0, 1.0, """
        joice_casa_vela joice_sofa_vela
    """)
    luzes((.84, .82, .88), 1, (13, 12, 14), .1, 0, .2, 1.0, """
        joice_sofa_apagao
    """)
    # GranaGo de dia: sol amarelo da direita.
    luzes((.985, .97, .94), 1, (31, 24, 8), .1, .36, 0, 1.8, """
        startup_coworking_chegada startup_coworking_parede startup_coworking_manha
        startup_coworking_aberto startup_sala_vidro_dia casarao_reuniao_mesa casarao_reuniao_quadro
        casarao_reuniao_dia
    """)
    luzes((.985, .97, .94), -1, (31, 24, 8), .1, .36, 0, 1.8, """
        startup_coworking_janela cafe_casarao_dia
    """)
    # Instituto de manhã.
    luzes((.98, .97, .955), 1, (26, 20, 11), .1, .3, 0, 1.8, """
        escritorio_manha_bancada escritorio_manha_quadro escritorio_interior_manha
        escritorio_interior_manha_ocupado escritorio_chegada_perto sala_reunioes_manha
        empresa_cafe_manha cafe_esquina_manha
    """)
    luzes((.98, .97, .955), -1, (26, 20, 11), .1, .3, 0, 1.8, """
        sala_reunioes_mesa_manha
    """)
    # Consultório e clínica: janela à direita, parede fria.
    luzes((.97, .975, .98), 1, (23, 19, 12), .09, .26, 0, 1.8, """
        escritorio_medica escritorio_medica_mesa saude_recepcao_dia saude_atendimento_dia
    """)
    # Compasso de manhã.
    luzes((.965, .97, .985), 1, (25, 20, 13), .1, .3, 0, 1.8, """
        compasso_escritorio_aberto compasso_escritorio_manha compasso_escritorio_manha_ocupado
        compasso_escritorio_quadro_manha compasso_escritorio_telas_manha compasso_escritorio_chegada
        central_atendimento_manha central_atendimento_baia
    """)
    luzes((.965, .97, .985), -1, (25, 20, 13), .1, .3, 0, 1.8, """
        compasso_escritorio_janela_manha cafe_torre_terreo_dia torre_cab_dia transicao_elevador
    """)
    # Torre: reunião e arquivo.
    luzes((.975, .965, .95), 1, (28, 20, 9), .1, .32, 0, 1.8, """
        torre_reuniao_mesa torre_reuniao_ilha torre_reuniao_dia sala_arquivo_mesa
    """)
    # Servidores.
    luzes((.9, .93, .98), -1, (11, 19, 25), .11, .2, 0, 1.3, """
        sala_servidores
    """)
    # Campus de dia.
    luzes((.98, .97, .95), -1, (28, 22, 10), .1, .32, 0, 1.8, """
        campus_sala_dia onibus_dia animais_sala campus_sala_estudo campus_sala_quadro atelie_livre
        atelie_livre_camisas atelie_mesa atelie_mesa_camisas favor_mercado_atelie
        favor_mercado_salao favor_academia_estudio favor_academia_recepcao_manha
        favor_galeria_oficina_g3 favor_galeria_bancada favor_republica_cozinha joice_escrivaninha
    """)
    luzes((.98, .97, .95), 1, (28, 22, 10), .1, .32, 0, 1.8, """
        laboratorio_dia laboratorio_dia_ativo laboratorio_visita_dia biblioteca_dia
        favor_pontes_sala_fazer favor_pontes_sala_janela favor_pontes_sala_plantao
        favor_pontes_fazer_g3 copa_mesa joice_casa_dia joice_chao_dia joice_tapete_dia quarto_manha
        quarto_manha_cabeceira gente_onibus
    """)
    # Laboratório no canto do monitor, sem janela.
    luzes((.97, .97, .965), 1, (15, 14, 12), .07, 0, .75, 1.3, """
        laboratorio_monitor
    """)
    # Ar livre de dia: sol filtrado pelas copas.
    luzes((.97, .975, .985), 1, (28, 23, 12), .12, .34, .15, 1.8, """
        favor_praca_manha favor_praca_feira favor_praca_feira_ocupada cidade_calcada_manha
        feira_mesa favor_orla_manha copa_aterro_dia favor_aterro_abrigo
        favor_aterro_abrigo_exposicao varal_corda startup_terraco_dia cafe_esquina_exterior_dia
        pontes_rua pontes_calcada favor_pontes_entrada favor_jardim_joice favor_ladeira_largo
        ladeira_escada ladeira_balcao ladeira_laje ladeira_janela ladeira_rente gente_campo_chegada
        gente_campo_beira gente_campo_gol
    """)
    luzes((.97, .975, .985), -1, (28, 23, 12), .12, .34, .15, 1.8, """
        praia_areia_manha aterro_parque_dia empresa_exterior_manha
    """)
    # Dia nublado ou de chuva: claro e sem sol.
    luzes((.94, .95, .975), 1, (13, 13, 14), .09, .1, .3, 1.0, """
        escritorio_interior_vazio cafe_esquina_chuva favor_jardim_joice_chuva joice_casa_chuva
        joice_sofa_chuva
    """)
    luzes((.94, .95, .975), -1, (13, 13, 14), .09, .1, .3, 1.0, """
        cidade_calcada_chuva
    """)
