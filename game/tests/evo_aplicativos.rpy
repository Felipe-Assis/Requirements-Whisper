# Os aplicativos da história no celular e no notebook. A tela lê a partida; só a mesa da Copa, a planilha
# e a senha do portal guardam alguma coisa. Capturas em RW_INSPECAO_DIR.
label rw_apl_parada:
    "Parada dos aplicativos."
    "Depois da parada."
    jump rw_apl_parada

label rw_apl_tela:
    $ hud_avisos_limpar()
    $ renpy.call_screen("app_" + rw_apl_app[0], aparelho=rw_apl_app[1])
    return

# A cena de verdade, do começo ao fim, para ver se o aplicativo chega ao aparelho.
label rw_apl_cena(cena, etapa=None):
    "Antes da cena."
    if etapa:
        call expression cena pass (etapa) from _rw_apl_cena
    else:
        call expression cena from _rw_apl_cena_sem
    $ rw_apl_ok = _return
    $ autopiloto.desligar()
    "Depois da cena."
    return

default rw_apl_app = ("copa", "celular")
default rw_apl_ok = None

init python:
    def rw_apl_semana(n, rota="saude"):
        store.chosen_job = rota
        im_iniciar(n)
        store.agenda_semana_atual = n

    def rw_apl_tem(app):
        """O aplicativo está no (celular, notebook)?"""
        return tuple(app in rw_apps(ap, cel_rota(), cel_semana()) for ap in ("celular", "notebook"))

    def rw_apl_dados(app):
        """(aviso já lido, o dado da partida que o aplicativo mostra)"""
        proprio = {
            "vagas": lambda: chosen_job,
            "tocador": lambda: rw_player_selected,
            "wiki": lambda: list(wiki_feito),
            "copa": lambda: copa_estado()["politica"],
            "joice": lambda: favor_historia_valor("pagina_joice", "permissao", None),
            "contas": lambda: contas_folha("copia")["v"][2],
            "portal": lambda: portal_senha,
        }[app]()
        return any(k[0] == app for k in rw_apps_lidos), proprio

    def rw_apl_estraga(app):
        """Troca tudo o que o carregamento precisa devolver."""
        antes = rw_apl_dados(app)
        store.rw_apps_lidos, store.favores_dados, store.wiki_feito = set(), {}, ["dono"]
        store.chosen_job, store.rw_player_selected, store.portal_senha = "saude", None, None
        depois = rw_apl_dados(app)
        assert antes[0] != depois[0] and antes[1] != depois[1], (app, antes, depois)

    def rw_apl_rola(vid):
        """Quanto do texto já passou, de 0 a 1."""
        aj = renpy.get_widget("app_vagas", vid).yadjustment
        return aj.value / float(aj.range) if aj.range else None

    def rw_apl_semana4(arquivo):
        """O ponto da rota em que a semana 4 começa, que não tem label próprio."""
        return next(n.name for n in renpy.game.script.namemap.values() if isinstance(n, renpy.ast.Python)
                    and n.filename.endswith(arquivo) and n.code.source.strip() == "agenda_entrar_semana(4)")

    # Onde o teste clicou e o que tinha foco ali. O SDK clica no canto quando não acha um ponto dentro do alvo.
    rw_apl_cliques = []

    def rw_apl_foco(x, y):
        f = renpy.display.render.focus_at_point(x, y)
        return (getattr(f.widget, "id", None) or type(f.widget).__name__) if f else None

    def rw_apl_espia():
        import renpy.test.testast as ta
        original = getattr(ta.click_mouse, "original", ta.click_mouse)
        def clica(botao, x, y):
            # Só o próximo clique é observado; os das outras suítes seguem sem passar por aqui.
            ta.click_mouse = original
            rw_apl_cliques.append((x, y, rw_apl_foco(x, y)))
            return original(botao, x, y)
        clica.original = original
        ta.click_mouse = clica
        del rw_apl_cliques[:]

    def rw_apl_relata(alvo):
        w = renpy.get_widget("app_joice", alvo)
        caixas = [(f.x, f.y, f.w, f.h) for f in renpy.display.focus.focus_list if f.widget is w]
        renpy.display.log.write("%s", "CLIQUE PERDIDO %s: caixa %s, cliques %s" % (alvo, caixas, rw_apl_cliques))
        return False

    def rw_apl_bordas(obras):
        """Pontos da folha virada, inclusive os cantos, em que o clique não cai nela."""
        import math
        fora = []
        for oid in obras:
            w = renpy.get_widget("app_joice", "pagina_obra_" + oid)
            f = next((f for f in renpy.display.focus.focus_list if f.widget is w), None)
            if f is None:
                fora.append((oid, "sem foco", repr(w), [getattr(g.widget, "id", None) or repr(g.widget) for g in renpy.display.focus.focus_list][:14]))
                continue
            giro, larg, alta = rw_apl_folha(oid)
            # O Ren'Py encosta a caixa da folha virada em (0, fita) dentro do botão.
            a, fita = math.radians(giro), 14 if larg > 100 else 8
            cx = f.x + (larg * math.cos(a) + alta * abs(math.sin(a))) / 2
            cy = f.y + fita + (larg * abs(math.sin(a)) + alta * math.cos(a)) / 2
            for px, py in ((-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1)):
                dx, dy = px * (larg / 2.0 - 3), py * (alta / 2.0 - 3)
                x, y = cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)
                # No celular, o que está fora da parte visível da rolagem fica para a outra conferência.
                if store.rw_apl_app[1] == "celular" and not 356 <= y <= 1036:
                    continue
                achado = renpy.display.render.focus_at_point(int(x), int(y))
                if achado is None or achado.widget is not w:
                    fora.append((oid, px, py, int(x), int(y), rw_apl_foco(int(x), int(y))))
        if fora:
            renpy.display.log.write("%s", "FORA DA FOLHA %r" % fora)
        return fora

    def rw_apl_folha(oid):
        """(giro, largura, altura) da folha como a tela a desenha."""
        mesa = joice_mesa()
        if store.rw_apl_app[1] == "notebook":
            m = next(m for m in mesa if m[0] == oid)
            larg, giro = m[3] * 13 // 12, m[4]
        else:
            i = [m[0] for m in mesa[1:]].index(oid)
            larg, giro = 88 - (i % 3) * 6, (-2, 2, -1.5, 3)[i % 4]
        borda = 9 if larg > 100 else 6
        return giro, larg, joice_altura(oid, larg - 2 * borda) + 2 * borda + 3

init 998 python in rw_apl_recusa:
    # Anda pela cena e recusa o convite quando ele aparece.
    import store
    from store import renpy
    ativo = False
    NAO = ("Recusar este favor", "Não consigo assumir esse trabalho.")

    def passo():
        if not ativo or renpy.context()._menu or store._last_say_what == "Depois da cena.":
            return
        menu = renpy.get_screen("choice")
        if menu:
            itens = [i for i in menu.scope.get("items", ()) if i.action is not None]
            if itens:
                renpy.end_interaction(next((i for i in itens if str(i.caption) in NAO), itens[0]).action())
        elif renpy.get_screen("say"):
            renpy.end_interaction(True)

    store.config.periodic_callbacks.append(passo)


