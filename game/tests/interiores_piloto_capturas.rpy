# Capturas dos 4 fundos integrados (consultório dia/noite, quarto manhã/noite) com as camadas reais do motor.
# Opt-in: só roda pelo nome, e as imagens vão para fora do repositório.
#
# FIXTURES DE HORÁRIO PREPARADO, NÃO CENAS CANÔNICAS INÉDITAS: o relógio (14h, 19h, 8h) e a semana são
# ajustados só para o fundo certo aparecer; as telas, os labels e as ações são os do jogo. Nada aqui muda
# o runtime nem cria uma cena nova na história.
#
#   $env:RW_INSPECAO_FASE = "bg_integracao"
#   & "<sdk>\\lib\\py3-windows-x86_64\\python.exe" "<sdk>\\renpy.py" "<projeto>" test interiores_piloto_capturas --savedir "<pasta>" --overwrite-screenshots
#
# Cada caso fecha antes a CG do T1 (o primeiro say do jogo é o T1 com a CG aberta), e confere que nenhuma
# CG ficou na camada "cg" ao capturar.

init python:
    def rw_ipc_sem_cg():
        return store.cg_ativa is None and not renpy.get_showing_tags("cg")

    def rw_ipc_npc_do_consultorio():
        # A médica que está na cena real do ambulatório (im_saude_s4_observar_ambulatorio).
        renpy.show("doutora_1 neutral", at_list=[right_zoom])

    def rw_ipc_favores_no_quarto():
        # Mesma preparação de favores_integracao.quarto_guarda_o_objeto...: dois presentes deixados no quarto.
        for fid, item in (("foto_joice", "foto_joice_bilhete"), ("varal_chuva", "varal_impressao"), ("portfolio", "nara_zine")):
            favor_iniciar(fid)
            favor_entregar(fid, item)
        favor_escolher("foto_joice", "destino_presente", "quarto")
        favor_escolher("varal_chuva", "destino_impressao", "quarto")

init 11 python:
    rw_ipc_hud_avisar_original = hud_avisar

    def rw_ipc_hud_mudo(dados):
        return None

default rw_ipc_tempo = "manha"
default rw_ipc_depois = False

testsuite interiores_piloto_capturas:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            renpy._rw_ipc_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
            ts._test.timeout = 120
            persistent.vida_movimento = True
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    after testcase:
        python hide:
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._rw_ipc_prefs
            del renpy._rw_ipc_prefs
            store.hud_avisar = rw_ipc_hud_avisar_original

    # Consultório (S6 e ambulatório): a fonte da observação sobre a mesa, com a médica da cena real; depois a nota aberta.
    testcase consultorio_fonte_e_npc:
        parameter noite = [False, True]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False)
        $ rw_interior_evidencia = "saude_ficha"
        $ rw_interior_preparar("saude_ficha", noite)
        $ rw_ipc_npc_do_consultorio()
        run Jump("rw_teste_interior_fluxo")
        pause until screen "interior_observar"
        pause 0.3
        assert eval rw_ipc_sem_cg()
        screenshot rw_insp.cap("consultorio_" + ("noite" if noite else "dia") + "_fonte_npc", maior)
        click id "interior_objeto"
        pause 0.3
        screenshot rw_insp.cap("consultorio_" + ("noite" if noite else "dia") + "_fonte_nota", maior)

    # Consultório: bloco e garrafa nos apoios da mesa (tela real "Objetos desta sala").
    testcase consultorio_bloco_e_garrafa:
        parameter noite = [False, True]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False)
        $ rw_exploracao_preparar("ambulatorio")
        $ set_time(19 if noite else 14, 0)
        run Show("interior_explorar", sala="ambulatorio")
        pause until screen "interior_explorar"
        click id "interior_lista_bloco"
        pause 0.3
        assert eval rw_ipc_sem_cg()
        screenshot rw_insp.cap("consultorio_" + ("noite" if noite else "dia") + "_bloco", maior)
        click id "interior_lista_garrafa"
        pause 0.3
        screenshot rw_insp.cap("consultorio_" + ("noite" if noite else "dia") + "_garrafa", maior)

    # Quarto, fluxo real da abertura: pegar o notebook, o celular e a cena depois (a CG do T1 fecha sozinha no roteiro).
    testcase quarto_pegar_no_fluxo_real:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Start()
        advance until screen "choice"
        click "Ver a manhã"
        advance until screen "choice"
        click "Desligar o despertador"
        click "Pôr um pé no chão"
        click "Levantar"
        advance until screen "quarto_objetos"
        pause 0.3
        assert eval rw_ipc_sem_cg()
        screenshot rw_insp.cap("quarto_manha_pegar_celular", maior)
        click id "quarto_obj_celular"
        advance until screen "choice"
        click "Levantar a lista"
        advance until screen "choice"
        click "Apontar o celular"
        advance until screen "quarto_objetos"
        pause 0.3
        assert eval rw_ipc_sem_cg()
        screenshot rw_insp.cap("quarto_manha_pegar_notebook", maior)
        click id "quarto_obj_notebook"
        advance until "O bloco de notas e a caneta azul"
        pause 0.3
        assert eval rw_ipc_sem_cg()
        screenshot rw_insp.cap("quarto_manha_depois_de_pegar", maior)

    # Quarto manhã/noite: bloco e garrafa nos apoios da mesa e do criado-mudo.
    testcase quarto_bloco_e_garrafa:
        parameter noite = [False, True]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False)
        $ rw_exploracao_preparar("quarto")
        $ set_time(19 if noite else 8, 0)
        run Show("interior_explorar", sala="quarto")
        pause until screen "interior_explorar"
        click id "interior_lista_garrafa"
        pause 0.3
        assert eval rw_ipc_sem_cg()
        screenshot rw_insp.cap("quarto_" + ("noite" if noite else "manha") + "_explorar", maior)

    # Quarto manhã/noite: recompensas dos favores à vista (antes de deixar nada e depois de deixar três).
    testcase quarto_recompensas_antes_e_depois:
        parameter noite = [False, True]
        parameter depois = [False, True]
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False)
        run Hide("quarto_ambiente")
        $ rw_ipc_depois = depois
        $ rw_ipc_tempo = "noite" if noite else "manha"
        $ set_time(19 if noite else 8, 0)
        if eval rw_ipc_depois:
            # Só para a captura: os avisos "favor aceito" e "na mochila" cobririam o canto do fundo, então o
            # HUD não enfileira nada enquanto os favores são preparados. As ações do jogo e seus efeitos são os mesmos.
            $ hud_avisar = rw_ipc_hud_mudo
            $ rw_ipc_favores_no_quarto()
            run Hide("favor_aceito_aviso")
            $ im_semana_atual = 5
            $ im_local = "favor_quarto"
            run Show("favor_explorar", sala="favor_quarto")
            pause until screen "favor_explorar"
            click id "favor_lista_nara_zine"
            click id "favor_mover_item"
            run Hide("favor_explorar")
            $ hud_avisar = rw_ipc_hud_avisar_original
            assert eval len(favor_quarto_desenho()) == 3
        else:
            assert eval len(favor_quarto_desenho()) == 0
        run Function(renpy.scene)
        run Function(renpy.show, "bg quarto_noite" if noite else "bg quarto_manha")
        run Hide("say")
        pause 0.4
        assert eval not renpy.get_screen("hud_avisos") and not hud_fila.itens
        assert eval rw_ipc_sem_cg()
        screenshot rw_insp.cap("quarto_" + rw_ipc_tempo + "_recompensas_" + ("depois" if depois else "antes"))
