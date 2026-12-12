# "Objetos desta sala" e as portas das salas ficavam por cima do portal de vagas, do
# currículo e do convite: a lista de telas que os escondiam era fixa e não conhecia as
# modais novas. Aqui a regra é geral (qualquer tela modal sobre a sala) e conferida na
# partida real, nas salas de interior/favor e com telas modais sintéticas.
# Rodar pelo nome, um SDK por vez:
#   & "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test objetos_sala_modal --savedir "<pasta>"

screen rw_om_modal():
    modal True
    zorder 61
    frame:
        background Solid("#101820")
        xfill True
        yfill True
        text "Modal de teste"

screen rw_om_nao_modal():
    zorder 70
    text "Aviso sem modalidade" xpos 900 ypos 500

init python:
    def rw_om_botao():
        return renpy.get_widget("interior_exploracao_entrada", "interior_explorar_entrada")

    def rw_om_botao_favor():
        return renpy.get_widget("favor_objetos_entrada", "favor_explorar_entrada")

    def rw_om_portas():
        tela = renpy.get_screen("favor_portas_overlay")
        return [] if tela is None else [d for d, r, n in favor_portas(favor_sala_atual(), store.im_semana_atual)
                                         if renpy.get_widget("favor_portas_overlay", "favor_porta_" + d) is not None]

    def rw_om_estado():
        return (store.im_local, store.im_minutos, store.game_hour, store.game_minute, store.energia_semana,
                sorted(store.contacts), store.item_mochila, store.item_garrafinha, store.chosen_job,
                store.rw_fp_visitas)

    def rw_om_mostrar(nome):
        args = {"convite_resposta": {"rota": "saude"}, "portal_confirmacao": {"rota": "saude"}}.get(nome, {})
        renpy.show_screen(nome, **args)

    def rw_om_telas():
        return sorted(renpy.get_showing_tags("screens"))

# Partida real: currículo e portal sobre o quarto, como no jogo.
testsuite objetos_sala_portal_real:
    before testcase:
        python hide:
            renpy._rw_om_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            persistent.texto_maior = False
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_om_prefs
            del renpy._rw_om_prefs

    testcase botao_some_em_todo_o_portal_e_volta_ao_fechar:
        parameter maior = [False, True]
        # 0 = transições desligadas (cartão de texto); 2 = tela ilustrada do trajeto.
        parameter transicoes = [0, 2]
        $ persistent.texto_maior = maior
        $ _preferences.transitions = transicoes
        advance until screen "quarto_objetos"
        click id "quarto_pegar"
        advance until screen "quarto_objetos"
        click id "quarto_pegar"
        advance until screen "curriculo_inicial"
        assert eval rw_om_botao() is None
        type "Ana"
        click id "curriculo_genero_Outro"
        click id "curriculo_continuar"
        advance until screen "choice"
        click "Responder depois"
        advance until screen "portal_vagas"
        $ rw_om_antes = rw_portal_estado()
        $ rw_om_telas_antes = rw_om_telas()

        # 1) lista
        assert eval rw_om_botao() is None
        click pos (230, 175)
        assert not screen "interior_explorar"
        assert screen "portal_vagas"
        # 2) comparar
        click id "portal_comparar"
        assert eval rw_om_botao() is None
        click pos (230, 175)
        assert not screen "interior_explorar"
        click id "portal_comparar_voltar"
        # 3) detalhe
        click id "portal_detalhes_corporativo"
        assert eval rw_om_botao() is None
        click pos (230, 175)
        assert not screen "interior_explorar"
        # 4) confirmação sobre o portal
        click id "portal_candidatar"
        assert screen "portal_confirmacao"
        assert eval rw_om_botao() is None
        click pos (230, 175)
        assert not screen "interior_explorar"
        click id "portal_confirm_voltar"
        click id "portal_detalhe_voltar"
        assert eval rw_portal_estado() == rw_om_antes
        assert eval rw_om_telas() == rw_om_telas_antes

        # Candidata de verdade: convite e guia também suspendem a sala.
        click id ("portal_detalhes_corporativo")
        click id "portal_candidatar"
        click id "portal_confirmar"
        advance until screen "convite_resposta"
        assert eval rw_om_botao() is None
        click id "convite_continuar"
        advance until screen "tutorial_passo"
        assert eval rw_om_botao() is None
        click id "tutorial_pular"
        advance until eval item_garrafinha
        pause 0.5
        # Fechadas as modais, o botão da sala volta e abre a mesma sala.
        assert eval rw_om_botao() is not None
        click id "interior_explorar_entrada"
        pause until screen "interior_explorar"
        click id "interior_explorar_voltar"
        pause until not screen "interior_explorar"
        pause 0.3
        assert eval rw_om_botao() is not None
        assert eval chosen_job == "corporativo"

        # Trajeto inicial (cartão ou ilustração) também cobre a sala; a sala não volta por cima dele.
        advance until screen "im_transicao" timeout 60
        pause 0.3
        assert eval rw_om_botao() is None
        assert eval (renpy.get_displayable("im_transicao", "im_transicao_cartao") is not None) == (transicoes == 0)
        pause 0.4
        keysym "K_RETURN"
        pause until not screen "im_transicao"
        assert eval chosen_job == "corporativo"

