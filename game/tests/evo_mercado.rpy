# M02 e M06 na chegada do Mercado das Oficinas. Com RW_INSPECAO_DIR, o caso "sequencia" guarda os quadros.
label rw_mercado_chegada:
    $ set_time(rw_merc_hora, 0)
    call cenario_chegada("mercado", forcar=True) from _rw_mercado_chegada
    "Dentro do Mercado."
    call cenario_chegada("mercado", forcar=True) from _rw_mercado_de_novo
    "Fim da visita."
    return

label rw_mercado_rua:
    "Na rua."
    jump rw_mercado_chegada

label rw_mercado_trajeto:
    $ set_time(17, 40)
    $ renpy.dynamic("im_desl")
    $ im_desl = {"para": "mercado", "hora_fim": rw_merc_hora * 60}
    "No caminho."
    return

label rw_mercado_fundo:
    $ renpy.scene()
    $ renpy.show("bg mercado_exterior_dia", what=cenario_cobrir(rw_merc_arte))
    "Ilustração de sempre."
    $ renpy.show("bg mercado_exterior_dia", what=rw_ambiente(rw_merc_arte))
    "Lugar com vento."
    menu:
        "Entrar agora":
            pass
        "Olhar as bancas":
            pass
    "Depois da escolha."
    return

label rw_mercado_sem_vida:
    $ rw_ambiente(rw_merc_arte)
    $ renpy.scene()
    $ renpy.show("bg mercado_exterior_dia", what=cenario_cobrir(rw_merc_arte))
    menu:
        "Seguir pela rua":
            pass
    "Rua parada."
    return

init 5 python:
    RwAmbiente.quadros = 0
    _rw_merc_render = RwAmbiente.render
    def _rw_merc_conta(self, *args):
        RwAmbiente.quadros += 1
        return _rw_merc_render(self, *args)
    RwAmbiente.render = _rw_merc_conta

    RW_MERC_PARTES = {}
    def rw_merc_recusa(recusa):
        """Troca os programas do movimento por um que o driver não aceita, e desfaz."""
        from renpy.gl2.gl2shadercache import shader_part
        if recusa:
            RW_MERC_PARTES.update((n, p) for n, p in shader_part.items() if n.startswith("rw.movimento"))
            for nome in RW_MERC_PARTES:
                renpy.register_shader(nome, fragment_300="gl_FragColor = nao_existe;")
        else:
            shader_part.update(RW_MERC_PARTES)
        guardados = renpy.display.draw.shader_cache.cache
        for partes in list(guardados):
            if any(n.startswith("rw.movimento") for n in partes):
                del guardados[partes]
        getattr(store, "RW_MOVIMENTO_PROGRAMAS", {}).clear()

init python:
    def rw_merc_camera():
        return rw_merc_vivo().modelo.uniforms["u_rw_cam"]

    def rw_merc_desenhado():
        return rw_merc_vivo().modelo.uniforms["u_rw_tempo"]

    def rw_merc_foto():
        return renpy.screenshot_to_bytes(None)

    def rw_merc_borda():
        """Onde começa o quadro, em pixels da arte."""
        lugar = rw_merc_vivo()
        cam = rw_chegada(RW_AMBIENTES["mercado"], min(1.0, lugar.ultimo / RW_AMBIENTES["mercado"]["chega"]) if lugar.chegando else 1.0)[0]
        return cam[0] - cam[2] / 2.0

    def rw_merc_vivo():
        fundo = renpy.game.context().scene_lists.get_displayable_by_tag("master", "bg")
        while isinstance(fundo, renpy.display.motion.Transform):
            fundo = fundo.child
        return fundo if isinstance(fundo, RwAmbiente) else None

    def rw_merc_guardada(nome):
        return any(nome in str(i.identity) for i in renpy.display.im.cache.cache)

    def rw_merc_tempo():
        return rw_movimento_tempo(RW_RELOGIO.agora)

