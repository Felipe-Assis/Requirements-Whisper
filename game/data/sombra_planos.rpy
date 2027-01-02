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
    pisos((-305, 96), (50, 36, 36), .36, "startup_coworking_noite casarao_reuniao_dia")
    pisos((-610, 168), (51, 45, 49), .60, "startup_terraco_dia startup_terraco_poente")
    pisos((360, 122), (24, 20, 38), .36, "startup_terraco_noite startup_terraco_mureta startup_terraco_apagado")
    pisos((-385, 116), (26, 26, 38), .36, """
        compasso_escritorio_aberto compasso_escritorio_manha compasso_escritorio_tarde
        compasso_escritorio_manha_ocupado compasso_escritorio_tarde_ocupado compasso_escritorio_festa
        compasso_escritorio_quadro_manha compasso_escritorio_quadro_tarde
    """)
    pisos((-242, 90), (26, 26, 38), .36, """
        compasso_escritorio_noite compasso_escritorio_noite_ocupado torre_reuniao_dia
        torre_cab_noite sala_arquivo_tarde copa_torre_tarde
    """)
    pisos((242, 90), (26, 26, 38), .36, "torre_cab_dia")
    pisos((-240, 82), (38, 32, 42), .36, """
        central_atendimento_manha central_atendimento_tarde refeitorio_torre_tarde refeitorio_torre_tarde_ocupado
    """)
    pisos((240, 82), (38, 32, 42), .36, """
        central_atendimento_noite refeitorio_torre_noite refeitorio_torre_noite_ocupado
    """)
    pisos((590, 192), (21, 18, 35), .60, "ponto_noite ponto_noite_onibus")
    pisos((-128, 58), (66, 47, 42), .36, "cafe_torre_terreo_noite")
    pisos((302, 103), (50, 36, 45), .36, """
        campus_sala_quadro campus_sala_quadro_noite campus_sala_dia mostra_palco mostra_auditorio atelie_livre
        atelie_livre_camisas favor_mercado_salao favor_mercado_salao_noite
        laboratorio_noite laboratorio_visita_noite laboratorio_noite_ativo
    """)
    pisos((-302, 103), (50, 36, 45), .36, "laboratorio_dia laboratorio_visita_dia laboratorio_dia_ativo")
    pisos((-555, 165), (49, 41, 52), .60, """
        favor_praca_feira_ocupada favor_praca_manha favor_praca_tarde favor_orla_manha favor_orla_tarde
        favor_orla_poente cafe_esquina_exterior_poente copa_aterro_poente
        academia_exterior_poente bandejao_exterior_poente galeria_exterior_poente fachada_instituto_poente
        copa_aterro_dia cafe_esquina_exterior_dia pontes_rua pontes_calcada favor_jardim_joice
        favor_ladeira_largo ladeira_escada ladeira_balcao ladeira_laje
    """)
    # O sol baixo vem de trás do morro: a sombra cai para quem olha, como a da bicicleta.
    pisos((150, 330), (26, 18, 34), .60, "favor_ladeira_largo_dourada ladeira_escada_dourada ladeira_balcao_dourada")
    # Os pés encostam na mureta: a sombra corre pelo piso, rente a ela, sem subir na parede.
    pisos((330, 96), (40, 27, 50), .60, "ladeira_laje_dourada")
    # Na praça da Saúde os pés ficam junto à borda da calçada, no limite do quadro.
    pisos((555, 80), (49, 41, 52), .60, "empresa_exterior_manha")
    pisos((-555, 80), (49, 41, 52), .60, "empresa_exterior_tarde empresa_exterior_poente")
    pisos((480, 78), (23, 21, 36), .60, "empresa_exterior_noite")
    pisos((-555, 165), (49, 41, 52), .60, "cidade_calcada_manha cidade_calcada_centro_tarde")
    pisos((300, 110), (23, 21, 36), .36, "cidade_calcada_noite")
    pisos((210, 78), (28, 26, 34), .36, "cidade_calcada_chuva")
    pisos((480, 156), (23, 21, 36), .60, """
        favor_praca_feira_ocupada_noite favor_praca_noite copa_aterro_noite
        pontes_rua_noite pontes_calcada_noite favor_jardim_joice_noite
    """)
    pisos((-320, 110), (37, 33, 47), .36, """
        favor_aterro_abrigo favor_aterro_abrigo_exposicao favor_aterro_abrigo_noite
        varal_corda varal_corda_noite favor_jardim_joice_chuva favor_praca_feira favor_pontes_entrada favor_pontes_entrada_noite
    """)
    pisos((220, 90), (53, 39, 43), .36, """
        refeitorio_tarde_ocupado refeitorio_noite_ocupado refeitorio_tarde refeitorio_noite
        cafe_casarao_dia cafe_casarao_tarde
        favor_mercado_atelie favor_galeria_oficina_g3
    """)
    pisos((-220, 90), (53, 39, 43), .36, """
        saude_recepcao_dia saude_recepcao_noite saude_atendimento_dia saude_atendimento_noite
        empresa_cafe_manha empresa_cafe_tarde empresa_cafe_noite
        favor_pontes_sala_janela favor_pontes_sala_janela_noite
        favor_pontes_sala_fazer favor_pontes_sala_fazer_noite favor_galeria_artistas_g3_noite
        favor_pontes_fazer_g3 favor_pontes_fazer_g3_noite favor_galeria_oficina_g3_noite
    """)
    pisos((-210, 78), (53, 39, 43), .36, "cafe_esquina_manha cafe_esquina_chuva")
    pisos((210, 78), (53, 39, 43), .36, """
        favor_galeria_corredor_noite favor_cine_foyer favor_cine_foyer_noite
        favor_republica_cozinha favor_republica_cozinha_noite favor_republica_porta_noite
        joice_casa_noite cozinha_noite cozinha_noite_mesa
        favor_academia_estudio favor_academia_estudio_noite favor_academia_recepcao_manha
        favor_academia_recepcao_tarde favor_academia_recepcao_noite
    """)
    pisos((305, 96), (50, 36, 36), .36, "demo_day_coxia transicao_elevador")
    pisos((242, 90), (26, 26, 38), .36, "sala_servidores")
    # O móvel da frente passa por cima da sombra; os pés aparecem ao lado ou embaixo dele.
    pisos((242, 90), (26, 26, 38), .36, """
        sala_servidores_neide compasso_escritorio_janela_manha compasso_escritorio_janela_tarde
        compasso_escritorio_janela_poente
    """)
    pisos((-242, 90), (26, 26, 38), .36, "sala_arquivo_mesa")
    pisos((-242, 90), (10, 10, 16), .36, "compasso_escritorio_janela_noite")
    # Só o corredor tem piso à vista na plateia.
    pisos((200, 78), (24, 6, 12), .36, "favor_cine_plateia_g3")
    pisos((128, 58), (66, 47, 42), .36, "cafe_torre_terreo_dia")
    pisos((-480, 156), (23, 21, 36), .60, "favor_orla_noite favor_ladeira_largo_noite ladeira_balcao_noite ladeira_escada_noite ladeira_laje_noite ladeira_rente_noite aterro_parque_noite")
    pisos((480, 156), (23, 21, 36), .60, "favor_praca_feira_noite praia_areia_noite")
    pisos((220, 90), (53, 39, 43), .36, "favor_galeria_artistas_g3 joice_casa_chuva_noite refeitorio_tarde_perto")
    pisos((-210, 78), (53, 39, 43), .36, """
        favor_galeria_corredor favor_republica_porta joice_casa_dia joice_casa_tarde joice_casa_chuva
        sala_reunioes_noite saude_consultorio_noite gente_metro
    """)
    pisos((302, 103), (52, 46, 46), .36, "bandejao_universitario_tarde bandejao_universitario_tarde_ocupado")
    pisos((210, 78), (52, 46, 46), .36, "bandejao_universitario_noite bandejao_universitario_noite_ocupado biblioteca_noite")
    pisos((-302, 103), (50, 36, 45), .36, """
        sala_reunioes_manha sala_reunioes_tarde quarto_manha biblioteca_dia copa_casarao_tarde
        favor_pontes_sala_plantao favor_pontes_sala_plantao_noite gente_onibus
    """)
    pisos((300, 103), (28, 20, 36), .36, "quarto_noite")
    # No corredor do ônibus a sombra é curta, para não subir nos bancos.
    pisos((96, 60), (40, 44, 60), .36, "onibus_dia onibus_tarde")
    pisos((-64, 50), (9, 10, 16), .36, "onibus_noite")
    pisos((555, 165), (74, 54, 54), .60, "praia_areia_manha praia_areia_tarde praia_areia_poente aterro_parque_dia aterro_parque_tarde")
    pisos((555, 165), (49, 41, 52), .60, """
        aceleradora_exterior_poente cineclube_exterior_poente mercado_exterior_poente torre_vertice_exterior_poente
    """)
    # Piso escuro: a sombra precisa ser mais escura que ele para aparecer.
    pisos((-220, 90), (13, 8, 8), .36, "joice_casa_vela")
    pisos((-220, 90), (28, 20, 25), .36, "cafe_casarao_noite")
    pisos((220, 90), (28, 20, 25), .36, "cafe_esquina_chuva_noite favor_mercado_atelie_noite")
    pisos((210, 78), (28, 20, 25), .36, "cafe_esquina_noite")
    pisos((-210, 78), (28, 20, 25), .36, "cafe_esquina_tarde")
    pisos((302, 103), (28, 20, 25), .36, "atelie_livre_noite atelie_livre_camisas_noite")

