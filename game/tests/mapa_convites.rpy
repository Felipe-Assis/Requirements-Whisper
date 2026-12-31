# Pista de favor no endereço do mapa (logic/mapa_convites.rpy). Para rodar:
#   & "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test mapa_convites --savedir "<projeto>/.test-saves"
init python:
    def rw_mc_pistas(semana):
        est = im_mapa_estado(semana)
        return {lid: lg["pista"] for lid, lg in est["lugares"].items() if lg["pista"]}

    def rw_mc_estado_partida():
        reg = im_registro_semana(im_semana_atual, criar=False) or {}
        return (im_minutos, energia_semana, repr(reg), repr(favores_dados), repr(favores_aceitos))

    def rw_mc_caixas_cabem(rotulo):
        erros = []
        for lid in MAPA_LUGARES:
            _, pos = _im_rotulo_lugar(lid, _im_caixa(lid))
            x, y, w, h = im_pista_caixa(rotulo, pos)
            if x < 8 or x + w > config.screen_width - 8 or y < IM_TOPO or y + h > IM_RODAPE:
                erros.append(lid)
        return erros

    def rw_mc_baloes_sobre_pistas(semana):
        """Lugares cujo balão compacto cobre a própria etiqueta."""
        est = im_mapa_estado(semana)
        erros = []
        for lg in est["focaveis"]:
            if not (lg["pista"] and lg["pessoas"] and lg["cx"]["img"]):
                continue
            _, pos = _im_rotulo_lugar(lg["id"], lg["cx"], est["voce"])
            px, py, pw, ph = im_pista_caixa(lg["pista_rotulo"], pos)
            n = min(len(lg["pessoas"]), IM_BALAO_MAX)
            bp, ba, _ = _im_pos_balao(lg["cx"], lg["balao"], n, False, None, False, im_pista_folga(lg))
            bx, by = bp[0] - IM_BALAO_COMPACTO_W * ba[0], bp[1] - 76 * ba[1]
            if bx < px + pw and bx + IM_BALAO_COMPACTO_W > px and by < py + ph and by + 76 > py:
                erros.append(lg["id"])
        return erros

label rw_mc_mapa:
    call screen im_mapa(im_semana_atual)
    "Fim do mapa de teste."
    return

