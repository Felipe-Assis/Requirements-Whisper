label rw_fachada_natural:
    call cenario_chegada(rw_cn_lugar)
    "Entrada do endereço."
    return

label rw_fachada_repetida:
    call cenario_chegada(rw_cn_lugar)
    "Chegada já conhecida."
    return

label rw_fachada_casa:
    call im_ir_para_casa
    "Retorno à casa concluído."
    return

# A arte de outra hora entra em todo registro que cita a arte de onde ela saiu.
define RW_ARTES_DE_OUTRA_HORA = [
    ("startup_terraco_dia", "startup_terraco_poente"), ("onibus_tarde", "onibus_dia"),
    ("images/evolucao/interiores/startup_terraco_dia.png", "images/evolucao/interiores/startup_terraco_poente.webp"),
    ("images/bg/republica_exterior_manha.png", "images/bg/republica_exterior_tarde.png"),
    ("images/bg/escritorio_interior_tarde_ocupado.png", "images/bg/escritorio_interior_poente_ocupado.webp"),
    ("images/bg/compasso_escritorio_tarde.png", "images/bg/compasso_escritorio_poente.webp"),
    ("images/bg/compasso_escritorio_tarde_ocupado.png", "images/bg/compasso_escritorio_poente_ocupado.webp"),
    ("images/evolucao/interiores/farol_central_dia_ocupado.png", "images/evolucao/interiores/farol_central_poente_ocupado.webp"),
    ("images/cidade/casarao_tarde_gente.webp", "images/cidade/casarao_tarde_gente_dia.webp"),
    ("images/cidade/torre_tarde_gente.webp", "images/cidade/torre_tarde_gente_dia.webp"),
    ("images/cidade/campus_manha.webp", "images/cidade/campus_manha_poente.webp"),
    ("images/cidade/torre_elevador.webp", "images/cidade/torre_elevador_poente.webp"),
    ("images/cidade/predio_tarde_gente.webp", "images/cidade/predio_tarde_gente_poente.webp"),
    ("images/cidade/republica_tarde_gente.webp", "images/cidade/republica_tarde_gente_poente.webp"),
    ("images/cidade/aceleradora_gente.webp", "images/cidade/aceleradora_gente_poente.webp"),
    ("images/cidade/bandejao_gente.webp", "images/cidade/bandejao_gente_poente.webp"),
    ("images/bg/transicao_campus.png", "images/bg/transicao_campus_poente.webp"),
]

init python:
    def rw_artes_sem_registro():
        import builtins
        tabelas = [(nome, d) for nome, d in vars(store).items() if isinstance(d, builtins.dict) and not nome.startswith("rw_teste")]
        faltas = [(nome, nova) for nome, d in tabelas for velha, nova in RW_ARTES_DE_OUTRA_HORA if velha in d and nova not in d]
        for velha, nova in RW_ARTES_DE_OUTRA_HORA[:2]:
            if rw_audio_resolve("bg " + velha, "startup", "") != rw_audio_resolve("bg " + nova, "startup", ""):
                faltas.append(("som", nova))
            if mapa_lugar_do_cenario(velha) != mapa_lugar_do_cenario(nova):
                faltas.append(("mapa", nova))
        # As telas acesas guardam o nome da arte, e não o do fundo.
        for arte in [a for a in RW_TELAS["artes"] if "_poente" in a]:
            outra = RW_TELAS["artes"][arte.replace("_poente", "_dia" if arte.startswith("farol_") else "_tarde")]
            if any(RW_TELAS["artes"][arte][k] != outra[k] for k in ("cena", "tamanho", "recorte", "telas")):
                faltas.append(("telas", arte))
        for arte in RW_TELAS["artes"]:
            tela = RwTelas(arte, Null())
            faltas.extend(("mapa de luz", mapa) for mapa in [tela.mapa("k")] + tela.mapas() if not renpy.loadable(mapa))
        return faltas

