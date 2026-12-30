# Celular: tela inicial, avisos, arrumação e abertura de aplicativos.
# As telas de outras frentes entram aqui como folhas vazias, só para o ícone existir.
label rw_celular_cena:
    scene bg casarao_reuniao_dia
    "Celular no bolso."
    call celular_abrir from rw_celular_teste
    "Celular guardado."
    return

init python:
    def rw_celular_preparar(rota="startup", semana=5):
        persistent.rw_apps_lugares = {}
        store.chosen_job = rota
        store.agenda_semana_atual = semana
        store.game_hour, store.game_minute = 17, 40
        store.rw_apps_eventos, store.rw_apps_recados = {}, {}
        store.rw_apps_lidos, store.cel_avisos_vistos = set(), set()
        chegada = {"startup": "chegada_startup", "saude": "chegada_saude", "corporativo": "chegada_corporativo"}[rota]
        for evento, s in ((chegada, 1), ("wiki_central", 2), ("combinar_copa", 3), ("pagina_joice", 3),
                          ("convite_rafa", 3), ("conta_sopa", 4), ("portal_aluno", 4)):
            if s <= semana:
                rw_app_apresentar(evento, rota, s)
        store.rw_apps_lidos.update(store.rw_apps_recados)
        store.cg_vistas = {"startup": ["t1", "u1", "u2"], "saude": ["s1", "s4"], "corporativo": ["c1", "c2"]}[rota] + ["j8_chuva"]
        if semana >= 5:
            rw_app_apresentar("primeiro_favor", rota, 5)
            rw_app_avisar("copa", "sabado", rota, 5)

    def rw_cel_lugar(app):
        return rw_apps_lugares(cel_rota(), cel_semana())[app]

    # Só durante a suíte: aplicativos de outras frentes que ainda não têm tela ganham uma folha vazia.
    def rw_celular_falsos(ligar):
        telas = renpy.display.screen.screens
        for app in ("empresa", "copa", "joice", "contas", "portal", "tocador", "vagas", "wiki", "fotos"):
            chave = ("app_" + app, None)
            if ligar:
                telas.setdefault(chave, telas[("rw_app_falso", None)])
            elif telas.get(chave) is telas[("rw_app_falso", None)]:
                del telas[chave]

screen rw_app_falso(aparelho="celular"):
    modal True
    zorder 115
    use celular_moldura("Falso", "#1d5b37"):
        text "Falso" style "cel_escuro" pos (30, 30)