testsuite evo_aplicativos:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
            renpy.set_physical_size((1920, 1080))
            _preferences.text_cps = 0
            _preferences.transitions = 0
            persistent.texto_maior = False
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ favores_dados = {}
        $ favores_aceitos = {}
        $ favores_itens = {}
        run Jump("rw_apl_parada")
        pause until "Parada dos aplicativos."

    after testcase:
        $ persistent.texto_maior = False
        $ rw_fh_piloto.desligar()
        $ rw_apl_recusa.ativo = False
        $ autopiloto.desligar()

    # Aceitar o favor põe o aplicativo no aparelho; recusar deixa tudo como estava.
    testcase cena_do_favor_apresenta:
        parameter caso = [("copa", "copa_aterro", "combinar", 3), ("joice", "pagina_joice", "preparar", 3), ("contas", "conta_sopa", "preparar", 4)]
        parameter aceita = [True, False]
        $ rw_apl_id, rw_apl_favor, rw_apl_etapa, rw_apl_n = caso
        python:
            rw_apps_repor()
            for cid in AMIGOS_DATA:
                setattr(store, "contato_" + cid, True)
            rw_apl_semana(rw_apl_n)
            joice_conhecida, joice_entrada_semana = True, 1
            im_local = FAVORES_ETAPA_POI[rw_apl_favor][rw_apl_etapa]
            im_mostrar_local({"poi": im_local})
        assert eval rw_apl_tem(rw_apl_id) == (False, False)
        if eval aceita:
            $ rw_fh_piloto.ligar(0)
        else:
            $ rw_apl_recusa.ativo = True
        run Call("rw_apl_cena", FAVORES_HISTORIAS[rw_apl_favor]["label"], rw_apl_etapa)
        pause until eval (_last_say_what or "") == "Depois da cena." timeout 60
        assert eval rw_apl_ok is aceita and favor_aceito(rw_apl_favor) is aceita
        assert eval rw_apl_tem(rw_apl_id) == (aceita, aceita)
        assert eval ((rw_apl_id, "novo") in rw_apps_avisos(cel_rota(), cel_semana())["avisos"]) is aceita
        assert eval (rw_apl_id in cel_apps()) is aceita

    # O portal é da faculdade: chega com a semana 4 nas três rotas, com ou sem a prova.
    testcase portal_chega_na_semana_4:
        parameter rota = [("saude", "script.rpy"), ("startup", "rota_startup.rpy"), ("corporativo", "rota_corporativo.rpy")]
        parameter aceita = [True, False]
        python:
            rw_apps_repor()
            chosen_job = rota[0]
            im_iniciar(3)
            agenda_semana_atual = 3
            im_local = "campus_sala"
            im_mostrar_local({"poi": im_local})
        if eval aceita:
            $ rw_fh_piloto.ligar(0)
        else:
            $ rw_apl_recusa.ativo = True
        run Call("rw_apl_cena", "favor_historia_prova", "preparar")
        pause until eval (_last_say_what or "") == "Depois da cena." timeout 60
        $ rw_fh_piloto.desligar()
        $ rw_apl_recusa.ativo = False
        assert eval favor_aceito("prova") is aceita and rw_apl_tem("portal") == (False, False)
        $ im_semana_atual = 0
        run Function(renpy.jump, rw_apl_semana4(rota[1]))
        pause until eval agenda_semana_atual == 4 and renpy.get_screen("say")
        assert eval cel_rota() == rota[0] and rw_apl_tem("portal") == (True, True)
        assert eval ("portal", "novo") in rw_apps_avisos(cel_rota(), 4)["avisos"] and "portal" in cel_apps()

    # Quem pede o registro vê a página da Valéria na semana 2. Quem só anota encontra a wiki com a decisão da 3.
    testcase wiki_chega_conforme_a_escolha:
        parameter escolha = ["Vamos registrar isso no wiki agora", "Anoto e sigo.", "Me conta como essa regra"]
        $ rw_apl_pediu = escolha.startswith("Vamos")
        python:
            rw_apps_repor()
            rw_apl_semana(2, "corporativo")
            # A co_04 abre a semana 2, antes de qualquer tempo livre dela.
            im_semana_atual, im_feitas = 0, {}
        assert eval cel_semana() == 2 and rw_apl_tem("wiki") == (False, False)
        $ autopiloto.ligar("corporativo", "primeira", forcar=(escolha,), mapa="pular")
        run Call("rw_apl_cena", "co_04_preparacao")
        pause until eval (_last_say_what or "") == "Depois da cena." timeout 90
        assert eval co_reg_legado and app_semana() == 2
        assert eval any(escolha in str(e) for e in autopiloto.ap.escolhas)
        assert eval rw_apl_tem("wiki") == (rw_apl_pediu, rw_apl_pediu) and wiki_paginas() == (["trg"] if rw_apl_pediu else [])
        $ agenda_semana_atual = 3
        $ autopiloto.ligar("corporativo", "primeira", mapa="pular")
        run Call("rw_apl_cena", "co_11_inspecao")
        pause until eval (_last_say_what or "") == "Depois da cena." and co_reg_inspecao timeout 90
        assert eval app_semana() == 3
        assert eval rw_apl_tem("wiki") == (True, True) and wiki_paginas() == ["trg"]
        assert eval rw_apps_eventos["wiki_central"] == (2 if rw_apl_pediu else 3)
        assert eval any("Valéria" in h[1] for h in wiki_historico("trg")) is rw_apl_pediu

    # O caminho de quem joga: antes da semana o ícone não existe; depois ele chega com aviso, abre e volta para o início.
    testcase abre_pelo_icone_do_celular:
        parameter caso = [("vagas", None, 1, "startup"), ("tocador", "primeiro_favor", 1, "startup"), ("wiki", "wiki_central", 2, "corporativo"), ("copa", "combinar_copa", 3, "saude"), ("joice", "pagina_joice", 3, "saude"), ("contas", "conta_sopa", 4, "startup"), ("portal", "portal_aluno", 4, "corporativo")]
        parameter maior = [False, True]
        $ rw_apl_id, rw_apl_evento, rw_apl_n, rw_apl_rota = caso
        python:
            rw_apps_repor()
            persistent.texto_maior = maior
            joice_conhecida = True
            cel_avisos_vistos = set()
            rw_apl_semana(max(1, rw_apl_n - 1), rw_apl_rota)
        if eval rw_apl_evento:
            run Call("celular_abrir")
            pause until screen "celular_inicio"
            assert eval rw_apl_id not in cel_apps()
            click id "celular_guardar"
            pause until not screen "celular_inicio"
            $ rw_apl_semana(rw_apl_n, rw_apl_rota)
            $ rw_app_apresentar(rw_apl_evento, rw_apl_rota, rw_apl_n)
        run Call("celular_abrir")
        pause until screen "celular_inicio"
        if eval rw_apl_evento:
            assert eval any(a["app"] == rw_apl_id and a["novo"] for a in cel_novidades())
            screenshot rw_insp.cap("inicio_" + rw_apl_id, maior)
        if eval maior and cel_apps()[rw_apl_id] in cel_vagas_da_pagina(1):
            click id "celular_pagina_2"
            pause 0.2
        click id ("celular_app_" + rw_apl_id)
        pause until eval renpy.get_screen("app_" + rw_apl_id)
        pause 0.2
        screenshot rw_insp.cap("moldura_" + rw_apl_id, maior)
        assert eval not any(a["app"] == rw_apl_id for a in cel_avisos())
        click id "celular_voltar"
        pause until screen "celular_inicio"
        assert eval not renpy.get_screen("app_" + rw_apl_id)
        click id "celular_guardar"
        pause until not screen "celular_inicio"

    # O caminho inteiro nos sete: abrir pelo ícone, mexer, salvar, carregar, fechar e voltar à fala de antes.
    testcase sete_salvam_carregam_e_voltam_uma_fala:
        parameter caso = [("vagas", None, 1, "startup", "vagas_ler_corporativo"), ("tocador", "primeiro_favor", 5, "startup", "tocador_faixa_joice_media"), ("wiki", "wiki_central", 3, "corporativo", "wiki_aba_hist"), ("copa", "combinar_copa", 3, "saude", "copa_app_rodadas"), ("joice", "pagina_joice", 3, "saude", "joice_aba_pode"), ("contas", "conta_sopa", 4, "startup", "contas_aba_copia"), ("portal", "portal_aluno", 8, "corporativo", "portal_pag_senha")]
        $ rw_apl_id, rw_apl_evento, rw_apl_n, rw_apl_rota, rw_apl_toque = caso
        # As trocas de um bloco python só chegam à partida quando ele acaba; por isso vêm antes.
        $ rw_apps_lidos, rw_apps_recados, cel_avisos_vistos = set(), {}, set()
        $ joice_conhecida, atelie_pecas = True, []
        $ wiki_feito, co_reg_inspecao, mentoria_passos = [], True, {}
        $ portal_senha, rede_convite = None, "contado"
        $ rw_player_owned, rw_player_found = True, ["joice_calma", "joice_media"]
        python:
            rw_apps_repor()
            rw_apl_semana(rw_apl_n, rw_apl_rota)
            if rw_apl_evento:
                rw_app_apresentar(rw_apl_evento, rw_apl_rota, rw_apl_n)
            else:
                rw_app_avisar("vagas", "aceita", rw_apl_rota, rw_apl_n)
            rw_player_select("joice_calma")
            if rw_apl_id == "copa":
                favor_iniciar("copa_aterro")
                copa_alterar("politica", "ordem_completos")
            elif rw_apl_id == "joice":
                favor_iniciar("pagina_joice")
                favor_retornar("pagina_joice", "preparar")
                favor_escolher("pagina_joice", "permissao", "usos")
            elif rw_apl_id == "contas":
                favor_iniciar("conta_sopa")
                favor_retornar("conta_sopa", "preparar")
        advance until "Depois da parada."
        python hide:
            renpy._rw_apl_antes = rw_apl_dados(rw_apl_id)
        assert eval not renpy._rw_apl_antes[0]
        run Call("celular_abrir")
        pause until screen "celular_inicio"
        click id ("celular_app_" + rw_apl_id)
        pause until eval renpy.get_screen("app_" + rw_apl_id)
        pause 0.2
        click id rw_apl_toque
        pause 0.1
        # A planilha no toque é mais alta. Basta alcançar o botão que abre o teclado.
        if eval rw_apl_id == "contas":
            click id "contas_B4"
            pause 0.1
            if eval renpy.variant("touch"):
                scroll amount 20 id "contas_rolagem"
                pause 0.1
            click id "contas_abrir_teclado"
            pause 0.1
            click id "contas_tecla_6"
            click id "contas_tecla_5"
            click id "contas_lancar"
        elif eval rw_apl_id == "portal":
            click id "portal_trocar"
            pause 0.1
            click id "portal_senha_frase"
        pause 0.1
        python hide:
            renpy._rw_apl_depois = rw_apl_dados(rw_apl_id)
        assert eval renpy._rw_apl_depois[0] and renpy._rw_apl_depois[1] == {"tocador": "joice_media", "contas": "65", "portal": "frase"}.get(rw_apl_id, renpy._rw_apl_antes[1])
        run FileSave("evo_sete", confirm=False)
        run [Function(rw_apl_estraga, rw_apl_id), FileLoad("evo_sete", confirm=False)]
        pause until eval rw_apl_dados(rw_apl_id) == renpy._rw_apl_depois and renpy.get_screen("app_" + rw_apl_id)
        pause 0.2
        screenshot rw_insp.cap("sete_carregou_" + rw_apl_id)
        click id "celular_voltar"
        pause until screen "celular_inicio"
        assert eval not renpy.get_screen("app_" + rw_apl_id)
        click id "celular_guardar"
        pause until "Parada dos aplicativos."
        assert eval rw_apl_dados(rw_apl_id) == renpy._rw_apl_depois
        run Rollback() until "Depois da parada."
        assert eval not renpy.get_screen("celular_inicio") and not renpy.get_screen("app_" + rw_apl_id)
        assert eval rw_apl_dados(rw_apl_id) == renpy._rw_apl_antes
        run FileDelete("evo_sete", confirm=False)

    testcase copa_no_celular:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_apl_semana(3)
        $ favor_iniciar("copa_aterro")
        $ copa_alterar("politica", "ordem_completos")
        $ copa_alterar("botao", "Enviar pedido")
        $ rw_apl_app = ("copa", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        $ rw_apl_antes = copa_estado()
        click id "copa_app_pedir"
        pause 0.1
        assert "Pedido recebido"
        screenshot rw_insp.cap("copa_celular_s3", maior)
        click id "copa_app_rodadas"
        assert "Ainda sem tabela"
        assert eval copa_estado() == rw_apl_antes
        keysym "K_ESCAPE"
        pause until not screen "app_copa"

        # Quem não foi à conferência encontra a tabela que os três publicaram.
        $ rw_apl_semana(6)
        $ rw_apl_app = ("copa", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        assert "Segunda rodada no sábado"
        click id "celular_voltar"
        pause until not screen "app_copa"

        python:
            _rw_s = copa_estado()
            _rw_s.update(publica=1)
            copa_gravar(_rw_s)
            copa_preparar_revisao()
        $ rw_apl_app = ("copa", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        assert "Só a organização vê"
        assert "sem resposta"
        screenshot rw_insp.cap("copa_celular_s6_antes", maior)
        keysym "K_ESCAPE"
        pause until not screen "app_copa"
        python:
            copa_confirmar_recebimento("D", "Renato")
            copa_alterar("formato", "comparacao_curta")
            assert copa_publicar(2, "teste")
        $ rw_apl_app = ("copa", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        assert "A rodada começa às 16h"
        screenshot rw_insp.cap("copa_celular_s6", maior)
        if eval maior:
            scroll amount 20 id "copa_app_rolagem"
            pause 0.1
        click id "copa_app_velha"
        pause 0.1
        assert "Esta tabela foi substituída"
        screenshot rw_insp.cap("copa_celular_s6_velha", maior)
        click id "copa_app_rodadas"
        pause 0.1
        screenshot rw_insp.cap("copa_celular_rodadas", maior)
        click id "copa_app_regras"
        pause 0.1
        screenshot rw_insp.cap("copa_celular_regras", maior)
        keysym "K_ESCAPE"
        pause until not screen "app_copa"
        $ rw_apl_semana(8)
        $ rw_apl_app = ("copa", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        assert "As três rodadas terminaram"
        screenshot rw_insp.cap("copa_celular_s8", maior)

    testcase copa_no_notebook:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_apl_semana(3)
        $ favor_iniciar("copa_aterro")
        $ copa_alterar("politica", "janela_sorteio")
        $ rw_apl_app = ("copa", "notebook")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        click id "copa_app_adultos_4"
        pause 0.1
        assert "Falta gente. Fica pendente e não ocupa vaga. Eu aviso o que falta."
        click id "copa_app_adultos_6"
        click id "copa_app_quinto"
        pause 0.1
        assert "Está completo. Entra no sorteio com os outros quando o prazo fechar."
        screenshot rw_insp.cap("copa_notebook_s3", maior)
        keysym "K_ESCAPE"
        pause until not screen "app_copa"

        # A conferência começou e ficou guardada: o segundo jogo anda de verdade.
        $ rw_apl_semana(4)
        $ copa_testar("cinco")
        $ rw_apl_app = ("copa", "notebook")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        assert "Os dois jogos estão na mesma hora, e o campo é um só."
        screenshot rw_insp.cap("copa_notebook_s4", maior)
        click id "copa_app_hora_900"
        pause 0.1
        assert "Aí já passou da nossa reserva. Ela vai das 14h às 15h."
        click id "copa_app_hora_870"
        pause 0.1
        assert eval copa_estado()["segundo_horario"] == 870 and copa_estado()["publica"] == 0
        keysym "K_ESCAPE"
        pause until not screen "app_copa"

        $ rw_apl_semana(6)
        python:
            _rw_s = copa_estado()
            _rw_s.update(publica=1)
            copa_gravar(_rw_s)
            copa_preparar_revisao()
        $ rw_apl_app = ("copa", "notebook")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        # A mesa abre na proposta do Tomás. Com hora que não cabe, o Renato não liga.
        assert eval copa_regua(2) == [960, 990] and copa_faltam() == ["D"]
        click id "copa_app_jogo_0"
        click id "copa_app_hora_840"
        pause 0.1
        assert "Cabe um. Falta mudar o outro jogo também."
        assert not id "copa_app_ligar"
        screenshot rw_insp.cap("copa_notebook_s6", maior)
        # A ordem trocada cabe, mas ninguém confirmou essa: as quatro confirmações caem.
        click id "copa_app_hora_990"
        click id "copa_app_jogo_1"
        click id "copa_app_hora_960"
        pause 0.1
        assert eval copa_faltam() == ["A", "B", "C", "D"]
        click id "copa_app_ligar"
        click id "copa_app_comparacao_curta"
        pause 0.1
        assert eval copa_regua(2) == [990, 960] and copa_estado()["recebimentos"]["D"] == "Renato"
        assert eval copa_estado()["formato"] == "comparacao_curta" and copa_estado()["publica"] == 1
        assert eval not copa_impedimentos(2)
        screenshot rw_insp.cap("copa_notebook_s6_pronto", maior)
        keysym "K_ESCAPE"
        pause until not screen "app_copa"
        $ rw_apl_semana(7)
        $ rw_apl_app = ("copa", "notebook")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        assert not id "copa_app_ligar"
        screenshot rw_insp.cap("copa_notebook_s7", maior)

    # O que a pessoa montou no notebook é o que a cena publica. O que não cabe não sai, e a página diz por quê.
    testcase copa_a_cena_publica_a_tabela_da_mesa:
        parameter tabela = [(960, 990), (990, 960), (840, 990), (960, 960)]
        $ rw_apl_cabe = set(tabela) == {960, 990}
        python:
            for cid in ("copa_tomas", "copa_danilo", "copa_renato"):
                setattr(store, "contato_" + cid, True)
                contacts.add(cid)
            rw_apl_semana(4)
            favor_iniciar("copa_aterro")
            favor_retornar("copa_aterro", "combinar")
            copa_alterar("politica", "ordem_completos")
            copa_alterar("botao", "Enviar pedido")
            copa_ajudar_testes()
            copa_horario(870, "Tomás")
            copa_publicar(1, "organização")
            favor_retornar("copa_aterro", "conferir")
            rw_apl_semana(6)
            im_local = "copa_mesa"
            copa_preparar_revisao()
            copa_regua_poe(2, 0, tabela[0])
            copa_regua_poe(2, 1, tabela[1])
            if rw_apl_cabe:
                copa_confirmar_recebimento("D", "Renato")
            else:
                copa_alterar("esperando", True)
            copa_alterar("formato", "comparacao_curta")
        run Call("rw_apl_cena", "copa_encontro_remarcar")
        advance until screen "copa_site" timeout 60
        if eval rw_apl_cabe:
            assert eval not copa_impedimentos(2)
        else:
            assert eval "Tem jogo fora da reserva do Tomás, que vai das 16h às 17h." in copa_impedimentos(2) or "Os dois jogos estão na mesma hora, e o campo é um só." in copa_impedimentos(2)
            assert not id "copa_recebimento"
            scroll amount 40 id "copa_conteudo"
            pause 0.1
            screenshot rw_insp.cap("copa_cena_nao_publica_%d_%d" % tabela)
        scroll amount 40 id "copa_conteudo"
        pause 0.1
        click id "copa_publicar_v2"
        pause 0.2
        if eval not rw_apl_cabe:
            advance until screen "copa_site"
            assert eval copa_estado()["publica"] == 1
            # "Resolver comigo" volta para a proposta que cabe.
            click id "copa_resolver"
            advance until screen "copa_site"
            assert eval copa_regua(2) == [960, 990] and not copa_impedimentos(2)
            scroll amount 40 id "copa_conteudo"
            pause 0.1
            click id "copa_publicar_v2"
        advance until "Depois da cena." timeout 60
        assert eval copa_estado()["publica"] == 2
        assert eval copa_segunda_rodada() == (list(tabela) if rw_apl_cabe else [960, 990])

    # Inverteu a ordem no notebook e voltou à mesa antes de ligar: os quatro estão pendentes, e tudo segue a ordem nova.
    testcase copa_volta_antes_de_ligar:
        parameter esperando = [False, True]
        python:
            for cid in ("copa_tomas", "copa_danilo", "copa_renato"):
                setattr(store, "contato_" + cid, True)
                contacts.add(cid)
            rw_apl_semana(4)
            favor_iniciar("copa_aterro")
            favor_retornar("copa_aterro", "combinar")
            copa_alterar("politica", "ordem_completos")
            copa_alterar("botao", "Enviar pedido")
            copa_ajudar_testes()
            copa_horario(870, "Tomás")
            copa_publicar(1, "organização")
            favor_retornar("copa_aterro", "conferir")
            rw_apl_semana(6)
            im_local = "copa_mesa"
            copa_preparar_revisao()
            copa_regua_poe(2, 0, 990)
            copa_regua_poe(2, 1, 960)
            copa_alterar("esperando", esperando)
        assert eval copa_faltam() == list("ABCD")
        run Call("rw_apl_cena", "copa_encontro_remarcar")
        advance until screen "copa_site" timeout 60
        python hide:
            renpy._rw_apl_falas = " ".join(h.what for h in _history_list)
        assert eval "Mudou a ordem. Vou confirmar de novo com os quatro." in renpy._rw_apl_falas
        assert eval ("Pronto, falei com os quatro." in renpy._rw_apl_falas) is esperando
        assert eval not any(f in renpy._rw_apl_falas for f in ("Três responderam", "deixou a gente no vácuo", "falei com o Palmeiras"))
        assert eval copa_faltam() == ([] if esperando else list("ABCD"))
        scroll amount 40 id "copa_conteudo"
        pause 0.1
        screenshot rw_insp.cap("copa_avisos_invertida_%s" % esperando)
        assert "Rodada 2 · v1: 14h / 14h30 → v2: 16h30 / 16h"
        assert "Resumo · Rodada 2 · v1: 14h / 14h30 → v2: 16h30 / 16h"
        if eval not esperando:
            click id "copa_recebimento"
            advance until screen "copa_site"
            assert eval any("Falei com os quatro!" in h.what for h in _history_list) and not copa_faltam()
        keysym "K_PAGEDOWN"
        click "Antigo e novo lado a lado; motivo depois"
        pause until eval copa_estado()["formato"] == "comparacao_curta"
        advance until screen "copa_site"
        assert eval any("‘Mudou de duas para quatro e meia’" in h.what for h in _history_list)
        scroll amount 40 id "copa_conteudo"
        pause 0.1
        click id "copa_publicar_v2"
        advance until "Depois da cena." timeout 60
        assert eval copa_estado()["publica"] == 2 and copa_segunda_rodada() == [990, 960]

    testcase copa_salva_carrega_e_volta:
        $ rw_apl_semana(4)
        $ favor_iniciar("copa_aterro")
        $ copa_testar("cinco")
        advance until "Depois da parada."
        $ rw_apl_app = ("copa", "notebook")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        click id "copa_app_hora_870"
        pause 0.1
        run FileSave("evo_aplicativos", confirm=False)
        click id "copa_app_hora_900"
        pause 0.1
        assert eval copa_estado()["segundo_horario"] == 900
        run FileLoad("evo_aplicativos", confirm=False)
        pause until eval copa_estado()["segundo_horario"] == 870
        run FileDelete("evo_aplicativos", confirm=False)

    testcase contas_no_celular_lanca_valor:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_apl_semana(4)
        $ favor_iniciar("conta_sopa")
        $ favor_retornar("conta_sopa", "preparar")
        $ rw_apl_app = ("contas", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_contas"
        assert eval contas_brl(contas_total(contas_folha("vale"))) == "480" and contas_cada(contas_folha("vale")) == "60"
        screenshot rw_insp.cap("contas_celular_s4", maior)
        click id "contas_aba_copia"
        pause 0.1
        assert eval contas_total(contas_folha("copia")) == 40000
        # O celular lança valor e não oferece nenhuma ferramenta de fórmula.
        assert not id "contas_ate_5"
        assert not id "contas_trava"
        click id "contas_B4"
        pause 0.1
        if eval maior or renpy.variant("touch"):
            scroll amount 20 id "contas_rolagem"
            pause 0.1
        click id "contas_abrir_teclado"
        pause 0.1
        if eval renpy.variant("touch"):
            screenshot rw_insp.cap("contas_celular_ao_abrir", maior)
            $ rw_contas_ajuste = renpy.get_widget("app_contas", "contas_rolagem").yadjustment
            assert eval rw_contas_ajuste.value == rw_contas_ajuste.range
        elif eval maior:
            scroll amount 20 id "contas_rolagem"
            pause 0.1
        click id "contas_tecla_6"
        click id "contas_tecla_0"
        click id "contas_tecla_reais"
        pause 0.1
        screenshot rw_insp.cap("contas_celular_teclado", maior)
        click id "contas_lancar"
        pause 0.1
        assert eval contas_folha("copia")["v"][2] == "60 reais" and contas_total(contas_folha("copia")) == 34000
        assert eval contas_folha("vale")["v"][2] == "60"
        screenshot rw_insp.cap("contas_celular_reais", maior)
        keysym "K_ESCAPE"
        pause until not screen "app_contas"

        # Na semana seguinte, o Rafa lança por extenso e a conta que vale cai.
        $ rw_apl_semana(5)
        $ rw_apl_app = ("contas", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_contas"
        assert eval contas_cada(contas_folha("vale")) == "52,50"
        screenshot rw_insp.cap("contas_celular_s5", maior)
        keysym "K_ESCAPE"
        pause until not screen "app_contas"
        $ favor_retornar("conta_sopa", "retorno")
        $ rw_apl_semana(6)
        $ favor_retornar("conta_sopa", "continuidade")
        $ rw_apl_app = ("contas", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_contas"
        assert "Avisou até terça, não paga aquele mês."
        screenshot rw_insp.cap("contas_celular_leia", maior)
        click id "contas_aba_vale"
        pause 0.1
        assert eval contas_folha("vale")["trava"] and contas_quantas(contas_folha("vale")) == 4
        # "Contas somadas" e a conta que falta cabem na coluna.
        $ favor_escolher("conta_sopa", "copia", {"v": ("", "80", "60", "80", ""), "ate": 6, "trava": True, "cima": True})
        click id "contas_aba_copia"
        pause 0.1
        screenshot rw_insp.cap("contas_celular_falta", maior)
        keysym "K_ESCAPE"
        pause until not screen "app_contas"

    testcase contas_no_notebook_mexe_na_formula:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_apl_semana(4)
        $ favor_iniciar("conta_sopa")
        $ favor_retornar("conta_sopa", "preparar")
        $ rw_apl_app = ("contas", "notebook")
        run Call("rw_apl_tela")
        pause until screen "app_contas"
        assert not id "contas_ate_5"
        click id "contas_ir_copia"
        pause 0.1
        assert "A planilha diz 400 e 50."
        screenshot rw_insp.cap("contas_notebook_erro", maior)
        click id "contas_B10"
        pause 0.1
        click id "contas_cima"
        pause 0.1
        assert eval contas_cada(contas_folha("copia")) == "60" and contas_total(contas_folha("copia")) == 40000
        click id "contas_cima"
        click id "contas_B9"
        pause 0.1
        # A regra de terça só existe depois da visita em que eles combinam.
        assert not id "contas_regra"
        click id "contas_B7"
        click id "contas_ate_6"
        pause 0.1
        assert "✓ A planilha bate com o papel."
        click id "contas_trava"
        click id "contas_B4"
        pause 0.1
        click id "contas_tecla_6"
        click id "contas_tecla_0"
        click id "contas_tecla_reais"
        click id "contas_lancar"
        pause 0.1
        assert "Recusado: em B4 só entra número."
        assert eval contas_folha("copia")["v"][2] == "60"
        screenshot rw_insp.cap("contas_notebook_trava", maior)
        # Sem a trava, a palavra entra e a soma pula a linha.
        click id "contas_trava"
        click id "contas_tecla_6"
        click id "contas_tecla_0"
        click id "contas_tecla_reais"
        click id "contas_lancar"
        pause 0.1
        assert eval contas_total(contas_folha("copia")) == 42000
        screenshot rw_insp.cap("contas_notebook_reais", maior)
        $ rw_apl_semana(6)
        $ favor_retornar("conta_sopa", "retorno")
        $ favor_retornar("conta_sopa", "continuidade")
        keysym "K_ESCAPE"
        pause until not screen "app_contas"
        $ rw_apl_app = ("contas", "notebook")
        run Call("rw_apl_tela")
        pause until screen "app_contas"
        screenshot rw_insp.cap("contas_notebook_leia", maior)
        click id "contas_aba_copia"
        click id "contas_B9"
        pause 0.1
        assert id "contas_regra"
        # O valor que não cabe é recusado com o motivo, e o maior que cabe não encolhe a letra.
        click id "contas_trava"
        click id "contas_B2"
        python:
            contas_lanca("B2", "999999999999")
            renpy.restart_interaction()
        pause 0.1
        assert "Não coube: o valor vai até 99999,99, com até dois números depois da vírgula."
        python:
            contas_lanca("B2", "99999,99")
            renpy.restart_interaction()
        pause 0.1
        screenshot rw_insp.cap("contas_notebook_limite", maior)

    testcase contas_salva_carrega_e_volta:
        $ rw_apl_semana(4)
        $ favor_iniciar("conta_sopa")
        $ favor_retornar("conta_sopa", "preparar")
        advance until "Depois da parada."
        $ rw_apl_app = ("contas", "notebook")
        run Call("rw_apl_tela")
        pause until screen "app_contas"
        click id "contas_aba_copia"
        click id "contas_ate_6"
        pause 0.1
        run FileSave("evo_contas", confirm=False)
        click id "contas_ate_4"
        pause 0.1
        assert eval contas_folha("copia")["ate"] == 4
        run FileLoad("evo_contas", confirm=False)
        pause until eval contas_folha("copia")["ate"] == 6
        run FileDelete("evo_contas", confirm=False)

    testcase portal_do_aluno:
        parameter caso = [("celular", False), ("celular", True), ("notebook", False), ("notebook", True)]
        $ rw_apl_onde, rw_apl_maior = caso
        $ persistent.texto_maior = rw_apl_maior
        $ momentos_vistos = []
        $ rede_convite = None
        $ rw_apl_semana(4)
        $ rw_apl_app = ("portal", rw_apl_onde)
        run Call("rw_apl_tela")
        pause until screen "app_portal"
        assert "Projeto e Sociedade"
        click id "portal_aula_aberta"
        pause 0.1
        screenshot rw_insp.cap("portal_aulas_" + rw_apl_onde, rw_apl_maior)
        # Antes do cartaz e do roubo, o portal não fala deles.
        assert eval [a[0] for a in portal_avisos()] == ["prova"]
        click id "portal_conferir"
        pause 0.1
        assert not "O cartaz do mural"
        keysym "K_ESCAPE"
        pause until not screen "app_portal"
        $ momento_marcar("aviso")
        $ rede_convite = "contado"
        $ rw_apl_semana(8)
        $ rw_apl_app = ("portal", rw_apl_onde)
        run Call("rw_apl_tela")
        pause until screen "app_portal"
        assert "Senhas roubadas: troque a sua"
        screenshot rw_insp.cap("portal_roubo_" + rw_apl_onde, rw_apl_maior)
        click id "portal_conferir"
        pause 0.1
        assert "O cartaz do mural"
        screenshot rw_insp.cap("portal_endereco_" + rw_apl_onde, rw_apl_maior)
        click id "portal_pag_cadastro"
        pause 0.1
        screenshot rw_insp.cap("portal_cadastro_" + rw_apl_onde, rw_apl_maior)
        click id "portal_pag_senha"
        pause 0.1
        click id "portal_trocar"
        pause 0.1
        if eval renpy.variant("touch"):
            # Um botão parcialmente escondido ainda aceita o clique do executor.
            assert eval all(any(f.widget is renpy.get_widget("app_portal", "portal_senha_" + s[0]) and f.h >= 112 for f in renpy.display.focus.focus_list) for s in PORTAL_SENHAS)
        click id "portal_senha_igual"
        pause 0.1
        assert eval portal_senha is None
        screenshot rw_insp.cap("portal_senha_" + rw_apl_onde, rw_apl_maior)
        click id "portal_senha_frase"
        pause 0.1
        assert eval portal_senha == "frase" and not portal_chave
        keysym "K_ESCAPE"
        pause until not screen "app_portal"

    # Salvar e carregar com o aplicativo aberto devolve a mesma partida e a mesma tela.
    testcase portal_e_wiki_salvam_e_carregam:
        parameter caso = [("portal", "celular"), ("portal", "notebook"), ("wiki", "celular"), ("wiki", "notebook")]
        $ rw_apl_semana(8, "corporativo")
        $ rede_convite = "contado"
        $ portal_senha = None
        $ wiki_feito = []
        $ mentoria_passos = {}
        $ rw_apps_eventos = {"wiki_central": 2, "portal_aluno": 4}
        $ co_reg_inspecao = True
        advance until "Depois da parada."
        $ rw_apl_app = caso
        run Call("rw_apl_tela")
        pause until screen ("app_" + caso[0])
        if eval caso[0] == "portal":
            run Function(ui_manter_tela, portal_trocar, "frase")
        else:
            run Function(ui_manter_tela, wiki_completa, "data")
        pause 0.1
        run FileSave("evo_aberto", confirm=False)
        $ portal_senha = None
        $ wiki_feito = []
        run FileLoad("evo_aberto", confirm=False)
        pause until screen ("app_" + caso[0])
        assert eval (portal_senha, wiki_feito) == (("frase", []) if caso[0] == "portal" else (None, ["data"]))
        if eval caso[0] == "portal":
            click id "portal_pag_senha"
            pause 0.1
            assert eval portal_roubo()
        else:
            click id "wiki_aba_hist"
            pause 0.1
            assert eval wiki_historico("trg")[0][0] == "semana 6"
        keysym "K_ESCAPE"
        pause until not screen ("app_" + caso[0])
        run FileDelete("evo_aberto", confirm=False)

    testcase joice_nas_quatro_fases:
        parameter caso = [("celular", False), ("celular", True), ("notebook", False), ("notebook", True)]
        $ rw_apl_onde, rw_apl_maior = caso
        $ persistent.texto_maior = rw_apl_maior
        $ atelie_pecas = []
        $ rw_apl_semana(3)
        $ favor_iniciar("pagina_joice")
        $ favor_retornar("pagina_joice", "preparar")
        $ favor_escolher("pagina_joice", "permissao", "usos")
        $ rw_apl_app = ("joice", rw_apl_onde)
        run Call("rw_apl_tela")
        pause until screen "app_joice"
        assert eval len(joice_mesa()) == 3 and joice_descricao("bruxa_lua") == "Ainda sem descrição."
        screenshot rw_insp.cap("joice_s3_" + rw_apl_onde, rw_apl_maior)
        assert eval pagina_titulo() == "Página sem título"
        keysym "K_ESCAPE"
        pause until not screen "app_joice"
        $ favor_escolher("pagina_joice", "titulo", "claro")
        python:
            for etapa in ("catalogo", "cor", "bilhetes", "painel", "robo", "continuidade"):
                rw_apl_semana(8)
                favor_retornar("pagina_joice", etapa)
        $ rw_apl_app = ("joice", rw_apl_onde)
        run Call("rw_apl_tela")
        pause until screen "app_joice"
        assert eval len(joice_mesa()) == 9
        screenshot rw_insp.cap("joice_s8_" + rw_apl_onde, rw_apl_maior)
        if eval rw_apl_onde == "notebook":
            assert eval rw_apl_bordas([m[0] for m in joice_mesa()]) == []
        else:
            # No celular, a primeira folha da mesa é a que está aberta em cima, sem botão.
            scroll amount 20 id "joice_rolagem"
            pause 0.1
            assert eval rw_apl_bordas([m[0] for m in joice_mesa()[1:]]) == []
        $ rw_apl_espia()
        click id "pagina_obra_girassol"
        pause 0.1
        assert eval renpy.get_screen("app_joice").scope["ob"] == "girassol" or rw_apl_relata("pagina_obra_girassol")
        click id "joice_copiar"
        pause 0.1
        assert id "joice_copiado"
        screenshot rw_insp.cap("joice_perto_" + rw_apl_onde, rw_apl_maior)
        if eval rw_apl_onde == "celular":
            click id "joice_aba_pode"
            pause 0.1
            assert "Me pergunte antes."
            screenshot rw_insp.cap("joice_pode_" + rw_apl_onde, rw_apl_maior)
        keysym "K_ESCAPE"
        pause until not screen "app_joice"

    testcase tocador_por_musica:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_apl_semana(5)
        $ rw_player_found = []
        $ rw_player_owned = False
        $ rw_apl_app = ("tocador", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_tocador"
        screenshot rw_insp.cap("tocador_antes", maior)
        keysym "K_ESCAPE"
        pause until not screen "app_tocador"
        assert eval "tocador" not in rw_apps("celular", cel_rota(), cel_semana())
        $ favores_dados = {"prova": {"concluido": True}}
        $ rw_player_receive()
        assert eval rw_player_owned and "tocador" in rw_apps("celular", cel_rota(), cel_semana())
        $ favores_dados = {}
        $ rw_player_found = ["joice_calma", "joice_media", "jogador_calma", "emily_media", "favor_campeonato", "onibus"]
        assert eval [j[2] for j in tocador_jeitos("Linha e agulha")] == [True, True, False]
        assert eval tocador_listas() == (["Linha e agulha", "Tempo de escuta"], ["A janela", "Um campo, quatro times", "Pela janela"])
        assert eval tocador_de("favor_campeonato") == ("Um campo, quatro times", "média")
        $ rw_player_select("joice_calma")
        $ rw_apl_app = ("tocador", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_tocador"
        # Enquanto o canal não confirma o começo, a linha espera; depois, toca. Nunca diz o contrário do rodapé.
        assert eval all((tocador_som(k) == "tocando") == (rw_player_inicio_confirmado() == RW_AUDIO_ASSETS["music"][k]) for k in rw_player_faixas())
        screenshot rw_insp.cap("tocador_lista", maior)
        click id "tocador_faixa_joice_media"
        pause 0.1
        assert eval rw_player_selected == "joice_media"
        assert not id "tocador_faixa_joice_agitada"
        click id "tocador_agora"
        pause 0.1
        screenshot rw_insp.cap("tocador_capa", maior)
        click id "tocador_proxima"
        pause 0.1
        assert eval rw_player_selected == "jogador_calma"
        click id "tocador_trilha"
        pause 0.1
        assert eval rw_player_selected is None
        keysym "K_ESCAPE"
        pause until not screen "app_tocador"

    testcase vagas_so_para_reler:
        parameter caso = [("celular", False), ("celular", True), ("notebook", False), ("notebook", True)]
        $ rw_apl_onde, rw_apl_maior = caso
        $ persistent.texto_maior = rw_apl_maior
        $ persistent.rw_finais = {"carreira": [], "vida": [], "rotas": {}, "faixas": {"saude": "B"}}
        $ epi_vaga = None
        $ rw_apl_semana(5, "startup")
        $ rw_apl_app = ("vagas", rw_apl_onde)
        run Call("rw_apl_tela")
        pause until screen "app_vagas"
        assert "Estágio com bolsa"
        # T06: a marca é símbolo e texto, só na vaga já vivida.
        assert eval vagas_marca("saude") == "✓ Você já viveu esta" and not vagas_marca("corporativo")
        assert id "vaga_marca_saude"
        assert not id "vaga_marca_corporativo"
        assert not id "portal_candidatar"
        screenshot rw_insp.cap("vagas_meio_" + rw_apl_onde, rw_apl_maior)
        click id "vagas_ler_corporativo"
        pause 0.1
        screenshot rw_insp.cap("vagas_lendo_" + rw_apl_onde, rw_apl_maior)
        assert not id "vagas_recomecar"
        if eval rw_apl_maior and rw_apl_onde == "notebook":
            # O cartaz aberto rola pelo teclado até o fim, e a seta ainda anda no texto.
            assert eval rw_apl_rola("vaga_texto_vagas_ler_corporativo") == 0
            keysym "K_DOWN"
            pause 0.1
            assert eval rw_apl_rola("vaga_texto_vagas_ler_corporativo") > 0
            keysym "K_PAGEDOWN" repeat 6
            pause 0.1
            assert eval rw_apl_rola("vaga_texto_vagas_ler_corporativo") == 1
            screenshot rw_insp.cap("vagas_fim_do_texto", rw_apl_maior)
            keysym "K_PAGEUP" repeat 6
            pause 0.1
            assert eval rw_apl_rola("vaga_texto_vagas_ler_corporativo") == 0
        keysym "K_ESCAPE"
        pause until not screen "app_vagas"

        # O fim de verdade: a história define a outra vaga depois que a luz do quarto apaga.
        $ rw_apl_semana(8, "startup")
        $ im_semana_atual = 0
        $ rw_apl_app = ("vagas", rw_apl_onde)
        $ namoro_estado = None
        $ joice_conhecida = False
        run Jump("scene_epilogo_conquistas_final")
        advance until screen "choice" timeout 60
        if eval fd_carreira == "correcao":
            click "Agradecer e guardar o plano"
        else:
            click "Aceitar na hora"
        advance until screen "resumo_rota" timeout 60
        run Return()
        advance until screen "epilogo_quarto" timeout 60
        assert eval epi_vaga is None and vagas_epilogo()
        click id "epi_luz"
        advance until "No escuro, o celular acende uma vez. É o portal de vagas." timeout 60
        run Call("rw_apl_tela")
        pause until screen "app_vagas"
        assert eval epi_vaga["rota"] == "corporativo"
        screenshot rw_insp.cap("vagas_fim_" + rw_apl_onde, rw_apl_maior)
        if eval rw_apl_onde == "notebook":
            assert not id "vagas_recomecar"
            click id "vagas_perguntar"
            pause 0.1
            assert id "vagas_recomecar"
            assert eval renpy.get_widget("app_vagas", "vagas_rodape").text[0].startswith("O que você não salvou se perde.")
            screenshot rw_insp.cap("vagas_aviso_" + rw_apl_onde, rw_apl_maior)
            click id "vagas_salvar"
            pause until screen "save"
            keysym "K_ESCAPE"
            pause until screen "app_vagas"
        keysym "K_ESCAPE"
        pause until not screen "app_vagas"
        $ persistent.rw_finais = None
        $ epi_vaga = None

    testcase vagas_na_primeira_manha:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ persistent.rw_finais = {"carreira": [], "vida": [], "rotas": {}, "faixas": {"corporativo": "A"}}
        $ chosen_job = ""
        run Show("portal_vagas")
        pause until screen "portal_vagas"
        assert id "vaga_marca_corporativo"
        assert not id "vaga_marca_saude"
        screenshot rw_insp.cap("vagas_abertura", maior)
        click id "portal_detalhes_corporativo"
        pause 0.1
        screenshot rw_insp.cap("vagas_abertura_detalhe", maior)
        run Hide("portal_vagas")
        $ persistent.rw_finais = None

    testcase wiki_cresce_com_a_historia:
        parameter caso = [("celular", False), ("celular", True), ("notebook", False), ("notebook", True)]
        $ rw_apl_onde, rw_apl_maior = caso
        $ persistent.texto_maior = rw_apl_maior
        $ wiki_feito = []
        $ mentoria_passos = {}
        $ im_feitas = {}
        $ co_reg_inspecao = False
        $ co_homenagem_jorge = ""
        $ co_conq_memoria = False
        $ rw_apps_eventos = {"wiki_central": 2}
        $ rw_apl_semana(2, "corporativo")
        assert eval wiki_paginas() == ["trg"] and not wiki_decidida()
        $ rw_apl_semana(3, "corporativo")
        $ co_reg_inspecao = True
        $ rw_apl_app = ("wiki", rw_apl_onde)
        run Call("rw_apl_tela")
        pause until screen "app_wiki"
        assert eval wiki_falta("trg") and wiki_conversa("trg")[1] == "A data está no documento da exceção. Só faltou copiar para esta página."
        screenshot rw_insp.cap("wiki_s3_" + rw_apl_onde, rw_apl_maior)
        if eval rw_apl_onde == "notebook":
            click id "wiki_completa_data"
            pause 0.1
            assert eval wiki_feito == ["data"] and not wiki_falta("trg")
        else:
            assert not id "wiki_completa_data"
        scroll amount 20 id "wiki_rolagem"
        pause 0.1
        click id "wiki_chamado"
        pause 0.1
        assert "Proposta: como o chamado vai ficar"
        screenshot rw_insp.cap("wiki_proposta_" + rw_apl_onde, rw_apl_maior)
        click id "wiki_aba_hist"
        pause 0.1
        screenshot rw_insp.cap("wiki_historico_" + rw_apl_onde, rw_apl_maior)
        keysym "K_ESCAPE"
        pause until not screen "app_wiki"
        python:
            rw_apl_semana(8, "corporativo")
            im_feitas = {"corporativo": {1: {"acoes": [["trabalho", "ajudar", "co_dev"]]}, 2: {"acoes": [["arquivo", "mentoria", "co_legado"]]},
                         4: {"acoes": [["arquivo", "mentoria", "co_legado"], ["arquivo", "mentoria", "co_legado"]]},
                         6: {"acoes": [["arquivo", "mentoria", "co_legado"]]}, 7: {"acoes": [["arquivo", "mentoria", "co_legado"]]}}}
            mentoria_passos = {"corporativo": 5}
            co_homenagem_jorge = "wiki"
            co_conq_memoria = True
        assert eval wiki_paginas() == ["mapa", "neide", "norte", "trg", "instalar"]
        assert eval wiki_encontro(4) == 6 and wiki_encontro(5) == 7
        $ rw_apl_app = ("wiki", rw_apl_onde)
        run Call("rw_apl_tela")
        pause until screen "app_wiki"
        screenshot rw_insp.cap("wiki_mapa_" + rw_apl_onde, rw_apl_maior)
        click id "wiki_pag_trg"
        pause 0.1
        screenshot rw_insp.cap("wiki_seis_" + rw_apl_onde, rw_apl_maior)
        click id "wiki_pag_norte"
        pause 0.1
        screenshot rw_insp.cap("wiki_norte_" + rw_apl_onde, rw_apl_maior)
        keysym "K_ESCAPE"
        pause until not screen "app_wiki"
