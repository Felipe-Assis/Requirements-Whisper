# A luz de alerta do incidente (co_16b): o plano da sala vazia e o quadro "chave" do minijogo.
init python in rw_alerta:
    import store, time
    import renpy.exports as renpy
    from renpy.store import persistent

    # Lateral dos racks da esquerda, no plano aberto, e o quadro da Chave geral, em pixels de 1920 x 1080.
    PLANO = (60, 250, 600, 500)
    QUADRO = (454, 480, 400, 150)
    # Piso do corredor e teto: o vermelho chega num e quase não chega no outro.
    PISO = (640, 700, 260, 60)
    amostras = []
    onde = None

    def tela():
        return renpy.display.draw.screenshot(renpy.display.interface.surftree)

    def cor(caixa, t=None, passo=10):
        """Cor média da caixa, de 0 a 255."""
        t = t or tela()
        w, h = t.get_size()
        x0, y0, lw, lh = caixa
        pontos = [t.get_at((x * w // 1920, y * h // 1080))[:3] for x in range(x0, x0 + lw, passo) for y in range(y0, y0 + lh, passo)]
        return tuple(sum(c[i] for c in pontos) / len(pontos) for i in range(3))

    def vermelho(caixa, t=None):
        """Quanto o vermelho passa da média do verde e do azul."""
        r, g, b = cor(caixa, t)
        return r - (g + b) / 2

    def leds(caixa):
        """(verdes ou azuis vivos, vermelhos vivos) na caixa, de 2 em 2 pixels."""
        t = tela()
        w, h = t.get_size()
        x0, y0, lw, lh = caixa
        frios = quentes = 0
        for x in range(x0, x0 + lw, 2):
            for y in range(y0, y0 + lh, 2):
                r, g, b = t.get_at((x * w // 1920, y * h // 1080))[:3]
                frios += max(g, b) > 110 and max(g, b) - r > 60
                quentes += r > 105 and r - b > 55 and g < .45 * r
        return frios, quentes

    livre = 0.0

    def olha():
        global livre
        # Com a máquina cheia, a foto demora mais que os 50 ms entre duas chamadas e não sobra vez para desenhar.
        # Cada foto deixa livre depois dela o mesmo tempo que gastou.
        comeco = time.time()
        if comeco < livre:
            return
        t = tela()
        tudo = cor((0, 0, 1920, 1080), t, 40)
        amostras.append((comeco, vermelho(onde, t), tudo))
        livre = 2 * time.time() - comeco

    def subidas():
        """Instantes em que o vermelho sobe pela média: um por ciclo."""
        v = [a[1] for a in amostras]
        media = sum(v) / max(1, len(v))
        return [amostras[i][0] - amostras[0][0] for i in range(1, len(v)) if v[i - 1] < media <= v[i]]

    def mediu():
        """Nove segundos e um ciclo inteiro. Com a máquina cheia, o ciclo é mais lento."""
        return len(amostras) > 1 and amostras[-1][0] - amostras[0][0] >= 9 and max(a[1] for a in amostras) - min(a[1] for a in amostras) > 4 and len(subidas()) >= 2

    def comeca(caixa):
        global onde, livre
        onde, livre = caixa, 0.0
        del amostras[:]
        # O motor chama a cada 50 ms.
        if olha not in renpy.config.periodic_callbacks:
            renpy.config.periodic_callbacks.append(olha)

    def termina(nome):
        if olha in renpy.config.periodic_callbacks:
            renpy.config.periodic_callbacks.remove(olha)
        t = [a[0] - amostras[0][0] for a in amostras]
        v = [a[1] for a in amostras]
        sobe = subidas()
        luz = [sum(c * p for c, p in zip(a[2], (.2126, .7152, .0722))) / 255 for a in amostras]
        passo = max(t[i] - t[i - 1] for i in range(1, len(t)))
        d = {"quadros": len(v), "segundos": round(t[-1], 2), "maior_intervalo_ms": round(passo * 1000),
             "vermelho_min": round(min(v), 1), "vermelho_max": round(max(v), 1),
             "maior_variacao_entre_capturas": round(max(abs(v[i] - v[i - 1]) for i in range(1, len(v))), 2),
             "ciclos_s": [round(b - a, 2) for a, b in zip(sobe, sobe[1:])],
             "tela_luz_min_max": (round(min(luz), 4), round(max(luz), 4)),
             "tela_maior_variacao": round(max(abs(luz[i] - luz[i - 1]) for i in range(1, len(luz))), 4)}
        saltos = sorted(range(1, len(v)), key=lambda i: -abs(v[i] - v[i - 1]))[:2]
        print("ALERTA", nome, d, [(round(t[i], 2), [round(x, 1) for x in v[max(0, i - 3):i + 4]], [round(x * 1000) for x in luz[max(0, i - 3):i + 4]]) for i in saltos])
        return d

    def forca(pano):
        """Troca a força do vermelho e do escuro, para comparar versões."""
        for e in store.RW_VIVOS["sala_servidores_alerta"]:
            if e[0] == "alerta":
                e[3]["pano"] = pano
        store.rw_movimento_ativo().modelos = None

    FORCAS = {"contida": (.6, .12), "escolhida": tuple(next(e[3]["pano"] for e in store.RW_VIVOS["sala_servidores_alerta"] if e[0] == "alerta")), "forte": (1.6, .3)}

    def espera_fase(alto):
        """Verdade quando o pulso está no alto ou no baixo."""
        p = .5 - .5 * store.math.cos(2 * store.math.pi * store.rw_movimento_ativo().fase / 2.8)
        return p > .96 if alto == 1 else p < .04 if alto == 0 else .35 < p < .65

testsuite evo_alerta:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 120
            persistent.texto_maior = False
            persistent.vida_movimento = True
            _preferences.transitions = 2
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ store.chosen_job = "corporativo"
        $ store.player_name = "Ravi"
        run Hide("quarto_ambiente")
        $ hud_avisos_limpar()

    after testcase:
        $ persistent.vida_movimento = True
        $ persistent.texto_maior = False
        $ renpy.change_language(None)

    testcase plano_pulsa_devagar:
        parameter versao = ["contida", "escolhida", "forte"]
        run Jump("co_16b_incidente")
        advance until "câmera da sala dos servidores"
        pause 3.0
        assert eval plano_nome() == "sala_servidores_alerta" and not rw_movimento_ativo().falhou
        $ rw_alerta.forca(rw_alerta.FORCAS[versao])
        pause until eval rw_alerta.espera_fase(0)
        screenshot rw_insp.cap("plano_%s_1_baixo" % versao)
        pause until eval rw_alerta.espera_fase(.5)
        screenshot rw_insp.cap("plano_%s_2_meio" % versao)
        pause until eval rw_alerta.espera_fase(1)
        screenshot rw_insp.cap("plano_%s_3_alto" % versao)
        $ rw_alerta.comeca(rw_alerta.PLANO)
        pause until eval rw_alerta.mediu() timeout 45
        $ rw_alerta_d = rw_alerta.termina("plano " + versao)
        # Um ciclo a cada 2 segundos ou mais devagar, sem degrau de uma captura para a outra.
        assert eval len(rw_alerta_d["ciclos_s"]) >= 1 and min(rw_alerta_d["ciclos_s"]) >= 2.0
        assert eval rw_alerta_d["vermelho_max"] - rw_alerta_d["vermelho_min"] > 6
        assert eval rw_alerta_d["maior_variacao_entre_capturas"] < .25 * (rw_alerta_d["vermelho_max"] - rw_alerta_d["vermelho_min"])
        assert eval rw_alerta_d["tela_luz_min_max"][1] - rw_alerta_d["tela_luz_min_max"][0] < .1
        $ rw_alerta.forca(rw_alerta.FORCAS["escolhida"])
        advance
        pause until "Eu tô com o dedo"
        assert eval cg_ativa == "c4" and plano_nome() == "compasso_escritorio_manha" and not renpy.showing("co_camera_sala")

    testcase leds_frios_continuam_piscando:
        run Jump("co_16b_incidente")
        advance until "câmera da sala dos servidores"
        pause 3.5
        $ rw_alerta_f = [rw_alerta.leds((0, 180, 620, 620))]
        pause 0.9
        $ rw_alerta_f.append(rw_alerta.leds((0, 180, 620, 620)))
        pause 0.9
        $ rw_alerta_f.append(rw_alerta.leds((0, 180, 620, 620)))
        $ print("ALERTA leds", rw_alerta_f)
        assert eval all(f > 20 and q > 20 for f, q in rw_alerta_f) and len({f for f, q in rw_alerta_f}) > 1

    testcase sem_movimento_a_luz_fica_acesa:
        parameter maior = [False, True]
        $ persistent.vida_movimento = False
        $ persistent.texto_maior = maior
        run Jump("co_16b_incidente")
        advance until "câmera da sala dos servidores"
        pause 1.0
        screenshot rw_insp.cap("plano_sem_movimento", maior)
        $ rw_alerta_a = rw_vivo_pontos()
        pause 1.3
        assert eval rw_vivo_pontos() == rw_alerta_a
        $ rw_alerta_v = rw_alerta.vermelho(rw_alerta.PLANO)
        $ print("ALERTA parado", rw_alerta_v, rw_alerta.leds((0, 180, 620, 620)))
        assert eval rw_alerta_v > 0 and rw_alerta.leds((0, 180, 620, 620))[1] > 20

    testcase salvar_no_plano_e_voltar:
        run Jump("co_16b_incidente")
        advance until "câmera da sala dos servidores"
        pause 1.0
        run FileSave("rw_alerta", confirm=False)
        pause 0.3
        advance
        pause until "Eu tô com o dedo"
        run Rollback()
        pause until "câmera da sala dos servidores"
        assert eval plano_nome() == "sala_servidores_alerta" and not cg_ativa
        run FileLoad("rw_alerta", confirm=False)
        pause until "câmera da sala dos servidores"
        pause 1.0
        assert eval plano_nome() == "sala_servidores_alerta" and renpy.showing("co_camera_sala")
        $ rw_alerta_a = rw_vivo_pontos()
        pause 1.2
        assert eval rw_vivo_pontos() != rw_alerta_a
        $ renpy.unlink_save("rw_alerta")

    testcase em_ingles:
        $ renpy.change_language("english")
        run Jump("co_16b_incidente")
        advance until "câmera da sala dos servidores"
        pause 1.0
        screenshot rw_insp.cap("plano_ingles")
        assert eval __("Câmera: sala dos servidores") == "Camera: server room"
        run Jump("rw_ta_minijogo")
        advance until screen "co_porta_tela"
        click id "co_porta_comecar"
        pause 1.0
        screenshot rw_insp.cap("quadro_ingles")
        assert eval co_porta_lugar(co_porta, "chave")[3] == "On, alert active"

    testcase quadro_acompanha_o_estado:
        parameter (movimento, maior) = [(True, False), (True, True), (False, False)]
        $ persistent.vida_movimento = movimento
        $ persistent.texto_maior = maior
        $ rw_alerta_n = ("" if movimento else "_sem_movimento")
        run Jump("rw_ta_minijogo")
        advance until screen "co_porta_tela"
        click id "co_porta_comecar"
        pause 1.0
        assert eval co_porta["dentro"] and "em alerta" in co_porta_lugar(co_porta, "chave")[3]
        if eval movimento:
            $ rw_alerta.comeca(rw_alerta.QUADRO)
            pause until eval rw_alerta.mediu() timeout 45
            $ rw_alerta_d = rw_alerta.termina("quadro")
            assert eval min(rw_alerta_d["ciclos_s"]) >= 2.0 and rw_alerta_d["vermelho_max"] - rw_alerta_d["vermelho_min"] > 4
        pause until eval rw_alerta.leds(rw_alerta.QUADRO)[1] > 20
        screenshot rw_insp.cap("quadro_1_dentro" + rw_alerta_n, maior)
        $ rw_alerta_dentro = (rw_alerta.vermelho(rw_alerta.QUADRO), rw_alerta.leds(rw_alerta.QUADRO))
        python:
            co_porta["pos"] = {"jorge": "agenda", "kaua": "senhas"}
            co_porta_mandar()
            renpy.restart_interaction()
        pause 0.6
        assert eval not co_porta["dentro"] and co_porta["luz"] and co_porta_lugar(co_porta, "chave")[3] == "Ligada"
        screenshot rw_insp.cap("quadro_2_porta_fechada" + rw_alerta_n, maior)
        $ rw_alerta_fora = (rw_alerta.vermelho(rw_alerta.QUADRO), rw_alerta.leds(rw_alerta.QUADRO))
        python:
            co_porta["pos"] = {"jorge": "chave"}
            co_porta_mandar()
            renpy.restart_interaction()
        pause 0.6
        assert eval not co_porta["luz"] and co_porta_lugar(co_porta, "chave")[3] == "Desligada"
        screenshot rw_insp.cap("quadro_3_desligado" + rw_alerta_n, maior)
        $ rw_alerta_cinza = rw_alerta.cor(rw_alerta.QUADRO)
        $ print("ALERTA quadro", movimento, maior, rw_alerta_dentro, rw_alerta_fora, rw_alerta_cinza)
        assert eval rw_alerta_dentro[0] > rw_alerta_fora[0] + 4 and rw_alerta_dentro[1][1] > 0 and rw_alerta_fora[1][1] == 0
        assert eval rw_alerta_fora[1][0] > 0 and max(rw_alerta_cinza) - min(rw_alerta_cinza) < 2
        # Voltar a rodada traz o estado e a luz de antes.
        click id "co_porta_desfazer"
        click id "co_porta_desfazer"
        pause until eval rw_alerta.leds(rw_alerta.QUADRO)[1] > 20
        assert eval co_porta["dentro"]
