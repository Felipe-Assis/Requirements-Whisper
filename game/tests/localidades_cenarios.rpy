label rw_localidades_escritorio:
    $ renpy.scene()
    $ renpy.show("bg " + rw_localidades_familia + rw_localidades_luz)
    if rw_localidades_familia == "compasso_escritorio_":
        show co_mentora neutral at compasso_posicao(left_zoom)
        show co_legado neutral at compasso_posicao(right_zoom)
    else:
        show developer_requirements neutral at compasso_posicao(left_zoom)
        show developer_test serious at compasso_posicao(right_zoom)
    "A equipe conversa no escritório, com a passagem e os postos de trabalho visíveis."
    return

label rw_localidades_sala:
    $ renpy.scene()
    $ renpy.show("bg " + rw_localidades_bg_nome)
    if rw_localidades_bg_nome.startswith("cafe_esquina"):
        show joice passeio_neutral at right_zoom
    elif rw_localidades_bg_nome.startswith(("empresa_cafe_", "sala_reunioes_")):
        show developer_requirements neutral at left_zoom
        show developer_test serious at right_zoom
    elif "casarao" in rw_localidades_bg_nome or rw_localidades_bg_nome.startswith("startup_coworking_"):
        show st_mentora neutral at left_zoom
        show st_mobile neutral at right_zoom
    else:
        show co_mentora neutral at left_zoom
        show co_legado neutral at right_zoom
    "A conversa mantém o acesso e a mesa deste lugar."
    return

