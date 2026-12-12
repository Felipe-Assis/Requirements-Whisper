# Avisos da HUD x botão "Objetos desta sala": a coluna começa abaixo do botão enquanto ele está na tela e os
# avisos esperam, sem perder nem duplicar nenhum, quando a exploração da sala ocupa a interface. Capturas em
# fonte normal e maior (RW_INSPECAO_DIR; nunca atualizam referências sozinhas). Rodar pelo nome, um SDK por vez:
#   & "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test favores_avisos_sala --savedir "<pasta>"
default rw_fa_ids = []
default rw_fa_caixa = None
default rw_fa_n = 0

label rw_fa_interior:
    call screen im_interior(im_semana_atual)
    if _return == "mapa":
        "Retorno das salas."
        return
    if isinstance(_return, (tuple, list)) and _return[0] == "visitar":
        call im_visitar(im_semana_atual, _return[1]) from _rw_fa_visitar
    else:
        call im_executar(im_semana_atual, _return) from _rw_fa_executar
    jump rw_fa_interior

label rw_fa_quarto:
    scene bg quarto_manha
    show screen quarto_ambiente
    "Seu quarto."
    "Segunda fala."
    return

label rw_fa_mapa:
    call screen im_mapa(im_semana_atual)
    "Fim do mapa de teste."
    return

