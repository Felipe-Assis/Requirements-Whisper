# Objetos de cena sem mapa (CENA_OLHAR): escritório da Saúde (scene_2) e coworking
# da Startup (st_01). Olhar não muda progresso; só o gesto fica e a cena reage a ele.
init python:
    def rw_co_estado():
        # Progresso que olhar não pode tocar: hora, registros, decisões, amizade, itens e contatos.
        amizades = {k: getattr(store, k) for k in dir(store) if k.startswith("amizade_")}
        itens = {k: getattr(store, k) for k in dir(store) if k.startswith("item_")}
        contatos = {k: getattr(store, k) for k in dir(store) if k.startswith("contato_")}
        return ((store.game_hour, store.game_minute), set(store.registros), dict(store.aprendizagem),
                amizades, itens, contatos)

    def rw_co_limpar():
        store.cena_olhar_vistos.clear()
        store.cena_olhar_gestos.clear()

    def rw_co_cap(nome, maior=False):
        import os
        pasta = os.environ.get("RW_CENA_OLHAR_DIR", "X:/dev-tmp/requirements-whisper/run_750105403d39-pilotos-visuais/obj/capturas")
        return "%s/%s%s.png" % (pasta, nome, "_maior" if maior else "")

testsuite cena_olhar:
    before testcase:
        python hide:
            renpy._rw_co_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps)
            persistent.texto_maior = False
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps = renpy._rw_co_prefs
            del renpy._rw_co_prefs

    testcase o_lugar_segue_vivo_enquanto_se_olha:
        # As molduras pulsam à esquerda; a janela e as árvores ficam à direita de 760.
        $ rw_co_trans = _preferences.transitions
        $ _preferences.transitions = 2
        $ persistent.vida_movimento = True
        $ chosen_job = "saude"
        $ rw_co_limpar()
        run Jump("scene_2_escritorio")
        advance until screen "cena_olhar"
        pause 1.5
        assert eval rw_movimento_ativo() and not rw_movimento_pausas
        $ rw_co_a = rw_vivo_pontos()
        pause 3.0
        $ rw_co_b = rw_vivo_pontos()
        assert eval [p for p in rw_co_a if p[0] > 760 and rw_co_a[p] != rw_co_b[p]]
        click id "cena_olhar_postit"
        pause 0.5
        assert eval rw_movimento_pausas == {"tela"}
        keysym "K_BACKSPACE"
        pause 0.5
        assert eval not rw_movimento_pausas
        $ _preferences.transitions = rw_co_trans

    testcase saude_colar_postit_e_robert_reage:
        $ chosen_job = "saude"
        $ rw_co_limpar()
        run Jump("scene_2_escritorio")
        advance until screen "cena_olhar"
        $ rw_co_antes = rw_co_estado()
        assert eval renpy.showing("cena_olhar_adereco")
        click id "cena_olhar_postit"
        assert eval renpy.get_screen("cena_olhar").scope["aberto"] == "postit"
        assert eval cena_olhar_visto("saude_escritorio", "postit")
        click id "cena_olhar_gesto_colar"
        assert eval cena_olhar_feito("saude_escritorio", "colar")
        assert eval renpy.get_widget("cena_olhar", "cena_olhar_gesto_colar") is None
        assert eval cena_olhar_nome("saude_escritorio", "postit") == "Post-it da reunião"
        # Esc volta à sala; a lista abre outro objeto sem passar pela imagem.
        keysym "K_ESCAPE"
        assert screen "cena_olhar"
        assert eval renpy.get_screen("cena_olhar").scope["aberto"] is None
        # Colado, o post-it faz parte do quadro: some como ponto próprio, fica na lista.
        assert eval renpy.get_widget("cena_olhar", "cena_olhar_postit") is None
        assert eval renpy.get_widget("cena_olhar", "cena_olhar_lista_postit") is not None
        click id "cena_olhar_lista_quadro"
        assert eval "voltou para o canto" in cena_olhar_texto("saude_escritorio", "quadro")
        click id "cena_olhar_voltar"
        assert eval rw_co_estado() == rw_co_antes
        keysym "K_ESCAPE"
        pause until not screen "cena_olhar"
        advance until "Ah, alguém colou o lembrete"
        advance until "É da recepção do Instituto"
        assert eval rw_co_estado()[1:] == rw_co_antes[1:]

    testcase saude_seguir_direto_nao_muda_nada:
        $ chosen_job = "saude"
        $ rw_co_limpar()
        run Jump("scene_2_escritorio")
        advance until screen "cena_olhar"
        $ rw_co_antes = rw_co_estado()
        click id "cena_olhar_seguir"
        pause until not screen "cena_olhar"
        assert eval not cena_olhar_vistos and not cena_olhar_gestos
        assert eval rw_co_estado() == rw_co_antes
        advance until "É da recepção do Instituto"

    testcase saude_ver_sem_colar_emily_recoloca:
        $ chosen_job = "saude"
        $ rw_co_limpar()
        run Jump("scene_2_escritorio")
        advance until screen "cena_olhar"
        click id "cena_olhar_lista_postit"
        keysym "K_ESCAPE"
        keysym "K_ESCAPE"
        pause until not screen "cena_olhar"
        advance until "Você aponta o post-it"
        assert eval cena_olhar_feito("saude_escritorio", "colar")

    testcase saude_rollback_desfaz_gesto_e_load_conserva:
        $ chosen_job = "saude"
        $ rw_co_limpar()
        run Jump("scene_2_escritorio")
        advance until screen "cena_olhar"
        click id "cena_olhar_postit"
        click id "cena_olhar_gesto_colar"
        run FileSave("rw_cena_olhar", confirm=False)
        pause 0.3
        $ cena_olhar_gestos.clear()
        run FileLoad("rw_cena_olhar", confirm=False)
        pause until screen "cena_olhar"
        assert eval cena_olhar_feito("saude_escritorio", "colar")
        run Rollback()
        pause until not screen "cena_olhar"
        assert eval not cena_olhar_feito("saude_escritorio", "colar")
        advance until screen "cena_olhar"
        assert eval not cena_olhar_feito("saude_escritorio", "colar")

    testcase startup_tocar_celular_e_parede:
        $ chosen_job = "startup"
        $ rw_co_limpar()
        run Jump("st_01_chegada")
        advance until screen "choice"
        click "Prefiro conhecer as pessoas primeiro."
        advance until screen "choice"
        click "As avaliações dos estudantes. Quero entender o que está dando errado."
        advance until screen "cena_olhar"
        $ rw_co_antes = rw_co_estado()
        assert not screen "conteudos_localidades"
        click id "cena_olhar_celulares"
        assert eval "do mais novo ao mais velho" in cena_olhar_texto("startup_coworking", "celulares")
        click id "cena_olhar_gesto_tocar"
        assert eval cena_olhar_feito("startup_coworking", "tocar")
        assert eval "instante" in cena_olhar_texto("startup_coworking", "celulares")
        click id "cena_olhar_lista_parede"
        assert eval renpy.get_screen("cena_olhar").scope["aberto"] == "parede"
        assert eval rw_co_estado() == rw_co_antes
        click id "cena_olhar_lista_caneca"
        click id "cena_olhar_seguir"
        pause until not screen "cena_olhar"
        advance until "Sentiu como o"
        advance until "Viu a parede"
        assert eval rw_co_estado()[1:] == rw_co_antes[1:]
        assert screen "conteudos_localidades"

    testcase startup_texto_maior_e_sem_movimento:
        $ chosen_job = "startup"
        $ rw_co_limpar()
        $ persistent.texto_maior = True
        $ persistent.vida_movimento = False
        run Jump("st_01_chegada")
        advance until screen "choice"
        click "Prefiro conhecer as pessoas primeiro."
        advance until screen "choice"
        click "O app em si. Quero ver como ele é construído."
        advance until screen "cena_olhar"
        assert eval not renpy.get_screen("cena_olhar").scope["animar"]
        click id "cena_olhar_lista_parede"
        assert eval renpy.get_widget("cena_olhar", "cena_olhar_voltar") is not None
        assert eval renpy.get_widget("cena_olhar", "cena_olhar_seguir") is not None
        keysym "K_ESCAPE"
        keysym "K_ESCAPE"
        pause until not screen "cena_olhar"
        advance until "Viu a parede"


