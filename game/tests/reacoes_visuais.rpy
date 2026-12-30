
init python:
    def rw_vn_estado():
        return (store.game_hour, store.game_minute, store.energia_semana,
            dict(store.aprendizagem), list(store.inventario),
            tuple(get_friendship_point(cid) for cid in
                ("developer_requirements", "developer_quality", "st_mentora", "st_qualidade", "co_mentora", "co_qualidade")))

    def rw_vn_preparar(rota):
        store.chosen_job = rota
        set_time(14, 0)
        renpy.hide_screen("quarto_ambiente")
        renpy.scene()
        fundo = {"saude": "escritorio_interior_tarde", "startup": "startup_coworking_manha",
                 "corporativo": "compasso_escritorio_tarde"}[rota]
        renpy.show("bg " + fundo)
        pares = {"saude": ("developer_requirements thinking", "developer_quality thinking"),
                 "startup": ("st_mentora thinking", "st_qualidade thinking"),
                 "corporativo": ("co_mentora neutral", "co_qualidade serious")}
        config.show(pares[rota][0], at_list=[compasso_posicao(left_zoom)])
        config.show(pares[rota][1], at_list=[compasso_posicao(right_zoom)])
        return tuple(nome.split()[0] for nome in pares[rota])

    def rw_vn_tamanho_preservado(tags):
        for tag in tags:
            limites = renpy.get_image_bounds(tag)
            minimo = 700 if tag.startswith("co_") else 800
            if limites is None or not minimo <= limites[3] <= 1000:
                return False
        return True

label rw_vn_teste:
    call expression "vn_reacao_" + rw_vn_rota
    "Fim do teste de reação."
    return

testsuite reacoes_visuais:
    before testcase:
        python hide:
            renpy._rw_vn_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_vn_prefs
            del renpy._rw_vn_prefs

    testcase folha_aparece_e_sai_sem_mudar_estado:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ _preferences.transitions = 0 if maior else 2
        $ rw_vn_rota = rota
        $ rw_vn_tags = rw_vn_preparar(rota)
        $ rw_vn_antes = rw_vn_estado()
        run Jump("rw_vn_teste")
        advance until screen "vn_folha"
        assert screen "vn_sinal_releitura"
        assert eval renpy.get_widget("vn_folha", "vn_folha_corpo") is not None
        assert eval rw_vn_tamanho_preservado(rw_vn_tags)
        assert eval rw_vn_estado() == rw_vn_antes
        advance until "Fim do teste de reação."
        assert not screen "vn_folha"
        assert not screen "vn_sinal_releitura"
        assert eval rw_vn_tamanho_preservado(rw_vn_tags)
        assert eval rw_vn_estado() == rw_vn_antes

testsuite inspecao_reacoes_visuais:
    enabled False
    before testcase:
        python hide:
            renpy._rw_vn_insp_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_vn_insp_prefs
            del renpy._rw_vn_insp_prefs

    testcase documento_e_reacao:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_vn_rota = rota
        $ rw_vn_tags = rw_vn_preparar(rota)
        run Jump("rw_vn_teste")
        advance until screen "vn_folha"
        assert screen "vn_sinal_releitura"
        assert eval rw_vn_tamanho_preservado(rw_vn_tags)
        pause 0.3
        screenshot rw_insp.cap("reacao_" + rota, maior)

