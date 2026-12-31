# Um convite: a afinidade que abre, o que o histórico muda no encontro, os três desfechos e o
# que o namoro muda no celular, na mochila e no quarto. O encontro é jogado pela cena real.
init 30 python in rw_namoro:
    from store import *
    import store

    CAPTURA = bool(__import__("os").environ.get("RW_NAMORO_CAPTURA"))

    def concluir(fid, semana, escolhas=None, etapas=("preparar", "retorno")):
        store.favores_aceitos = dict(store.favores_aceitos, **{fid: {"semana": semana, "rota": current_route(), "hora": 18, "minuto": 0}})
        store.favores_dados = dict(store.favores_dados, **{fid: {
            "escolhas": dict(escolhas or {}, convite="aceito"), "etapas": {e: {"semana": semana} for e in etapas},
            "concluido": True, "resultado": "rw", "itens": [], "cobradas": [], "acesso_semana": None}})

    def parar(fid, semana, escolhas=None):
        concluir(fid, semana, escolhas, etapas=("preparar",))
        store.favores_dados[fid]["concluido"] = False

    def base(rota, semana=5, pontos=10.0):
        store.chosen_job = rota
        if not store.joice_conhecida:
            joice_apresentar()
        store.im_semana_atual = semana
        store.amizade_joice = float(pontos)
        # O que cada caso monta já está nos pontos pedidos.
        store.joice_pontos_dados = sorted(joice_pontos_vividos())
        # A tarde das tintas tem teste próprio (tests/joice_tintas.rpy).
        store.tintas_feita = True

    def historico(caso):
        """Três partidas com 10 de afinidade e vidas bem diferentes com ela."""
        if caso == "presente":
            concluir("concurso_joice", 5, {"presenca_evento": True}, ("preparar", "evento"))
            concluir("versoes_joice", 4)
            concluir("pagina_joice", 4, {"cor_sua": "azul"})
            concluir("conta_sopa", 5, {"joice_preparar": True})
            store.joice_convite_casa = True
            store.jc_feitos = {"lanterna": store.chosen_job}
            store.caneta_gestos, store.item_caneta = {"joice"}, True
            store.joice_encontros = {s: {"rota": store.chosen_job, "escolha": e, "local": "campus"}
                                     for s, e in ((1, "ouvir"), (2, "ouvir"), (3, "abraco"), (4, "pausa"))}
        elif caso == "esquecido":
            parar("versoes_joice", 4)
            parar("conta_sopa", 4, {"joice_preparar": True})
            store.joice_encontros = {1: {"rota": store.chosen_job, "escolha": "contar", "local": "campus"}}
            store.im_semana_atual = 6
        store.joice_pontos_dados = sorted(joice_pontos_vividos())

    def preparar(rota, caso):
        base(rota)
        historico(caso)
        assert encontro_marcar("praca", "sabado_tarde"), encontro_situacao()

    def teste_dez_abre(rota):
        base(rota, semana=2, pontos=9.5)
        assert encontro_situacao() == "fechado" and encontro_falta() == 0.5
        assert not encontro_marcar("praca", "sabado_tarde") and store.encontro_marcado is None
        add_friendship_point("joice", 0.5)
        for semana in range(1, 9):
            store.im_semana_atual = semana
            assert encontro_situacao() == "pode", semana
        assert not encontro_marcar("casa", "sabado_tarde"), "programa que a história não abriu"
        assert not encontro_marcar("praca", "sabado_noite"), "horário que o programa não tem"
        assert encontro_marcar("praca", "domingo_manha")
        assert encontro_situacao() == "marcado" and not encontro_marcar("orla", "sabado_tarde")
        assert "convite_joice" not in FAVORES_ORDEM and favor_aceito("convite_joice")

    def teste_agenda_da_copa():
        base("saude", semana=6)
        store.favores_aceitos = {"copa_aterro": {"semana": 5, "rota": "saude", "hora": 18, "minuto": 0}}
        assert encontro_hora_motivo("sabado_tarde") and encontro_hora_motivo("domingo_manha") is None
        assert not encontro_marcar("praca", "sabado_tarde") and encontro_marcar("praca", "domingo_manha")

    def teste_pontos_uma_vez():
        base("startup", pontos=2.0)
        store.joice_pontos_dados = []
        concluir("pagina_joice", 4)
        # Etapa refeita ou evento repetido não soma de novo; save antigo recebe o que já viveu.
        assert joice_pontos_acertar() == 1.5 and store.amizade_joice == 3.5
        assert joice_pontos_acertar() == 0 and store.amizade_joice == 3.5
        favor_aceitar("conta_sopa")
        favor_escolher("conta_sopa", "joice_preparar", True)
        favor_retornar("conta_sopa", "preparar")
        assert store.amizade_joice == 4.0, store.amizade_joice
        favor_retornar("conta_sopa", "preparar")
        assert store.amizade_joice == 4.0

    def teste_sopa_so_conta_com_joice():
        """Sem Joice na cozinha, a sopa não mexe em nada dela; só o pote continua disponível."""
        def vale(montar, escolhas):
            store.favores_dados, store.favores_aceitos, store.joice_pontos_dados = {}, {}, []
            base("saude", semana=6, pontos=2.0)
            store.joice_encontros = {s: {"rota": "saude", "escolha": "contar", "local": "campus"} for s in (1, 2)}
            montar("conta_sopa", 4, escolhas)
            store.joice_pontos_dados = []
            joice_pontos_acertar()
            return (store.amizade_joice, encontro_historico(), "sopa" in encontro_lembrancas_possiveis(),
                    encontro_pendencias(), "sopa" in encontro_objetos())
        assert vale(concluir, {}) == (2.0, 10, False, [], True)
        assert vale(concluir, {"joice_preparar": True}) == (3.0, 20, True, [], True)
        assert vale(concluir, {"joice_retorno": True}) == (3.0, 20, True, [], True)
        assert vale(parar, {}) == (2.0, 10, False, [], False)
        assert vale(parar, {"joice_preparar": True}) == (2.5, 5, False, ["conta_sopa"], False)
        store.favores_dados["conta_sopa"]["escolhas"] = {"convite": "recusado"}
        assert encontro_pendencias() == [], "recusar o favor de Guto não é recusar Joice"

    def retrato(rota, caso):
        base(rota)
        historico(caso)
        return {"programas": [p for p, _m in encontro_programas()], "objetos": encontro_objetos(),
                "lembrancas": encontro_lembrancas(), "pendencias": encontro_pendencias(), "historico": encontro_historico()}

    def teste_historicos_diferentes(rota):
        zero = {n: getattr(store, n) for n in ("favores_dados", "favores_aceitos", "jc_feitos", "caneta_gestos", "joice_encontros", "joice_convite_casa")}
        casos = {}
        for caso in ("presente", "esquecido", "mensagens"):
            for n, v in zero.items():
                setattr(store, n, type(v)(v))
            casos[caso] = retrato(rota, caso)
        p, e, m = casos["presente"], casos["esquecido"], casos["mensagens"]
        assert p["programas"] == ["praca", "orla", "orla_noite", "casa", "mostra"], p
        assert e["programas"] == m["programas"] == ["praca", "orla"], (e, m)
        assert p["lembrancas"] == ["abraco", "concurso_foi"] and m["lembrancas"] == ["mensagens"], (p, m)
        assert set(p["objetos"]) == {"nada", "caneta", "lapis", "sopa", "vela"} and m["objetos"] == ["nada"], (p, m)
        assert e["pendencias"][:2] == ["versoes_joice", "conta_sopa"] and "sumiu" in e["pendencias"], e
        assert not p["pendencias"] and p["historico"] >= 50 > 20 >= m["historico"] >= e["historico"], casos

    def teste_texto_neutro():
        """O par é Joice e quem joga: nenhum texto do convite e dos finais põe os dois no masculino."""
        import re
        for f in ("data/namoro.rpy", "data/finais.rpy", "story/favores/22_um_convite.rpy", "story/epilogue/desfecho.rpy"):
            texto = renpy.open_file(f, encoding="utf-8").read()
            achado = re.search(r"(?i)velhinho|voc[eê]s dois|n[oó]s dois|testar juntos|namorados", texto)
            assert not achado, (f, achado.group(0))
        assert finais_txt(FINAIS_VIDA["joice_namoro"]["resumo"]).startswith("Você e Joice")

    def conversa():
        return [tuple(m) for m in store.chat_historicos.get("joice", [])]

    def teste_dados_completos():
        """Toda lembrança, programa e atividade tem texto e condição."""
        base("saude")
        assert set(ENCONTRO_ATIVIDADES) == set(ENCONTRO_PROGRAMAS)
        assert encontro_lembrancas_possiveis()
        for respostas in [ENCONTRO_REPARAR] + [r for _n, _f, r in ENCONTRO_ATIVIDADES.values()]:
            assert all(len(finais_txt(r[0])) <= 40 for r in respostas), respostas
        for l, fala, respostas in ENCONTRO_LEMBRANCAS:
            assert finais_txt(fala) and all(finais_txt(t) and finais_txt(f) and 0 <= p <= 2 for t, f, p in respostas), l

    def tema():
        """Chave da música que está em laço agora; None é silêncio."""
        laco = renpy.music.get_loop(channel="music")
        return next((k for k, v in RW_AUDIO_ASSETS["music"].items() if laco == [v]), None)