# Capturas para revisão visual (opt-in; imagens fora do repositório):
#   $env:RW_CENA_OLHAR_DIR = "X:/dev-tmp/.../capturas"
#   & "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test cena_olhar_capturas --savedir "<pasta>" --overwrite-screenshots
testsuite cena_olhar_capturas:
    enabled False

    before testcase:
        python hide:
            renpy._rw_coc_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps)
            _preferences.text_cps = 0
            persistent.vida_movimento = False
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps = renpy._rw_coc_prefs
            del renpy._rw_coc_prefs

    testcase saude:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "saude"
        $ rw_co_limpar()
        run Jump("scene_2_escritorio")
        advance until "Fica à vontade pra olhar"
        pause 0.5
        screenshot rw_co_cap("saude_pista", maior)
        advance until screen "cena_olhar"
        pause 0.5
        screenshot rw_co_cap("saude_sala", maior)
        click id "cena_olhar_quadro"
        pause 0.3
        screenshot rw_co_cap("saude_quadro", maior)
        click id "cena_olhar_lista_postit"
        pause 0.3
        screenshot rw_co_cap("saude_postit", maior)
        click id "cena_olhar_gesto_colar"
        pause 0.3
        screenshot rw_co_cap("saude_postit_colado", maior)
        click id "cena_olhar_lista_pastas"
        pause 0.3
        screenshot rw_co_cap("saude_pastas", maior)
        keysym "K_ESCAPE"
        pause 0.3
        screenshot rw_co_cap("saude_sala_depois", maior)

    testcase startup:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        $ rw_co_limpar()
        run Jump("st_01_chegada")
        advance until screen "choice"
        click "Prefiro conhecer as pessoas primeiro."
        advance until screen "choice"
        click "As avaliações dos estudantes. Quero entender o que está dando errado."
        advance until screen "cena_olhar"
        pause 0.5
        screenshot rw_co_cap("startup_sala", maior)
        click id "cena_olhar_parede"
        pause 0.3
        screenshot rw_co_cap("startup_parede", maior)
        click id "cena_olhar_lista_celulares"
        click id "cena_olhar_gesto_tocar"
        pause 0.3
        screenshot rw_co_cap("startup_celulares_tocado", maior)
        click id "cena_olhar_lista_caneca"
        pause 0.3
        screenshot rw_co_cap("startup_caneca", maior)
