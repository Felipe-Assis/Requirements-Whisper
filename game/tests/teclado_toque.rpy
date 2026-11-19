# Digitação por toque (web): currículo, escrita, evidência, oficina do Farol e
# renpy.input (apelido do gato). O teste liga o mesmo indicador que o SDK usa
# no RenPyWeb com toque (interface.touch_keyboard) e a variante "touch", que
# seleciona o teclado do jogo. Capturas vão para RW_INSPECAO_DIR.

init python:
    def rw_toque_ligar(ligar=True):
        renpy.game.interface.touch_keyboard = ligar
        variantes = [v for v in config.variants if v != "touch"]
        config.variants = (["touch"] + variantes) if ligar else variantes
        renpy.restart_interaction()

    def rw_toque_digitar(texto):
        # Texto SDL, como o teclado do aparelho entrega acentos.
        import renpy.pygame as pygame
        pygame.event.post(pygame.event.Event(pygame.TEXTINPUT, text=texto, test=True))

    def rw_toque_rascunho():
        tela = renpy.get_screen("editor_toque")
        return tela.scope["rascunho"] if tela else None

    def rw_toque_tecla(c):
        return "teclado_tecla_%d" % ord(c)


label rw_toque_curriculo:
    $ rw_curriculo_retorno = None
    call screen curriculo_inicial
    $ rw_curriculo_retorno = _return
    "Teste concluído."
    return

label rw_toque_apelido:
    call favor_jardim_escolher_nome
    "Fim do apelido."
    return

