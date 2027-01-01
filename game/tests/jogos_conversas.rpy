# As conversas sobre os joguinhos: quem ouve o quê, em que semana, e o que fica guardado.
default rw_jgc = {}
default rw_jgc_fala = ""

init python:
    RW_JGC_ROTAS = ("saude", "startup", "corporativo")
    # Estado de quem joga -> (recorde da louça, rodadas)
    RW_JGC_LOUCA = {"nada": (None, 0), "um": (60, 1), "cinco": (1600, 9)}

    def rw_jgc_base(rota="saude", semana=5, louca="nada"):
        store.player_name, store.chosen_job = "Ana", rota
        store.im_semana_atual = store.agenda_semana_atual = semana
        store.joice_conhecida = store.contato_joice = store.contato_npc_roommate = True
        for c in route_team():
            setattr(store, "contato_" + c, True)
        # Rafa já apareceu em casa na primeira semana.
        store.registros.add(CONVIVENCIA_RAFA_REGISTROS[rota])
        pts, store.louca_rodadas = RW_JGC_LOUCA[louca]
        store.jogos_tem, store.jogos_recorde = set(), {}
        if pts:
            store.jogos_tem, store.jogos_recorde = {"louca"}, {"louca": pts}
        store.jogos_conversas, store.convivencia_memoria = set(), {}
        store.jogos_segredo, store.louca_sabe_leo, store.leo_revanche = False, False, None

    def rw_jgc_intocado():
        """O que uma conversa de jogo não pode mexer."""
        amizades = {k: getattr(store, k) for k in dir(store) if k.startswith("amizade_")}
        return repr((aprendizagem, sorted(registros), amizades, favores_dados, energia_semana, chat_amizade_dada))

    def rw_jgc_visitas(rota, louca, padaria=None):
        """As conversas com Rafa, semana a semana, para quem o visita sempre que ele está na cozinha."""
        rw_jgc_base(rota, 4, louca)
        store.convivencia_memoria["rafa_praca"] = 4
        if padaria:
            store.convivencia_memoria["rafa_padaria"] = padaria
        lista = []
        for semana in range(3, 9):
            store.im_semana_atual = store.agenda_semana_atual = semana
            if not jogos_rafa_na_cozinha():
                continue
            l = jogos_rafa_novidade()
            while l:
                lista.append((semana, l))
                store.jogos_conversas.add("rafa" if l == "jogos_papo_rafa" else l)
                if (semana, l) == (7, "louca_nivel_4"):
                    store.jogos_conversas.add("rafa_volta")
                l = jogos_rafa_mais()
        return lista

    def rw_jgc_prova_rafa():
        erros = []
        fim = [(7, "jogos_papo_rafa"), (8, "louca_escorredor")]
        for rota in RW_JGC_ROTAS:
            if rw_jgc_visitas(rota, "nada") != [(4, "louca_nunca")] + fim:
                erros.append((rota, "nada", rw_jgc_visitas(rota, "nada")))
            if rw_jgc_visitas(rota, "um") != [(4, "louca_nivel_1")] + fim:
                erros.append((rota, "um", rw_jgc_visitas(rota, "um")))
            cinco = [(4, "louca_nivel_2"), (4, "louca_nivel_1"), (5, "louca_nivel_3"), (6, "louca_nivel_4"), (6, "louca_nivel_5")]
            if rw_jgc_visitas(rota, "cinco", padaria=5) != cinco + fim:
                erros.append((rota, "cinco", rw_jgc_visitas(rota, "cinco", padaria=5)))
            # Sem a padaria até a 6, a semana é dela: a surpresa do 720 vai para a 7, e a volta do Léo para a 8.
            espera = cinco[:3] + [(7, "louca_nivel_4"), (7, "louca_nivel_5"), (8, "louca_escorredor"), (8, "jogos_papo_rafa")]
            if rw_jgc_visitas(rota, "cinco") != espera:
                erros.append((rota, "espera", rw_jgc_visitas(rota, "cinco")))
        # A praça da semana 5 continua de Rafa até acontecer.
        rw_jgc_base("saude", 5, "um")
        if jogos_rafa_na_cozinha():
            erros.append("cozinha tomou a praça")
        # Só a semana 7 traz a volta do Léo. Quem não visita não ouve depois.
        rw_jgc_base("saude", 8, "um")
        store.jogos_conversas.add("louca_escorredor")
        if jogos_rafa_novidade() == "jogos_papo_rafa":
            erros.append("revanche fora da semana 7")
        return erros

    def rw_jgc_prova_agenda():
        """Rafa está num lugar só, a visita não reabre na mesma semana e volta na outra com assunto."""
        erros = []
        for semana in range(1, 9):
            rw_jgc_base("startup", semana, "um")
            onde = [e for e, c in convivencia_agenda().items() if c["cid"] == "npc_roommate"]
            certo = {4: ["rafa_cozinha"], 5: ["rafa_praca"], 7: ["rafa_cozinha"], 8: ["rafa_cozinha"]}.get(semana)
            if len(onde) > 1 or (certo and onde != certo) or (semana < 4 and "rafa_cozinha" in onde):
                erros.append((semana, onde))
        rw_jgc_base("startup", 7, "um")
        store.convivencia_memoria["rafa_cozinha"] = 7
        if convivencia_reabre("rafa_cozinha"):
            erros.append("reabriu na mesma semana")
        store.im_semana_atual = 8
        if not convivencia_reabre("rafa_cozinha"):
            erros.append("não voltou na semana 8")
        return erros

    def rw_jgc_prova_recados():
        """No máximo uma mensagem de jogo por semana, e só para quem conhece a pessoa."""
        erros, vistos = [], {}
        for rota in RW_JGC_ROTAS:
            rw_jgc_base(rota, 5)
            store.convivencia_memoria.update(ivo_praca=4, joana_cafe=4)
            store.contato_saude_npc_ivo, store.contato_st_npc_joana = rota == "saude", rota == "startup"
            vistos[rota] = []
            for semana in range(1, 9):
                store.im_semana_atual = semana
                l = jogos_recado_da_semana(semana)
                if l:
                    vistos[rota].append((semana, l))
                    store.jogos_conversas.add({"jogos_papo_davi": "davi", "jogos_recado_ivo": "ivo",
                                              "jogos_recado_joana": "joana", "jogos_joice_frescobol": "joice_frescobol"}[l])
        joice = (7, "jogos_joice_frescobol")
        if vistos != {"saude": [(5, "jogos_recado_ivo"), joice], "startup": [(5, "jogos_recado_joana"), (6, "jogos_papo_davi"), joice],
                      "corporativo": [joice]}:
            erros.append(vistos)
        rw_jgc_base("saude", 5)
        store.joice_conhecida = False
        if any(jogos_recado_da_semana(s) for s in range(1, 9)):
            erros.append("mensagem de quem a pessoa não conhece")
        # Semana cheia: três conversas já começaram, e a do jogo não acontece. Quem já escreveu não começa outra.
        for rota, semana, de in (("startup", 5, "st_mobile"), ("corporativo", 7, "joice")):
            for cheia in (True, False):
                rw_jgc_base(rota, semana)
                store.rw_conversas = {}
                for i, cid in enumerate(route_team()[:3] if cheia else [de]):
                    conversa_entregar(cid, "chega:teste%d" % i, cid, "Oi.")
                veio = jogos_recado_da_semana(semana)
                # Só Joice pode ter duas na semana 7.
                if bool(veio) != (not cheia and de == "joice"):
                    erros.append((rota, cheia, veio))
        # O convite do pombo e os resumos já vieram na semana 5: o recado do Ivo fica para a 6, sem se perder.
        rw_jgc_base("saude", 5)
        store.rw_conversas, store.contato_saude_npc_ivo = {}, True
        store.convivencia_memoria["ivo_praca"] = 4
        conversa_entregar("developer_coding", "chega:sa_pombo", "developer_coding", "Oi.")
        conversa_entregar("doutora_2", "fim_semana_5", "doutora_2", "Oi.")
        if jogos_recado_da_semana(5) or jogos_segredo:
            erros.append(("duas de jogo na semana 5", jogos_recado_da_semana(5)))
        store.im_semana_atual = store.agenda_semana_atual = 6
        if jogos_recado_da_semana(6) != "jogos_recado_ivo":
            erros.append(("revelação perdida", jogos_recado_da_semana(6)))
        # Uma vaga só na semana 7: Joana passa na frente, e o convite de Joice espera a 8.
        rw_jgc_base("startup", 7)
        store.rw_conversas, store.contato_st_npc_joana = {}, True
        store.convivencia_memoria["joana_cafe"] = 4
        for cid in ("st_ceo", "st_mobile"):
            conversa_entregar(cid, "chega:teste", cid, "Oi.")
        if jogos_recado_da_semana(7) != "jogos_recado_joana":
            erros.append(("vaga única na 7", jogos_recado_da_semana(7)))
        conversa_entregar("st_npc_joana", "chega:jogos_joana", "st_npc_joana", "Oi.")
        store.jogos_conversas.add("joana")
        if jogos_recado_da_semana(7):
            erros.append(("segunda na 7", jogos_recado_da_semana(7)))
        store.rw_conversas = {}
        return erros

    def rw_jgc_descanso(rota):
        """O primeiro descanso do trabalho nesta rota, como o mapa entrega."""
        poi = next(p for p in im_pois(5, rota) if "descansar" in p["acoes"] and p["id"] != "campus_sala")
        return {"acao": "descansar", "alvo": poi["id"], "poi": poi["id"]}

    def rw_jgc_prova_pausa():
        erros = []
        for rota in RW_JGC_ROTAS:
            op = rw_jgc_descanso(rota)
            rw_jgc_base(rota, 5)
            if im_label_conteudo(op) == "jogos_pausa":
                erros.append((rota, "menu para quem não tem jogo"))
            rw_jgc_base(rota, 5, "um")
            if im_label_conteudo(op) != "jogos_pausa" or im_label_conteudo(dict(op, sem_jogo=True)) == "jogos_pausa":
                erros.append((rota, "pausa"))
            if im_label_conteudo(dict(op, poi="campus_sala")) != "campus_descansar":
                erros.append((rota, "campus"))
        return erros

    def rw_jgc_prova_numeros():
        """O número que a pessoa fala é o que a tabela mostra naquela semana."""
        erros = []
        for rota, semana, quem, jogo, falado in (("saude", 5, "developer_test", "louca", 980), ("corporativo", 6, "co_legado", "pombo", 520)):
            rw_jgc_base(rota, semana)
            if jogos_ponto_de(quem, jogo) != falado:
                erros.append((quem, jogos_ponto_de(quem, jogo), falado))
        return erros

    def rw_jgc_chegou():
        """Na fala que a captura quer, num menu ou no fim."""
        fala = _last_say_what or ""
        return rw_jgc_fala in fala or fala == "Fim da conversa." or renpy.get_screen("choice")

    def rw_jgc_ouve():
        fala, lido = _last_say_what or "", rw_jgc.setdefault("lido", [])
        if fala and (not lido or lido[-1] != fala):
            lido.append(fala)
        return True

