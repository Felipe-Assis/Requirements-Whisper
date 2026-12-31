# O que se joga na Startup (frente 3A): chegada, leitura, escrita, cópia de teste e plantão.
# As capturas ficam em evo_startup_capturas, desligada, com destino em RW_INSPECAO_DIR.
init python in rw_startup:
    from store import store
    cobertos = []

    def limpar(maior=False, movimento=True, so_texto=False):
        store.renpy.config.notify = store.hud_notificar
        store.persistent.texto_maior = maior
        store.persistent.vida_movimento = movimento
        store.persistent.rw_so_texto = so_texto

    def texto(tela, wid):
        w = store.renpy.get_widget(tela, wid)
        return "".join(str(t) for t in w.text) if w else None

    def do_botao(foco, w):
        """Num textbutton, o id é do texto, e o foco é do botão em volta."""
        return w is not None and (foco is w or getattr(foco, "child", None) is w)

    def em_foco(tela, wid):
        return do_botao(store.renpy.display.focus.get_focused(), store.renpy.get_widget(tela, wid))

    def da_para_tocar(tela, wid):
        w = store.renpy.get_widget(tela, wid)
        return any(do_botao(f.widget, w) for f in store.renpy.display.focus.focus_list)

    def toca(acao, valor=None):
        """Um gesto na cópia da cozinha, como os botões fazem."""
        uso = store.deepcopy(store.st_ensaio_casa["uso"] or store.st_casa_vista()["uso"])
        store.st_casa_operar(uso, store.st_casa_fase(), acao, valor)

    def lanca(conta, centavos):
        toca("conta", conta)
        store.st_ensaio_casa = dict(store.st_ensaio_casa, centavos=centavos)
        toca("lancar")

    def indice(texto):
        """Posição da opção no menu aberto; a última quando ela não está ali."""
        opcoes = [i.caption for i in store.renpy.get_screen("choice").scope["items"]]
        return opcoes.index(texto) if texto in opcoes else len(opcoes) - 1

    def dedo_em(wid, folga=0):
        """O dedo desenhado da Bia cai no botão (ou a menos de folga dele)."""
        x, y = store.ST_LETRA_DEDO[store.st_letra_resultado()[0]][bool(store.persistent.texto_maior)]
        alvo = store.renpy.get_widget("st_letra_bia", wid)
        f = next(f for f in store.renpy.display.focus.focus_list if do_botao(f.widget, alvo))
        return f.x - folga <= x <= f.x + f.w + folga and f.y - folga <= y <= f.y + f.h + folga

    # O papel em discussão, e o celular quando ele aparece, inteiros acima do selo e da primeira opção.
    def papel_livre():
        papel = store.renpy.get_widget("leitura_papel", "leitura_folha")
        opcoes = [store.renpy.get_widget("choice", "choice_opcao_%d" % i) for i in range(3)]
        topo = min(f.y for f in store.renpy.display.focus.focus_list if f.widget in opcoes)
        fim = 24 + papel.window_size[1]
        if store.renpy.get_screen("st_bia_cancelou"):
            aparelho = store.renpy.get_widget("st_bia_cancelou", "st_bia_aparelho")
            fim = max(fim, (205 if store.persistent.texto_maior else 180) + aparelho.window_size[1])
        return fim + (44 if store.persistent.texto_maior else 34) <= topo

    # A certa sozinha numa linha, ou sozinha em duas, se entrega pelo tamanho. Com a orientação ela já está marcada.
    def certa_destoa():
        itens = store.renpy.get_screen("choice").scope["items"]
        alturas = {}
        for f in store.renpy.display.focus.focus_list:
            for i in range(3):
                if f.widget is store.renpy.get_widget("choice", "choice_opcao_%d" % i):
                    alturas[i] = f.h
        certa = next(i for i, item in enumerate(itens) if item.kwargs.get("ajuda"))
        return alturas[certa] not in [h for i, h in alturas.items() if i != certa]

    def mede(nome):
        if not papel_livre():
            cobertos.append(nome)
        if "ajuda" not in nome and certa_destoa():
            cobertos.append(nome + ": a certa tem outra altura")

    # Todo aviso que o jogo dá, inclusive o que já saiu da tela. Lista comum: voltar não a desfaz.
    import builtins
    avisos = builtins.list()

    def anota_avisos():
        avisos.clear()
        store.renpy.config.notify = anota

    def anota(mensagem):
        avisos.append(mensagem)
        store.hud_notificar(mensagem)

    def cap(nome):
        import os
        return os.path.join(os.environ.get("RW_INSPECAO_DIR", ""), nome + ".png").replace("\\", "/")

default rw_startup_acertos = 0

# Pontos de entrada só para o teste: a cena inteira, com o estado que a história teria ali.
label rw_startup_bia:
    $ set_time(9, 40)
    scene bg casarao_reuniao_quadro
    $ escritas[ST_ESCRITA_ID] = {"req": escapar_texto("Corrigir de R$ 45.00 para R$ 4.50."), "crit": escapar_texto("O [novo] valor {aparece} na lista!"), "checks": [True] * 4, "status": "confirmado"}
    $ st_sincronizar_escrita()
    call st_bia_volta
    "fim do caso da Bia"
    return

label rw_startup_bia_sem_texto:
    $ set_time(9, 40)
    scene bg casarao_reuniao_quadro
    call st_bia_volta
    "fim do caso da Bia"
    return

