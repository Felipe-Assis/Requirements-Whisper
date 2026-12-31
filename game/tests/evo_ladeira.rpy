# As cenas do robô e o largo da Rua da Ladeira: a missão inteira pela última semana, a laje aceita e recusada, o
# horário, quem passa pelo largo, o Pingo no jogo do pombo, save no meio e as capturas dos planos.
# O jogo da tira tem suíte própria (tests/evo_robo.rpy). As capturas saem com RW_ROBO_DIR.

init 999 python in rw_ld:
    import types
    import store
    renpy = store.renpy
    estado = types.SimpleNamespace(ativo=False, prefere=(), passos=0, para=None, ouvido=[])

    def ligar(prefere=(), para=None):
        """para: trecho de fala em que o piloto larga o controle."""
        estado.ativo, estado.prefere, estado.passos, estado.para, estado.ouvido = True, tuple(prefere), 0, para, []

    def desligar():
        estado.ativo = False

    def ouviu(trecho):
        return any(trecho in f for f in estado.ouvido)

    def passo():
        if not estado.ativo or renpy.context()._menu:
            return
        estado.passos += 1
        if estado.passos > 3000:
            estado.ativo = False
            raise AssertionError("A visita não termina. Últimas falas: %r" % estado.ouvido[-4:])
        if renpy.get_screen("say"):
            fala = renpy.get_widget("say", "what")
            fala = fala.get_all_text() if fala else ""
            if fala and estado.ouvido[-1:] != [fala]:
                estado.ouvido.append(fala)
            if estado.para and estado.para in fala:
                estado.ativo = False
                return
        if renpy.get_screen("robo_tela") or renpy.get_screen("robo_fim"):
            renpy.end_interaction(store.rw_robo.jogada())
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

    store.config.periodic_callbacks.append(passo)

    def opcao(alvo, semana):
        return next((o for o in store.im_opcoes(semana, todas=True) if o["alvo"] == alvo), None)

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

label rw_ld_passeio:
    call im_executar(im_semana_atual, ("acao", "favor_ladeira_largo", "visita_publica", "favor_ladeira_largo"))
    $ rw_ld_fim = True
    "Fim do passeio de teste."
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
    $ favores_ctx = {"favor": "robo", "etapa": "retorno", "disp": {}}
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
        assert eval rw_ld.ouviu({"saude": "pela ponte", "startup": "ninguém te vê aqui", "corporativo": "Então é ônibus"}[rota]) == sobe
        assert eval robo_estado is None and favores_ctx is None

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
        $ favores_ctx = {"favor": "robo", "etapa": "retorno", "disp": {}}
        assert eval ladeira_luz() == "_dourada"
        $ favores_ctx = None

    # Na primeira chegada o letreiro aparece e some antes da fala; na segunda, não aparece.
    testcase letreiro_uma_vez:
        parameter movimento = [True, False]
        $ persistent.vida_movimento = movimento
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
        assert eval not set(LUGAR_TITULOS) - set(MAPA_LUGARES) - {"ladeira"}

    # Favor aceito, conquista e jogo salvo não cobrem a chegada: entram depois do letreiro. O nome no alto é o do largo.
    testcase avisos_esperam_a_chegada:
        $ chosen_job = "corporativo"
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
        $ im_iniciar(3)
        $ rw_ld.ligar(("Agora não", "Não"))
        run Jump("rw_ld_passeio")
        pause until eval rw_ld_fim timeout 60
        assert eval not rw_ld.ouviu("Yasmin") and not rw_ld.ouviu("robô") and not favor_aceito("robo")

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
        parameter recorde = [None, 0, 9, 10, 37]
        $ chosen_job = "startup"
        $ im_iniciar(8)
        $ im_local = "favor_pontes_entrada"
        $ set_time(14, 0)
        $ favor_iniciar("robo")
        $ favor_retornar("robo", "preparar")
        $ favor_retornar("robo", "retorno")
        $ contato_favor_bento = True
        $ jogos_recorde = {} if recorde is None else {"pombo": recorde}
        $ rw_ld.ligar()
        run Jump("rw_ld_passeio")
        pause until eval rw_ld_fim timeout 60
        assert eval rw_ld.ouviu("Pingo") == (recorde is not None) == ladeira_pombo_falado
        assert eval rw_ld.ouviu("Tu perdeu pro Pingo?") == (recorde in (0, 9))
        assert eval rw_ld.ouviu("Ele quer revanche") == (recorde in (10, 37))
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
        parameter ligado = [True, False]
        $ chosen_job = "corporativo"
        $ persistent.vida_movimento = ligado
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
        assert eval rw_ld.ouviu("recolhe a roupa") and rw_ld.ouviu("Dei uma fugida")
        $ renpy.unlink_save("evo_ladeira")

    testcase capturas:
        parameter maior = [False, True]
        parameter (nome, onde, trecho) = [("sala", "favor_robo_sala", "Tu sabe ser robô"), ("escada", "favor_robo_largo", "uns três aí"), ("janela", "favor_robo_largo", "É a minha vó"), ("laje", "rw_ld_laje", "rabo azul"), ("bento", "rw_ld_laje", "Dei uma fugida"), ("chao", "rw_ld_laje", "Pingo cheira"), ("mural", "favor_robo_mural", "O VARAL SUMIU")]
        $ chosen_job = "startup"
        $ persistent.texto_maior = maior
        $ im_iniciar(5)
        $ set_time(16, 0)
        run Function(renpy.show, "bg favor_pontes_entrada" if nome == "mural" else "bg favor_pontes_sala_plantao")
        $ rw_ld.ligar(para=trecho)
        run Jump(onde)
        pause until eval not rw_ld.estado.ativo timeout 60
        pause 0.8
        if eval rw_robo.PASTA:
            screenshot rw_robo.foto("cena_" + nome + ("_maior" if maior else ""))
