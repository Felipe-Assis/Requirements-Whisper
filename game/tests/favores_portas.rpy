# Passagens entre salas dos favores no motor: atalho de saída (pílula fora da arte) e hotspot sobre porta que
# existe no fundo. Confere o tipo de cada passagem, o foco por teclado, que a lista de salas continua
# alcançando o mesmo destino e que ir e voltar não gasta minutos nem energia. Capturas em fonte normal e maior
# (RW_INSPECAO_DIR; nunca atualizam referências sozinhas). Rodar pelo nome, um SDK por vez:
#   & "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test favores_portas --savedir "<pasta>"
default rw_fp_visitas = 0
default rw_fp_antes = None

label rw_fp_interior:
    call screen im_interior(im_semana_atual)
    if _return == "mapa":
        "Retorno das salas."
        return
    if isinstance(_return, (tuple, list)) and _return[0] == "visitar":
        $ rw_fp_visitas += 1
        call im_visitar(im_semana_atual, _return[1]) from _rw_fp_visitar
    jump rw_fp_interior

testsuite favores_portas:
    before testcase:
        python hide:
            renpy._rw_fp_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            persistent.texto_maior = False
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        # A CG da abertura (camada "cg") não pode cobrir as salas destes testes.
        run Function(cg_retirar, False)
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ chosen_job = "saude"
        $ favores_aceitos = {}
        $ favores_dados = {}
        $ favores_itens = {}
        $ joice_conhecida = True
        $ joice_entrada_semana = 1
        $ im_iniciar(3)
        python hide:
            # As salas reservadas só existem na visita combinada: aceita e conclui os favores que as reservam.
            for fid in ("cineclube", "portfolio", "academia", "catalogo", "voluntariado"):
                favor_iniciar(fid)
                favor_concluir(fid, "ok")
                favor_escolher(fid, "acesso", True)
        run Hide("favor_aceito_aviso")
        run Hide("favor_concluido_aviso")
        $ im_encerrar(3)
        $ im_iniciar(7)
        $ im_minutos = 240
        $ energia_semana = 8
        $ rw_fp_visitas = 0

    after testcase:
        run Hide("favor_aceito_aviso")
        run Hide("favor_concluido_aviso")
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_fp_prefs
            del renpy._rw_fp_prefs

    # Tipo certo em cada passagem, na tela real, com a captura para conferir o encaixe na arte.
    testcase tipo_e_posicao_de_cada_passagem:
        parameter caso = [("favor_galeria_corredor", "favor_galeria_balcao", "atalho"), ("favor_galeria_corredor", "favor_galeria_mesa", "porta"), ("favor_galeria_mesa", "favor_galeria_corredor", "atalho"), ("favor_galeria_balcao", "favor_galeria_corredor", "atalho"), ("favor_galeria_balcao", "favor_galeria_bancada", "atalho"), ("favor_galeria_bancada", "favor_galeria_balcao", "atalho"), ("favor_academia_recepcao", "favor_academia_estudio", "porta"), ("favor_academia_estudio", "favor_academia_recepcao", "atalho"), ("favor_cine_foyer", "favor_cine_sala", "porta"), ("favor_cine_sala", "favor_cine_foyer", "atalho"), ("favor_cine_sala", "favor_cine_cabine", "atalho"), ("favor_cine_cabine", "favor_cine_sala", "atalho"), ("favor_mercado_atelie", "favor_mercado_salao", "atalho"), ("favor_mercado_salao", "favor_mercado_atelie", "atalho"), ("favor_pontes_entrada", "favor_pontes_sala", "porta"), ("favor_pontes_sala", "favor_pontes_entrada", "atalho"), ("favor_pontes_sala", "favor_pontes_fazer", "porta"), ("favor_pontes_fazer", "favor_pontes_sala", "atalho")]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ im_local = caso[0]
        $ im_mostrar_local({"poi": caso[0]})
        run Jump("rw_fp_interior")
        pause until screen "im_interior"
        pause until screen "favor_portas_overlay"
        assert eval renpy.get_widget("favor_portas_overlay", "favor_porta_" + caso[1]) is not None
        assert eval favor_porta_atalho([r for d, r, n in favor_portas(caso[0], 7) if d == caso[1]][0]) == (caso[2] == "atalho")
        # A lista de salas continua sendo o caminho alternativo ao mouse e ao atalho.
        assert eval renpy.get_widget("im_interior", "im_sala_" + caso[1]) is not None
        pause 0.3
        screenshot rw_insp.cap("portas_" + caso[0][6:] + "_para_" + caso[1][6:] + "_" + caso[2], maior)

    # Foco por teclado e retorno: ir e voltar não gasta tempo, minutos nem energia e cada clique é uma visita.
    testcase teclado_vai_e_volta_sem_duplicar_a_viagem:
        parameter par = [("favor_galeria_corredor", "favor_galeria_balcao"), ("favor_galeria_balcao", "favor_galeria_bancada"), ("favor_cine_foyer", "favor_cine_sala"), ("favor_cine_sala", "favor_cine_cabine"), ("favor_mercado_atelie", "favor_mercado_salao"), ("favor_pontes_sala", "favor_pontes_entrada"), ("favor_academia_recepcao", "favor_academia_estudio")]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ im_local = par[0]
        $ im_mostrar_local({"poi": par[0]})
        $ rw_fp_antes = (game_hour, game_minute, im_minutos, energia_semana)
        run Jump("rw_fp_interior")
        pause until screen "im_interior"
        pause until screen "favor_portas_overlay"
        # O ponteiro de um caso anterior pode estar sobre outro botão e roubar o foco do teclado.
        move pos (1900, 1050)
        pause 0.3
        run Function(renpy.set_focus, "favor_portas_overlay", "favor_porta_" + par[1])
        keysym "K_RETURN"
        pause until eval im_local == par[1] and renpy.get_screen("favor_portas_overlay")
        assert eval (game_hour, game_minute, im_minutos, energia_semana) == rw_fp_antes
        assert eval rw_fp_visitas == 1
        assert not screen "im_mapa"
        assert eval renpy.get_widget("favor_portas_overlay", "favor_porta_" + par[0]) is not None
        move pos (1900, 1050)
        pause 0.3
        run Function(renpy.set_focus, "favor_portas_overlay", "favor_porta_" + par[0])
        keysym "K_RETURN"
        pause until eval im_local == par[0] and renpy.get_screen("favor_portas_overlay")
        assert eval (game_hour, game_minute, im_minutos, energia_semana) == rw_fp_antes
        assert eval rw_fp_visitas == 2
        pause 0.3
        screenshot rw_insp.cap("portas_volta_" + par[0][6:] + "_" + par[1][6:], maior)

    # A lista de salas e o atalho levam ao mesmo destino pelo mesmo caminho.
    testcase lista_de_salas_leva_ao_mesmo_destino:
        $ im_local = "favor_galeria_balcao"
        $ im_mostrar_local({"poi": "favor_galeria_balcao"})
        $ rw_fp_antes = (game_hour, game_minute, im_minutos, energia_semana)
        run Jump("rw_fp_interior")
        pause until screen "im_interior"
        pause 0.3
        run Function(renpy.set_focus, "im_interior", "im_sala_favor_galeria_bancada")
        keysym "K_RETURN"
        pause until eval im_local == "favor_galeria_bancada" and renpy.get_screen("favor_portas_overlay")
        assert eval (game_hour, game_minute, im_minutos, energia_semana) == rw_fp_antes
        assert eval rw_fp_visitas == 1

    # Nem atalho nem hotspot aparecem sobre menus, folhas ou a inspeção de objetos.
    testcase passagens_somem_com_a_tela_de_objetos_aberta:
        $ im_local = "favor_galeria_balcao"
        $ im_mostrar_local({"poi": "favor_galeria_balcao"})
        run Jump("rw_fp_interior")
        pause until screen "favor_portas_overlay"
        click id "favor_explorar_entrada"
        pause until screen "favor_explorar"
        assert eval renpy.get_widget("favor_portas_overlay", "favor_porta_favor_galeria_corredor") is None
        keysym "K_ESCAPE"
        pause until not screen "favor_explorar"
        pause 0.3
        assert eval renpy.get_widget("favor_portas_overlay", "favor_porta_favor_galeria_corredor") is not None
