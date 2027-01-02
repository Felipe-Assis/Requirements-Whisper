# As cenas do robô e o largo da Rua da Ladeira: a missão inteira pela última semana, a laje aceita e recusada, o
# horário, quem passa pelo largo, o Pingo no jogo do pombo, save no meio e as capturas dos planos.
# O jogo da tira tem suíte própria (tests/evo_robo.rpy). As capturas saem com RW_ROBO_DIR.

init 999 python in rw_ld:
    import types
    import store
    renpy = store.renpy
    estado = types.SimpleNamespace(ativo=False, prefere=(), passos=0, para=None, ouvido=[], parar=0, fotos=set(), fundos=[])

    def ligar(prefere=(), para=None, parar=0):
        """para: trecho de fala em que o piloto larga o controle. parar: quantas vezes ele aperta "Parar por agora"."""
        estado.ativo, estado.prefere, estado.passos, estado.para, estado.ouvido = True, tuple(prefere), 0, para, []
        estado.parar, estado.fotos, estado.fundos = parar, set(), []

    def desligar():
        estado.ativo = False

    def igual(antes, agora):
        assert antes == agora, (antes, agora)
        return True

    mostrar_local = store.im_mostrar_local

    def anota_fundo(*a, **k):
        mostrar_local(*a, **k)
        estado.fundos.append(renpy.get_attributes("bg")[0])

    def espiar(sim):
        """Anota também o primeiro fundo de cada chegada, que a cena troca antes de a pessoa tocar."""
        store.im_mostrar_local = anota_fundo if sim else mostrar_local

    def so_luz(sufixo):
        """Toda imagem da ladeira desde ligar() tem esta luz."""
        ruas = {f for f in estado.fundos if "ladeira" in f}
        assert ruas and all(f.endswith(sufixo) for f in ruas), ruas
        return True

    def ouviu(trecho):
        return any(trecho in f for f in estado.ouvido)

    def passo():
        if not estado.ativo or renpy.context()._menu:
            return
        estado.passos += 1
        if estado.passos > 3000:
            estado.ativo = False
            raise AssertionError("A visita não termina. Últimas falas: %r" % estado.ouvido[-4:])
        if renpy.showing("yasmin") or renpy.showing("samuel"):
            estado.fotos.add(store.foto_bloqueio())
        fundo = renpy.get_attributes("bg")
        if fundo:
            estado.fundos.append(fundo[0])
        if renpy.get_screen("say"):
            fala = renpy.get_widget("say", "what")
            fala = fala.get_all_text() if fala else ""
            if fala and estado.ouvido[-1:] != [fala]:
                estado.ouvido.append(fala)
            if estado.para and estado.para in fala:
                estado.ativo = False
                return
        if renpy.get_screen("robo_tela") and estado.parar and store.robo_estado["vez"] > 2:
            estado.parar -= 1
            renpy.end_interaction(("sai",))
        elif renpy.get_screen("robo_tela") or renpy.get_screen("robo_fim"):
            renpy.end_interaction(store.rw_robo.jogada())
        elif renpy.get_screen("ladeira_chao"):
            if estado.para == "chao":
                estado.ativo = False
                return
            tela = renpy.get_screen("ladeira_chao")
            opcoes = store.ladeira_jogada(tela.scope["tipo"], tela.scope["escolha"], tela.scope["passo"])[2]
            renpy.end_interaction(next((k for k, _ in opcoes if k in estado.prefere), opcoes[0][0]))
        elif renpy.get_screen("cenario_endereco"):
            renpy.end_interaction(True)
        elif renpy.get_screen("choice"):
            itens = [i for i in renpy.get_screen("choice").scope.get("items", ()) if i.action is not None]
            if itens:
                legendas = [str(i.caption) for i in itens]
                estado.ouvido.append(" / ".join(legendas))
                k = next((k for k, l in enumerate(legendas) if any(p in l for p in estado.prefere)), 0)
                renpy.end_interaction(itens[k].action())
        elif renpy.get_screen("ladeira_camera"):
            if estado.para == "ladeira_camera":
                estado.ativo = False
            else:
                renpy.end_interaction(True)
        elif renpy.get_screen("say"):
            renpy.end_interaction(True)

    def passeio_de_noite():
        """Só as cenas da noite, sem as da tarde."""
        noite, tarde = ([c for c in store.LADEIRA_COISAS[p] if ouviu(c)] for p in ("noite", "dourada"))
        assert len(noite) == 2 and not tarde, (noite, tarde)
        return True

    store.config.periodic_callbacks.append(passo)

    def opcao(alvo, semana):
        return next((o for o in store.im_opcoes(semana, todas=True) if o["alvo"] == alvo), None)

    def pode(op, motivo):
        """A opção está aberta, ou fechada pelo motivo esperado."""
        assert motivo in (op["motivo"] or ""), op["motivo"]
        return op["motivo"] is None

    def visitas(rota):
        """{semana: quem} com a agenda de cada semana, sem encontro anterior."""
        return {s: store.ladeira_visitante() for s in range(1, 9) if por_na_semana(s)}

    def por_na_semana(s):
        store.im_semana_atual = s
        store.im_bloco_atual = "principal"
        return True

