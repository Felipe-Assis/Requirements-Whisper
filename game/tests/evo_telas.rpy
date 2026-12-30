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
        assert eval [tuple(renpy.render(p, 300, 100, 0, 0).get_size()) for p in rw_placa("#ffffff").children] == [(300, 100)] * 3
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
