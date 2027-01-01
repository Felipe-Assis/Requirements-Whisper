init python:
    def evo_foco(tag):
        d = renpy.game.context().scene_lists.get_displayable_by_tag("master", tag)
        while isinstance(d, renpy.display.motion.Transform):
            if d.shader == "rw.luz":
                return d
            d = d.child
        return None

label evo_luz_saida:
    scene bg startup_terraco_noite
    show st_ceo neutral at st_lugar("perto")
    show st_mobile neutral at st_lugar("caixa")
    $ renpy.pause(.15, hard=True)
    $ evo_saindo = evo_foco("st_ceo")
    $ evo_anterior = evo_foco("st_mobile")
    scene bg startup_coworking_noite
    show st_mobile neutral at st_lugar("meio")
    with Dissolve(.35)
    "No casarão."
    return

label evo_luz_trocas:
    scene bg startup_terraco_noite
    show st_ceo neutral at st_lugar("perto")
    show st_mobile neutral at st_lugar("caixa")
    st_mobile "No terraço."
    show st_ceo thinking
    st_ceo "Outra pose."
    show bg startup_coworking_noite
    st_ceo "No casarão."
    show bg tela_conquistas
    $ config.skipping = None
    st_ceo "Sem luz."
    return

testsuite evo_luz:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    testcase acompanha_o_plano:
        $ persistent.vida_movimento = True
        $ persistent.fala_destaque = True
        run Jump("evo_luz_trocas")
        pause until "No terraço."
        pause 0.25
        assert eval evo_foco("st_ceo").matrixcolor is not None and evo_foco("st_mobile").matrixcolor is None
        assert eval evo_foco("st_ceo").u_luz_rosto == luz_rosto("images/characters/st_ceo/neutral.png")
        assert eval not isinstance(evo_foco("st_ceo").child, renpy.display.motion.Transform)
        run FileSave("evo_luz", confirm=False)
        advance until "Outra pose."
        pause 0.25
        assert eval evo_foco("st_ceo").matrixcolor is None
        assert eval evo_foco("st_ceo").u_luz_rosto == luz_rosto("images/characters/st_ceo/thinking.png")
        advance until "No casarão."
        pause until eval evo_foco("st_ceo").u_luz_plano[0] == 1
        run Rollback()
        pause until "Outra pose."
        pause until eval evo_foco("st_ceo").u_luz_plano[0] == -1
        run FileLoad("evo_luz", confirm=False)
        pause until "No terraço."
        assert eval evo_foco("st_ceo").u_luz_plano[0] == -1
        $ renpy.unlink_save("evo_luz")
        advance until "Sem luz."
        pause until eval evo_foco("st_ceo") is None

    testcase saida_conserva_luz_do_terraco:
        $ _preferences.transitions = 2
        run Jump("evo_luz_saida")
        pause until "No casarão."
        assert eval evo_saindo.shader == "rw.luz" and evo_saindo.u_luz_plano[0] == -1
        assert eval evo_anterior.u_luz_plano[0] == -1 and evo_foco("st_mobile").u_luz_plano[0] == 1

    testcase sem_movimento:
        $ persistent.vida_movimento = False
        $ persistent.fala_destaque = False
        run Jump("evo_luz_trocas")
        pause until "No terraço."
        assert eval evo_foco("st_ceo").matrixcolor is None
        assert eval not luz_com_shader({"models": True, "gpu_name": "llvmpipe"})
        assert eval not luz_com_shader({})
        $ config.skipping = "fast"
        advance until "Sem luz."
        pause until eval evo_foco("st_ceo") is None