default rw_ld_fim = False
default rw_ld_letreiro_de_novo = False
default rw_ld_etapas = ()

label rw_ld_missao(semana):
    $ renpy.dynamic("ld_etapa")
    $ rw_ld_etapas = ()
    $ im_iniciar(semana)
    $ rw_ld_etapas += (("inicio", game_hour * 60 + game_minute),)
    call im_executar(semana, ("acao", "favor_pontes_sala", "favor", "robo:preparar"))
    $ rw_ld_etapas += (("sala", game_hour * 60 + game_minute),)
    call im_executar(semana, ("acao", "favor_ladeira_largo", "favor", "robo:retorno"))
    $ rw_ld_etapas += (("largo", game_hour * 60 + game_minute),)
    call im_executar(semana, ("acao", "favor_pontes_entrada", "favor", "robo:continuidade"))
    $ rw_ld_fim = True
    "Fim da missão de teste."
    return

# No teste, o piloto liga depois do Call: ligado antes, ele avançaria a cena que está embaixo.
label rw_ld_etapa(semana, etapa, poi):
    $ rw_ld_fim = False
    call im_executar(semana, ("acao", poi, "favor", "robo:" + etapa))
    $ rw_ld.desligar()
    $ rw_ld_fim = True
    "Fim da etapa de teste."
    return

# Porta, passeio e missão no mesmo dia.
label rw_ld_porta:
    call im_visitar(6, "favor_ladeira_largo")
    "Entrou pela porta."
    call im_executar(6, ("acao", "favor_ladeira_largo", "visita_publica", "favor_ladeira_largo"))
    call im_executar(6, ("acao", "favor_ladeira_largo", "favor", "robo:retorno"))
    $ rw_ld_fim = True
    "Fim da porta de teste."
    return

label rw_ld_passeio:
    $ rw_ld_fim = False
    call im_executar(im_semana_atual, ("acao", "favor_ladeira_largo", "visita_publica", "favor_ladeira_largo"))
    $ rw_ld.desligar()
    $ rw_ld_fim = True
    "Fim do passeio de teste."
    return

label rw_ld_descida:
    "Antes da porta."
    call im_visitar(6, "favor_ladeira_largo")
    menu:
        "Entrou pela porta."
        "Ficar":
            pass
    return

label rw_ld_letreiro:
    call ladeira_chegada
    "Primeira fala do largo."
    call ladeira_chegada
    $ rw_ld_letreiro_de_novo = renpy.get_screen("lugar_titulo") is not None
    "Fim da chegada de teste."
    return

# Pelo caminho do jogo, com a viagem e o aceite da etapa.
label rw_ld_ate_o_largo:
    $ favor_iniciar("robo")
    $ favor_retornar("robo", "preparar")
    $ im_iniciar(6)
    call im_executar(6, ("acao", "favor_ladeira_largo", "favor", "robo:retorno"))
    "Fim da ida de teste."
    return

label rw_ld_laje:
    call favor_robo_laje
    $ rw_ld_fim = True
    "Fim da laje de teste."
    return

