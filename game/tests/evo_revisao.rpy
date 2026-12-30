# Ajustes pedidos na revisão da frente 1A: o fundo segue a história, para quando se lê e termina sempre igual.
default rw_rev = ()

label rw_rev_cena:
    $ chosen_job = rw_rev[0]
    $ agenda_entrar_semana(rw_rev[1])
    call expression rw_rev[2] from _rw_rev_cena
    "Fim da cena da revisão."
    return

# As chamadas da história, com a pausa que elas mesmas pedem.
label rw_rev_leitura:
    window hide
    $ renpy.scene()
    if rw_rev[0] == "joice":
        scene bg quarto_manha
        "Antes da leitura."
        show screen joice_mensagem_abertura
        "Mensagem aberta."
        hide screen joice_mensagem_abertura
    elif rw_rev[0] == "exclusao":
        $ chosen_job = "startup"
        scene bg startup_coworking_manha
        "Antes da leitura."
        call st_oficina_exclusao from _rw_rev_exclusao
    elif rw_rev[0] == "reabertura":
        $ chosen_job = "corporativo"
        scene bg central_atendimento_tarde
        "Antes da leitura."
        call co_oficina_reabertura from _rw_rev_reabertura
    else:
        scene bg startup_coworking_manha
        "Antes da leitura."
        show screen rw_rev_tela_nova
        "Tela nova aberta."
        hide screen rw_rev_tela_nova
    "Depois da leitura."
    "Mais uma fala."
    return

screen rw_rev_tela_nova():
    frame:
        align (.5, .3)
        text "Uma tela que não está em lista nenhuma."

label rw_rev_chegada:
    $ set_time(rw_rev[1], 0)
    call cenario_chegada(rw_rev[0], forcar=True) from _rw_rev_chegada
    "Já na porta."
    return

label rw_rev_campus:
    $ chosen_job = "corporativo"
    $ agenda_entrar_semana(rw_rev[0])
    $ cenarios_fachadas_vistas = []
    $ im_noites_inicio = dict(im_noites_inicio, corporativo=1)
    call agenda_noite(rw_rev[0], rw_rev[1]) from _rw_rev_campus
    return

label rw_rev_chuva:
    window hide
    $ renpy.scene()
    if rw_rev[0] == "plano":
        $ cidade_mostrar("fachada", "republica", chuva=True, luz="noite")
    else:
        $ im_semana_atual, chosen_job = 1, "startup"
        $ set_time(21, 0)
        $ renpy.show("bg chuva", what=rw_ambiente("images/bg/mercado_exterior_noite.png"))
    "Chove."
    "Ainda chove."
    return

label rw_rev_central:
    window hide
    $ chosen_job = "corporativo"
    scene bg central_atendimento_tarde
    "Só as filas."
    $ cenario_servico_mostrar()
    "O aviso da história."
    return

init python:
    RW_REV_VISTO = []

    def rw_rev_anota():
        """Guarda o que cada monitor mostra em cada fala, com o piloto percorrendo a cena de verdade."""
        fundo = rw_movimento_ativo()
        if rw_rev and isinstance(fundo, RwTelas):
            fala = renpy.get_screen("say") and renpy.get_widget("say", "what")
            momento, conteudos = fundo.conteudos()
            RW_REV_VISTO.append((" ".join(fala.text) if fala else "", fundo.dados["cena"],
                {t[0]: [c.split("/", 1)[1] for c, _s in conteudo] for t, conteudo in zip(fundo.dados["telas"], conteudos)}))

    config.start_interact_callbacks.append(rw_rev_anota)

    def rw_rev_corre(*caso):
        store.rw_rev = caso
        RW_REV_VISTO[:] = []
        store.autopiloto.ligar(caso[0], "primeira", mapa="pular")
        store.persistent.im_pular = True

    def rw_rev_acha(trecho):
        """Todos os conteúdos vistos na primeira fala com este trecho."""
        for fala, _cena, telas in RW_REV_VISTO:
            if trecho in fala:
                return " ".join(c for conteudo in telas.values() for c in conteudo)
        raise Exception("fala não vista: " + trecho)

    def rw_rev_parou(seg=.5):
        """O tempo do fundo não anda (RwVivo e RwAmbiente)."""
        return rw_movimento_tempo(RW_RELOGIO.agora)

