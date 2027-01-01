# Todo lugar que o mapa deixa visitar, em cada luz: se o fundo se mexe na história, também se mexe para quem
# chega pelo mapa e no painel do lugar.
init python:
    import os

    def mapa_horas():
        parte, de = map(int, os.environ.get("RW_PARTE", "1/1").split("/"))
        return [(9, 0), (14, 0), (17, 45), (20, 0)][parte - 1::de]

    def mapa_lugares(hora):
        """(rota, semana, lugar, fundo) de cada fundo diferente a esta hora, nas três rotas e nas oito semanas."""
        set_time(*hora)
        achados, vistos = [], set()
        for rota in ("saude", "startup", "corporativo"):
            store.chosen_job = rota
            for semana in range(1, 9):
                store.im_semana_atual = semana
                for p in im_pois(semana, rota):
                    bg = im_poi_bg(p["id"], semana, rota) if p["estado"] == "aberto" else None
                    if bg and bg not in vistos:
                        vistos.add(bg)
                        achados.append((rota, semana, p["id"], bg))
        return achados

    def mapa_historia(bg, lugar):
        """Como a história e a chegada mostram este lugar, quando não usam a imagem registrada."""
        if bg.startswith("favor_ladeira_largo"):
            return ladeira_fundo("favor_ladeira_largo", bg[len("favor_ladeira_largo"):])
        if bg.startswith("praia_areia_"):
            return mar_vivo(cenario_luz_externa())
        nome = bg.replace("favor_pontes_entrada", "pontes_exterior").replace("favor_", "")
        fachada = cenario_fachada(lugar) or "images/favores/bg/%s.png" % nome
        if fachada in RW_AMBIENTES_ARTE and fachada.rsplit(".", 1)[0].endswith("/" + nome):
            return rw_ambiente(fachada)

    def mapa_mexe():
        """Quantos pontos da tela mudam. A luz pode estar no ponto de virada: espera mais antes de dizer que parou.
        O painel é modal, e sem modal=False a pausa não terminaria."""
        renpy.pause(0.25, modal=False)
        rw_chegada_pular()
        renpy.pause(0.1, modal=False)
        antes = rw_vivo_pontos()
        for n in range(4):
            renpy.pause(0.6, modal=False)
            depois = rw_vivo_pontos()
            mudou = sum(max(abs(a - b) for a, b in zip(cor, depois[p])) >= 2 for p, cor in antes.items())
            if mudou >= 10:
                break
        return mudou

label mapa_vivo_mede(hora):
    window hide
    python:
        mapa_vivo_lista = mapa_lugares(hora)
        mapa_vivo_medidas = []
    while mapa_vivo_lista:
        python:
            chosen_job, im_semana_atual, im_local, mapa_vivo_bg = mapa_vivo_lista.pop(0)
            im_iniciar(im_semana_atual)
            set_time(*hora)
            renpy.scene()
            renpy.show("bg " + mapa_vivo_bg, what=mapa_historia(mapa_vivo_bg, im_lugar_do_poi(im_local)))
            mapa_vivo_conta = [mapa_mexe()]
            im_mostrar_local({"poi": im_local})
            mapa_vivo_conta.append(mapa_mexe())
            renpy.show_screen("im_interior", semana=im_semana_atual)
            mapa_vivo_conta.append(mapa_mexe())
            renpy.hide_screen("im_interior")
            mapa_vivo_medidas.append((mapa_vivo_bg, mapa_vivo_conta))
            print("MAPA", chosen_job, im_semana_atual, im_local, mapa_vivo_bg, mapa_vivo_bg in VIDA_LUGARES, *mapa_vivo_conta)
    "Mapa medido."
    return

# O mesmo caminho de intermissao_fluxo.rpy: a luz passa com a dissolvência, e é ela que redesenha a tela.
label mapa_vivo_troca_luz(poi, antes, depois, bg):
    window hide
    python:
        im_semana_atual = 3
        set_time(*antes)
        im_mostrar_local({"poi": poi})
        renpy.pause(0.3)
        mapa_vivo_antes = im_luz_do_local({"poi": poi})
        set_time(*depois)
        mapa_vivo_trocou = im_luz_do_local({"poi": poi})
    with dissolve
    $ mapa_vivo_troca = (mapa_vivo_antes, mapa_vivo_trocou and renpy.showing("bg " + bg), mapa_mexe())
    "Luz trocada."
    return

testsuite mapa_vivo:
    setup:
        $ _test.timeout = 900
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ hud_avisos_limpar()
    before testcase:
        $ _preferences.text_cps = 0
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
    teardown:
        $ _test.timeout = 45

    testcase lugares:
        parameter hora = [(9, 0), (14, 0), (17, 45), (20, 0)]
        # RW_PARTE="2/4" mede só a segunda das quatro horas. Na linha do parâmetro ela ficaria gravada no .rpyc.
        $ mapa_vivo_medidas = []
        if eval hora in mapa_horas():
            run Call("mapa_vivo_mede", hora)
            pause until "Mapa medido." timeout 900
            assert eval len(mapa_vivo_medidas) >= 20
        # O painel cobre boa parte do fundo: ali basta um ponto.
        $ mapa_vivo_parados = [m for m in mapa_vivo_medidas if (m[1][1] < 10 or not m[1][2]) and (m[1][0] >= 10 or m[0] in VIDA_LUGARES)]
        $ print("PARADOS", mapa_vivo_parados)
        assert eval not mapa_vivo_parados

    # A hora passa com a pessoa no lugar. A praça do prédio existe só na Saúde.
    testcase troca_de_luz:
        parameter troca = [("favor_ladeira_largo", (17, 20), (17, 40), "favor_ladeira_largo_dourada"), ("favor_ladeira_largo", (18, 50), (19, 10), "favor_ladeira_largo_noite"), ("praia_areia", (11, 50), (12, 10), "praia_areia_tarde"),
            ("praca", (17, 29), (17, 30), "empresa_exterior_poente"), ("praca", (18, 59), (19, 0), "empresa_exterior_noite"),
            ("cidade_instituto", (17, 29), (17, 30), "fachada_instituto_poente"), ("favor_orla", (17, 29), (17, 30), "favor_orla_poente"),
            ("copa_mesa", (17, 29), (17, 30), "copa_aterro_poente"),
            ("praia_areia", (17, 29), (17, 30), "praia_areia_poente")]
        $ chosen_job = "saude"
        $ mapa_vivo_troca = None
        run Call("mapa_vivo_troca_luz", *troca)
        pause until "Luz trocada." timeout 60
        $ print("TROCA", troca[3], mapa_vivo_troca)
        assert eval mapa_vivo_troca[:2] == (False, True) and mapa_vivo_troca[2] >= 10