testsuite evo_ladeira:
    setup:
        $ renpy._rw_ld_timeout = _test.timeout
        $ _test.timeout = 30

    teardown:
        $ _test.timeout = renpy._rw_ld_timeout

    before testcase:
        $ renpy._rw_ld_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False, False)
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ joice_conhecida, contato_joice, joice_intro_vista = True, True, True
        $ joice_entrada_semana = 1
        $ rw_player_reward_offered = True
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0
        $ rw_ld_fim = False

    after testcase:
        # As suítes rodam sem a espera do letreiro (evo_lugar_titulo.rpy).
        $ LUGAR_TITULO_TEMPO = 0
        $ HUD_TEMPO = 1.0
        $ hud_avisos_limpar()
        $ rw_ld.desligar()
        $ rw_ld.espiar(False)
        run Hide("favor_aceito_aviso")
        run Hide("favor_concluido_aviso")
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento = renpy._rw_ld_prefs

    # Quem só descobre o convite na última semana faz tudo no mesmo dia, subindo à laje ou não.
    testcase missao_na_ultima_semana:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter sobe = [True, False]
        $ chosen_job = rota
        $ rw_ld.ligar(("Fiz um aplicativo", "Mostrar") if sobe else ("Eu espero aqui embaixo",))
        run Call("rw_ld_missao", 8)
        pause until eval rw_ld_fim timeout 40
        assert eval favor_estado("robo")["concluido"] and set(favor_estado("robo")["etapas"]) == {"preparar", "retorno", "continuidade"}
        assert eval rw_ld_etapas[-1][1] <= 19 * 60 + 30
        assert eval favor_historia_valor("robo", "laje") == ("subiu" if sobe else "ficou")
        assert eval rw_ld.ouviu("Hoje eu levo o giz lá pra cima") and rw_ld.ouviu("O VARAL SUMIU!!") and rw_ld.ouviu("Desta vez é para você")
        assert eval rw_ld.ouviu("Tu não, Bento!") == sobe and rw_ld.ouviu("dois gritos juntos") != sobe
        assert eval rw_ld.ouviu({"saude": "pela ponte", "startup": "De lá ninguém te vê, ó!", "corporativo": "Que nem ônibus!"}[rota]) == sobe
        assert eval robo_estado is None and favores_ctx is None
        # Com criança em cena, o celular não fotografa; no fim, volta ao que era.
        assert eval rw_ld.estado.fotos == {"pedido"} and foto_restricao is None
        # Fica no mural e na lembrança, e em mais nada.
        assert eval finais_favores() == [] and not rw_player_reward_available()
        assert eval favor_historia_recordacao("robo")

    # A missão da Yasmin sai das contas e as outras continuam como eram.
    testcase so_a_missao_fica_fora_das_contas:
        python hide:
            for f in FAVORES:
                store.favores_dados = {}
                favor_iniciar(f)
                store.favores_dados[f]["concluido"] = True
                assert favor_estado(f)["concluido"], f
                assert finais_favores() == ([] if f in ("robo", "convite_joice") else [f]), (f, finais_favores())
                assert bool(rw_player_reward_available()) == (f != "robo"), f
            # O convite repetido na mesma semana continua fechado para os outros; copa e robô olham a etapa.
            store.favores_dados = {}
            im_iniciar(5)
            for f in FAVORES_HISTORIAS:
                poi = "favor_pontes_sala"
                alvo = f + ":preparar"
                im_registro_bloco(5)["acoes"].append((poi, "favor", alvo))
                assert im_ja_feita(5, "favor", poi, alvo) == (f not in ("robo", "copa_aterro")), f

    # Parar guarda a tira: a volta é de graça na mesma semana e em outra.
    testcase parar_e_voltar:
        parameter volta_em = [6, 7]
        $ chosen_job = "startup"
        $ favor_iniciar("robo")
        $ favor_retornar("robo", "preparar")
        $ im_iniciar(6)
        $ im_local = "favor_ladeira_largo"
        $ set_time(14, 0)
        run Call("rw_ld_etapa", 6, "retorno", "favor_ladeira_largo")
        $ rw_ld.ligar(parar=1)
        pause until eval rw_ld_fim timeout 60
        assert eval rw_ld.ouviu("Giz só sai com chuva") and robo_estado and not _fetapa("robo", "retorno") and foto_restricao is None
        if eval volta_em != 6:
            $ im_iniciar(volta_em)
            $ im_local = "favor_ladeira_largo"
            $ set_time(14, 0)
        $ rw_ld_antes = (im_minutos, energia_semana, game_hour, game_minute)
        assert eval rw_ld.opcao("robo:retorno", volta_em)["motivo"] is None and favor_base("robo:retorno")["min"] == 0
        run Call("rw_ld_etapa", volta_em, "retorno", "favor_ladeira_largo")
        $ rw_ld.ligar(("Subir com eles", "Só olhar"))
        pause until eval _fetapa("robo", "retorno") and rw_ld_fim timeout 60
        assert eval rw_ld.igual(rw_ld_antes, (im_minutos, energia_semana, game_hour, game_minute))
        assert eval ladeira_primeira_semana() == min(volta_em + 1, 8)
        assert eval rw_ld.ouviu("Aí, tu voltou! Ainda dá pra ver o xis, ó.") and not rw_ld.ouviu("Samuca, tu vai riscando")

    # Na semana 8 não há outra: só começa quem tem tempo para as duas visitas, e quem para no largo termina depois das 19h.
    testcase ultima_semana_no_limite:
        $ chosen_job = "corporativo"
        $ im_iniciar(8)
        $ im_local = "favor_pontes_sala"
        $ im_minutos = 240
        $ set_time(18, 45)
        assert eval "duas visitas" in rw_ld.opcao("robo:preparar", 8)["motivo"]
        $ set_time(18, 30)
        assert eval rw_ld.opcao("robo:preparar", 8)["motivo"] is None
        $ im_minutos = 30
        assert eval "duas visitas" in rw_ld.opcao("robo:preparar", 8)["motivo"]
        $ im_semana_atual = 7
        assert eval ladeira_motivo("robo:preparar", 18 * 60 + 45) is None
        $ im_semana_atual = 8
        $ im_minutos = 240
        run Call("rw_ld_etapa", 8, "preparar", "favor_pontes_sala")
        $ rw_ld.ligar()
        pause until eval rw_ld_fim timeout 60
        assert eval _fetapa("robo", "preparar") and rw_ld.opcao("robo:retorno", 8)["motivo"] is None
        run Call("rw_ld_etapa", 8, "retorno", "favor_ladeira_largo")
        $ rw_ld.ligar(("Eu espero",), parar=1)
        pause until eval rw_ld_fim and not rw_ld.estado.parar timeout 60
        assert eval not _fetapa("robo", "retorno") and game_hour * 60 + game_minute > LADEIRA_CHEGADA_ATE
        # Fora da missão a rua é de noite: outra luz, outras observações e ninguém com a pipa.
        assert eval ladeira_luz() == "_noite" and rw_ld.opcao("robo:retorno", 8)["motivo"] is None
        $ rw_ld.espiar(True)
        $ rw_ld_fim = False
        run Call("rw_ld_passeio")
        $ rw_ld.ligar()
        pause until eval rw_ld_fim timeout 60
        assert eval rw_ld.so_luz("_noite") and rw_ld.passeio_de_noite()
        # A volta é de graça e mantém a luz da rua desde o primeiro fundo.
        $ rw_ld_antes = (im_minutos, energia_semana, game_hour, game_minute)
        run Call("rw_ld_etapa", 8, "retorno", "favor_ladeira_largo")
        $ rw_ld.ligar(("Eu espero",))
        pause until eval favor_estado("robo")["concluido"] and rw_ld_fim timeout 60
        assert eval rw_ld.igual(rw_ld_antes, (im_minutos, energia_semana, game_hour, game_minute))
        assert eval rw_ld.so_luz("_noite") and ladeira_luz() == "_noite"

    # Quem parou na sala e gastou o dia termina a sala de graça, e a Aline só convida para subir se ainda dá.
    testcase parou_na_sala_na_ultima_semana:
        parameter (hora, livres, passeia, fala, motivo) = [((18, 30), 240, True, "Já escureceu, hoje não dá", "até as 19h"), ((18, 30), 240, False, "Hoje eu levo o giz", ""), ((16, 0), 60, True, "Hoje não dá mais tempo", "Falta tempo"), ((16, 0), 60, False, "Hoje eu levo o giz", "")]
        $ chosen_job = "startup"
        $ im_iniciar(8)
        $ im_local = "favor_pontes_sala"
        $ im_minutos = livres
        $ set_time(*hora)
        run Call("rw_ld_etapa", 8, "preparar", "favor_pontes_sala")
        $ rw_ld.ligar(parar=1)
        pause until eval rw_ld_fim timeout 60
        assert eval robo_estado["tira"] == "sala" and im_minutos == livres - 30
        if eval passeia:
            $ rw_ld.espiar(True)
            $ rw_ld_fim = False
            run Call("rw_ld_passeio")
            $ rw_ld.ligar()
            pause until eval rw_ld_fim timeout 60
            assert eval im_minutos == livres - 45 and rw_ld.so_luz("_noite" if hora[0] == 18 else "ladeira_largo")
            if eval hora[0] == 18:
                assert eval rw_ld.passeio_de_noite()
        $ rw_ld_antes = (im_minutos, energia_semana, game_hour, game_minute)
        assert eval rw_ld.opcao("robo:preparar", 8)["motivo"] is None
        run Call("rw_ld_etapa", 8, "preparar", "favor_pontes_sala")
        $ rw_ld.ligar()
        pause until eval _fetapa("robo", "preparar") and rw_ld_fim timeout 60
        assert eval rw_ld.igual(rw_ld_antes, (im_minutos, energia_semana, game_hour, game_minute))
        assert eval [f for f in ("Já escureceu, hoje não dá", "Hoje não dá mais tempo", "Hoje eu levo o giz") if rw_ld.ouviu(f)] == [fala]
        assert eval rw_ld.igual(bool(motivo), not rw_ld.pode(rw_ld.opcao("robo:retorno", 8), motivo))

    # Salvar, carregar, voltar e seguir no meio da descida da pipa, para quem entra pela porta.
    testcase descida_pela_porta:
        parameter jeito = ["toque", "pular"]
        $ renpy._rw_ld_pula = _preferences.skip_unseen
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ LUGAR_TITULO_TEMPO = 1.5
        $ chosen_job = "saude"
        $ im_iniciar(6)
        $ im_local = "favor_pontes_entrada"
        $ set_time(14, 0)
        run Call("rw_ld_descida")
        pause until "Antes da porta."
        advance until screen "ladeira_camera" timeout 10
        run FileSave("evo_ladeira", confirm=False)
        pause until screen "choice" timeout 15
        assert eval ladeira_chegou and lugar_titulos.vistos == ("ladeira",)
        run FileLoad("evo_ladeira", confirm=False)
        pause until screen "ladeira_camera" timeout 10
        assert eval ladeira_chegou and renpy.showing("bg favor_ladeira_largo") and lugar_titulos.vistos == ()
        run Rollback() until "Antes da porta." timeout 10
        assert eval not ladeira_chegou and not renpy.get_screen("ladeira_camera")
        advance until screen "ladeira_camera" timeout 10
        if eval jeito == "pular":
            $ _preferences.skip_unseen = True
            run Skip()
        else:
            keysym "K_RETURN" until eval not renpy.get_screen("ladeira_camera") timeout 10
        pause until screen "choice" timeout 10
        assert eval not renpy.get_screen("ladeira_camera") and not renpy.get_screen("lugar_titulo") and not cam_ativo
        assert eval ladeira_chegou and lugar_titulos.vistos == ("ladeira",) and renpy.showing("bg favor_ladeira_largo")
        $ _preferences.skip_unseen = renpy._rw_ld_pula
        $ renpy.unlink_save("evo_ladeira")

    # Quem entra pela porta vê a chegada uma vez só, e ela é a do largo.
    testcase porta_passeio_missao:
        $ chosen_job = "saude"
        $ favor_iniciar("robo")
        $ favor_retornar("robo", "preparar")
        $ im_iniciar(6)
        $ im_local = "favor_pontes_entrada"
        $ set_time(14, 0)
        $ LUGAR_TITULO_TEMPO = 1.5
        run Call("rw_ld_porta")
        pause until screen "lugar_titulo" timeout 10
        assert eval renpy.get_screen("lugar_titulo").scope["lugar"] == "ladeira"
        pause until screen "say" timeout 10
        assert "Entrou pela porta."
        assert eval ladeira_chegou and lugar_titulos.vistos == ("ladeira",) and renpy.showing("bg favor_ladeira_largo")
        # Depois da descida e no painel, o largo continua se mexendo. A suíte desliga as transições, e sem elas ele para.
        $ _preferences.transitions, persistent.vida_movimento = 2, True
        run Function(renpy.restart_interaction)
        pause 0.3
        $ rw_ld_largo = rw_vivo_pontos()
        pause 0.8
        assert eval len([p for p in ar_pecas() if p.ligado]) >= 7 and rw_mede_plano("largo", rw_ld_largo, "porta")
        run Show("im_interior", semana=6)
        pause 0.3
        $ rw_ld_largo = rw_vivo_pontos()
        pause 0.8
        assert eval renpy.get_screen("im_interior") and rw_mede_plano("largo", rw_ld_largo, "painel")
        run Hide("im_interior")
        $ _preferences.transitions = 0
        $ rw_ld.ligar(("Eu espero",))
        pause until eval rw_ld_fim timeout 60
        assert eval lugar_titulos.vistos == ("ladeira",) and _fetapa("robo", "retorno")

    # Uma semana antes da última, o largo espera a semana seguinte; a continuidade também.
    testcase semanas_e_horario:
        $ chosen_job = "corporativo"
        $ im_iniciar(4)
        assert eval favor_etapa_bloqueio(favor_alvo("robo:preparar")) is None
        $ favor_iniciar("robo")
        $ favor_retornar("robo", "preparar")
        assert eval favor_etapa_bloqueio(favor_alvo("robo:retorno")) == "espera"
        $ im_semana_atual = 5
        assert eval favor_etapa_bloqueio(favor_alvo("robo:retorno")) is None
        assert eval favor_etapa_bloqueio(favor_alvo("robo:continuidade")) == "conclusao"
        $ im_local = "favor_ladeira_largo"
        $ im_minutos = 240
        $ set_time(19, 0)
        assert eval rw_ld.opcao("robo:retorno", 5)["motivo"] is None
        $ set_time(19, 1)
        assert eval "até as 19h" in rw_ld.opcao("robo:retorno", 5)["motivo"]
        $ set_time(12, 0)
        assert eval ladeira_luz() == "" and "até as 19h" in ladeira_sub(FAVORES_SALAS["favor_ladeira_largo"])
        $ set_time(17, 40)
        assert eval ladeira_luz() == "_dourada" and favor_sala_bg("favor_ladeira_largo", 5) == "favor_ladeira_largo_dourada"
        $ set_time(19, 20)
        assert eval ladeira_luz() == "_noite"
        $ set_time(19, 0)
        assert eval ladeira_luz() == "_noite" and favor_sala_bg("favor_ladeira_largo", 5) == "favor_ladeira_largo_noite"

    # Na primeira chegada o letreiro aparece e some antes da fala; na segunda, não aparece.
    testcase letreiro_uma_vez:
        parameter (movimento, transicoes) = [(True, 2), (True, 0), (False, 2), (False, 0)]
        $ persistent.vida_movimento = movimento
        $ _preferences.transitions = transicoes
        $ chosen_job = "saude"
        $ im_iniciar(3)
        $ set_time(14, 0)
        $ LUGAR_TITULO_TEMPO = 3.6
        run Jump("rw_ld_letreiro")
        pause until screen "lugar_titulo" timeout 10
        assert "Rua da Ladeira"
        assert not screen "say"
        pause until screen "say" timeout 10
        assert not screen "lugar_titulo"
        assert eval lugar_titulos.vistos == ("ladeira",)
        advance until "Fim da chegada de teste." timeout 10
        assert eval lugar_titulos.vistos == ("ladeira",) and not rw_ld_letreiro_de_novo
        assert eval not set(LUGAR_TITULOS) - set(MAPA_LUGARES) - {"ladeira", "padaria", "campo"}

    # Favor aceito, conquista e jogo salvo não cobrem a chegada: entram depois do letreiro. O nome no alto é o do largo.
    testcase avisos_esperam_a_chegada:
        $ chosen_job = "corporativo"
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ LUGAR_TITULO_TEMPO = 3.6
        $ HUD_TEMPO = 30.0
        $ hud_avisos_limpar()
        $ rw_ld.ligar(para="ladeira_camera")
        run Call("rw_ld_ate_o_largo")
        pause until eval not rw_ld.estado.ativo and renpy.get_screen("ladeira_camera") timeout 30
        $ hud_notificar("Jogo salvo")
        assert eval hud_avisos_esperam() and hud_fila.itens
        pause until screen "lugar_titulo" timeout 10
        assert eval renpy.get_screen("lugar_titulo").scope["lugar"] == "ladeira"
        assert eval hud_avisos_esperam() and hud_fila.itens
        pause until screen "say" timeout 10
        assert eval not hud_avisos_esperam() and any(a["nome"] == "Jogo salvo" for a in hud_fila.itens)
        assert eval hud_local_dados()["nome"] == "Rua da Ladeira · largo"

    testcase recusar_nao_fecha_o_largo:
        $ chosen_job = "saude"
        $ im_iniciar(4)
        run Call("rw_ld_etapa", 4, "preparar", "favor_pontes_sala")
        $ rw_ld.ligar(("Recusar este favor",))
        pause until eval rw_ld_fim timeout 60
        assert eval rw_ld.ouviu("Com esse joelho") and favor_historia_valor("robo", "convite") == "recusado" and not favor_aceito("robo")
        assert eval rw_ld.estado.fotos == {"pedido"} and foto_restricao is None
        assert eval favor_etapa_bloqueio(favor_alvo("robo:preparar")) == "recusado"
        # A rua é de todo mundo. A missão e a conversa das crianças, não.
        $ contato_favor_bento = True
        $ jogos_recorde = {"pombo": 3}
        $ rw_ld_fim = False
        run Call("rw_ld_passeio")
        $ rw_ld.ligar()
        pause until eval rw_ld_fim timeout 60
        assert eval ladeira_chegou and not rw_ld.estado.fotos and not rw_ld.ouviu("Pingo") and not favor_historia_recordacao("robo")

    # Um conhecido por semana, uma vez, fora de noite, e nunca quem a agenda põe em outro lugar.
    testcase quem_passa:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ set_time(14, 0)
        $ rw_ld_quem = rw_ld.visitas(rota)
        python hide:
            esperado = {4: "co_solicitante", 5: "favor_ademar", 6: "npc_roommate", 7: "st_npc_rayane"}
            for s, cid in store.rw_ld_quem.items():
                assert cid in (None, esperado.get(s)), (s, cid)
                store.im_semana_atual = s
                fora = cid is None and s in esperado
                assert not fora or esperado[s] in ladeira_ocupados(s) | set(favor_locais(s)), (s, esperado[s])
        $ im_semana_atual = 5
        $ set_time(20, 0)
        assert eval ladeira_visitante() is None
        $ set_time(14, 0)
        assert eval ladeira_visitante() == "favor_ademar" and ladeira_sub(FAVORES_SALAS["favor_ladeira_largo"]) == "tem gente na birosca"
        $ rw_ld_agenda = ladeira_ocupados
        $ ladeira_ocupados = lambda semana: {"favor_ademar"}
        assert eval ladeira_visitante() is None
        $ ladeira_ocupados = rw_ld_agenda
        $ favor_iniciar("cineclube")
        assert eval ladeira_visitante() == ("favor_ademar" if "favor_ademar" not in favor_locais(5) else None)

    testcase encontro_acontece_uma_vez:
        parameter (semana, trecho) = [(4, "Então é ali que eu almoço"), (5, "última vez"), (6, "senão vira fila"), (7, "Agora eu paro o quanto eu quiser")]
        $ chosen_job = "saude"
        $ im_iniciar(semana)
        $ im_local = "favor_pontes_entrada"
        $ set_time(12, 0)
        $ rw_ld_quem = ladeira_visitante()
        assert eval rw_ld_quem is not None
        $ rw_ld.ligar()
        run Jump("rw_ld_passeio")
        pause until eval rw_ld_fim timeout 60
        assert eval rw_ld.ouviu(trecho) and ladeira_encontros == {rw_ld_quem: semana}
        assert eval ladeira_visitante() is None
        assert eval not any(renpy.showing(t) for t in ("co_solicitante", "favor_ademar", "npc_roommate", "st_npc_rayane", "yasmin", "samuel"))
        $ im_semana_atual = 7
        assert eval ladeira_salgado_em_casa() == (semana == 6)
        assert eval ("salgado" in {o["id"] for o in favor_objetos_visiveis("favor_republica_cozinha")}) == (semana == 6)
        $ im_semana_atual = 8
        assert eval ladeira_encontros == {rw_ld_quem: semana} and not (semana == 6 and ladeira_salgado_em_casa())

    # Sem recorde não se ouve nada; perdendo ou empatando com o Pingo, a resposta do Samuel muda.
    testcase pingo_no_pombo:
        parameter (recorde, bento, resposta) = [(None, True, "O Pingo fez"), (0, True, "O Pingo fez"), (9, True, "O Pingo fez"), (10, True, "O Pingo fez"), (10, False, "O Pingo fez"), (9, True, "Hoje eu só")]
        $ chosen_job = "startup"
        $ im_iniciar(8)
        $ im_local = "favor_pontes_entrada"
        $ set_time(14, 0)
        $ favor_iniciar("robo")
        $ favor_retornar("robo", "preparar")
        $ favor_retornar("robo", "retorno")
        $ contato_favor_bento = bento
        $ jogos_recorde = {} if recorde is None else {"pombo": recorde}
        $ rw_ld_conta = resposta == "O Pingo fez"
        $ rw_ld.ligar((resposta, "Hoje eu só vim"))
        run Jump("rw_ld_passeio")
        pause until eval rw_ld_fim timeout 60
        assert eval rw_ld.ouviu("Hoje o robô não trabalha") == (recorde is not None and bento) == ladeira_pombo_falado
        assert eval rw_ld.ouviu("Tu perdeu pro Pingo?") == (rw_ld_conta and recorde in (0, 9))
        assert eval rw_ld.ouviu("Ele vai querer revanche") == (bento and recorde == 10)
        assert eval rw_ld.ouviu("O xis tá sempre") == (not rw_ld_conta)
        assert eval rw_ld.estado.fotos == {"pedido"} and foto_restricao is None
        assert eval not ladeira_pombo_pode()

    testcase noite_sem_criancas:
        $ chosen_job = "corporativo"
        $ im_iniciar(8)
        $ im_local = "favor_pontes_entrada"
        $ favor_iniciar("robo")
        $ favor_retornar("robo", "preparar")
        $ favor_retornar("robo", "retorno")
        $ contato_favor_bento = True
        $ jogos_recorde = {"pombo": 12}
        $ set_time(20, 0)
        $ rw_ld.ligar()
        run Jump("rw_ld_passeio")
        pause until eval rw_ld_fim timeout 60
        assert eval rw_ld.ouviu("televisão passa o jogo sem som") or rw_ld.ouviu("cadeiras são empilhadas")
        assert eval not rw_ld.ouviu("Samuca") and not ladeira_pombo_falado

    # A vista: sem fala, o toque segue. Salvar ali e carregar devolve o mesmo quadro, e a cena termina.
    testcase laje_salva_e_volta:
        parameter (movimento, transicoes) = [(True, 2), (True, 0), (False, 2)]
        $ chosen_job = "corporativo"
        $ persistent.vida_movimento = movimento
        $ _preferences.transitions = transicoes
        $ set_time(16, 0)
        $ rw_ld.ligar(para="Terceiro degrau")
        run Jump("rw_ld_laje")
        pause until eval not rw_ld.estado.ativo timeout 30
        advance until eval renpy.showing("bg ladeira_laje") timeout 10
        assert not screen "say"
        run FileSave("evo_ladeira", confirm=False)
        advance until screen "say"
        assert eval renpy.showing("bg ladeira_laje")
        run FileLoad("evo_ladeira", confirm=False)
        pause until eval renpy.showing("bg ladeira_laje") and not renpy.get_screen("say") timeout 10
        $ rw_ld.ligar(("Só olhar",))
        pause until eval rw_ld_fim timeout 60
        assert eval rw_ld.ouviu("correndo pra pegar a roupa") and rw_ld.ouviu("Dei uma fugida")
        $ renpy.unlink_save("evo_ladeira")

    testcase capturas:
        parameter maior = [False, True]
        parameter (nome, onde, trecho) = [("sala", "favor_robo_sala", "Tu sabe andar que nem robô"), ("escada", "favor_robo_largo", "uns dois passos"), ("janela", "favor_robo_largo", "Minha vó mandou começar"), ("laje", "rw_ld_laje", "azul, lá na antena"), ("bento", "rw_ld_laje", "Quem foi que chamou?"), ("chao", "rw_ld_laje", "Pingo cheira"), ("mural", "favor_robo_mural", "O VARAL SUMIU")]
        $ chosen_job = "startup"
        $ persistent.texto_maior = maior
        $ im_iniciar(5)
        $ im_local = {"sala": "favor_pontes_sala", "mural": "favor_pontes_entrada"}.get(nome, "favor_ladeira_largo")
        $ set_time(19 if im_local == "favor_ladeira_largo" else 16, 0)
        run Function(renpy.show, "bg favor_pontes_entrada" if nome == "mural" else "bg favor_pontes_sala_plantao")
        $ rw_ld.ligar(para=trecho)
        run Jump(onde)
        pause until eval not rw_ld.estado.ativo timeout 60
        pause 0.8
        pause until not screen "autosave_feedback"
        if eval rw_robo.PASTA:
            screenshot rw_robo.foto("cena_" + nome + ("_maior" if maior else ""))
