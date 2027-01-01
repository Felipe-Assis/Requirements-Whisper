# Semanas 4 a 8 da Startup: o café repetido (C07), o aviso das 212 pessoas (P14), a frase que a Bia lê (J12),
# o túnel de volta (P12) e o papel para quem chega (J14). Capturas em evo_lancamento_capturas, desligada.
label rw_lanc_aviso:
    scene bg startup_coworking_tarde
    call st_aviso_escreve
    "antes de assinar"
    $ st_aviso_enviado = True
    show st_techlead neutral at planos_posicao(left_zoom)
    show st_estudante portrait at retrato_remoto
    call st_aviso_bia
    "fim do aviso"
    return

label rw_lanc_sem_aviso:
    call st_aviso_bia
    "nada sobre a ligação"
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

    testcase p14_a_frase_enviada_volta_na_ligacao:
        parameter (frase, reacao, segundo) = [("ligacao", "desligou na cara", "ligacao"), ("exposto", "Me ligou antes de responder", "acesso"), ("instavel", "Desligou a tempo", "acesso")]
        run Jump("rw_lanc_aviso")
        advance until screen "choice"
        click "“Encontramos uma instabilidade e já resolvemos.”"
        advance until screen "choice"
        # No meio da troca, nada foi enviado: salvar, voltar e carregar devolvem a mesma dúvida.
        assert eval st_aviso_frase == "instavel" and not st_aviso_documentos()
        run FileSave("rw_p14", confirm=False)
        if eval frase == "instavel":
            click "Deixar essa e contar tudo logo embaixo."
        else:
            click "Trocar a primeira frase."
            pause until screen "choice"
            click id ("choice_opcao_%d" % list(ST_AVISO_FRASES).index(frase))
        advance until screen "av_documento_tela"
        assert eval st_aviso_documento()["estado"] == "Rascunho para assinar"
        run FileLoad("rw_p14", confirm=False)
        pause until screen "choice"
        assert eval st_aviso_frase == "instavel" and not st_aviso_documentos()
        $ renpy.unlink_save("rw_p14")
        if eval frase == "instavel":
            click "Deixar essa e contar tudo logo embaixo."
        else:
            click "Trocar a primeira frase."
            pause until screen "choice"
            click id ("choice_opcao_%d" % list(ST_AVISO_FRASES).index(frase))
        advance until screen "av_documento_tela"
        assert eval st_aviso_frase == frase
        keysym "K_ESCAPE"
        advance until "antes de assinar"
        assert eval not st_aviso_documentos()
        advance until eval reacao in (_last_say_what or "")
        assert eval st_aviso_documentos()[0]["corpo"].startswith(ST_AVISO_FRASES[frase])
        assert eval "Ainda não sabemos se alguém copiou" in st_aviso_documentos()[0]["corpo"]
        advance until screen "choice"
        assert eval len(st_aviso_documentos()) == 1
        if eval segundo == "ligacao":
            click "“Já ligaram em nosso nome. Desligue.”"
        else:
            click "“Alguém de fora abriu a lista.”"
        assert eval len(st_aviso_documentos()) == 1
        advance until "o segundo aviso sai"
        assert eval st_aviso_documentos()[1]["corpo"].startswith("Já ligaram" if segundo == "ligacao" else "Na quinta de manhã")
        advance until "fim do aviso"

    # Quem não passou pela cena do aviso não ouve falar da ligação.
    testcase p14_sem_aviso_nao_ha_ligacao:
        run Jump("rw_lanc_sem_aviso")
        pause until "nada sobre a ligação"
        assert eval not st_aviso_documentos() and st_aviso_segundo is None

    testcase j12_a_bia_para_onde_a_frase_para:
        run Jump("rw_lanc_letra")
        advance until screen "st_letra_monta"
        click id "st_letra_mandar"
        advance until screen "st_letra_bia"
        assert eval st_letra_resultado()[0] == "AL-17" and rw_startup.dedo_em("app_gasto_AL-17")
        assert eval "toque no gasto." in st_letra_documentos()[0]["corpo"]
        click id "st_letra_trocar"
        pause until screen "st_letra_monta"
        # Falar do recibo repetido leva o dedo e a marca para o almoço de baixo.
        click id "st_letra_qual_1"
        click id "st_letra_mandar"
        pause until screen "st_letra_bia"
        assert eval st_letra_resultado()[0] == "AL-18" and rw_startup.dedo_em("app_gasto_AL-18")
        assert eval st_letra_vista()["uso"]["aberto"] == "AL-18" and "de baixo" in st_letra_resultado()[1]
        click id "st_letra_trocar"
        pause until screen "st_letra_monta"
        click id "st_letra_qual_0"
        click id "st_letra_onde_1"
        # Trocar não é ler: até mandar de novo, o notebook guarda a versão que ela leu.
        assert eval "toque no gasto." in st_letra_documentos()[0]["corpo"]
        run FileSave("rw_j12", confirm=False)
        run FileLoad("rw_j12", confirm=False)
        pause until screen "st_letra_monta"
        assert eval st_letra["onde"] == 1 and "toque no gasto." in st_letra_documentos()[0]["corpo"]
        $ renpy.unlink_save("rw_j12")
        click id "st_letra_mandar"
        pause until screen "st_letra_bia"
        assert eval st_letra_resultado()[0] == "lixeira" and "lixeira" in st_letra_documentos()[0]["corpo"]
        click id "st_letra_trocar"
        pause until screen "st_letra_monta"
        click id "st_letra_qual_1"
        click id "st_letra_mandar"
        pause until screen "st_letra_bia"
        assert eval st_letra_resultado()[0] == "pergunta" and st_letra_vista()["uso"]["pendente"] == "AL-18"
        # Ao lado do Excluir, sem tocar nele.
        assert eval not rw_startup.dedo_em("app_confirmar") and rw_startup.dedo_em("app_confirmar", 110)
        click id "st_letra_trocar"
        pause until screen "st_letra_monta"
        click id "st_letra_fim_1"
        click id "st_letra_mandar"
        pause until screen "st_letra_bia"
        assert eval st_letra_resultado()[2]
        assert eval len(st_letra_vista()["uso"]["linhas"]) == 3
        click id "st_letra_ficar"
        advance until "fim da frase"
        assert eval st_letra_documentos()[0]["corpo"] == "Para apagar um gasto, toque na lixeira ao lado do gasto. Se o mesmo recibo aparecer duas vezes, escolha o de baixo. Depois, confirme em Excluir."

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
        pause until "Quinta-feira, 14h20"
        $ rw_tunel_antes = [renpy.get_image_bounds(p)[2] for p in ("st_ceo", "st_qualidade")]
        advance until screen "st_tunel_cafe"
        click id "st_tunel_salvar"
        assert eval st_tunel["etapa"] == "preso"
        run FileSave("rw_p12", confirm=False)
        click id "st_tunel_esperar"
        pause until screen "say"
        run Rollback()
        pause until screen "st_tunel_cafe"
        run FileLoad("rw_p12", confirm=False)
        pause until screen "st_tunel_cafe"
        assert eval st_tunel == {"etapa": "preso", "gesto": None}
        $ renpy.unlink_save("rw_p12")
        if eval gesto == "tentou":
            click id "st_tunel_salvar"
        else:
            click id "st_tunel_esperar"
        pause until screen "say"
        assert eval st_tunel["gesto"] == gesto
        advance until screen "st_tunel_cafe"
        assert eval renpy.get_widget("st_tunel_cafe", "st_tunel_cafe_unico") is not None
        click id "st_tunel_mostrar"
        # Depois do túnel, a janela continua com a luz de antes dele.
        assert eval renpy.showing("bg onibus_dia")
        $ rw_tunel_depois = [renpy.get_image_bounds(p)[2] for p in ("st_ceo", "st_qualidade")]
        $ print("TUNEL", rw_tunel_antes, rw_tunel_depois)
        assert eval all(abs(a - b) < 3 for a, b in zip(rw_tunel_antes, rw_tunel_depois))
        advance until "fim do túnel"

    # No avanço rápido o café aparece, e ninguém escolheu esperar.
    testcase p12_pular_nao_grava_escolha:
        run Jump("rw_lanc_tunel")
        run Skip()
        pause until "aparece um café só" or "fim do túnel"
        $ renpy.config.skipping = None
        advance until "fim do túnel"
        assert eval st_tunel == {"etapa": "voltou", "gesto": None}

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
        run FileSave("rw_j14", confirm=False)
        click id "st_bastao_tunel"
        assert eval st_bastao_marcas == ("pico",)
        run FileLoad("rw_j14", confirm=False)
        pause until screen "st_bastao_escolha"
        assert eval st_bastao_marcas == ("pico", "tunel") and rw_bastao_ler() == ()
        $ renpy.unlink_save("rw_j14")
        click id "st_bastao_colar"
        pause until screen "say"
        # A cena da Startup pergunta só se colou. Nas outras rotas a tela devolve os avisos.
        assert eval _return is True
        advance until "fim do papel"
        assert eval rw_bastao_ler() == ("pico", "tunel")

    # Marcar dois e sair sem colar não deixa papel nenhum.
    testcase j14_desistir_com_dois_marcados:
        run Jump("rw_lanc_bastao")
        advance until screen "choice"
        click "Deixar dois avisos."
        pause until screen "st_bastao_escolha"
        click id "st_bastao_pico"
        click id "st_bastao_tunel"
        click id "st_bastao_sem"
        advance until "fim do papel"
        assert eval rw_bastao_ler() == ()

    # O brinde escolhido é o que fica no papel do notebook, da semana 5 à 8.
    testcase p13_o_papel_tem_a_frase_do_brinde:
        parameter (fala, brinde) = [("“Aos mil, e aos que vão continuar usando.”", "mil"), ("“Ao time que me recebeu tão bem.”", "time"), ("“Ao próximo bug que a gente vai achar antes do usuário.”", "bug")]
        # Sem a ligação de Lorena, que toca na chegada.
        $ ligacoes["lorena_s4"] = "atendida"
        run Jump("st_14_comemoracao")
        if eval not st_brinde:
            advance until screen "choice"
            click id ("choice_opcao_%d" % rw_startup.indice(fala))
            pause 0.2
        if eval not st_brinde:
            advance until screen "choice"
            click id ("choice_opcao_%d" % rw_startup.indice(fala))
            pause 0.2
        if eval not st_brinde:
            advance until screen "choice"
            click id ("choice_opcao_%d" % rw_startup.indice(fala))
            pause 0.2
        if eval not st_brinde:
            advance until screen "choice"
            click id ("choice_opcao_%d" % rw_startup.indice(fala))
            pause 0.2
        if eval not st_brinde:
            advance until screen "choice"
            click id ("choice_opcao_%d" % rw_startup.indice(fala))
            pause 0.2
        if eval not st_brinde:
            advance until screen "choice"
            click id ("choice_opcao_%d" % rw_startup.indice(fala))
            pause 0.2
        assert eval st_brinde == brinde
        run Jump("st_17_testes_seguranca")
        advance until "Lorena já está na mesa longa"
        assert eval renpy.showing("st_papel_brinde")
        # Com o papel da meta e as opções na tela, ele sai do caminho.
        advance until screen "choice"
        assert eval not renpy.showing("st_papel_brinde")

    testcase p13_sem_brinde_nao_ha_papel:
        run Jump("st_17_testes_seguranca")
        advance until "Lorena já está na mesa longa"
        assert eval not renpy.showing("st_papel_brinde")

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
        advance until "desligou na cara"
        pause 0.5
        screenshot rw_startup.cap("p14_rayane_" + modo)
        advance until screen "choice"
        pause 0.5
        screenshot rw_startup.cap("p14_segundo_" + modo)
        $ st_brinde = {"caixa": "mil", "maior": "time", "texto": "bug"}[modo]
        run Jump("st_17_testes_seguranca")
        advance until "Lorena já está na mesa longa"
        pause 0.6
        screenshot rw_startup.cap("p13_semana7_" + modo)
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
