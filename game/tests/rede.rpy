# Suíte de "Feche a saída": regras, três salas nos dois modos, save, rollback, convite e laboratório.
# Capturas e medição (com RW_INSPECAO_DIR definido): test rede_capturas
init 902 python:
    import os as _rr_os

    def rw_rede_passo():
        """O próximo clique do passo a passo até o fim: usado aqui e pelo autopiloto."""
        s = rede
        if s["fase"] == "fim":
            return ("sair",)
        if s["cartao"]:
            return ("cartao",)
        if s["sala"] == 1:
            if s["limpa"]:
                return ("celular",) if s["espera_cel"] else ("rosto", "aparelho")
            n = rede_proximo()
            if not n or rede_falta(n) or s["seg"] == n:
                return ("grupo",)
            return ("ligar", n)
        if s["sala"] == 2:
            if s["papeis"] and not s["viu"].get("papeisF"):
                return ("minuto",)
            return ("ligar", next(k for k in ("troca", "papeis", "sessao") if not s[k]))
        for k in ("registro", "alerta"):
            if not s[k]:
                return ("ligar", k)
        if len(s["bloq"]) > 2:
            return ("ligar", "backup")
        return ("conta", next(i for i, c in enumerate(REDE_CONTAS) if c[1] > 9 and i not in s["bloq"] + s["conf"]))

    def rw_rede_mao(w):
        """Para onde um jogador iria: comando de RedeMundo.passo."""
        s, alvo = rede, None
        if s["cartao"] or s["trans"] or s["fim"]:
            return {}
        if s["sala"] == 1:
            n = rede_proximo()
            if n and s["seg"] != n:
                alvo = n
            elif s["espera_cel"] and any(p.s == "espera" for p in w.gente):
                alvo = (700, 690)
            elif s["limpa"] and s["rosto"] != "aparelho":
                alvo = (800, 120) if w.carrega else (1090, 120)
        elif s["sala"] == 2:
            alvo = next((k for k in ("troca", "papeis") if not s[k]), None) or (None if not s["viu"].get("papeisF") else "sessao")
        else:
            alvo = next((k for k in ("registro", "alerta") if not s[k]), None) or ("backup" if len(s["bloq"]) > 2 else None)
            if not alvo:
                p = next(p for p in w.gente if REDE_CONTAS[p.i][1] > 9 and p.i not in s["bloq"] + s["conf"])
                alvo = (p.x, p.y)
        if isinstance(alvo, str):
            alvo = next((x, y) for k, x, y in rede_camadas_da_sala() if k == alvo)
        return {"alvo": alvo} if alvo else {}

    def rw_rede_tempo_ate(condicao, limite=240.0, dt=1 / 30.0):
        """Avança o tempo real sem esperar o relógio, no passo fixo de um jogador a 30 quadros."""
        t = 0
        while t < limite and not condicao(rede):
            if rede["cartao"]:
                rede_fecha_cartao()
            w = RedeMundo.pega()
            w.passo(dt, **rw_rede_mao(w))
            t += dt
        if not condicao(rede):
            raise Exception("não chegou em %ss: sala %s, %s" % (limite, rede["sala"], rede_agora()))
        return t

    def rw_rede_passo_ate(condicao):
        for _i in range(80):
            if condicao(rede):
                return
            rede_responde(rw_rede_passo())
        raise Exception("passo a passo não chegou: sala %s" % rede["sala"])

    def rw_rede_foto(nome):
        with open("%s/%s.png" % (_rr_os.environ["RW_INSPECAO_DIR"], nome), "wb") as f:
            f.write(renpy.screenshot_to_bytes(None))

    def rw_rede_medida(nome):
        import json
        m, RedeArena.medidas = RedeArena.medidas, []
        gastos = sorted(b for a, b in m)
        vaos = sorted(b[0] - a[0] for a, b in zip(m, m[1:]))
        w = RedeMundo.atual
        r = {"quadros": len(m), "fps_medio": round(len(vaos) / sum(vaos), 1), "vao_p95_ms": round(vaos[int(len(vaos) * .95)] * 1000, 1),
             "vao_max_ms": round(vaos[-1] * 1000, 1), "desenho_medio_ms": round(sum(gastos) / len(gastos) * 1000, 2),
             "desenho_p95_ms": round(gastos[int(len(gastos) * .95)] * 1000, 2), "invasores": len(w.invasores), "gente": len(w.gente),
             "renderizador": str(renpy.get_renderer_info())}
        with open(_rr_os.environ["RW_INSPECAO_DIR"] + "/medidas.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps({nome: r}) + "\n")

label rw_teste_rede(modo="tempo", sala=1):
    window hide
    $ rede_comeca(modo)
    $ rede["sala"] = sala
    if sala > 1:
        $ rede.update(limpa=True, celular=True, rosto="aparelho", seg="chave", vistos=list(REDE_DEGRAUS), testadas=list(REDE_DEGRAUS))
    if sala > 2:
        $ rede.update(troca=True, papeis=True, sessao=True)
    $ rede_entra_sala()
    call rede_laco from _rw_teste_rede_laco
    "Fim do teste da rede."
    return

init python:
    def rw_rede_op():
        return next(o for o in im_opcoes(7, todas=True) if o["acao"] == "laboratorio_rede")

    def rw_rede_reg():
        return (store.im_minutos, (store.game_hour, store.game_minute), len(im_registro_bloco(7)["acoes"]))

# O laboratório pelo caminho do mapa, com cobrança e registro.
label rw_teste_rede_mapa:
    call im_executar(7, ("acao", "laboratorio", "laboratorio_rede", "laboratorio"))
    "De volta ao mapa."
    return

# Encerra a interação atual, como um marco da arena.
screen rw_rede_marco():
    zorder 900
    timer .01 action [Hide("rw_rede_marco"), Return("marco")]

testsuite rede_capturas:
    enabled False
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 120
            renpy.set_physical_size((1920, 1080))
            persistent.vida_movimento = True
            persistent.texto_maior = False
            RedeArena.vigia_foco = False
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"

    # Doze invasores ao mesmo tempo: o dobro do pior caso do jogo.
    testcase medir:
        run Function(renpy.call, "rw_teste_rede", "tempo", 1)
        pause until screen "rede_tela"
        pause 2.0
        $ RedeArena.medidas = []
        pause 6.0
        $ rw_rede_medida("sala1")
        python hide:
            w = RedeMundo.pega()
            for i in range(12):
                w.invasores.append(_rede_invasor(700 + i * 40, 120 + i * 45, tipo=REDE_ONDA[i % 5], s="parado", q=20))
            for i in range(60):
                w.brilho(600 + i * 12, 400, "luz", 3)
        $ RedeArena.medidas = []
        pause 6.0
        $ rw_rede_medida("doze_invasores")
        $ rw_rede_foto("medir")
        $ RedeArena.medidas = None

    # Uma foto de cada sala nos dois modos e nos dois tamanhos de texto, mais convite, conversa e fim.
    testcase salas:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ renpy._rw_suf = "_maior" if maior else ""
        run Function(renpy.call, "rw_teste_rede", "tempo", 1)
        pause until screen "rede_tela"
        python hide:
            rw_rede_tempo_ate(lambda s: s["cartao"])
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 1.0
        $ rw_rede_foto("cartao" + renpy._rw_suf)
        python hide:
            rw_rede_tempo_ate(lambda s: s["seg"] == "sms" and not s["cartao"])
            w = RedeMundo.pega()
            for i in range(110):
                w.passo(1 / 30.0, luz=i > 100)
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.3
        $ rw_rede_foto("sala1" + renpy._rw_suf)
        $ rw_rede_tempo_ate(lambda s: s["limpa"] and s["celular"])
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.3
        $ rw_rede_foto("sala1_rosto" + renpy._rw_suf)
        python hide:
            rw_rede_tempo_ate(lambda s: s["sala"] == 2 and s["troca"])
            w = RedeMundo.pega()
            for i in range(50):
                w.passo(1 / 30.0, dx=-1 if i < 25 else 0)
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.3
        $ rw_rede_foto("sala2" + renpy._rw_suf)
        $ rw_rede_tempo_ate(lambda s: s["sala"] == 3 and not s["cartao"])
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.5
        $ rw_rede_foto("sala3_antes" + renpy._rw_suf)
        python hide:
            rw_rede_tempo_ate(lambda s: s["alerta"] and len(s["bloq"]) == 1)
            w = RedeMundo.pega()
            for i in range(40):
                w.passo(1 / 30.0)
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.3
        $ rw_rede_foto("sala3" + renpy._rw_suf)
        $ rw_rede_tempo_ate(lambda s: s["fase"] == "fim")
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.6
        $ rw_rede_foto("fim" + renpy._rw_suf)
        click id "rede_doze"
        pause 0.4
        keysym "K_PAGEDOWN"
        pause 0.4
        $ rw_rede_foto("fim_camadas" + renpy._rw_suf)

    testcase passos:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ renpy._rw_suf = "_maior" if maior else ""
        run Function(renpy.call, "rw_teste_rede", "passo", 1)
        pause until screen "rede_tela"
        $ rw_rede_passo_ate(lambda s: "email" in s["vistos"])
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.5
        $ rw_rede_foto("passo1" + renpy._rw_suf)
        $ rw_rede_passo_ate(lambda s: s["sala"] == 2 and s["troca"])
        $ rede_passo_minuto()
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.5
        $ rw_rede_foto("passo2" + renpy._rw_suf)
        $ rw_rede_passo_ate(lambda s: s["sala"] == 3 and not s["cartao"])
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.5
        $ rw_rede_foto("passo3_antes" + renpy._rw_suf)
        $ rw_rede_passo_ate(lambda s: len(s["bloq"]) == 2)
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.5
        $ rw_rede_foto("passo3" + renpy._rw_suf)

    testcase historia:
        $ set_time(19, 0)
        run Function(renpy.call, "rede_convite_semana7")
        advance until "Ainda bem que você tá de pé"
        pause 3.0
        $ rw_rede_foto("convite")
        advance until screen "choice"
        $ rw_rede_foto("convite_menu")
        click "Vou agora"
        advance until "Cheguei com reforço"
        pause 2.5
        $ rw_rede_foto("laboratorio_rafa")
        advance until "Você e mais 41"
        pause 2.5
        $ rw_rede_foto("laboratorio_helena")
        advance until "que bom que veio mais gente" timeout 30
        pause 2.5
        $ rw_rede_foto("laboratorio_neutra")
        advance until screen "rede_escolha"
        pause 0.4
        $ rw_rede_foto("escolha")

testsuite rede:
    before testcase:
        python hide:
            renpy._rw_rede_prefs = (persistent.vida_movimento, persistent.texto_maior, persistent.rede_devagar, _preferences.transitions)
            persistent.vida_movimento, persistent.texto_maior, persistent.rede_devagar = True, False, False
            RedeArena.vigia_foco = False
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"

    after testcase:
        python hide:
            persistent.vida_movimento, persistent.texto_maior, persistent.rede_devagar, _preferences.transitions = renpy._rw_rede_prefs
            RedeArena.vigia_foco = True

    testcase porta_segue_a_regra:
        # Quem passa por cada camada: é o conteúdo que o jogo ensina.
        assert eval {seg: [t for t in REDE_ONDA if rede_julga(t, seg)[0]] for seg in (None,) + REDE_DEGRAUS} == {None: ["copia", "chip", "caixa", "isca"], "email": ["caixa", "isca"], "sms": ["chip", "isca"], "app": ["isca"], "chave": []}
        # Seis camadas têm cartão e todas têm imagem de botão e de ficha.
        assert eval all(renpy.loadable("images/evolucao/rede/ficha_%s@2.webp" % k) for k in REDE_ORDEM)
        assert eval all(renpy.loadable("images/evolucao/rede/%s%s.webp" % (n, "" if n in REDE_SEM_DOBRO else "@2")) for n in REDE_FOLHAS)

    testcase degraus_abrem_em_ordem:
        $ rede_comeca("passo")
        assert eval [rede_falta(k) for k in REDE_DEGRAUS] == ["senha", "email", "sms", "app"]
        assert eval not rede_acende("email") and not rede_acende("chave") and rede["seg"] is None
        $ rede_passo_grupo()
        assert eval rede_falta("email") is None and rede_falta("sms") == "email"
        python hide:
            for k in REDE_DEGRAUS:
                i = REDE_DEGRAUS.index(k)
                assert all(not rede_acende(q) for q in REDE_DEGRAUS[i + 1:])
                assert rede_acende(k) and k not in rede["vistos"]
                rede_passo_grupo()
                assert k in rede["vistos"]
            # Voltar a um degrau já aberto continua possível.
            assert rede["limpa"] and rede_acende("email")

    testcase sala2_e_livre_e_alerta_espera_o_registro:
        python hide:
            import itertools
            for ordem in itertools.permutations(("troca", "papeis", "sessao")):
                rede_comeca("passo")
                rw_rede_passo_ate(lambda s: s["sala"] == 2 and not s["cartao"])
                for k in ordem:
                    assert rede_falta(k) is None and rede_acende(k), (ordem, k)
                rede_passo_minuto()
                assert rede["cartao"] == ["sala", 2], ordem
            rede_fecha_cartao()
            assert rede["sala"] == 3 and rede_falta("alerta") == "registro"
            assert not rede_acende("alerta") and not rede["alerta"]
            rede_confere_conta(1)
            assert rede["bloq"] == []
            assert not rede_acende("backup")
            assert rede_acende("registro") and rede_acende("alerta")

    testcase marli_nao_e_bloqueada_e_backup_vem_no_fim:
        python hide:
            rede_comeca("passo")
            rw_rede_passo_ate(lambda s: s["sala"] == 3 and s["alerta"])
            rede_confere_conta(3)
            assert rede["conf"] == [3] and rede["bloq"] == []
            for i in (1, 5):
                rede_confere_conta(i)
            assert rede["apagou"] and not rede_acende("backup")
            rede_confere_conta(7)
            antes = rede["saiu"]
            assert rede_acende("backup") and rede["fim"] and rede["saiu"] == antes

    testcase voltar_um_passo_desfaz_inteiro:
        python hide:
            rede_comeca("passo")
            rede_passo_grupo()
            antes = (rede["saiu"], repr(rede["cad"]), rede["seg"], repr(rede["vistos"]))
            rede_acende("email")
            rede_passo_grupo()
            rede_volta_passo()
            rede_volta_passo()
            assert (rede["saiu"], repr(rede["cad"]), rede["seg"], repr(rede["vistos"])) == antes
            rede_volta_passo()
            assert rede["saiu"] == 340 and not rede["hist"]
            rede_volta_passo()

    testcase refazer_a_sala_preserva_as_outras:
        python hide:
            rede_comeca("passo")
            rw_rede_passo_ate(lambda s: s["sala"] == 2 and s["troca"])
            rede_refaz_sala()
            assert rede["sala"] == 2 and not rede["troca"] and rede["seg"] == "chave" and rede["celular"]
            rw_rede_passo_ate(lambda s: s["sala"] == 3 and s["registro"])
            rede_refaz_sala()
            assert rede["sala"] == 3 and not rede["registro"] and rede["papeis"] and rede["sessao"]
            rw_rede_passo_ate(lambda s: s["fase"] == "fim")

    # O mundo em movimento, no passo de 30 quadros, sem esperar o relógio.
    testcase tempo_real_chega_ao_fim:
        parameter movimento = [True, False]
        $ persistent.vida_movimento = movimento
        python hide:
            rede_comeca("tempo")
            t1 = rw_rede_tempo_ate(lambda s: s["sala"] == 2)
            t2 = rw_rede_tempo_ate(lambda s: s["sala"] == 3)
            t3 = rw_rede_tempo_ate(lambda s: s["fase"] == "fim")
            renpy.log("rede: salas em %d, %d e %d s" % (t1, t2, t3))
            assert rede["fim"] and len(rede["feito"]) == 12 and rede["saiu"] > 340
        assert eval all(rede["viu"].get("c_" + k) for k in ("email", "sms", "app", "chave", "troca", "papeis", "sessao", "registro", "alerta", "backup"))

    testcase luz_devolve_a_ficha_e_so_atrasa:
        python hide:
            rede_comeca("tempo")
            w = RedeMundo.pega()
            w.prox = 999
            ficha = rede_copia_ficha(20)
            t = _rede_invasor(1100, 450, tipo="copia", s="sai", q=20, ficha=ficha)
            w.invasores.append(t)
            assert any(c["e"] == "copiada" for c in rede["cad"])
            for i in range(20):
                w.passo(1 / 30.0, luz=True)
                if t.q == 0:
                    break
            assert t.q == 0 and t.s == "foge" and rede["luz"] == 20 and rede["saiu"] == 340
            assert not any(c["e"] == "copiada" for c in rede["cad"])

    testcase alerta_trancado_na_arena:
        python hide:
            rede_comeca("tempo")
            rede.update(sala=3)
            rede_entra_sala()
            w = RedeMundo.pega()
            for i in range(60):
                w.passo(1 / 30.0, alvo=(830, 800))
            assert not rede["alerta"]
            assert any(e.texto == REDE_FALTA["registro"][1] for e in w.etiquetas)

    testcase teclado_move_pausa_e_solta:
        run Function(renpy.call, "rw_teste_rede", "tempo", 1)
        pause until screen "rede_tela"
        $ RedeMundo.pega().prox = 999
        $ renpy._rw_rede_x = RedeMundo.pega().v.x
        $ RedeTeclas.baixo.add("d")
        pause 0.3
        # keysym aperta e solta: soltar para a seta.
        keysym "K_RIGHT"
        pause 0.2
        assert eval RedeMundo.pega().v.x > renpy._rw_rede_x and not RedeTeclas.baixo
        $ RedeTeclas.baixo.add("luz")
        keysym "K_p"
        pause 0.3
        assert eval RedeMundo.pausa and not RedeTeclas.baixo
        $ renpy._rw_rede_t = RedeMundo.pega().t
        pause 0.4
        assert eval RedeMundo.pega().t == renpy._rw_rede_t
        # Em pausa, os botões funcionam; "Continuar" volta ao jogo.
        click id "rede_pausar"
        pause 0.3
        assert eval not RedeMundo.pausa and RedeMundo.pega().t > renpy._rw_rede_t
        keysym "K_ESCAPE"
        pause 0.3
        assert eval RedeMundo.pausa and not renpy.context()._menu
        keysym "K_ESCAPE"
        pause until eval renpy.context()._menu
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause until screen "rede_tela"

    testcase passo_a_passo_pelos_botoes:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Function(renpy.call, "rw_teste_rede", "passo", 1)
        pause until screen "rede_tela"
        # Botão com cadeado não aciona.
        click id "rede_ligar_email"
        assert eval rede["seg"] is None
        click id "rede_grupo"
        pause until eval rede["ondas"] == 1
        click id "rede_ligar_email"
        pause until eval rede["seg"] == "email"
        python hide:
            for _i in range(40):
                if rede["cartao"]:
                    break
                rede_responde(rw_rede_passo())
        $ renpy.restart_interaction()
        pause 0.8
        click id "rede_cartao_ok"
        pause until eval rede["sala"] == 2

    testcase save_no_meio_recomeca_em_pausa:
        run Function(renpy.call, "rw_teste_rede", "tempo", 3)
        pause until screen "rede_tela"
        $ rede_acende("registro")
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        # O save guarda o começo da interação: salvar antes de o marco fechá-la perderia a camada.
        pause until eval renpy.get_screen("rw_rede_marco") is None and renpy.get_screen("rede_tela") is not None timeout 15
        pause until eval rede["registro"] and RedeMundo.atual is not None
        run FileSave("rw_rede", confirm=False)
        pause 0.3
        $ rede["registro"] = False
        run FileLoad("rw_rede", confirm=False)
        pause until screen "rede_tela"
        # A tela de antes de carregar ainda conta como aberta: espere o estado voltar.
        pause until eval rede["registro"] timeout 15
        assert eval rede["registro"] and rede["sala"] == 3 and RedeMundo.pausa
        # O mundo é outro, montado a partir do estado carregado.
        assert eval RedeMundo.pega().estado is rede
        $ rede_acende("alerta")
        assert eval rede["alerta"]

    testcase rollback_volta_a_camada:
        run Function(renpy.call, "rw_teste_rede", "passo", 2)
        pause until screen "rede_tela"
        click id "rede_ligar_troca"
        pause until eval rede["troca"]
        click id "rede_ligar_papeis"
        pause until eval rede["papeis"]
        run Rollback()
        pause until screen "rede_tela"
        assert eval rede["troca"] and not rede["papeis"]

    testcase save_antigo_sem_o_estado_novo:
        # Save anterior ao minijogo: as variáveis nascem com o valor padrão.
        assert eval rede is None and rede_convite is None and not rede_concluida
        $ im_semana_atual = 7
        assert eval not rede_aberta()
        $ im_semana_atual = 8
        assert eval rede_aberta()

    testcase convite_so_ouvir:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ set_time(19, 0)
        run Function(renpy.call, "im_ponto_parada", 7)
        if eval rota == "startup":
            # No domingo, a mensagem de Davi sobre o joguinho chega antes de Rafa.
            advance until screen "choice"
            click "Quanto você fez?"
            pause until not screen "choice"
        advance until screen "choice"
        assert eval (game_hour, game_minute) == (21, 20) and renpy.showing("npc_roommate preocupado")
        click "Só me conta como foi"
        advance until screen "agenda_virada"
        assert eval rede_convite == "contado" and rede_registro_id() in registros
        assert eval not rede_concluida and not conquistas_extra_obtidas()
        # O registro é extra: não entra nos oito da rota.
        assert eval registros_contagem()[1] == 8 and rede_registro_id() not in [r["id"] for r in route_records()]

    testcase convite_jogar_da_conquista:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ jogos_conversas.add("davi")  # a mensagem dele já está em convite_so_ouvir
        $ set_time(19, 0)
        run Function(renpy.call, "im_ponto_parada", 7)
        advance until screen "choice"
        click "Vou agora"
        advance until screen "rede_escolha"
        click id "rede_modo_passo"
        pause until screen "rede_tela"
        $ rw_rede_passo_ate(lambda s: s["fase"] == "fim")
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause until eval rede_concluida
        assert eval rede_registro_id() in registros and "rede_concluida" in [c["id"] for c in conquistas_extra_obtidas()]
        assert eval [c["icone"] for t, l in conquistas_biblioteca() for c in l if c["id"] == "conq_rede_concluida"] == ["images/evolucao/rede/conquista.png"]
        click id "rede_terminar"
        advance until screen "agenda_virada"
        assert eval rede is None and rede_convite == "aceito"

    testcase mais_tarde_abre_o_laboratorio:
        $ jogos_conversas.add("davi")  # a mensagem dele já está em convite_so_ouvir
        $ set_time(19, 0)
        assert eval cenarios_poi_estado({"id": "laboratorio", "estado": "aberto", "acoes": ["laboratorio_rever"]})["estado"] == "fechado"
        run Function(renpy.call, "im_ponto_parada", 7)
        advance until screen "choice"
        click "Mais tarde"
        advance until screen "agenda_virada"
        assert eval rede_convite == "depois" and rede_registro_id() not in registros
        $ set_time(19, 0)
        assert eval "laboratorio_rede" in cenarios_poi_estado({"id": "laboratorio", "estado": "aberto", "acoes": ["laboratorio_rever"]})["acoes"]
        assert eval cenarios_poi_estado({"id": "laboratorio", "estado": "aberto", "acoes": []})["estado"] == "aberto"
        assert eval cenarios_motivo("laboratorio_rever", 1140, 1155) is not None and cenarios_motivo("laboratorio_rede", 1140, 1170) is None
        run Function(renpy.call, "cenario_laboratorio_rede")
        advance until screen "rede_escolha"
        click id "rede_nao"
        pause until not screen "rede_escolha"

    # Recusar não custa; parar cobra uma vez e deixa retomar; terminar registra.
    testcase save_antigo_na_arena_acerta_o_relogio:
        # O save antigo pagava ao entrar e só andava com o relógio ao terminar.
        python hide:
            store.rede_convite, store.im_semana_atual, store.im_bloco_atual = "depois", 7, "principal"
            store.im_blocos, store.im_feitas, store.im_local, store.im_minutos = {}, {}, "laboratorio", 40
            set_time(15, 0)
            im_registro_bloco(7)
            op = rw_rede_op()
            im_pagar_acao(op)
            assert rw_rede_reg() == (10, (15, 0), 0)
            assert not rede_acertar_conta(op, "meio") and rw_rede_reg() == (10, (15, 30), 0)
            assert not rede_acertar_conta(rw_rede_op(), "meio") and rw_rede_reg() == (10, (15, 30), 0)

    testcase laboratorio_cobra_so_quem_joga:
        python hide:
            store.rede, store.rede_convite, store.im_semana_atual, store.im_bloco_atual = None, "depois", 7, "principal"
            store.im_blocos, store.im_feitas, store.im_local, store.im_minutos = {}, {}, "laboratorio", 40
            set_time(15, 0)
            im_registro_bloco(7)
        run Call("rw_teste_rede_mapa")
        advance until screen "rede_escolha"
        click id "rede_nao"
        advance until "De volta ao mapa."
        assert eval rw_rede_reg() == (40, (15, 0), 0) and rw_rede_op()["ok"]
        run Call("rw_teste_rede_mapa")
        advance until screen "rede_escolha"
        click id "rede_modo_passo"
        pause until screen "rede_tela"
        $ rw_rede_passo_ate(lambda s: s["sala"] == 2)
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.3
        click id "rede_sair"
        advance until "De volta ao mapa."
        assert eval rede["sala"] == 2 and rw_rede_reg() == (10, (15, 30), 0)
        # Sobraram 10 minutos, menos que os 30 do jogo, e a volta continua aberta.
        assert eval rw_rede_op()["ok"] and rw_rede_op()["min_acao"] == 0
        run Call("rw_teste_rede_mapa")
        advance until screen "rede_escolha"
        click id "rede_continuar"
        pause until screen "rede_tela"
        $ rw_rede_passo_ate(lambda s: s["fase"] == "fim")
        $ renpy.show_screen("rw_rede_marco")
        $ renpy.restart_interaction()
        pause 0.3
        click id "rede_terminar"
        advance until "De volta ao mapa."
        assert eval rede is None and rw_rede_reg() == (10, (15, 30), 1) and rw_rede_op()["feita"]