# luz.tsv tem uma linha por fundo: de onde vem a luz na arte, a força, o piso e o motivo de quem fica sem.
init python:
    EVO_GENTE = tuple("images/" + p for p in ("characters/", "planos_g2/pessoas/", "evolucao/figurinos/",
        "evolucao/gente/", "evolucao/harmonizacao/", "favores/personagens/"))
    # O banco vazio mora na pasta das pessoas; a torcida é uma figura pequena no fundo do campo.
    EVO_SEM_CORPO = ("copa_banco", "gente_torcida")
    # Desenhos que só entram com a tag de outra pessoa do elenco ("as favor_nair"): valem em cena, em evo_sem_luz.
    EVO_COM_OUTRA_TAG = ("gente_", "favor_aline")

    def evo_gente(arquivo):
        return isinstance(arquivo, str) and arquivo.startswith(EVO_GENTE)

    def evo_luz_faltas():
        with open(os.path.join(config.gamedir, "tests", "luz.tsv"), encoding="utf-8") as f:
            cabeca, *linhas = [l.rstrip("\n").split("\t") for l in f]
        tabela = {l[0]: dict(zip(cabeca, l)) for l in linhas}
        fundos = {i[1] for i in renpy.display.image.images if i[0] == "bg" and len(i) == 2}
        faltas = [(n, "sem linha") for n in sorted((fundos | set(LUZ_PLANOS) | set(SOMBRA_PLANOS)) - set(tabela))]
        for n, l in tabela.items():
            luz, piso = LUZ_PLANOS.get(n), SOMBRA_PLANOS.get(n)
            forca = "nenhuma" if luz is None else "forte" if luz[6] > 1 else "suave"
            lado = "-" if luz is None else "direita" if luz[1] > 0 else "esquerda"
            chao = "nenhuma" if piso is None else "forte" if piso[2] >= .5 else "suave"
            if (l["luz"], l["lado"], l["sombra"]) != (forca, lado, chao):
                faltas.append((n, "a linha diz outra coisa", forca, lado, chao))
            if not l["motivo_da_luz"].strip("- ") or not l["motivo_da_sombra"].strip("- "):
                faltas.append((n, "sem motivo"))
            # A sombra cai para o lado oposto ao da luz e só existe onde há luz.
            if piso and (luz is None or piso[0][0] * luz[1] >= 0):
                faltas.append((n, "sombra contra a luz"))
            # Para cima ela sobe na parede, e as duas pernas viram uma faixa.
            if piso and piso[0][1] <= 0:
                faltas.append((n, "sombra para cima"))
        # Toda figura de gente passa pelo filtro da luz, tenha fala ou não.
        for nome, d in renpy.display.image.images.items():
            arquivo = getattr(d, "filename", None)
            # O Ren'Py também dá a cada arquivo solto uma imagem com o nome dele; a história não as usa.
            solta = evo_gente(arquivo) and nome == (os.path.splitext(os.path.basename(arquivo))[0].lower(),)
            if evo_gente(arquivo) and not solta and nome[0] not in FALA_TAGS and nome[0] not in EVO_SEM_CORPO \
                    and not nome[0].startswith(EVO_COM_OUTRA_TAG):
                faltas.append((" ".join(nome), "pessoa fora do filtro de luz"))
        return faltas

    # renpy.show em Python pula o gancho da luz: quem é posto em cena assim usa config.show.
    def evo_sem_luz():
        if not plano_nome():
            return []
        # Quem é gente sai do arquivo do desenho, não do filtro: senão quem falta nele passaria.
        def gente(tag):
            return evo_gente(sombra_pose(tag)[0]) and tag not in EVO_SEM_CORPO and \
                retrato_remoto not in (renpy.get_at_list(tag, layer="master") or [])
        # fala_foco traz a tag no contexto, mesmo antes do primeiro quadro.
        def tem_foco(tag):
            d = renpy.game.context().scene_lists.get_displayable_by_tag("master", tag)
            while isinstance(d, renpy.display.motion.Transform):
                if getattr(getattr(d, "context", None), "context", {}).get("tag") == tag:
                    return True
                d = d.child
        return [t for t in sorted(renpy.get_showing_tags("master"))
                if gente(t) and not (tem_foco(t) and LUZ_PLANOS.get(plano_nome()))]

    def evo_conferir_luz(event, interact=True, **kwargs):
        if event == "begin" and interact and autopiloto.ap.ativo and not autopiloto.ap.fim and evo_sem_luz():
            autopiloto._erro("pessoa sem luz", "%s:%s %s %s" % (renpy.get_filename_line() + (plano_nome(), evo_sem_luz())))
        if event == "begin" and interact and autopiloto.ap.ativo and not autopiloto.ap.fim and evo_sombra_coberta():
            autopiloto._erro("sombra atrás do fundo", "%s:%s %s" % (renpy.get_filename_line() + (plano_nome(),)))

    def evo_sombra_coberta():
        """Os fundos que ficaram na frente da sombra do piso e a escondem."""
        ordem = renpy.get_showing_tags("master", sort=True)
        if "planos_sombra" not in ordem:
            return []
        return [t for t in ordem[ordem.index("planos_sombra") + 1:] if t in ("bg", "black")]

    config.all_character_callbacks.append(evo_conferir_luz)

