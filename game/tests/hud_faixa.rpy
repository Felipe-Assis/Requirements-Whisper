# HUD superior e avisos temporários (game/scripts/mechanics/hud_faixa.rpy).
# Capturas vão para fora do repositório (rw_insp.cap, RW_INSPECAO_DIR).
#   $env:RW_INSPECAO_DIR = "X:/dev-tmp/requirements-whisper/hud"
#   & "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test hud_faixa --savedir "X:/dev-tmp/requirements-whisper/hud/saves" --overwrite-screenshots

label rw_hud_cena:
    scene bg escritorio_interior_manha
    show developer_requirements neutral at center_zoom
    "Primeira fala para observar a faixa superior."
    "Segunda fala: um item real entra na mochila."
    "Terceira fala: amizade e mais itens ao mesmo tempo."
    "Quarta fala: uma conquista obtida nesta partida."
    "Quinta fala: fim da cena de teste."
    return


init python:
    def rw_salvo_e_conquista():
        """As caixas (x, y, largura, altura) de "Jogo salvo" e da coluna de avisos, como estão na tela."""
        def caixa(tela, ident):
            alvo = renpy.get_widget(tela, ident)
            def procura(r, x, y):
                if alvo in r.render_of:
                    return (x, y, r.width, r.height)
                for filho, dx, dy, _foco, _principal in r.children:
                    if isinstance(filho, renpy.display.render.Render):
                        achado = procura(filho, x + dx, y + dy)
                        if achado:
                            return achado
            return procura(renpy.display.render.screen_render, 0, 0)
        return caixa("autosave_feedback", "autosave_feedback_caixa"), caixa("hud_avisos", "hud_avisos_coluna")

    def rw_caixas_separadas():
        a, b = rw_salvo_e_conquista()
        assert a and b, (a, b)
        assert a[1] >= 0 and a[1] + a[3] <= config.screen_height, a
        assert a[0] >= b[0] + b[2] or b[0] >= a[0] + a[2] or a[1] >= b[1] + b[3] or b[1] >= a[1] + a[3], (a, b)
        return True


