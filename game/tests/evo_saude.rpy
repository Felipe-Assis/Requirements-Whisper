# Frente 3B: o que se joga na Saúde (H15, J02, H11, C07 na história, P11, J14).
init python in rw_evo_sa:
    import store

    def modo(maior=False, so_texto=False, parado=False):
        import renpy.test.testsettings as ts
        ts._test.timeout = 60
        store.persistent.texto_maior = maior
        store.persistent.rw_so_texto = so_texto
        store._preferences.text_cps = 0
        store._preferences.transitions = 0 if parado else 2
        store.persistent.vida_movimento = not parado
        renpy.set_physical_size((1920, 1080))

    def falou(trecho):
        """A frase já passou pelo histórico ou está na tela agora."""
        tela = renpy.get_screen("say")
        agora = (tela.scope.get("what") or "") if tela else ""
        return trecho in agora or any(trecho in (h.what or "") for h in store._history_list)

    def foco(tela, ident):
        """O teclado está neste botão?"""
        alvo, atual = renpy.get_widget(tela, ident), renpy.display.focus.get_focused()
        # Num textbutton, o id fica no texto de dentro.
        return None not in (alvo, atual) and (atual is alvo or getattr(atual, "child", None) is alvo)

    def texto(tela, ident):
        achado = renpy.get_widget(tela, ident)
        return "".join(str(p) for p in achado.text) if achado else ""

    def crise():
        """O que a escolha da crise mexe."""
        return (list(store.inventario), {c: store.get_friendship_point(c) for c in store.route_contact_ids()})

    def mudos():
        """Botões da tela que a leitura em voz passaria em silêncio."""
        return [f.widget for f in renpy.display.focus.focus_list
            if f.widget is not None and f.screen is not None and f.screen.screen_name[0].startswith(("sa_", "saude_"))
            and not (f.widget._tts_all(False) or "").strip()]

    # J05: (cena, fala de onde entrar, pergunta, certas a responder antes dela)
    LEITURA = [
        ("scene_6_entrevista_stakeholders", "Você abre o notebook com o roteiro", "saude_d6_abertura", 0),
        ("scene_6_entrevista_stakeholders", "Você retoma o cadastro", "saude_d6_ambiguidade", 0),
        ("scene_7_avaliacao_requisitos", "Item 1:", "saude_d7_desempenho", 1),
        ("scene_12_especificacao_requisitos", "Tá claro pra você", "saude_d12_had", 0),
        ("scene_12_especificacao_requisitos", "Esse parece completo", "saude_d12_substancias", 0),
        ("scene_12_especificacao_requisitos", "já vem com as faixas", "saude_d12_fagerstrom", 0),
        ("scene_12_especificacao_requisitos", "Agora um de desempenho", "saude_d12_desempenho", 0),
        ("scene_17b_hoje", "A Dra. Nathalia continua", "sa_ia_ok_hoje", 0),
        ("scene_17b_requisito", "Agora a minha parte", "sa_ia_ok_requisito", 0)]
    ENCENA = {
        "scene_6": ("escritorio_medica_mesa", "developer_requirements entrevista neutral at cafe_lugar", "doutora_1 mesa neutral at cafe_lugar", "doutora_2 mesa neutral at cafe_lugar"),
        "scene_7": ("escritorio_tarde_quadro", "developer_requirements enthusiastic at left_zoom", "developer_quality positive at right_zoom"),
        "scene_12": ("escritorio_tarde_bancada", "developer_requirements mesa neutral at sa_leitura_perto"),
        "scene_17b": ("escritorio_tarde_bancada", "developer_ai mesa serious at left_zoom", "developer_coding neutral at right_zoom")}

    def encena(cena):
        """O plano e as pessoas que a cena já teria mostrado antes da fala."""
        plano = ENCENA["_".join(cena.split("_")[:2])]
        renpy.scene("cg")
        renpy.scene()
        renpy.show("bg " + plano[0])
        for pessoa in plano[1:]:
            imagem, lugar = pessoa.split(" at ")
            lugar = getattr(store, lugar)
            # Como na história: o show do jogo põe junto o foco da fala e a respiração.
            renpy.config.show(tuple(imagem.split()), at_list=[lugar if plano[0] == "escritorio_medica_mesa" else store.sa_lugar(lugar)])

    def amizades():
        return {c: store.get_friendship_point(c) for c in store.route_contact_ids() + ["doutora_1", "doutora_2"]}

    def questao():
        tela = renpy.get_screen("choice")
        return tela.scope.get("questao") if tela else None

    def opcao(certa=True, n=0):
        """O botão da resposta certa, ou o do n-ésimo engano."""
        itens = renpy.get_screen("choice").scope["items"]
        return "choice_opcao_%d" % [i for i, item in enumerate(itens) if bool(item.kwargs.get("ajuda")) == certa][n]

