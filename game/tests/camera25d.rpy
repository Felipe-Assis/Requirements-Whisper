# Contrato da câmera 2.5D: preferências, volta ao neutro, save e rollback.
# Cada linha de cam25_prova é fotografada com e sem câmera; as fotos precisam
# ser idênticas sempre que a câmera não deveria aparecer.
default cam25_ligada = False

label cam25_palco:
    $ quick_menu = False
    $ show_clock = False
    $ inventory_enabled = False
    $ renpy.scene()
    # Folha, nuvem e luz se mexem sozinhas: presas no mesmo instante, as fotos comparam só o enquadramento.
    $ rw_movimento_pausar("teste", 12.0)
    show bg escritorio_interior_tarde
    # renpy.show direto e com o arquivo do sprite: sem respiração e sem piscar,
    # para as fotos serem comparáveis.
    $ renpy.show("developer_requirements neutral", what=Image("images/characters/developer_requirements/neutral.png"), at_list=[left_zoom])
    $ renpy.show("developer_ai thinking", what=Image("images/characters/developer_ai/thinking.png"), at_list=[right_zoom])
    return

label cam25_prova:
    call cam25_palco
    # O rollback do teste não para na primeira fala depois do Jump.
    "Antes da prova."
    "Quadro neutro."
    if cam25_ligada:
        $ cam25_foco(0.18, z=1.2, t=0.4, desfoque=2.0)
    "Com foco."
    if cam25_ligada:
        $ cam25_foco(0.82, z=1.2, t=0.4, desfoque=2.0)
        $ cam25_sai(0.4)
    "Depois da câmera."
    show expression "images/artifacts/co_sgc_legado.png" as tela_prova at artefato_tela
    "Com artefato."
    hide tela_prova
    $ cam_foco(0.3, t=0)
    "Câmera 2D depois da 2.5D."
    $ cam_reset(0)
    scene bg refeitorio_tarde
    "Outra cena."
    return

# Fundos que as cenas mostram sem uma imagem declarada com o mesmo nome.
default cam25_modo = ""

label cam25_fundos:
    call cam25_palco
    $ renpy.scene()
    if cam25_modo == "what":
        $ renpy.show("bg", what=cenario_cobrir(cenario_fachada("instituto")))
    elif cam25_modo == "nome_e_what":
        $ renpy.show("bg torre_vertice_exterior_noite", what=cenario_cobrir(cenario_fachada("torre_vertice")))
    elif cam25_modo == "expressao":
        # À noite: o quarto da manhã troca o fundo de propósito (cenario_frente.limpo_com_camera).
        $ set_time(20, 0)
        scene expression interior_exploracao_fundo("quarto") as bg
    elif cam25_modo == "com_at":
        # Enquadramento próprio, como em st_10_almoco: a câmera não mexe nele.
        scene bg copa_casarao_almoco at Transform(zoom=2.0, xalign=1.0, yalign=0.5)
    else:
        scene expression "bg cafe_esquina_chuva" as bg
    $ renpy.show("developer_requirements neutral", what=Image("images/characters/developer_requirements/neutral.png"), at_list=[left_zoom])
    $ cam25_passo = "antes"
    "Mesmo fundo."
    $ cam25_foco(0.18, t=0.2)
    $ cam25_passo = "foco"
    "Mesmo fundo."
    $ cam25_sai(0.2)
    $ cam25_passo = "depois"
    "Mesmo fundo."
    return

# Executa uma sequência de chamadas, uma por fala, e termina no quadro neutro.
default cam25_ordem = []
default cam25_passo = ""
default cam25_espera = 0.0

label cam25_ordens:
    call cam25_palco
    $ cam25_passo = "inicio"
    "Quadro neutro."
    while cam25_ordem:
        $ cam25_passo = cam25_ordem.pop(0)
        $ cam25_executa(cam25_passo)
        if cam25_espera:
            $ renpy.pause(cam25_espera, hard=True)
        "Quadro neutro."
    $ cam25_passo = "fim"
    "Quadro neutro."
    return