init 999 python:
    def rw_namoro_menu():
        tela = renpy.get_screen("choice")
        return [i.caption for i in tela.scope["items"]] if tela else []

label rw_namoro_fim:
    call encontro_antes_do_fim from _rw_namoro_fim
    "Fim do teste da última ocasião."
    return

label rw_namoro_semana7:
    call encontro_do_fim_de_semana(7) from _rw_namoro_semana7
    "Fim do teste da semana 7."
    return

# O ponto e a ligação sozinhos, com o "sim" já dado. rw_ponto_caso: programa, roupa, perdeu a cena, última ocasião.
default rw_ponto_caso = ("praca", "passeio", False, False)

label rw_namoro_ponto:
    $ encontro_marcar("orla", "sabado_tarde")
    $ encontro_encerrar("namoro", [])
    $ game_hour, game_minute = 21, 10
    call encontro_ponto(*rw_ponto_caso) from _rw_namoro_ponto
    $ rw_namoro_beijou = _return
    "Fim do teste do ponto."
    call encontro_ligacao(rw_ponto_caso[0], 5, rw_namoro_beijou, rw_ponto_caso[3]) from _rw_namoro_ligacao
    "Fim do teste da ligação."
    return

default rw_namoro_beijou = None

label rw_namoro_encontro:
    call encontro_joice from _rw_namoro_encontro
    "Fim do teste do encontro."
    return

