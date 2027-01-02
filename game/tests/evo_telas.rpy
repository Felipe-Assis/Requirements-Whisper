# Telas do sistema (frente 1B): palavra tocável, pausa dramática e peças dos produtos.
#   $env:RW_INSPECAO_DIR = "X:/dev-tmp/requirements-whisper/<tarefa>/capturas"
init python:
    def rw_telas_captura(nome):
        pasta = os.environ.get("RW_INSPECAO_DIR")
        if pasta:
            os.makedirs(pasta, exist_ok=True)
            renpy.screenshot(os.path.join(pasta, nome + ".png"))

    def rw_telas_links():
        """Palavras tocáveis que o teclado alcança agora."""
        return [f.arg for f in renpy.display.focus.focus_list if isinstance(f.widget, TextoFala)]

    def rw_telas_marcas_por_fala():
        """Falas da história com mais de duas marcas ou com termo que não existe."""
        import re
        erros = []
        for arquivo in renpy.list_files():
            if not (arquivo.startswith("story/") or arquivo.startswith("tl/")) or not arquivo.endswith(".rpy"):
                continue
            for n, linha in enumerate(renpy.file(arquivo).read().decode("utf-8").splitlines(), 1):
                marcas = re.findall(r"\{termo=([^}:]*)", linha)
                if len(marcas) > 2 or [m for m in marcas if m not in GLOSSARIO] or len(marcas) != linha.count("{/termo}"):
                    erros.append("%s:%d" % (arquivo, n))
        return erros

label rw_teste_termos:
    scene bg escritorio_tarde_bancada
    show developer_ai positive at center_zoom
    developer_ai "Falando nisso, alguém já trabalhou com {termo=deploy}deploy{/termo} automatizado? Queria testar umas integrações {termo=ci}CI/CD{/termo}."
    developer_ai "Depois das palavras."
    "{i}Na parede, uma folha com a palavra {termo=sprint:developer_management}sprint{/termo}.{/i}"
    "Fim dos termos."
    return

label rw_teste_pausa:
    scene bg escritorio_tarde_bancada
    show developer_ai positive at center_zoom
    "Antes da pausa."
    $ rw_pausa_comeca()
    "Durante a pausa."
    show developer_ai thinking
    "Outra expressão."
    $ rw_pausa_termina()
    "Depois da pausa."
    return

screen rw_teste_produtos():
    add Solid("#101820")
    hbox:
        pos (30, 90)
        spacing 30
        for rota, rotulo, valor, linhas, acao in (
                ("startup", "Total do mês", "R$ 100,00", (("talher", "Almoço"), ("livro", "Livros"), ("onibus", "Transporte")), "Lançar gasto"),
                ("saude", "Próximo atendimento, 14h", "Seu Ivo", (("prancheta", "Histórico de tabagismo"), ("coracao", "Teste de Fagerström"), ("agenda", "Retorno")), "Salvar a ficha"),
                ("corporativo", "Chamado 48213, aberto por Edson", "Resolvido", (("prancheta", "Aberto"), ("nota", "Solução registrada"), ("relogio", "Encerrado")), "Reabrir chamado")):
            $ pre = produto_prefixo(rota)
            frame:
                style (pre + "_documento")
                xsize 600
                xfill False
                vbox:
                    spacing 12
                    use produto_assinatura(rota, "Outubro", 28)
                    use produto_destaque(rota, rotulo, valor)
                    vbox:
                        spacing (10 if rota == "startup" else 0)
                        for i, (icone, nome) in enumerate(linhas):
                            use produto_linha(rota, icone, atual=(i == 1), ponta=("primeira", None, "ultima")[i]):
                                text nome style (pre + "_texto") yalign 0.5 min_width 340
                                if rota == "startup":
                                    button:
                                        style "miudo_icone_botao"
                                        alt "Excluir"
                                        action NullAction()
                                        add rw_icone("lixo", "#5b3bc4", 34)
                    textbutton "Escolhido" style (pre + "_botao") selected True action NullAction() id (pre + "_escolhido")
                    textbutton "Comum" style (pre + "_botao") selected False action NullAction() id (pre + "_comum")
                    textbutton acao style (pre + "_principal") xfill True action NullAction()
    vbox:
        pos (30, 14)
        use painel_passos(["Testar a versão anterior", "Trocar a versão", "Repetir os testes"], 1)
    hbox:
        align (0.5, 0.94)
        spacing 20
        textbutton "Guardar e voltar" style "painel_botao" action NullAction() id "painel_comum"
        textbutton "Próximo passo" style "painel_principal" action NullAction() id "painel_proximo"