init python:
    CAM25_CHAMADAS = {
        "foco2d": lambda: cam_foco(0.3, z=1.1),
        "volta2d": lambda: cam_reset(),
        "foco25": lambda: cam25_foco(0.18, z=1.2),
        "sai25": lambda: cam25_sai(),
        # Duas chamadas sem fala entre elas.
        "foco25+foco2d": lambda: (cam25_foco(0.18, z=1.2), cam_foco(0.3, z=1.1)),
    }

    def cam25_executa(chamada):
        CAM25_CHAMADAS[chamada]()

    def cam25_fundo_base():
        """A imagem no miolo do fundo: arquivo, ou nome da imagem declarada.
        O motor duplica o que há em volta dela a cada show."""
        d = renpy.game.context().scene_lists.get_displayable_by_tag("master", "bg")
        while True:
            if isinstance(d, renpy.display.motion.Transform):
                d = d.child
            elif isinstance(d, renpy.display.layout.MultiBox):
                d = d.children[0]
            elif isinstance(getattr(d, "name", None), renpy.display.displayable.Displayable):
                d = d.name
            else:
                return d

    def cam25_estado():
        """Estado que o motor está usando na câmera da camada master."""
        t = renpy.game.context().scene_lists.camera_transform.get("master")
        if t is None:
            return None
        return (t.state.perspective, round(t.state.xoffset, 1), round(t.state.yoffset, 1), round(t.state.zpos, 1))

    def cam25_alvo(x, z):
        px, py, pz = cam25_posicao(x, 0.3, z)
        return (True, round(px, 1), round(py, 1), round(pz, 1))

    renpy._cam25_fotos = {}

    def cam25_foto(rodada, linha):
        renpy._cam25_fotos[rodada, linha] = renpy.screenshot_to_bytes(None)

    def cam25_igual(rodada, linha):
        # Sem animações o jogo mostra a ilustração original: essas rodadas têm a sua própria referência.
        base = {"sem_movimento": "ref_sem_movimento", "sem_transicoes": "ref_sem_transicoes"}.get(rodada, rodada if rodada.startswith("ref") else "ref")
        return renpy._cam25_fotos[rodada, linha] == renpy._cam25_fotos[base, linha]

