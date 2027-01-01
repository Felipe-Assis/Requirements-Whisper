# A ação real cobra uma vez; o teste não substitui cg_mostrar por um gravador.
label rw_joice_cg_acao:
    call im_executar(im_semana_atual, ("acao", joice_local(im_semana_atual), "conversar", "joice"))
    $ autopiloto.desligar()
    "Encontro visual concluído."
    return

label rw_joice_cg_fallback:
    call expression "joice_semana_%d" % im_semana_atual
    $ autopiloto.desligar()
    $ rw_jc_fim = True
    "Fallback visual concluído."
    return

label rw_joice_cg_horarios:
    $ autopiloto.ligar(chosen_job, "primeira", forcar=("Ficar um pouco sem discutir trabalho", "Propor um intervalo sem assuntos de trabalho", "Pedir que ela conte a decisão"))
    $ rw_jc_alcance = []
    python:
        rw_jc_semanas = [1, 2, 5, 6, 7, 8]
    while rw_jc_semanas:
        $ rw_jc_semana = rw_jc_semanas.pop(0)
        $ set_time(*im_dados(rw_jc_semana)["inicio"])
        $ energia_semana = 10
        $ im_iniciar(rw_jc_semana)
        $ rw_jc_origem = (game_hour, game_minute)
        if chosen_job == "corporativo" and rw_jc_semana == 6:
            # Pausa oferecida no mapa, dentro do bloco; não adiantar relógio para fabricar a luz.
            call im_executar(rw_jc_semana, ("acao", "cafe", "descansar", "cafe"))
        call im_executar(rw_jc_semana, ("acao", joice_local(rw_jc_semana), "conversar", "joice"))
        $ rw_jc_alcance.append((rw_jc_semana, rw_jc_origem, (game_hour, game_minute), list(cg_vistas)))
        $ im_encerrar(rw_jc_semana)
    $ autopiloto.desligar()
    $ rw_jc_fim = True
    "Percurso nos horários da agenda concluído."
    return

