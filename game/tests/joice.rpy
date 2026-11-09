label rw_teste_joice_caderno:
    window hide
    call screen joice_caderno
    window auto
    "O caderno voltou à mesa."
    return

# A amizade não depende de rota, nota, visita em casa ou empréstimo.
label rw_joice_memoria_salvavel:
    $ joice_apresentar()
    $ joice_convite_casa = True
    $ joice_encontro_concluir(1, "ouvir")
    "Memória de convivência preparada."
    "A conversa continua depois do encontro."
    return

testsuite joice:
    before testcase:
        python hide:
            renpy._rw_joice_maior = persistent.texto_maior
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        $ joice_conhecida = False
        $ joice_entrada_semana = None
        $ joice_convite_casa = False
        $ joice_encontros = {}
        $ joice_fatos = {}
        $ joice_visita_local = ""
        $ im_semana_atual = 1
        $ im_bloco_atual = "principal"
        $ im_local = "joice_campus"

    after testcase:
        $ persistent.texto_maior = renpy._rw_joice_maior

    testcase contato_comum_sem_entrar_na_equipe:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ joice_apresentar()
        assert eval contato_joice and joice_conhece()
        assert eval "joice" in route_contacts_order()
        assert eval "joice" not in route_team()
        assert eval AMIGOS_DATA["joice"]["assistant_id"] is None

    testcase save_antigo_primeiro_encontro_futuro:
        $ joice_preparar_legado(6)
        assert eval not joice_conhecida and not contato_joice
        assert eval joice_local(6) is None
        assert eval joice_local(7) == "joice_campus"
        $ joice_preparar_legado(7)
        assert eval joice_entrada_semana == 7

    testcase casa_exige_convite_e_presenca:
        $ joice_apresentar()
        assert eval joice_local(3) == "joice_campus"
        $ joice_convite_casa = True
        assert eval joice_local(3) == "joice_casa"
        assert eval joice_poi_estado({"id": "joice_casa", "estado": "aberto"}, 2)["estado"] == "fechado"
        assert eval joice_poi_estado({"id": "joice_casa", "estado": "aberto"}, 3)["estado"] == "aberto"
        $ im_bloco_atual = "quinta"
        assert eval not joice_presente(3, "joice_casa")

    testcase encontro_e_memoria_uma_vez:
        $ joice_apresentar()
        $ joice_encontro_concluir(1, "ouvir")
        assert eval not joice_encontro_disponivel()
        assert eval not joice_encontro_concluir(1, "estudar")
        assert eval joice_encontros[1]["escolha"] == "ouvir"

    testcase nenhuma_decisao_tecnica_pela_conversa:
        $ joice_apresentar()
        $ rw_joice_registros = set(registros)
        $ rw_joice_entrega = projeto_entrega()
        $ joice_chat_resposta("O meu projeto passou nos testes?")
        $ joice_encontro_concluir(1, "abraco")
        assert eval set(registros) == rw_joice_registros
        assert eval projeto_entrega() == rw_joice_entrega

    testcase save_load_memoria_e_visita:
        run Jump("rw_joice_memoria_salvavel")
        advance until "A conversa continua depois do encontro."
        run FileSave("rw_joice", confirm=False)
        pause 0.2
        $ joice_encontros = {}
        $ joice_convite_casa = False
        run FileLoad("rw_joice", confirm=False)
        pause until eval 1 in joice_encontros
        assert eval joice_encontros[1]["escolha"] == "ouvir"
        assert eval joice_convite_casa and joice_local(3) == "joice_casa"

    testcase estados_e_imagens:
        assert eval len(JOICE_ATRIBUTOS) == 18
        assert eval all(renpy.has_image(("joice", attr)) for attr in JOICE_ATRIBUTOS)
        assert eval all(renpy.loadable("images/characters/joice/%s.png" % attr) for attr in JOICE_ATRIBUTOS)
        assert eval all(renpy.has_image(("bg", "joice_casa_" + luz)) for luz in ("dia", "tarde", "noite", "chuva"))

    testcase caderno_teclado_fonte_maior_sem_custo_extra:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_joice_tempo = (game_hour, game_minute, im_minutos)
        $ rw_joice_registros = set(registros)
        run Call("rw_teste_joice_caderno")
        pause until screen "joice_caderno"
        assert screen "joice_caderno"
        keysym "K_ESCAPE"
        pause until not screen "joice_caderno"
        assert eval (game_hour, game_minute, im_minutos) == rw_joice_tempo
        assert eval set(registros) == rw_joice_registros
