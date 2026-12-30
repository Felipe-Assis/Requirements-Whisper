# Os painéis permanecem consultáveis mesmo quando o objeto repete a leitura e sai da arte.
label rw_letreiro_visita:
    $ cg_retirar(animar=False)
    $ cenario_local_ativo = None
    $ set_time(19 if "noite" in rw_letreiro_local else 12, 0)
    scene
    if rw_letreiro_local.startswith("saude_recepcao"):
        $ cenario_exibir("saude_recepcao")
    else:
        $ renpy.show("bg " + rw_letreiro_local)
        $ cenario_servico_mostrar()
    "Primeira fala da visita."
    scene bg escritorio_interior_manha
    "Depois da visita."
    return

testsuite evo_letreiros:
    enabled False

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ _preferences.text_cps = 0
        $ renpy._letreiro_prefs = persistent.texto_maior, persistent.vida_movimento

    after testcase:
        $ persistent.texto_maior, persistent.vida_movimento = renpy._letreiro_prefs
        if eval hasattr(renpy, "_letreiro_ingles"):
            $ renpy.game.script.translator.strings["english"].translations = renpy._letreiro_ingles
            $ del renpy._letreiro_ingles
            run Language(None)

    testcase fontes_do_jogo:
        # O distribuidor exclui os temas antigos do SDK.
        assert eval set(LETREIRO_FONTE.map.values()).issubset(renpy.list_files(common=False))

    testcase formas_fora_da_leitura:
        $ rw_ficha_voz = cena_olhar_zoom("saude_escritorio", "pastas")._tts_all(False)
        assert eval "Nome:" in rw_ficha_voz and "█" not in rw_ficha_voz
        assert eval "●" not in _qc_postit(200, 150, "#f2d65c", fixado=True)._tts_all(False)

    testcase notebook_sem_revisao:
        parameter etapa = ["kanban", "lancamento", "demonstracao"]
        $ rw_notebook = coworking_tela_material(etapa, 1410)
        assert eval renpy.render(rw_notebook, 1410, 900, 0, 0).get_size() == (1410, 900)

    testcase servico_na_visita:
        parameter local = [
            "bandejao_universitario_tarde_ocupado", "bandejao_universitario_noite_ocupado",
            "refeitorio_tarde_ocupado", "refeitorio_tarde_perto",
            "refeitorio_noite_ocupado", "refeitorio_torre_tarde_ocupado",
            "refeitorio_torre_noite_ocupado", "central_atendimento_manha",
            "central_atendimento_noite", "saude_recepcao",
            "saude_recepcao_noite", "laboratorio_dia_ativo",
            "laboratorio_noite_ativo", "favor_academia_recepcao_manha",
            "favor_academia_recepcao_noite", "favor_galeria_balcao",
            "favor_galeria_balcao_noite", "favor_pontes_sala_janela",
            "favor_pontes_sala_plantao_noite", "favor_praca_feira_ocupada",
            "favor_praca_feira_ocupada_noite",
        ]
        $ rw_letreiro_local = local
        $ favor_iniciar("voluntariado")
        $ hud_avisos_limpar()
        run Jump("rw_letreiro_visita")
        advance until "Primeira fala da visita"
        assert eval renpy.showing("servico_local") and cenario_informacao_servico()
        assert eval isinstance(cenario_servico_material(0, 0)[0], Null) == local.startswith("favor_galeria")
        click id "cenario_ler_painel"
        assert "Fechar leitura"
        click id "cenario_ler_painel"
        if eval local.startswith("bandejao"):
            assert eval "Arroz, feijão e legumes" in cenario_informacao_servico()[1]
            # Limites dos azulejos sob o tampo e acima do rodapé na arte de 1672 × 941.
            assert eval all(1110 <= x <= 1310 and 475 + (x - 1119) * 0.10 <= y <= 533 + (x - 1119) * 0.20 for x, y in BANDEJAO_OFERTA)

    testcase placa_sem_shader:
        $ rw_placa = _localidade_sem_shader(Solid("#fff"), BANDEJAO_OFERTA, (1672, 941))
        assert eval renpy.is_pixel_opaque(rw_placa, 1920, 1080, 0, 0, 1383, 593)
        assert not eval renpy.is_pixel_opaque(rw_placa, 1920, 1080, 0, 0, 1383, 660)
        assert not eval renpy.is_pixel_opaque(rw_placa, 1920, 1080, 0, 0, 960, 540)

    testcase bandejao_com_camera:
        $ persistent.vida_movimento = True
        $ rw_letreiro_local = "bandejao_universitario_tarde_ocupado"
        run Jump("rw_letreiro_visita")
        advance until "Primeira fala da visita"
        $ renpy.show("st_qualidade neutral", at_list=[planos_posicao(left_zoom)])
        $ cam25_foco(0.32, 0.42, 1.12, t=0)
        $ renpy.restart_interaction()
        pause 0.3
        assert eval cam25_camera and renpy.get_at_list("servico_local") == renpy.get_at_list("bg")
        screenshot rw_insp.cap("bandejao_com_camera")
        $ cam25_corta()

    testcase volta_e_save:
        $ rw_letreiro_local = "central_atendimento_tarde"
        $ chosen_job = "corporativo"
        $ co_farol_iniciar()
        run Jump("rw_letreiro_visita")
        advance until "Primeira fala da visita"
        assert eval "48213" in cenario_informacao_servico()[1]
        run FileSave("letreiro", page="cenarios", confirm=False)
        advance until "Depois da visita"
        assert eval not renpy.showing("servico_local")
        run Rollback()
        pause until eval renpy.showing("servico_local")
        assert eval "48213" in cenario_informacao_servico()[1]
        advance until "Depois da visita"
        run FileLoad("letreiro", page="cenarios", confirm=False)
        pause until eval renpy.showing("servico_local")
        assert eval "48213" in cenario_informacao_servico()[1]

    testcase oferta_na_sala_e_de_perto:
        parameter ingles = [False, True]
        $ persistent.texto_maior = True
        if eval ingles:
            # O lote de tradução é extraído pela coordenação.
            python hide:
                en = renpy.game.script.translator.strings["english"]
                renpy._letreiro_ingles = en.translations
                en.translations = en.translations.copy()
                en.translations["pudim?"] = "pudding?"
                en.translations["OFERTA\nArroz · feijão · legumes"] = "TODAY'S MENU\nRice · beans · vegetables"
                en.translations["DEVOLUÇÃO\nLouça e bandejas"] = "RETURNS\nDishes and trays"
            run Language("english")
        $ rw_letreiro_local = "refeitorio_tarde_ocupado"
        run Jump("rw_letreiro_visita")
        pause until eval renpy.showing("servico_local")
        $ rw_oferta = _cena_olhar_campo("saude_refeitorio", "oferta", "desenho")[0]
        assert eval rw_oferta["tipo"] == "lousa" and ("Rice" in __(rw_oferta["texto"])) == ingles
        $ renpy.show("detalhe", what=Transform(cena_olhar_zoom("saude_refeitorio", "oferta"), align=(0.5, 0.34)))
        $ renpy.restart_interaction()
        pause 0.3
        screenshot rw_insp.cap("oferta_en" if ingles else "oferta_pt")