testsuite mapa_convites:
    before testcase:
        python hide:
            renpy._rw_mc_prefs = (persistent.texto_maior, persistent.im_mapa_lista, _preferences.text_cps, _preferences.transitions)
            persistent.texto_maior = False
            persistent.im_mapa_lista = False
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ chosen_job = "saude"
        $ favores_aceitos = {}
        $ favores_dados = {}
        $ favores_itens = {}
        $ joice_conhecida = True
        $ joice_entrada_semana = 1
        $ im_iniciar(3)
        $ im_local = "campus_sala"
        $ im_mostrar_local({"poi": "campus_sala"})
        $ im_minutos = 240
        $ energia_semana = 8

    after testcase:
        run Hide("favor_aceito_aviso")
        run Hide("favor_concluido_aviso")
        python hide:
            persistent.texto_maior, persistent.im_mapa_lista, _preferences.text_cps, _preferences.transitions = renpy._rw_mc_prefs
            del renpy._rw_mc_prefs

    testcase semana_2_sem_pista_e_semana_3_com_convite:
        $ im_iniciar(2)
        $ im_local = "campus_sala"
        $ im_minutos = 240
        assert eval rw_mc_pistas(2) == {}
        $ im_iniciar(3)
        $ im_local = "campus_sala"
        $ im_minutos = 240
        $ energia_semana = 8
        assert eval rw_mc_pistas(3).get("galeria") == "convite"
        assert eval rw_mc_pistas(3).get("aterro") == "convite"
        # Toda pista sai de uma ação de favor possível agora, em sala pública.
        python:
            _rw_ok = [o for o in im_opcoes(3) if o["acao"] == "favor" and not FAVORES_SALAS.get(o["poi"], {}).get("reservada")]
            _rw_lugares = {im_lugar_do_poi(o["poi"]) for o in _rw_ok}
        assert eval set(rw_mc_pistas(3)) == _rw_lugares

    testcase alt_le_nome_estado_e_pista_sem_listar_acoes:
        $ _rw_g = im_mapa_estado(3)["lugares"]["galeria"]
        assert eval _rw_g["alt"].startswith(_rw_g["nome"] + ", ")
        assert eval "Convite." in _rw_g["alt"] and "Ninguém agora" in _rw_g["alt"]
        assert eval "Ações" not in _rw_g["alt"] and "Montar a abertura" not in _rw_g["alt"] and "Revisar o catálogo" not in _rw_g["alt"]
        # Lugar sem favor continua com nome e estado, sem pista.
        $ _rw_c = im_mapa_estado(3)["lugares"]["casarao"]
        assert eval _rw_c["pista"] is None and _rw_c["alt"].startswith(_rw_c["nome"])

    testcase oferta_aceite_retorno_e_fim:
        assert eval rw_mc_pistas(3)["galeria"] == "convite"
        $ favor_iniciar("portfolio")
        # Combinado vence o convite do catálogo no mesmo endereço.
        assert eval rw_mc_pistas(3)["galeria"] == "combinado"
        $ favor_retornar("portfolio", "preparar")
        $ favor_escolher("catalogo", "convite", "recusado")
        assert eval "galeria" not in rw_mc_pistas(3)
        $ im_iniciar(4)
        $ im_local = "campus_sala"
        $ im_minutos = 240
        $ energia_semana = 8
        assert eval rw_mc_pistas(4)["galeria"] == "retorno"
        assert eval im_mapa_estado(4)["lugares"]["galeria"]["pista_rotulo"] == "Voltar para conversar"
        $ favor_retornar("portfolio", "retorno")
        $ favor_concluir("portfolio", "revisao_recebida_por_nara")
        $ favor_retornar("portfolio", "continuidade")
        assert eval "galeria" not in rw_mc_pistas(4)

    testcase exaustao_e_falta_de_tempo_apagam_a_pista:
        $ energia_semana = 0
        # As duas etapas da galeria pedem energia: sem ela, nada é sinalizado.
        assert eval "galeria" not in rw_mc_pistas(3)
        $ energia_semana = 8
        $ im_minutos = 5
        assert eval rw_mc_pistas(3) == {}

    testcase sigilo_e_fontes_proibidas:
        # Sala reservada, ação bloqueada, encontro de passagem e rótulo enganoso não viram pista.
        assert eval im_pista_lugar([{"acao": "favor", "ok": True, "poi": "favor_cine_cabine", "alvo": "cineclube:continuidade"}]) is None
        assert eval im_pista_lugar([{"acao": "favor", "ok": False, "poi": "favor_galeria_corredor", "alvo": "portfolio:preparar"}]) is None
        assert eval im_pista_lugar([{"acao": "convivencia", "ok": True, "poi": "praca_campus", "alvo": "x", "rotulo": "Convite · Copa"}]) is None
        assert eval im_pista_lugar([{"acao": "conversar", "ok": True, "poi": "favor_galeria_corredor", "alvo": "favor_nara", "rotulo": "Convite · Portfólio"}]) is None
        # O tipo vem do aceite e da etapa: a Copa começa por "combinar" e ainda é convite.
        assert eval im_pista_tipo("copa_aterro:combinar") == "convite"
        $ favor_iniciar("copa_aterro")
        assert eval im_pista_tipo("copa_aterro:combinar") == "combinado"
        $ favor_iniciar("varal_chuva")
        assert eval im_pista_tipo("varal_chuva:continuidade") == "retorno"
        assert eval im_pista_tipo("varal_chuva:preparar") == "combinado"
        assert eval im_pista_tipo("jardim_joice:retorno") == "retorno"
        # Lugares de outras rotas e apagados não ganham pista.
        assert eval all(lg["pista"] is None for lg in im_mapa_estado(3)["apagados"])

    testcase mapa_e_lista_mesma_fonte_sem_custo:
        $ im_local = "mesa"
        $ _rw_antes = rw_mc_estado_partida()
        $ _rw_semana = im_feitas["saude"][3]
        run Jump("rw_mc_mapa")
        pause until screen "im_mapa"
        pause 0.3
        # Galeria sem ninguém (Nara ainda não aceitou): a etiqueta aparece junto ao nome.
        assert eval not im_mapa_estado(3)["lugares"]["galeria"]["pessoas"]
        assert eval renpy.get_widget("im_mapa", "im_pista_galeria") is not None
        assert eval "Convite" in rw_ft_textos_tela("im_mapa")
        $ _rw_mapa = sorted(t for t in rw_ft_textos_tela("im_mapa") if t in ("Convite", "Combinado", "Voltar para conversar"))
        click id "im_lista"
        pause 0.3
        $ _rw_lista = sorted(t for t in rw_ft_textos_tela("im_mapa") if t in ("Convite", "Combinado", "Voltar para conversar"))
        assert eval _rw_lista == sorted(IM_PISTAS_ROTULO[t] for t in rw_mc_pistas(3).values())
        assert eval _rw_mapa == _rw_lista
        click id "im_lista"
        pause 0.3
        assert eval rw_mc_estado_partida() == _rw_antes
        assert eval im_feitas["saude"][3] is _rw_semana

    testcase etiqueta_abre_o_lugar_e_fica_fora_do_teclado:
        $ im_local = "mesa"
        run Jump("rw_mc_mapa")
        pause until screen "im_mapa"
        pause 0.3
        assert eval renpy.get_widget("im_mapa", "im_pista_galeria").style.keyboard_focus is False
        # Tab percorre os prédios sem parar na etiqueta.
        python:
            _rw_focos = []
            for _rw_i in range(len(im_mapa_estado(3)["focaveis"]) + 4):
                renpy.display.focus.focus_ordered(1)
                _rw_w = renpy.display.focus.get_focused()
                _rw_focos.append(getattr(_rw_w, "style", None) and _rw_w.style.keyboard_focus)
        assert eval False not in _rw_focos
        click id "im_pista_galeria"
        pause 0.3
        assert eval renpy.get_widget("im_mapa", "im_voltar_mapa") is not None
        assert eval renpy.get_widget("im_mapa", "im_pista_galeria") is None
        click id "im_voltar_mapa"
        pause 0.3
        assert eval renpy.get_widget("im_mapa", "im_pista_galeria") is not None
        click id "im_pista_galeria"
        pause 0.3
        assert eval renpy.get_widget("im_mapa", "im_voltar_mapa") is not None
        keysym "K_ESCAPE"
        pause 0.3
        assert screen "im_mapa"
        assert not screen "save"
        assert eval renpy.get_widget("im_mapa", "im_pista_galeria") is not None

    testcase balao_nao_cobre_a_etiqueta:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ favor_iniciar("portfolio")
        assert eval im_mapa_estado(3)["lugares"]["galeria"]["pessoas"]
        assert eval rw_mc_baloes_sobre_pistas(3) == []

    testcase capturas_mapa_e_lista:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ favor_iniciar("portfolio")
        $ im_local = "mesa"
        run Jump("rw_mc_mapa")
        pause until screen "im_mapa"
        pause 0.4
        screenshot rw_insp.cap("mapa_pista", maior)
        click id "im_lista"
        pause 0.4
        screenshot rw_insp.cap("lista_pista", maior)
        click id "im_lista"

    testcase etiqueta_cabe_com_texto_maior:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        assert eval rw_mc_caixas_cabem("Voltar para conversar") == []
        assert eval rw_mc_caixas_cabem("Convite") == []
