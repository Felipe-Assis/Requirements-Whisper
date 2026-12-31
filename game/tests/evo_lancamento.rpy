# Semanas 4 a 8 da Startup: o café repetido (C07), o aviso das 212 pessoas (P14), a frase que a Bia lê (J12),
# o túnel de volta (P12) e o papel para quem chega (J14). Capturas em evo_lancamento_capturas, desligada.
label rw_lanc_aviso:
    scene bg startup_coworking_tarde
    call st_aviso_escreve
    show st_estudante portrait at retrato_remoto
    call st_aviso_bia
    "fim do aviso"
    return

label rw_lanc_letra:
    call st_letra_escreve
    scene bg ponto_noite
    show st_estudante neutral at planos_posicao(left_zoom)
    call st_letra_ponto
    "fim da frase"
    return

label rw_lanc_tunel:
    $ set_time(14, 20)
    call st_tunel_volta
    "fim do túnel"
    return

label rw_lanc_bastao:
    $ set_time(17, 0)
    call st_bastao_papel
    "fim do papel"
    return

label rw_lanc_cafe:
    scene bg casarao_reuniao_dia
    call teste_animado("st_duplicado")
    "fim do café"
    return

testsuite evo_lancamento:
    before testcase:
        $ rw_startup.limpar()
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"

    after testcase:
        $ rw_startup.limpar()

    testcase c07_o_cafe_do_tunel:
        run Jump("rw_lanc_cafe")
        pause until screen "teste_animado_tela"
        click id "ta_palpite_1"
        assert eval ta_palpites["st_duplicado"] == 1
        click id "ta_movimento"
        click id "ta_pular"
        assert eval sum(l["valor"] for l in ta_estado_app(0)["linhas"]) == 500
        assert eval sum(l["valor"] for l in ta_estado_app(1)["linhas"]) == 1000
        click id "ta_seguir"
        pause until "fim do café"

    testcase p14_o_aviso_nao_afirma_o_que_ninguem_sabe:
        run Jump("rw_lanc_aviso")
        advance until screen "choice"
        click "“Encontramos uma instabilidade e já resolvemos.”"
        advance until screen "choice"
        click "Trocar a primeira frase."
        pause until screen "choice"
        click "“Se alguém ligar falando da bolsa, não é a gente.”"
        advance until screen "av_documento_tela"
        assert eval st_aviso_frase == "ligacao"
        assert eval "Ainda não sabemos se alguém copiou" in st_aviso_documentos()[0]["corpo"]
        keysym "K_ESCAPE"
        advance until "Li uma vez e entendi"
        advance until "fim do aviso"

    testcase j12_a_bia_para_onde_a_frase_para:
        run Jump("rw_lanc_letra")
        advance until screen "st_letra_monta"
        click id "st_letra_mandar"
        advance until screen "st_letra_bia"
        assert eval st_letra_resultado()[0] == "gasto"
        click id "st_letra_trocar"
        pause until screen "st_letra_monta"
        click id "st_letra_onde_1"
        click id "st_letra_mandar"
        pause until screen "st_letra_bia"
        assert eval st_letra_resultado()[0] == "lixeira"
        click id "st_letra_trocar"
        pause until screen "st_letra_monta"
        click id "st_letra_qual_1"
        click id "st_letra_mandar"
        pause until screen "st_letra_bia"
        assert eval st_letra_resultado()[0] == "pergunta"
        click id "st_letra_trocar"
        pause until screen "st_letra_monta"
        click id "st_letra_fim_1"
        click id "st_letra_mandar"
        pause until screen "st_letra_bia"
        assert eval st_letra_resultado()[2]
        assert eval len(st_letra_vista()["uso"]["linhas"]) == 3
        click id "st_letra_ficar"
        advance until "fim da frase"
        assert eval "Depois, confirme em Excluir." in st_letra_documentos()[0]["corpo"]

    testcase j12_deixar_a_frase_pela_metade:
        run Jump("rw_lanc_letra")
        advance until screen "st_letra_monta"
        click id "st_letra_mandar"
        advance until screen "st_letra_bia"
        click id "st_letra_ficar"
        advance until "eu completo pra Tainá"
        advance until "fim da frase"

    testcase p12_o_tunel:
        parameter gesto = ["tentou", "esperou"]
        run Jump("rw_lanc_tunel")
        advance until screen "st_tunel_cafe"
        click id "st_tunel_salvar"
        assert eval st_tunel["etapa"] == "preso"
        if eval gesto == "tentou":
            click id "st_tunel_salvar"
        else:
            click id "st_tunel_esperar"
        pause until screen "say"
        assert eval st_tunel["gesto"] == gesto
        advance until screen "st_tunel_cafe"
        assert eval renpy.get_widget("st_tunel_cafe", "st_tunel_cafe_unico") is not None
        click id "st_tunel_mostrar"
        advance until "fim do túnel"

    testcase j14_o_papel_guarda_a_ordem:
        run Jump("rw_lanc_bastao")
        advance until screen "choice"
        click "Deixar dois avisos."
        pause until screen "st_bastao_escolha"
        assert eval renpy.get_widget("st_bastao_escolha", "st_bastao_colar").style.prefix.startswith("insensitive")
        click id "st_bastao_pico"
        click id "st_bastao_tunel"
        assert eval st_bastao_marcas == ("pico", "tunel")
        click id "st_bastao_bia"
        assert eval len(st_bastao_marcas) == 2
        click id "st_bastao_colar"
        advance until "fim do papel"

    testcase j14_sem_papel:
        run Jump("rw_lanc_bastao")
        advance until screen "choice"
        click "Prefiro que a pessoa descubra do jeito dela."
        advance until "fim do papel"
        assert eval st_bastao_marcas == ()