testsuite favores_avisos_sala:
    before testcase:
        python hide:
            renpy._rw_fa_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            persistent.texto_maior = False
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        # A CG da abertura (camada "cg") não pode cobrir as cenas destes testes.
        run Function(cg_retirar, False)
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ chosen_job = "saude"
        $ inventory_enabled = True
        $ item_notebook = True
        $ favores_aceitos = {}
        $ favores_dados = {}
        $ favores_itens = {}
        $ joice_conhecida = True
        $ joice_entrada_semana = 1
        $ im_iniciar(3)
        $ im_minutos = 240
        $ energia_semana = 8
        $ HUD_TEMPO = 30.0
        python hide:
            hud_avisos_limpar()

    after testcase:
        run Hide("favor_aceito_aviso")
        run Hide("favor_concluido_aviso")
        run Hide("quarto_ambiente")
        python hide:
            hud_avisos_limpar()
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_fa_prefs
            del renpy._rw_fa_prefs
        $ HUD_TEMPO = 1.0

    # Interior com o botão: três avisos (aceites de favor) começam abaixo dele, nas duas fontes.
    testcase coluna_abaixo_do_botao_no_interior:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ im_local = "favor_galeria_balcao"
        $ im_mostrar_local({"poi": "favor_galeria_balcao"})
        run Jump("rw_fa_interior")
        pause until screen "im_interior"
        python hide:
            for fid in ("catalogo", "portfolio", "academia"):
                favor_iniciar(fid)
        run Hide("favor_aceito_aviso")
        pause until screen "hud_avisos"
        pause 1.2
        assert eval len(hud_visiveis()) == 3
        run Function(renpy.set_focus, "favor_objetos_entrada", "favor_explorar_entrada")
        pause 0.3
        python hide:
            x, y, w, h = renpy.focus_coordinates()[:4]
            renpy._rw_fa_caixa = (int(x), int(y), int(w), int(h))
        # O topo calculado bate com o botão como desenhado (±2 px) e a coluna fica acima da lista de salas e do atalho.
        assert eval abs(hud_avisos_topo() - (renpy._rw_fa_caixa[1] + renpy._rw_fa_caixa[3] + 8)) <= 2
        assert eval hud_avisos_topo() <= 220
        screenshot rw_insp.cap("avisos_balcao_tres", maior)

    # Sem botão (sala sem objetos) nada muda: a coluna fica onde sempre ficou.
    testcase sem_botao_a_coluna_fica_no_lugar_de_sempre:
        $ im_local = "favor_galeria_bancada"
        $ im_mostrar_local({"poi": "favor_galeria_bancada"})
        run Jump("rw_fa_interior")
        pause until screen "im_interior"
        assert eval hud_avisos_topo() == 150

    # Quarto (botão em y 155): a coluna desce mais.
    testcase coluna_abaixo_do_botao_no_quarto:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        # O botão do quarto só aparece com algum objeto seu na sala (bloco ou garrafa).
        $ item_bloco_de_notas = True
        $ item_garrafinha = True
        run Jump("rw_fa_quarto")
        pause until "Seu quarto."
        python hide:
            for fid in ("catalogo", "portfolio", "academia"):
                favor_iniciar(fid)
        run Hide("favor_aceito_aviso")
        pause until screen "hud_avisos"
        pause 1.2
        run Function(renpy.set_focus, "interior_exploracao_entrada", "interior_explorar_entrada")
        pause 0.3
        python hide:
            x, y, w, h = renpy.focus_coordinates()[:4]
            renpy._rw_fa_caixa = (int(x), int(y), int(w), int(h))
        assert eval renpy._rw_fa_caixa[1] == 155
        assert eval abs(hud_avisos_topo() - (renpy._rw_fa_caixa[1] + renpy._rw_fa_caixa[3] + 8)) <= 2
        assert eval hud_avisos_topo() + 316 < 720
        screenshot rw_insp.cap("avisos_quarto_tres", maior)

    # Abrir e fechar a exploração: os avisos esperam e voltam, os mesmos e na mesma ordem, e cada um é consumido uma vez.
    testcase fila_espera_na_exploracao_e_volta_intacta:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ HUD_TEMPO = 1.0
        $ im_local = "favor_galeria_balcao"
        $ im_mostrar_local({"poi": "favor_galeria_balcao"})
        run Jump("rw_fa_interior")
        pause until screen "im_interior"
        python hide:
            for fid in ("catalogo", "portfolio", "academia"):
                favor_iniciar(fid)
        run Hide("favor_aceito_aviso")
        pause until screen "hud_avisos"
        python hide:
            renpy._rw_fa_ids = [a["id"] for a in hud_fila.itens]
        assert eval len(renpy._rw_fa_ids) >= 3
        click id "favor_explorar_entrada"
        pause until screen "favor_explorar"
        assert eval hud_avisos_esperam()
        # Mais que a vida de um aviso (3,6 s): nada pode ter sido consumido por baixo da tela.
        pause 5.0
        assert eval [a["id"] for a in hud_fila.itens] == renpy._rw_fa_ids
        screenshot rw_insp.cap("avisos_pausados_na_exploracao", maior)
        keysym "K_ESCAPE"
        pause until not screen "favor_explorar"
        pause 0.4
        assert eval not hud_avisos_esperam()
        assert eval [a["id"] for a in hud_fila.itens] == renpy._rw_fa_ids
        screenshot rw_insp.cap("avisos_voltam_ao_sair", maior)
        pause until eval not hud_fila.itens timeout 30

    # As quatro telas pausam; mochila e contatos continuam pausando; o mapa segue com um aviso por vez.
    testcase telas_que_pausam_e_mapa_sem_regressao:
        python hide:
            favor_iniciar("catalogo")
            favor_iniciar("portfolio")
        run Hide("favor_aceito_aviso")
        pause until screen "hud_avisos"
        assert eval not hud_avisos_esperam()
        $ rw_fa_n = len(hud_fila.itens)
        run Show("interior_observar", evidencia="saude_ficha")
        pause 0.3
        assert eval hud_avisos_esperam()
        run Hide("interior_observar")
        run Show("quarto_objetos", alvo="notebook")
        pause 0.3
        assert eval hud_avisos_esperam()
        run Hide("quarto_objetos")
        run Show("inventory_screen")
        pause 0.3
        assert eval hud_avisos_esperam()
        run Hide("inventory_screen")
        run Show("contacts_screen")
        pause 0.3
        assert eval hud_avisos_esperam()
        run Hide("contacts_screen")
        pause 0.3
        assert eval not hud_avisos_esperam()
        assert eval len(hud_fila.itens) == rw_fa_n

    testcase mapa_mostra_um_aviso_por_vez:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        python hide:
            favor_iniciar("catalogo")
            favor_iniciar("portfolio")
        run Hide("favor_aceito_aviso")
        run Jump("rw_fa_mapa")
        pause until screen "im_mapa"
        pause until screen "hud_avisos"
        pause 1.2
        assert eval len(hud_visiveis()) == 1
        screenshot rw_insp.cap("avisos_mapa", maior)