testsuite teclado_toque:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ rw_toque_ligar(True)

    after testcase:
        $ rw_toque_ligar(False)

    testcase curriculo_tratamentos_por_toque_sem_teclado:
        run Jump("rw_toque_curriculo")
        pause until screen "curriculo_inicial"
        # Sem input ativo o teclado não aparece; o toque no centro de cada
        # tratamento escolhe a opção e não escreve no nome.
        assert not screen "_touch_keyboard"
        screenshot rw_insp.cap("toque_curriculo")
        click id "curriculo_genero_Outro"
        assert eval renpy.get_screen("curriculo_inicial").scope["genero"] == "Outro"
        click id "curriculo_genero_Masculino"
        assert eval renpy.get_screen("curriculo_inicial").scope["genero"] == "Masculino"
        click id "curriculo_genero_Feminino"
        assert eval renpy.get_screen("curriculo_inicial").scope["genero"] == "Feminino"
        click id "curriculo_genero_Feminino"
        assert eval renpy.get_screen("curriculo_inicial").scope["genero"] == ""
        assert eval renpy.get_screen("curriculo_inicial").scope["nome"] == ""
        assert not screen "_touch_keyboard"
        # Sem nome e sem tratamento também segue: Alex, tratamento vazio.
        click id "curriculo_continuar"
        advance until "Teste concluído."
        assert eval rw_curriculo_retorno == {"nome": "Alex", "genero": ""}

    testcase curriculo_nome_com_acento_no_teclado_do_jogo:
        run Jump("rw_toque_curriculo")
        pause until screen "curriculo_inicial"
        click id "curriculo_nome"
        pause until screen "_touch_keyboard"
        assert screen "editor_toque"
        click id "teclado_maiusc"
        click id rw_toque_tecla("j")
        click id rw_toque_tecla("o")
        click id rw_toque_tecla("ã")
        click id rw_toque_tecla("o")
        pause until eval rw_toque_rascunho() == "João"
        screenshot rw_insp.cap("toque_editor_nome")
        # Concluir do teclado guarda e recolhe o teclado.
        click id "teclado_concluir"
        pause until not screen "editor_toque"
        pause until not screen "_touch_keyboard"
        assert eval renpy.get_screen("curriculo_inicial").scope["nome"] == "João"
        # Cancelar mantém o nome anterior.
        click id "curriculo_nome"
        pause until screen "_touch_keyboard"
        click id "teclado_apagar"
        $ rw_toque_digitar("Zé")
        pause until eval rw_toque_rascunho() == "JoãZé"
        click id "editor_toque_cancelar"
        pause until not screen "_touch_keyboard"
        assert eval renpy.get_screen("curriculo_inicial").scope["nome"] == "João"
        click id "curriculo_genero_Outro"
        click id "curriculo_continuar"
        advance until "Teste concluído."
        assert eval rw_curriculo_retorno == {"nome": "João", "genero": "Outro"}

    testcase curriculo_texto_maior_e_editor:
        $ persistent.texto_maior = True
        run Jump("rw_toque_curriculo")
        pause until screen "curriculo_inicial"
        screenshot rw_insp.cap("toque_curriculo", True)
        click id "curriculo_nome"
        pause until screen "_touch_keyboard"
        $ rw_toque_digitar("Ana Lúcia")
        pause until eval rw_toque_rascunho() == "Ana Lúcia"
        screenshot rw_insp.cap("toque_editor_nome", True)
        click id "editor_toque_concluir"
        pause until not screen "_touch_keyboard"
        $ persistent.texto_maior = False
        assert eval renpy.get_screen("curriculo_inicial").scope["nome"] == "Ana Lúcia"

    testcase escrita_requisito_criterio_e_revisao:
        run Jump("rw_teste_escrita")
        advance until screen "escrita_input"
        assert not screen "_touch_keyboard"
        click id "input"
        pause until screen "_touch_keyboard"
        $ rw_toque_digitar("A ação é válida")
        pause until eval rw_toque_rascunho() == "A ação é válida"
        screenshot rw_insp.cap("toque_editor_escrita")
        click id "editor_toque_concluir"
        pause until not screen "_touch_keyboard"
        assert eval escrita_texto_editor == "A ação é válida"
        # Reabrir o editor começa do texto guardado; cancelar não perde nada.
        click id "input"
        pause until screen "_touch_keyboard"
        assert eval rw_toque_rascunho() == "A ação é válida"
        $ rw_toque_digitar(" e mais")
        click id "editor_toque_cancelar"
        pause until not screen "_touch_keyboard"
        assert eval escrita_texto_editor == "A ação é válida"
        click id "escrita_avancar"
        pause 1.0
        pause until eval renpy.get_screen("escrita_input") is not None and renpy.get_screen("escrita_input").scope.get("etapa") == 2
        click id "input"
        pause until screen "_touch_keyboard"
        $ rw_toque_digitar("Dado um gasto, quando cancelo, então o total não muda.")
        click id "teclado_concluir"
        pause until not screen "_touch_keyboard"
        click id "escrita_avancar"
        pause until screen "escrita_revisao"
        # Voltar para revisar devolve os dois textos ao editor.
        click id "escrita_reescrever"
        pause until screen "escrita_input"
        assert eval escrita_texto_editor == "A ação é válida"
        click id "escrita_avancar"
        pause until eval renpy.get_screen("escrita_input") is not None and renpy.get_screen("escrita_input").scope.get("etapa") == 2
        assert eval escrita_texto_editor == "Dado um gasto, quando cancelo, então o total não muda."
        click id "escrita_avancar"
        pause until screen "escrita_revisao"
        click id "escrita_pendente"
        advance until "Fim do teste de escrita"
        assert eval escritas["rw_teste"]["req"] == "A ação é válida"
        assert eval escritas["rw_teste"]["crit"] == "Dado um gasto, quando cancelo, então o total não muda."

    testcase evidencia_trecho_por_toque:
        $ escrita_atual = {"req": "A ação é válida para a estudante.", "crit": "Cancelar preserva o total."}
        $ escrita_marcas = [False, False, False, False]
        run Show("escrita_evidencias_tela")
        pause until screen "escrita_evidencias_tela"
        assert not screen "_touch_keyboard"
        click id "evidencia_trecho"
        pause until screen "_touch_keyboard"
        $ rw_toque_digitar("A ação é válida")
        click id "editor_toque_concluir"
        pause until not screen "_touch_keyboard"
        click id "evidencia_conferir"
        pause until eval escrita_atual.get("evidencias", {}).get(0) == "A ação é válida"
        assert eval escrita_marcas == [False, False, False, False]
        click id "evidencia_voltar"
        pause until not screen "escrita_evidencias_tela"

    testcase farol_motivo_por_toque_reabre_uma_vez:
        $ co_farol_escolher_patch("atomico")
        $ co_farol_preparar_reabertura()
        $ co_farol_motivo = ""
        run Jump("rw_teste_oficina_farol")
        advance until screen "co_oficina_farol"
        assert not screen "_touch_keyboard"
        click id "co_farol_motivo"
        pause until screen "_touch_keyboard"
        $ rw_toque_digitar("A VPN ainda cai.")
        click id "teclado_nova_linha"
        $ rw_toque_digitar("Na subestação.")
        pause until eval rw_toque_rascunho() == "A VPN ainda cai.\nNa subestação."
        screenshot rw_insp.cap("toque_editor_farol")
        click id "editor_toque_concluir"
        pause until not screen "_touch_keyboard"
        assert eval co_farol_motivo == "A VPN ainda cai.\nNa subestação."
        click id "co_farol_reabrir"
        assert eval co_farol_resumo()["reaberto"]
        assert eval co_farol_motivo == "A VPN ainda cai.\nNa subestação."
        click id "co_farol_sair"
        pause until "Retorno ao mesmo roteiro após a bancada do Compasso."

    testcase apelido_do_gato_concluir_e_cancelar:
        run Jump("rw_toque_apelido")
        pause until screen "choice"
        click "Propor outro apelido"
        pause until screen "input"
        pause until screen "_touch_keyboard"
        assert screen "input"
        $ rw_toque_digitar("Mingau Pé")
        screenshot rw_insp.cap("toque_input_apelido")
        click id "input_concluir"
        pause until "Vamos chamar de"
        assert not screen "_touch_keyboard"
        advance until screen "choice"
        click "Confirmar este apelido"
        advance until "Fim do apelido."
        assert eval favor_historia_valor("foto_joice", "gato_nome", "") == "Mingau Pé"
        run Jump("rw_toque_apelido")
        pause until screen "choice"
        click "Propor outro apelido"
        pause until screen "_touch_keyboard"
        $ rw_toque_digitar("Outro")
        click id "input_cancelar"
        pause until "Nenhum nome foi trocado"
        assert not screen "_touch_keyboard"
        advance until "Fim do apelido."
        assert eval favor_historia_valor("foto_joice", "gato_nome", "") == "Mingau Pé"

    testcase texto_maior_tambem_amplia_no_celular:
        $ persistent.texto_maior = True
        assert eval texto_maior_ativo()
        # Base do celular (variante small) é 45; a opção precisa crescer a partir dela.
        assert eval tamanho_texto_maior(45, 42) > 45
        # No computador o tamanho ampliado continua o mesmo de antes.
        assert eval tamanho_texto_maior(33, 42) == 42
        $ rw_toque_variantes = list(config.variants)
        $ config.variants = ["small"] + rw_toque_variantes
        assert eval altura_caixa_fala(True) > altura_caixa_fala(False)
        $ config.variants = rw_toque_variantes
        $ persistent.texto_maior = False
        assert eval not texto_maior_ativo()


    testcase sem_toque_mantem_campo_html_do_navegador:
        # O jogo só troca o campo HTML de renpy.input na web com toque; no
        # navegador de computador o teclado físico continua com o campo nativo.
        assert eval config.web_input == (not (renpy.variant("web") and renpy.variant("touch")))
        assert eval config.web_input

    testcase curriculo_no_celular_cabe_com_texto_maior:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_toque_variantes = list(config.variants)
        $ config.variants = ["small"] + rw_toque_variantes
        run Jump("rw_toque_curriculo")
        pause until screen "curriculo_inicial"
        screenshot rw_insp.cap("toque_curriculo_celular", maior)
        # Os toques abaixo, no centro de cada controle, mostram que nome,
        # tratamentos e salvar continuam alcançáveis.
        click id "curriculo_genero_Masculino"
        assert eval renpy.get_screen("curriculo_inicial").scope["genero"] == "Masculino"
        click id "curriculo_nome"
        pause until screen "_touch_keyboard"
        $ rw_toque_digitar("João")
        screenshot rw_insp.cap("toque_editor_celular", maior)
        click id "editor_toque_concluir"
        pause until not screen "_touch_keyboard"
        click id "curriculo_genero_Outro"
        click id "curriculo_continuar"
        advance until "Teste concluído."
        $ config.variants = rw_toque_variantes
        $ persistent.texto_maior = False
        assert eval rw_curriculo_retorno == {"nome": "João", "genero": "Outro"}