testsuite evo_celular:
    before testcase:
        $ rw_celular_falsos(True)
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 30
            _preferences.text_cps = 0
            persistent.texto_maior = False
            persistent.rw_apps_lugares = {}
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        $ rw_celular_falsos(False)
        $ persistent.texto_maior = False
        $ persistent.rw_apps_lugares = {}

    testcase inicio_capturas:
        parameter rota = ["startup", "saude", "corporativo"]
        parameter maior = [False, True]
        $ rw_celular_preparar(rota)
        $ persistent.texto_maior = maior
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        pause 0.4
        screenshot rw_insp.cap("celular_inicio_" + rota, maior)
        click id "celular_arrumar"
        pause 0.4
        screenshot rw_insp.cap("celular_arrumar_" + rota, maior)
        click id "celular_concluir"
        click id "celular_avisos"
        pause 0.3
        screenshot rw_insp.cap("celular_avisos_" + rota, maior)
        click id "celular_folha_fechar"
        click id "celular_guardar"
        pause until "Celular guardado."

    testcase quadro_some_e_aviso_fica:
        $ rw_celular_preparar("startup")
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        assert id "celular_novidade_0"
        click id "celular_ja_vi"
        pause 0.2
        assert not id "celular_novidade_0"
        # O quadro some, mas o aviso continua no ícone e na lista até o app ser aberto.
        assert eval ("copa" in [a["app"] for a in cel_avisos()])
        click id "celular_app_copa"
        pause until id "celular_voltar"
        assert eval ("copa" not in [a["app"] for a in cel_avisos()])
        assert eval any(a["app"] == "copa" for a in cel_historico())
        click id "celular_voltar"
        pause until screen "celular_inicio"
        keysym "K_ESCAPE"
        pause until "Celular guardado."

    testcase guardar_leva_o_quadro:
        $ rw_celular_preparar("saude")
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        assert id "celular_novidade_0"
        click id "celular_guardar"
        pause until "Celular guardado."
        assert eval (cel_novidades() == [] and len(cel_avisos()) == 2)
        # Aviso novo traz o quadro de volta, só com ele.
        $ rw_app_avisar("joice", "encomendas", "saude", 5)
        assert eval ([a["app"] for a in cel_novidades()] == ["joice"])

    testcase arrumar_com_mouse:
        $ rw_celular_preparar("startup")
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        click id "celular_arrumar"
        pause 0.3
        $ rw_cel_antes = (rw_cel_lugar("copa"), rw_cel_lugar("joice"))
        # Em cima de outro, os dois trocam.
        drag id ("celular_vaga_" + rw_cel_antes[0]) to id ("celular_vaga_" + rw_cel_antes[1])
        pause 0.3
        assert eval ((rw_cel_lugar("joice"), rw_cel_lugar("copa")) == rw_cel_antes)
        click id "celular_desfazer"
        pause 0.2
        assert eval ((rw_cel_lugar("copa"), rw_cel_lugar("joice")) == rw_cel_antes)
        # Lugar vazio, com dois toques.
        click id ("celular_vaga_" + rw_cel_antes[0])
        pause 0.2
        screenshot rw_insp.cap("celular_escolhido")
        click id "celular_vaga_g15"
        pause 0.2
        assert eval (rw_cel_lugar("copa") == "g15")
        # Pasta: some da grade, mantém o aviso.
        drag id "celular_vaga_g15" to id "celular_vaga_guardados"
        pause 0.3
        assert eval (rw_cel_lugar("copa") == "guardados")
        click id "celular_concluir"
        pause 0.2
        assert not id "celular_app_copa"
        click id "celular_guardados"
        pause 0.3
        screenshot rw_insp.cap("celular_guardados")
        click id "celular_guardado_tela_copa"
        pause 0.2
        click id "celular_folha_fechar"
        assert id "celular_app_copa"
        click id "celular_arrumar"
        pause 0.2
        click id "celular_original"
        pause 0.2
        assert eval ((rw_cel_lugar("copa"), rw_cel_lugar("joice")) == rw_cel_antes)
        click id "celular_concluir"

    testcase arrumar_so_teclado:
        $ rw_celular_preparar("corporativo")
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        $ rw_cel_antes = rw_cel_lugar("copa")
        run Function(renpy.set_focus, "celular_inicio", "celular_arrumar")
        pause 0.2
        keysym "K_RETURN"
        pause until id "celular_concluir"
        run Function(renpy.set_focus, "celular_inicio", "celular_vaga_" + rw_cel_antes)
        pause 0.2
        keysym "K_RETURN"
        pause 0.2
        assert eval renpy.get_widget("celular_inicio", "celular_arr_titulo").text[0] == "Copa: para onde vai?"
        # Esc larga sem sair da arrumação.
        keysym "K_ESCAPE"
        pause 0.2
        assert eval renpy.get_widget("celular_inicio", "celular_arr_titulo").text[0] == "Escolha um app"
        keysym "K_RETURN"
        pause 0.2
        run Function(renpy.set_focus, "celular_inicio", "celular_vaga_g15")
        pause 0.2
        keysym "K_RETURN"
        pause 0.2
        assert eval (rw_cel_lugar("copa") == "g15")
        run Function(renpy.set_focus, "celular_inicio", "celular_desfazer")
        pause 0.2
        keysym "K_RETURN"
        pause 0.2
        assert eval (rw_cel_lugar("copa") == rw_cel_antes)
        run Function(renpy.set_focus, "celular_inicio", "celular_concluir")
        pause 0.2
        keysym "K_RETURN"
        pause until id "celular_arrumar"
        keysym "K_ESCAPE"
        pause until "Celular guardado."

    testcase papel_de_parede_e_save:
        $ rw_celular_preparar("startup")
        $ cel_dia = (5, "sexta")
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        assert eval renpy.get_widget("celular_inicio", "celular_dia").text[0] == "sexta, semana 5"
        click id "celular_arrumar"
        pause 0.2
        click id "celular_papel_u2"
        pause 0.4
        assert eval (rw_papel_parede == "u2")
        screenshot rw_insp.cap("celular_papel")
        # A arrumação vale para o aparelho; o papel de parede, para a partida.
        run FileSave("rw_celular", confirm=False)
        click id "celular_papel_cor"
        pause 0.2
        assert eval (rw_papel_parede is None)
        run FileLoad("rw_celular", confirm=False)
        pause until screen "celular_inicio"
        assert eval (rw_papel_parede == "u2")
        click id "celular_guardar"
        pause until "Celular guardado."

    testcase partida_nova_sem_empresa:
        $ chosen_job = ""
        assert eval (cel_rota() is None and cel_tempo() is None)
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        pause 0.3
        screenshot rw_insp.cap("celular_antes_da_vaga")
        assert not id "celular_novidade_0"
        assert eval all(a not in cel_apps() for a in ("granago", "byebyefumo", "compasso", "copa"))
        click id "celular_guardar"
        pause until "Celular guardado."
