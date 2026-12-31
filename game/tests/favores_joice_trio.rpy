# Favores de Guto, Danilo e Bento (conta_sopa, camisas, plaquinha). Joice está nos dois últimos; na
# conta da sopa quem ajuda é Lia, e Joice só vem se quem joga acerta o convite.
default rw_trio_dados = {}

label rw_trio:
    $ player_name, chosen_job = "Ana", rw_trio_dados.get("rota", "saude")
    $ im_semana_atual, im_local, im_bloco_atual = rw_trio_dados["semana"], rw_trio_dados["poi"], "principal"
    $ joice_conhecida, joice_entrada_semana, joice_encontros = rw_trio_dados.get("joice", True), 1, {}
    python:
        for cid in AMIGOS_DATA:
            setattr(store, "contato_" + cid, cid != "favor_lia" or rw_trio_dados.get("lia", True))
    $ set_time(rw_trio_dados.get("hora", 15), 0)
    $ im_mostrar_local({"poi": im_local})
    $ rw_trio_dados["bg"] = tuple(renpy.get_attributes("bg") or ())
    $ rw_trio_dados["avaliacao"] = (repr(aprendizagem), repr(registros))
    "Antes da cena."
    call expression FAVORES_HISTORIAS[rw_trio_dados["favor"]]["label"] pass (rw_trio_dados["etapa"]) from _rw_trio
    $ rw_trio_dados["ok"] = _return
    # Sem isto o piloto dispensa a fala final e entra na história antes da conferência.
    $ rw_fh_piloto.desligar()
    "Depois da cena."
    return

init python:
    import types

    def rw_tr_montar(favor, etapa, semana, hora=15, rota="saude", joice=True):
        poi = FAVORES_ETAPA_POI[favor][etapa]
        store.rw_trio_dados = {"favor": favor, "etapa": etapa, "semana": semana, "poi": poi, "hora": hora, "rota": rota, "joice": joice}
        if etapa != "preparar":
            favor_iniciar(favor)

    def rw_tr_com_joice(etapa):
        """Joice nesta visita da sopa: pelo convite ou, na última, por já ter vindo antes."""
        rw_tr_menu.prefere = tuple(RW_TR_JOICE_VEM.values())
        if etapa == "continuidade":
            favor_escolher("conta_sopa", "joice_preparar", True)

    def rw_tr_limpo():
        """Voltou ao lugar de antes: fundo, câmera, pessoas, objetos e telas. A avaliação não mudou."""
        return (tuple(renpy.get_attributes("bg") or ()) == rw_trio_dados["bg"] and not cam_ativo
                and not any(renpy.showing(t) for t in FAVORES_TAGS_CENA)
                and not any(renpy.get_screen(t) for t in TRIO_TELAS)
                and (repr(aprendizagem), repr(registros)) == rw_trio_dados["avaliacao"])

    def rw_tr_ok():
        """A cena salva voltou inteira: plano, pessoas e material aberto."""
        return ((rw_tr_bg is None or plano_nome() == rw_tr_bg) and all(renpy.showing(t) for t in rw_tr_tags)
                and (rw_tr_tela is None or renpy.get_screen(rw_tr_tela) is not None))

    # Os favores perguntam várias coisas a quem joga. O teste espera o menu que lhe interessa e
    # responde à primeira opção nos outros.
    RW_TR_TODOS = "(nenhum menu tem este texto)"
    rw_tr_menu = types.SimpleNamespace(alvo=None, vistos=[], prefere=())
    # O convite que faz Joice ir à cozinha, na primeira e na segunda visita.
    RW_TR_JOICE_VEM = {"preparar": "Escrever para Joice que Guto", "retorno": "Quem olha de fora ajuda"}

    def rw_tr_opcoes():
        menu = renpy.get_screen("choice")
        return [i for i in menu.scope.get("items", ()) if i.action is not None] if menu else []

    def rw_tr_no_menu(texto):
        return any(texto in str(i.caption) for i in rw_tr_opcoes())

    def rw_tr_esperar(texto):
        rw_tr_menu.alvo, rw_tr_menu.vistos = texto, []

    def rw_tr_responder():
        if rw_tr_menu.alvo is None or renpy.context()._menu:
            return
        if rw_tr_menu.alvo == RW_TR_TODOS and renpy.get_screen("sopa_quebrar"):
            renpy.end_interaction(False)
        opcoes = rw_tr_opcoes()
        if opcoes and not rw_tr_no_menu(rw_tr_menu.alvo):
            rw_tr_menu.vistos.append((_last_say_who, _last_say_what or "", len(opcoes)))
            escolha = next((o for o in opcoes if any(p in str(o.caption) for p in rw_tr_menu.prefere)), opcoes[0])
            renpy.end_interaction(escolha.action())

    def rw_tr_perguntas():
        return len([1 for quem, fala, n in rw_tr_menu.vistos if quem and fala.endswith("?") and 2 <= n <= 3])

    config.periodic_callbacks.append(rw_tr_responder)

    def rw_tr_gesto(nome):
        return renpy.get_screen("sopa_quebrar").scope[nome]