# Salas de interior e de favor com telas modais sobre elas.
testsuite objetos_sala_modal_salas:
    before testcase:
        python hide:
            renpy._rw_om_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            persistent.texto_maior = False
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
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
        run Hide("rw_om_modal")
        run Hide("rw_om_nao_modal")
        run Hide("favor_aceito_aviso")
        run Hide("favor_concluido_aviso")
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_om_prefs
            del renpy._rw_om_prefs

    # Qualquer modal acima da sala suspende botão e portas; fechar restaura sem mexer no estado.
    testcase favor_suspende_botao_e_portas_sob_modal_qualquer:
        parameter z = [51, 60, 64, 66, 125, 300]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ im_local = "favor_galeria_balcao"
        $ im_mostrar_local({"poi": "favor_galeria_balcao"})
        run Jump("rw_fp_interior")
        pause until screen "favor_portas_overlay"
        pause 0.3
        assert eval rw_om_botao_favor() is not None
        assert eval len(rw_om_portas()) > 0
        $ rw_om_antes = rw_om_estado()
        $ rw_om_portas_antes = rw_om_portas()
        move pos (230, 150)
        run Show("rw_om_modal", _zorder=z)
        pause 0.3
        assert eval rw_om_botao_favor() is None
        assert eval rw_om_portas() == []
        # Cliques sobre o botão e sobre cada passagem não atravessam a modal.
        click pos (230, 150)
        assert not screen "favor_explorar"
        assert eval rw_om_estado() == rw_om_antes
        run Hide("rw_om_modal")
        pause 0.3
        assert eval rw_om_botao_favor() is not None
        assert eval rw_om_portas() == rw_om_portas_antes
        assert eval rw_om_estado() == rw_om_antes

    testcase favor_clique_nas_passagens_nao_atravessa_a_modal:
        $ im_local = "favor_galeria_balcao"
        $ im_mostrar_local({"poi": "favor_galeria_balcao"})
        run Jump("rw_fp_interior")
        pause until screen "favor_portas_overlay"
        pause 0.3
        $ rw_om_antes = rw_om_estado()
        $ rw_om_rects = [r for d, r, n in favor_portas("favor_galeria_balcao", 7)]
        run Show("rw_om_modal")
        pause 0.3
        click pos (rw_om_rects[0][0] + rw_om_rects[0][2] // 2, rw_om_rects[0][1] + rw_om_rects[0][3] // 2)
        assert eval rw_om_estado() == rw_om_antes
        run Hide("rw_om_modal")
        pause 0.3
        assert eval rw_om_estado() == rw_om_antes
        assert eval len(rw_om_portas()) > 0

    testcase tela_nao_modal_nao_suspende_a_sala:
        $ im_local = "favor_galeria_balcao"
        $ im_mostrar_local({"poi": "favor_galeria_balcao"})
        run Jump("rw_fp_interior")
        pause until screen "favor_portas_overlay"
        pause 0.3
        run Show("rw_om_nao_modal")
        pause 0.3
        assert eval rw_om_botao_favor() is not None
        assert eval len(rw_om_portas()) > 0
        run Hide("rw_om_nao_modal")

    testcase telas_reais_do_portal_suspendem_a_sala_de_interior:
        parameter tela = ["portal_vagas", "curriculo_inicial", "convite_resposta", "portal_confirmacao"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_exploracao_sala = "central"
        run Jump("rw_exploracao_fluxo_real")
        pause until screen "im_interior"
        pause 0.3
        assert eval rw_om_botao() is not None
        $ rw_om_antes = rw_om_estado()
        move pos (230, 150)
        run Function(rw_om_mostrar, tela)
        pause 0.3
        assert eval rw_om_botao() is None
        run Hide(tela)
        pause 0.3
        assert eval rw_om_botao() is not None
        assert eval rw_om_estado() == rw_om_antes

    testcase preferencias_e_ajuda_suspendem_a_sala:
        parameter menu = ["preferences", "help"]
        $ rw_exploracao_sala = "central"
        run Jump("rw_exploracao_fluxo_real")
        pause until screen "im_interior"
        pause 0.3
        $ rw_om_antes = rw_om_estado()
        run ShowMenu(menu)
        pause 0.5
        assert eval rw_om_botao() is None
        keysym "K_ESCAPE"
        pause until screen "im_interior"
        pause 0.5
        assert eval rw_om_botao() is not None
        assert eval rw_om_estado() == rw_om_antes
