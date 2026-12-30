# M02 e M06 na chegada do Mercado das Oficinas. Com RW_INSPECAO_DIR, o caso "sequencia" guarda os quadros.
label rw_mercado_chegada:
    $ set_time(rw_merc_hora, 0)
    call cenario_chegada("mercado", forcar=True) from _rw_mercado_chegada
    "Dentro do Mercado."
    call cenario_chegada("mercado", forcar=True) from _rw_mercado_de_novo
    "Fim da visita."
    return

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

init python:
    def rw_merc_foto():
        return renpy.screenshot_to_bytes(None)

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
    after testcase:
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 0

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

    testcase avancar_corta_e_repete:
        parameter hora = [10, 21]
        $ rw_merc_hora = hora
        run Jump("rw_mercado_chegada")
        pause until screen "cenario_endereco"
        pause 0.3
        assert eval rw_merc_vivo() is not None and rw_merc_vivo().noite == (hora == 21)
        assert eval rw_merc_tempo() < 3.4
        keysym "K_RETURN"
        pause until "Dentro do Mercado."
        assert eval cenarios_fachadas_vistas == [("mercado", time_period())]
        pause 1.0
        advance until screen "cenario_endereco"
        pause 0.3
        assert eval rw_merc_tempo() < 1.5
        keysym "K_RETURN"
        pause until "Fim da visita."
        assert eval len(cenarios_fachadas_vistas) == 1

    testcase escolha_para:
        run Jump("rw_mercado_fundo")
        pause until "Ilustração de sempre."
        advance until "Lugar com vento."
        pause 1.0
        advance until screen "choice"
        pause 0.6
        $ rw_merc_t = rw_merc_tempo()
        $ rw_merc_a = rw_merc_foto()
        pause 0.6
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
        parameter hora = [17, 18]
        $ rw_merc_hora = hora
        $ renpy.free_memory()
        run Jump("rw_mercado_trajeto")
        pause until "No caminho."
        pause 1.5
        assert eval rw_merc_guardada("mov_mercado_nuvens") and rw_merc_guardada("mov_soltas")
        assert eval rw_merc_guardada("mercado_exterior_noite") == (hora == 18)
        assert eval rw_merc_guardada("mercado_exterior_dia") == (hora == 17)

    testcase bando_logo_na_chegada:
        # O céu entra no quadro perto dos 2 s: o bando já precisa estar nele, fora do painel.
        run Jump("rw_mercado_chegada")
        pause until screen "cenario_endereco"
        pause 2.2
        assert eval 700 < rw_merc_vivo().bando.x < 1100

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
        # O bando sai de trás do painel por volta dos 9 s; à noite não passa nenhum.
        pause 4.0
        screenshot rw_insp.cap("mercado_%d_6" % hora)