testsuite fachadas_progresso:
    enabled False
    before testcase:
        $ renpy._rw_fachada_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ _preferences.text_cps = 0
        $ cenarios_fachadas_vistas = []

    after testcase:
        $ persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_fachada_prefs

    testcase chegada_e_repeticao_sem_custo:
        parameter lugar = ["republica", "aceleradora", "bandejao", "cafe_esquina", "mercado", "cineclube", "galeria", "academia"]
        parameter hora = [9, 15, 19]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_cn_lugar, rw_cn_hora = lugar, hora
        $ set_time(hora, 0)
        $ rw_fachada_antes = (game_hour, game_minute, energia_diaria)
        run Jump("rw_fachada_natural")
        pause until screen "cenario_endereco"
        assert eval renpy.loadable(cenario_fachada(lugar))
        assert eval ("noite" in cenario_fachada(lugar)) == (hora == 19)
        run Function(rw_audio_tick)
        assert eval rw_audio_background() == "bg " + cenario_fachada(lugar).rsplit("/", 1)[-1].rsplit(".", 1)[0]
        assert eval rw_audio_resolve(rw_audio_background(), current_route(), "im_intermissao") is not None
        screenshot rw_insp.cap("fachada_" + lugar + "_h" + str(hora), maior)
        keysym "K_RETURN"
        advance until "Entrada do endereço."
        assert eval rw_fachada_antes == (game_hour, game_minute, energia_diaria)
        assert eval (lugar, time_period()) in cenarios_fachadas_vistas
        run Jump("rw_fachada_repetida")
        advance until "Chegada já conhecida."
        assert not screen "cenario_endereco"
        assert eval rw_fachada_antes == (game_hour, game_minute, energia_diaria)

    testcase toda_fachada_tem_arte_e_som:
        parameter lugar = ["republica", "aceleradora", "bandejao", "cafe_esquina", "mercado", "cineclube", "galeria", "academia", "predio_projeto", "instituto", "torre_vertice", "casarao"]
        parameter hora = [9, 15, 18, 19]
        $ set_time(hora, 0)
        assert eval renpy.loadable(cenario_fachada(lugar))
        assert eval rw_audio_resolve("bg " + cenario_fachada(lugar).rsplit("/", 1)[-1].rsplit(".", 1)[0], "startup", "im_intermissao") is not None

    testcase arte_de_outra_hora_tem_os_mesmos_registros:
        $ chosen_job = "startup"
        $ rw_faltas = rw_artes_sem_registro()
        $ print("FALTAS", rw_faltas)
        assert eval not rw_faltas

    testcase sol_baixo_so_no_fim_da_tarde:
        assert eval all(renpy.loadable(cidade_arquivo(i + "_dia")) for i, p in CIDADE_PLANOS.items() if p.get("poente"))
        assert eval all(renpy.loadable(cidade_arquivo(i + "_poente")) for i, p in CIDADE_PLANOS.items() if p.get("dourada"))
        $ set_time(14, 0)
        assert eval cenario_fachada("casarao").endswith("casarao_exterior_manha.png") and cenario_cafe_luz("startup_terraco_dia") == "startup_terraco_dia"
        $ set_time(18, 20)
        assert eval cenario_fachada("casarao").endswith("casarao_exterior_tarde.png") and cenario_cafe_luz("startup_terraco_dia") == "startup_terraco_poente"
        assert eval rw_audio_resolve("bg startup_terraco_poente", "startup", "im_intermissao") is not None

    testcase casa_no_fim_da_tarde:
        $ set_time(18, 40)
        assert eval cenario_fachada("republica").endswith("republica_exterior_tarde.png")
        assert eval all(renpy.loadable(i.filename) for i in rw_ambiente(cenario_fachada("republica")).camadas())
        $ set_time(17, 0)
        assert eval cenario_fachada("republica").endswith("republica_exterior_manha.png")

    testcase consulta_explicitamente_forcada:
        parameter lugar = ["bandejao", "cafe_esquina", "mercado", "cineclube", "galeria", "academia"]
        $ rw_cn_lugar, rw_cn_hora = lugar, 19
        $ set_time(19, 0)
        $ cenarios_fachadas_vistas = [(lugar, "noite")]
        run Jump("rw_cenarios_fachada")
        pause until screen "cenario_endereco"
        keysym "K_RETURN"
        advance until "Entrada do endereço."
        assert eval cenarios_fachadas_vistas == [(lugar, "noite")]

    testcase retorno_para_casa_sem_custo_extra:
        $ chosen_job = "saude"
        $ im_semana_atual = 4
        $ im_bloco_atual = "principal"
        $ im_local = "campus_sala"
        $ set_time(19, 0)
        $ _preferences.transitions = 0
        $ rw_fachada_antes = (im_registro_bloco()["minutos_usados"], energia_diaria)
        run Jump("rw_fachada_casa")
        pause until screen "cenario_endereco"
        assert eval cn_fachada.endswith("republica_exterior_noite.png")
        keysym "K_RETURN"
        advance until "Retorno à casa concluído."
        # O relógio anda com o trajeto; o tempo livre e a energia, não.
        assert eval rw_fachada_antes == (im_registro_bloco()["minutos_usados"], energia_diaria)
        assert eval (game_hour, game_minute) > (19, 0)