label rw_jgc_cena:
    $ set_time(18, 0)
    scene expression "bg " + rw_jgc.get("bg", "quarto_noite")
    "Antes da conversa."
    $ rw_jgc["antes"], rw_jgc["lido"] = rw_jgc_intocado(), []
    if "arg" in rw_jgc:
        call expression rw_jgc["label"] pass (rw_jgc["arg"]) from _rw_jgc_cena_arg
    else:
        call expression rw_jgc["label"] from _rw_jgc_cena
    "Fim da conversa."
    return

label rw_jgc_cozinha:
    $ im_mostrar_local({"poi": "favor_republica_cozinha"})
    "Antes da conversa."
    $ rw_jgc["antes"], rw_jgc["lido"] = rw_jgc_intocado(), []
    $ im_op = {"acao": "convivencia", "alvo": "rafa_cozinha", "poi": "favor_republica_cozinha"}
    call convivencia_encontro("rafa_cozinha") from _rw_jgc_cozinha
    "Fim da conversa."
    return

label rw_jgc_passeio:
    $ im_op = {"acao": "convivencia", "alvo": rw_jgc["label"], "poi": CONVIVENCIA_ENCONTROS[rw_jgc["label"]]["poi"]}
    $ im_mostrar_local(im_op)
    "Antes da conversa."
    $ rw_jgc["antes"], rw_jgc["lido"] = rw_jgc_intocado(), []
    call convivencia_encontro(rw_jgc["label"]) from _rw_jgc_passeio
    "Fim da conversa."
    return