# ---------------------------------------------------------------------------
# Emotes (E7): exibição/remoção sem estado, âncora, preferências e ciclo de vida.
# ---------------------------------------------------------------------------
init python:
    RW_EMOTE_TERCEIRO = {"saude": "developer_ai thinking", "startup": "st_mobile neutral",
                         "corporativo": "co_legado neutral"}

    def rw_emote_preparar(rota, tres=False):
        tags = rw_vn_preparar(rota)
        if tres:
            config.show(RW_EMOTE_TERCEIRO[rota], at_list=[center_zoom])
            tags = tags + (RW_EMOTE_TERCEIRO[rota].split()[0],)
        return tags

    def rw_emote_caixas():
        caixas = []
        for item in vn_emote_ativos():
            p = vn_emote_lugar(item["tag"], item["tipo"])
            assert p is not None, (item["tag"], item["tipo"], renpy.get_filename_line())
            caixas.append((item["tag"],) + p.caixa)
        return caixas

    def rw_emote_caixas_validas(caixas):
        topo = VN_EMOTES_CONF["margem_lateral"]
        for i, (tag, x0, y0, x1, y1) in enumerate(caixas):
            if x0 < 0 or x1 > config.screen_width or y0 < topo - 1:
                return False
            if x1 > config.screen_width - 200 and y0 < VN_EMOTES_CONF["margem_topo"] - 1:
                return False
            a, b, c, d = vn_emote_cabeca(tag)
            if _vn_sinais.cruza((x0, y0, x1, y1), (a+.1*(c-a), b+.275*(c-a), c-.1*(c-a), d)):
                return False
            for outro in caixas[i + 1:]:
                if not (x1 <= outro[1] or outro[3] <= x0 or y1 <= outro[2] or outro[4] <= y0):
                    return False
            # O sinal não pousa sobre a cabeça de outra pessoa em cena.
            for vizinho in renpy.get_showing_tags("master"):
                if vizinho == tag or vizinho not in VN_EMOTES_CABECAS:
                    continue
                c = vn_emote_cabeca(vizinho)
                if c and not (x1 <= c[0] or c[2] <= x0 or y1 <= c[1] or c[3] <= y0):
                    return False
        return True

init python:
    def rw_emote_joice_caneta():
        store.chosen_job = "saude"
        joice_apresentar()
        store.im_semana_atual = 1
        store.im_bloco_atual = "principal"
        store.im_local = joice_local(1)
        store.joice_encontros = {}
        store.caneta_emprestada_para = "joice"
        store.item_caneta = False
        renpy.hide_screen("quarto_ambiente")
        renpy.scene()
        renpy.show("bg campus_patio_dia") if renpy.has_image("bg campus_patio_dia") else renpy.show("bg escritorio_interior_tarde")

label rw_emote_convivencia(cid, rotulo):
    $ convivencia_mostrar(cid)
    call expression rotulo
    return

# N2: a pessoa de favor_pessoa precisa vir do que está em cena, também
# depois de load ou rollback que atravesse a troca de pessoa.
label rw_emote_n2:
    $ favor_historia_pessoa("helena", "neutral")
    "Helena chega."
    $ vn_emote_mostrar("favor_helena", "exclamacao")
    "Helena reage."
    $ favor_historia_pessoa("malu", "neutral")
    "Malu chega."
    return

label rw_emote_favor:
    $ favor_historia_pessoa("helena", "neutral")
    $ vn_emote_mostrar("favor_helena", "exclamacao")
    "Favor com pessoa genérica."
    $ favor_historia_pessoa("malu", "retorno_neutral")
    $ vn_emote_mostrar("favor_malu", "gota")
    "Malu sentada no banco."
    $ vn_emote_mostrar("favor_helena", "interrogacao")
    "Helena já saiu de cena."
    return

label rw_emote_camera_teste:
    "Sem câmera."
    $ vn_emote_mostrar(rw_emote_alvos[0], "exclamacao")
    "Sem câmera, com emote."
    "Pausa sem emote."
    $ vn_emote_mostrar(rw_emote_alvos[0], "exclamacao")
    "Sem câmera, segundo emote."
    $ cam_foco(0.3, z=1.2, t=0)
    "Com câmera."
    $ vn_emote_mostrar(rw_emote_alvos[0], "exclamacao")
    "Com câmera, com emote."
    $ cam_reset(0)
    "Fim do teste de câmera."
    return