testsuite namoro:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
            renpy._rw_nm_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_nm_prefs
            del renpy._rw_nm_prefs

    testcase dez_abre_e_nove_e_meio_nao:
        parameter rota = ["saude", "startup", "corporativo"]
        $ rw_namoro.teste_dez_abre(rota)

    testcase sabado_da_copa_nao_colide:
        $ rw_namoro.teste_agenda_da_copa()

    testcase pontos_contam_uma_vez:
        $ rw_namoro.teste_pontos_uma_vez()

    testcase sopa_so_conta_com_joice:
        $ rw_namoro.teste_sopa_so_conta_com_joice()

    testcase historicos_dao_encontros_diferentes:
        parameter rota = ["saude", "startup", "corporativo"]
        $ rw_namoro.teste_historicos_diferentes(rota)

    testcase textos_completos:
        $ rw_namoro.teste_dados_completos()

    testcase textos_neutros:
        $ rw_namoro.teste_texto_neutro()

    # Adiado até a última ocasião: o segundo encontro ainda se joga, antes do desfecho.
    testcase segundo_encontro_antes_do_desfecho:
        parameter pedido = ["Quero namorar você.", "Quero mais um encontro. Vamos com calma."]
        $ rw_namoro.base("startup", semana=8)
        $ renpy.pop_call()
        run Jump("rw_namoro_fim")
        advance until screen "choice" timeout 30
        click "Convidar Joice para um encontro"
        pause until screen "encontro_convite"
        click id "encontro_programa_orla"
        pause 0.2
        click id "encontro_mandar"
        pause until not screen "encontro_convite"
        advance until screen "choice" timeout 30
        click "Pode pensar. Eu espero."
        advance until screen "choice" timeout 30
        click "Podemos falar disso outro dia?"
        advance until screen "choice" timeout 30
        click "Andar do lado dela"
        advance until screen "choice" timeout 30
        click "Só olhar o desenho"
        advance until screen "choice" timeout 30
        assert eval not encontro_joice_aceita()
        click expression pedido
        advance until screen "choice" timeout 30
        assert eval namoro_estado == "calma" and len(encontros_feitos) == 1 and any("Convidar" in c for c in rw_namoro_menu())
        click "Convidar Joice para um encontro"
        pause until screen "encontro_convite"
        click id "encontro_programa_praca"
        pause 0.2
        click id "encontro_hora_domingo_manha"
        pause 0.2
        click id "encontro_mandar"
        pause until not screen "encontro_convite"
        advance until screen "choice" timeout 30
        click "Desculpa por ter deixado isso no ar."
        advance until screen "choice" timeout 30
        click "Olhar só para ela"
        advance until screen "choice" timeout 30
        assert eval any("par de amizade" in c for c in rw_namoro_menu())
        assert eval not any("mais um encontro" in c for c in rw_namoro_menu())
        click "Gosto de ser seu par de amizade."
        advance until "Fim do teste da última ocasião." timeout 30
        assert eval len(encontros_feitos) == 2 and namoro_estado == "amizade" and encontro_marcado is None

    testcase recusar_a_ultima_ocasiao_encerra:
        $ rw_namoro.base("saude", semana=8)
        $ renpy.pop_call()
        run Jump("rw_namoro_fim")
        advance until screen "choice" timeout 30
        click "Deixar para outra hora"
        pause until eval "O convite fica para depois destas oito semanas." in _last_say_what
        advance until "Fim do teste da última ocasião." timeout 30
        assert eval encontros_feitos == [] and encontro_marcado is None

    # Começar a namorar no fim da semana 7 ainda traz a mensagem de antes da entrega.
    testcase namoro_iniciado_na_semana_7_recebe_apoio:
        $ rw_namoro.base("corporativo", semana=7)
        $ rw_namoro.historico("presente")
        $ encontro_marcar("praca", "sabado_tarde")
        $ renpy.pop_call()
        run Jump("rw_namoro_semana7")
        advance until screen "choice" timeout 30
        click id "choice_opcao_0"
        advance until screen "choice" timeout 30
        click id "choice_opcao_0"
        advance until screen "choice" timeout 30
        click id "choice_opcao_0"
        advance until screen "choice" timeout 30
        click id "choice_opcao_0"
        advance until screen "choice" timeout 30
        click "Quero namorar você."
        advance until screen "choice" timeout 30
        # O desenho, o ônibus e a deixa, só de mãos dadas; depois a ligação de quem espera.
        click "Posso ficar com ele?"
        advance until screen "choice" timeout 30
        click "Fica. Pega o próximo."
        advance until screen "choice" timeout 30
        click "Ainda não. Fica aqui comigo."
        advance until screen "choice" timeout 30
        assert eval not [c for c in cg_vistas if c.startswith("beijo_")] and ponto_joice_conq
        click "Deixar o celular do lado e esperar"
        advance until screen "choice" timeout 30
        click "Acabei de entrar."
        advance until screen "choice" timeout 30
        click "Hoje foi muito bom."
        advance until eval "não abre esse notebook" in _last_say_what timeout 30
        advance until screen "choice" timeout 30
        click "Boa noite, Joice."
        advance until eval "Meia hora depois" in _last_say_what timeout 30
        advance until screen "choice" timeout 30
        assert eval namorando() and namoro_semana == 7
        click "Estou com medo de dar errado."
        advance until "Fim do teste da semana 7." timeout 30
        assert eval namoro_reacoes_vistas == ["entrega"]
        assert eval [a for a, _m in rw_namoro.conversa()[-4:]] == ["assistant", "user", "assistant", "assistant"]
        assert eval rw_namoro.conversa()[-3][1] == "Estou com medo de dar errado."
        assert eval rw_namoro.conversa()[-4][1].startswith("Oi, meu bem.") and "(mensagem)" not in str(rw_namoro.conversa())

    # Histórico cheio: ela aceita, e o namoro aparece no celular, no quarto e no final.
    testcase namoro_nas_tres_rotas:
        parameter rota = ["saude", "startup", "corporativo"]
        $ rw_namoro.preparar(rota, "presente")
        $ renpy.pop_call()
        run Jump("rw_namoro_encontro")
        advance until screen "choice" timeout 30
        assert eval renpy.showing("bg favor_praca_tarde") and renpy.showing("joice") and (game_hour, game_minute) == (16, 50)
        click "Eu também lembro. Precisava dele."
        advance until screen "choice" timeout 30
        click "A costura aguentou. Você também."
        advance until screen "choice" timeout 30
        click "Posso arrumar uma, se ajudar."
        advance until screen "choice" timeout 30
        click "Olhar só para ela"
        advance until screen "choice" timeout 30
        assert eval encontro_clima() == "perto" and encontro_joice_aceita()
        click "Quero namorar você."
        advance until screen "choice" timeout 30
        click "Minha boca é torta assim?"
        advance until screen "choice" timeout 30
        assert eval renpy.showing("bg ponto_noite_onibus") and (game_hour, game_minute) == (21, 10)
        click "Você quer ir nesse?"
        advance until screen "choice" timeout 30
        assert eval any("Ainda não" in c for c in rw_namoro_menu()) and not ponto_joice_conq
        click "Chegar mais perto e esperar por ela"
        advance until screen "choice" timeout 60
        click "Pra mim, foi no lugar certo."
        advance until screen "choice" timeout 30
        click "Está."
        advance until screen "choice" timeout 30
        assert eval (game_hour, game_minute) == (21, 50) and not disponivel_joice
        click "Ligar para Joice"
        advance until screen "choice" timeout 30
        click "Já tava com saudade."
        advance until screen "choice" timeout 30
        click "Eu também vim rindo no ônibus."
        advance until screen "choice" timeout 30
        click "Desliga você primeiro."
        advance until "Fim do teste do encontro." timeout 30
        assert eval cg_vistas[-2:] == ["beijo_azul", "beijo_azul_abertos"] and cg_ativa is None
        assert eval namorando() and namoro_semana == 5 and namoro_joice_conq and ponto_joice_conq
        assert eval disponivel_joice and _skipping and not renpy.get_screen("chamada_recebida_aviso")
        assert eval favores_itens["convite_desenho"]["estado"] == "posse"
        assert eval chat_contatos_ordem()[0] == "joice"
        assert eval finais_vida() == "joice_namoro"
        assert eval favor_estado("convite_joice")["concluido"] and "convite_joice" not in finais_favores()
        assert eval not renpy.showing("joice") and encontro_marcado is None

    # Sem história entre vocês, o mesmo pedido recebe calma e cabe mais um encontro.
    testcase sem_historico_ela_pede_calma:
        parameter caso = ["mensagens", "esquecido"]
        $ rw_namoro.preparar("startup", caso)
        $ renpy.pop_call()
        run Jump("rw_namoro_encontro")
        advance until screen "choice" timeout 30
        if eval caso == "mensagens":
            click "Pode pensar. Eu espero."
            advance until screen "choice" timeout 30
            click "Podemos falar disso outro dia?"
        else:
            click "Pode pensar. Eu espero."
            advance until screen "choice" timeout 30
            click "Desculpa por ter deixado isso no ar."
        advance until screen "choice" timeout 30
        assert eval ("versoes_joice" in encontro_reparadas) == (caso == "esquecido")
        click "Olhar só para ela"
        advance until screen "choice" timeout 30
        assert eval not encontro_joice_aceita()
        click "Quero namorar você."
        advance until "Fim do teste do encontro." timeout 30
        assert eval namoro_estado == "calma" and not namorando() and encontro_situacao() == "pode"
        assert eval not ponto_joice_conq
        assert eval "praca" not in [p for p, _m in encontro_programas()]
        assert eval chat_contatos_ordem()[0] != "joice" or len(chat_contatos_ordem()) == 1

    testcase amizade_e_segundo_encontro:
        $ rw_namoro.preparar("corporativo", "presente")
        python hide:
            store.encontro_dia = 20
            assert encontro_encerrar("calma", ["abraco", "concurso_foi"])
            assert encontro_situacao() == "pode" and "abraco" not in encontro_lembrancas()
            assert encontro_marcar("orla", "sabado_tarde")
        $ renpy.pop_call()
        run Jump("rw_namoro_encontro")
        advance until screen "choice" timeout 30
        click "Você teria achado o arquivo sem mim."
        advance until screen "choice" timeout 30
        click "A sombra perdeu."
        advance until screen "choice" timeout 30
        click "Eu também não tenho nenhuma."
        advance until screen "choice" timeout 30
        click "Andar do lado dela"
        advance until screen "choice" timeout 30
        click "Só olhar o desenho"
        advance until screen "choice" timeout 30
        assert eval not any("mais um encontro" in c for c in rw_namoro_menu())
        click "Gosto de ser seu par de amizade."
        advance until "Fim do teste do encontro." timeout 30
        assert eval namoro_estado == "amizade" and encontro_situacao() == "amizade" and len(encontros_feitos) == 2
        assert eval finais_vida() == "joice_amizade" and not namoro_joice_conq and not ponto_joice_conq

    testcase convite_pelo_celular:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_namoro.base("startup")
        $ rw_namoro.historico("presente")
        $ amigo_selecionado = "joice"
        run Call("chat_amigo")
        advance until screen "chat_with_backend" timeout 30
        if eval rw_namoro.CAPTURA:
            screenshot rw_insp.cap("nm_chat_pode", maior)
        click id "encontro_convidar"
        pause until screen "encontro_convite"
        click id "encontro_programa_orla_noite"
        pause 0.2
        click id "encontro_objeto_vela"
        pause 0.2
        if eval rw_namoro.CAPTURA:
            screenshot rw_insp.cap("nm_convite", maior)
        click id "encontro_mandar"
        pause until not screen "encontro_convite"
        assert eval encontro_marcado == {"programa": "orla_noite", "hora": "sabado_noite", "objeto": "vela", "semana": 5}
        assert eval "Encontro marcado" in renpy.get_widget("chat_with_backend", "encontro_estado").text[0]
        assert eval "Topo!" in str(chat_historicos["joice"][-2])
        if eval rw_namoro.CAPTURA:
            pause 0.3
            screenshot rw_insp.cap("nm_chat_marcado", maior)
        keysym "K_ESCAPE"
        pause until not screen "chat_with_backend"

    # Joice ao lado do jogador: a conversa abre para reler e não manda convite.
    testcase conversa_so_para_leitura_nao_convida:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_namoro.base("saude")
        $ chat_guardar("joice", "assistant", "Oi!")
        $ disponivel_joice = False
        $ amigo_selecionado = "joice"
        run Call("chat_amigo")
        advance until screen "chat_with_backend" timeout 30
        assert eval encontro_situacao() == "pode" and renpy.get_widget("chat_with_backend", "encontro_convidar") is None
        assert eval "quando ela puder responder" in renpy.get_widget("chat_with_backend", "encontro_estado").text[0]
        $ encontro_mandar("praca", "sabado_tarde", "nada", False)
        assert eval encontro_marcado is None and rw_namoro.conversa() == [("assistant", "Oi!")]
        if eval rw_namoro.CAPTURA:
            screenshot rw_insp.cap("nm_chat_leitura", maior)
        $ disponivel_joice = True
        $ renpy.restart_interaction()
        pause until eval renpy.get_widget("chat_with_backend", "encontro_convidar") is not None
        keysym "K_ESCAPE"
        pause until not screen "chat_with_backend"

    # Antes da afinidade fechar, a conversa não anuncia o encontro: é surpresa.
    testcase convite_e_surpresa:
        $ rw_namoro.base("saude", pontos=3.0)
        $ chat_guardar("joice", "assistant", "Oi!")
        $ disponivel_joice = True
        $ amigo_selecionado = "joice"
        run Call("chat_amigo")
        advance until screen "chat_with_backend" timeout 30
        assert eval encontro_situacao() == "fechado"
        assert eval renpy.get_widget("chat_with_backend", "encontro_estado") is None
        assert eval renpy.get_widget("chat_with_backend", "encontro_convidar") is None
        keysym "K_ESCAPE"
        pause until not screen "chat_with_backend"

    testcase celular_de_quem_namora:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_namoro.base("saude")
        $ namoro_estado, namoro_semana = "namoro", 4
        run Show("contacts_screen")
        pause until screen "contacts_screen"
        assert eval renpy.get_widget("contacts_screen", "contato_par").text[0] == "Juntos desde a semana 4"
        if eval rw_namoro.CAPTURA:
            pause 0.4
            screenshot rw_insp.cap("nm_contatos", maior)
        run Hide("contacts_screen")
        $ amigo_selecionado = "joice"
        run Call("chat_amigo")
        advance until screen "chat_with_backend" timeout 30
        assert eval renpy.get_widget("chat_with_backend", "chat_coracao") is not None
        if eval rw_namoro.CAPTURA:
            screenshot rw_insp.cap("nm_chat_par", maior)
        keysym "K_ESCAPE"
        pause until not screen "chat_with_backend"

    testcase momentos_de_casal:
        parameter rota = ["saude", "startup", "corporativo"]
        $ rw_namoro.base(rota)
        $ namoro_estado, namoro_semana = "namoro", 5
        # Na Startup, a cena da blusa não aconteceu: o bom-dia não pode citá-la.
        $ momentos_vistos = [] if rota == "startup" else ["mangas"]
        $ renpy.pop_call()
        run Jump("rw_namoro_semanas")
        advance until screen "choice" timeout 30
        if eval rw_namoro.CAPTURA:
            pause 0.8
            screenshot rw_insp.cap("nm_casal_%s_bom_dia" % rota)
        if eval rota == "startup":
            click "Bom dia. O sonho foi bom?"
        else:
            click "Bom dia. E servia bem?"
        advance until screen "choice" timeout 30
        if eval rw_namoro.CAPTURA:
            pause 0.8
            screenshot rw_insp.cap("nm_casal_%s_rafa" % rota)
        click "É a Joice."
        advance until screen "choice" timeout 30
        if eval rw_namoro.CAPTURA:
            pause 0.8
            screenshot rw_insp.cap("nm_casal_%s_equipe" % rota)
        click "Contar que você está namorando a Joice"
        advance until screen "choice" timeout 30
        if eval rw_namoro.CAPTURA:
            pause 0.8
            screenshot rw_insp.cap("nm_casal_%s_entrega" % rota)
        click "Como você sabe?"
        advance until "Fim do teste das semanas." timeout 30
        assert eval namoro_reacoes_vistas == ["bom_dia", "equipe", "entrega"]
        # O que chegou por mensagem está na conversa do celular, com as respostas.
        assert eval [a for a, _m in rw_namoro.conversa()] == ["assistant", "user", "assistant"] + ["assistant", "user", "assistant", "assistant"]
        assert eval rw_namoro.conversa()[1][1] == ("Bom dia. O sonho foi bom?" if rota == "startup" else "Bom dia. E servia bem?") and rw_namoro.conversa()[4][1] == "Como você sabe?"
        assert eval rw_namoro.conversa()[0][1].startswith("Bom diaaa") and rw_namoro.conversa()[-1][1].startswith("Vc fez um monte")

    testcase desenho_na_parede_do_quarto:
        $ rw_namoro.preparar("startup", "presente")
        $ favor_entregar("convite_joice", "convite_desenho")
        $ favor_item_destino("convite_desenho", "quarto")
        assert eval favores_itens["convite_desenho"]["destino"] == "quarto"
        $ renpy.pop_call()
        run Jump("rw_namoro_quarto")
        pause until screen "say"
        assert eval any("convite_desenho" in str(peca[0]) for peca in favor_quarto_desenho())
        if eval rw_namoro.CAPTURA:
            pause 8.0  # os avisos da coluna somem
            screenshot rw_insp.cap("nm_quarto")

    # Save anterior: sem as variáveis novas, o celular e a semana seguem como antes.
    testcase save_sem_os_campos_novos:
        python hide:
            rw_namoro.base("startup", pontos=3.0)
            rw_namoro.concluir("pagina_joice", 4)
            for nome in ("namoro_estado", "joice_pontos_dados", "encontro_marcado", "encontros_feitos"):
                if hasattr(store, nome):
                    delattr(store, nome)
            assert encontro_situacao() == "fechado" and not namorando()
            assert joice_pontos_acertar() == 1.5 and store.amizade_joice == 4.5