label rw_jgc_oito:
    scene bg quarto_noite
    "Antes do tempo livre."
    call im_intermissao(8) from _rw_jgc_oito
    return

testsuite jogos_conversas:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 25
            renpy._rw_jgc_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.rw_so_texto)
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False, False)
        run Hide("quarto_ambiente")

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.rw_so_texto = renpy._rw_jgc_prefs
            del renpy._rw_jgc_prefs

    testcase quem_ouve_o_que:
        $ rw_jgc_r = rw_jgc_prova_rafa()
        assert eval rw_jgc_r == []
        $ rw_jgc_r = rw_jgc_prova_agenda()
        assert eval rw_jgc_r == []
        $ rw_jgc_r = rw_jgc_prova_recados()
        assert eval rw_jgc_r == []
        $ rw_jgc_r = rw_jgc_prova_pausa()
        assert eval rw_jgc_r == []
        $ rw_jgc_r = rw_jgc_prova_numeros()
        assert eval rw_jgc_r == []

    # A visita inteira, nas três rotas, para quem nunca jogou, no nível 1 e no nível 5.
    testcase cozinha_por_nivel:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter caso = [("nada", 4, "Lavar a louça", "cabe mais um", {"louca_nunca"}),
                          ("um", 4, "Quebrei tudo", "o cabo pesa", {"louca_nivel_1"}),
                          ("cinco", 6, "de verdade", "Quinhentos e dez", {"louca_nivel_4"})]
        $ rw_jgc_louca, rw_jgc_semana, rw_jgc_opcao, rw_jgc_fala, rw_jgc_marca = caso
        $ rw_jgc_base(rota, rw_jgc_semana, rw_jgc_louca)
        $ rw_jgc = {}
        run Jump("rw_jgc_cozinha")
        advance until screen "choice"
        assert eval renpy.showing("npc_roommate")
        click expression rw_jgc_opcao
        advance until eval rw_jgc_ouve() and (renpy.get_screen("choice") or _last_say_what == "Fim da conversa.")
        if screen "choice":
            click "Deixar ele jogar"
            advance until "Fim da conversa."
        assert eval any(rw_jgc_fala in l for l in rw_jgc["lido"]) and jogos_conversas == rw_jgc_marca
        assert eval rw_jgc_intocado() == rw_jgc["antes"] and convivencia_memoria == {"rafa_cozinha": rw_jgc_semana}
        assert eval louca_sabe_leo == (rw_jgc_louca == "cinco") and not any("se despedem" in l for l in rw_jgc["lido"])

    testcase continuar_falando:
        $ rw_jgc_base("startup", 6, "cinco")
        $ rw_jgc = {}
        run Jump("rw_jgc_cozinha")
        advance until screen "choice"
        click "Eu não conto"
        advance until screen "choice"
        click "Continuar falando"
        advance until screen "choice"
        click "Mandar um áudio"
        advance until eval renpy.get_screen("choice") or _last_say_what == "Fim da conversa."
        assert eval {"louca_nivel_4", "louca_nivel_5"} <= jogos_conversas and louca_sabe_leo

    # Recorde 900: a volta do Léo passa por dez pontos, aceite ou não. Recorde alto e sem jogo têm conversa própria.
    testcase revanche_respondida:
        parameter caso = [(900, "Eu passo ele", "na tomada", 910), (900, "Deixa ele ganhar", "ele não dorme", 910),
                          (900, "E você, quanto", "quatrocentos e trinta", 910), (1500, "Ele desistiu", "se aposentou", None),
                          (300, "Quase quem", "duzentos e dez", None), (None, "Podia ter falado", "para de ligar", None)]
        $ rw_jgc_pts, rw_jgc_opcao, rw_jgc_fala, rw_jgc_leo = caso
        $ rw_jgc_base("corporativo", 7, "um" if rw_jgc_pts else "nada")
        $ jogos_recorde = {"louca": rw_jgc_pts} if rw_jgc_pts else {}
        $ rw_jgc = {}
        run Jump("rw_jgc_cozinha")
        advance until screen "choice"
        click expression rw_jgc_opcao
        advance until eval rw_jgc_ouve() and (renpy.get_screen("choice") or _last_say_what == "Fim da conversa.")
        if screen "choice":
            click "Deixar ele jogar"
            advance until "Fim da conversa."
        assert eval any(rw_jgc_fala in l for l in rw_jgc["lido"]) and leo_revanche == rw_jgc_leo
        assert eval "rafa" in jogos_conversas and louca_sabe_leo and rw_jgc_intocado() == rw_jgc["antes"]
        assert eval (jogos_recorde.get("louca") == rw_jgc_pts) and jogos_rafa_novidade() != "louca_nivel_4"

    # Sem visitar Rafa: a virada da semana 6 fixa a volta uma vez, sem cena e sem comentário depois.
    testcase revanche_esquecida:
        $ rw_jgc_base("saude", 6, "um")
        $ jogos_recorde = {"louca": 900}
        $ rw_jgc = {"label": "jogos_fim_de_semana", "arg": 6}
        run Jump("rw_jgc_cena")
        advance until "Fim da conversa."
        assert eval leo_revanche == 910 and not louca_sabe_leo and jogos_conversas == set()
        $ jogos_recorde["louca"] = 1200
        $ jogos_fixar_revanche()
        $ im_semana_atual = 8
        assert eval leo_revanche == 910 and jogos_rafa_novidade() == "louca_escorredor"

    # Quem pulou a cozinha na 7 e continua a conversa na 8: Rafa conta o segredo e o placar de hoje.
    testcase placar_na_semana_oito:
        parameter caso = [(900, "Agora ele tá com 910"), (910, "Empate"), (920, "Agora você passou o Léo")]
        parameter sabe = [False, True]
        $ rw_jgc_base("saude", 6, "um")
        $ jogos_recorde = {"louca": 900}
        $ jogos_fixar_revanche()
        $ im_semana_atual = agenda_semana_atual = 8
        $ jogos_recorde, louca_sabe_leo = {"louca": caso[0]}, sabe
        $ rw_jgc = {}
        run Jump("rw_jgc_cozinha")
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "choice"
        click "Continuar falando"
        advance until eval rw_jgc_ouve() and renpy.get_screen("choice")
        assert eval any("passar mal" in l for l in rw_jgc["lido"]) == (sabe and caso[0] > 910)
        click "E o seu, de verdade?"
        advance until eval rw_jgc_ouve() and (renpy.get_screen("choice") or _last_say_what == "Fim da conversa.")
        $ rw_jgc_fala = renpy.substitute(" ".join(rw_jgc["lido"]))
        assert eval caso[1] in rw_jgc_fala and ("passou o Léo" in rw_jgc_fala) == (caso[0] > 910) and louca_sabe_leo

    # Quem alcança os mesmos 910 antes de visitar ouve que empatou.
    testcase empate_na_semana_sete:
        $ rw_jgc_base("startup", 7, "um")
        $ jogos_recorde, leo_revanche = {"louca": 910}, 910
        $ rw_jgc = {}
        run Jump("rw_jgc_cozinha")
        advance until eval rw_jgc_ouve() and renpy.get_screen("choice")
        assert eval any("Igualzinho a você" in l for l in rw_jgc["lido"]) and not any("Passou você" in l for l in rw_jgc["lido"])
        click "Deixa empatado"
        advance until eval renpy.get_screen("choice") or _last_say_what == "Fim da conversa."
        assert eval "rafa_leo" in jogos_conversas and jogos_recorde == {"louca": 910}

    # Cada papo, cada resposta: a conversa acontece uma vez e não mexe em nada mais.
    testcase papos_uma_vez:
        parameter caso = [("saude", 5, "jogos_papo_mateus", 0, "810"), ("saude", 5, "jogos_papo_mateus", 1, "810"),
                          ("saude", 5, "jogos_papo_ivo", 0, "por causa da árvore"), ("saude", 5, "jogos_papo_ivo", 1, "por causa da árvore"),
                          ("saude", 7, "jogos_papo_michelle", 0, "quinta"), ("saude", 7, "jogos_papo_michelle", 1, "quinta"),
                          ("startup", 5, "jogos_papo_joana", 0, "truque"), ("startup", 5, "jogos_papo_joana", 1, "truque"),
                          ("startup", 7, "jogos_papo_otavio", 0, "manjericão"), ("startup", 7, "jogos_papo_otavio", 1, "manjericão"),
                          ("corporativo", 6, "jogos_papo_jorge", 0, "onze e dez"), ("corporativo", 6, "jogos_papo_jorge", 1, "onze e dez"),
                          ("corporativo", 7, "jogos_papo_ingrid", 0, "Nenhum"), ("corporativo", 7, "jogos_papo_ingrid", 1, "Nenhum"),
                          ("corporativo", 7, "jogos_papo_edson", 0, "o sinal sumia"), ("corporativo", 7, "jogos_papo_edson", 1, "o sinal sumia")]
        $ rw_jgc_rota, rw_jgc_semana, rw_jgc_label, rw_jgc_n, rw_jgc_fala = caso
        $ rw_jgc_base(rw_jgc_rota, rw_jgc_semana)
        $ rw_jgc = {"label": rw_jgc_label}
        run Jump("rw_jgc_cena")
        advance until eval rw_jgc_ouve() and renpy.get_screen("choice")
        $ rw_jgc_opcao = "choice_opcao_%d" % rw_jgc_n
        click id rw_jgc_opcao
        advance until eval rw_jgc_ouve() and _last_say_what == "Fim da conversa."
        assert eval any(rw_jgc_fala in l for l in rw_jgc["lido"]) and jogos_conversas == {rw_jgc_label.split("_")[-1]}
        assert eval rw_jgc_intocado() == rw_jgc["antes"] and jogos_segredo == (rw_jgc_label.split("_")[-1] in ("ivo", "joana", "ingrid"))
        # Quem libera o nome na tabela disse o apelido na conversa, em qualquer resposta.
        assert eval not jogos_segredo or any(a in " ".join(rw_jgc["lido"]) for a in ("SOMBRA BOA", "NO DOBRO", "TIA NEIDE"))
        run Jump("rw_jgc_cena")
        advance until "Fim da conversa."
        assert eval rw_jgc["lido"] == []

    # As mensagens ficam no Papo na ordem em que chegaram, com a resposta escolhida.
    testcase recados_guardados:
        parameter caso = [("startup", 5, "st_mobile", "Quanto você fez", "davi", 5, {}),
                          ("saude", 5, "saude_npc_ivo", "não gosta de pombo", "ivo", 3, {"ivo_praca": 4}),
                          ("startup", 6, "st_npc_joana", "Que jogo", "joana", 3, {"joana_cafe": 4})]
        $ rw_jgc_rota, rw_jgc_semana, rw_jgc_cid, rw_jgc_opcao, rw_jgc_id, rw_jgc_n, rw_jgc_mem = caso
        $ rw_jgc_base(rw_jgc_rota, rw_jgc_semana)
        $ convivencia_memoria.update(rw_jgc_mem)
        $ setattr(store, "contato_" + rw_jgc_cid, True)
        if eval rw_jgc_id == "joana":
            $ jogos_conversas.add("davi")
        $ rw_jgc = {"label": "jogos_fim_de_semana", "arg": rw_jgc_semana}
        run Jump("rw_jgc_cena")
        advance until screen "choice"
        click expression rw_jgc_opcao
        advance until "Fim da conversa."
        $ rw_jgc_m = [m for m in conversa_mensagens(rw_jgc_cid) if "jogos_" in m["id"]]
        assert eval len(rw_jgc_m) == rw_jgc_n and rw_jgc_m[0]["id"] == "chega:jogos_" + rw_jgc_id
        assert eval [m["autor"] for m in rw_jgc_m].count("user") == 1 and not any("(mensagem)" in m["texto"] for m in rw_jgc_m)
        assert eval len(set(m["texto"] for m in rw_jgc_m)) == rw_jgc_n and rw_jgc_intocado() == rw_jgc["antes"]
        assert eval all((rw_jgc_cid, m["id"]) in rw_conversas_lidas for m in rw_jgc_m if m["autor"] != "user")
        # Só Seu Ivo e Joana escrevem sem hora. A de Davi vale para a mensagem e a resposta, e depois volta a de antes.
        assert eval {m["hora"] for m in rw_jgc_m} == {"21:00" if rw_jgc_id == "davi" else None} and (game_hour, game_minute) == (18, 0)
        $ conversa_entregar(rw_jgc_cid, "depois_da_virada", rw_jgc_cid, "Oi.")
        assert eval conversa_mensagens(rw_jgc_cid)[-1]["hora"] == "18:00"

    # Seu Ivo só está em primeiro enquanto ninguém passou dele.
    testcase ivo_na_lista:
        parameter caso = [(0, "em primeiro"), (9000, "aparece na lista")]
        $ rw_jgc_base("saude", 5)
        $ jogos_tem, jogos_recorde = {"pombo"}, {"pombo": caso[0]}
        $ rw_jgc = {"label": "jogos_recado_ivo"}
        run Jump("rw_jgc_cena")
        advance until screen "choice"
        assert eval renpy.showing("saude_npc_ivo") and (renpy.get_widget("choice", "choice_opcao_2") is not None) == (caso[0] == 0)
        click "Bom nome, Seu Ivo"
        advance until eval rw_jgc_ouve() and _last_say_what == "Fim da conversa."
        assert eval any(caso[1] in l for l in rw_jgc["lido"])

    # O convite de Joice espera no Papo. Ler na hora: aceitar abre a rodada, e sair no meio não muda a conversa.
    testcase joice_frescobol_e_depois:
        parameter caso = [("baixar", "espero. A cola tb", 6), ("bora", "bola errada", 6), ("hoje_nao", "Já perdi a conta", 4)]
        $ rw_jgc_oid, rw_jgc_fala, rw_jgc_n = caso
        $ rw_jgc_base("saude", 7)
        $ disponivel_joice = False
        if eval rw_jgc_oid == "bora":
            $ jogos_tem.add("frescobol")
        $ rw_jgc = {"label": "jogos_fim_de_semana", "arg": 7}
        run Jump("rw_jgc_cena")
        advance until screen "recado_aviso"
        if eval rw_jgc_oid == "baixar":
            screenshot rw_insp.cap("joice_aviso")
        click id "recado_ler_agora"
        pause until screen "chat_with_backend"
        if eval rw_jgc_oid == "baixar":
            pause .5
            screenshot rw_insp.cap("joice_papo")
        assert eval renpy.get_widget("chat_with_backend", "chat_hora") is not None and (game_hour, game_minute) == (21, 0)
        assert eval {o["id"] for o in chat_roteiro_opcoes("joice")} == {"hoje_nao", "bora" if rw_jgc_oid == "bora" else "baixar"}
        click id ("chat_escolha_" + rw_jgc_oid)
        pause until eval not chat_roteiro_pendente("joice")
        assert eval rw_jgc_fala in conversa_mensagens("joice")[-1]["texto"]
        click id "chat_fechar"
        if eval rw_jgc_oid != "hoje_nao":
            pause until screen "joguinhos"
            assert eval "frescobol" in jogos_tem and renpy.get_screen("joguinhos").scope["parceiro"] == "joice"
            click id "jogos_voltar"
            pause until screen "chat_with_backend"
            assert eval any("nem vi. Funcionou" in m["texto"] for m in conversa_mensagens("joice")) and "frescobol:joice" not in jogos_recorde
            click id "chat_fechar"
        advance until "Fim da conversa."
        assert eval len(conversa_mensagens("joice")) == rw_jgc_n and not disponivel_joice and rw_jgc_intocado() == rw_jgc["antes"]
        assert eval not jogos_comenta_partida("joice") and jogos_joice_resposta() is None
        $ jogos_recorde["frescobol:joice"] = (40, 6)
        $ rw_jgc = {"label": "jogos_joice_depois"}
        run Jump("rw_jgc_cena")
        advance until eval rw_jgc_ouve() and _last_say_what == "Fim da conversa."
        assert eval any("bola errada" in l for l in rw_jgc["lido"]) and not jogos_comenta_partida("joice")

    # Deixar para depois não prende a virada. Na semana 8 ainda dá para responder e jogar.
    testcase joice_ler_depois:
        $ rw_jgc_base("corporativo", 7)
        $ rw_jgc = {"label": "jogos_fim_de_semana", "arg": 7}
        run Jump("rw_jgc_cena")
        advance until screen "recado_aviso"
        click id "recado_depois"
        advance until "Fim da conversa."
        assert eval conversa_nao_lidas("joice") == 2 and "frescobol" not in jogos_tem
        assert eval {m["hora"] for m in conversa_mensagens("joice")} == {"21:00"}
        $ im_semana_atual = agenda_semana_atual = 8
        $ disponivel_joice = True
        $ jogos_convite_adiado(8)
        assert eval len(conversa_mensagens("joice")) == 2
        run Call("chat_no_aparelho", "joice")
        pause until screen "chat_with_backend"
        assert eval renpy.get_widget("chat_with_backend", "chat_hora") is not None
        click id "chat_escolha_depois"
        pause until eval not chat_roteiro_pendente("joice")
        click id "chat_fechar"
        pause until screen "joguinhos"
        click id "jogos_voltar"
        pause until screen "chat_with_backend"
        assert eval len(conversa_mensagens("joice")) == 5 and not any("nem vi" in m["texto"] for m in conversa_mensagens("joice"))

    # O convite que não coube na 7 já está no Papo quando o tempo livre da 8 abre, sem tirar o lugar do recado marcado.
    testcase joice_adiada_para_a_oito:
        parameter outras = [0, 1]
        # Lorena e a Vó já têm lugar marcado na semana 8: sobra um.
        $ rw_jgc_base("startup", 8)
        if eval outras == 1:
            $ conversa_entregar("st_ceo", "chega:teste", "st_ceo", "Oi.")
        run Jump("rw_jgc_oito")
        advance until screen "im_abertura_cartao"
        assert eval papo_entregue("joice", "chega:jogos_joice") == (outras == 0)
        assert eval ("joice_frescobol" in jogos_conversas) == (outras == 0)

    testcase joice_pilha_e_pombo:
        $ rw_jgc_base("saude", 4, "um")
        $ joice_escolha = "ouvir"
        $ rw_jgc = {"label": "jogos_joice_pilha"}
        run Jump("rw_jgc_cena")
        advance until screen "choice"
        click "Guardar o celular"
        advance until "Fim da conversa."
        assert eval "joice_pilha" not in jogos_conversas
        run Jump("rw_jgc_cena")
        advance until screen "choice"
        click "Virar a tela"
        advance until screen "choice"
        click "É só empilhar"
        advance until screen "choice"
        click "Contar que o jogo"
        advance until "Fim da conversa."
        assert eval "joice_pilha" in jogos_conversas and jogos_recorde == {"louca": 60} and louca_rodadas == 1
        $ rw_jgc = {"label": "jogos_joice_pombo"}
        run Jump("rw_jgc_cena")
        advance until screen "choice"
        assert not "molha pombo"
        click "Abanar a mão"
        advance until "Fim da conversa."
        assert eval rw_jgc_intocado() == rw_jgc["antes"]

    # Uma rodada no lugar do descanso; desistir antes de começar devolve o descanso.
    testcase pausa_do_trabalho:
        parameter caso = [("saude", 5, "developer_test"), ("startup", 6, "st_mobile"), ("corporativo", 5, "co_dev")]
        $ rw_jgc_rota, rw_jgc_semana, rw_jgc_cid = caso
        $ rw_jgc_base(rw_jgc_rota, rw_jgc_semana, "um")
        $ im_op = rw_jgc_descanso(rw_jgc_rota)
        $ rw_jgc = {"label": "jogos_pausa"}
        run Jump("rw_jgc_cena")
        advance until screen "choice"
        click "Jogar uma rodada"
        pause until screen "joguinhos"
        assert eval renpy.get_screen("joguinhos").scope["pausa"]
        click id "jogos_app_louca"
        pause until eval jogos_prova.pag() == "capa"
        click id "jogos_jogar"
        pause until eval jogos_prova.pag() == "jogo"
        run Function(jogos_prova.fim)
        pause until eval jogos_prova.pag() == "fim"
        click id "jogos_sair"
        pause until screen "say"
        assert eval "A rodada acaba" in _last_say_what
        advance until screen "choice"
        assert eval renpy.showing(rw_jgc_cid) and "segunda_" + rw_jgc_cid in jogos_conversas
        click id "choice_opcao_0"
        advance until "Fim da conversa."
        assert eval rw_jgc_intocado() == rw_jgc["antes"] and not renpy.showing(rw_jgc_cid)
        # Quem só descansa também entende do que o colega está falando.
        $ jogos_conversas.discard("segunda_" + rw_jgc_cid)
        run Jump("rw_jgc_cena")
        advance until screen "choice"
        click "Descansar"
        advance until eval rw_jgc_ouve() and renpy.get_screen("choice")
        # A cena de descanso pode ter a escolha dela antes do comentário.
        if eval not renpy.showing(rw_jgc_cid):
            click id "choice_opcao_0"
            advance until eval rw_jgc_ouve() and renpy.get_screen("choice") and renpy.showing(rw_jgc_cid)
        assert eval "Cabe Mais Um" in rw_jgc["lido"][-2] and rw_jgc["lido"][-2].startswith("{i}")
        click id "choice_opcao_0"
        advance until "Fim da conversa."
        # Desistir na lista: vem a cena de descanso, e ninguém comenta de novo.
        run Jump("rw_jgc_cena")
        advance until screen "choice"
        click "Jogar uma rodada"
        pause until screen "joguinhos"
        click id "jogos_fechar"
        advance until eval rw_jgc_ouve() and (renpy.get_screen("choice") or _last_say_what == "Fim da conversa.")
        if screen "choice":
            click id "choice_opcao_0"
            advance until eval rw_jgc_ouve() and _last_say_what == "Fim da conversa."
        assert eval rw_jgc["lido"] and "A rodada acaba" not in " ".join(rw_jgc["lido"])

    # O mesmo comentário uma vez por pessoa, só de quem foi sua dupla.
    testcase comentario_da_dupla:
        parameter caso = [("saude", "developer_management"), ("saude", "developer_ai"), ("startup", "st_estudante"),
                          ("startup", "st_ceo"), ("corporativo", "co_qualidade"), ("corporativo", "co_dev")]
        $ rw_jgc_base(caso[0], 6)
        $ rw_jgc = {"label": "jogos_depois", "arg": {"acao": "conversar", "alvo": caso[1], "poi": "x"}}
        run Jump("rw_jgc_cena")
        advance until "Fim da conversa."
        assert eval rw_jgc["lido"] == [] and not jogos_conversas
        $ jogos_recorde["frescobol:" + caso[1]] = (30, 4)
        run Jump("rw_jgc_cena")
        advance until eval rw_jgc_ouve() and _last_say_what == "Fim da conversa."
        assert eval len(rw_jgc["lido"]) == 2 and jogos_conversas == {"depois_" + caso[1]} and not renpy.showing(caso[1])
        run Jump("rw_jgc_cena")
        advance until "Fim da conversa."
        assert eval rw_jgc["lido"] == []

    testcase salvar_carregar_e_voltar:
        parameter caso = ["", "so_texto", "maior"]
        $ persistent.rw_so_texto, persistent.texto_maior = caso == "so_texto", caso == "maior"
        $ rw_jgc_base("startup", 5)
        $ rw_jgc = {"label": "jogos_fim_de_semana", "arg": 5}
        run Jump("rw_jgc_cena")
        advance until screen "choice"
        click "Brilho"
        advance until eval "tá guardado" in (_last_say_what or "")
        run FileSave("rw_jgc", confirm=False)
        advance
        run FileLoad("rw_jgc", confirm=False)
        pause until eval "tá guardado" in (_last_say_what or "")
        assert eval "davi" in jogos_conversas and len([m for m in conversa_mensagens("st_mobile") if "jogos_" in m["id"]]) in (4, 5)
        run Rollback()
        pause until eval "pão de queijo" in (_last_say_what or "")
        advance until "Fim da conversa."
        assert eval len([m for m in conversa_mensagens("st_mobile") if "jogos_" in m["id"]]) == 6
        # E na cozinha.
        $ rw_jgc_base("startup", 7, "um")
        $ jogos_recorde = {"louca": 900}
        $ rw_jgc = {}
        run Jump("rw_jgc_cozinha")
        advance until eval "por pouquinho" in (_last_say_what or "")
        run FileSave("rw_jgc", confirm=False)
        advance
        run FileLoad("rw_jgc", confirm=False)
        pause until eval "por pouquinho" in (_last_say_what or "")
        assert eval leo_revanche == 910 and "910" in renpy.substitute(_last_say_what) and renpy.showing("npc_roommate")
        run Rollback()
        pause until eval "não espalha" in (_last_say_what or "")
        advance until screen "choice"
        click "Deixa ele ganhar"
        advance until eval renpy.get_screen("choice") or _last_say_what == "Fim da conversa."
        assert eval leo_revanche == 910 and "rafa" in jogos_conversas

