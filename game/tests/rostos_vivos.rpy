# Rostos vivos (ui/styles/rostos_vivos.rpy) e primeiro plano (cenario_frente.rpy).
label rw_rostos_cena:
    $ quick_menu = False
    $ renpy.scene()
    show bg startup_coworking_chegada
    show developer_requirements neutral at left_zoom
    show developer_ai enthusiastic at right_zoom
    "Ninguém fala."
    developer_requirements "Emily fala uma frase de tamanho médio para a boca mexer."
    developer_ai "Lucas responde."
    $ cg_mostrar("s1")
    "Com CG."
    $ cg_retirar()
    "Sem CG."
    show expression "images/artifacts/co_sgc_legado.png" as tela_prova at artefato_tela
    "Com artefato."
    hide tela_prova
    $ cam25_foco(0.2)
    "Com câmera."
    $ cam25_sai()
    "Câmera voltou."
    scene bg sala_servidores
    "Outro cenário."
    return

init python:
    def rw_rosto(nome):
        return renpy.get_registered_image(nome)

    def rw_rosto_pecas(nome):
        """Peças que apareceriam em algum momento da fala atual."""
        inicio, duracao = RostoVivo.fala
        instantes = [inicio + duracao * i / 200.0 for i in range(200)]
        return {p for t in instantes for p in rw_rosto(nome).trocas(t)[0]}

    def rw_frente():
        return " ".join(renpy.get_attributes("frente", layer="frente") or ()) or None

    def rw_frente_camera():
        t = renpy.game.context().scene_lists.camera_transform.get("frente")
        return None if t is None else (round(t.state.zoom, 3), round(t.state.xoffset), t.state.blur or 0)