# Segunda onda: executar após entrega e remapeamento de todas as famílias.
# Verifica identidade do endereço, inclusive visitantes de outras rotas.
testsuite localidades_cenarios:
    enabled False

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    testcase escritorios_distintos_por_predio:
        parameter horario = [(9, "manha"), (15, "tarde"), (19, "noite")]
        $ set_time(horario[0], 0)
        $ chosen_job = "saude"
        assert eval im_poi("mesa", "saude")["lugar"] == "predio_projeto"
        assert eval im_poi_bg("mesa", 3, "saude") == "escritorio_interior_" + horario[1] + "_ocupado"
        $ chosen_job = "corporativo"
        assert eval im_poi("baia", "corporativo")["lugar"] == "torre_vertice"
        assert eval im_poi_bg("baia", 3, "corporativo") == "compasso_escritorio_" + horario[1] + "_ocupado"
        assert eval renpy.has_image("bg compasso_escritorio_" + horario[1], exact=True)

    testcase visita_publica_compartilha_o_mesmo_endereco:
        parameter lugar = ["cidade_casarao", "cidade_torre", "cidade_instituto"]
        $ set_time(15, 0)
        $ rw_localidades_bg = [im_poi_bg(lugar, 3, rota) for rota in ("saude", "startup", "corporativo")]
        assert eval len(set(rw_localidades_bg)) == 1
        assert eval all(im_poi(lugar, rota)["acoes"] == ["visita_publica"] for rota in ("saude", "startup", "corporativo"))

    testcase cafeterias_distintas_por_local:
        $ set_time(15, 0)
        $ rw_localidades_cafes = [im_poi_bg("cafe", 3, rota) for rota in ("saude", "startup", "corporativo")]
        $ rw_localidades_cafes.append(im_poi_bg("cidade_casarao", 3, "saude"))
        assert eval len(set(rw_localidades_cafes)) == 4
        assert eval im_poi_bg("cafe", 3, "corporativo") == im_poi_bg("cidade_torre", 3, "saude")

    testcase sala_cab_nao_e_reuniao_do_polo:
        assert eval im_poi("sala_cab", "corporativo")["lugar"] == "torre_vertice"
        assert eval im_poi("sala_reunioes", "saude")["lugar"] == "predio_projeto"
        assert eval im_poi_bg("sala_cab", 5, "corporativo") != im_poi_bg("sala_reunioes", 5, "saude")

    testcase polo_noite_e_coworking_meio_dia:
        $ set_time(19, 0)
        assert eval im_poi_bg("cafe", 5, "saude") == "empresa_cafe_noite"
        assert eval im_poi_bg("sala_reunioes", 5, "saude") == "sala_reunioes_mesa_noite"
        $ set_time(12, 0)
        assert eval cenario_cafe_luz("startup_coworking_tarde") == "startup_coworking_manha"

    testcase aterro_e_parque_no_destino:
        parameter hora = [(13, "dia"), (18, "tarde"), (19, "noite")]
        $ set_time(hora[0], 0)
        assert eval im_poi_bg("aterro", 8, "corporativo") == "aterro_parque_" + hora[1]
        assert eval im_poi("aterro", "corporativo")["lugar"] == "aterro"

    testcase revisita_consulta_material_e_limpa_ao_sair:
        $ cg_retirar(animar=False)
        $ chosen_job = "startup"
        $ im_iniciar(3)
        $ im_mostrar_local({"poi": "mesa"})
        pause 0.1
        assert screen "conteudos_localidades"
        assert eval localidades_conteudo_visivel("coworking")
        $ im_mostrar_local({"poi": "cafe"})
        pause 0.1
        assert not screen "conteudos_localidades"
        $ im_mostrar_local({"poi": "favor_cine_foyer"})
        pause 0.1
        assert screen "conteudos_localidades"
        assert eval localidades_conteudo_visivel("foyer")

    testcase consulta_save_load_rollback_e_cg:
        $ rw_cl_bg, rw_cl_local, rw_cl_etapa = "favor_cine_foyer", "foyer", "preparar"
        $ favor_escolher("cineclube", "formato", "curta")
        run Hide("quarto_ambiente")
        run Jump("rw_conteudos_localidades_cena")
        advance until "Material da cena"
        click id "localidades_consultar"
        pause until screen "favor_folha"
        run FileSave("rw_localidades", page="cenarios", confirm=False)
        keysym "K_ESCAPE"
        advance until "Consulta encerrada"
        assert not screen "conteudos_localidades"
        run Rollback()
        pause until eval renpy.get_screen("conteudos_localidades") is not None
        assert eval localidades_conteudo("foyer", "preparar")["imagem"].endswith("cine_cartaz_corte_curto.png")
        run FileLoad("rw_localidades", page="cenarios", confirm=False)
        pause until screen "favor_folha"
        keysym "K_ESCAPE"
        pause until screen "say"
        assert eval _return == "consulta_preserva_retorno"
        $ _preferences.transitions = 0
        $ cg_mostrar("c1")
        pause 0.5
        assert eval not localidades_conteudo_visivel("foyer")
        $ cg_retirar()
        $ localidades_conteudo_limpar()

    testcase refeitorios_seguem_o_endereco:
        $ set_time(13, 0)
        $ rw_localidades_refeitorios = [im_poi_bg("refeitorio", 3, "saude"), im_poi_bg("refeitorio", 3, "corporativo"), im_poi_bg("bandejao", 3, "startup")]
        assert eval len(set(rw_localidades_refeitorios)) == 3
        assert eval im_poi("refeitorio", "saude")["lugar"] == "predio_projeto"
        assert eval im_poi("refeitorio", "corporativo")["lugar"] == "torre_vertice"
        assert eval im_poi("bandejao", "startup")["lugar"] == "bandejao"

    testcase refeitorios_ocupacao_respeita_semana:
        parameter caso = [("saude", "refeitorio", 2, "refeitorio", True), ("corporativo", "refeitorio", 2, "refeitorio_torre", True), ("corporativo", "refeitorio", 8, "refeitorio_torre", False), ("startup", "bandejao", 5, "bandejao_universitario", True), ("startup", "bandejao", 6, "bandejao_universitario", False)]
        parameter hora = [13, 19]
        $ set_time(hora, 0)
        $ rw_refeitorio_bg = im_poi_bg(caso[1], caso[2], caso[0])
        assert eval rw_refeitorio_bg == caso[3] + ("_noite" if hora == 19 else "_tarde") + ("_ocupado" if caso[4] else "")
        assert eval renpy.has_image("bg " + rw_refeitorio_bg)