testsuite favores_joice_trio:
    setup:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        python hide:
            renpy._rw_tr_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento)
        $ _preferences.text_cps = 0
        $ _test.timeout = 25.0

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False, False)
        run Hide("quarto_ambiente")
        $ favores_dados, favores_aceitos, favores_itens = {}, {}, {}

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento = renpy._rw_tr_prefs
            _preferences.text_cps = 0
        $ rw_tr_menu.alvo, rw_tr_menu.prefere = None, ()

    teardown:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento = renpy._rw_tr_prefs

    testcase calendario_e_presenca:
        parameter favor = ["conta_sopa", "camisas", "plaquinha"]
        $ chosen_job, im_bloco_atual, joice_conhecida, im_semana_atual = "saude", "principal", True, 3
        assert eval favor_etapa_bloqueio(favor_alvo(favor + ":preparar")) == "janela"
        $ im_semana_atual = 4
        assert eval favor_etapa_bloqueio(favor_alvo(favor + ":preparar")) is None
        $ joice_conhecida = False
        assert eval favor_etapa_bloqueio(favor_alvo(favor + ":preparar")) == (None if favor == "conta_sopa" else "joice")
        $ joice_conhecida, im_semana_atual = True, 6
        assert eval favor_etapa_bloqueio(favor_alvo(favor + ":continuidade")) == "conclusao"

    testcase contas_e_codigos_conferem:
        # O papel, o erro, a palavra no meio e a conta que falta.
        assert eval 260 + 80 + 60 + 80 == 480 and 480 / 8 == int(SOPA_PLANILHA["certa"][2])
        assert eval (260 + 80 + 60) / 8 == int(SOPA_PLANILHA["erro"][2]) and (260 + 80 + 80) / 8 == 52.5
        assert eval SOPA_PLANILHA["texto"][1:3] == ("420", "52,50") and 480 / 6 == 80
        assert eval [l[0] for l in CAMISAS_NOVE] == ["A%d" % n for n in range(1, 10)] and len(CAMISAS_OITO) == 8
        assert eval [l[2] for l in camisas_lista("codigo")[0]].count("10") == 2
        # Trocar o número não muda o código, e quem saiu continua contado.
        assert eval [l for l in camisas_lista("trocou")[0] if l[0] == "A6"] == [("A6", "Danilo", "23", "M")]
        assert eval len(camisas_lista("historico")[0]) == 9 and "Téo" in camisas_lista("historico")[2]

    testcase adiar_e_recusar_saem_limpo:
        parameter favor = ["conta_sopa", "camisas", "plaquinha"]
        parameter resposta = ["Conferir a agenda e decidir depois", "Recusar este favor"]
        $ rw_tr_montar(favor, "preparar", 4, 19)
        run Jump("rw_trio")
        $ rw_tr_esperar(resposta)
        advance until eval rw_tr_no_menu(resposta)
        click expression resposta
        advance until "Depois da cena."
        assert eval rw_trio_dados["ok"] is False and not favor_aceito(favor) and rw_tr_limpo()

    testcase cada_decisao_volta_ao_mesmo_ponto:
        parameter caso = [
            ("conta_sopa", "preparar", 4, "Escolher um mês", "comeco", "papel", "Então eu dito"),
            ("conta_sopa", "preparar", 4, "Escrever o valor certo", "comeco", "por_cima", "Então eu dito"),
            ("conta_sopa", "preparar", 4, "Apagar tudo", "comeco", "nova", "Então eu dito"),
            ("conta_sopa", "retorno", 5, "Aceitar só número", "trava", "validar", "Agora quem não fez"),
            ("conta_sopa", "retorno", 5, "Pedir no grupo", "trava", "aviso", "Agora quem não fez"),
            ("conta_sopa", "retorno", 5, "Deixar só o Guto", "trava", "so_guto", "Agora quem não fez"),
            ("conta_sopa", "continuidade", 6, "A regra numa frase", "regra", "exemplo", "E no seu estágio"),
            ("conta_sopa", "continuidade", 6, "A fórmula explicada", "regra", "formula", "E no seu estágio"),
            ("conta_sopa", "continuidade", 6, "Em caso de dúvida", "regra", "perguntar", "E no seu estágio"),
            ("camisas", "preparar", 4, "Dar a cada camisa", "identificar", "codigo", "A1 até A9"),
            ("camisas", "preparar", 4, "Usar o número", "identificar", "numero", "A1 até A9"),
            ("camisas", "preparar", 4, "Escrever nome e sobrenome", "identificar", "sobrenome", "A1 até A9"),
            ("camisas", "retorno", 5, "Marcar que o Téo", "saida", "historico", "Hoje eu devolvo os quarenta"),
            ("camisas", "retorno", 5, "Apagar o Téo", "saida", "por_cima", "Hoje eu devolvo os quarenta"),
            ("camisas", "retorno", 5, "Apagar a linha", "saida", "apagar", "Hoje eu devolvo os quarenta"),
            ("plaquinha", "preparar", 4, "Pingo, um telefone", "gravar", "minimo", "E atrás vai um código"),
            ("plaquinha", "preparar", 4, "Tudo o que está na lista", "gravar", "tudo", "E atrás vai um código"),
            ("plaquinha", "preparar", 4, "Só um código QR", "gravar", "qr", "E atrás vai um código"),
            ("plaquinha", "retorno", 5, "Fixar um endereço", "endereco", "fixo", "Só o verso dá pra regravar"),
            ("plaquinha", "retorno", 5, "Gravar outra plaquinha", "endereco", "regravar", "Só o verso dá pra regravar"),
            ("plaquinha", "retorno", 5, "Combinar que ninguém", "endereco", "congelar", "Só o verso dá pra regravar"),
        ]
        $ rw_tr_texto, rw_tr_chave, rw_tr_valor, rw_tr_fala = caso[3:]
        $ rw_tr_montar(*caso[:3])
        run Jump("rw_trio")
        if eval caso[1] == "preparar":
            $ rw_tr_esperar("Aceitar este favor")
            advance until eval rw_tr_no_menu("Aceitar este favor")
            click "Aceitar este favor"
        $ rw_tr_esperar(rw_tr_texto)
        advance until eval rw_tr_no_menu(rw_tr_texto)
        click expression rw_tr_texto
        assert eval favor_historia_valor(rw_trio_dados["favor"], rw_tr_chave) == rw_tr_valor
        advance until eval rw_tr_fala in (_last_say_what or "")
        assert eval (repr(aprendizagem), repr(registros)) == rw_trio_dados["avaliacao"]

    # Na sopa, o que Joice pergunta ou responde quando está é de Lia quando ela não vem.
    # Cada caso: etapa, semana, resposta, chave, valor e quem reage, com que fala, com Joice e sem ela.
    testcase respostas_da_sopa_com_e_sem_joice:
        parameter com_joice = [True, False]
        parameter caso = [
            ("preparar", 4, "Já. E ainda disse", "pagou", "sim", ("joice", "Somos três, então"), ("favor_lia", "Três no clube")),
            ("preparar", 4, "Não. Eu cobro", "pagou", "cobro", ("favor_guto", "Com figurinha!"), ("favor_guto", "Com figurinha!")),
            ("preparar", 4, "Prefiro responder longe", "pagou", "depois", ("joice", "A panela também não precisa"), ("favor_lia", "Era pergunta, não era intimação")),
            ("preparar", 4, "Do jeito que você contou", "acerto", "grupo", ("favor_guto", "Trinta reais"), ("favor_guto", "Trinta reais")),
            ("preparar", 4, "Por mensagem", "acerto", "mensagem", ("favor_guto", "Escreve comigo"), ("favor_guto", "Escreve comigo")),
            ("retorno", 5, "Deixar só o Guto", "trava", "so_guto", ("joice", "quem é que vai perceber?"), ("favor_lia", "quem é que vai ser avisado?")),
            ("retorno", 5, "Com jeito", "testa", "jeito", ("joice", "esse é o pior tipo"), ("favor_lia", "É o pior tipo")),
            ("retorno", 5, "Com raiva", "testa", "raiva", ("favor_guto", "Vai com calma"), ("favor_guto", "Vai com calma")),
            ("continuidade", 6, "A fórmula explicada", "regra", "formula", ("joice", "continuo sem saber quem paga"), ("favor_lia", "quem paga, que é bom, nada")),
            ("continuidade", 6, "Tenho. Acho que ligo", "ligacao", "hoje", ("favor_guto", "pergunta o que a pessoa comeu"), ("favor_guto", "pergunta o que a pessoa comeu")),
            ("continuidade", 6, "Liguei ontem", "ligacao", "ontem", ("joice", "essas são as melhores"), ("favor_lia", "Uma hora? Bom sinal")),
            ("continuidade", 6, "Mandei uma figurinha", "ligacao", "figurinha", ("favor_guto", "Conta como entradinha"), ("favor_guto", "Conta como entradinha")),
        ]
        $ rw_tr_texto, rw_tr_chave, rw_tr_valor = caso[2:5]
        $ rw_tr_quem, rw_tr_fala = caso[5] if com_joice else caso[6]
        $ rw_tr_montar("conta_sopa", *caso[:2])
        if eval com_joice:
            $ rw_tr_com_joice(caso[0])
        run Jump("rw_trio")
        $ rw_tr_esperar(rw_tr_texto)
        advance until eval rw_tr_no_menu(rw_tr_texto)
        assert eval sopa_com_joice(caso[0]) == com_joice
        click expression rw_tr_texto
        assert eval favor_historia_valor("conta_sopa", rw_tr_chave) == rw_tr_valor
        advance until eval rw_tr_fala in (_last_say_what or "")
        assert eval _last_say_who == rw_tr_quem
        $ rw_tr_esperar(RW_TR_TODOS)
        advance until "Depois da cena."
        assert eval rw_tr_limpo()

    # Falas curtas que lembram o que quem joga fez antes: no jantar, no convite a Joice, na resposta do
    # "pagou" e na sopa que pediu. Cada caso: etapa, semana, escolhas, Joice vem agora e a fala esperada.
    testcase sopa_lembra_do_que_quem_joga_fez:
        parameter caso = [
            ("preparar", 4, {"jantar": {"tarefa": "lavar"}}, False, "favor_lia", "hoje não tem louça pra você"),
            ("preparar", 4, {"jantar": {"tarefa": "mesa"}}, False, "favor_lia", "Hoje você não precisa pôr a mesa"),
            ("preparar", 4, {}, False, "favor_lia", "Guto, quem foi que ficou sem aviso"),
            ("retorno", 5, {"conta_sopa": {"convite_joice": "vago"}}, True, "joice", "me deu o maior susto"),
            ("retorno", 5, {"conta_sopa": {"convite_joice": "claro", "joice_preparar": True}}, True, "joice", "fui refazer as minhas"),
            ("retorno", 5, {"conta_sopa": {"convite_joice": "nenhum"}}, True, "joice", "Pão quentinho"),
            ("retorno", 5, {"conta_sopa": {"pagou": "cobro"}}, False, "favor_guto", "E eu cobrei com a sua figurinha"),
            ("retorno", 5, {"conta_sopa": {"pagou": "sim"}}, False, "favor_guto", "Lembrei de você na hora de mandar"),
            ("retorno", 5, {"conta_sopa": {"pagou": "depois"}}, False, "favor_guto", "ainda não me contou se já pagou"),
            ("retorno", 5, {"conta_sopa": {"joice_preparar": True}}, True, "favor_lia", "Igual da outra vez"),
            ("retorno", 5, {"conta_sopa": {"joice_preparar": True}}, False, "favor_lia", "Hoje não tem Joice"),
            ("continuidade", 6, {"conta_sopa": {"sopa": "ervilha"}}, False, "favor_guto", "A sua ervilha acabou"),
            ("continuidade", 6, {"conta_sopa": {"sopa": "abobora"}}, False, "favor_guto", "A sua abóbora acabou"),
            ("continuidade", 6, {"conta_sopa": {"sopa": "queijo"}}, False, "favor_guto", "o queijo foi primeiro"),
        ]
        $ rw_tr_montar("conta_sopa", *caso[:2])
        $ guto_joice_apresentados = lia_joice_apresentadas = bool(caso[2].get("conta_sopa", {}).get("joice_preparar"))
        python:
            for rw_f, rw_escolhas in caso[2].items():
                favor_iniciar(rw_f)
                for rw_c, rw_v in rw_escolhas.items():
                    favor_escolher(rw_f, rw_c, rw_v)
        $ rw_tr_menu.prefere = tuple(RW_TR_JOICE_VEM.values()) if caso[3] else ()
        $ rw_tr_fala = caso[5]
        run Jump("rw_trio")
        $ rw_tr_esperar(RW_TR_TODOS)
        advance until eval rw_tr_fala in (_last_say_what or "")
        assert eval _last_say_who == caso[4]
        advance until "Depois da cena."
        assert eval rw_tr_limpo()

    testcase cada_etapa_pergunta_ao_jogador:
        # Fora convite, lembrança e visita, toda etapa tem um menu de resposta a uma pergunta de alguém.
        # O último valor é Joice na sopa; nos outros dois favores ela já faz parte.
        parameter etapa = [(f, e, s, j) for f in ("conta_sopa", "camisas", "plaquinha") for e, s in (("preparar", 4), ("retorno", 5), ("continuidade", 6))
                           for j in ((False, True) if f == "conta_sopa" else (False,))]
        $ rw_tr_montar(*etapa[:3])
        if eval etapa[3]:
            $ rw_tr_com_joice(etapa[1])
        $ rw_tr_esperar(RW_TR_TODOS)
        run Jump("rw_trio")
        advance until "Depois da cena."
        assert eval rw_tr_perguntas() >= 2
        assert eval etapa[0] != "conta_sopa" or sopa_com_joice(etapa[1]) == etapa[3]
        assert eval (repr(aprendizagem), repr(registros)) == rw_trio_dados["avaliacao"]

    testcase joice_entra_quando_e_chamada:
        # A história abre só com quem pediu o favor e quem joga; Joice vem pela escolha de quem joga.
        parameter caso = [("conta_sopa", "favor_guto", "Escrever para Joice que Guto", "Nenhuma entrava em braço"),
                          ("camisas", "copa_danilo", "Joice. Ela gosta de costura", "Eu corto a que falta"),
                          ("plaquinha", "favor_pessoa", "Joice. Ela não confia", "Hoje é hora extra pra cachorro")]
        $ rw_tr_favor, rw_tr_quem, rw_tr_chama, rw_tr_fala = caso
        $ rw_tr_montar(rw_tr_favor, "preparar", 4)
        run Jump("rw_trio")
        $ rw_tr_esperar("Aceitar este favor")
        advance until eval rw_tr_no_menu("Aceitar este favor")
        assert eval renpy.showing(rw_tr_quem) and not renpy.showing("joice")
        click "Aceitar este favor"
        $ rw_tr_esperar(rw_tr_chama)
        advance until eval rw_tr_no_menu(rw_tr_chama)
        assert eval renpy.showing(rw_tr_quem) and not renpy.showing("joice")
        click expression rw_tr_chama
        $ rw_tr_esperar(RW_TR_TODOS)
        advance until eval rw_tr_fala in (_last_say_what or "")
        assert eval renpy.showing(rw_tr_quem) and renpy.showing("joice")

    testcase guto_e_joice_so_se_apresentam_uma_vez:
        $ guto_joice_apresentados = True
        $ rw_tr_montar("conta_sopa", "preparar", 4)
        run Jump("rw_trio")
        $ rw_tr_menu.prefere = (RW_TR_JOICE_VEM["preparar"],)
        $ rw_tr_esperar(RW_TR_TODOS)
        advance until "é uma história curta e cara"
        assert eval renpy.showing("joice") and not any("Vim direto" in fala for _q, fala, _n in rw_tr_menu.vistos)

    # Com e sem Joice em cada visita: quem fala, a ilustração, a apresentação e o que conta para ela.
    testcase sopa_com_e_sem_joice:
        parameter caso = [(False, False, False), (True, False, False), (True, True, False), (True, False, True), (True, True, True)]
        parameter hora = [15, 19]
        $ rw_tr_conhece, rw_tr_vem1, rw_tr_vem2 = caso
        # Um nome por caso (conhece Joice, veio na primeira, veio na segunda) e hora.
        $ rw_tr_foto = "%d%d%d_%d" % (rw_tr_conhece, rw_tr_vem1, rw_tr_vem2, hora)
        $ guto_joice_apresentados, lia_joice_apresentadas, joice_pontos_dados, amizade_joice, cg_vistas = False, False, [], 2.0, []
        $ rw_tr_presencas = {"preparar": rw_tr_vem1, "retorno": rw_tr_vem2, "continuidade": rw_tr_vem1 or rw_tr_vem2}
        $ rw_tr_menu.prefere = tuple(t for e, t in RW_TR_JOICE_VEM.items() if rw_tr_presencas[e])

        $ rw_tr_montar("conta_sopa", "preparar", 4, hora, joice=rw_tr_conhece)
        # À noite, Lia ainda é desconhecida e se apresenta.
        $ rw_trio_dados["lia"] = hora == 15
        run Jump("rw_trio")
        $ rw_tr_esperar(RW_TR_TODOS)
        advance until eval "Pode falar" in (_last_say_what or "")
        assert eval renpy.showing("favor_lia") and renpy.showing("favor_guto") and bool(renpy.showing("joice")) == rw_tr_vem1
        pause 0.4
        screenshot rw_insp.cap("sopa_1_mesa_" + rw_tr_foto)
        advance until eval "Era pra cobrar 60" in (_last_say_what or "")
        pause 0.4
        assert eval cg_ativa == "favor_conta_sopa" + ("_joice" if rw_tr_vem1 else "") + ("_noite" if hora == 19 else "")
        assert eval not any(renpy.showing(t) for t in ("favor_lia", "favor_guto", "joice"))
        advance until "Depois da cena."
        assert eval rw_tr_limpo() and sopa_com_joice("preparar") == rw_tr_vem1 == guto_conhece_joice() == lia_joice_apresentadas
        assert eval any("Vim direto" in fala for _q, fala, _n in rw_tr_menu.vistos) == rw_tr_vem1
        assert eval any("mais alguém de fora" in fala for _q, fala, _n in rw_tr_menu.vistos) == rw_tr_conhece
        assert eval any("Lia, divido o fogão" in fala for _q, fala, _n in rw_tr_menu.vistos) == (hora == 19) and chat_pessoa_conhecida("favor_lia")
        assert eval amizade_joice == 2.0 + 0.5 * rw_tr_vem1

        $ rw_tr_montar("conta_sopa", "retorno", 5, hora, joice=rw_tr_conhece)
        run Jump("rw_trio")
        $ rw_tr_esperar(RW_TR_TODOS)
        if eval rw_tr_conhece:
            advance until eval "você dá de cara com" in (_last_say_what or "")
            assert eval renpy.showing("joice") and "republica_porta" in " ".join(renpy.get_attributes("bg"))
            pause 0.6
            screenshot rw_insp.cap("sopa_2_entrada_" + rw_tr_foto)
        # Antes da mesa, ela pode já estar vindo, mas ninguém se apresentou.
        advance until eval "liberei a planilha" in (_last_say_what or "")
        assert eval sopa_joice_aqui == rw_tr_vem2 and not foto_casa_se_conhece()
        advance until eval "o que é que tem de errado" in (_last_say_what or "")
        assert eval foto_casa_se_conhece() == rw_tr_vem2
        assert eval renpy.showing("favor_lia") and renpy.showing("npc_roommate") and bool(renpy.showing("joice")) == rw_tr_vem2
        pause 0.4
        screenshot rw_insp.cap("sopa_2_mesa_" + rw_tr_foto)
        advance until "Depois da cena."
        assert eval rw_tr_limpo() and sopa_com_joice("retorno") == rw_tr_vem2 and favor_estado("conta_sopa")["concluido"]
        assert eval guto_conhece_joice() == lia_joice_apresentadas == (rw_tr_vem1 or rw_tr_vem2)
        # Meio ponto por visita com ela e meio pela conclusão, se ela esteve em alguma.
        assert eval amizade_joice == 2.0 + 0.5 * (rw_tr_vem1 + rw_tr_vem2 + (rw_tr_vem1 or rw_tr_vem2))

        $ rw_tr_montar("conta_sopa", "continuidade", 6, hora, joice=rw_tr_conhece)
        run Jump("rw_trio")
        $ rw_tr_esperar(RW_TR_TODOS)
        advance until eval "que faltava devolver" in (_last_say_what or "")
        pause 0.8
        assert eval renpy.showing("favor_lia") and bool(renpy.showing("joice")) == rw_tr_presencas["continuidade"]
        screenshot rw_insp.cap("sopa_3_armario_" + rw_tr_foto)
        advance until "Depois da cena."
        assert eval rw_tr_limpo() and sopa_com_joice("continuidade") == rw_tr_presencas["continuidade"]
        assert eval encontro_objetos().count("sopa") == 1 and ("sopa" in encontro_lembrancas_possiveis()) == sopa_com_joice()

    testcase bento_reconhece_joice_da_encomenda:
        # As tulipas podem ter sido encomendadas pela página antes de Joice e Bento se verem.
        parameter painel = [True, False]
        $ rw_tr_montar("plaquinha", "preparar", 7)
        if eval painel:
            $ favor_iniciar("pagina_joice")
            $ favor_retornar("pagina_joice", "painel")
        run Jump("rw_trio")
        $ rw_tr_esperar(RW_TR_TODOS)
        advance until eval "Prazer" in (_last_say_what or "")
        advance until eval "Prazer" not in (_last_say_what or "")
        assert eval ("Joice das tulipas" in _last_say_what) is painel

    testcase favor_inteiro_termina_limpo:
        parameter favor = ["conta_sopa", "camisas", "plaquinha"]
        parameter hora = [15, 19]
        $ rw_fh_piloto.ligar(0)
        $ rw_tr_montar(favor, "preparar", 4, hora)
        run Jump("rw_trio")
        pause until "Depois da cena." timeout 60
        assert eval rw_trio_dados["ok"] is True and rw_tr_limpo() and not favor_estado(favor)["concluido"]
        $ rw_tr_montar(favor, "retorno", 5, hora)
        $ rw_fh_piloto.ligar(0)
        run Jump("rw_trio")
        pause until "Depois da cena." timeout 60
        assert eval rw_trio_dados["ok"] is True and rw_tr_limpo() and favor_estado(favor)["concluido"]
        assert eval all(favor_item_imagem(i) for i in favores_itens) and len(favores_itens) == 1
        assert eval favor_historia_recordacao(favor)
        $ im_semana_atual = 6
        assert eval favor_etapa_bloqueio(favor_alvo(favor + ":continuidade")) is None
        $ rw_tr_montar(favor, "continuidade", 6, hora)
        $ rw_fh_piloto.ligar(0)
        run Jump("rw_trio")
        pause until "Depois da cena." timeout 60
        assert eval rw_trio_dados["ok"] is True and rw_tr_limpo()
        $ rw_fh_piloto.desligar()

    # ------------------------------------------------ o gesto de Guto
    testcase quebrar_a_planilha:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_tr_montar("conta_sopa", "retorno", 5)
        run Jump("rw_trio")
        $ rw_tr_esperar("Aceitar só número")
        advance until eval rw_tr_no_menu("Aceitar só número")
        click "Aceitar só número"
        advance until screen "sopa_quebrar"
        # Palavra: recusada, e o critério se marca sozinho.
        click id "sopa_peca_sessenta"
        assert eval rw_tr_gesto("na_mao") == "sessenta"
        click id "sopa_celula"
        assert eval rw_tr_gesto("ultima") == "sessenta" and sopa_cumpridos(rw_tr_gesto("testadas")) == {"palavra"}
        # O gás é número: entra, e quem reclama é a contagem.
        click id "sopa_peca_gas"
        click id "sopa_celula"
        assert eval sopa_cumpridos(rw_tr_gesto("testadas")) == {"palavra", "contagem"}
        click id "sopa_ajuda"
        assert eval rw_tr_gesto("ajuda") and not renpy.get_widget("sopa_quebrar", "sopa_continuar")
        click id "sopa_peca_reais"
        click id "sopa_celula"
        pause 0.2
        screenshot rw_insp.cap("sopa_quebrar_fim", maior)
        click id "sopa_continuar"
        assert eval favor_historia_valor("conta_sopa", "quebrou") is True
        advance until "Ela reclamou"

    testcase quebrar_pelo_teclado_e_sair:
        $ rw_tr_montar("conta_sopa", "retorno", 5)
        run Jump("rw_trio")
        $ rw_tr_esperar("Aceitar só número")
        advance until eval rw_tr_no_menu("Aceitar só número")
        click "Aceitar só número"
        advance until screen "sopa_quebrar"
        # Enter pega o papel, a célula recebe o foco sozinha e Enter solta.
        run Function(renpy.set_focus, "sopa_quebrar", "sopa_peca_sessenta")
        keysym "K_RETURN"
        pause until eval rw_tr_gesto("na_mao")
        pause 0.2
        keysym "K_RETURN"
        pause until eval rw_tr_gesto("ultima")
        assert eval len(rw_tr_gesto("testadas")) == 1
        # Esc com papel na mão só devolve o papel; de mãos vazias, passa a vez para Guto.
        click id "sopa_peca_gas"
        keysym "K_ESCAPE"
        pause until eval rw_tr_gesto("na_mao") is None
        assert screen "sopa_quebrar"
        keysym "K_ESCAPE"
        pause until not screen "sopa_quebrar"
        assert eval favor_historia_valor("conta_sopa", "quebrou") is False
        advance until "Então apaga a linha do gás"
        advance until "Ela reclamou"

    # ------------------------------------------------ o gesto de Danilo
    testcase chamar_os_joaos:
        parameter caso = [("nome", True), ("camisa_nova", True), ("esperar", False)]
        $ rw_tr_modo, rw_tr_dois = caso
        $ rw_tr_montar("camisas", "retorno", 5)
        run Jump("rw_trio")
        $ rw_tr_esperar("Marcar que o Téo")
        advance until eval rw_tr_no_menu("Marcar que o Téo")
        click "Marcar que o Téo"
        $ rw_tr_esperar("Chamar ‘João!’")
        advance until eval rw_tr_no_menu("Chamar ‘João!’")
        if eval rw_tr_dois:
            click "Chamar ‘João!’"
            pause until eval renpy.showing("joao_atrasado") and renpy.showing("joao_goleiro")
            $ rw_tr_esperar("Chamar pelo código")
            advance until eval rw_tr_no_menu("Chamar pelo código")
            if eval rw_tr_modo == "camisa_nova":
                click "Entregar a camisa do goleiro"
                pause until eval renpy.showing("joao_goleiro vinho") and renpy.showing("joao_atrasado")
            else:
                click "Chamar pelo código"
        else:
            click "Esperar o João"
        advance until "Aquele ali é o João que se"
        # O código, ou a espera, traz um só.
        assert eval renpy.showing("joao_atrasado") and not renpy.showing("joao_goleiro")
        assert eval favor_historia_valor("camisas", "chamou") == rw_tr_modo

    # Cada caso: favor, etapa, semana, hora, trecho da fala, fundo, o que está em cena e a tela aberta.
    testcase salvar_carregar_e_desfazer:
        parameter caso = [
            ("conta_sopa", "preparar", 4, 15, "Achei que quem faz panelinha", "favor_cozinha_mesa_g3", ("favor_guto",), "planilha_sopa"),
            ("conta_sopa", "preparar", 4, 15, "Nenhuma entrava em braço", "favor_cozinha_mesa_g3", ("favor_guto", "favor_lia", "joice"), None),
            ("conta_sopa", "retorno", 5, 19, "Pra você isso é um valor", "favor_cozinha_mesa_g3_noite", ("favor_guto", "favor_lia", "joice", "npc_roommate"), "planilha_sopa"),
            ("camisas", "preparar", 4, 19, "Mandei o tamanho do outro", "atelie_mesa_camisas_noite", ("copa_danilo",), "lista_camisas"),
            ("camisas", "preparar", 4, 19, "Eu corto a que falta", "atelie_mesa_camisas_noite", ("copa_danilo", "joice"), "lista_camisas"),
            ("camisas", "continuidade", 6, 15, "É economia", "atelie_livre", ("copa_danilo", "joice"), None),
            ("plaquinha", "preparar", 4, 15, "isso nem é mais plaquinha", None, ("favor_pessoa", "favor_animal"), "placa_pingo"),
            ("plaquinha", "preparar", 4, 15, "Hoje é hora extra pra cachorro", None, ("joice", "favor_pessoa", "favor_animal"), None),
            ("plaquinha", "retorno", 5, 19, "mas ontem abria", None, ("joice", "favor_pessoa", "favor_animal"), "placa_pingo"),
        ]
        $ rw_tr_fala, rw_tr_bg, rw_tr_tags, rw_tr_tela = caso[4:]
        $ rw_tr_menu.prefere = tuple(RW_TR_JOICE_VEM.values())
        $ rw_tr_montar(*caso[:4])
        run Jump("rw_trio")
        if eval caso[1] == "preparar":
            $ rw_tr_esperar("Aceitar este favor")
            advance until eval rw_tr_no_menu("Aceitar este favor")
            click "Aceitar este favor"
        $ rw_tr_esperar(RW_TR_TODOS)
        advance until eval rw_tr_fala in (_last_say_what or "")
        assert eval rw_tr_ok()
        run FileSave("rw_trio_dados", confirm=False)
        advance
        run FileLoad("rw_trio_dados", confirm=False)
        pause until eval rw_tr_fala in (_last_say_what or "")
        assert eval rw_tr_ok()
        run Rollback()
        pause until eval rw_tr_fala not in (_last_say_what or "")
        advance until eval rw_tr_fala in (_last_say_what or "")
        assert eval rw_tr_ok()

    testcase sem_transicoes_e_sem_movimento:
        parameter etapa = [("conta_sopa", "preparar", 4), ("camisas", "retorno", 5), ("plaquinha", "retorno", 5)]
        $ persistent.texto_maior, _preferences.transitions, persistent.vida_movimento = True, 0, False
        $ rw_fh_piloto.ligar(1)
        $ rw_tr_montar(*etapa)
        run Jump("rw_trio")
        pause until "Depois da cena." timeout 60
        assert eval rw_trio_dados["ok"] is True and rw_tr_limpo()
        $ rw_fh_piloto.desligar()