testsuite hud_faixa:
    before testcase:
        python hide:
            renpy._rw_hud_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.transitions, _preferences.text_cps, persistent.im_pular)
            persistent.im_pular = False
            _preferences.text_cps = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        python:
            chosen_job = "saude"
            player_name = "Ana"
            inventory_enabled = True
            item_notebook = True
            item_celular = True
            energia_mostrar = True
            show_clock = True
            renpy.show_screen("inventory_button")

    after testcase:
        run Hide("notebook_registros")
        python hide:
            hud_avisos_limpar()
            persistent.texto_maior, persistent.vida_movimento, _preferences.transitions, _preferences.text_cps, persistent.im_pular = renpy._rw_hud_prefs
            del renpy._rw_hud_prefs

    testcase faixa_no_dialogo_e_no_mapa:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_hud_cena")
        pause until "Primeira fala"
        pause 0.4
        assert eval hud_local_dados() is None
        screenshot rw_insp.cap("hud_dialogo", maior)
        # Mensagens novas: o chip conta as não lidas e abre o notebook.
        $ rw_novas = hud_mensagens_novas()
        click id "mundo_notebook"
        pause until screen "notebook_registros"
        assert eval hud_mensagens_novas() == rw_novas
        keysym "K_ESCAPE"
        pause 0.2
        click id "hud_mochila"
        pause until screen "inventory_screen"
        keysym "K_ESCAPE"
        pause 0.2
        # Bandejão com Bia: mesmo percurso do teste de intermissões (rota Startup).
        $ chosen_job = "startup"
        run Call("im_intermissao", 2)
        pause until screen "im_abertura_cartao"
        click id "im_abrir_mapa"
        advance until screen "im_mapa"
        pause 0.5
        # No mapa a barra própria informa o local; o chip só volta no interior.
        assert eval hud_local_dados() is None
        screenshot rw_insp.cap("hud_mapa", maior)

    testcase faixa_no_interior:
        $ persistent.texto_maior = False
        $ chosen_job = "startup"
        run Call("im_intermissao", 2)
        pause until screen "im_abertura_cartao"
        click id "im_abrir_mapa"
        advance until screen "im_mapa"
        $ _preferences.transitions = 0
        click "Bandejão da universidade"
        pause until "Conversar com Bia" timeout 5
        click "Conversar com Bia"
        # A chegada pode abrir primeiro a fachada com botão Continuar.
        advance until screen "say" timeout 10
        pause 0.4
        # Conversa no tempo livre: o chip mostra onde a cena acontece.
        assert eval hud_local_dados() is not None
        screenshot rw_insp.cap("hud_local_em_conversa")
        advance until screen "choice" timeout 30
        pause 0.5
        click "E funciona?"
        advance until screen "im_interior" timeout 30
        pause 0.5
        # O interior já mostra o nome da sala no próprio cabeçalho.
        assert eval hud_local_dados() is None
        screenshot rw_insp.cap("hud_interior")
        $ persistent.texto_maior = True
        pause 0.5
        screenshot rw_insp.cap("hud_interior", True)

    testcase item_voa_ate_a_mochila:
        parameter movimento = [True, False]
        $ persistent.vida_movimento = movimento
        $ _preferences.transitions = 2
        $ persistent.texto_maior = False
        $ item_garrafinha = False
        run Jump("rw_hud_cena")
        pause until "Primeira fala"
        screenshot rw_insp.cap("hud_item_antes" + ("" if movimento else "_sem_movimento"))
        $ rw_estado = (item_garrafinha, inventario[:])
        # Câmera lenta só para as capturas (cada screenshot leva ~0,5 s).
        $ HUD_TEMPO = 6.0
        run Function(add_to_inventory, "garrafinha")
        pause 1.6
        assert screen "hud_avisos"
        assert eval item_garrafinha and len(hud_fila.itens) == 1
        screenshot rw_insp.cap("hud_item_durante_destaque" + ("" if movimento else "_sem_movimento"))
        pause 3.2
        screenshot rw_insp.cap("hud_item_durante_voo" + ("" if movimento else "_sem_movimento"))
        pause 2.6
        screenshot rw_insp.cap("hud_item_chegada_pulso" + ("" if movimento else "_sem_movimento"))
        pause 1.6
        screenshot rw_insp.cap("hud_item_depois" + ("" if movimento else "_sem_movimento"))
        $ HUD_TEMPO = 1.0
        # Receber de novo o mesmo item não cria outro aviso nem outra cópia.
        run Function(add_to_inventory, "garrafinha")
        pause 0.1
        assert eval sum(1 for a in hud_fila.itens if a.get("nome") == "Garrafinha") <= 1
        pause until not screen "hud_avisos" timeout 40

    testcase amizade_favor_e_fila:
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ persistent.texto_maior = False
        $ item_caneta = False
        run Jump("rw_hud_cena")
        pause until "Primeira fala"
        $ rw_amizade = get_friendship_point("developer_requirements")
        run Function(add_friendship_point, "developer_requirements", 1)
        pause 0.4
        assert eval get_friendship_point("developer_requirements") == min(10, rw_amizade + 1)
        screenshot rw_insp.cap("hud_amizade")
        run Function(favor_aceitar, "mostra")
        pause until not screen "favor_aceito_aviso" timeout 8
        run Function(favor_entregar, "mostra", "passe_colaborador")
        run Function(add_to_inventory, "caneta")
        run Function(add_friendship_point, "developer_test", 0.5)
        pause 0.7
        # Fila curta: no máximo três avisos ao mesmo tempo.
        assert eval len(hud_visiveis()) <= HUD_VISIVEIS
        screenshot rw_insp.cap("hud_fila_simultanea")
        pause until not screen "hud_avisos" timeout 10
        # Abrir a mochila não entrega o passe outra vez.
        $ rw_itens = dict(favores_itens)
        run ShowMenu("inventory_screen")
        pause until screen "inventory_screen"
        keysym "K_ESCAPE"
        pause 0.2
        assert eval favores_itens == rw_itens and not hud_fila.itens

    testcase conquista_splash_e_biblioteca:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_hud_cena")
        pause until "Primeira fala"
        assert eval hud_conquistas_vistas is not None
        $ inventario.append("medalha_estudioso")
        $ agenda_semana_atual = 3
        $ [contacts.add(c) for c in ("developer_requirements", "developer_test", "developer_ai", "developer_quality")]
        $ joice_conhecida = True
        advance until "Segunda fala"
        pause 0.3
        assert screen "hud_avisos"
        assert eval {"conq_medalha_estudioso", "marco_semana_3", "marco_pessoas_5"} <= hud_conquistas_vistas
        screenshot rw_insp.cap("hud_conquista_splash", maior)
        # Uma capa por conquista, mesmo com várias interações seguidas.
        assert eval sorted(a.get("conquista_id") for a in hud_fila.itens if a["tipo"] == "conquista") == sorted(set(a.get("conquista_id") for a in hud_fila.itens if a["tipo"] == "conquista"))
        $ rw_vistas = set(hud_conquistas_vistas)
        $ rw_ultimo_id = hud_fila.seq
        advance until "Terceira fala"
        # Já vistas não se repetem, nem depois de abrir e fechar um menu.
        assert eval hud_conquistas_vistas == rw_vistas
        run ShowMenu("inventory_screen")
        pause until screen "inventory_screen"
        keysym "K_ESCAPE"
        pause 0.3
        click pos (960, 900)
        pause until "Quarta fala"
        assert eval hud_conquistas_vistas == rw_vistas and not [a for a in hud_fila.itens if a["tipo"] == "conquista" and a["id"] > rw_ultimo_id]
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_conquistas"
        pause until "Conquistas desta partida"
        pause 0.3
        screenshot rw_insp.cap("hud_conquistas_biblioteca", maior)
        assert eval [s[0] for s in conquistas_biblioteca()][-1] == "Marcos da partida"
        keysym "K_ESCAPE"


