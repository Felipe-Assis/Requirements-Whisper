# Tudo o que o sorteio da viagem pode trazer precisa se mexer na tela da viagem, além da câmera.
# Arte nova no sorteio: dê vida a ela em data/vida_viagens.rpy e acrescente aqui, com uma hora em que ela aparece.
init python:
    RW_VIAGEM_QUADROS = [
        ("images/bg/transicao_calcada.png", 9),
        ("images/bg/transicao_calcada_noite.png", 20),
        ("images/bg/transicao_campus.png", 9),
        ("images/bg/transicao_campus_noite.png", 20),
        ("images/bg/transicao_campus_poente.webp", 18),
        ("images/bg/transicao_elevador.png", 9),
        ("images/bg/transicao_elevador_noite.png", 20),
        ("images/bg/transicao_elevador_poente.webp", 18),
        ("images/bg/transicao_escada.png", 18),
        ("images/bg/transicao_escada_dia.png", 9),
        ("images/bg/transicao_escada_noite.png", 20),
        ("images/bg/transicao_metro.png", 9),
        ("images/bg/transicao_onibus.png", 18),
        ("images/bg/transicao_onibus_dia.png", 9),
        ("images/bg/transicao_onibus_noite.png", 20),
        ("images/cidade/calcada_centro_tarde.webp", 15),
        ("images/cidade/calcada_chuva.webp", 9),
        ("images/cidade/calcada_manha.webp", 9),
        ("images/cidade/calcada_noite.webp", 20),
        ("images/cidade/campus_chuva.webp", 9),
        ("images/cidade/campus_manha.webp", 9),
        ("images/cidade/campus_manha_poente.webp", 18),
        ("images/cidade/campus_noite.webp", 20),
        ("images/cidade/casarao_escada_gente.webp", 9),
        ("images/cidade/metro_entrada_chuva.webp", 9),
        ("images/cidade/metro_entrada_manha.webp", 9),
        ("images/cidade/metro_plataforma_cheia.webp", 9),
        ("images/cidade/metro_vagao_cheio.webp", 9),
        ("images/cidade/metro_vagao_noite.webp", 20),
        ("images/cidade/onibus_em_pe_manha.webp", 9),
        ("images/cidade/onibus_janela_chuva.webp", 20),
        ("images/cidade/onibus_janela_tarde.webp", 15),
        ("images/cidade/onibus_ponto_chuva.webp", 9),
        ("images/cidade/onibus_ponto_manha.webp", 9),
        ("images/cidade/onibus_ponto_noite.webp", 20),
        ("images/cidade/torre_elevador.webp", 9),
        ("images/cidade/torre_elevador_poente.webp", 18),
        ("images/cidade/transito_ponte_manha.webp", 9),
        ("images/cidade/transito_ponte_noite.webp", 20),
        ("images/evolucao/jogabilidade/transicoes/metro_dia_plataforma.png", 9),
        ("images/evolucao/jogabilidade/transicoes/metro_noite_vagao.png", 20),
        ("images/evolucao/jogabilidade/transicoes/onibus_dia_azul.png", 9),
        ("images/evolucao/jogabilidade/transicoes/onibus_noite_vermelho.png", 20)]

    def rw_viagens_sorteio():
        """{arte: horas}. Quem diz o que pode sair é o próprio im_preparar_variante."""
        artes, chove, vistos = {}, store.cidade_chove_no_mapa, (store.im_ultima_variante, store.cidade_vistos)
        try:
            # Com origem igual ao destino, o trajeto é dentro do prédio; do térreo, a arte não recebe o lugar.
            for de, para, andar in [(de, para, False) for de in MAPA_LUGARES for para in MAPA_LUGARES] + [(l, l, True) for l in MAPA_LUGARES]:
                meio = MAPA_LUGARES[para].get("interno") if de == para else im_trajeto_lugares(de, para)[1]
                for hora in (9, 15, 18, 20):
                    for agua in (False, True):
                        store.cidade_chove_no_mapa = lambda desl: agua
                        desl = {"meio": meio, "de": de, "para": para, "hora_fim": hora * 60,
                                "imagem": meio and cenario_transicao(meio, hora * 60, hora * 60, *(() if andar else (de, para)))}
                        def olha(arte):
                            if renpy.loadable(arte):
                                artes.setdefault(arte, set()).add(hora)
                                return True
                        im_preparar_variante(desl, olha)
        finally:
            store.cidade_chove_no_mapa = chove
            store.im_ultima_variante, store.cidade_vistos = vistos
        return artes

    def rw_viagem_desl(arte, hora):
        """Uma viagem com a arte já escolhida. A duração longa segura a câmera: o que mudar é da paisagem."""
        desl = _im_desl_info({"minutos": 10, "meio": "onibus", "de": "casarao", "para": "republica"}, "Casarão", "República", None, True)
        return dict(desl, imagem=arte, _variante_aplicada=True, marcador=False, duracao=100000.0, som=None, hora_fim=hora * 60)

    def rw_viagem_pontos():
        """Cor de uma grade fina acima da faixa de texto, em medidas de 1600x900."""
        tela = renpy.display.draw.screenshot(renpy.display.interface.surftree)
        w, h = tela.get_size()
        return [tela.get_at((w * x // 1600, h * y // 900))[:3] for x in range(4, 1600, 8) for y in range(4, 760, 8)]

    def rw_viagem_mudou(antes, depois, quanto=6):
        return sum(max(abs(a - b) for a, b in zip(p, q)) > quanto for p, q in zip(antes, depois))

label rw_viagem:
    call im_trajeto_telas(rw_viagem_info) from _rw_viagem_tela
    "Fim da viagem."
    return

# Sem a câmera de RwRua e sem quem cruza, o que muda é do lugar.
label rw_viagem_fachada:
    scene
    $ renpy.show("bg cidade_" + rw_viagem_pid, what=renpy.get_registered_image("bg cidade_" + rw_viagem_pid).parado)
    "Fachada na tela."
    return

init python:
    def rw_viagem_sem(imagem):
        """O quadro da viagem quando o arquivo falta, e o mapa que deve aparecer no lugar."""
        existe = renpy.loadable
        renpy.loadable = lambda nome, *a, **k: nome != imagem and existe(nome, *a, **k)
        try:
            return im_transicao_viva({"imagem": imagem}), im_transicao_fundo({"imagem": None})
        finally:
            renpy.loadable = existe

testsuite viagens:
    setup:
        $ _test.timeout = 30
    before testcase:
        $ renpy._rw_viagem_antes = (_preferences.text_cps, _preferences.transitions, persistent.vida_movimento, MAPA_TEMPO_CARTAO)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ hud_avisos_limpar()
        $ _preferences.text_cps = 0
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2

    after testcase:
        $ _preferences.text_cps, _preferences.transitions, persistent.vida_movimento, MAPA_TEMPO_CARTAO = renpy._rw_viagem_antes

    testcase lista_e_a_do_sorteio:
        assert eval len(RW_VIAGEM_QUADROS) == 43
        # Os dois lados: quadro novo sem prova de vida, e prova de quadro que não sai mais.
        assert eval sorted(rw_viagens_sorteio()) == sorted(arte for arte, hora in RW_VIAGEM_QUADROS)
        assert eval all(hora in rw_viagens_sorteio()[arte] for arte, hora in RW_VIAGEM_QUADROS)
        # O que tem vida de viagem e não é sorteado só pode ser fachada com gente, que a história mostra.
        assert eval all(CIDADE_PLANOS[c[len("viagem/cidade/"):].split(".")[0].replace("_poente", "")]["tipo"] == "fachada" for c in RW_VIVOS
            if c.startswith("viagem/") and "images/" + c[len("viagem/"):] not in [arte for arte, hora in RW_VIAGEM_QUADROS])
        assert eval all(renpy.loadable(f) for c in RW_VIVOS if c.startswith("viagem/") for e in RW_VIVOS[c] for f in e[2])

    testcase fim_de_tarde_sem_sol_alto:
        # Chegada entre 17h30 e 19h: só a arte de sol baixo, a que já era dourada, a de chuva e a de túnel.
        python:
            rw_viagem_erros = []
            for arte, horas in rw_viagens_sorteio().items():
                if 18 in horas and (arte in IM_VIAGEM_SOL_ALTO or not arte.endswith("_poente.webp") and renpy.loadable(im_arte_dourada(arte))):
                    rw_viagem_erros.append(arte)
                if arte.endswith("_poente.webp") and horas != {18}:
                    rw_viagem_erros.append(arte)
        assert eval not rw_viagem_erros

    testcase fachada_com_gente_se_mexe:
        parameter pid = ["predio_tarde_gente", "republica_tarde_gente", "aceleradora_gente", "bandejao_gente"]
        parameter hora = [15, 18]
        $ set_time(hora, 0)
        $ rw_viagem_pid = pid
        run Jump("rw_viagem_fachada")
        pause until "Fachada na tela."
        pause 0.3
        $ rw_viagem_a = rw_viagem_pontos()
        pause 0.6
        # Mais que o corte, a tela inteira estaria andando: não seria folha nem nuvem.
        assert eval 300 < rw_viagem_mudou(rw_viagem_a, rw_viagem_pontos()) < 9000

    testcase quadro_se_mexe:
        parameter numero = list(range(43))
        $ quadro = RW_VIAGEM_QUADROS[numero]
        $ set_time(quadro[1], 0)
        $ rw_viagem_info = rw_viagem_desl(*quadro)
        run Call("rw_viagem")
        pause until screen "im_transicao"
        # A viagem dura 2,5 segundos: o movimento precisa aparecer bem antes disso.
        # Intervalos desiguais: a rua que corre se repete, e fotos no mesmo ponto do ciclo sairiam iguais.
        pause 0.25
        $ rw_viagem_fotos = [rw_viagem_pontos()]
        pause 0.3
        $ rw_viagem_fotos.append(rw_viagem_pontos())
        pause 0.4
        $ rw_viagem_fotos.append(rw_viagem_pontos())
        pause 0.5
        $ rw_viagem_fotos.append(rw_viagem_pontos())
        assert eval max(rw_viagem_mudou(a, b) for a in rw_viagem_fotos for b in rw_viagem_fotos) > 300
        keysym "K_RETURN"
        pause until "Fim da viagem."

    testcase sem_arquivo_fica_o_mapa:
        # A imagem que falta não pode voltar pela arte da cidade nem pelas texturas do movimento.
        parameter imagem = ["images/cidade/campus_manha.webp", "images/bg/transicao_campus.png"]
        $ rw_vi_falta, rw_vi_mapa = rw_viagem_sem(imagem)
        assert eval type(rw_vi_falta) is type(rw_vi_mapa)
        assert eval rw_vi_falta.child == rw_vi_mapa.child

    testcase sem_movimento_fica_a_mesma_imagem:
        parameter modo = [(2, False), (0, True)]
        parameter numero = [0, 4, 13, 18, 20, 29, 42]
        $ quadro = RW_VIAGEM_QUADROS[numero]
        $ _preferences.transitions, persistent.vida_movimento = modo
        $ set_time(quadro[1], 0)
        $ rw_viagem_info = rw_viagem_desl(*quadro)
        # O cartão se fecha em um segundo, e a máquina ocupada perdia a segunda foto.
        $ MAPA_TEMPO_CARTAO = 30.0
        run Call("rw_viagem")
        pause until screen "im_transicao"
        assert eval renpy.get_screen("im_transicao").scope["cartao"] == (modo[0] == 0)
        assert eval not isinstance(renpy.get_displayable("im_transicao", "im_transicao_ilustracao"), RwVivo)
        pause 0.2
        $ rw_viagem_a = rw_viagem_pontos()
        pause 0.5
        assert eval rw_viagem_mudou(rw_viagem_a, rw_viagem_pontos(), 0) == 0
        keysym "K_RETURN"
        pause until "Fim da viagem."