label rw_emote_teste:
    $ vn_emote_mostrar(rw_emote_alvos[0], "exclamacao")
    "Emote na fala."
    "Fala seguinte."
    $ vn_emote_mostrar(rw_emote_alvos[0], "interrogacao")
    $ vn_emote_mostrar(rw_emote_alvos[1], "pensamento")
    if len(rw_emote_alvos) > 2:
        $ vn_emote_mostrar(rw_emote_alvos[2], "pensamento")
    "Três reações."
    "Reação registrada."
    "Fim do teste de emote."
    return

testsuite emotes_personagens:
    before testcase:
        python hide:
            renpy._rw_em_prefs = (persistent.texto_maior, persistent.vida_movimento, persistent.vn_emotes,
                                  _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            persistent.vn_emotes = True
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            (persistent.texto_maior, persistent.vida_movimento, persistent.vn_emotes,
             _preferences.text_cps, _preferences.transitions) = renpy._rw_em_prefs
            del renpy._rw_em_prefs

    testcase aparece_na_fala_e_some_sem_mudar_estado:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_emote_alvos = rw_emote_preparar(rota, tres=True)
        $ rw_vn_antes = rw_vn_estado()
        run Jump("rw_emote_teste")
        pause until "Emote na fala."
        assert eval [i["tipo"] for i in vn_emote_ativos()] == ["exclamacao"]
        assert eval rw_emote_caixas_validas(rw_emote_caixas())
        assert eval rw_vn_estado() == rw_vn_antes
        advance until "Fala seguinte."
        assert eval vn_emote_ativos() == []
        advance until "Três reações."
        assert eval len(vn_emote_ativos()) == 3
        assert eval rw_emote_caixas_validas(rw_emote_caixas())
        advance until "Fim do teste de emote."
        assert eval vn_emote_ativos() == []
        assert eval rw_vn_estado() == rw_vn_antes

    testcase ancora_acompanha_posicao_e_zoom:
        $ rw_emote_alvos = rw_emote_preparar("saude")
        run Jump("rw_emote_teste")
        pause until "Emote na fala."
        $ rw_emote_p1 = vn_emote_ancora(rw_emote_alvos[0])
        $ config.show("developer_requirements thinking", at_list=[center_zoom])
        pause .2
        $ rw_emote_p2 = vn_emote_ancora(rw_emote_alvos[0])
        assert eval rw_emote_p1[0] < rw_emote_p2[0]
        $ config.show("developer_requirements thinking", at_list=[Transform(xalign=.5, yalign=1.0, zoom=.45)])
        pause .2
        $ rw_emote_p3 = vn_emote_ancora(rw_emote_alvos[0])
        # Sprite menor: cabeça mais baixa, emote acompanha.
        assert eval rw_emote_p3[1] > rw_emote_p2[1]
        assert eval rw_emote_caixas_validas(rw_emote_caixas())

    testcase sem_alvo_desativado_e_tipo_desconhecido_nao_mostram:
        $ rw_emote_alvos = rw_emote_preparar("saude")
        assert eval vn_emote_mostrar("joice", "exclamacao") is False
        assert eval vn_emote_mostrar(rw_emote_alvos[0], "tipo_que_nao_existe") is False
        $ persistent.vn_emotes = False
        assert eval vn_emote_mostrar(rw_emote_alvos[0], "exclamacao") is False
        $ persistent.vn_emotes = True
        run Jump("rw_emote_teste")
        pause until "Emote na fala."
        $ persistent.vn_emotes = False
        assert eval vn_emote_ativos() == []
        $ persistent.vn_emotes = True
        $ renpy.hide(rw_emote_alvos[0])
        assert eval vn_emote_ativos() == []

    testcase modal_load_e_rollback_removem_skip_nao_anima:
        $ rw_emote_alvos = rw_emote_preparar("startup")
        run Jump("rw_emote_teste")
        pause until "Emote na fala."
        assert eval len(vn_emote_ativos()) == 1
        run Show("inventory_screen")
        pause .1
        assert eval vn_emote_ativos() == []
        run Hide("inventory_screen")
        pause .1
        $ config.skipping = "fast"
        assert eval len(vn_emote_ativos()) == 1 and not _vn_emote_movimento()
        $ config.skipping = None
        run Function(_vn_emote_apos_carregar)
        assert eval vn_emote_ativos() == []
        advance until "Três reações."
        assert eval len(vn_emote_ativos()) == 2
        advance until "Reação registrada."
        keysym "rollback"
        pause until "Três reações."
        pause .1
        assert eval vn_emote_ativos() == []

    testcase save_load_real_nao_reapresenta_sinal:
        $ rw_emote_alvos = rw_emote_preparar("saude")
        $ VN_EMOTES_CENAS.append({"source": "game/tests/reacoes_visuais.rpy:0", "character": rw_emote_alvos[1], "text": "Reação registrada.", "emote": "lampada", "reason": "teste"})
        run Jump("rw_emote_teste")
        advance until "Reação registrada."
        assert eval len(vn_emote_ativos()) == 1
        run FileSave("rw_emote_save", confirm=False)
        pause 0.3
        advance until "Fim do teste de emote."
        run FileLoad("rw_emote_save", confirm=False)
        pause until "Reação registrada."
        pause 0.2
        assert eval vn_emote_ativos() == []
        $ VN_EMOTES_CENAS.pop()

    testcase movimento_reduzido_usa_sinal_estatico:
        $ persistent.vida_movimento = False
        $ rw_emote_alvos = rw_emote_preparar("corporativo")
        run Jump("rw_emote_teste")
        pause until "Emote na fala."
        assert eval len(vn_emote_ativos()) == 1
        assert eval not _vn_emote_movimento()
        # O item desenhado recebeu o transform estático, não a entrada animada.
        assert eval [i.get("animado") for i in vn_emote_ativos()] == [False]

    testcase camera_real_leva_sinal_e_personagem_juntos:
        # Uso real: cam_foco num statement do roteiro, antes da fala seguinte
        # (chamá-la pelo teste no meio da interação não recompõe a cena).
        # A prova em pixels de tela está em tools/emotes_camera_evidencia.py.
        $ persistent.vida_movimento = False
        $ rw_emote_alvos = rw_emote_preparar("saude")
        $ config.show("developer_requirements thinking", at_list=[left_zoom])
        $ persistent.vida_movimento = True
        run Jump("rw_emote_camera_teste")
        advance until "Sem câmera, com emote."
        $ rw_emote_sem_camera = rw_emote_caixas()
        assert eval len(rw_emote_sem_camera) == 1 and rw_emote_caixas_validas(rw_emote_sem_camera)
        assert eval not cam_ativo and not renpy.game.context().scene_lists.camera_list["master"][1]
        advance until "Com câmera, com emote."
        assert eval cam_ativo and len(renpy.game.context().scene_lists.camera_list["master"][1]) == 1
        # Tela na camada master: a mesma câmera transforma sprite e sinal.
        assert eval renpy.get_screen("vn_emotes", layer="master") is not None
        assert eval renpy.get_screen("vn_emotes", layer="screens") is None
        assert eval [i["tipo"] for i in vn_emote_ativos()] == ["exclamacao"]
        # O sinal pode trocar de lado para caber. Projetar a caixa em torno
        # do foco de cam_aproxima sem recorrer ao cálculo de limites do sinal.
        $ rw_emote_caixa = rw_emote_caixas()[0]
        assert eval rw_emote_caixa[0] == rw_emote_alvos[0] and rw_emote_caixas_validas([rw_emote_caixa])
        python hide:
            tag, a, b, c, d = rw_emote_caixa
            x, y, x1, y1 = vn_emote_cabeca(tag)
            assert max(a-x1, x-c, b-y1, y-d) <= (x1-x)*.13
            fx, fy = .3*config.screen_width, .35*config.screen_height
            assert 0 <= fx+(a-fx)*1.2 < fx+(c-fx)*1.2 <= config.screen_width
            assert 0 <= fy+(b-fy)*1.2 < fy+(d-fy)*1.2 <= config.screen_height-altura_caixa_fala(texto_maior_ativo())
        advance until "Fim do teste de câmera."
        assert eval not cam_ativo

    testcase avisos_da_hud_nao_cobrem_o_sinal:
        $ rw_emote_alvos = rw_emote_preparar("saude")
        $ config.show("developer_requirements thinking", at_list=[left_zoom])
        $ add_contact("developer_ai")
        $ add_contact("developer_security")
        run Jump("rw_emote_teste")
        pause until "Emote na fala."
        assert eval len(_vn_emote_obstaculos()) >= 1
        $ rw_emote_hud = _vn_emote_obstaculos()[-1]
        $ rw_emote_p = vn_emote_lugar(rw_emote_alvos[0], "exclamacao")
        # Ou fica fora da coluna de avisos, ou espera oculto (nunca sob a HUD).
        assert eval rw_emote_p is None or not _vn_sinais.cruza(rw_emote_p.caixa, rw_emote_hud)
        # Sem avisos, volta a aparecer junto da cabeça.
        $ hud_avisos_limpar()
        pause .2
        assert eval vn_emote_ancora(rw_emote_alvos[0]) is not None

    testcase registro_editorial_por_fala:
        $ rw_emote_alvos = rw_emote_preparar("saude")
        $ VN_EMOTES_CENAS.append({"source": "game/tests/reacoes_visuais.rpy:0", "character": rw_emote_alvos[1], "text": "Reação registrada.", "emote": "lampada", "reason": "teste"})
        run Jump("rw_emote_teste")
        advance until "Reação registrada."
        assert eval [(i["tag"], i["tipo"]) for i in vn_emote_ativos()] == [(rw_emote_alvos[1], "lampada")]
        advance until "Fim do teste de emote."
        assert eval vn_emote_ativos() == []
        $ VN_EMOTES_CENAS.pop()

    testcase momento_registrado_nas_reacoes_das_tres_rotas:
        parameter rota = ["saude", "startup", "corporativo"]
        $ rw_vn_rota = rota
        $ rw_vn_tags = rw_vn_preparar(rota)
        $ rw_emote_esperado = {"saude": ("developer_quality", "lampada"), "startup": ("st_mentora", "pensamento"), "corporativo": ("co_qualidade", "lampada")}[rota]
        $ rw_vn_antes = rw_vn_estado()
        run Jump("rw_vn_teste")
        advance until screen "vn_folha"
        pause .1
        assert eval [(i["tag"], i["tipo"]) for i in vn_emote_ativos()] == [rw_emote_esperado]
        assert eval rw_emote_caixas_validas(rw_emote_caixas())
        # Não pousa sobre o sinal de releitura do documento.
        $ rw_emote_cx = rw_emote_caixas()[0]
        assert eval rw_emote_cx[3] <= 1392 or rw_emote_cx[1] >= 1492 or rw_emote_cx[4] <= 137 or rw_emote_cx[2] >= 201
        assert eval rw_vn_estado() == rw_vn_antes
        advance until "Fim do teste de reação."
        assert eval vn_emote_ativos() == []

    testcase caneta_de_joice_no_encontro_real:
        $ rw_emote_joice_caneta()
        run Jump("joice_encontro")
        advance until "Ah, antes que eu esqueça: sua caneta" timeout 20
        pause .1
        assert eval [(i["tag"], i["tipo"]) for i in vn_emote_ativos()] == [("joice", "pensamento")]
        assert eval rw_emote_caixas_validas(rw_emote_caixas())

    testcase n2_load_atravessando_troca_de_pessoa:
        $ rw_emote_alvos = rw_emote_preparar("startup")
        $ renpy.hide(rw_emote_alvos[0])
        $ renpy.hide(rw_emote_alvos[1])
        run Jump("rw_emote_n2")
        pause until "Helena chega."
        run FileSave("rw_n2", page="rwemote", confirm=False)
        pause 0.3
        advance until "Malu chega."
        run FileLoad("rw_n2", page="rwemote", confirm=False)
        pause until "Helena chega." timeout 8
        # Em cena está Helena; pedido para Malu não pode usar a medida de outra pessoa.
        assert eval _vn_emote_alvo("favor_helena") == "favor_pessoa"
        assert eval _vn_emote_alvo("favor_malu") is None
        assert eval vn_emote_cabeca("favor_pessoa") is not None
        # Primeira reação depois do load, antes de nova chamada ao wrapper.
        advance until "Helena reage."
        assert eval [(i["pessoa"], i["tipo"]) for i in vn_emote_ativos()] == [("favor_helena", "exclamacao")]

    testcase n2_rollback_atravessando_troca_de_pessoa:
        $ rw_emote_alvos = rw_emote_preparar("startup")
        $ renpy.hide(rw_emote_alvos[0])
        $ renpy.hide(rw_emote_alvos[1])
        run Jump("rw_emote_n2")
        advance until "Malu chega."
        keysym "rollback"
        pause until "Helena reage."
        keysym "rollback"
        pause until "Helena chega."
        assert eval _vn_emote_alvo("favor_helena") == "favor_pessoa"
        assert eval _vn_emote_alvo("favor_malu") is None
        # Avançar de novo até a reação: o sinal precisa ser o de Helena.
        advance until "Helena reage."
        assert eval [(i["pessoa"], i["tipo"]) for i in vn_emote_ativos()] == [("favor_helena", "exclamacao")]

    testcase favor_pessoa_generica_resolve_quem_esta_em_cena:
        $ rw_emote_alvos = rw_emote_preparar("startup")
        $ renpy.hide(rw_emote_alvos[0])
        $ renpy.hide(rw_emote_alvos[1])
        run Jump("rw_emote_favor")
        pause until "Favor com pessoa genérica."
        assert eval [(i["tag"], i["pessoa"], i["tipo"]) for i in vn_emote_ativos()] == [("favor_pessoa", "favor_helena", "exclamacao")]
        assert eval vn_emote_ancora("favor_pessoa") is not None
        assert eval rw_emote_caixas_validas(rw_emote_caixas())
        advance until "Malu sentada no banco."
        assert eval [(i["pessoa"], i["tipo"]) for i in vn_emote_ativos()] == [("favor_malu", "gota")]
        assert eval vn_emote_ancora("favor_pessoa") is not None
        advance until "Helena já saiu de cena."
        # Outra pessoa ocupa favor_pessoa: o pedido para Helena não vira sinal solto.
        assert eval vn_emote_ativos() == []

    testcase convivencia_real_nina:
        $ rw_emote_preparar("saude")
        $ renpy.hide("developer_requirements")
        $ renpy.hide("developer_quality")
        run Call("rw_emote_convivencia", "favor_nina", "convivencia_nina_cafe")
        advance until "Senta um minuto? Vim buscar um lanche antes de sair. Se eu for decidir pelo cheiro, levo a vitrine inteira." timeout 20
        pause .1
        assert eval [(i["pessoa"], i["tipo"]) for i in vn_emote_ativos()] == [("favor_nina", "pensamento")]
        assert eval rw_emote_caixas_validas(rw_emote_caixas())

    testcase convivencia_real_guto:
        $ rw_emote_preparar("saude")
        $ renpy.hide("developer_requirements")
        $ renpy.hide("developer_quality")
        run Call("rw_emote_convivencia", "favor_guto", "convivencia_guto_cine")
        advance until "Eu tenho uma teoria: comédia boa começa numa situação que a pessoa ia ter vergonha de contar." timeout 20
        pause .1
        assert eval [(i["pessoa"], i["tipo"]) for i in vn_emote_ativos()] == [("favor_guto", "lampada")]
        assert eval rw_emote_caixas_validas(rw_emote_caixas())

    testcase convivencia_real_malu:
        $ rw_emote_preparar("saude")
        $ renpy.hide("developer_requirements")
        $ renpy.hide("developer_quality")
        run Call("rw_emote_convivencia", "favor_malu", "convivencia_antonio_cafe")
        advance until "Tô montando uma lista de músicas pra ouvir no caminho de casa. Juro que não é pra aula." timeout 20
        pause .1
        assert eval [(i["pessoa"], i["tipo"]) for i in vn_emote_ativos()] == [("favor_malu", "nota")]
        assert eval rw_emote_caixas_validas(rw_emote_caixas())

    testcase convivencia_real_joana:
        $ rw_emote_preparar("saude")
        $ renpy.hide("developer_requirements")
        $ renpy.hide("developer_quality")
        run Call("rw_emote_convivencia", "st_npc_joana", "convivencia_joana_cafe")
        advance until "Parei num trecho que eu quero reler com calma. E nem é difícil, é que a frase é boa mesmo." timeout 20
        pause .1
        assert eval [(i["pessoa"], i["tipo"]) for i in vn_emote_ativos()] == [("st_npc_joana", "pensamento")]
        assert eval rw_emote_caixas_validas(rw_emote_caixas())

    testcase segundo_emote_da_cena_nasce_com_tempo_proprio:
        $ rw_emote_alvos = rw_emote_preparar("saude")
        run Jump("rw_emote_teste")
        pause until "Emote na fala."
        $ rw_emote_tela_1 = renpy.get_screen("vn_emotes")
        pause 2.5
        advance until "Três reações."
        # Nova instância da tela: o sinal começa no pedido, não no 1º emote.
        assert eval renpy.get_screen("vn_emotes") is not rw_emote_tela_1
        assert eval len(vn_emote_ativos()) == 2

    testcase todo_tipo_tem_arte_real:
        assert eval all(renpy.loadable(VN_EMOTE_ARTE.format(t)) for t in VN_EMOTES)

testsuite inspecao_emotes:
    enabled False
    before testcase:
        python hide:
            renpy._rw_em_insp = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps)
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps = renpy._rw_em_insp
            del renpy._rw_em_insp

    testcase aviso_da_hud_a_esquerda:
        $ rw_emote_alvos = rw_emote_preparar("saude")
        $ config.show("developer_requirements thinking", at_list=[left_zoom])
        $ add_contact("developer_ai")
        run Jump("rw_emote_teste")
        pause until "Emote na fala."
        pause 0.3
        screenshot rw_insp.cap("emote_hud_oculto")

    testcase reacao_documento:
        parameter rota = ["saude", "startup", "corporativo"]
        $ rw_vn_rota = rota
        $ rw_vn_tags = rw_vn_preparar(rota)
        run Jump("rw_vn_teste")
        advance until screen "vn_folha"
        pause 0.5
        screenshot rw_insp.cap("emote_documento_" + rota)

    testcase caneta_de_joice:
        $ rw_emote_joice_caneta()
        run Jump("joice_encontro")
        advance until "Ah, antes que eu esqueça: sua caneta" timeout 20
        pause 0.5
        screenshot rw_insp.cap("emote_joice_caneta")

    testcase tres_personagens:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_emote_alvos = rw_emote_preparar(rota, tres=True)
        run Jump("rw_emote_teste")
        advance until "Três reações."
        pause 0.5
        screenshot rw_insp.cap("emotes_" + rota, maior)

