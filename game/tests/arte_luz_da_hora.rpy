init python:
    def rw_arte_conferir_plano(plano, arquivo):
        renpy.show("bg " + plano)
        arquivos = []
        renpy.get_registered_image("bg " + plano).visit_all(lambda d: arquivos.append(getattr(d, "filename", None)))
        assert "images/" + arquivo in arquivos, (plano, arquivos)
        assert plano_nome() == plano

testsuite arte_luz_da_hora:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")

    testcase arquivo_e_coxia:
        parameter caso = [(17, 29, "dia", "_dia.png"), (17, 30, "tarde", ".webp"), (18, 59, "tarde", ".webp"), (19, 0, "noite", "_noite.png")]
        $ set_time(caso[0], caso[1])
        $ rw_arte_conferir_plano("sala_arquivo_tarde", "bg/sala_arquivo_" + caso[2] + ".png")
        $ rw_arte_conferir_plano("sala_arquivo_mesa", "planos/arquivo_mesa_fundo" + caso[3])
        assert eval cenario_meio() == "images/planos/arquivo_mesa_meio.webp"
        $ rw_arte_conferir_plano("demo_day_coxia", "planos/demoday_coxia_fundo" + ("_dia.png" if caso[2] == "dia" else ".webp"))

    testcase foto_no_cafe:
        parameter caso = [(5, 16, "j2_cafe_seco"), (5, 19, "j2_cafe_seco_noite"), (2, 16, "j2_cafe"), (2, 19, "j2_cafe_noite")]
        $ chosen_job = "saude"
        $ im_semana_atual, rw_foto_hora, rw_foto_cg = caso
        $ im_bloco_atual = "terca"
        $ set_time(rw_foto_hora, 0)
        $ cg_vistas = []
        $ rw_cgs_local = "cafe"
        run Jump("rw_cgs_foto_manual")
        advance until eval cg_ativa is not None
        assert eval cg_ativa == rw_foto_cg and cg_vistas == [rw_foto_cg]
        assert eval FINAIS_FOTOS_FAVOR[rw_foto_cg] == "foto_joice"
        advance until screen "choice"
        click "Mostrar a prévia antes de continuar"
        advance until screen "favor_folha"
        $ im_semana_atual = 2 if im_semana_atual == 5 else 5
        $ rw_foto_sufixo = "_seco.png" if "_seco" in rw_foto_cg else ".png"
        assert eval favor_historia_asset("foto_joice_versoes") == tuple("images/favores/artefatos/foto_joice_cafe_" + parte + rw_foto_sufixo for parte in ("cadeira_riso", "reflexo_tranquila"))