testsuite camera25d:
    enabled False
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
            renpy._cam25_prefs = (persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._cam25_prefs

    testcase quadros:
        parameter rodada = ["ref", "normal", "ref_sem_movimento", "sem_movimento", "ref_sem_transicoes", "sem_transicoes"]
        $ cam25_rodada = rodada
        $ persistent.vida_movimento = not rodada.endswith("sem_movimento")
        $ _preferences.transitions = 0 if rodada.endswith("sem_transicoes") else 2
        $ cam25_ligada = not rodada.startswith("ref")
        run Jump("cam25_prova")
        pause until "Antes da prova."
        advance until "Quadro neutro."
        pause 0.3
        $ cam25_foto(cam25_rodada, "neutro")
        assert eval cam25_igual(cam25_rodada, "neutro")
        advance until "Com foco."
        if eval cam25_rodada == "sem_transicoes":
            # Sem esperar: a câmera já chega no destino.
            assert eval cam25_estado() == cam25_alvo(0.18, 1.2)
        pause 0.8
        $ cam25_foto(cam25_rodada, "foco")
        if eval not cam25_ligada or cam25_rodada == "sem_movimento":
            assert eval cam25_igual(cam25_rodada, "foco")
            assert eval not cam_ativo and cam25_estado() is None
        else:
            assert eval not cam25_igual(cam25_rodada, "foco")
            assert eval cam_ativo and cam25_estado() == cam25_alvo(0.18, 1.2)
        advance until "Depois da câmera."
        assert eval not cam_ativo
        pause 0.8
        assert eval cam25_estado() in (None, (None, 0.0, 0.0, 0.0))
        $ cam25_foto(cam25_rodada, "depois")
        assert eval cam25_igual(cam25_rodada, "depois")
        advance until "Com artefato."
        pause 0.3
        $ cam25_foto(cam25_rodada, "artefato")
        assert eval cam25_igual(cam25_rodada, "artefato")
        advance until "Câmera 2D depois da 2.5D."
        pause 0.3
        $ cam25_foto(cam25_rodada, "camera_2d")
        assert eval cam25_igual(cam25_rodada, "camera_2d")
        advance until "Outra cena."
        pause 0.3
        $ cam25_foto(cam25_rodada, "outra")
        assert eval cam25_igual(cam25_rodada, "outra")

    testcase rollback:
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ cam25_ligada = True
        run Jump("cam25_prova")
        pause until "Antes da prova."
        advance until "Quadro neutro."
        pause 0.3
        $ cam25_foto("ref", "neutro")
        advance until "Com foco."
        pause 0.8
        $ cam25_foto("ida", "foco")
        advance until "Depois da câmera."
        pause 0.8
        run Rollback()
        pause until "Com foco."
        pause 0.8
        assert eval cam_ativo and cam25_estado() == cam25_alvo(0.18, 1.2)
        $ cam25_foto("rollback", "foco")
        assert eval renpy._cam25_fotos["rollback", "foco"] == renpy._cam25_fotos["ida", "foco"]
        run Rollback()
        pause until "Quadro neutro."
        pause 0.3
        assert eval not cam_ativo and cam25_estado() is None
        $ cam25_foto("rollback", "neutro")
        assert eval cam25_igual("rollback", "neutro")

    testcase save_com_camera_ativa:
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ cam25_ligada = False
        run Jump("cam25_prova")
        pause until "Antes da prova."
        advance until "Depois da câmera."
        pause 0.3
        $ cam25_foto("ref", "depois")
        $ cam25_ligada = True
        run Jump("cam25_prova")
        pause until "Antes da prova."
        advance until "Quadro neutro."
        pause 0.3
        advance until "Com foco."
        pause 0.8
        run FileSave("cam25_prova", confirm=False)
        advance until "Outra cena."
        run FileLoad("cam25_prova", confirm=False)
        pause until "Com foco."
        pause 0.8
        assert eval cam_ativo and cam25_estado() == cam25_alvo(0.18, 1.2)
        advance until "Depois da câmera."
        pause 0.8
        assert eval not cam_ativo and cam25_estado()[0] is None
        $ cam25_foto("save", "depois")
        assert eval cam25_igual("save", "depois")

    # Desligar o movimento com a câmera ativa leva ao neutro na próxima chamada.
    testcase preferencia_no_meio:
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ cam25_ligada = True
        run Jump("cam25_prova")
        pause until "Antes da prova."
        advance until "Quadro neutro."
        advance until "Com foco."
        pause 0.8
        assert eval cam_ativo
        $ persistent.vida_movimento = False
        advance until "Depois da câmera."
        pause 0.3
        assert eval not cam_ativo and cam25_estado() is None

    testcase fundo_sem_imagem_declarada:
        parameter modo = ["what", "nome_e_what", "expressao", "imagem_por_expressao", "com_at"]
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ cam25_modo = modo
        run Jump("cam25_fundos")
        pause until eval cam25_passo == "antes"
        pause 0.8
        $ renpy._cam25_base = cam25_fundo_base()
        $ cam25_foto("ref", "fundo")
        advance until eval cam25_passo == "foco"
        pause 0.5
        assert eval cam25_fundo_base() == renpy._cam25_base
        advance until eval cam25_passo == "depois"
        pause 0.5
        assert eval cam25_fundo_base() == renpy._cam25_base
        $ cam25_foto("fundos", "fundo")
        assert eval cam25_igual("fundos", "fundo")

    # Qualquer ordem entre as duas câmeras termina no quadro neutro, tanto com
    # o jogador esperando o movimento quanto clicando no meio dele.
    testcase cameras_em_qualquer_ordem:
        parameter ordem = ["foco2d sai25", "foco25 volta2d", "foco2d foco25 sai25", "foco25 foco2d volta2d", "foco25 foco2d sai25", "foco25 sai25 foco2d volta2d", "foco2d volta2d foco25 sai25", "foco25+foco2d volta2d"]
        parameter espera = [0.0, 1.5]
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ cam25_ordem = ordem.split()
        $ cam25_espera = espera
        run Jump("cam25_ordens")
        pause until eval cam25_passo == "inicio"
        pause 0.3
        $ cam25_foto("ref", "ordem")
        advance until eval cam25_passo == "fim"
        pause 1.6
        assert eval not cam_ativo
        $ cam25_foto("ordem", "ordem")
        assert eval cam25_igual("ordem", "ordem")

    # Clicar logo depois de cam25_sai e entrar na câmera 2D dá o mesmo quadro
    # de quem só usou a 2D.
    testcase camera_2d_logo_depois_da_25d:
        parameter ordem = ["foco2d", "foco25 sai25 foco2d", "foco25 foco2d", "foco25+foco2d"]
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ cam25_ordem = ordem.split()
        $ cam25_rodada = ordem
        run Jump("cam25_ordens")
        pause until eval cam25_passo == "inicio"
        advance until eval not cam25_ordem
        pause 1.6
        assert eval cam25_estado()[0] is None and cam25_estado()[2:] == (0.0, 0.0)
        if eval cam25_rodada == "foco2d":
            $ cam25_foto("ref", "so_2d")
        $ cam25_foto(cam25_rodada, "so_2d")
        assert eval cam25_igual(cam25_rodada, "so_2d")