testsuite evo_telas:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ persistent.rw_glossario_ativo = True
        $ persistent.vida_movimento = True
        $ persistent.texto_maior = False
        $ _preferences.text_cps = 0
        run Start()
        pause until screen "say"

    testcase palavra_abre_guarda_e_nao_avanca:
        run Jump("rw_teste_termos")
        pause until "Falando nisso"
        pause 0.3
        $ rw_telas_captura("termo_fala")
        assert eval len(rw_telas_links()) == 2
        move pos (960, 200)
        pause 0.1
        keysym "K_DOWN"
        pause 0.2
        assert eval renpy.display.focus.argument == 1
        $ rw_telas_captura("termo_foco")
        keysym "K_RETURN"
        pause until screen "glossario_termo"
        $ rw_telas_captura("termo_aberto")
        assert eval len(rw_palavras) == 1 and rw_palavras[0]["quem"] == "developer_ai"
        $ _preferences.afm_enable = True
        $ _preferences.afm_time = 1
        pause 3.0
        assert screen "glossario_termo"
        $ _preferences.afm_enable = False
        keysym "K_ESCAPE"
        pause until not screen "glossario_termo"
        assert "Falando nisso"
        assert eval not renpy.get_screen("save")
        keysym "K_RETURN"
        pause until "Depois das palavras."
        assert eval len(rw_palavras) == 1
        assert eval "{" not in renpy.filter_text_tags(_history_list[-1].what, allow=[])
        advance until "Na parede"
        run Function(glossario_abrir, "sprint:developer_management")
        pause until screen "glossario_termo"
        assert eval [p["termo"] for p in rw_palavras][-1] == "sprint" and rw_palavras[-1]["quem"] == "developer_management"
        run Function(glossario_fechar)
        run Function(glossario_abrir, "sprint:developer_management")
        pause until screen "glossario_termo"
        run Function(glossario_fechar)
        assert eval len(rw_palavras) == 2

    # Na cena, com Texto maior, as duas palavras ficam em linhas diferentes: a seta vai de uma à outra.
    testcase segunda_palavra_pelo_teclado:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "saude"
        run Jump("scene_3_reuniao_inicial")
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until "Falando nisso, alguém"
        pause 0.4
        move pos (960, 200)
        pause 0.1
        python hide:
            alvo = [f for f in renpy.display.focus.focus_list if isinstance(f.widget, TextoFala)][0]
            renpy.display.focus.change_focus(alvo)
        pause 0.2
        $ rw_telas_primeira = renpy.display.focus.argument
        keysym "K_RIGHT"
        pause 0.2
        assert eval renpy.display.focus.argument == rw_telas_primeira + 1
        keysym "K_LEFT"
        pause 0.2
        assert eval renpy.display.focus.argument == rw_telas_primeira
        keysym "K_RIGHT"
        pause 0.2
        $ rw_telas_captura("termo_ci" + ("_maior" if maior else ""))
        keysym "K_RETURN"
        pause until screen "glossario_termo"
        assert eval rw_palavras[-1]["termo"] == "ci"
        keysym "K_ESCAPE"
        pause until not screen "glossario_termo"
        assert "Falando nisso, alguém"
        $ persistent.texto_maior = False

    testcase palavra_desligada_e_texto_maior:
        $ persistent.rw_glossario_ativo = False
        run Jump("rw_teste_termos")
        pause until "Falando nisso"
        assert eval not rw_telas_links()
        $ rw_telas_captura("termo_desligado")
        $ persistent.rw_glossario_ativo = True
        $ persistent.texto_maior = True
        run Function(glossario_abrir, "ci")
        pause until screen "glossario_termo"
        $ rw_telas_captura("termo_aberto_maior")
        run Function(glossario_fechar)
        $ persistent.texto_maior = False

    testcase salvar_com_palavra:
        run Jump("rw_teste_termos")
        pause until "Falando nisso"
        run Function(glossario_abrir, "deploy")
        run Function(glossario_fechar)
        run FileSave("evo_telas", confirm=False)
        advance until "Fim dos termos."
        run FileLoad("evo_telas", confirm=False)
        pause until "Falando nisso"
        assert eval [p["termo"] for p in rw_palavras] == ["deploy"]
        run FileDelete("evo_telas", confirm=False)

    testcase marcas_da_historia:
        assert eval rw_telas_marcas_por_fala() == []

    testcase pausa_para_pessoas_e_som:
        $ _preferences.transitions = 2
        run Jump("rw_teste_pausa")
        pause until "Antes da pausa."
        pause 1.0
        $ rw_telas_y = renpy.get_image_bounds("developer_ai")
        pause 0.6
        assert eval renpy.get_image_bounds("developer_ai") != rw_telas_y
        advance until "Durante a pausa."
        assert eval rw_pausa
        pause 0.4
        $ rw_telas_y = renpy.get_image_bounds("developer_ai")
        pause 0.8
        assert eval renpy.get_image_bounds("developer_ai") == rw_telas_y
        assert eval _rw_audio_mix[2] and _rw_crossfade_gain == 0
        advance until "Outra expressão."
        pause 0.3
        $ rw_telas_y = renpy.get_image_bounds("developer_ai")
        pause 0.8
        assert eval renpy.get_image_bounds("developer_ai") == rw_telas_y
        run FileSave("evo_telas", confirm=False)
        advance until "Depois da pausa."
        assert eval not rw_pausa
        pause 0.5
        $ rw_telas_y = renpy.get_image_bounds("developer_ai")
        pause 0.8
        assert eval renpy.get_image_bounds("developer_ai") != rw_telas_y
        assert eval _rw_crossfade_gain > 0
        run Rollback()
        pause until "Outra expressão."
        assert eval rw_pausa
        pause 0.4
        assert eval _rw_crossfade_gain == 0
        run FileLoad("evo_telas", confirm=False)
        pause until "Outra expressão."
        pause 0.4
        assert eval rw_pausa and _rw_crossfade_gain == 0
        run FileDelete("evo_telas", confirm=False)
        advance until "Depois da pausa."
        assert eval not rw_pausa
        $ _preferences.transitions = 0

    testcase produtos_e_bancada:
        # Com o estilo errado, o miolo da placa saía do botão e cobria a tela.
        assert eval tuple(renpy.render(rw_placa("#ffffff", "#000000"), 300, 100, 0, 0).get_size()) == (300, 100)
        run Show("rw_teste_produtos")
        pause 0.4
        $ rw_telas_captura("produtos")
        $ renpy.set_focus("rw_teste_produtos", "miudo_escolhido")
        pause 0.4
        $ rw_telas_captura("produtos_foco")
        $ renpy.set_focus("rw_teste_produtos", "painel_proximo")
        pause 0.4
        $ rw_telas_captura("produtos_foco_painel")
        run Hide("rw_teste_produtos")