label rw_startup_claire:
    $ set_time(12, 0)
    scene bg casarao_reuniao_mesa
    show st_qualidade sentada at st_lugar("frente")
    show st_mentora neutral at st_lugar("janela") behind st_qualidade
    call st_15_audio_claire
    "fim do áudio"
    return

label rw_startup_cozinha:
    $ set_time(21, 30)
    call st_rafa_cozinha
    "fim da cozinha"
    return

label rw_startup_quarta:
    call st_rafa_quarta
    "fim da quarta"
    return

label rw_startup_plantao:
    $ set_time(12, 40)
    scene bg startup_coworking_mesa_tarde
    call st_plantao_quarta
    call st_plantao_noite
    "fim do plantão"
    return

default rw_startup_decisao = None

label rw_startup_decidido:
    $ st_plantao_iniciar()
    $ st_plantao_decidir(rw_startup_decisao)
    "Decisão tomada."
    return

label rw_startup_noite:
    call st_plantao_noite
    "fim da noite"
    return

label rw_startup_quinta:
    call st_plantao_quinta
    "fim da quinta"
    return

testsuite evo_startup:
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

    # O áudio da Claire é conversa: três respostas, sem decisão, amizade nem contato.
    testcase claire_no_viva_voz:
        parameter (resposta, volta) = [("Estranhei, mas não falei nada.", "me para na hora"), ("Entendi, mas também nunca parei para pensar.", "lá fora todo mundo fala"), ("Eu perguntaria que palavra ela usaria.", "sem dar sugestão")]
        $ rw_claire = (dict(aprendizagem), dict(rw_conversas), set(contacts), [get_friendship_point(c) for c in ("st_mentora", "st_mobile", "st_qualidade", "st_estudante")])
        run Jump("rw_startup_claire")
        advance until "do quarto de cima"
        advance until "jogar longe!"
        screenshot rw_insp.cap("claire_audio_" + resposta.split()[0].rstrip(",").lower())
        advance until screen "choice"
        pause 0.5
        screenshot rw_insp.cap("claire_escolha_" + resposta.split()[0].rstrip(",").lower())
        click expression resposta
        advance until expression volta
        advance until "Hoje tem bolo aqui em casa"
        advance until "fim do áudio"
        assert eval rw_claire == (dict(aprendizagem), dict(rw_conversas), set(contacts), [get_friendship_point(c) for c in ("st_mentora", "st_mobile", "st_qualidade", "st_estudante")])
        assert eval (game_hour, game_minute) == (12, 5)

    # J09: mexer antes das apresentações.
    testcase j09_o_gasto_sai_antes_da_resposta:
        run Jump("st_01_chegada")
        advance until screen "choice"
        click "Deixa eu ver. O que eu faço?"
        pause until screen "st_rascunho"
        assert eval "O almoço entrou duas vezes" in rw_startup.texto("st_rascunho", "st_fala_ao_lado")
        click id "app_excluir_AL-18"
        assert eval sum(l["valor"] for l in st_rascunho_uso["linhas"]) == 8000 and st_rascunho_uso["pendente"] == "AL-18"
        assert eval "espia o total" in rw_startup.texto("st_rascunho", "st_fala_ao_lado")
        # Salvar com a pergunta aberta e voltar devolvem o mesmo ponto.
        run FileSave("rw_j09", confirm=False)
        click id "app_cancelar"
        assert eval st_rascunho_uso["pendente"] is None and len(st_rascunho_uso["linhas"]) == 3
        run FileLoad("rw_j09", confirm=False)
        pause until screen "st_rascunho"
        assert eval st_rascunho_uso["pendente"] == "AL-18" and rw_app_uso == {}
        keysym "K_ESCAPE"
        assert eval st_rascunho_uso["pendente"] is None and renpy.get_screen("st_rascunho")
        $ renpy.unlink_save("rw_j09")
        click id "st_rascunho_devolver"
        advance until "Foi direto na lixeira"
        advance until screen "choice"
        click "O gasto saiu antes de eu responder."
        assert eval st_rascunho_notou == "saiu"
        advance until "some antes de você responder"
        advance until "o rascunho da Tainá, o que você mexeu"
        advance until screen "choice"
        assert eval game_hour == 10 and game_minute == 50

    testcase j09_tentar_de_novo_e_os_dois_almocos:
        run Jump("st_01_chegada")
        advance until screen "choice"
        click "Deixa eu ver. O que eu faço?"
        pause until screen "st_rascunho"
        click id "app_gasto_AL-17"
        click id "app_excluir_AL-17"
        click id "app_confirmar"
        click id "st_rascunho_devolver"
        advance until "Você tocou no gasto antes da lixeira"
        advance until screen "choice"
        click "Não notei nada. Posso tentar de novo?"
        pause until screen "st_rascunho"
        assert eval st_rascunho_uso is None
        assert eval "guarda o total na cabeça" in rw_startup.texto("st_rascunho", "st_fala_ao_lado")
        click id "app_excluir_AL-17"
        click id "app_confirmar"
        click id "st_rascunho_devolver"
        advance until screen "choice"
        click "São dois almoços iguais. Qual eu apaguei?"
        advance until "dois almoços iguaizinhos"

    # Só aparece o que a pessoa pode ter visto.
    testcase j09_outro_gasto_nao_vira_almoco:
        run Jump("st_01_chegada")
        advance until screen "choice"
        click "Deixa eu ver. O que eu faço?"
        pause until screen "st_rascunho"
        click id "app_excluir_LI-04"
        click id "app_confirmar"
        click id "st_rascunho_devolver"
        advance until "foi logo em outro gasto"
        advance until screen "choice"
        assert eval len(renpy.get_screen("choice").scope["items"]) == 2

    testcase j09_recusar_e_devolver_sem_mexer:
        parameter mexer = [False, True]
        run Jump("st_01_chegada")
        advance until screen "choice"
        if eval mexer:
            click "Deixa eu ver. O que eu faço?"
            pause until screen "st_rascunho"
            click id "st_rascunho_devolver"
            advance until "depois você mexe com calma"
        else:
            click "Prefiro conhecer as pessoas primeiro."
            advance until "O rascunho não foge"
        advance until "Esses três são de teste"
        assert eval st_rascunho_notou is None and not st_rascunho_uso
        advance until "Essa tela da direita é um rascunho da Tainá"

    testcase j09_teclado_texto_maior_sem_movimento:
        $ rw_startup.limpar(maior=True, movimento=False)
        run Jump("st_01_chegada")
        advance until screen "choice"
        click "Deixa eu ver. O que eu faço?"
        pause until screen "st_rascunho"
        python:
            for wid in ("app_excluir_AL-17", "app_excluir_AL-18", "app_gasto_AL-17", "st_rascunho_devolver", "st_rascunho_voltar"):
                assert renpy.get_widget("st_rascunho", wid) is not None, wid
        run Function(renpy.set_focus, "st_rascunho", "app_excluir_AL-18")
        pause 0.2
        keysym "K_RETURN"
        pause 0.2
        assert eval st_rascunho_uso and st_rascunho_uso["pendente"] == "AL-18"
        # A pergunta nasce com o foco em Cancelar.
        keysym "K_RETURN"
        pause 0.2
        assert eval st_rascunho_uso["pendente"] is None

    # J05: a regra na tela, a resposta ao engano, o caso e a primeira tentativa guardada.
    testcase j05_rf05_erra_o_caso_e_acerta:
        run Jump("st_11_inspecao")
        advance until screen "av_documento_tela"
        keysym "K_ESCAPE"
        advance until screen "choice"
        click "Ambíguo:"
        advance until screen "choice"
        assert eval "removido da lista" in rw_startup.texto("leitura_papel", "leitura_texto")
        assert eval rw_startup.texto("leitura_papel", "leitura_novo") is None
        click "Falta dizer como editar esse gasto."
        advance until "Editar é mudar o valor"
        advance until screen "st_bia_cancelou"
        pause until screen "choice"
        assert screen "leitura_papel"
        run FileSave("rw_j05", confirm=False)
        click "O RF05 manda manter"
        advance until "procura essa frase no RF05"
        advance until screen "choice"
        click "O RF05 deixa isso em aberto."
        pause until "Agora dá pra testar"
        assert not screen "st_bia_cancelou"
        assert eval "Se cancelar, nada muda" in rw_startup.texto("leitura_papel", "leitura_novo")
        # Só a primeira tentativa conta, e carregar no caso não a apaga.
        assert eval aprendizagem["st_d11_ausente"] is False and not st_d11_ausente
        run FileLoad("rw_j05", confirm=False)
        pause until screen "choice"
        assert screen "st_bia_cancelou"
        assert eval aprendizagem["st_d11_ausente"] is False and rw_startup.texto("leitura_papel", "leitura_novo") is None
        $ renpy.unlink_save("rw_j05")
        click "O RF05 deixa isso em aberto."
        advance until "o principal da conversa com a Bia"
        advance until not screen "leitura_papel"

    testcase j05_quem_acerta_nao_ve_o_caso:
        run Jump("st_18_lancamento")
        advance until screen "choice"
        assert screen "leitura_papel"
        click "O almoço de quarta passar"
        pause until "a gente desliga a novidade" timeout 5
        assert eval st_d18_rollout and aprendizagem["st_d18_rollout"]
        advance until "Só um detalhe de loja"
        assert not screen "leitura_papel"

    testcase j05_voltar_desfaz_a_resposta:
        run Jump("st_17_testes_seguranca")
        advance until screen "choice"
        click "Três mil por hora"
        pause until "Três mil a gente já recebe"
        assert eval aprendizagem["st_d17_carga"] is False
        run Rollback()
        pause until screen "choice"
        assert eval "st_d17_carga" not in aprendizagem and "st_d17_carga" not in st_decisoes
        click "Trinta mil no almoço"
        pause until "A gente simula a quantidade"
        assert eval aprendizagem_adequacao["st_d17_carga"]
        assert eval st_d17_carga
        advance until screen "choice"
        click "Num arquivo de texto do aplicativo."
        advance until screen "choice"
        click "O banco pede a senha"
        advance until screen "choice"
        click "O banco recusa a consulta"
        pause until "Essa área é o cofre do celular"
        assert eval not st_d17_token and not aprendizagem_adequacao["st_d17_token"]

    # Quem insiste no engano não ouve a mesma fala para sempre, e acertar o caso não registra nada de novo.
    testcase j05_engano_repetido_ajuda_voltar_pular_e_teclado:
        run Jump("st_18_lancamento")
        advance until screen "choice"
        click "A terça inteira passar"
        advance until screen "choice"
        $ rw_startup_acertos = st_acertos
        $ rw_startup.anota_avisos()
        click "Mantenho os 10%"
        pause until "com a bandeja na mão"
        advance until screen "choice"
        click "Mantenho os 10%"
        pause until "sem depender da loja"
        advance until screen "choice"
        click "Mantenho os 10%"
        pause until "continua ali do lado"
        advance until screen "choice"
        assert eval leitura_enganos == ["esperar"] * 3
        run Rollback()
        pause until "continua ali do lado"
        run Rollback()
        pause until screen "choice"
        assert eval leitura_enganos == ["esperar"] * 2
        # Pular para na pergunta: ninguém passa pelo caso sem responder.
        run Skip()
        pause 1.0
        assert screen "choice"
        $ renpy.config.skipping = None
        assert eval not renpy.get_widget("choice", "choice_orientacao_texto")
        run Function(renpy.set_focus, "choice", "choice_resolver")
        pause 0.2
        keysym "K_RETURN"
        pause 0.3
        assert eval renpy.get_widget("choice", "choice_orientacao_texto") and "st_d18_rollout" in aprendizagem_apoios
        # A orientação aberta não responde por ninguém.
        assert screen "choice"
        run Function(renpy.set_focus, "choice", "choice_opcao_0")
        pause 0.2
        keysym "K_RETURN"
        pause until "A gente desliga a novidade"
        assert eval not st_d18_rollout and st_acertos == rw_startup_acertos
        assert eval aprendizagem["st_d18_rollout"] is False and aprendizagem_adequacao["st_d18_rollout"] is False
        assert eval leitura_enganos == [] and aprendizagem_submissao is None
        # Do começo ao fim do caso, nenhum aviso novo, nem um que já tenha saído da tela.
        assert eval [a for a in rw_startup.avisos if "Adequado" in a or "Precisa revisar" in a] == []

    # J06: o texto da semana 3 volta diante do caso da Bia. O antigo nunca muda.
    testcase j06_completar_ao_lado_do_texto_antigo:
        run Jump("rw_startup_bia")
        advance until screen "st_bia_celular"
        assert eval [m["autor"] for m in st_bia_mensagens()] == ["st_estudante"] * 3
        click id "st_bia_seguir"
        pause until screen "st_bia_comparar"
        # Valor com ponto não quebra a frase, e chave ou colchete aparecem como foram digitados.
        assert eval st_bia_frases() == ["Corrigir de R$ 45.00 para R$ 4.50.", "O [novo] valor {aparece} na lista!"]
        assert eval "O [novo] valor {aparece} na lista!" in renpy.get_widget("st_bia_comparar", "st_bia_frase_1")._tts_all(raw=False)
        assert eval renpy.get_widget("st_bia_comparar", "st_bia_conta") is None
        click id "st_bia_frase_nao_sei"
        assert eval renpy.get_widget("st_bia_comparar", "st_bia_conta") is not None
        assert eval "a conta que ela fez" in rw_startup.texto("st_bia_comparar", "st_bia_dica")
        run FileSave("rw_j06", confirm=False)
        click id "st_bia_frase_nenhuma"
        run FileLoad("rw_j06", confirm=False)
        pause until screen "st_bia_comparar"
        assert eval st_bia_revisao["frase"] == "nao_sei" and st_bia_revisao["detalhe"]
        $ renpy.unlink_save("rw_j06")
        click id "st_bia_completar"
        pause until screen "st_bia_completar"
        run SetVariable("st_bia_editor", "O total [soma] {tudo} de novo.")
        pause 0.2
        click id "st_bia_guardar"
        pause until screen "st_bia_celular"
        assert eval st_bia_mensagens()[-2]["texto"] == "O total [soma] {tudo} de novo." and st_bia_mensagens()[-2]["autor"] == "user"
        assert eval "completou" in st_bia_mensagens()[-1]["texto"]
        assert eval escritas[ST_ESCRITA_ID]["req"] == "Corrigir de R$ 45.00 para R$ 4.50."
        assert eval "O total [[soma] {{tudo} de novo." in st_bia_documentos()[0]["corpo"] and "R$ 45.00" in st_bia_documentos()[0]["corpo"]
        click id "st_bia_seguir"
        advance until "fim do caso da Bia"

    testcase j06_responder_sem_completar:
        parameter (marca, resposta) = [("0", "Vou fazer a conta"), ("nenhuma", "Quando você escrever"), ("nao_sei", "Tranquilo")]
        run Jump("rw_startup_bia")
        advance until screen "st_bia_celular"
        click id "st_bia_seguir"
        pause until screen "st_bia_comparar"
        click id ("st_bia_frase_" + marca)
        click id "st_bia_responder"
        pause until screen "st_bia_celular"
        assert eval resposta in st_bia_mensagens()[-1]["texto"] and st_bia_revisao["acrescimo"] == ""
        click id "st_bia_seguir"
        advance until "fim do caso da Bia"

    testcase j06_quem_nao_escreveu:
        run Jump("rw_startup_bia_sem_texto")
        advance until screen "choice"
        assert eval not st_bia_mensagens()
        click "Escrevo agora, com o caso dela do lado."
        pause until screen "st_bia_completar"
        run SetVariable("st_bia_editor", "Ao corrigir, o total muda junto.")
        pause 0.2
        click id "st_bia_guardar"
        pause until screen "st_bia_celular"
        assert eval "Recebi!" in st_bia_mensagens()[-1]["texto"] and ST_ESCRITA_ID not in escritas
        click id "st_bia_seguir"
        advance until "fim do caso da Bia"
        assert eval "Você não escreveu nesta semana." in st_bia_documentos()[0]["corpo"]
        assert eval st_bia_documentos()[0]["estado"] == "Caso guardado"

    # Só com o teclado: Enter no campo não faz nada, e Enter no botão em foco volta ou guarda.
    testcase j06_teclado_volta_e_guarda:
        parameter cheio = [False, True]
        run Jump("rw_startup_bia")
        advance until screen "st_bia_celular"
        click id "st_bia_seguir"
        pause until screen "st_bia_comparar"
        click id ("st_bia_frase_%s" % ST_BIA_NENHUMA)
        click id "st_bia_completar"
        pause until screen "st_bia_completar"
        if eval cheio:
            run SetVariable("st_bia_editor", "O total muda junto.")
            pause 0.2
        run Function(renpy.set_focus, "st_bia_completar", "input")
        pause 0.2
        keysym "K_RETURN"
        pause 0.2
        assert screen "st_bia_completar"
        # Tab e seta para baixo saem do campo.
        if eval cheio:
            keysym "K_TAB" until eval rw_startup.em_foco("st_bia_completar", "st_bia_ao_caso")
        else:
            keysym "K_DOWN" until eval rw_startup.em_foco("st_bia_completar", "st_bia_ao_caso")
        if eval cheio:
            keysym "K_TAB" until eval rw_startup.em_foco("st_bia_completar", "st_bia_guardar")
        keysym "K_RETURN"
        pause until screen ("st_bia_celular" if cheio else "st_bia_comparar")
        assert eval bool(st_bia_revisao["acrescimo"]) == cheio

    # C06: a cópia da bancada no celular, com o Rafa.
    testcase c06_versao_a_perde_o_mercado_e_vira_conserto:
        $ st_candidata_original = "A"
        run Jump("rw_startup_cozinha")
        advance until screen "choice"
        click "Boa. Vou abrir a cópia de teste."
        pause until screen "st_casa_celular"
        assert eval "copia_rafa" in rw_apps_eventos
        click id "app_lancar"
        click id "st_casa_tecla_lancar"
        assert eval "Escolha o que foi" in st_ensaio_casa["erro"]
        click id "st_casa_conta_ME-01"
        click id "st_casa_tecla_lancar"
        assert eval "maior que zero" in st_ensaio_casa["erro"]
        click id "st_casa_tecla_6"
        click id "st_casa_tecla_2"
        click id "st_casa_tecla_lancar"
        assert eval "no recibo está R$" in st_ensaio_casa["erro"] and st_ensaio_casa["centavos"] == 62
        keysym "K_0"
        keysym "K_0"
        click id "st_casa_tecla_lancar"
        assert eval st_casa_lancadas(st_ensaio_casa["uso"]) == ["ME-01"]
        run Function(st_casa_operar, deepcopy(st_ensaio_casa["uso"]), st_casa_fase(), "conta", "GA-01")
        $ st_ensaio_casa["centavos"] = 3800
        run Function(st_casa_operar, deepcopy(st_ensaio_casa["uso"]), st_casa_fase(), "lancar")
        assert eval sum(l["valor"] for l in st_ensaio_casa["uso"]["linhas"]) == 10500
        pause 0.2
        click id "app_excluir_ME-01"
        run FileSave("rw_c06", confirm=False)
        click id "app_cancelar"
        assert eval st_ensaio_casa["sumiu"] == "ME-01" and st_ensaio_casa["passos"][-1] == ("total", 10500, 4300)
        run FileLoad("rw_c06", confirm=False)
        pause until screen "st_casa_celular"
        assert eval st_ensaio_casa["sumiu"] is None and st_ensaio_casa["uso"]["pendente"] == "ME-01"
        $ renpy.unlink_save("rw_c06")
        click id "app_cancelar"
        click id "st_casa_problema"
        pause until screen "st_casa_marcar"
        click id "st_casa_esperava_ficar"
        click id "st_casa_relatar"
        advance until "fim da cozinha"
        assert eval st_rafa_resultado is None
        run Jump("rw_startup_quarta")
        advance until screen "choice"
        assert screen "leitura_papel"
        click "Bora. Primeiro repete igual, depois a gente mexe."
        advance until screen "teste_animado_tela"
        click id "ta_palpite_1"
        click id "ta_movimento"
        click id "ta_pular"
        click id "ta_fazer"
        click id "ta_decisao_0"
        click id "ta_seguir"
        advance until screen "st_casa_celular"
        assert eval st_rafa_resultado == "conserto" and st_candidata_efetiva() == "B" and st_candidata_original == "A"
        click id "app_excluir_ME-01"
        click id "app_cancelar"
        assert eval len(st_ensaio_casa["uso"]["linhas"]) == 3 and st_ensaio_casa["sumiu"] is None
        click id "st_casa_guardar"
        advance until "aposente a planilha"
        advance until "fim da quarta"

    # O café some antes de qualquer lançamento, e o mercado entra depois: o relato tem de levar a perda, não o último toque.
    testcase c06_relato_leva_a_perda_e_da_para_repetir:
        parameter alvo = ["CA-01", "ME-01"]
        $ st_candidata_original = "A"
        python:
            st_casa_iniciar()
            if alvo == "ME-01":
                rw_startup.lanca("GA-01", 3800)
                rw_startup.lanca("ME-01", 6200)
            rw_startup.toca("abrir", alvo)
            rw_startup.toca("cancelar")
            relato = list(st_ensaio_casa["relato"])
            if alvo == "CA-01":
                rw_startup.lanca("ME-01", 6200)
            rw_startup.toca("abrir", "ME-01" if alvo == "CA-01" else "GA-01")
            rw_startup.toca("cancelar")
            assert st_ensaio_casa["relato"] == relato
            # Davi repete os passos do papel numa cópia nova e chega ao mesmo total.
            guardado = st_ensaio_casa
            st_casa_iniciar()
            valores = {"ME-01": 6200, "GA-01": 3800}
            for p in relato:
                if p[0] == "lancou":
                    rw_startup.lanca(p[1], valores[p[1]])
                elif p[0] in ("abrir", "confirmar"):
                    rw_startup.toca(p[0], p[1] if p[0] == "abrir" else None)
                elif p[0] == "cancelar":
                    rw_startup.toca("cancelar")
            assert st_ensaio_casa["sumiu"] == alvo and st_ensaio_casa["passos"][-1] == relato[-1], (relato, st_ensaio_casa["passos"])
            store.st_ensaio_casa = dict(guardado, esperava="ficar")
            texto = st_casa_passos()
            assert len(texto) <= 9 and any("Tocou em Cancelar" in t for t in texto) and "O total foi" in texto[-1]
            # A conferência de quarta não apaga o que o Davi recebeu.
            st_casa_conferir()
            assert st_casa_passos() == texto and st_ensaio_casa["sumiu"] is None

    testcase c06_versao_b_vira_pedido_e_nao_abre_a_quarta:
        $ st_candidata_original = "B"
        run Jump("rw_startup_cozinha")
        advance until screen "choice"
        click "Boa. Vou abrir a cópia de teste."
        pause until screen "st_casa_celular"
        run Function(st_casa_conferir)
        click id "app_excluir_ME-01"
        click id "app_cancelar"
        assert eval "fui eu que paguei" in rw_startup.texto("st_casa_celular", "st_fala_ao_lado")
        assert eval renpy.get_widget("st_casa_celular", "st_casa_problema") is None
        click id "st_casa_guardar"
        advance until "mostrar quem pagou"
        advance until "fim da cozinha"
        assert eval st_rafa_resultado == "testou"
        run Jump("rw_startup_quarta")
        advance until "fim da quarta"
        assert eval st_candidata_efetiva() == "B"

    testcase c06_recusar:
        run Jump("rw_startup_cozinha")
        advance until screen "choice"
        click "Hoje não. Divide na sua planilha?"
        advance until "fim da cozinha"
        assert eval st_rafa_resultado == "recusou" and "copia_rafa" not in rw_apps_eventos and st_ensaio_casa is None