# ---------------------------------------------------------------------------
# Evidência de câmera (revisão E7, P1). Desligada por padrão; gera capturas e
# um JSON de estado em RW_INSPECAO_DIR/RW_INSPECAO_FASE para
# tools/emotes_camera_evidencia.py comparar em pixels de tela.
# ---------------------------------------------------------------------------
init python:
    def rw_cam_estado(rotulo):
        import json, os
        sl = renpy.game.context().scene_lists
        tempo, lista = sl.camera_list.get("master", (None, []))
        ancoras = {}
        cabecas = {}
        for tag in ("developer_requirements", "developer_quality"):
            ancoras[tag] = vn_emote_ancora(tag)
            cabecas[tag] = vn_emote_cabeca(tag)
        dados = {"rotulo": rotulo, "vida_movimento": bool(persistent.vida_movimento),
                 "transicoes": _preferences.transitions, "cam_ativo": bool(store.cam_ativo),
                 "camera_master_transforms": len(lista),
                 "camera_master_repr": [repr(t) for t in lista],
                 "ancoras_camada": ancoras, "cabecas_camada": cabecas,
                 "emotes_ativos": [(i["tag"], i["tipo"]) for i in vn_emote_ativos()],
                 "tela": [config.screen_width, config.screen_height]}
        caminho = rw_insp.cap("camera_" + rotulo).replace(".png", ".json")
        pasta = os.path.dirname(caminho)
        if not os.path.isdir(pasta):
            os.makedirs(pasta)
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False, indent=1)
        return dados