testsuite evo_preferencias:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ persistent.texto_maior = False
        $ persistent.vida_movimento = True
        run Start()
        pause until screen "say"

    after testcase:
        $ persistent.texto_maior = False
        $ persistent.vida_movimento = True
        $ persistent.rw_reacoes_curtas = True
        $ persistent.rw_toque_celular = False
        $ _preferences.transitions = 0

    testcase paginas_cabem_sem_rolagem:
        parameter maior = [False, True]
        parameter pagina = ["texto", "som", "imagem", "salvar"]
        $ persistent.texto_maior = maior
        run ShowMenu("preferences", pagina=pagina)
        pause until screen "preferences"
        pause 0.4
        $ rw_telas_captura("prefs_" + pagina + ("_maior" if maior else ""))
        assert eval renpy.render(renpy.get_widget("preferences", "pref_conteudo"), 1664, 3000, 0, 0).height <= 700
        assert eval max([f.x + f.w for f in renpy.display.focus.focus_list if f.x]) <= 1840
        assert eval max([f.y + f.h for f in renpy.display.focus.focus_list if f.x]) <= 1080
        keysym "K_ESCAPE"
        pause until not screen "preferences"

    testcase escolhas_e_testes:
        assert eval not persistent.texto_maior and not persistent.rw_voz_cenas and not persistent.rw_toque_celular and persistent.rw_reacoes_curtas
        run ShowMenu("preferences")
        pause until screen "preferences"
        click id "pref_glossario_nao"
        assert eval persistent.rw_glossario_ativo is False
        click id "pref_glossario"
        assert eval persistent.rw_glossario_ativo is True
        click id "pref_pagina_som"
        click id "pref_reacoes_testar"
        pause 0.2
        assert eval "voice" in renpy.music.get_playing("voice")
        click id "pref_reacoes_nao"
        assert eval not rw_audio_speak("developer_requirements", "duvida")
        click id "pref_toque_testar"
        pause 0.1
        assert eval RW_AUDIO_LOG[-1] == ("chamada", False) and "cell_vibration" in renpy.music.get_playing("sound")
        click id "pref_toque_celular"
        click id "pref_toque_testar"
        assert eval RW_AUDIO_LOG[-1] == ("chamada", True)
        click id "pref_voz_cenas"
        assert eval persistent.rw_voz_cenas is True
        click id "pref_voz_cenas_nao"
        click id "pref_pagina_imagem"
        $ _preferences.transitions = 2
        click id "pref_movimento_testar"
        pause until screen "pref_exemplo_movimento"
        pause 0.3
        $ rw_telas_captura("prefs_movimento")
        assert eval renpy.get_screen("pref_exemplo_movimento").scope["mexe"]
        keysym "K_ESCAPE"
        pause until not screen "pref_exemplo_movimento"
        assert screen "preferences"
        click id "pref_vida_movimento_nao"
        click id "pref_movimento_testar"
        pause until screen "pref_exemplo_movimento"
        pause 0.2
        assert eval not renpy.get_screen("pref_exemplo_movimento").scope["mexe"]
        click id "pref_exemplo_fechar"
        pause until not screen "pref_exemplo_movimento"
        keysym "K_ESCAPE"
        pause until not screen "preferences"