testsuite joice_cgs_figurinos:
    enabled False
    setup:
        $ _test.timeout = 30
    teardown:
        $ _test.timeout = 45
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ cg_retirar(False, False)
        $ cg_vistas = []
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0
        $ joice_conhecida = True
        $ joice_entrada_semana = 1
        $ joice_convite_casa = True
        $ joice_encontros = {}
        $ joice_visita_local = ""
        $ item_caneta = False
        $ caneta_emprestada_para = ""
        $ energia_semana = 10
        $ hud_avisos_limpar()
    after testcase:
        $ autopiloto.desligar()

    testcase escolhas_reais_tres_rotas:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        parameter momento = [(1, "j6_campus"), (2, "j7_casual_preto"), (5, "j8_chuva"), (6, "j9_casa"), (6, "j9_casa_noite"), (7, "j10_praia")]
        $ chosen_job = rota
        $ persistent.texto_maior = maior
        $ im_iniciar(momento[0])
        $ set_time(19 if momento[1] == "j9_casa_noite" else 16, 0)
        $ im_minutos = 240
        $ rw_jc_destino = joice_local(im_semana_atual)
        $ rw_jc_trajeto = im_deslocamento_info({"poi": rw_jc_destino})
        $ rw_jc_tempo = (game_hour * 60 + game_minute, im_minutos)
        run Jump("rw_joice_cg_acao")
        if eval momento[0] in (1, 6):
            advance until screen "choice"
            click "Continuar a conversa"
        if eval momento[0] in (2, 5, 6):
            advance until screen "choice"
            if eval momento[0] == 2:
                click "Ficar um pouco sem discutir trabalho"
            elif eval momento[0] == 5:
                click "Propor um intervalo sem assuntos de trabalho"
            else:
                click "Pedir que ela conte a decisão que deu mais trabalho"
        advance until eval cg_ativa == momento[1]
        assert eval renpy.showing("cg_" + momento[1], layer="cg")
        pause .15
        $ renpy.screenshot("X:/dev-tmp/requirements-whisper/localidades-final/joice_%s_%s_%s.png" % (momento[1], rota, maior))
        advance until screen "say"
        $ renpy.screenshot("X:/dev-tmp/requirements-whisper/localidades-final/joice_dialogo_%s_%s_%s.png" % (momento[1], rota, maior))
        run FileSave("rw_joice_cg_final", confirm=False)
        pause .2
        $ cg_retirar(False)
        run FileLoad("rw_joice_cg_final", confirm=False)
        pause until eval cg_ativa == momento[1]
        assert eval renpy.showing("cg_" + momento[1], layer="cg")
        advance until screen "choice"
        assert eval cg_ativa is None
        $ renpy.screenshot("X:/dev-tmp/requirements-whisper/localidades-final/joice_retorno_%s_%s_%s.png" % (momento[1], rota, maior))
        $ autopiloto.ligar(rota, "primeira")
        advance until "Encontro visual concluído."
        $ autopiloto.desligar()
        assert eval joice_encontros[momento[0]]["rota"] == rota
        assert eval joice_encontros[momento[0]]["local"] == rw_jc_destino
        assert eval cg_ativa is None and not renpy.get_screen("joice_caderno")
        # O relógio pode passar do fim do bloco; o bloco nunca fica devendo.
        assert eval rw_jc_tempo[1] - im_minutos == min(rw_jc_tempo[1], game_hour * 60 + game_minute - rw_jc_tempo[0])
        # Na semana 5, quem aceita ficar para a noite da lanterna passa mais tempo na visita.
        $ rw_jc_gasto = rw_jc_tempo[1] - im_minutos - 30 - (rw_jc_trajeto["minutos"] if rw_jc_trajeto else 0)
        assert eval rw_jc_gasto == 0 or (momento[0] == 5 and rw_jc_gasto > 0)

    testcase noite_e_campus_sem_cg_incompativel:
        parameter semana = [1, 2, 5, 6, 7]
        parameter modo = ["noite", "campus"]
        $ chosen_job = "saude"
        $ im_iniciar(semana)
        $ im_minutos = 240
        $ set_time(19 if modo == "noite" else 14, 0)
        $ im_local = JOICE_ROTINA[semana]["poi"] if modo == "noite" else "joice_campus"
        $ im_mostrar_local({"poi": im_local})
        $ joice_escolha = "conversar"
        $ rw_jc_fim = False
        run Jump("rw_joice_cg_fallback")
        if eval semana in (1, 6):
            advance until screen "choice"
            click "Continuar a conversa"
        if eval semana in (2, 5, 6):
            advance until screen "choice"
            if eval semana == 2:
                click "Ficar um pouco sem discutir trabalho"
            elif eval semana == 5:
                click "Propor um intervalo sem assuntos de trabalho"
            else:
                click "Pedir que ela conte a decisão que deu mais trabalho"
        $ autopiloto.ligar("saude", "primeira")
        pause until eval rw_jc_fim
        $ autopiloto.desligar()
        assert eval not any(cid in cg_vistas for cid in ("j7_casual_preto", "j8_chuva", "j9_casa", "j10_praia"))
        if eval modo == "noite":
            assert eval "j6_campus" not in cg_vistas
        assert eval ("j9_casa_noite" in cg_vistas) == (modo == "noite" and semana == 6)

    testcase registro_runtime_para_matriz:
        python:
            import json as rw_jc_json
            rw_jc_registro = {}
            for rw_jc_nome, rw_jc_imagem in renpy.display.image.images.items():
                rw_jc_arquivos = set()
                def rw_jc_visitar(d, arquivos=rw_jc_arquivos):
                    arquivo = getattr(d, "filename", None)
                    if isinstance(arquivo, str) and arquivo.startswith(("images/", "gui/")):
                        arquivos.add("game/" + arquivo)
                if hasattr(rw_jc_imagem, "visit_all"):
                    rw_jc_imagem.visit_all(rw_jc_visitar)
                for rw_jc_arquivo in rw_jc_arquivos:
                    rw_jc_registro.setdefault(rw_jc_arquivo, []).append(" ".join(rw_jc_nome))
            with open("X:/dev-tmp/requirements-whisper/localidades-final/registro-imagens.json", "w", encoding="utf-8") as rw_jc_saida:
                rw_jc_json.dump(rw_jc_registro, rw_jc_saida, ensure_ascii=False, indent=2)
        assert eval all("game/images/cgs/" + cid + ".png" in rw_jc_registro for cid in ("j6_campus", "j7_casual_preto", "j8_chuva", "j9_casa", "j10_praia"))

    testcase horarios_reais_da_agenda:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ rw_jc_fim = False
        run Jump("rw_joice_cg_horarios")
        pause until eval rw_jc_fim timeout 120
        assert eval {"j6_campus", "j7_casual_preto", "j8_chuva", "j10_praia", "j5_casa"} <= set(cg_vistas)
        # Às 18h da semana 6 da Startup ainda há luz.
        assert eval "j9_casa" in cg_vistas and "j9_casa_noite" not in cg_vistas
        assert eval set(joice_encontros) == {1, 2, 5, 6, 7, 8}
        python:
            import json as rw_jc_json
            with open("X:/dev-tmp/requirements-whisper/localidades-final/alcance-joice-" + rota + ".json", "w", encoding="utf-8") as rw_jc_saida:
                rw_jc_json.dump(rw_jc_alcance, rw_jc_saida, ensure_ascii=False, indent=2)

    testcase retorno_noturno_rollback:
        $ chosen_job = "startup"
        $ im_iniciar(6)
        $ set_time(19, 10)
        $ im_minutos = 240
        run Jump("rw_joice_cg_acao")
        advance until screen "choice"
        click "Continuar a conversa"
        advance until screen "choice"
        click "Pedir que ela conte a decisão que deu mais trabalho"
        advance until eval cg_ativa == "j9_casa_noite"
        advance until screen "choice"
        assert eval cg_ativa is None
        run Rollback()
        pause until eval cg_ativa == "j9_casa_noite"
        assert eval renpy.showing("cg_j9_casa_noite", layer="cg")
        assert eval not renpy.get_screen("quarto_ambiente")
        advance until screen "choice"
        assert eval cg_ativa is None
        assert eval cg_vistas.count("j9_casa_noite") == 1