testsuite inspecao_camera:
    enabled False
    before testcase:
        python hide:
            renpy._rw_cam_prefs = (persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            cam_reset(0)
            persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._rw_cam_prefs
            del renpy._rw_cam_prefs

    # Fixture antigo: cam_foco chamado pelo teste no meio da interação da
    # fala. camera_list muda, mas a cena só é recomposta numa nova interação.
    testcase fixture_antigo:
        $ persistent.vida_movimento = True
        $ rw_emote_alvos = rw_emote_preparar("saude")
        $ config.show("developer_requirements thinking", at_list=[left_zoom])
        run Jump("rw_emote_teste")
        pause until "Emote na fala."
        $ rw_cam_estado("antigo_antes")
        screenshot rw_insp.cap("camera_antigo_antes")
        $ cam_foco(0.3, t=0.05)
        pause 0.3
        $ rw_cam_estado("antigo_apos_pausa")
        screenshot rw_insp.cap("camera_antigo")
        $ renpy.restart_interaction()
        pause 0.3
        $ rw_cam_estado("antigo_apos_restart")
        screenshot rw_insp.cap("camera_antigo_restart")

    # Uso real: o roteiro chama cam_foco num statement e a fala seguinte abre
    # nova interação. Sem respiração nos sprites (movimento só liga antes da
    # câmera) para a diferença entre capturas isolar câmera e emote.
    testcase quatro_capturas:
        $ persistent.vida_movimento = False
        $ _preferences.transitions = 2
        $ rw_emote_alvos = rw_emote_preparar("saude")
        $ config.show("developer_requirements thinking", at_list=[left_zoom])
        $ persistent.vida_movimento = True
        run Jump("rw_emote_camera_teste")
        pause until "Sem câmera."
        pause 0.3
        $ rw_cam_estado("b_sem_camera_sem_emote")
        screenshot rw_insp.cap("camera_b_sem_camera_sem_emote")
        advance until "Sem câmera, com emote."
        pause 0.4
        $ rw_cam_estado("a_sem_camera_com_emote")
        screenshot rw_insp.cap("camera_a_sem_camera_com_emote")
        advance until "Pausa sem emote."
        pause 2.6
        advance until "Sem câmera, segundo emote."
        pause 0.4
        $ rw_cam_estado("a2_sem_camera_segundo_emote")
        screenshot rw_insp.cap("camera_a2_sem_camera_segundo_emote")
        advance until "Com câmera."
        pause 0.4
        $ rw_cam_estado("c_com_camera_sem_emote")
        screenshot rw_insp.cap("camera_c_com_camera_sem_emote")
        advance until "Com câmera, com emote."
        pause 0.4
        $ rw_cam_estado("d_com_camera_com_emote")
        screenshot rw_insp.cap("camera_d_com_camera_com_emote")
        advance until "Fim do teste de câmera."