testsuite jogos_conversas_capturas:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 25
            renpy._rw_jgc_prefs = (persistent.texto_maior, _preferences.text_cps, persistent.vida_movimento)
            _preferences.text_cps = 0
            persistent.vida_movimento = False
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False, False)
        run Hide("quarto_ambiente")

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, persistent.vida_movimento = renpy._rw_jgc_prefs
            del renpy._rw_jgc_prefs

    testcase cenas:
        parameter maior = [False, True]
        parameter caso = [("cozinha", "saude", 7, "rw_jgc_cozinha", None, None, "npc_roommate", "por pouquinho"),
                          ("escorredor", "startup", 8, "rw_jgc_cozinha", None, None, "npc_roommate", "que bonito"),
                          ("davi", "startup", 5, "rw_jgc_cena", "jogos_papo_davi", "quarto_noite", "st_mobile", "a tampa acha"),
                          ("ivo", "saude", 5, "rw_jgc_cena", "jogos_recado_ivo", "quarto_manha", "saude_npc_ivo", "SOMBRA BOA"),
                          ("joana", "startup", 6, "rw_jgc_cena", "jogos_recado_joana", "quarto_manha", "st_npc_joana", "procurando truque"),
                          ("pausa_cesar", "saude", 5, "rw_jgc_cena", "louca_segunda_saude", "empresa_cafe_tarde", "developer_test", "Cabe Mais Um"),
                          ("pausa_davi", "startup", 6, "rw_jgc_cena", "louca_segunda_startup", "startup_coworking_manha", "st_mobile", "a peça amassa"),
                          ("pausa_kaua", "corporativo", 5, "rw_jgc_cena", "louca_segunda_corporativo", "cafe_torre_terreo_dia", "co_dev", "uma da manhã"),
                          ("ivo_praca", "saude", 5, "rw_jgc_passeio", "ivo_praca", None, "saude_npc_ivo", "por causa da árvore"),
                          ("joana_cafe", "startup", 6, "rw_jgc_passeio", "joana_cafe", None, "st_npc_joana", "quase no meu recorde")]
        $ persistent.texto_maior = maior
        $ rw_jgc_nome, rw_jgc_rota, rw_jgc_semana, rw_jgc_onde, rw_jgc_label, rw_jgc_bg, rw_jgc_tag, rw_jgc_fala = caso
        $ rw_jgc_base(rw_jgc_rota, rw_jgc_semana, "um")
        $ jogos_recorde = {"louca": 900}
        # Joana só passeia quando não há encontro da mentoria à espera dela.
        $ mentoria_passos = dict(startup=5)
        $ chat_conhecidos_semana = dict(chat_conhecidos_semana, saude_npc_ivo=1, st_npc_joana=1)
        $ rw_jgc = {"label": rw_jgc_label, "bg": rw_jgc_bg}
        run Jump(rw_jgc_onde)
        advance until eval rw_jgc_chegou()
        # Na praça e no café, a conversa do jogo vem depois das respostas do próprio passeio.
        if eval renpy.get_screen("choice") and rw_jgc_fala not in (_last_say_what or ""):
            click id "choice_opcao_0"
            advance until eval rw_jgc_chegou()
        if eval renpy.get_screen("choice") and rw_jgc_fala not in (_last_say_what or ""):
            click id "choice_opcao_0"
            advance until eval rw_jgc_chegou()
        if eval renpy.get_screen("choice") and rw_jgc_fala not in (_last_say_what or ""):
            click id "choice_opcao_0"
            advance until eval rw_jgc_chegou()
        pause 1.0
        assert eval rw_jgc_fala in _last_say_what and renpy.showing(rw_jgc_tag)
        # Quem escreve de longe aparece na moldura da fala.
        assert eval rw_jgc_bg not in ("quarto_noite", "quarto_manha") or retrato_remoto_na_fala()
        screenshot rw_insp.cap(rw_jgc_nome, maior)
        advance until screen "choice"
        pause .5
        screenshot rw_insp.cap(rw_jgc_nome + "_respostas", maior)