testsuite evo_saude:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ rw_evo_sa.modo()
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"

    after testcase:
        $ rw_evo_sa.modo()

    # H15 ----------------------------------------------------------------
    testcase telefone_cada_ponto:
        parameter caso = [("ficha", "sa_ponto_ficha", "Eu já tinha digitado tudo"), ("salvar", "sa_ponto_salvar", "Nele eu nem cheguei"), ("aviso", "sa_ponto_aviso", "o que eu digitei some")]
        run Jump("saude_telefone")
        advance until screen "chamada_recebida_aviso"
        assert eval renpy.get_screen("chamada_recebida_aviso").scope["atendida"] is False
        advance until screen "choice"
        click "O que você estava fazendo na hora?"
        advance until screen "sa_apontar"
        click id caso[1]
        pause until screen "say"
        assert eval saude_telefone_ponto == caso[0]
        advance until eval rw_evo_sa.falou(caso[2])

    testcase telefone_salva_no_meio:
        run Jump("saude_telefone")
        advance until screen "choice"
        click "O que apareceu na tela?"
        advance until screen "sa_apontar"
        run FileSave("evo_sa_tel", confirm=False)
        click id "sa_ponto_aviso"
        pause until screen "say"
        assert eval saude_telefone_ponto == "aviso"
        run FileLoad("evo_sa_tel", confirm=False)
        pause until screen "sa_apontar"
        assert eval saude_telefone_ponto == ""
        click id "sa_ponto_salvar"
        pause until screen "say"
        assert eval saude_telefone_ponto == "salvar"
        run Rollback()
        pause until screen "sa_apontar"
        assert eval saude_telefone_ponto == ""
        run FileDelete("evo_sa_tel", confirm=False)

    testcase telefone_teclado:
        run Jump("saude_telefone")
        advance until screen "choice"
        click "Já tinha acontecido antes?"
        advance until screen "sa_apontar"
        assert eval not rw_evo_sa.mudos()
        keysym "K_DOWN"
        keysym "K_DOWN"
        assert eval renpy.display.focus.get_focused() is not None
        keysym "K_RETURN"
        pause until screen "say"
        assert eval saude_telefone_ponto in ("ficha", "salvar", "aviso")

    testcase telefone_volta_na_reuniao:
        parameter resposta = ["Na conversa com quem usa, antes de fazer", "Na especificação, escrevendo o que acontece se a pessoa parar no meio", "Nos testes, largando uma ficha pela metade"]
        $ saude_telefone_ponto = "ficha"
        run Jump("scene_3_reuniao_inicial")
        advance until screen "choice"
        click expression resposta
        advance until screen "choice"
        assert eval rw_evo_sa.falou("Quanto mais cedo, menos coisa pra refazer")

    testcase telefone_capturas:
        parameter modo = [(False, False), (True, False), (False, True)]
        $ rw_evo_sa.modo(maior=modo[0], so_texto=modo[1])
        $ sufixo = "_so_texto" if modo[1] else ""
        run Jump("saude_telefone")
        advance until screen "chamada_recebida_aviso"
        pause 1.0
        screenshot rw_insp.cap("h15_1_toca" + sufixo, modo[0])
        advance until screen "choice"
        pause 0.5
        screenshot rw_insp.cap("h15_2_pergunta" + sufixo, modo[0])
        click "O que apareceu na tela?"
        advance until screen "sa_apontar"
        pause 1.3
        screenshot rw_insp.cap("h15_3_aponta" + sufixo, modo[0])
        click id "sa_ponto_aviso"
        pause until screen "say"
        pause 0.5
        screenshot rw_insp.cap("h15_4_resposta" + sufixo, modo[0])

    # J02 ----------------------------------------------------------------
    testcase balcao_cada_saida:
        parameter caso = [("papel", "Anotar num papel e marcar o retorno.", "sa_ponto_cpf", "cpf", "Tirar o campo CPF da ficha."),
                          ("falso", "Digitar um CPF qualquer.", "sa_ponto_aviso", "aviso", "Guardar o que já foi digitado quando a sessão terminar."),
                          ("volta", "Pedir para ele voltar com o CPF.", "sa_ponto_papel", "papel", "Mostrar quem ficou com o cadastro por terminar.")]
        $ im_semana_atual = 2
        $ saude_telefone_ponto = "ficha"
        run Jump("rw_teste_balcao")
        advance until screen "choice"
        click "Sento. Quem é o primeiro?"
        advance until screen "sa_balcao_digitar"
        # Salvar com campo vazio diz o que falta e não sai da tela.
        click id "sa_cartao_nome"
        click id "sa_ponto_salvar"
        assert eval sa_balcao_aviso() == "Não foi possível salvar. Falta: Nome da mãe, Data de nascimento, CPF."
        click id "sa_cartao_nascimento"
        click id "sa_cartao_mae"
        run FileSave("evo_sa_balcao", confirm=False)
        click id "sa_ponto_salvar"
        pause until screen "say"
        assert eval sa_balcao_faltam == ["cpf"]
        run FileLoad("evo_sa_balcao", confirm=False)
        pause until screen "sa_balcao_digitar"
        assert eval sorted(sa_balcao_ficha) == ["mae", "nascimento", "nome"]
        click id "sa_ponto_salvar"
        advance until screen "choice"
        click expression caso[1]
        advance until screen "choice"
        assert eval sa_balcao_saida == caso[0]
        assert eval rw_evo_sa.falou("Foi disso que eu reclamei no telefone")
        # A cena de quem observa não se mistura com a de quem sentou.
        assert eval not rw_evo_sa.falou("esqueci a carteira em casa")
        assert eval rw_evo_sa.falou("o que quase fez") == (caso[0] == "falso")
        click "Deixar a troca de contato para outra ocasião"
        advance until screen "sa_apontar"
        click id caso[2]
        advance until screen "choice"
        assert eval sa_balcao_ponto == caso[3]
        assert eval not any("Ivo" in str(renpy.get_screen("sa_folha").scope[c]) for c in ("contexto", "blocos"))
        click expression caso[4]
        advance until eval rw_evo_sa.falou("Fim do teste do balcão.")
        assert not screen "sa_folha"
        assert not screen "sa_balcao_parado"
        run FileDelete("evo_sa_balcao", confirm=False)

    testcase balcao_teclado_e_volta:
        $ im_semana_atual = 2
        run Jump("rw_teste_balcao")
        advance until screen "choice"
        # Só teclas: o motor não dá foco inicial logo depois de um clique.
        keysym "K_DOWN" until eval rw_evo_sa.foco("choice", "choice_opcao_0")
        keysym "K_RETURN"
        advance until screen "sa_balcao_digitar"
        assert eval not rw_evo_sa.mudos()
        pause until eval rw_evo_sa.foco("sa_balcao_digitar", "sa_cartao_nome")
        keysym "K_RETURN"
        pause until eval sorted(sa_balcao_ficha) == ["nome"]
        keysym "K_DOWN" until eval rw_evo_sa.foco("sa_balcao_digitar", "sa_cartao_nascimento")
        keysym "K_RETURN"
        pause until eval sorted(sa_balcao_ficha) == ["nascimento", "nome"]
        keysym "K_DOWN" until eval rw_evo_sa.foco("sa_balcao_digitar", "sa_cartao_mae")
        keysym "K_RETURN"
        pause until eval sorted(sa_balcao_ficha) == ["mae", "nascimento", "nome"]
        keysym "K_RIGHT" until eval rw_evo_sa.foco("sa_balcao_digitar", "sa_ponto_salvar")
        keysym "K_RETURN"
        pause until screen "say"
        assert eval sa_balcao_faltam == ["cpf"]
        run Rollback()
        pause until screen "sa_balcao_digitar"
        assert eval sa_balcao_faltam == [] and sa_balcao_saida == ""

    testcase balcao_so_observar:
        $ im_semana_atual = 2
        run Jump("rw_teste_balcao")
        advance until screen "choice"
        click "Prefiro só observar e anotar."
        advance until screen "choice"
        assert eval rw_evo_sa.falou("esqueci a carteira em casa")
        click "Só observar e anotar"
        advance until eval rw_evo_sa.falou("me chamem que eu testo")
        assert eval sa_balcao_saida == "" and sa_balcao_ponto == ""

    testcase balcao_volta_depois:
        parameter foi = [True, False]
        $ sa_balcao_saida = "papel" if foi else ""
        $ sa_balcao_ponto = "cpf" if foi else ""
        $ pistas_usadas.add("saude_p_cpf")
        $ im_semana_atual = 3
        run Jump("im_saude_s3_ajudar_developer_management")
        advance until screen "choice"
        click "Arriscar: uma semana"
        advance until eval rw_evo_sa.falou("E o UC5?")
        assert eval rw_evo_sa.falou("você ficou no balcão") == foi
        run Jump("im_saude_mentoria_2")
        advance until eval rw_evo_sa.falou("a conversa é comprida") or rw_evo_sa.falou("hoje a conversa é comprida")
        assert eval rw_evo_sa.falou("Hoje eu trouxe o CPF") == foi
        run Jump("sa_oficina_cadastro")
        advance until screen "sa_oficina_cadastro_tela"
        assert eval rw_evo_sa.falou("sua tarde no balcão") == foi
        assert eval (renpy.get_widget("sa_oficina_cadastro_tela", "sa_cadastro_do_balcao") is not None) == foi

    testcase balcao_capturas:
        parameter modo = [(False, False), (True, False), (False, True)]
        $ rw_evo_sa.modo(maior=modo[0], so_texto=modo[1])
        $ sufixo = "_so_texto" if modo[1] else ""
        $ saude_telefone_ponto = "ficha"
        $ im_semana_atual = 2
        run Jump("rw_teste_balcao")
        advance until screen "choice"
        pause 0.5
        screenshot rw_insp.cap("j02_1_convite" + sufixo, modo[0])
        click "Sento. Quem é o primeiro?"
        advance until screen "sa_balcao_digitar"
        pause 0.6
        click id "sa_cartao_nome"
        click id "sa_ponto_salvar"
        pause 0.3
        screenshot rw_insp.cap("j02_2_digitar" + sufixo, modo[0])
        click id "sa_cartao_nascimento"
        click id "sa_cartao_mae"
        click id "sa_ponto_salvar"
        advance until screen "choice"
        pause 0.6
        screenshot rw_insp.cap("j02_3_saidas" + sufixo, modo[0])
        click "Anotar num papel e marcar o retorno."
        advance until eval rw_evo_sa.falou("a ficha apagou")
        pause 0.8
        screenshot rw_insp.cap("j02_4_apagou" + sufixo, modo[0])
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until screen "sa_apontar"
        pause 0.6
        screenshot rw_insp.cap("j02_5_apontar" + sufixo, modo[0])
        click id "sa_ponto_papel"
        advance until screen "choice"
        pause 0.5
        screenshot rw_insp.cap("j02_6_requisito" + sufixo, modo[0])
        click "Mostrar quem ficou com o cadastro por terminar."
        advance until eval rw_evo_sa.falou("A frase fica assim no caderno")
        pause 0.4
        screenshot rw_insp.cap("j02_7_folha" + sufixo, modo[0])

    # H11 ----------------------------------------------------------------
    testcase ficha_cada_corte:
        parameter caso = [(2, "A maior durou quanto?", "Quase. O fim da última frase não voltou."), (3, "um am... um amigo?", "Voltou tudo."), (4, "Depois do ca... do quê?", "E se a rede ficar fora a tarde toda?")]
        run Jump("saude_ficha_volta")
        advance until screen "saude_ficha_acoes"
        if eval caso[0] > 2:
            click id "sa_ficha_esperar"
            pause until eval renpy.get_screen("saude_ficha_acoes") and renpy.get_screen("saude_ficha_acoes").scope["respostas"] == 3
        if eval caso[0] > 3:
            click id "sa_ficha_esperar"
            pause until eval renpy.get_screen("saude_ficha_acoes") and renpy.get_screen("saude_ficha_acoes").scope["respostas"] == 4
            assert eval renpy.get_widget("saude_ficha_acoes", "sa_ficha_esperar") is None
        run FileSave("evo_sa_ficha", confirm=False)
        click id "sa_ficha_cabo"
        pause until not screen "saude_ficha_acoes"
        assert eval saude_ficha_corte == caso[0]
        run FileLoad("evo_sa_ficha", confirm=False)
        pause until screen "saude_ficha_acoes"
        assert eval saude_ficha_corte < caso[0]
        click id "sa_ficha_cabo"
        advance until screen "saude_ficha_acoes"
        click id "sa_ficha_religar"
        advance until screen "saude_ficha_lista"
        click id "sa_ficha_continuar"
        pause until screen "say"
        assert eval renpy.get_screen("saude_ficha_quadro").scope["situacao"] == "volta"
        advance until screen "choice"
        assert eval rw_evo_sa.falou(caso[1])
        assert not screen "saude_ficha_quadro"
        assert eval (game_hour, game_minute) == (14, 59)
        click expression caso[2]
        advance until screen "sa_folha"
        advance until eval rw_evo_sa.falou("Vou cobrar")
        run FileDelete("evo_sa_ficha", confirm=False)

    testcase ficha_teclado:
        run Jump("saude_ficha_volta")
        # O motor só dá foco inicial a quem vinha usando teclas.
        pause until screen "say"
        keysym "K_SPACE"
        advance until screen "saude_ficha_acoes"
        assert eval not rw_evo_sa.mudos()
        pause until eval rw_evo_sa.foco("saude_ficha_acoes", "sa_ficha_cabo")
        keysym "K_RIGHT" until eval rw_evo_sa.foco("saude_ficha_acoes", "sa_ficha_esperar")
        keysym "K_LEFT" until eval rw_evo_sa.foco("saude_ficha_acoes", "sa_ficha_cabo")
        keysym "K_RETURN"
        pause until screen "say"
        assert eval saude_ficha_corte == 2
        advance until screen "saude_ficha_acoes"
        pause until eval rw_evo_sa.foco("saude_ficha_acoes", "sa_ficha_religar")
        keysym "K_RETURN"
        advance until screen "saude_ficha_lista"
        assert eval not rw_evo_sa.mudos()
        pause until eval rw_evo_sa.foco("saude_ficha_lista", "sa_ficha_continuar")
        keysym "K_RETURN"
        pause until screen "say"
        assert eval renpy.get_screen("saude_ficha_quadro").scope["situacao"] == "volta"

    testcase ficha_volta_a_fala:
        run Jump("saude_ficha_volta")
        advance until screen "saude_ficha_acoes"
        click id "sa_ficha_cabo"
        pause until screen "say"
        assert eval saude_ficha_corte == 2
        run Rollback()
        pause until screen "saude_ficha_acoes"
        assert eval saude_ficha_corte == 0
        click id "sa_ficha_esperar"
        pause until eval renpy.get_screen("saude_ficha_acoes") and renpy.get_screen("saude_ficha_acoes").scope["respostas"] == 3

    testcase ficha_capturas:
        parameter modo = [(False, False), (True, False), (False, True)]
        $ rw_evo_sa.modo(maior=modo[0], so_texto=modo[1])
        $ sufixo = "_so_texto" if modo[1] else ""
        run Jump("saude_ficha_volta")
        advance until eval rw_evo_sa.falou("fumo desde os quinze")
        pause 0.6
        screenshot rw_insp.cap("h11_1_consulta" + sufixo, modo[0])
        advance until screen "saude_ficha_acoes"
        click id "sa_ficha_esperar"
        pause until eval renpy.get_screen("saude_ficha_acoes") and renpy.get_screen("saude_ficha_acoes").scope["respostas"] == 3
        pause 0.5
        screenshot rw_insp.cap("h11_2_cabo" + sufixo, modo[0])
        click id "sa_ficha_cabo"
        pause until not screen "saude_ficha_acoes"
        advance until screen "saude_ficha_acoes"
        pause 0.5
        screenshot rw_insp.cap("h11_3_fora" + sufixo, modo[0])
        click id "sa_ficha_religar"
        advance until screen "saude_ficha_lista"
        pause 0.3
        screenshot rw_insp.cap("h11_4_lista" + sufixo, modo[0])
        click id "sa_ficha_continuar"
        advance until eval rw_evo_sa.falou("Só faltou o fim dessa última")
        pause 0.5
        screenshot rw_insp.cap("h11_5_volta" + sufixo, modo[0])
        advance until screen "choice"
        pause 0.4
        screenshot rw_insp.cap("h11_6_pergunta" + sufixo, modo[0])
        click "Quase. O fim da última frase não voltou."
        advance until screen "sa_folha"
        pause 0.5
        screenshot rw_insp.cap("h11_7_folha" + sufixo, modo[0])

    # C07 ----------------------------------------------------------------
    testcase recusa_animada:
        parameter modo = [(False, False), (True, False), (False, True)]
        $ rw_evo_sa.modo(maior=modo[0], parado=modo[1])
        $ sufixo = "_parado" if modo[1] else ""
        run Jump("rw_teste_recusa")
        advance until screen "teste_animado_tela"
        assert eval ta_estado["caso"] == "sa_recusa" and ta_estado["modo"] == "ver"
        pause 0.3
        screenshot rw_insp.cap("c07_1_abre" + sufixo, modo[0])
        $ ta_quadro(1)
        $ renpy.restart_interaction()
        pause 0.3
        # Na ordem errada a ficha recusada está na lista; na certa, nunca aparece.
        assert eval ta_estado_app(0).get("entrou") and not ta_estado_app(1).get("entrou")
        screenshot rw_insp.cap("c07_2_gravou" + sufixo, modo[0])
        $ ta_quadro(3)
        $ renpy.restart_interaction()
        pause 0.3
        assert eval ta_etiqueta(0) == (False, "Três fichas, uma sem nome") and ta_etiqueta(1) == (True, "Duas fichas, como antes")
        assert eval not ta_estado_app(1).get("entrou")
        screenshot rw_insp.cap("c07_3_conta" + sufixo, modo[0])
        click id "ta_seguir"
        advance until screen "choice"
        click "Já deu pra ver."
        advance until "Fim da recusa."
        # Só uma vez por partida.
        run Jump("rw_teste_recusa")
        pause until eval _history_list and _history_list[-1].what == "Fim da recusa."
        assert eval renpy.get_screen("teste_animado_tela") is None

    # O palpite dado na comparação volta na cópia com a ordem da pessoa, e a bancada fica à mão.
    testcase recusa_palpite_e_bancada:
        parameter caso = [("grava", ["gravar", "validar", "duplicidade"], "intacto", "ficam as duas de antes"), ("confere", ["validar", "duplicidade", "gravar"], "gravada", "a ficha em branco entra")]
        parameter maior = [False, True]
        $ rw_evo_sa.modo(maior=maior)
        $ sa_cadastro_ordem = list(caso[1])
        $ sa_evo_registrar_comparacao(caso[2])
        $ rw_recusa_antes = dict(sa_evo_comparacao)
        run Jump("rw_teste_recusa")
        advance until screen "teste_animado_tela"
        $ ta_quadro(3)
        $ renpy.restart_interaction()
        pause 0.3
        assert eval caso[3] in sa_recusa_palpite(caso[0]) and sa_recusa_palpite("grava" if caso[0] == "confere" else "confere") == ""
        assert eval caso[3] in rw_evo_sa.texto("teste_animado_tela", "sa_recusa_palpite")
        screenshot rw_insp.cap("c07_4_palpite_" + caso[0], maior)
        click id "ta_seguir"
        advance until screen "choice"
        run FileSave("evo_sa_recusa", confirm=False)
        click "Fazer na bancada."
        pause until screen "sa_oficina_cadastro_tela"
        click id "sa_cadastro_continuar"
        advance until "Fim da recusa."
        assert eval all(sa_evo_comparacao[c] == v for c, v in rw_recusa_antes.items())
        run FileLoad("evo_sa_recusa", confirm=False)
        pause until screen "choice"
        click "Já deu pra ver."
        advance until "Fim da recusa."
        run FileDelete("evo_sa_recusa", confirm=False)

    testcase recusa_conversa:
        parameter modo = [(False, False), (False, True)]
        $ rw_evo_sa.modo(so_texto=modo[1])
        run Jump("rw_teste_recusa")
        advance until eval rw_evo_sa.falou("Quer ver a ordem")
        pause 1.0
        screenshot rw_insp.cap("c07_0_conversa" + ("_so_texto" if modo[1] else ""), False)

    testcase ficha_na_mesa_de_manha:
        parameter caso = [("ta_decisao_0", "Na mesa, passou"), ("ta_decisao_1", "Vamos levar como rascunho"), ("ta_decisao_2", "A gente confirma com ela")]
        run Jump(rw_teste_fala_interna("scene_19_testes_seguranca", "Antes do checklist, olha isso"))
        advance until screen "teste_animado_tela"
        assert eval ta_estado["caso"] == "sa_ficha"
        click id "ta_sem_palpite"
        click id "ta_pular"
        click id "ta_fazer"
        click id caso[0]
        click id "ta_seguir"
        pause until screen "say"
        advance until eval rw_evo_sa.falou(caso[1])

    # P11 ----------------------------------------------------------------
    testcase crise_lembra_o_combinado:
        parameter caso = [("daily", "um número só", "Então é nessa virada"), ("documento", "Abri o documento de riscos", "Então a gente descobre agora"), ("ad_hoc", "um de cada vez", "E o que ainda falta descobrir"), ("", "Segura o deploy", "Segura o deploy")]
        $ flag_risco = caso[0]
        run Jump(rw_teste_fala_interna("scene_20_deploy_final", "Segura o deploy"))
        advance until screen "choice"
        assert eval rw_evo_sa.falou(caso[1]) and rw_evo_sa.falou(caso[2])
        assert eval rw_evo_sa.falou("Mil passa. Mil e um trava") == (caso[0] in ("documento", "ad_hoc"))
        $ rw_selos = len([i for i in inventario if i.startswith("badge_")])
        click "Identifico vazamento de memória e otimizo a função."
        advance until eval rw_evo_sa.falou("Deploy realizado com sucesso")
        # O selo entra na hora e só é contado depois, com o sistema no ar.
        assert eval "badge_bug_buster" in inventario and not rw_evo_sa.falou("Você ganhou o selo 'Bug Crítico Resolvido'")
        advance until eval rw_evo_sa.falou("Você ganhou o selo 'Bug Crítico Resolvido'")

    testcase crise_capturas:
        parameter caso = [("daily", "um número só"), ("documento", "Abri o documento de riscos"), ("ad_hoc", "um de cada vez")]
        $ rw_evo_sa.modo(so_texto=True)
        $ flag_risco = caso[0]
        # O salto sai da abertura, que deixa a ilustração na frente do cenário.
        $ renpy.scene("cg")
        run Jump(rw_teste_fala_interna("scene_20_deploy_final", "O time se olha e sorri"))
        advance until eval rw_evo_sa.falou(caso[1])
        pause 1.0
        screenshot rw_insp.cap("p11_" + caso[0], False)

    testcase crise_volta_a_fala:
        $ flag_risco = "documento"
        run Jump(rw_teste_fala_interna("scene_20_deploy_final", "Segura o deploy"))
        advance until eval rw_evo_sa.falou("Abri o documento de riscos")
        run FileSave("evo_sa_crise", confirm=False)
        advance until screen "choice"
        run FileLoad("evo_sa_crise", confirm=False)
        pause until screen "say"
        assert eval flag_risco == "documento" and "Abri o documento de riscos" in _history_list[-1].what
        advance until screen "choice"
        # Em renpy, porque voltar a fala desfaria a variável.
        $ renpy._rw_crise = rw_evo_sa.crise()
        click id "choice_opcao_0"
        pause until screen "say"
        run Rollback()
        pause until screen "choice"
        assert eval rw_evo_sa.crise() == renpy._rw_crise
        run Rollback()
        pause until eval renpy.get_screen("say") and not renpy.get_screen("choice")
        assert eval flag_risco == "documento"
        run FileDelete("evo_sa_crise", confirm=False)

    # J14 ----------------------------------------------------------------
    testcase bilhete_guarda_na_ordem:
        run Jump("rw_teste_bilhete")
        advance until screen "sa_bastao_bilhete"
        assert eval rw_bastao_ler() == ()
        assert eval sa_bastao_faltou() is None and sa_bastao_frase() == ""
        click id "sa_bastao_mil"
        run FileSave("evo_sa_bilhete", confirm=False)
        click id "sa_bastao_sem_cpf"
        click id "sa_bastao_colar"
        pause until screen "say"
        assert eval rw_bastao_ler() == ("mil", "sem_cpf") and sa_bastao_faltou() == "rascunho"
        assert eval sa_bastao_frase() == "Na sua mesa ficou um bilhete sobre o teste com mais de mil fichas e quem chega sem CPF."
        run Rollback()
        pause until screen "sa_bastao_bilhete"
        assert eval rw_bastao_ler() == ()
        run FileLoad("evo_sa_bilhete", confirm=False)
        pause until screen "sa_bastao_bilhete"
        # O que já estava marcado volta, e no lugar certo.
        assert eval rw_bastao_ler() == () and sa_bastao_escolhidos == ["mil"]
        click id "sa_bastao_plantao"
        click id "sa_bastao_colar"
        advance until "Fim do bilhete."
        assert eval rw_bastao_ler() == ("mil", "plantao")
        run FileDelete("evo_sa_bilhete", confirm=False)

    testcase bilhete_teclado:
        run Jump("rw_teste_bilhete")
        advance until screen "sa_bastao_bilhete"
        assert eval not rw_evo_sa.mudos()
        keysym "K_DOWN" until eval rw_evo_sa.foco("sa_bastao_bilhete", "sa_bastao_rascunho")
        keysym "K_RETURN"
        pause until eval renpy.get_screen("sa_bastao_bilhete").scope["escolhidos"] == ["rascunho"]
        keysym "K_UP" until eval rw_evo_sa.foco("sa_bastao_bilhete", "sa_bastao_sem_cpf")
        keysym "K_RETURN"
        pause until eval renpy.get_screen("sa_bastao_bilhete").scope["escolhidos"] == ["rascunho", "sem_cpf"]
        keysym "K_RIGHT" until eval rw_evo_sa.foco("sa_bastao_bilhete", "sa_bastao_colar")
        keysym "K_RETURN"
        pause until screen "say"
        assert eval rw_bastao_ler() == ("rascunho", "sem_cpf")

    testcase bilhete_capturas:
        parameter modo = [(False, False), (True, False), (False, True)]
        $ rw_evo_sa.modo(maior=modo[0], so_texto=modo[1])
        $ sufixo = "_so_texto" if modo[1] else ""
        run Jump("rw_teste_bilhete")
        advance until eval rw_evo_sa.falou("tivessem te contado")
        pause 1.5
        screenshot rw_insp.cap("j14_1_mesa" + sufixo, modo[0])
        advance until screen "sa_bastao_bilhete"
        pause 0.4
        screenshot rw_insp.cap("j14_2_lista" + sufixo, modo[0])
        click id "sa_bastao_rascunho"
        click id "sa_bastao_plantao"
        pause 0.4
        screenshot rw_insp.cap("j14_3_bilhete" + sufixo, modo[0])

    # RET (retornos na recepção) -----------------------------------------
    testcase retorno_na_recepcao:
        parameter quem = ["ivo", "celia"]
        $ im_iniciar(4)
        $ im_local = "ambulatorio"
        $ npc_encontros = {}
        $ npc_encontro_registrar("saude_npc_" + quem, 2)
        run Jump("rw_teste_retorno_" + quem)
        advance until eval rw_evo_sa.falou("sala de espera")
        assert eval cenario_local_ativo == "saude_recepcao" and renpy.showing("saude_npc_" + quem)
        pause 1.0
        screenshot rw_insp.cap("retorno_" + quem, False)
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until eval rw_evo_sa.falou("Fim do retorno.")
        assert eval plano_nome() == "escritorio_medica_mesa" and cenario_local_ativo != "saude_recepcao"

    # As cenas novas do começo ao fim, com o movimento desligado.
    testcase parado_telefone:
        $ rw_evo_sa.modo(parado=True)
        run Jump("saude_telefone")
        advance until screen "choice"
        click "O que apareceu na tela?"
        advance until screen "sa_apontar"
        click id "sa_ponto_aviso"
        advance until eval rw_evo_sa.falou("o que eu digitei some")

    testcase parado_balcao:
        $ rw_evo_sa.modo(parado=True)
        $ im_semana_atual = 2
        run Jump("rw_teste_balcao")
        advance until screen "choice"
        click "Sento. Quem é o primeiro?"
        advance until screen "sa_balcao_digitar"
        click id "sa_cartao_nome"
        click id "sa_cartao_nascimento"
        click id "sa_cartao_mae"
        click id "sa_ponto_salvar"
        advance until screen "choice"
        click "Digitar um CPF qualquer."
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until screen "sa_apontar"
        click id "sa_ponto_papel"
        advance until screen "choice"
        click "Mostrar quem ficou"
        advance until eval rw_evo_sa.falou("Fim do teste do balcão.")

    testcase parado_ficha:
        $ rw_evo_sa.modo(parado=True)
        run Jump("saude_ficha_volta")
        advance until screen "saude_ficha_acoes"
        click id "sa_ficha_cabo"
        advance until screen "saude_ficha_acoes"
        click id "sa_ficha_religar"
        advance until screen "saude_ficha_lista"
        click id "sa_ficha_continuar"
        advance until screen "choice"
        click "Voltou tudo."
        advance until eval rw_evo_sa.falou("Vou cobrar")

    testcase parado_crise:
        parameter risco = ["daily", "documento", "ad_hoc"]
        $ rw_evo_sa.modo(parado=True)
        $ flag_risco = risco
        run Jump(rw_teste_fala_interna("scene_20_deploy_final", "O time se olha e sorri"))
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until eval rw_evo_sa.falou("Você ganhou o selo 'Bug Crítico Resolvido'")

    testcase parado_bilhete:
        $ rw_evo_sa.modo(parado=True)
        run Jump("rw_teste_bilhete")
        advance until screen "sa_bastao_bilhete"
        click id "sa_bastao_mil"
        click id "sa_bastao_plantao"
        click id "sa_bastao_colar"
        advance until "Fim do bilhete."
        assert eval rw_bastao_ler() == ("mil", "plantao")
    # J05 (perguntas que pedem leitura) ----------------------------------
    testcase leitura_tela:
        parameter n = [0, 1, 2, 3, 4, 5, 6, 7, 8]
        parameter modo = ["", "_maior", "_so_texto"]
        $ rw_evo_sa.modo(maior=modo == "_maior", so_texto=modo == "_so_texto")
        $ rw_j05 = rw_evo_sa.LEITURA[n]
        run Jump("rw_teste_j05")
        if eval rw_evo_sa.LEITURA[n][3]:
            advance until screen "choice"
            click id rw_evo_sa.opcao()
        advance until eval rw_evo_sa.questao() == rw_evo_sa.LEITURA[n][2]
        pause 0.8
        assert eval rw_leitura.papel_livre() and not rw_leitura.certa_destoa()
        screenshot rw_insp.cap("j05_%s_1%s" % (rw_evo_sa.LEITURA[n][2], modo), False)
        click id rw_evo_sa.opcao(False)
        pause until screen "say"
        assert eval aprendizagem[rw_evo_sa.LEITURA[n][2]] is False
        advance until eval rw_evo_sa.questao() == rw_evo_sa.LEITURA[n][2]
        pause 0.8
        assert eval rw_leitura.papel_livre() and not rw_leitura.certa_destoa()
        screenshot rw_insp.cap("j05_%s_2%s" % (rw_evo_sa.LEITURA[n][2], modo), False)
        click id "choice_resolver"
        pause 0.4
        assert eval renpy.get_widget("choice", "choice_orientacao_texto") and rw_leitura.papel_livre()
        screenshot rw_insp.cap("j05_%s_3%s" % (rw_evo_sa.LEITURA[n][2], modo), False)
        click id rw_evo_sa.opcao()
        pause until screen "say"
        assert eval leitura_enganos == [] and aprendizagem_submissao is None
        assert eval aprendizagem[rw_evo_sa.LEITURA[n][2]] is False and not decisao_adequada(rw_evo_sa.LEITURA[n][2])
        advance until not screen "leitura_papel"
        pause 0.8
        screenshot rw_insp.cap("j05_%s_4%s" % (rw_evo_sa.LEITURA[n][2], modo), False)

    testcase leitura_acerto_direto:
        parameter n = [0, 1, 2, 3, 4, 5, 6, 7, 8]
        $ rw_j05 = rw_evo_sa.LEITURA[n]
        run Jump("rw_teste_j05")
        if eval rw_evo_sa.LEITURA[n][3]:
            advance until screen "choice"
            click id rw_evo_sa.opcao()
        advance until eval rw_evo_sa.questao() == rw_evo_sa.LEITURA[n][2]
        click id rw_evo_sa.opcao()
        pause until screen "say"
        advance until not screen "leitura_papel"
        assert eval aprendizagem[rw_evo_sa.LEITURA[n][2]] is True and decisao_adequada(rw_evo_sa.LEITURA[n][2])
        assert eval rw_evo_sa.questao() != rw_evo_sa.LEITURA[n][2]

    # Os dois enganos do caso, a repetição, salvar, carregar, voltar, pular e só o teclado.
    testcase leitura_volta_e_teclado:
        parameter n = [0, 1, 2, 3, 4, 5, 6, 7, 8]
        $ rw_j05 = rw_evo_sa.LEITURA[n]
        run Jump("rw_teste_j05")
        if eval rw_evo_sa.LEITURA[n][3]:
            advance until screen "choice"
            click id rw_evo_sa.opcao()
        advance until eval rw_evo_sa.questao() == rw_evo_sa.LEITURA[n][2]
        click id rw_evo_sa.opcao(False, 1)
        advance until eval rw_evo_sa.questao() == rw_evo_sa.LEITURA[n][2]
        $ renpy._rw_j05 = (rw_evo_sa.amizades(), dict(aprendizagem), dict(aprendizagem_adequacao))
        click id rw_evo_sa.opcao(False)
        advance until eval len(leitura_enganos) == 1 and rw_evo_sa.questao() == rw_evo_sa.LEITURA[n][2]
        $ renpy._rw_j05_enganos = list(leitura_enganos)
        run FileSave("evo_sa_leitura", confirm=False)
        click id rw_evo_sa.opcao(False, 1)
        advance until eval len(leitura_enganos) == 2 and rw_evo_sa.questao() == rw_evo_sa.LEITURA[n][2]
        click id rw_evo_sa.opcao(False)
        advance until eval len(leitura_enganos) == 3 and rw_evo_sa.questao() == rw_evo_sa.LEITURA[n][2]
        assert screen "leitura_papel"
        click id rw_evo_sa.opcao(False)
        pause until "continua ali do lado"
        run Rollback()
        pause until eval rw_evo_sa.questao() == rw_evo_sa.LEITURA[n][2]
        assert eval len(leitura_enganos) == 3
        run FileLoad("evo_sa_leitura", confirm=False)
        pause until eval len(leitura_enganos) < 3 and rw_evo_sa.questao() == rw_evo_sa.LEITURA[n][2]
        assert eval len(leitura_enganos) == 1 and leitura_enganos == renpy._rw_j05_enganos and renpy.get_screen("leitura_papel")
        run Skip()
        pause 1.0
        assert eval rw_evo_sa.questao() == rw_evo_sa.LEITURA[n][2]
        $ renpy.config.skipping = None
        keysym "K_DOWN" until eval rw_evo_sa.foco("choice", rw_evo_sa.opcao())
        keysym "K_RETURN"
        pause until screen "say"
        assert eval renpy._rw_j05 == (rw_evo_sa.amizades(), dict(aprendizagem), dict(aprendizagem_adequacao))
        advance until not screen "leitura_papel"
        run FileDelete("evo_sa_leitura", confirm=False)

    # O ByeByeFumo entra nos aparelhos na primeira tarde, e só a página de apresentação.
    testcase aplicativo_na_chegada:
        assert eval "byebyefumo" not in rw_apps("celular", "saude", 1)
        run Jump(rw_teste_fala_interna("scene_2_escritorio", "O começo da tarde passa"))
        advance until eval "chegada_saude" in rw_apps_eventos
        assert eval rw_apps("celular", "saude", 1)["byebyefumo"] == "pagina" and rw_apps("notebook", "saude", 1)["byebyefumo"] == "projeto"

default rw_j05 = None

label rw_teste_j05:
    $ rw_evo_sa.encena(rw_j05[0])
    jump expression rw_teste_fala_interna(rw_j05[0], rw_j05[1])

# A mesma montagem do motor do tempo livre: o fundo da recepção e o conteúdo.
label rw_teste_balcao:
    $ set_time(16, 0)
    $ cenario_exibir("saude_recepcao")
    call im_saude_s2_observar_ambulatorio
    "Fim do teste do balcão."
    return

label rw_teste_recusa:
    scene bg escritorio_tarde_bancada
    call sa_recusa_animada
    "Fim da recusa."
    return

label rw_teste_bilhete:
    scene bg escritorio_medica
    call sa_bilhete_da_mesa
    "Fim do bilhete."
    return

label rw_teste_retorno_ivo:
    call im_saude_retorno_ivo
    "Fim do retorno."
    return

label rw_teste_retorno_celia:
    call im_saude_retorno_celia
    "Fim do retorno."
    return