testsuite evo_luz_lugares:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    testcase todo_fundo_tem_linha:
        python hide:
            faltas = evo_luz_faltas()
            assert not faltas, faltas

    # Quem entra por Python recebe a mesma luz de quem entra pelo show do roteiro.
    testcase gente_mostrada_por_python:
        run Jump("evo_luz_python")
        pause until "No saguão."
        pause 0.25
        assert eval evo_foco("favor_pessoa") is not None and evo_foco("celina") is not None
        advance until "Na praça."
        pause 0.25
        assert eval evo_foco("favor_pessoa") is not None and evo_foco("favor_nina") is not None
        advance until "No jantar."
        pause 0.25
        assert eval evo_foco("favor_lia") is not None and not evo_sem_luz()
        advance until "No túnel."
        pause 0.25
        assert eval evo_foco("st_ceo") is not None and not evo_sem_luz()
        advance until "Na mesa."
        pause 0.25
        assert eval not evo_sem_luz()
        # Emily está espelhada, e a janela continua do mesmo lado para as duas.
        assert eval evo_foco("developer_requirements").u_luz_plano[0] == -evo_foco("doutora_2").u_luz_plano[0]
        advance until "No abrigo."
        pause 0.25
        assert eval not evo_sem_luz() and evo_foco("joao_atrasado") is not None and evo_foco("joao_goleiro") is not None
        # A projeção leva os dois, sem a mancha de antes.
        assert eval {i[0] for i in evo_grupo().piso_chave[1] if i[3]} >= {"joao_atrasado", "joao_goleiro"}
        advance until "Na calçada."
        pause 0.25
        assert eval not evo_sem_luz() and len(evo_grupo().piso_chave[1]) == 1
        assert eval not evo_sombra_coberta()
        # O móvel da frente não tira a sombra de quem está ao lado dele.
        advance until "No rack."
        pause 0.25
        assert eval renpy.showing("cenario_meio") and [i[0] for i in evo_grupo().piso_chave[1]] == ["co_dev"]

    # O encontro do trajeto de verdade: a rua entra por Python e a sombra fica sobre ela.
    testcase sombra_sobre_a_calcada:
        parameter quem = ["nair", "dora", "iara"]
        run Call("gente_caminho_" + quem, {"de": "centro", "para": "laranjeiras"})
        pause until eval evo_grupo() is not None and renpy.showing("favor_" + quem)
        pause 1.0
        assert eval evo_sombra_coberta() == []

label evo_luz_python:
    scene bg favor_cine_foyer
    $ favor_historia_pessoa("nara")
    $ celina_mostrar("preparo", "acolher")
    "No saguão."
    scene bg favor_praca_feira_ocupada
    $ g2_bento()
    $ gente_nina("neutral", planos_pessoa(700, 1000, .6))
    "Na praça."
    scene
    $ jantar_sentar()
    "No jantar."
    scene bg onibus_dia
    show st_ceo neutral at planos_pessoa(*ST_TUNEL_LUGAR["st_ceo"])
    $ st_tunel_luz(0.34)
    "No túnel."
    scene bg escritorio_medica_mesa
    show developer_requirements entrevista thinking at sa_entrevista_perto
    show doutora_2 neutral at right_zoom
    "Na mesa."
    scene bg favor_aterro_abrigo
    show joao_atrasado correndo at trio_corre(1180, 0.20, 1530, 0.50)
    show joao_goleiro verde at trio_corre(860, 0.20, 270, 0.50)
    "No abrigo."
    scene
    $ gente_calcada({"de": "centro", "para": "laranjeiras"})
    show gente_nair caminho as favor_nair at planos_pessoa(1650, 1060, 0.55)
    "Na calçada."
    scene bg sala_servidores_neide
    show co_dev serious at planos_pessoa(610, 1048, 0.52)
    "No rack."
    return

# RW_INSPECAO_DIR recebe as fotos. RW_LUZ_FRAMES opcional recebe os quadros do vídeo.
init python:
    def evo_grupo():
        return renpy.game.context().scene_lists.get_displayable_by_tag("master", "planos_sombra")

    def evo_foto_piso(destino, nome):
        os.makedirs(destino, exist_ok=True)
        with open(os.path.join(destino, nome + ".png"), "wb") as f:
            f.write(renpy.screenshot_to_bytes(None))

    def evo_comparar(nome, quem, texto, foco=None):
        pasta = os.path.join(os.environ["RW_INSPECAO_DIR"], "P02", nome)
        quadros = os.environ.get("RW_LUZ_FRAMES")
        for versao, forca in (("A", .36), ("B", .60)):
            plano = plano_nome()
            original = SOMBRA_PLANOS[plano]
            SOMBRA_PLANOS[plano] = original[:2] + (forca,)
            for caixa in (False, True):
                if caixa:
                    renpy.show_screen("say", who=quem, what=texto)
                renpy.pause(.15, hard=True)
                assert evo_grupo().piso_chave[0][2] == forca
                assert all(item[3] for item in evo_grupo().piso_chave[1])
                evo_foto_piso(pasta, versao + ("-fala" if caixa else "-limpa"))
                if quadros and foco:
                    for i in range(48):
                        t = (47 - i if caixa else i) / 47.
                        cam25_foco(foco, .72, 1. + .10 * t * t * (3. - 2. * t), t=0, desfoque=0.)
                        renpy.pause(.01, hard=True)
                        evo_foto_piso(os.path.join(quadros, nome), "%03d" % (i + 48 * caixa + 96 * (versao == "B")))
                    cam25_corta()
                renpy.hide_screen("say")
            SOMBRA_PLANOS[plano] = original