testsuite evo_mercado:
    setup:
        $ _test.timeout = 20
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
        $ rw_merc_hora = 10
        $ rw_merc_arte = "images/bg/mercado_exterior_dia.png"
        $ cenarios_fachadas_vistas = []
        $ persistent.rw_chegadas = set()
    after testcase:
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 0
        $ _preferences.self_voicing = False
        $ renpy.config.skipping = None

    testcase preferencias:
        # Parado, é a ilustração de sempre, pixel por pixel. Ligado, o lugar anda.
        parameter noite = [False, True]
        parameter movimento = [True, False]
        parameter transicoes = [2, 0]
        $ rw_merc_arte = "images/bg/mercado_exterior_%s.png" % ("noite" if noite else "dia")
        $ persistent.vida_movimento = movimento
        $ _preferences.transitions = transicoes
        run Jump("rw_mercado_fundo")
        pause until "Ilustração de sempre."
        pause 0.2
        keysym "K_h"
        pause 0.2
        $ rw_merc_base = rw_merc_foto()
        keysym "K_h"
        advance until "Lugar com vento."
        pause 0.2
        keysym "K_h"
        pause 0.2
        $ rw_merc_a = rw_merc_foto()
        pause 0.4
        $ rw_merc_b = rw_merc_foto()
        keysym "K_h"
        assert eval rw_merc_vivo() is not None and not rw_merc_vivo().falhou
        assert eval (rw_merc_a != rw_merc_b) == (movimento and transicoes != 0)
        assert eval (movimento and transicoes != 0) or rw_merc_a == rw_merc_base

    testcase liga_no_meio:
        # Desligar com a cena aberta volta à ilustração; ligar de novo não espera o próximo lugar.
        run Jump("rw_mercado_fundo")
        pause until "Ilustração de sempre."
        advance until "Lugar com vento."
        pause 0.4
        assert eval rw_merc_vivo().ligado
        $ persistent.vida_movimento = False
        $ renpy.restart_interaction()
        pause 0.4
        assert eval not rw_merc_vivo().ligado
        $ persistent.vida_movimento = True
        $ renpy.restart_interaction()
        pause 0.4
        assert eval rw_merc_vivo().ligado

    testcase primeira_visita_inteira:
        # Sem corte e sem cartão até a câmera parar. Só então Continuar.
        parameter hora = [10, 21]
        $ rw_merc_hora = hora
        run Jump("rw_mercado_chegada")
        pause until screen "cenario_endereco"
        pause 0.3
        assert eval rw_merc_vivo().noite == (hora == 21)
        assert eval rw_merc_camera() != RW_AMBIENTES["mercado"]["fim"]
        assert not "Continuar · Enter"
        assert eval not renpy.get_widget("cenario_endereco", "chegada_pular")
        keysym "K_RETURN"
        pause 0.2
        assert eval rw_chegada_andando() and persistent.rw_chegadas == set()
        pause until eval not rw_chegada_andando()
        assert eval 3.3 < rw_merc_tempo() < 6
        assert eval rw_merc_camera() == RW_AMBIENTES["mercado"]["fim"]
        assert eval persistent.rw_chegadas == {"mercado"}
        pause until "Continuar · Enter"
        keysym "K_RETURN"
        pause until "Dentro do Mercado."
        assert eval cenarios_fachadas_vistas == [("mercado", time_period())]

    testcase ja_vista_pode_pular:
        # Vale entre partidas e para o lugar em qualquer hora. Enter, clique ou Esc: quadro final, e o cartão espera.
        parameter tecla = ["K_RETURN", "K_ESCAPE", "clique", "botao"]
        $ persistent.rw_chegadas = {"mercado"}
        $ rw_merc_hora = 21
        run Jump("rw_mercado_chegada")
        pause until screen "cenario_endereco"
        pause 0.2
        assert eval renpy.get_widget("cenario_endereco", "chegada_pular") is not None
        assert eval rw_merc_camera() != RW_AMBIENTES["mercado"]["fim"]
        if eval tecla == "clique":
            click pos (0.5, 0.55)
        elif eval tecla == "botao":
            click id "chegada_pular"
        elif eval tecla == "K_ESCAPE":
            keysym "K_ESCAPE"
        else:
            keysym "K_RETURN"
        pause 0.3
        assert eval rw_merc_camera() == RW_AMBIENTES["mercado"]["fim"]
        assert screen "cenario_endereco"
        assert "Continuar · Enter"
        keysym "K_RETURN"
        pause until "Dentro do Mercado."

    testcase direto_ao_fim:
        # Movimento ou transições desligados, avanço rápido e leitura por voz: nada de viagem, e a visita não conta como vista.
        parameter caso = ["movimento", "transicoes", "avanco", "voz"]
        $ persistent.vida_movimento = caso != "movimento"
        $ _preferences.transitions = 0 if caso == "transicoes" else 2
        $ renpy.config.skipping = "slow" if caso == "avanco" else None
        $ _preferences.self_voicing = "debug" if caso == "voz" else False
        run Jump("rw_mercado_chegada")
        pause until screen "cenario_endereco"
        pause 0.1
        $ renpy.config.skipping = None
        $ rw_merc_voz = rw_chegada_andando()
        $ _preferences.self_voicing = False
        assert eval not rw_merc_voz and persistent.rw_chegadas == set()
        assert eval caso in ("movimento", "transicoes") or rw_merc_camera() == RW_AMBIENTES["mercado"]["fim"]
        assert "Continuar · Enter"

    testcase salvar_e_voltar_na_chegada:
        run Jump("rw_mercado_rua")
        pause until "Na rua."
        advance until screen "cenario_endereco"
        pause 0.5
        assert eval rw_chegada_andando()
        run FileSave("evo_chegada", confirm=False)
        pause 0.3
        assert eval rw_chegada_andando()
        run Rollback()
        pause until "Na rua."
        run FileLoad("evo_chegada", confirm=False)
        pause until screen "cenario_endereco"
        pause 0.3
        assert eval not rw_chegada_andando()
        assert "Continuar · Enter"
        keysym "K_RETURN"
        pause until "Dentro do Mercado."
        run FileDelete("evo_chegada", confirm=False)

    testcase suspensao_num_so_tempo:
        # A aba dormiu 30 s: nuvem, folha e bando seguem de onde estavam, juntos.
        run Jump("rw_mercado_fundo")
        pause until "Ilustração de sempre."
        advance until "Lugar com vento."
        pause 1.0
        $ rw_merc_t = rw_merc_desenhado()
        $ rw_movimento_marco = (rw_movimento_marco[0] - 30, rw_movimento_marco[1], 1.0)
        pause 0.4
        assert eval rw_merc_t < rw_merc_desenhado() < rw_merc_t + 1.5

    testcase horas_no_mesmo_lugar:
        # Meia precisão guarda pouco: as fases voltam ao começo sem salto.
        run Jump("rw_mercado_fundo")
        pause until "Ilustração de sempre."
        $ rw_ciclo = 200 * math.pi
        advance until "Lugar com vento."
        $ rw_movimento_marco = (rw_movimento_marco[0], 7200.0, 1.0)
        pause 0.4
        assert eval 0 <= rw_merc_desenhado() < rw_ciclo
        assert eval 0 <= rw_merc_vivo().modelo.uniforms["u_rw_perto"][3] < 2048

    testcase escolha_sem_lugar_vivo:
        run Jump("rw_mercado_sem_vida")
        pause until screen "choice"
        pause 0.4
        assert eval rw_movimento_pausas == set() and rw_movimento_marco == (0.0, 0.0, 1.0)
        click "Seguir pela rua"
        pause until "Rua parada."
        assert eval rw_movimento_marco == (0.0, 0.0, 1.0)

    testcase driver_recusa_o_programa:
        run Jump("rw_mercado_fundo")
        pause until "Ilustração de sempre."
        pause 0.2
        keysym "K_h"
        pause 0.2
        $ rw_merc_base = rw_merc_foto()
        keysym "K_h"
        $ rw_merc_recusa(True)
        advance until "Lugar com vento."
        pause 0.2
        keysym "K_h"
        pause 0.2
        $ rw_merc_a = rw_merc_foto()
        $ rw_merc_recusa(False)
        assert eval rw_merc_vivo().falhou
        assert eval rw_merc_a == rw_merc_base
        keysym "K_h"

    testcase escolha_para:
        # As duas últimas são da frente 1D e chegam na junção.
        assert eval all(renpy.has_screen(tela) for tela in RW_MOVIMENTO_TELAS[:-2])
        run Jump("rw_mercado_fundo")
        pause until "Ilustração de sempre."
        advance until "Lugar com vento."
        pause 1.0
        advance until screen "choice"
        pause 0.6
        $ rw_merc_t = rw_merc_tempo()
        $ rw_merc_a = rw_merc_foto()
        # Parado não pede quadro novo.
        $ rw_merc_n = RwAmbiente.quadros
        pause 0.6
        assert eval RwAmbiente.quadros == rw_merc_n
        assert eval rw_merc_tempo() == rw_merc_t and rw_merc_t > 0.5
        assert eval rw_merc_foto() == rw_merc_a
        click "Olhar as bancas"
        pause until "Depois da escolha."
        pause 0.6
        assert eval rw_merc_t < rw_merc_tempo() < rw_merc_t + 5

    testcase salvar_carregar_voltar:
        run Jump("rw_mercado_fundo")
        pause until "Ilustração de sempre."
        advance until "Lugar com vento."
        pause 1.5
        advance until screen "choice"
        pause 0.5
        $ rw_merc_t = rw_merc_tempo()
        run FileSave("evo_mercado", confirm=False)
        pause 0.3
        run Rollback()
        pause until "Lugar com vento."
        pause 0.2
        $ rw_merc_a = rw_merc_tempo()
        pause 0.5
        assert eval rw_merc_tempo() > rw_merc_a
        assert eval not rw_merc_vivo().chegando
        # Como num jogo recém-aberto: o relógio daqui não sobrevive ao processo.
        $ RW_RELOGIO.agora = 0.0
        run FileLoad("evo_mercado", confirm=False)
        pause until screen "choice"
        pause 0.5
        assert eval rw_merc_vivo() is not None and not rw_merc_vivo().chegando
        $ rw_merc_t = rw_merc_tempo()
        pause 0.4
        assert eval rw_merc_tempo() == rw_merc_t
        click "Entrar agora"
        pause until "Depois da escolha."
        # O relógio do motor recomeça ao carregar; o lugar não pode ficar congelado por causa disso.
        pause 0.6
        assert eval rw_merc_t < rw_merc_tempo() < rw_merc_t + 5
        run FileDelete("evo_mercado", confirm=False)

    testcase engasgo_nao_recomeca:
        # Um aparelho que trava por mais de um segundo não pode sumir com o bando nem trocar as pétalas de lugar.
        run Jump("rw_mercado_fundo")
        pause until "Ilustração de sempre."
        advance until "Lugar com vento."
        pause 1.6
        assert eval rw_merc_vivo().bando is not None
        $ rw_merc_a = (id(rw_merc_vivo().bando), id(rw_merc_vivo().soltas))
        $ __import__("time").sleep(1.3)
        pause 0.3
        assert eval rw_merc_a == (id(rw_merc_vivo().bando), id(rw_merc_vivo().soltas))

    testcase trajeto_adianta_as_camadas:
        # Pela hora de chegar, e não pela de sair.
        parameter hora = [18, 19]
        $ rw_merc_hora = hora
        $ renpy.free_memory()
        run Jump("rw_mercado_trajeto")
        pause until "No caminho."
        # Com a máquina cheia, carregar leva mais que um instante.
        pause until eval rw_merc_guardada("mov_mercado_camadas") and rw_merc_guardada("mov_soltas") timeout 10
        pause 0.5
        assert eval rw_merc_guardada("mov_mercado_camadas") and rw_merc_guardada("mov_nuvens") and rw_merc_guardada("mov_soltas")
        assert eval rw_merc_guardada("mercado_exterior_noite") == (hora == 19)
        assert eval rw_merc_guardada("mercado_exterior_dia") == (hora == 18)

    testcase bando_logo_na_chegada:
        # O bando entra voando pela borda, e não no meio do céu; perto dos 2 s já está no quadro.
        $ rw_merc_hora = 15
        run Jump("rw_mercado_chegada")
        pause until eval rw_merc_vivo() and rw_merc_vivo().bando
        assert eval rw_merc_vivo().bando.x < rw_merc_borda() + 15
        pause until screen "cenario_endereco"
        pause 1.4
        assert eval rw_merc_borda() + 60 < rw_merc_vivo().bando.x < rw_merc_borda() + 500

    testcase falha_mostra_ilustracao:
        run Jump("rw_mercado_fundo")
        pause until "Ilustração de sempre."
        pause 0.4
        keysym "K_h"
        pause 0.4
        $ rw_merc_base = rw_merc_foto()
        keysym "K_h"
        advance until "Lugar com vento."
        $ rw_merc_vivo().imagens = []
        $ rw_merc_vivo().modelo = None
        pause 0.4
        keysym "K_h"
        pause 0.4
        assert eval rw_merc_vivo().falhou
        assert eval rw_merc_foto() == rw_merc_base
        keysym "K_h"

testsuite evo_mercado_sequencia:
    enabled False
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

    testcase sequencia:
        parameter hora = [10, 21]
        $ rw_merc_hora = hora
        run Jump("rw_mercado_chegada")
        pause until screen "cenario_endereco"
        screenshot rw_insp.cap("mercado_%d_0" % hora)
        pause 0.6
        screenshot rw_insp.cap("mercado_%d_1" % hora)
        pause 0.6
        screenshot rw_insp.cap("mercado_%d_2" % hora)
        pause 2.0
        screenshot rw_insp.cap("mercado_%d_3" % hora)
        pause 1.0
        screenshot rw_insp.cap("mercado_%d_4" % hora)
        pause 2.0
        screenshot rw_insp.cap("mercado_%d_5" % hora)
        # De dia o bando já está longe da borda; à noite não passa nenhum.
        pause 4.0
        screenshot rw_insp.cap("mercado_%d_6" % hora)