testsuite evo_startup_capturas:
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
        assert eval rw_startup.cobertos == []
        $ rw_startup.cobertos[:] = []

    testcase j09:
        parameter (modo, maior, so_texto) = [("caixa", False, False), ("maior", True, False), ("texto", False, True)]
        $ rw_startup.limpar(maior=maior, movimento=False, so_texto=so_texto)
        run Jump("st_01_chegada")
        advance until screen "choice"
        pause 0.6
        screenshot rw_startup.cap("j09_convite_" + modo)
        click "Deixa eu ver. O que eu faço?"
        pause until screen "st_rascunho"
        pause 0.6
        screenshot rw_startup.cap("j09_mexe_" + modo)
        click id "app_excluir_AL-18"
        pause 0.6
        screenshot rw_startup.cap("j09_viu_" + modo)
        click id "app_cancelar"
        pause 0.4
        screenshot rw_startup.cap("j09_depois_" + modo)
        click id "st_rascunho_devolver"
        advance until screen "choice"
        pause 0.6
        screenshot rw_startup.cap("j09_estranho_" + modo)
        click "O gasto saiu antes de eu responder."
        advance until "some antes de você responder"
        pause 0.6
        screenshot rw_startup.cap("j09_davi_" + modo)

    testcase j05:
        parameter (modo, maior, so_texto) = [("caixa", False, False), ("maior", True, False), ("texto", False, True)]
        $ rw_startup.limpar(maior=maior, movimento=False, so_texto=so_texto)
        run Jump("st_11_inspecao")
        advance until screen "av_documento_tela"
        keysym "K_ESCAPE"
        advance until screen "choice"
        click "Ambíguo:"
        advance until screen "choice"
        pause 0.6
        screenshot rw_startup.cap("j05_rf05_" + modo)
        $ rw_startup.mede("j05_rf05")
        click id "choice_resolver"
        pause 0.4
        screenshot rw_startup.cap("j05_rf05_ajuda_" + modo)
        $ rw_startup.mede("j05_rf05_ajuda")
        click "Falta dizer como editar esse gasto."
        advance until screen "st_bia_cancelou"
        pause until screen "choice"
        pause 0.6
        screenshot rw_startup.cap("j05_caso_" + modo)
        $ rw_startup.mede("j05_caso")
        click id "choice_resolver"
        pause 0.4
        screenshot rw_startup.cap("j05_caso_ajuda_" + modo)
        $ rw_startup.mede("j05_caso_ajuda")
        click "O RF05 deixa isso em aberto."
        pause until "Agora dá pra testar"
        pause 0.6
        screenshot rw_startup.cap("j05_certo_" + modo)
        run Jump("st_18_lancamento")
        advance until screen "choice"
        pause 0.6
        screenshot rw_startup.cap("j05_lancamento_" + modo)
        $ rw_startup.mede("j05_lancamento")
        click id "choice_resolver"
        pause 0.4
        screenshot rw_startup.cap("j05_lancamento_ajuda_" + modo)
        $ rw_startup.mede("j05_lancamento_ajuda")
        run Jump("st_17_testes_seguranca")
        advance until screen "choice"
        pause 0.6
        screenshot rw_startup.cap("j05_carga_" + modo)
        $ rw_startup.mede("j05_carga")
        click id "choice_resolver"
        pause 0.4
        screenshot rw_startup.cap("j05_carga_ajuda_" + modo)
        $ rw_startup.mede("j05_carga_ajuda")
        click "Trinta mil no almoço"
        advance until screen "choice"
        pause 0.6
        screenshot rw_startup.cap("j05_token_" + modo)
        $ rw_startup.mede("j05_token")
        click id "choice_resolver"
        pause 0.4
        screenshot rw_startup.cap("j05_token_ajuda_" + modo)
        $ rw_startup.mede("j05_token_ajuda")

    # As outras perguntas do piloto e o caso de cada uma, com quem está em cena.
    testcase j05_casos:
        parameter (modo, maior, so_texto) = [("caixa", False, False), ("maior", True, False)]
        $ rw_startup.limpar(maior=maior, movimento=False, so_texto=so_texto)
        run Jump("st_09_historias")
        advance until screen "amb_marcar"
        click id "amb_resolver"
        pause until eval renpy.get_screen("amb_marcar").scope.get("fase") == "resultado"
        click id "amb_continuar"
        advance until screen "leitura_papel"
        pause until screen "choice"
        pause 0.6
        screenshot rw_startup.cap("j05_historia_" + modo)
        $ rw_startup.mede("j05_historia")
        click id "choice_resolver"
        pause 0.4
        screenshot rw_startup.cap("j05_historia_ajuda_" + modo)
        $ rw_startup.mede("j05_historia_ajuda")
        click "Agrupar os gastos iguais"
        advance until screen "choice"
        pause 0.6
        screenshot rw_startup.cap("j05_historia_caso_" + modo)
        $ rw_startup.mede("j05_historia_caso")
        click id "choice_resolver"
        pause 0.4
        screenshot rw_startup.cap("j05_historia_caso_ajuda_" + modo)
        $ rw_startup.mede("j05_historia_caso_ajuda")
        click "Quanto ela gastou no mês inteiro."
        advance until screen "choice"
        pause 0.6
        screenshot rw_startup.cap("j05_criterio_" + modo)
        $ rw_startup.mede("j05_criterio")
        click id "choice_resolver"
        pause 0.4
        screenshot rw_startup.cap("j05_criterio_ajuda_" + modo)
        $ rw_startup.mede("j05_criterio_ajuda")
        click "Assim que ela toca na lixeira."
        advance until screen "choice"
        pause 0.6
        screenshot rw_startup.cap("j05_criterio_caso_" + modo)
        $ rw_startup.mede("j05_criterio_caso")
        click id "choice_resolver"
        pause 0.4
        screenshot rw_startup.cap("j05_criterio_caso_ajuda_" + modo)
        $ rw_startup.mede("j05_criterio_caso_ajuda")
        click "Ficaram ônibus e mercado"

    testcase j05_review:
        parameter (modo, maior, so_texto) = [("caixa", False, False), ("maior", True, False)]
        $ rw_startup.limpar(maior=maior, movimento=False, so_texto=so_texto)
        run Jump("st_16_codificacao")
        advance until screen "choice"
        click "Escrevo primeiro os testes"
        advance until screen "teste_animado_tela"
        click id "ta_palpite_2"
        click id "ta_movimento"
        click id "ta_pular"
        click id "ta_fazer"
        click id "ta_decisao_0"
        click id "ta_seguir"
        advance until screen "st_gastos_tela"
        click id "st_gastos_guardar"
        advance until screen "leitura_papel" timeout 25
        pause until screen "choice"
        pause 0.6
        screenshot rw_startup.cap("j05_review_" + modo)
        $ rw_startup.mede("j05_review")
        click id "choice_resolver"
        pause 0.4
        screenshot rw_startup.cap("j05_review_ajuda_" + modo)
        $ rw_startup.mede("j05_review_ajuda")
        click "No log, descrição e valor."
        advance until screen "choice"
        pause 0.6
        screenshot rw_startup.cap("j05_review_caso_" + modo)
        $ rw_startup.mede("j05_review_caso")
        click id "choice_resolver"
        pause 0.4
        screenshot rw_startup.cap("j05_review_caso_ajuda_" + modo)
        $ rw_startup.mede("j05_review_caso_ajuda")
        # O papel do brinde (P13), no fim da mesma cena.
        $ st_brinde = "bug"
        click "Códigos A7 e A7, um gasto"
        advance until screen "choice"
        click "Valeu, ajustei o nome."
        advance until screen "rast_quadro"
        click id "rast_resolver"
        pause until eval renpy.get_screen("rast_quadro").scope.get("fase") == "fechado"
        click id "rast_continuar"
        advance until "Eu falei que ia imprimir."
        pause 2.4
        screenshot rw_startup.cap("p13_papel_" + modo)

    testcase j05_semanas_7_e_8:
        parameter (modo, maior, so_texto) = [("caixa", False, False), ("maior", True, False)]
        $ rw_startup.limpar(maior=maior, movimento=False, so_texto=so_texto)
        run Jump("st_18_lancamento")
        advance until screen "choice"
        click "A terça inteira passar"
        advance until screen "choice"
        pause 0.6
        screenshot rw_startup.cap("j05_lancamento_caso_" + modo)
        $ rw_startup.mede("j05_lancamento_caso")
        click id "choice_resolver"
        pause 0.4
        screenshot rw_startup.cap("j05_lancamento_caso_ajuda_" + modo)
        $ rw_startup.mede("j05_lancamento_caso_ajuda")
        click "Desligo a exclusão nova"
        advance until "E com a flag"
        pause 0.6
        screenshot rw_startup.cap("j05_lancamento_volta_" + modo)
        run Jump("st_17_testes_seguranca")
        advance until screen "choice"
        click "Três mil por hora"
        advance until screen "choice"
        pause 0.6
        screenshot rw_startup.cap("j05_carga_caso_" + modo)
        $ rw_startup.mede("j05_carga_caso")
        click id "choice_resolver"
        pause 0.4
        screenshot rw_startup.cap("j05_carga_caso_ajuda_" + modo)
        $ rw_startup.mede("j05_carga_caso_ajuda")
        click "Três em cada cem."
        advance until screen "choice"
        click "Num arquivo de texto do aplicativo."
        advance until screen "choice"
        pause 0.6
        screenshot rw_startup.cap("j05_token_caso_" + modo)
        $ rw_startup.mede("j05_token_caso")
        click id "choice_resolver"
        pause 0.4
        screenshot rw_startup.cap("j05_token_caso_ajuda_" + modo)
        $ rw_startup.mede("j05_token_caso_ajuda")

    testcase j06_c06:
        parameter (modo, maior, so_texto) = [("caixa", False, False), ("maior", True, False), ("texto", False, True)]
        $ rw_startup.limpar(maior=maior, movimento=False, so_texto=so_texto)
        run Jump("rw_startup_bia")
        advance until screen "st_bia_celular"
        pause 0.6
        screenshot rw_startup.cap("j06_mensagem_" + modo)
        click id "st_bia_seguir"
        pause until screen "st_bia_comparar"
        click id "st_bia_frase_nao_sei"
        pause 0.6
        screenshot rw_startup.cap("j06_comparar_" + modo)
        click id "st_bia_completar"
        pause until screen "st_bia_completar"
        pause 0.6
        screenshot rw_startup.cap("j06_completar_" + modo)
        run SetVariable("st_bia_editor", "Ao confirmar a correção, o total do mês é recalculado com o novo valor.")
        pause 0.2
        click id "st_bia_guardar"
        pause until screen "st_bia_celular"
        pause 0.6
        screenshot rw_startup.cap("j06_resposta_" + modo)
        click id "st_bia_seguir"
        advance until "fim do caso da Bia"
        $ st_candidata_original = "A"
        run Jump("rw_startup_cozinha")
        advance until screen "choice"
        pause 0.6
        screenshot rw_startup.cap("c06_cozinha_" + modo)
        click "Boa. Vou abrir a cópia de teste."
        pause until screen "st_casa_celular"
        click id "app_lancar"
        click id "st_casa_conta_ME-01"
        click id "st_casa_tecla_6"
        click id "st_casa_tecla_2"
        click id "st_casa_tecla_lancar"
        pause 0.6
        screenshot rw_startup.cap("c06_lancar_" + modo)
        run Function(st_casa_conferir)
        pause 0.3
        click id "app_excluir_ME-01"
        pause 0.4
        screenshot rw_startup.cap("c06_pergunta_" + modo)
        click id "app_cancelar"
        pause 0.4
        screenshot rw_startup.cap("c06_sumiu_" + modo)
        click id "st_casa_problema"
        pause until screen "st_casa_marcar"
        click id "st_casa_esperava_ficar"
        pause 0.4
        screenshot rw_startup.cap("c06_marcar_" + modo)
        click id "st_casa_relatar"
        advance until "fim da cozinha"
        run Jump("rw_startup_quarta")
        advance until screen "choice"
        pause 0.6
        screenshot rw_startup.cap("c06_quarta_" + modo)

    testcase j01:
        parameter (modo, versao, maior, so_texto) = [("a_caixa", "A", False, False), ("b_maior", "B", True, False), ("b_texto", "B", False, True)]
        $ rw_startup.limpar(maior=maior, movimento=False, so_texto=so_texto)
        $ st_candidata_original = versao
        $ st_granago_revisao = versao
        $ st_granago_percentual = 10
        run Jump("rw_startup_plantao")
        advance until screen "choice"
        pause 0.6
        screenshot rw_startup.cap("j01_chamada_" + modo)
        click "Você fez certo em ligar."
        advance until screen "st_plantao_alcance"
        pause 0.6
        screenshot rw_startup.cap("j01_alcance_" + modo)
        click id "st_alcance_repetir"
        advance until screen "st_plantao_repetir"
        pause 0.6
        screenshot rw_startup.cap("j01_repetir_" + modo)
        click id "app_excluir_AL-18"
        click id "app_cancelar"
        pause 0.4
        screenshot rw_startup.cap("j01_viu_" + modo)
        click id "st_plantao_decidir"
        advance until screen "choice"
        pause 0.6
        screenshot rw_startup.cap("j01_decidir_" + modo)
        click "Corrigir hoje e repetir os mesmos testes."
        advance until screen "st_plantao_bia"
        # Na A, o segundo almoço já foi embora.
        click id ("app_excluir_AL-17" if versao == "A" else "app_excluir_AL-18")
        pause 0.6
        screenshot rw_startup.cap("j01_noite_" + modo)
        run Jump("rw_startup_quinta")
        advance until "Repeti os passos da Bia"
        pause 0.6
        screenshot rw_startup.cap("j01_quinta_" + modo)