label evo_sombra_trocas:
    scene bg startup_coworking_aberto
    show st_mentora chegada at planos_posicao(center_zoom)
    "Chegada."
    show st_mentora neutral
    $ cam25_foco(.32, .72, 1.10, t=0, desfoque=0.)
    "Outra pose."
    $ cam25_corta()
    hide st_mentora
    $ config.skipping = None
    "Saída."
    return

testsuite evo_sombra_fluxo:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    testcase acompanha_a_pose:
        $ persistent.vida_movimento = True
        run Jump("evo_sombra_trocas")
        pause until "Chegada."
        assert eval evo_grupo().piso_chave[1][0][1].endswith("/chegada.png")
        assert eval len(evo_grupo().piso_chave[1][0][3]) == 2
        python hide:
            antes = evo_grupo()
            planos_sincroniza()
            assert evo_grupo() is antes
        run FileSave("evo_piso", confirm=False)
        advance until "Outra pose."
        assert eval cam25_camera and evo_grupo().piso_chave[1][0][1].endswith("/neutral.png")
        run Rollback()
        pause until "Chegada."
        assert eval evo_grupo().piso_chave[1][0][1].endswith("/chegada.png")
        advance until "Saída."
        assert eval evo_grupo() is None
        run FileLoad("evo_piso", confirm=False)
        pause until "Chegada."
        assert eval evo_grupo().piso_chave[1][0][1].endswith("/chegada.png")
        $ renpy.unlink_save("evo_piso")

    testcase sem_movimento_e_sem_projecao:
        $ persistent.vida_movimento = False
        run Jump("evo_sombra_trocas")
        pause until "Chegada."
        assert eval evo_grupo().piso_chave[0][2] == .60
        assert eval "images/characters/st_mentora/sentada.png" not in SOMBRA_SOLAS
        python hide:
            original = store.luz_com_shader
            try:
                store.luz_com_shader = lambda info: False
                planos_sincroniza()
                assert evo_grupo().piso_chave[0] is None and not evo_grupo().piso_chave[1][0][3]
                sombra_sincroniza("sem_piso", False)
                assert evo_grupo() is None
            finally:
                store.luz_com_shader = original
        $ config.skipping = "fast"
        advance until "Saída."
        assert eval evo_grupo() is None

testsuite evo_sombra:
    enabled False
    testcase cinco_pisos:
        run Start()
        pause until screen "say"
        $ renpy.set_physical_size(tuple(round(t / renpy.display.interface.dpi_scale) for t in (1920, 1080)))
        run Jump("evo_pisos")
        pause until "Fim das sombras." timeout 240

label evo_pisos:
    $ cam25_corta()
    $ show_clock = False
    $ quick_menu = False
    $ persistent.vida_movimento = True
    $ _preferences.text_cps = 0
    window hide
    scene bg escritorio_interior_tarde
    show developer_requirements enthusiastic at chegada_a(620, 0.78)
    show developer_test enthusiastic at chegada_a(1120, 0.52)
    $ evo_comparar("saude", NOME_DEVELOPER_REQUIREMENTS, "Esse é o [NOME_DEVELOPER_TEST], dos testes. Se tiver defeito, ele acha.", .58)
    scene bg startup_coworking_aberto
    show st_mentora chegada at planos_posicao(center_zoom)
    $ evo_comparar("startup", NOME_ST_MENTORA, "A gente é sete pessoas. Aqui todo mundo faz um pouco de tudo.", .32)
    scene bg startup_coworking_aberto
    show st_mentora neutral at planos_posicao(left_zoom)
    show st_techlead neutral at planos_posicao(right_zoom)
    $ evo_comparar("dupla", NOME_ST_MENTORA, "Esse é o Otávio, nosso CTO e cofundador.")
    scene bg compasso_escritorio_aberto
    show co_mentora chegada at planos_posicao(left_zoom)
    show co_legado chegada at planos_posicao(right_zoom)
    $ evo_comparar("corporativo", NOME_CO_MENTORA, "Este é o [NOME_CO_LEGADO] Takeda. Ele está no SGC, o Sistema de Gestão de Chamados, desde o começo.", .43)
    scene bg ponto_noite
    show joice passeio_neutral at g1_pe(1500, 0.42)
    $ evo_comparar("ponto", None, "O ponto está vazio. Vocês param debaixo da cobertura, ainda de mãos dadas.")
    scene bg cafe_torre_terreo_noite
    show joice campus_neutral at g1_pe(560, 0.60)
    $ evo_comparar("cafe", None, "[NOME_JOICE] espera no café do térreo, com o bolso da jaqueta cheio de botões.")
    "Fim das sombras."
    return