# Bancos, com ou sem gente, na escala de cada arte: os quatro pés do banco (frente esquerda, frente
# direita, fundo direito, fundo esquerdo; o pé escondido é deduzido), a altura do assento, o corpo
# no chão (x, y, raio, altura) e os dois calçados (x, y, raio); None nos dois se o banco está vazio.
# Pose nova com assento entra aqui: tools/test_sombra_solas.py cobra.
define SOMBRA_ASSENTOS = {
    "images/planos_g2/pessoas/guto_banco.webp": (
        ((55, 1265), (828, 1362), (970, 1225), (260, 1135)), 290, (500, 1240, 150, 1250), ((235, 1445, 82), (235, 1445, 82))),
    "images/planos_g2/pessoas/rafa_banco.webp": (
        ((270, 1225), (968, 1045), (755, 960), (57, 1140)), 270, (500, 1095, 150, 1050), ((800, 1500, 100), (910, 1300, 100))),
    "images/planos_g2/pessoas/aline_banco.webp": (
        ((245, 1435), (957, 1240), (764, 1135), (52, 1330)), 290, (530, 1290, 160, 1220), ((670, 1505, 100), (785, 1480, 90))),
    "images/planos_g2/pessoas/tomas_banco.webp": (
        ((110, 1205), (950, 1152), (882, 1113), (37, 1165)), 235, (440, 1160, 130, 1080), ((735, 1475, 95), (865, 1455, 90))),
    "images/planos_g2/pessoas/banco_vazio.webp": (
        ((110, 1205), (950, 1152), (882, 1113), (37, 1165)), 235, None, None),
    "images/characters/joice/banco_neutral.png": (
        ((432, 980), (1337, 868), (1133, 810), (247, 897)), 290, (650, 893, 150, 1050), ((780, 996, 85), (780, 996, 85))),
    "images/characters/joice/banco_thinking.png": (
        ((432, 980), (1337, 868), (1133, 810), (247, 897)), 290, (650, 893, 150, 1050), ((780, 996, 85), (780, 996, 85))),
    # O banco é solto; o corpo e os tênis são do Antônio, que almoça nele na orla (favor_malu_sentado).
    "images/favores/objetos/academia_banco.png": (
        ((365, 893), (1350, 765), (1092, 680), (170, 795)), 330, (795, 800, 150, 1050), ((641, 927, 80), (948, 919, 80))),
}