init python:
    import io, time, zipfile

    def rw_partida_escrever(slot, conteudo):
        """Põe o conteúdo no lugar do arquivo, como um disco com defeito deixaria."""
        for local in renpy.loadsave.location.active_locations():
            with open(local.filename(slot), "wb") as arquivo:
                arquivo.write(conteudo)
        renpy.loadsave.location.scan()
        renpy.loadsave.clear_slot(slot)

    def rw_partida_datar(datas):
        for slot, quando in datas.items():
            for local in renpy.loadsave.location.active_locations():
                os.utime(local.filename(slot), (quando, quando))
        renpy.loadsave.location.scan()

    def rw_partida_defeito(caso, slot):
        """Os bytes de uma partida boa com um defeito de arquivo ou outra raiz no JSON."""
        bons = rw_partida_bytes(slot)
        if caso == "zero":
            return b""
        if caso == "truncado":
            return bons[:len(bons) // 2]
        trocas = {"miolo": {}, "log_vazio": {"log": b""}}.get(caso, {"json": caso})
        novo = io.BytesIO()
        with zipfile.ZipFile(io.BytesIO(bons)) as antigo, zipfile.ZipFile(novo, "w") as z:
            for nome in antigo.namelist():
                z.writestr(nome, trocas[nome] if nome in trocas else antigo.read(nome))
        if caso == "miolo":
            # O arquivo abre e lista o conteúdo; só a partida lá dentro está estragada.
            bons = bytearray(novo.getvalue())
            meio = bons.index(zipfile.ZipFile(novo).read("log")) + 50
            bons[meio:meio + 8] = b"\0" * 8
            return bytes(bons)
        return novo.getvalue()

    def rw_partida_bytes(slot):
        for local in renpy.loadsave.location.active_locations():
            if os.path.exists(local.filename(slot)):
                with open(local.filename(slot), "rb") as arquivo:
                    return arquivo.read()

    def rw_partida_gravar(slot, foto=True, **bloco):
        """Grava com o JSON que o caso pede, no lugar do que o jogo escreveria."""
        antes = list(config.save_json_callbacks)
        config.save_json_callbacks[:] = [lambda dados: dados.update(bloco)]
        try:
            renpy.save(slot, include_screenshot=foto)
        finally:
            config.save_json_callbacks[:] = antes

    def rw_partida_contexto(rota, semana, concluida=None):
        return {"rota": rota, "semana": semana, "semana_concluida": concluida, "assunto": "Assunto do teste", "feito": "",
                "proxima_semana": concluida + 1 if concluida and concluida < 8 else None, "pendencia": "",
                "proximo": "Próximo passo do teste."}

    def rw_partida_erro(funcao, *args):
        try:
            funcao(*args)
            return ""
        except Exception as erro:
            return repr(erro)

    def rw_partida_pergunta():
        return renpy.get_screen("confirm").scope["message"]

    def rw_partida_titulo(tela):
        return renpy.get_widget(tela, "partida_titulo").text[0]

    def rw_partida_marcado(tela, nome):
        """Num textbutton, o id leva ao texto; o estilo dele acompanha o do botão."""
        return renpy.get_widget(tela, nome).style.prefix.startswith("selected_")

    class _RwPartidaFora(NoRollback):
        """O que o teste precisa lembrar depois de carregar: variáveis da partida voltam ao que eram."""
        escolha = nove = vinte = None

    rw_partida_fora = _RwPartidaFora()

    RW_PARTIDA_TELAS = {"nome": "say", "celular": "contacts_screen", "bancada": "co_oficina_farol", "pausa": "say"}

    def rw_partida_escolha():
        """Ponta direita da última opção do menu, fora do painel do resumo."""
        f = [f for f in renpy.display.focus.focus_list if f.screen and f.screen.screen_name[0] == "choice"][-1]
        return (int(f.x + f.w - 25), int(f.y + f.h / 2))

    def rw_partida_focos():
        return {f.screen.screen_name[0] if f.screen else "" for f in renpy.display.focus.focus_list}

    def rw_partida_lenta(ligar, _original=renpy.display.pgrender.load_image):
        """Decodificação demorada, para apagar com a leitura da foto em curso."""
        def lenta(arquivo, nome, *args, **kwargs):
            if "screenshot" in str(nome):
                time.sleep(0.4)
            return _original(arquivo, nome, *args, **kwargs)
        renpy.display.pgrender.load_image = lenta if ligar else _original

    def rw_partida_apagar_lendo(segundos, ler=False):
        import threading
        fim = time.time() + segundos
        while time.time() < fim:
            for n in range(1, 7):
                slot = "7-%d" % n
                if ler:
                    threading.Thread(target=partida_foto(slot).load, daemon=True).start()
                    time.sleep(0.1)
                erro = rw_partida_erro(renpy.unlink_save, slot) or rw_partida_erro(renpy.copy_save, "8-1", slot)
                if erro:
                    return erro
            time.sleep(0.02)
        return ""

default rw_tela_escolha = ""

label rw_teste_escolha:
    scene bg startup_coworking_manha
    menu:
        "Primeira opção":
            $ rw_tela_escolha = "primeira"
        "Segunda opção":
            $ rw_tela_escolha = "segunda"
    "Depois da escolha."
    return

label rw_teste_partida_pausa:
    scene bg startup_coworking_manha
    show st_mentora neutral at center_zoom
    $ rw_pausa_comeca()
    "Ninguém fala."
    $ rw_pausa_termina()
    "A conversa volta."
    return

label rw_teste_partida:
    scene bg startup_coworking_manha
    "Ponto da partida."
    "Fala depois do ponto."
    return

testsuite evo_partidas:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 25
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ persistent.texto_maior = False
        $ persistent.rw_retomada_ativa = False
        $ config.autosave_prefix_callback = lambda: "rw-telas-"
        $ persistent._file_page = "8"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"
        $ agenda_entrar_semana(3)
        $ set_time(9, 0)
        $ registrar("st_reg_inspecao")
        $ escritas[ST_ESCRITA_ID] = {"status": "pendente", "req": "rascunho"}
        # O salto fecha a fala em que o estado mudou: o save já nasce com ele e o voltar continua normal.
        run Jump("rw_teste_partida")
        pause until "Ponto da partida."
        run FileSave("8-1", slot=True, confirm=False)
        $ chosen_job = "corporativo"
        $ agenda_entrar_semana(4)
        $ set_time(14, 30)
        $ agenda_reservar(4, "quinta", "aula")
        run Jump("rw_teste_partida")
        pause 0.3
        run FileSave("8-2", slot=True, confirm=False)
        $ renpy.save("rw-telas-1", extra_info="Semana 3 concluída")
        # Um save de antes desta mudança: sem os dois blocos no JSON.
        python:
            rw_telas_callbacks = list(config.save_json_callbacks)
            config.save_json_callbacks[:] = []
        run FileSave("8-3", slot=True, confirm=False)
        $ config.save_json_callbacks[:] = rw_telas_callbacks
        $ chosen_job = ""
        $ im_semana_atual = 0

    after testcase:
        $ rw_ti_margem(None)
        $ config.autosave_prefix_callback = None
        $ persistent.rw_retomada_ativa = False
        $ persistent._file_page = "1"
        python:
            rw_partida_lenta(False)
            for rw_slot in ["8-1", "8-2", "8-3", "8-4", "1-4", "9-1", "10-1", "10-2", "23-2", "quick-1", "rw-telas-1", "rw-telas-saida"] + ["7-%d" % n for n in range(1, 7)]:
                renpy.unlink_save(rw_slot)

    testcase folha_so_usa_o_espaco:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_r1, rw_r2, rw_r3 = partida_resumo("8-1"), partida_resumo("8-2"), partida_resumo("8-3")
        assert eval rw_r1["titulo"] == "Semana 3, 9h" and rw_r1["empresa"] == "GranaGo" and "rascunho" in rw_r1["contexto"]["pendencia"]
        assert eval rw_r2["titulo"] == "Semana 4, 14h30" and rw_r2["empresa"] == "Compasso" and "agenda" in rw_r2["contexto"]["pendencia"]
        assert eval rw_r3["contexto"] is None and rw_r3["titulo"].startswith("Partida de ")
        assert eval partida_resumo("8-5") is None
        run ShowMenu("load")
        pause until screen "load"
        pause 0.5
        if eval renpy.variant("touch"):
            # O botão ≡ da página ocupa 149 unidades em 568 × 320.
            $ rw_ti_margem(149)
            pause 0.3
            assert eval any(f.x > 149 and f.widget is renpy.get_widget("load", "slot_1") for f in renpy.display.focus.focus_list)
        assert eval ("Esc" in renpy.get_widget("load", "menu_voltar")._tts_all(False)) == (not renpy.variant("touch"))
        # Em Carregar, abre a mais recente da página.
        assert eval rw_partida_titulo("load").startswith("Partida de ")
        click id "slot_1"
        pause 0.3
        $ rw_telas_captura("carregar" + ("_maior" if maior else ""))
        assert eval renpy.get_widget("load", "partida_titulo").text == ["Semana 3, 9h"]
        click id "slot_3"
        pause 0.4
        $ rw_telas_captura("carregar_antigo" + ("_maior" if maior else ""))
        click id "slot_2"
        pause 0.2
        assert eval renpy.get_widget("load", "partida_titulo").text == ["Semana 4, 14h30"]
        run Function(renpy.set_focus, "load", "slot_1")
        pause 0.3
        $ rw_telas_captura("carregar_foco" + ("_maior" if maior else ""))
        click id "pagina_automaticos"
        pause 0.4
        assert eval persistent._file_page == "auto" and partida_listar_automaticas() == ["rw-telas-1"]
        $ rw_telas_captura("carregar_auto" + ("_maior" if maior else ""))
        click id "pagina_minhas"
        pause 0.2
        assert eval persistent._file_page == "1"
        keysym "K_ESCAPE"
        pause until not screen "load"

    testcase apagar_pergunta_e_salvar_vazio_nao:
        run ShowMenu("load")
        pause until screen "load"
        click id "slot_2"
        click id "partida_apagar"
        pause until screen "confirm"
        click "Não"
        pause until not screen "confirm"
        assert eval renpy.can_load("8-2")
        click id "partida_apagar"
        pause until screen "confirm"
        click "Sim"
        pause until not screen "confirm"
        assert eval not renpy.can_load("8-2") and renpy.can_load("8-1")
        keysym "K_ESCAPE"
        pause until not screen "load"
        run ShowMenu("save")
        pause until screen "save"
        click id "slot_4"
        pause until eval renpy.can_load("8-4")
        assert not screen "confirm"
        pause 0.3
        $ rw_telas_captura("salvar")
        click id "slot_1"
        click id "partida_salvar"
        pause until screen "confirm"
        click "Não"
        pause until not screen "confirm"
        assert eval renpy.slot_json("8-1")["rw_retomada"]["semana"] == 3
        keysym "K_ESCAPE"
        pause until not screen "save"

    testcase retomada_uma_vez_e_desligada:
        $ persistent.rw_retomada_ativa = True
        run FileLoad("8-1", slot=True, confirm=False)
        pause until eval retomada_volta.dados is not None
        pause until screen "say"
        pause 0.4
        $ rw_telas_captura("parei")
        assert eval retomada_volta.dados["titulo"] == "Semana 3, 9h" and not retomada_volta.dados["fala"]
        assert eval retomada_feito(retomada_volta.dados["contexto"]) == "Você anotou no notebook: Inspeção de requisitos."
        assert eval retomada_feito({"feito": "Semana 2 concluída", "semana": 3}) == "Você terminou a semana 2."
        click id "retomada_continuar"
        pause until eval retomada_volta.dados is None
        assert "Ponto da partida."
        advance until "Fala depois do ponto."
        run Rollback()
        pause until "Ponto da partida."
        assert eval retomada_volta.dados is None
        run FileLoad("8-3", slot=True, confirm=False)
        pause until eval retomada_volta.dados is not None
        pause 0.4
        $ rw_telas_captura("parei_antigo")
        assert eval retomada_volta.dados["contexto"] is None
        click id "retomada_desligar"
        pause until eval retomada_volta.dados is None
        assert eval not persistent.rw_retomada_ativa
        run FileLoad("8-1", slot=True, confirm=False)
        pause until eval chosen_job == "startup"
        pause until "Ponto da partida."
        assert eval retomada_volta.dados is None

    testcase menu_principal_nao_leva_a_tela_para_outra_partida:
        $ persistent.rw_retomada_ativa = True
        run FileLoad("8-1", slot=True, confirm=False)
        pause until eval retomada_volta.dados is not None
        run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        assert eval retomada_volta.dados is None

    testcase fala_so_depois_de_tres_dias:
        parameter caso = [("8-1", "st_mentora"), ("8-2", "co_mentora")]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run FileLoad(caso[0], slot=True, confirm=False)
        pause until "Ponto da partida."
        $ rw_salvo = renpy.slot_json(caso[0])["_ctime"]
        assert eval not retomada_montar(caso[0], rw_salvo + 71 * 3600 + 59 * 60)["fala"]
        assert eval retomada_montar(caso[0], rw_salvo + 72 * 3600)["quem"] == caso[1]
        assert eval not retomada_montar("8-3", rw_salvo + 200 * 3600)["fala"]
        $ retomada_volta.dados = retomada_montar(caso[0], rw_salvo + 72 * 3600)
        $ renpy.restart_interaction()
        pause 0.5
        assert eval renpy.get_widget("retomada_resumo", "retomada_fala") is not None
        $ rw_telas_captura("parei_72h_" + caso[1] + ("_maior" if maior else ""))
        keysym "K_ESCAPE"
        pause until eval retomada_volta.dados is None
        assert not screen "save"

    testcase ocupado_sempre_pergunta:
        parameter foto = [False, True]
        $ rw_partida_gravar("8-4", foto=foto)
        $ rw_antes = rw_partida_bytes("8-4")
        run ShowMenu("save")
        pause until screen "save"
        click id "slot_4"
        pause 0.2
        click id "partida_salvar"
        pause until screen "confirm"
        assert eval "Partida de " in rw_partida_pergunta()
        click "Não"
        pause until not screen "confirm"
        assert eval rw_partida_bytes("8-4") == rw_antes
        click id "partida_salvar"
        pause until screen "confirm"
        click "Sim"
        pause until not screen "confirm"
        pause 0.2
        assert eval rw_partida_bytes("8-4") != rw_antes and partida_resumo("8-4")["contexto"]
        keysym "K_ESCAPE"
        pause until not screen "save"

    testcase apagar_age_no_cartao_em_foco:
        run ShowMenu("save")
        pause until screen "save"
        click id "slot_4"
        pause until eval renpy.can_load("8-4")
        pause 0.3
        keysym "K_DELETE"
        pause until screen "confirm"
        click "Sim"
        pause until not screen "confirm"
        assert eval renpy.can_load("8-1") and not renpy.can_load("8-4")
        # As setas abrem o cartão em foco.
        click id "slot_1"
        pause 0.2
        keysym "K_DOWN"
        pause 0.3
        assert eval rw_partida_titulo("save") == "Semana 4, 14h30"
        keysym "K_DELETE"
        pause until screen "confirm"
        assert eval "Semana 4, 14h30, Compasso, " in rw_partida_pergunta()
        pause 0.3
        $ rw_telas_captura("apagar_pergunta")
        click "Não"
        pause until not screen "confirm"
        assert eval renpy.can_load("8-2")
        # O ponteiro que só passa por outro cartão não troca o que está aberto.
        click id "slot_1"
        move id "slot_3"
        pause 0.3
        assert eval rw_partida_titulo("save") == "Semana 3, 9h"
        click id "partida_apagar"
        pause until screen "confirm"
        assert eval "Semana 3, 9h, GranaGo, " in rw_partida_pergunta()
        click "Não"
        pause until not screen "confirm"
        # Delete vale para o cartão sob o ponteiro, e ele abre.
        move id "slot_3"
        pause 0.3
        keysym "K_DELETE"
        pause until screen "confirm"
        assert eval "Partida de " in rw_partida_pergunta()
        click "Não"
        pause until not screen "confirm"
        assert eval all(renpy.can_load(s) for s in ("8-1", "8-2", "8-3"))
        keysym "K_ESCAPE"
        pause until not screen "save"

    testcase resumo_segura_a_cena:
        run Jump("rw_teste_escolha")
        pause until screen "choice"
        pause 0.4
        $ rw_partida_fora.escolha = rw_partida_escolha()
        run FileSave("8-4", slot=True, confirm=False)
        $ persistent.rw_retomada_ativa = True
        run ShowMenu("load")
        pause until screen "load"
        click id "slot_4"
        click id "partida_continuar"
        pause until screen "confirm"
        click "Sim"
        pause until eval retomada_volta.dados is not None
        pause until screen "choice"
        pause 0.4
        click pos rw_partida_fora.escolha
        pause 0.4
        assert eval rw_tela_escolha == "" and retomada_volta.dados is not None
        assert eval rw_partida_focos() == {"retomada_resumo"}
        # Fechar a janela pergunta por cima do resumo, e o resumo volta depois do "Não".
        run Function(renpy.display.interface.quit_event)
        pause until screen "confirm"
        click "Não"
        pause until eval renpy.get_widget("retomada_resumo", "retomada_continuar") is not None
        click id "retomada_continuar"
        pause until eval retomada_volta.dados is None
        pause 0.2
        assert not screen "retomada_resumo"
        click pos rw_partida_fora.escolha
        pause until eval rw_tela_escolha == "segunda"

    testcase uma_pagina_para_tela_e_acoes:
        $ persistent._file_page = "auto"
        run ShowMenu("save")
        pause until screen "save"
        click id "slot_4"
        pause until eval renpy.can_load("1-4")
        keysym "K_ESCAPE"
        pause until not screen "save"
        $ persistent._file_page = "9"
        run ShowMenu("load")
        pause until screen "load"
        move pos (100, 1000)
        scroll amount 1
        pause 0.2
        assert eval persistent._file_page == "9"
        scroll amount -1
        pause 0.2
        assert eval persistent._file_page == "8"
        $ persistent._file_page = "1"
        $ renpy.restart_interaction()
        pause 0.2
        scroll amount -1
        pause 0.2
        assert eval persistent._file_page == "auto"
        scroll amount -1
        pause 0.2
        assert eval persistent._file_page == "auto"
        keysym "K_ESCAPE"
        pause until not screen "load"

    testcase apagar_enquanto_a_foto_e_lida:
        python:
            for rw_n in range(1, 7):
                renpy.copy_save("8-1", "7-%d" % rw_n)
            rw_partida_lenta(True)
        run ShowMenu("load")
        pause until screen "load"
        # Um instante para o motor pedir as fotos que ele prevê.
        pause 0.6
        # Primeiro o que o motor lê sozinho; depois a leitura das fotos desta tela, de propósito.
        $ rw_erro = rw_partida_apagar_lendo(4)
        assert eval rw_erro == ""
        $ rw_erro = rw_partida_apagar_lendo(2, ler=True)
        assert eval rw_erro == ""
        $ rw_partida_lenta(False)
        keysym "K_ESCAPE"
        pause until not screen "load"

    testcase dados_incompletos_viram_partida_antiga:
        python:
            rw_erros = []
            for rw_bloco in ({"rw_onde": {"hora": 9}}, {"rw_retomada": "texto"}, {"rw_retomada": {"rota": "outra"}},
                             {"rw_retomada": rw_partida_contexto("startup", 3), "rw_onde": {"hora": 9}},
                             {"rw_retomada": dict(rw_partida_contexto("startup", 3), pendencia=[1], proxima_semana=[4]), "_ctime": "ontem", "_save_name": 7},
                             {"rw_retomada": {"rota": "startup"}}):
                rw_partida_gravar("8-4", foto=False, **rw_bloco)
                rw_erros.append(rw_partida_erro(retomada_montar, "8-4"))
        assert eval rw_erros == [""] * 6
        $ persistent.rw_retomada_ativa = True
        run ShowMenu("load")
        pause until screen "load"
        click id "slot_4"
        pause 0.2
        assert eval rw_partida_titulo("load").startswith("Partida de ")
        click id "partida_continuar"
        pause until screen "confirm"
        click "Sim"
        pause until eval retomada_volta.dados is not None
        assert eval retomada_volta.dados["contexto"] is None
        click id "retomada_continuar"
        pause until eval retomada_volta.dados is None

    # O jogo antigo deixava passar da página 9.
    testcase pagina_alem_da_nove:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ renpy.copy_save("8-1", "9-1")
        $ renpy.copy_save("8-2", "10-1")
        $ renpy.copy_save("8-1", "23-2")
        $ rw_partida_fora.nove, rw_partida_fora.vinte = rw_partida_bytes("9-1"), rw_partida_bytes("23-2")
        $ persistent._file_page = "10"
        run ShowMenu("save")
        pause until screen "save"
        pause 0.3
        assert eval persistent._file_page == "10" and rw_partida_titulo("save") == "Semana 4, 14h30"
        $ rw_telas_captura("pagina_10" + ("_maior" if maior else ""))
        click id "slot_2"
        pause until eval renpy.can_load("10-2")
        click id "slot_1"
        click id "partida_salvar"
        pause until screen "confirm"
        assert eval "Semana 4, 14h30, Compasso, " in rw_partida_pergunta()
        click "Não"
        pause until not screen "confirm"
        click id "slot_2"
        click id "partida_apagar"
        pause until screen "confirm"
        click "Sim"
        pause until not screen "confirm"
        assert eval not renpy.can_load("10-2") and renpy.can_load("10-1")
        keysym "K_ESCAPE"
        pause until not screen "save"
        # Da página 1 às ocupadas mais adiante, só com cliques, e a volta pela roda.
        $ persistent._file_page = "1"
        run ShowMenu("load")
        pause until screen "load"
        click id "paginas_seguintes"
        pause 0.2
        click id "paginas_seguintes"
        pause 0.2
        click id "paginas_seguintes"
        pause 0.2
        assert eval persistent._file_page == "22" and not rw_partida_marcado("load", "paginas_anteriores") and rw_partida_marcado("load", "pagina_22")
        click id "pagina_23"
        pause 0.3
        assert eval persistent._file_page == "23" and rw_partida_titulo("load") == "Semana 3, 9h"
        $ rw_telas_captura("pagina_23" + ("_maior" if maior else ""))
        move pos (100, 1000)
        scroll amount 1
        pause 0.2
        assert eval persistent._file_page == "23"
        click id "paginas_anteriores"
        pause 0.2
        assert eval persistent._file_page == "21"
        click id "paginas_anteriores"
        pause 0.2
        click id "pagina_10"
        pause 0.3
        $ rw_telas_captura("pagina_10_carregar" + ("_maior" if maior else ""))
        click id "slot_1"
        click id "partida_continuar"
        pause until screen "confirm"
        click "Sim"
        pause until not screen "load"
        pause until "Ponto da partida."
        assert eval chosen_job == "corporativo"
        assert eval rw_partida_bytes("9-1") == rw_partida_fora.nove and rw_partida_bytes("23-2") == rw_partida_fora.vinte

    testcase apagar_a_ultima_nao_troca_de_pagina:
        $ renpy.copy_save("8-1", "9-1")
        $ renpy.copy_save("8-2", "10-1")
        $ persistent._file_page = "10"
        run ShowMenu("load")
        pause until screen "load"
        click id "partida_apagar"
        pause until screen "confirm"
        click "Sim"
        pause until not screen "confirm"
        pause 0.2
        assert eval not renpy.can_load("10-1") and renpy.can_load("9-1")
        assert eval partidas_pagina_atual(False) == "10"
        assert eval renpy.get_widget("load", "partida_titulo") is None
        keysym "K_ESCAPE"
        pause until not screen "load"

    testcase carregar_abre_na_mais_recente:
        python:
            rw_agora = time.time()
            rw_partida_escrever("8-3", b"")
            # A 8-1 e a 8-2 empatam, e o arquivo estragado é o mais novo.
            rw_partida_datar({"8-1": rw_agora - 60, "8-2": rw_agora - 60, "8-3": rw_agora})
        run ShowMenu("load")
        pause until screen "load"
        assert eval rw_partida_titulo("load") == "Semana 3, 9h"
        $ rw_partida_datar({"8-2": rw_agora - 30})
        $ renpy.restart_interaction()
        pause 0.2
        assert eval rw_partida_titulo("load") == "Semana 4, 14h30"
        # Só há arquivos ilegíveis na página.
        $ rw_partida_escrever("8-1", b"")
        $ rw_partida_escrever("8-2", b"")
        $ renpy.restart_interaction()
        pause 0.2
        assert eval rw_partida_titulo("load") == "Não pode ser aberta"
        assert eval renpy.get_widget("load", "slot_1").is_selected() and renpy.get_widget("load", "partida_continuar") is None
        keysym "K_ESCAPE"
        pause until not screen "load"

    testcase mudar_de_pagina_esquece_a_escolha:
        $ rw_partida_escrever("8-3", b"")
        run ShowMenu("load")
        pause until screen "load"
        click id "slot_3"
        pause 0.2
        assert eval rw_partida_titulo("load") == "Não pode ser aberta"
        click id "pagina_9"
        pause 0.2
        click id "pagina_8"
        pause 0.2
        assert eval rw_partida_titulo("load") == "Semana 4, 14h30"
        # Pela roda também.
        click id "slot_3"
        move pos (100, 1000)
        scroll amount 1
        pause 0.2
        scroll amount -1
        pause 0.2
        assert eval persistent._file_page == "8" and rw_partida_titulo("load") == "Semana 4, 14h30"
        keysym "K_ESCAPE"
        pause until not screen "load"
        # Em Salvar, a escolha continua.
        run ShowMenu("save")
        pause until screen "save"
        click id "slot_2"
        click id "pagina_9"
        pause 0.2
        click id "pagina_8"
        pause 0.2
        assert eval rw_partida_titulo("save") == "Semana 4, 14h30"
        keysym "K_ESCAPE"
        pause until not screen "save"

    testcase salvar_abre_na_primeira:
        run ShowMenu("save")
        pause until screen "save"
        assert eval rw_partida_titulo("save") == "Semana 3, 9h"
        keysym "K_ESCAPE"
        pause until not screen "save"

    testcase arquivo_ilegivel:
        parameter caso = ["zero", "truncado", "miolo", "log_vazio"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ renpy.copy_save("8-2", "8-4")
        $ rw_ruim = rw_partida_defeito(caso, "8-1")
        $ rw_partida_escrever("8-1", rw_ruim)
        $ rw_partida_escrever("quick-1", rw_ruim)
        $ rw_h_marca = "partida aberta"
        run ShowMenu("load")
        pause until screen "load"
        click id "slot_1"
        pause 0.3
        $ rw_telas_captura("ilegivel_" + caso + ("_maior" if maior else ""))
        assert eval rw_partida_titulo("load") == "Não pode ser aberta"
        assert eval renpy.get_widget("load", "partida_continuar") is None
        # Nem pela ação direta nem pelo atalho de carregar rápido.
        run FileLoad("8-1", slot=True)
        pause 0.2
        assert not screen "confirm"
        run FileLoad("8-1", slot=True, confirm=False)
        run QuickLoad(confirm=False)
        pause 0.2
        assert screen "load"
        assert eval rw_h_marca == "partida aberta" and rw_partida_bytes("8-1") == rw_ruim
        click id "partida_apagar"
        pause until screen "confirm"
        assert eval "Partida de " in rw_partida_pergunta()
        click "Não"
        pause until not screen "confirm"
        assert eval rw_partida_bytes("8-1") == rw_ruim
        keysym "K_ESCAPE"
        pause until not screen "load"
        run ShowMenu("save")
        pause until screen "save"
        click id "slot_1"
        pause 0.3
        $ rw_telas_captura("ilegivel_salvar_" + caso + ("_maior" if maior else ""))
        click id "partida_salvar"
        pause until screen "confirm"
        click "Não"
        pause until not screen "confirm"
        assert eval rw_partida_bytes("8-1") == rw_ruim
        click id "partida_salvar"
        pause until screen "confirm"
        click "Sim"
        pause until not screen "confirm"
        pause 0.2
        assert eval rw_partida_bytes("8-1") != rw_ruim and partida_resumo("8-1")["contexto"]
        $ rw_partida_escrever("8-1", rw_ruim)
        $ renpy.restart_interaction()
        pause 0.2
        click id "partida_apagar"
        pause until screen "confirm"
        click "Sim"
        pause until not screen "confirm"
        assert eval not renpy.can_load("8-1") and renpy.can_load("8-4")
        keysym "K_ESCAPE"
        pause until not screen "save"

    testcase json_que_nao_e_objeto:
        parameter raiz = ["[1]", '"texto"', "null", "3"]
        $ rw_vizinha = partida_resumo("8-2")
        $ rw_partida_escrever("8-4", rw_partida_defeito(raiz, "8-1"))
        $ persistent.rw_retomada_ativa = True
        run ShowMenu("load")
        pause until screen "load"
        click id "slot_2"
        pause 0.2
        assert eval rw_partida_titulo("load") == "Semana 4, 14h30" and partida_resumo("8-2") == rw_vizinha
        click id "slot_4"
        pause 0.2
        keysym "K_ESCAPE"
        pause until not screen "load"
        # Gravar por cima passa pela leitura do motor, que também espera um objeto.
        run ShowMenu("save")
        pause until screen "save"
        click id "slot_4"
        click id "partida_salvar"
        pause until screen "confirm"
        click "Sim"
        pause until not screen "confirm"
        pause 0.2
        assert eval partida_resumo("8-4")["contexto"] and not rw_partida_marcado("save", "partida_salvar")
        keysym "K_ESCAPE"
        pause until not screen "save"
        $ rw_partida_escrever("8-4", rw_partida_defeito(raiz, "8-1"))
        run ShowMenu("load")
        pause until screen "load"
        click id "slot_4"
        pause 0.2
        # Sem um texto ou uma lista ali, o motor não consegue carregar.
        if eval raiz in ("null", "3"):
            assert eval rw_partida_titulo("load") == "Não pode ser aberta"
            keysym "K_ESCAPE"
            pause until not screen "load"
        else:
            assert eval rw_partida_titulo("load").startswith("Partida de ")
            click id "partida_continuar"
            pause until screen "confirm"
            click "Sim"
            pause until eval retomada_volta.dados is not None
            assert eval retomada_volta.dados["contexto"] is None and chosen_job == "startup"
            click id "retomada_continuar"
            pause until eval retomada_volta.dados is None

    testcase sem_fala_na_primeira_semana_nem_no_epilogo:
        python:
            rw_falas = {}
            for rw_rota in ("saude", "startup", "corporativo"):
                for rw_semana, rw_concluida in ((1, None), (1, 1), (8, None), (8, 8)):
                    rw_partida_gravar("8-4", rw_retomada=rw_partida_contexto(rw_rota, rw_semana, rw_concluida))
                    rw_falas[rw_rota, rw_semana, rw_concluida] = bool(retomada_montar("8-4", time.time() + 100 * 3600)["fala"])
        assert eval all(fala == (chave[1:] in ((1, 1), (8, None))) for chave, fala in rw_falas.items())
        # O último gravado é o do estágio concluído.
        $ retomada_volta.dados = retomada_montar("8-4", time.time() + 100 * 3600)
        $ renpy.restart_interaction()
        pause 0.4
        assert eval renpy.get_widget("retomada_resumo", "retomada_continuar") is not None
        assert eval retomada_volta.dados["proximo"] == "" and retomada_volta.dados["contexto"]["proximo"]
        $ rw_telas_captura("parei_epilogo")
        click id "retomada_continuar"
        pause until eval retomada_volta.dados is None

    testcase resumo_por_cima_do_que_estava_aberto:
        parameter caso = ["nome", "celular", "bancada", "pausa"]
        $ persistent.texto_maior = caso == "nome"
        $ chosen_job = "corporativo" if caso == "bancada" else "startup"
        $ agenda_entrar_semana(3)
        if eval caso == "nome":
            $ player_name = "Maria Aparecida dos Santos Albuquerque de Vasconcelos"
        if eval caso == "bancada":
            $ co_farol_iniciar()
        run Jump({"nome": "rw_teste_partida", "celular": "rw_h_contatos", "bancada": "rw_teste_oficina_farol", "pausa": "rw_teste_partida_pausa"}[caso])
        if eval caso == "bancada":
            advance until screen "co_oficina_farol"
        pause until eval renpy.get_screen(RW_PARTIDA_TELAS[caso]) is not None
        pause 0.4
        run FileSave("8-4", slot=True, confirm=False)
        $ persistent.rw_retomada_ativa = True
        run FileLoad("8-4", slot=True, confirm=False)
        pause until eval retomada_volta.dados is not None
        pause 0.5
        $ rw_telas_captura("parei_sobre_" + caso)
        assert eval rw_partida_focos() == {"retomada_resumo"}
        assert eval rw_pausa == (caso == "pausa")
        click id "retomada_continuar"
        pause until eval retomada_volta.dados is None
        pause 0.2
        assert eval renpy.get_screen(RW_PARTIDA_TELAS[caso]) is not None and not renpy.get_screen("retomada_resumo")
        if eval caso == "pausa":
            advance until "A conversa volta."
            assert eval not rw_pausa

label rw_teste_avisos_artefato:
    scene bg startup_coworking_manha
    "Antes do quadro."
    show expression "images/artifacts/st_quadro_kanban.png" as st_kanban at artefato_tela
    "Este é o quadro."
    hide st_kanban
    "Depois do quadro."
    return

testsuite evo_avisos:
    testcase esperam_o_artefato_e_a_pausa:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Jump("rw_teste_avisos_artefato")
        pause until "Antes do quadro."
        advance until "Este é o quadro."
        $ hud_avisos_limpar()
        $ hud_avisar({"tipo": "texto", "titulo": "Teste", "nome": "Aviso do quadro"})
        pause 0.3
        assert eval renpy.get_widget("hud_avisos", "hud_avisos_coluna") is None and len(hud_fila.itens) == 1
        $ rw_telas_captura("avisos_quadro")
        advance until "Depois do quadro."
        pause 0.2
        assert eval renpy.get_widget("hud_avisos", "hud_avisos_coluna") is not None
        $ rw_pausa_comeca()
        $ renpy.restart_interaction()
        pause 0.2
        assert eval renpy.get_widget("hud_avisos", "hud_avisos_coluna") is None and len(hud_fila.itens) == 1
        $ rw_pausa_termina()
        $ hud_avisos_limpar()