testsuite evo_lancamento_capturas:
    enabled False

    before testcase:
        $ rw_startup.limpar()
        $ renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"

    after testcase:
        $ rw_startup.limpar()

    testcase fotos:
        parameter (modo, maior, so_texto) = [("caixa", False, False), ("maior", True, False), ("texto", False, True)]
        $ rw_startup.limpar(maior=maior, movimento=False, so_texto=so_texto)
        run Jump("rw_lanc_cafe")
        pause until screen "teste_animado_tela"
        click id "ta_palpite_1"
        click id "ta_movimento"
        click id "ta_pular"
        pause 0.4
        screenshot rw_startup.cap("c07_cafe_" + modo)
        click id "ta_seguir"
        pause until "fim do café"
        run Jump("rw_lanc_aviso")
        advance until screen "choice"
        pause 0.5
        screenshot rw_startup.cap("p14_menu_" + modo)
        click "“Se alguém ligar falando da bolsa, não é a gente.”"
        advance until screen "av_documento_tela"
        pause 0.5
        screenshot rw_startup.cap("p14_aviso_" + modo)
        keysym "K_ESCAPE"
        run Jump("rw_lanc_letra")
        advance until screen "st_letra_monta"
        pause 0.5
        screenshot rw_startup.cap("j12_monta_" + modo)
        click id "st_letra_mandar"
        advance until screen "st_letra_bia"
        pause 0.5
        screenshot rw_startup.cap("j12_gasto_" + modo)
        click id "st_letra_trocar"
        click id "st_letra_onde_1"
        click id "st_letra_mandar"
        pause until screen "st_letra_bia"
        pause 0.5
        screenshot rw_startup.cap("j12_lixeira_" + modo)
        click id "st_letra_trocar"
        click id "st_letra_qual_1"
        click id "st_letra_mandar"
        pause until screen "st_letra_bia"
        pause 0.5
        screenshot rw_startup.cap("j12_pergunta_" + modo)
        click id "st_letra_trocar"
        click id "st_letra_fim_1"
        click id "st_letra_mandar"
        pause until screen "st_letra_bia"
        pause 0.5
        screenshot rw_startup.cap("j12_fim_" + modo)
        click id "st_letra_ficar"
        advance until "fim da frase"
        run Jump("rw_lanc_tunel")
        advance until "O que sair primeiro"
        pause 0.6
        screenshot rw_startup.cap("p12_onibus_" + modo)
        advance until "vai arriscar um café"
        pause 0.6
        screenshot rw_startup.cap("p12_tunel_" + modo)
        advance until screen "st_tunel_cafe"
        pause 0.4
        screenshot rw_startup.cap("p12_salvar_" + modo)
        click id "st_tunel_salvar"
        pause 0.4
        screenshot rw_startup.cap("p12_preso_" + modo)
        click id "st_tunel_esperar"
        advance until screen "st_tunel_cafe"
        pause 0.6
        screenshot rw_startup.cap("p12_voltou_" + modo)
        click id "st_tunel_mostrar"
        advance until "fim do túnel"
        run Jump("rw_lanc_bastao")
        advance until screen "choice"
        pause 0.5
        screenshot rw_startup.cap("j14_menu_" + modo)
        click "Deixar dois avisos."
        pause until screen "st_bastao_escolha"
        click id "st_bastao_pico"
        click id "st_bastao_tunel"
        pause 0.4
        screenshot rw_startup.cap("j14_papel_" + modo)
        click id "st_bastao_colar"
        advance until "fim do papel"