testsuite escritorios_composicao:
    enabled False

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ renpy.set_physical_size((1920, 1080))
        $ _preferences.text_cps = 0
        $ hud_avisos_limpar()

    testcase corredor_sem_interface:
        $ rw_localidades_familia, rw_localidades_luz = "compasso_escritorio_", "manha"
        run Jump("rw_localidades_escritorio")
        advance until "A equipe conversa"
        assert eval compasso_posicao(left_zoom) is compasso_esquerda
        assert eval compasso_posicao(right_zoom) is compasso_direita
        keysym "K_h"
        pause 0.2
        screenshot rw_insp.cap("compasso_corredor_sem_interface")
        keysym "K_h"

    testcase familias:
        parameter familia = ["escritorio_interior_", "compasso_escritorio_"]
        parameter luz = ["manha", "tarde", "noite", "festa"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_localidades_familia, rw_localidades_luz = familia, luz
        $ set_time({"manha": 9, "tarde": 15, "noite": 19, "festa": 17}[luz], 30)
        run Jump("rw_localidades_escritorio")
        advance until "A equipe conversa"
        screenshot rw_insp.cap(familia + luz, maior)

    testcase ocupados:
        parameter familia = ["escritorio_interior_", "compasso_escritorio_"]
        parameter luz = ["manha", "tarde", "noite"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_localidades_familia, rw_localidades_luz = familia, luz + "_ocupado"
        $ set_time({"manha": 9, "tarde": 15, "noite": 19}[luz], 30)
        run Jump("rw_localidades_escritorio")
        advance until "A equipe conversa"
        screenshot rw_insp.cap(familia + luz + "_ocupado", maior)

testsuite salas_localidades_composicao:
    enabled False

    setup:
        # Capturas nativas podem ultrapassar 5 s no checkout compartilhado.
        $ _test.timeout = 20

    teardown:
        $ _test.timeout = 45

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ renpy.set_physical_size((1920, 1080))
        $ _preferences.text_cps = 0
        $ hud_avisos_limpar()

    testcase salas:
        parameter fundo = ["casarao_reuniao_dia", "torre_reuniao_dia", "torre_cab_dia", "torre_cab_noite", "cafe_esquina_manha", "cafe_esquina_tarde", "cafe_esquina_noite", "cafe_esquina_chuva", "cafe_casarao_dia", "cafe_casarao_tarde", "cafe_casarao_noite", "cafe_torre_terreo_dia", "cafe_torre_terreo_noite", "copa_torre_tarde", "refeitorio_tarde", "refeitorio_noite", "refeitorio_torre_tarde", "refeitorio_torre_noite", "bandejao_universitario_tarde", "bandejao_universitario_noite", "copa_casarao_tarde"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_localidades_bg_nome = fundo
        $ set_time(19 if fundo.endswith("noite") else 15, 0)
        run Jump("rw_localidades_sala")
        advance until "A conversa mantém"
        screenshot rw_insp.cap(fundo, maior)

    testcase refeitorios_ocupados:
        parameter fundo = ["refeitorio_tarde_ocupado", "refeitorio_noite_ocupado", "refeitorio_torre_tarde_ocupado", "refeitorio_torre_noite_ocupado", "bandejao_universitario_tarde_ocupado", "bandejao_universitario_noite_ocupado"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_localidades_bg_nome = fundo
        $ set_time(19 if "_noite_" in fundo else 13, 0)
        run Jump("rw_localidades_sala")
        advance until "A conversa mantém"
        screenshot rw_insp.cap(fundo, maior)

    testcase polo_e_coworking:
        parameter fundo = ["empresa_cafe_manha", "empresa_cafe_tarde", "empresa_cafe_noite", "sala_reunioes_manha", "sala_reunioes_tarde", "sala_reunioes_noite", "startup_coworking_manha", "startup_coworking_tarde", "startup_coworking_noite"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_localidades_bg_nome = fundo
        $ set_time(19 if fundo.endswith("noite") else 15, 0)
        run Jump("rw_localidades_sala")
        advance until "A conversa mantém"
        screenshot rw_insp.cap(fundo, maior)

    testcase aterro_roteiro:
        parameter visita = [(4, 13), (2, 17), (8, 19)]
        parameter maior = [False, True]
        $ chosen_job = "corporativo"
        $ persistent.texto_maior = maior
        $ im_iniciar(visita[0])
        $ set_time(visita[1], 0)
        $ im_local = "aterro"
        $ hud_avisos_limpar()
        $ im_mostrar_local({"poi": "aterro"})
        run Jump("im_corporativo_s" + str(visita[0]) + "_descansar_aterro")
        advance until "Quinze minutos"
        pause 0.4
        screenshot rw_insp.cap("aterro_" + str(visita[1]), maior)