testsuite evo_revisao:
    setup:
        $ _test.timeout = 60
    teardown:
        $ _test.timeout = 5
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ _preferences.text_cps = 0
        $ hud_avisos_limpar()
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ persistent.rw_chegadas = set()
    after testcase:
        $ autopiloto.desligar()
        $ rw_rev = ()
        $ renpy.config.skipping = None
        $ persistent.im_pular = False
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 0

    testcase monitores_saude:
        $ rw_rev_corre("saude", 8, "scene_20_deploy_final")
        run Jump("rw_rev_cena")
        pause until "Fim da cena da revisão." timeout 240
        $ autopiloto.desligar()
        $ rw_rev_antes, rw_rev_falha, rw_rev_depois = [rw_rev_acha(t) for t in ("para hospedar e publicar", "um bug crítico aparece", "Deploy realizado com sucesso")]
        $ print("SAUDE", rw_rev_antes, "|", rw_rev_falha, "|", rw_rev_depois)
        # Na decisão de hospedagem ninguém sabe da falha nem da correção.
        assert eval not any(t in rw_rev_antes for t in ("carga1000", "trava", "codigo:lista"))
        # 1.000 passa e 1.001 falha; a correção ainda não existe.
        assert eval "testes:carga1000!4" in rw_rev_falha and "carga1000ok" not in rw_rev_falha and "codigo:lista" not in rw_rev_falha
        assert eval "carga1000ok" in rw_rev_depois and "trava" not in rw_rev_depois and "carga1000!" not in rw_rev_depois

    testcase monitores_compasso:
        $ rw_rev_corre("corporativo", 8, "co_18_implantacao_avaliacao")
        run Jump("rw_rev_cena")
        pause until "Fim da cena da revisão." timeout 240
        $ autopiloto.desligar()
        $ rw_rev_antes, rw_rev_carga, rw_rev_volta, rw_rev_fecha = [rw_rev_acha(t) for t in ("Vou ler o roteiro", "começa a carga", "Desculpa, gente", "o registro fechou")]
        $ rw_rev_segunda = [rw_rev_acha(t) for t in ("Segunda-feira, três da tarde", "ninguém precisou ligar pra ninguém")]
        $ print("COMPASSO", rw_rev_antes, "|", rw_rev_carga, "|", rw_rev_volta, "|", rw_rev_fecha, "|", rw_rev_segunda)
        assert eval "progresso" not in rw_rev_antes and "cab:0!" in rw_rev_antes
        assert eval "progresso" in rw_rev_carga
        assert eval "progresso" not in rw_rev_volta and "progresso" not in rw_rev_fecha
        # O 48213 voltou para Em atendimento no sábado: a central da segunda já o mostra assim.
        assert eval all("consulta:reaberto" in t and "consulta:resolvido" not in t for t in rw_rev_segunda)

    testcase monitores_startup:
        $ rw_rev_corre("startup", 6, "st_16_codificacao")
        run Jump("rw_rev_cena")
        pause until "Fim da cena da revisão." timeout 240
        $ autopiloto.desligar()
        $ rw_rev_antes, rw_rev_depois = rw_rev_acha("O coworking ainda está meio vazio"), rw_rev_acha("Cheguei! Tava no primeiro teste")
        $ print("STARTUP", rw_rev_antes, "|", rw_rev_depois)
        assert eval not any(t in rw_rev_antes for t in ("testes:", "pergunta", "codigo:exclusao"))
        assert eval "testes:exclusao" in rw_rev_depois and "pergunta" in rw_rev_depois

    testcase leitura_para_o_fundo:
        # Pelas chamadas da história: quem lê ou responde não tem nada andando atrás.
        parameter caso = ["joice", "exclusao", "reabertura", "nova"]
        $ rw_rev = (caso,)
        run Jump("rw_rev_leitura")
        pause until "Antes da leitura."
        pause 0.5
        $ rw_rev_t = rw_rev_parou()
        pause 0.4
        assert eval rw_rev_parou() > rw_rev_t
        if eval caso in ("joice", "nova"):
            advance
        elif eval caso == "exclusao":
            advance until screen "st_gastos_tela"
        else:
            advance until screen "co_oficina_farol"
        pause 0.4
        $ rw_rev_t = rw_rev_parou()
        pause 0.6
        assert eval rw_rev_parou() == rw_rev_t
        if eval caso in ("joice", "nova"):
            advance until "Depois da leitura."
        elif eval caso == "exclusao":
            click id "st_gastos_guardar"
            pause until "Depois da leitura."
        else:
            click id "co_farol_sair"
            pause until screen "say"
            advance until "Depois da leitura."
        pause 0.6
        $ rw_rev_t = rw_rev_parou()
        pause 0.4
        assert eval rw_rev_parou() > rw_rev_t

    testcase mesma_imagem_no_fim:
        # Pular, deixar tocar e desligar param no mesmo corte. A sombra das nuvens escurece até 26%.
        parameter lugar = ["mercado", "torre_vertice", "predio_projeto", "cineclube", "cafe_esquina", "casarao", "republica", "instituto"]
        $ rw_rev = (lugar, 9)
        run Jump("rw_rev_chegada")
        pause until screen "cenario_endereco"
        pause until eval not rw_chegada_andando()
        pause 0.3
        $ rw_rev_tocou, rw_rev_cam = rw_lugar_pontos(), rw_merc_camera()
        $ persistent.vida_movimento = False
        $ renpy.restart_interaction()
        pause 0.4
        $ rw_rev_parado = rw_lugar_pontos()
        $ rw_rev_igual = rw_lugar_iguais(rw_rev_tocou, rw_rev_parado)
        $ print("CORTE", lugar, rw_rev_igual)
        screenshot rw_insp.cap("corte_%s" % lugar)
        assert eval rw_rev_igual > .7
        $ persistent.vida_movimento = True
        run Jump("rw_rev_chegada")
        pause until screen "cenario_endereco"
        pause 0.3
        $ rw_chegada_pular()
        pause 0.2
        assert eval rw_merc_camera() == rw_rev_cam

    testcase avanco_rapido_conta_a_visita:
        $ rw_rev = ("mercado", 9)
        $ renpy.config.skipping = "slow"
        run Jump("rw_rev_chegada")
        pause until screen "cenario_endereco"
        $ renpy.config.skipping = None
        pause 0.2
        assert eval not rw_chegada_andando() and "mercado" in persistent.rw_chegadas

    testcase chuva_do_dia_e_do_lugar:
        # Terça da semana 2 chove no campus; na sexta, não.
        $ rw_rev = (2, "terca")
        run Jump("rw_rev_campus")
        advance until screen "cenario_endereco"
        pause 0.2
        screenshot rw_insp.cap("chuva_campus")
        assert eval rw_tempo("corporativo", 2, "terca", lugar="predio_projeto")["chove"] and rw_rev_chovendo()

    testcase chuva_para:
        parameter caso = ["plano", "chegada"]
        $ rw_rev = (caso,)
        run Jump("rw_rev_chuva")
        pause until "Chove."
        pause 0.8
        $ rw_rev_a = rw_merc_foto()
        pause 0.3
        assert eval rw_merc_foto() != rw_rev_a
        $ persistent.vida_movimento = False
        $ renpy.restart_interaction()
        pause 0.5
        $ rw_rev_a = rw_merc_foto()
        pause 0.4
        assert eval rw_merc_foto() == rw_rev_a
        $ persistent.vida_movimento = True
        $ renpy.restart_interaction()
        # O plano da cidade tem uma câmera que anda por 9 s; aqui só interessa a chuva.
        pause (9.5 if caso == "plano" else 0.5)
        $ rw_rev_n = rw_rev_gota()
        pause 0.2
        assert eval rw_rev_gota() != rw_rev_n
        $ rw_movimento_parar("teste")
        pause 0.5
        $ rw_rev_n = rw_rev_gota()
        pause 0.4
        assert eval rw_rev_gota() == rw_rev_n
        $ rw_movimento_seguir("teste")

    testcase televisao_uma_coisa_por_vez:
        run Jump("rw_rev_central")
        pause until "Só as filas."
        pause 0.6
        screenshot rw_insp.cap("tv_filas")
        assert eval [c for t, c in zip(rw_movimento_ativo().dados["telas"], rw_movimento_ativo().conteudos()[1]) if t[0] == "tv"][0]
        advance
        pause 0.6
        screenshot rw_insp.cap("tv_aviso")
        assert eval not [c for t, c in zip(rw_movimento_ativo().dados["telas"], rw_movimento_ativo().conteudos()[1]) if t[0] == "tv"][0]

init python:
    def rw_rev_chovendo():
        """Há gotas na camada do fundo."""
        achou = []
        for item in renpy.game.context().scene_lists.layers["master"]:
            if item.tag == "bg":
                item.displayable.visit_all(lambda d: achou.append(d))
                achou.append(item.displayable)
        return any("chuva_perto" in str(getattr(d, "filename", "")) or getattr(d, "chuva", False) for d in achou)

    def rw_rev_gota():
        """Onde a chuva está agora: pontos do alto da tela, longe do que balança embaixo."""
        tela = renpy.display.draw.screenshot(renpy.display.interface.surftree)
        w, h = tela.get_size()
        return [tela.get_at((x, y))[:3] for x in range(0, w, 7) for y in range(h // 5, h // 2, 11)]