# O ponto de ônibus sozinho: os três jeitos de responder à deixa, quem liga, e o beijo que não se pula.
testsuite namoro_ponto:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
            renpy._rw_nm_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions, _preferences.skip_unseen)
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ rw_namoro.base("saude")
        $ renpy.pop_call()

    after testcase:
        python hide:
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions, _preferences.skip_unseen = renpy._rw_nm_prefs
            del renpy._rw_nm_prefs
            renpy.config.skipping = None
            renpy.unlink_save("beijo-rw_beijo")

    testcase cada_resposta_e_quem_liga:
        parameter resposta = ["Posso te beijar?", "Chegar mais perto e esperar por ela", "Ainda não. Fica aqui comigo."]
        parameter liga = [True, False]
        run Jump("rw_namoro_ponto")
        advance until screen "choice" timeout 30
        # Só o salto do teste, que corta a cena de abertura, pode acionar a guarda.
        assert eval all(n == "rw_namoro_ponto" for n in cg_guarda_disparos)
        $ del cg_guarda_disparos[:]
        assert eval rw_namoro.tema() is None
        click id "choice_opcao_0"
        advance until screen "choice" timeout 30
        assert eval rw_namoro.tema() == "joice_ponto"
        click expression resposta
        if eval not resposta.startswith("Ainda"):
            advance until eval "beijo curto" in _last_say_what timeout 60
            assert eval cg_ativa == "beijo_passeio" and rw_namoro.tema() == "joice_valsa"
            advance until screen "choice" timeout 30
            click "A gente pode treinar."
            advance until screen "choice" timeout 30
            click "Está."
        else:
            advance until eval "vergonha mesmo" in _last_say_what timeout 30
            assert eval rw_namoro.tema() == "joice_ponto" and not renpy.get_showing_tags("cg")
        advance until "Fim do teste do ponto." timeout 30
        assert eval rw_namoro_beijou == (not resposta.startswith("Ainda")) and _skipping and cg_ativa is None
        advance until screen "choice" timeout 30
        assert eval ponto_joice_conq and rw_namoro.tema() is None
        click expression ("Ligar para Joice" if liga else "Deixar o celular do lado e esperar")
        advance until eval "no telefone" in _last_say_what timeout 30
        assert eval ("Eu ia te ligar" if liga else "Chegou?") in _last_say_what
        advance until screen "choice" timeout 30
        assert eval not renpy.get_screen("chamada_recebida_aviso")
        click id "choice_opcao_1"
        advance until eval "no ponto e foi" in _last_say_what or "Passei do meu ponto" in _last_say_what timeout 30
        assert eval ("Passei" in _last_say_what) == rw_namoro_beijou and rw_namoro.tema() == "joice_calma"
        advance until screen "choice" timeout 30
        click id "choice_opcao_1"
        advance until eval "não quero saber de estágio" in _last_say_what timeout 30
        advance until screen "choice" timeout 30
        click id "choice_opcao_1"
        advance until "Fim do teste da ligação." timeout 30
        assert eval cg_guarda_disparos == [] and not renpy.showing("joice")

    # O que muda no texto: a cena que se perdeu no cinema, a última ocasião e o segundo encontro.
    testcase falas_que_dependem_da_historia:
        parameter caso = ["cinema", "ultima", "segundo"]
        if eval caso == "segundo":
            $ encontro_marcar("praca", "sabado_tarde")
            $ encontro_encerrar("calma", [])
        $ rw_ponto_caso = ("cinema", "celebracao", True, False) if caso == "cinema" else ("praca", "passeio", False, caso == "ultima")
        run Jump("rw_namoro_ponto")
        if eval caso == "ultima":
            advance until eval "Acabou o estágio" in _last_say_what timeout 30
        if eval caso == "segundo":
            advance until eval "raiva de mim" in _last_say_what timeout 30
        advance until screen "choice" timeout 30
        click id "choice_opcao_0"
        advance until screen "choice" timeout 30
        click id "choice_opcao_0"
        advance until screen "choice" timeout 60
        click id "choice_opcao_0"
        if eval caso == "cinema":
            advance until eval "a cena que você perdeu" in _last_say_what timeout 30
            assert eval "beijo_cinema_abertos" in cg_vistas
        advance until screen "choice" timeout 30
        assert eval rw_namoro_menu() == ["Está."]

    # Três respostas sobre a fala: cada uma em uma linha, abaixo do rosto dela.
    testcase a_deixa_mostra_o_rosto:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_namoro_ponto")
        advance until screen "choice" timeout 30
        click id "choice_opcao_0"
        advance until screen "choice" timeout 30
        assert eval all(len(renpy.get_widget("choice", "choice_texto_%d" % i).get_layout().lines) == 1 for i in range(3))
        if eval rw_namoro.CAPTURA:
            pause 3.2
            screenshot rw_insp.cap("nm_deixa", maior)
        click id "choice_opcao_1"
        advance until screen "choice" timeout 60
        assert eval renpy.showing("joice passeio_positive")
        if eval rw_namoro.CAPTURA:
            pause 0.8
            screenshot rw_insp.cap("nm_treinar", maior)

    # Pulo rápido ligado e cliques seguidos: o beijo ainda dura os seus segundos, e o pulo volta depois.
    testcase o_beijo_nao_se_pula:
        parameter movimento = [True, False]
        $ persistent.vida_movimento = movimento
        $ _preferences.skip_unseen = True
        run Jump("rw_namoro_ponto")
        advance until screen "choice" timeout 30
        click id "choice_opcao_0"
        advance until screen "choice" timeout 30
        click "Chegar mais perto e esperar por ela"
        run Skip(fast=True)
        pause until eval cg_ativa == "beijo_passeio" timeout 20
        $ renpy._rw_beijo_t = __import__("time").time()
        assert eval not renpy.config.skipping and not _skipping and not Skip(fast=True).get_sensitive()
        advance until eval "beijo curto" in _last_say_what timeout 60
        assert eval 2.5 < __import__("time").time() - renpy._rw_beijo_t < 8
        advance until eval "Errei o" in _last_say_what timeout 30
        assert eval _skipping and cg_ativa == "beijo_passeio_abertos"
        advance until screen "choice" timeout 30
        assert eval cg_ativa is None

    # Salvar dentro da pausa, carregar, e voltar uma fala com a ilustração aberta.
    testcase salvar_carregar_e_voltar_no_beijo:
        run Jump("rw_namoro_ponto")
        advance until screen "choice" timeout 30
        click id "choice_opcao_0"
        advance until screen "choice" timeout 30
        click "Posso te beijar?"
        advance until eval cg_ativa == "beijo_passeio" timeout 30
        pause 1.2
        run FileSave("rw_beijo", page="beijo", confirm=False)
        advance until screen "choice" timeout 30
        assert eval cg_ativa is None and _skipping
        run FileLoad("rw_beijo", page="beijo", confirm=False)
        pause until eval cg_ativa == "beijo_passeio" and renpy.showing("cg_beijo_passeio", layer="cg") timeout 20
        pause 0.3
        assert eval not _skipping
        advance until eval "Errei o" in _last_say_what timeout 30
        assert eval cg_ativa == "beijo_passeio_abertos" and _skipping
        run Rollback()
        pause until eval "beijo curto" in _last_say_what timeout 20
        assert eval cg_ativa == "beijo_passeio" and not renpy.showing("cg_beijo_passeio_abertos", layer="cg")
        run Rollback()
        pause until eval cg_ativa is None timeout 20
        assert eval _skipping and renpy.showing("joice")

    # A escolha da ilustração passa por uma função só, e toda lembrança tem fala no ponto.
    testcase dados_do_ponto:
        python hide:
            for roupa in [l["roupa"] for l in ENCONTRO_LOOKS.values()] + ["roupa_nova"]:
                for abertos in (False, True):
                    assert cg_disponivel(beijo_cg(roupa, abertos)), (roupa, abertos)
            assert beijo_cg("roupa_nova") == "beijo_passeio" and set(BEIJO_CGS) == set(l["roupa"] for l in ENCONTRO_LOOKS.values())
            assert set(ENCONTRO_PONTO_FALAS) == set(ENCONTRO_PROGRAMAS)
            assert set(ENCONTRO_PONTO_LEMBRANCAS) == {l for l, _f, _r in ENCONTRO_LEMBRANCAS}