testsuite rostos_vivos:
    before testcase:
        python hide:
            # Conferir o registro inteiro abre centenas de imagens.
            import renpy.test.testsettings as ts
            ts._test.timeout = 90
            renpy._rw_rostos_prefs = (persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
            persistent.vida_movimento = True
            _preferences.text_cps = 0
            _preferences.transitions = 2
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._rw_rostos_prefs

    testcase registro_completo:
        python:
            for arquivo, pecas in ROSTOS.items():
                assert renpy.loadable(arquivo), arquivo
                largura, altura = renpy.image_size(arquivo)
                # Olhos fechados no desenho: só a boca mexe. Paulo não tem falas: só pisca.
                # Uma forma de boca a mais, e só uma, em quem só mostrava os dentes cerrados.
                extras = set(pecas) & {"boca_aberta", "boca_dentes"}
                assert len(extras) <= 1, arquivo
                assert set(pecas) - extras in ({"olhos", "boca"}, {"boca"}) or arquivo.endswith("/paulo.png"), arquivo
                for p in pecas.values():
                    assert renpy.loadable(p["arquivo"]), p["arquivo"]
                    l, a = renpy.image_size(p["arquivo"])
                    x, y = p["pos"]
                    # O recorte cabe no terço de cima do sprite: é um rosto. Vale mais em quem está
                    # sentado ou de perto (até a metade) e nas poses do balcão, que são quadros da tela inteira.
                    limite = altura * 0.75 if arquivo.endswith("portrait.png") else altura * 0.55 if "/figurantes_corp/" in arquivo else altura / 2 if arquivo.rsplit("/", 1)[1].startswith(("mesa_", "mesa.", "ilha_", "folhas_", "sofa_", "tapete_", "desenha_", "selfie_", "campo")) or "_sentado" in arquivo else altura * 0.54 if "/entrevista_" in arquivo else altura * 0.4 if largura > altura else altura / 3
                    # Agachados para jogar, com o mesmo alinhamento dos pés das poses em pé.
                    if arquivo in ("images/characters/yasmin/giz.png", "images/characters/samuel/tampinha.png"):
                        assert y >= altura / 2, p["arquivo"]
                        limite = altura * 0.71
                    assert 0 <= x and x + l <= largura and 0 <= y and y + a <= limite, p["arquivo"]
            # Toda imagem declarada que usa um sprite registrado ficou viva.
            for nome in renpy.list_images():
                imagem = renpy.get_registered_image(nome)
                assert getattr(imagem, "filename", None) not in ROSTOS or isinstance(imagem, RostoVivo), nome
        # Apelidos de pose e retratos do telefone também ganham vida.
        assert eval isinstance(rw_rosto("developer_requirements neutral"), RostoVivo)
        assert eval isinstance(rw_rosto("developer_ai enthusiastic"), RostoVivo)
        assert eval isinstance(rw_rosto("developer_ai portrait"), RostoVivo)

    testcase piscar_sorteado:
        python:
            agendas = [rw_rosto(n).agenda for n in ("developer_requirements neutral", "developer_ai positive")]
            assert agendas[0] != agendas[1]
            # Trocar de pose não recomeça o piscar.
            assert agendas[0] == rw_rosto("developer_requirements serious").agenda
            for agenda in agendas:
                fechados = [b - a for a, b in zip(agenda[::2], agenda[1::2])]
                abertos = [b - a for a, b in zip(agenda[1::2], agenda[2::2])]
                assert all(abs(f - 0.13) < 0.001 for f in fechados)
                assert 12 < len(fechados) < 40 and len({round(x, 2) for x in abertos}) > 8

    testcase boca_de_quem_divide_o_tag:
        python:
            # Os colegas dos favores usam o mesmo tag em cena.
            r = RostoVivo("images/characters/helena/neutral.png", {}, "favor_pessoa", "favor_helena")
            RostoVivo.falante = "favor_helena"
            assert r.fala_dela()
            RostoVivo.falante = "favor_sergio"
            assert not r.fala_dela()

    testcase dentes_cerrados_so_de_passagem:
        python:
            RostoVivo.falante = "st_mentora"
            for extra, dentes in (("boca_aberta", None), ("boca_dentes", "boca_dentes")):
                peca = {"arquivo": "images/characters/helena/neutral.png", "pos": [0, 0]}
                r = RostoVivo("images/characters/helena/neutral.png", {"boca": peca, extra: peca}, "x", "st_mentora")
                RostoVivo.fala = (0.0, 8.0)
                visto = [(r.trocas(i * 0.01)[0] or [None])[0] for i in range(800)]
                assert {v for v in visto} == set(r.formas.values()), extra
                assert visto.count(dentes) < 0.2 * len(visto), extra
                # Nem a boca aberta nem a fechada domina.
                assert all([visto.count(f) > 0.3 * len(visto) for f in r.formas.values() if f != dentes]), extra
                assert r.trocas(8.01)[0] == [], extra
            RostoVivo.fala = (0.0, 0.0)

    testcase save_antigo_recebe_as_pecas_de_hoje:
        python:
            # Um save de antes das bocas novas: sem `formas` e com um recorte que foi apagado.
            for arquivo in ("images/characters/st_mobile/thinking.png", "images/characters/helena/neutral.png"):
                estado = dict(vars(rosto_vivo(arquivo, "x")) if arquivo in ROSTOS else vars(RostoVivo(arquivo, {}, "x")))
                estado.pop("formas")
                estado["pecas"] = {"boca": (Image("images/rostos/apagado.webp"), (0, 0))}
                r = RostoVivo.__new__(RostoVivo)
                r.__setstate__(estado)
                assert set(r.pecas) == set(ROSTOS.get(arquivo) or {}), arquivo
                assert all([renpy.loadable(peca.filename) for peca, _pos in r.pecas.values()]), arquivo
                r.trocas(1.0)

    testcase boca_so_de_quem_fala_e_frente_por_cenario:
        run Jump("rw_rostos_cena")
        pause until "Ninguém fala."
        assert eval "boca" not in rw_rosto_pecas("developer_requirements neutral")
        assert eval rw_frente() == "startup_coworking_chegada"
        advance until "Emily fala"
        assert eval "boca" in rw_rosto_pecas("developer_requirements neutral")
        assert eval "boca" not in rw_rosto_pecas("developer_ai positive")
        # Terminada a fala, a boca volta ao desenho original.
        assert eval "boca" not in rw_rosto("developer_requirements neutral").trocas(sum(RostoVivo.fala) + 0.01)[0]
        $ persistent.vida_movimento = False
        assert eval rw_rosto("developer_requirements neutral").trocas(RostoVivo.fala[0] + 0.1) == ([], None)
        $ persistent.vida_movimento = True
        advance until "Lucas responde."
        assert eval "boca" in rw_rosto_pecas("developer_ai positive")
        assert eval "boca" not in rw_rosto_pecas("developer_requirements neutral")
        advance until "Com CG."
        assert eval rw_frente() is None
        advance until "Sem CG."
        assert eval rw_frente() == "startup_coworking_chegada"
        advance until "Com artefato."
        assert eval rw_frente() is None
        advance until "Com câmera."
        pause 1.6
        # Mais perto que os personagens (que ampliam 1,10) e com desfoque.
        assert eval rw_frente_camera()[0] > 1.1 and rw_frente_camera()[1] > 100 and rw_frente_camera()[2] == 2.0
        advance until "Câmera voltou."
        pause 1.3
        assert eval rw_frente_camera() == (1.0, 0, 0)
        advance until "Outro cenário."
        assert eval rw_frente() is None
