init python:
    def rw_mapa_sobreposicoes():
        erros = []
        for lugar in MAPA_LUGARES:
            mx, my = _im_pos_voce(lugar)[0]
            for outro, dados in MAPA_LUGARES.items():
                for expandido, linhas in ((False, 1), (True, IM_BALAO_MAX)):
                    pos, anc, _ = _im_pos_balao(_im_caixa(outro), dados["balao"], linhas, expandido, (mx, my), lugar == "galeria")
                    w = IM_BALAO_EXPANDIDO_W if expandido else IM_BALAO_COMPACTO_W
                    h = 24 + 70 * linhas if expandido else 76
                    x, y = pos[0] - w * anc[0], pos[1] - h * anc[1]
                    if x < mx + 36 and x + w > mx - 36 and y < my and y + h > my - 100:
                        erros.append((lugar, outro, expandido))
        return erros

screen rw_mapa_ancora_inspecao(lugar):
    $ est = im_mapa_estado(3)
    $ est["voce"] = lugar
    $ est["focaveis"] = list(est["lugares"].values())
    use im_mapa_camadas(est, lugar, interativo=False)

screen rw_mapa_muitas_pessoas():
    $ est = im_mapa_estado(3)
    $ est["lugares"]["casarao"]["pessoas"] = (est["lugares"]["casarao"]["pessoas"] * 3)[:7]
    use im_mapa_camadas(est, "casarao")

testsuite mapa_ancoras_inspecao:
    enabled False
    before testcase:
        $ renpy._rw_ancoras_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.transitions)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"
        $ im_iniciar(3)
        $ _preferences.transitions = 0
        $ renpy.set_physical_size((1920, 1080))
        run Hide("quarto_ambiente")
        $ cg_retirar(False, False)
    after testcase:
        $ persistent.texto_maior, persistent.vida_movimento, _preferences.transitions = renpy._rw_ancoras_prefs
    testcase estimativa_dos_baloes:
        assert eval len(MAPA_LUGARES) == 19
        assert eval rw_mapa_sobreposicoes() == []
    testcase balao_mais_de_seis_pessoas:
        run Show("rw_mapa_muitas_pessoas")
        pause 0.2
        assert eval any("+1 pessoas" in t for t in rw_ft_textos_tela("rw_mapa_muitas_pessoas"))
        run Hide("rw_mapa_muitas_pessoas")
    testcase subestacao_limite_superior:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ pos, anc = _im_pos_voce("subestacao")
        assert eval pos[1] - 100 >= IM_TOPO
        run Show("rw_mapa_ancora_inspecao", lugar="subestacao")
        pause 0.2
        screenshot rw_insp.cap("subestacao_topo", maior)
        run Hide("rw_mapa_ancora_inspecao")
    testcase lugares:
        parameter lugar = ["republica", "predio_projeto", "praca_campus", "instituto", "bandejao", "casarao", "cafe_esquina", "orla", "aterro", "torre_vertice", "aceleradora", "subestacao", "mercado", "cineclube", "galeria", "academia", "pontes", "casa_joice"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_cx_ancora = _im_caixa(lugar)
        $ rw_pos_ancora, rw_alinhamento = _im_pos_voce(lugar)
        assert eval abs(rw_pos_ancora[0] - rw_cx_ancora["x"]) <= rw_cx_ancora["w"] // 4
        assert eval IM_TOPO <= rw_pos_ancora[1] - 100 and rw_pos_ancora[1] <= IM_RODAPE and rw_alinhamento == (0.5, 1.0)
        run Show("rw_mapa_ancora_inspecao", lugar=lugar)
        pause 0.2
        screenshot rw_insp.cap("ancora_" + lugar, maior)
        run Hide("rw_mapa_ancora_inspecao")

    testcase vizinhos:
        parameter lugar = ["orla", "galeria", "mercado"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Show("rw_mapa_ancora_inspecao", lugar=lugar)
        pause 0.2
        screenshot rw_insp.cap("vizinho_" + lugar, maior)
        run Hide("rw_mapa_ancora_inspecao")

    testcase movimento_reduzido_trajeto_estatico:
        $ _preferences.transitions = 2
        $ persistent.vida_movimento = False
        $ rw_ft_info = im_deslocamento_info({"poi": "bandejao"})
        $ rw_ft_info["duracao"] = 30.0
        $ rw_ft_info["relogio"] = False
        $ rw_ft_cartao = False
        run Jump("rw_fachadas_transicao_direta")
        pause until screen "im_transicao"
        # A conquista do começo da partida precisa sair antes da primeira captura.
        pause 8.0
        assert eval renpy.get_widget("autosave_feedback", "autosave_feedback_caixa") is None
        screenshot rw_insp.cap("trajeto_estatico_1")
        pause 0.5
        screenshot rw_insp.cap("trajeto_estatico_2")
        assert eval rw_ft_arquivos_iguais(rw_insp.cap("trajeto_estatico_1"), rw_insp.cap("trajeto_estatico_2"))
        keysym "K_RETURN"
        pause until "Trajeto encerrado."

    testcase mapa_real:
        parameter caso = [("startup", "favor_galeria_corredor"), ("startup", "favor_orla"), ("startup", "favor_mercado_atelie"), ("corporativo", "favor_galeria_corredor"), ("corporativo", "favor_orla"), ("corporativo", "favor_mercado_atelie")]
        parameter maior = [False, True]
        $ chosen_job = caso[0]
        $ persistent.texto_maior = maior
        $ im_iniciar(3)
        $ im_local = caso[1]
        run Jump("rw_localidades_finais_mapa")
        pause until screen "im_mapa"
        assert eval renpy.get_screen("im_mapa").scope["est"]["voce"] == im_lugar_do_poi(caso[1])
        screenshot rw_insp.cap("mapa_real_" + caso[0] + "_" + caso[1], maior)

    testcase mercado_real:
        parameter caso = [("startup", "favor_mercado_atelie", "mercado"), ("startup", "bandejao", "bandejao"), ("saude", "ambulatorio", "instituto"), ("startup", "mesa", "casarao")]
        parameter maior = [False, True]
        $ chosen_job = caso[0]
        $ persistent.texto_maior = maior
        $ im_iniciar(3)
        $ im_local = caso[1]
        run Jump("rw_localidades_finais_mapa")
        pause until screen "im_mapa"
        assert eval renpy.get_screen("im_mapa").scope["est"]["voce"] == caso[2]
        screenshot rw_insp.cap("rotulo_" + caso[2], maior)

    testcase balao_expandido:
        parameter caso = [("favor_galeria_corredor", "casarao"), ("favor_orla", "cafe_esquina"), ("favor_mercado_atelie", "casarao")]
        parameter maior = [False, True]
        $ chosen_job = "startup"
        $ persistent.texto_maior = maior
        $ im_iniciar(3)
        $ im_local = caso[0]
        run Jump("rw_localidades_finais_mapa")
        pause until screen "im_mapa"
        assert eval renpy.get_screen("im_mapa").scope["est"]["lugares"][caso[1]]["pessoas"]
        run Function(renpy.set_screen_variable, "foco", caso[1], screen="im_mapa")
        pause 0.2
        screenshot rw_insp.cap("expandido_" + caso[0] + "_" + caso[1], maior)