# Os seis lugares, da chegada à ilustração do "sim": roupa, hora e quadro combinam.
testsuite namoro_lugares:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
            renpy._rw_nm_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_nm_prefs
            del renpy._rw_nm_prefs

    testcase do_lugar_ao_sim:
        parameter programa = ["praca", "orla", "orla_noite", "cinema", "casa", "mostra"]
        $ rw_namoro.base("saude")
        $ rw_namoro.historico("presente")
        $ rw_namoro.concluir("cineclube", 5)
        $ encontro_marcado = {"programa": programa, "hora": ENCONTRO_PROGRAMAS[programa]["horas"][0], "objeto": "nada", "semana": 5}
        $ renpy.pop_call()
        run Jump("rw_namoro_encontro")
        pause until eval renpy.showing("joice")
        # Só o salto do teste, que corta a cena de abertura, pode acionar a guarda; a chegada não.
        assert eval all(n == "rw_namoro_encontro" for n in cg_guarda_disparos)
        $ del cg_guarda_disparos[:]
        pause 1.6
        if eval rw_namoro.CAPTURA:
            screenshot rw_insp.cap("nm_lugar_" + programa)
        advance until screen "choice" timeout 30
        click id "choice_opcao_0"
        advance until screen "choice" timeout 30
        click id "choice_opcao_0"
        advance until screen "choice" timeout 30
        click id "choice_opcao_0"
        advance until screen "choice" timeout 30
        if eval rw_namoro.CAPTURA:
            pause 0.8
            screenshot rw_insp.cap("nm_atividade_" + programa)
        click id "choice_opcao_0"
        advance until screen "choice" timeout 30
        if eval programa in ("orla", "orla_noite"):
            click "Só olhar o desenho"
            advance until screen "choice" timeout 30
        # "presente" já disse azul no ateliê dela.
        assert eval cg_ativa == ENCONTRO_PROGRAMAS[programa]["cg"] + "_azul"
        if eval rw_namoro.CAPTURA:
            pause 0.8
            screenshot rw_insp.cap("nm_final_" + programa)
        click "Quero namorar você."
        advance until screen "choice" timeout 30
        assert eval cg_ativa == "encontro_sim_azul"
        if eval rw_namoro.CAPTURA:
            pause 0.8
            screenshot rw_insp.cap("nm_sim_" + programa)
        click id "choice_opcao_0"
        # O desenho é entregue ainda sob o poste: a ilustração da noite fica, e o dia não volta.
        advance until eval "O desenho" in _last_say_what timeout 30
        assert eval cg_ativa == "encontro_sim_azul"
        assert eval renpy.showing("black") and not renpy.showing("joice")
        if eval rw_namoro.CAPTURA:
            pause 0.5
            screenshot rw_insp.cap("nm_desenho_" + programa)
        advance until eval "O ponto está vazio" in _last_say_what timeout 30
        assert eval cg_ativa is None and renpy.showing("bg ponto_noite") and renpy.showing("joice")
        assert eval (game_hour, game_minute) == ((22, 20) if programa == "cinema" else (21, 10))
        if eval rw_namoro.CAPTURA:
            pause 0.8
            screenshot rw_insp.cap("nm_ponto_" + programa)
        advance until screen "choice" timeout 30
        assert eval renpy.showing("bg ponto_noite_onibus") and rw_namoro_menu()[0] == ("Vou no próximo." if programa == "casa" else "Fica. Pega o próximo.")
        if eval rw_namoro.CAPTURA:
            pause 0.8
            screenshot rw_insp.cap("nm_onibus_" + programa)
        click id "choice_opcao_0"
        advance until screen "choice" timeout 30
        if eval rw_namoro.CAPTURA:
            pause 3.2
            screenshot rw_insp.cap("nm_deixa_" + programa)
        click "Posso te beijar?"
        advance until eval "beijo curto" in _last_say_what timeout 60
        assert eval cg_ativa == "beijo_azul"
        if eval rw_namoro.CAPTURA:
            screenshot rw_insp.cap("nm_beijo_" + programa)
        advance until eval "Errei o" in _last_say_what timeout 30
        assert eval cg_ativa == "beijo_azul_abertos"
        if eval rw_namoro.CAPTURA:
            screenshot rw_insp.cap("nm_beijo_abertos_" + programa)
        advance until screen "choice" timeout 30
        assert eval cg_ativa is None and renpy.showing("joice") and renpy.showing("bg ponto_noite")
        if eval rw_namoro.CAPTURA:
            pause 0.8
            screenshot rw_insp.cap("nm_treinar_" + programa)
        click id "choice_opcao_0"
        advance until screen "choice" timeout 30
        click "Está."
        advance until eval "esquina" in _last_say_what timeout 30
        advance until screen "choice" timeout 30
        if eval rw_namoro.CAPTURA:
            pause 0.8
            screenshot rw_insp.cap("nm_quarto_" + programa)
        click id "choice_opcao_0"
        advance until eval "no telefone" in _last_say_what timeout 30
        assert eval renpy.showing("bg quarto_noite") and renpy.get_screen("chamada_recebida_aviso")
        if eval rw_namoro.CAPTURA:
            pause 0.4
            screenshot rw_insp.cap("nm_ligacao_" + programa)
        advance until screen "choice" timeout 30
        if eval rw_namoro.CAPTURA:
            pause 0.4
            screenshot rw_insp.cap("nm_ligacao_menu_" + programa)
        click id "choice_opcao_0"
        advance until screen "choice" timeout 30
        click id "choice_opcao_0"
        advance until screen "choice" timeout 30
        click id "choice_opcao_0"
        advance until "Fim do teste do encontro." timeout 30
        assert eval namorando() and cg_ativa is None and show_clock
        assert eval cg_guarda_disparos == []

    # Três respostas longas na pendência: a lista fica abaixo do rosto dela.
    testcase pendencia_deixa_o_rosto_livre:
        parameter programa = ["praca", "orla", "orla_noite", "cinema", "casa", "mostra"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_namoro.base("saude")
        $ rw_namoro.historico("esquecido")
        $ encontro_marcado = {"programa": programa, "hora": ENCONTRO_PROGRAMAS[programa]["horas"][0], "objeto": "nada", "semana": 6}
        $ renpy.pop_call()
        run Jump("rw_namoro_encontro")
        advance until screen "choice" timeout 30
        click id "choice_opcao_0"
        advance until eval any("ter deixado isso no ar" in c for c in rw_namoro_menu()) timeout 30
        pause 0.3
        # Cada resposta cabe em uma linha; duas linhas subiriam a lista até o rosto.
        assert eval all(len(renpy.get_widget("choice", "choice_texto_%d" % i).get_layout().lines) == 1 for i in range(3))
        pause 3.2  # ela termina de chegar
        if eval rw_namoro.CAPTURA:
            screenshot rw_insp.cap("nm_pendencia_" + programa, maior)

label rw_namoro_quarto:
    scene bg quarto_noite
    "Fim do teste do quarto."
    return

label rw_namoro_semanas:
    call encontro_do_fim_de_semana(5) from _rw_namoro_s5
    call encontro_do_fim_de_semana(6) from _rw_namoro_s6
    call encontro_do_fim_de_semana(7) from _rw_namoro_s7
    "Fim do teste das semanas."
    return

# Campanha inteira pelo piloto, com os minutos, a energia e as janelas de verdade. A conta da sopa é feita
# até o fim sem Joice, sem nenhuma conversa com ela pelo celular, que é o caso mais apertado. Ainda assim
# dá para chegar a 10 de afinidade e a 60 de histórico, convidar na última ocasião e ouvir o sim.
init 30 python in rw_alcance:
    import types
    from store import *
    import store

    # Só anota durante o teste de alcance (None fora dele).
    diario = types.SimpleNamespace(linhas=None)

    def _anotar(evento, favor_id, item_id):
        if diario.linhas is not None and not store.encontros_feitos:
            diario.linhas.append((store.im_semana_atual, favor_id, evento, get_friendship_point("joice"), encontro_historico()))

    FAVORES_EVENTOS.append(_anotar)

    def semana_dos_dois():
        """A primeira semana com 10 de afinidade e 60 de histórico ao mesmo tempo, antes de qualquer encontro."""
        return next((s for s, _f, _e, a, h in diario.linhas if a >= 10 and h >= 60), None)

testsuite namoro_alcance:
    after testcase:
        $ rw_alcance.diario.linhas = None
        $ autopiloto.desligar()

    testcase dez_e_sessenta_sem_joice_na_sopa:
        parameter rota = ["saude", "startup", "corporativo"]
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ rw_alcance.diario.linhas = []
        $ autopiloto.ligar(rota, "primeira", forcar=["Quero namorar você."] + RW_COV_FORCAR, mapa="favores", favores=autopiloto.alvos_de(("conta_sopa",) + FAVORES_COM_JOICE), joice=True)
        run Start()
        pause until eval autopiloto.terminou() timeout 1800
        assert eval favor_estado("conta_sopa")["concluido"] and not sopa_com_joice()
        assert eval rw_alcance.semana_dos_dois() is not None and rw_alcance.semana_dos_dois() <= 8
        assert eval encontros_feitos[0]["historico"] == 60 and namorando()