label rw_hud_escolha:
    scene bg escritorio_interior_manha
    show developer_requirements neutral at center_zoom
    "Antes da escolha."
    menu:
        "Primeira opção":
            pass
        "Segunda opção":
            pass
    "Depois da escolha."
    return


testsuite hud_faixa_colisoes:
    before testcase:
        python hide:
            renpy._rw_hudc_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.transitions, _preferences.text_cps, persistent.im_pular)
            persistent.im_pular = False
            _preferences.text_cps = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        python:
            chosen_job = "saude"
            player_name = "Ana"
            inventory_enabled = True
            item_notebook = True
            item_celular = True
            energia_mostrar = True
            show_clock = True
            renpy.show_screen("inventory_button")

    after testcase:
        python hide:
            hud_avisos_limpar()
            persistent.texto_maior, persistent.vida_movimento, _preferences.transitions, _preferences.text_cps, persistent.im_pular = renpy._rw_hudc_prefs
            del renpy._rw_hudc_prefs

    testcase simultaneos_no_dialogo:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ item_caneta = False
        run Jump("rw_hud_cena")
        pause until "Primeira fala"
        # Item, amizade, favor aceito, mensagem padrão e conquista no mesmo instante.
        run Function(add_to_inventory, "caneta")
        run Function(add_friendship_point, "developer_requirements", 1)
        run Function(favor_aceitar, "prova")
        run Function(renpy.notify, "Anotado no notebook: teste de colisão")
        $ inventario.append("medalha_estudioso")
        advance until "Segunda fala"
        pause 1.2
        assert not screen "favor_aceito_aviso"
        assert not screen "notify"
        assert eval len(hud_visiveis()) <= HUD_VISIVEIS and len(hud_fila.itens) >= 4
        screenshot rw_insp.cap("hud_simultaneos", maior)
        # Os pendentes aparecem conforme os primeiros saem; nada é descartado.
        pause until eval len(hud_fila.itens) <= 2 timeout 20
        screenshot rw_insp.cap("hud_simultaneos_depois", maior)
        pause until not screen "hud_avisos" timeout 25

    # Com transições ligadas ainda há uma transição em curso quando a fala aparece; o clique só a encerra e o
    # diálogo não avança (observado: `choice` não chega). Este caso mede o HUD, não a transição: fixa
    # transitions=0 (o `after testcase` da suíte devolve o valor original).
    testcase escolha_esconde_avisos:
        $ renpy._rw_hudc_transicoes_original = _preferences.transitions
        $ _preferences.transitions = 0
        $ persistent.texto_maior = False
        run Jump("rw_hud_escolha")
        pause until "Antes da escolha."
        run Function(add_friendship_point, "developer_requirements", 1)
        run Function(renpy.notify, "Aviso durante a escolha")
        click pos (960, 900)
        pause until screen "choice"
        pause 0.4
        assert eval len(hud_fila.itens) == 2
        screenshot rw_insp.cap("hud_escolha_sem_avisos")
        click "Primeira opção"
        pause until "Depois da escolha."
        pause 0.4
        # Retomam depois da escolha, sem duplicar.
        assert eval len(hud_fila.itens) == 2
        screenshot rw_insp.cap("hud_escolha_depois")

    # O caso anterior mudou as transições; o `after testcase` precisa tê-las devolvido.
    testcase preferencias_de_transicao_voltam_depois_da_escolha:
        assert eval _preferences.transitions == getattr(renpy, "_rw_hudc_transicoes_original", _preferences.transitions)
        assert eval persistent.texto_maior == renpy._rw_hudc_prefs[0]

    testcase avisos_no_mapa:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        run Call("im_intermissao", 2)
        pause until screen "im_abertura_cartao"
        click id "im_abrir_mapa"
        advance until screen "im_mapa"
        run Function(add_friendship_point, "st_estudante", 1)
        run Function(renpy.notify, "Novo no mapa: lugar de teste")
        pause 0.8
        assert not screen "notify"
        assert eval len(hud_visiveis()) == 1
        screenshot rw_insp.cap("hud_mapa_avisos", maior)

    # No mapa, a conquista e o "Jogo salvo" que ela provoca caíam no mesmo canto. O mapa só abre sem fala.
    testcase jogo_salvo_nao_cobre_a_conquista:
        parameter maior = [False, True]
        parameter caso = [(True, False), (False, True), (False, False)]
        $ no_mapa, fala = caso
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        if eval no_mapa:
            run Call("im_intermissao", 2)
            pause until screen "im_abertura_cartao"
            click id "im_abrir_mapa"
            advance until screen "im_mapa"
        else:
            run Jump("rw_hud_cena")
            pause until "Primeira fala"
        $ hud_avisos_limpar()
        if eval not fala and not no_mapa:
            run Hide("say")
        run Function(hud_avisar, {"tipo": "conquista", "titulo": "Marco", "nome": "Metade do caminho à vista", "cor": "#6b5a86", "icone": None})
        run Show("autosave_feedback")
        pause 0.5
        assert eval bool(renpy.get_screen("say")) == fala
        # Antes da captura: gravar a imagem pode passar dos 1,8 s do aviso.
        assert eval rw_caixas_separadas()
        screenshot rw_insp.cap("hud_salvo_conquista_%s_%s" % ("mapa" if no_mapa else "cena", "fala" if fala else "livre"), maior)
        run Hide("say")
        run Hide("autosave_feedback")

    testcase avisos_no_mapa_com_painel:
        $ persistent.texto_maior = False
        $ chosen_job = "startup"
        run Call("im_intermissao", 2)
        pause until screen "im_abertura_cartao"
        click id "im_abrir_mapa"
        advance until screen "im_mapa"
        click "Bandejão da universidade"
        pause 0.4
        run Function(add_friendship_point, "st_estudante", 1)
        run Function(renpy.notify, "Novo no mapa: lugar de teste")
        pause 0.8
        assert eval len(hud_visiveis()) == 1
        screenshot rw_insp.cap("hud_mapa_avisos_painel")

    testcase mochila_pausa_fila_e_reconhece_itens_de_favores:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_hud_cena")
        pause until "Primeira fala"
        python:
            for item_id in ITENS_ORDER:
                setattr(store, "item_" + item_id, False)
            favor_iniciar("voluntariado")
            favor_entregar("voluntariado", "pontes_caderno")
            rw_mochila_fila = len(hud_fila.itens)
        assert eval rw_mochila_fila > 0 and len(favores_mochila_dados()) == 1
        run Show("inventory_screen")
        pause 7.0
        assert eval len(hud_fila.itens) == rw_mochila_fila
        assert eval renpy.get_displayable("inventory_screen", "inventory_vazia") is None
        screenshot rw_insp.cap("hud_mochila_sem_colisao", maior)
        click id "inventory_fechar"
        pause until not screen "hud_avisos" timeout 20

    testcase energia_e_contato:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ contacts.discard("developer_ai")
        $ contato_developer_ai = False
        run Jump("rw_hud_cena")
        pause until "Primeira fala"
        $ energia_semana = 8
        run Function(energia_gastar, 1, "Mentoria longa depois de um dia inteiro de reuniões no escritório")
        run Function(add_contact, "developer_ai")
        pause 0.6
        assert not screen "notify"
        assert eval energia_semana == 7
        assert eval contato_developer_ai
        assert eval [a["tipo"] for a in hud_fila.itens] == ["energia", "contato"]
        screenshot rw_insp.cap("hud_energia_contato", maior)
        run Function(add_friendship_point, "developer_ai", 1)
        pause 0.6
        screenshot rw_insp.cap("hud_amizade_verde", maior)
        run ShowMenu("contacts_screen")
        pause 0.6
        screenshot rw_insp.cap("hud_contatos_coracao", maior)
        keysym "K_ESCAPE"
