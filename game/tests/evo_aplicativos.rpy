# Os aplicativos da história no celular e no notebook. A tela lê a partida; só a mesa da Copa, a planilha
# e a senha do portal guardam alguma coisa. Capturas em RW_INSPECAO_DIR.
label rw_apl_parada:
    "Parada dos aplicativos."
    "Depois da parada."
    jump rw_apl_parada

label rw_apl_tela:
    $ hud_avisos_limpar()
    $ renpy.call_screen("app_" + rw_apl_app[0], aparelho=rw_apl_app[1])
    return

default rw_apl_app = ("copa", "celular")

init python:
    def rw_apl_semana(n, rota="saude"):
        store.chosen_job = rota
        im_iniciar(n)
        store.agenda_semana_atual = n


testsuite evo_aplicativos:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
            renpy.set_physical_size((1920, 1080))
            _preferences.text_cps = 0
            _preferences.transitions = 0
            persistent.texto_maior = False
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ favores_dados = {}
        $ favores_aceitos = {}
        $ favores_itens = {}
        run Jump("rw_apl_parada")
        pause until "Parada dos aplicativos."

    after testcase:
        $ persistent.texto_maior = False

    testcase copa_no_celular:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_apl_semana(3)
        $ favor_iniciar("copa_aterro")
        $ copa_alterar("politica", "ordem_completos")
        $ copa_alterar("botao", "Enviar pedido")
        $ rw_apl_app = ("copa", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        $ rw_apl_antes = copa_estado()
        click id "copa_app_pedir"
        pause 0.1
        assert "Pedido recebido"
        screenshot rw_insp.cap("copa_celular_s3", maior)
        click id "copa_app_rodadas"
        assert "Ainda sem tabela"
        assert eval copa_estado() == rw_apl_antes
        keysym "K_ESCAPE"
        pause until not screen "app_copa"

        # Quem não foi à conferência encontra a tabela que os três publicaram.
        $ rw_apl_semana(6)
        $ rw_apl_app = ("copa", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        assert "Segunda rodada no sábado"
        click id "celular_voltar"
        pause until not screen "app_copa"

        python:
            _rw_s = copa_estado()
            _rw_s.update(publica=1)
            copa_gravar(_rw_s)
            copa_preparar_revisao()
        $ rw_apl_app = ("copa", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        assert "Só a organização vê"
        assert "sem resposta"
        screenshot rw_insp.cap("copa_celular_s6_antes", maior)
        keysym "K_ESCAPE"
        pause until not screen "app_copa"
        python:
            copa_confirmar_recebimento("D", "Renato")
            copa_alterar("formato", "comparacao_curta")
            assert copa_publicar(2, "teste")
        $ rw_apl_app = ("copa", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        assert "Mudou das 14h para as 16h"
        screenshot rw_insp.cap("copa_celular_s6", maior)
        if eval maior:
            scroll amount 20 id "copa_app_rolagem"
            pause 0.1
        click id "copa_app_velha"
        pause 0.1
        assert "Esta tabela foi substituída"
        screenshot rw_insp.cap("copa_celular_s6_velha", maior)
        click id "copa_app_rodadas"
        pause 0.1
        screenshot rw_insp.cap("copa_celular_rodadas", maior)
        click id "copa_app_regras"
        pause 0.1
        screenshot rw_insp.cap("copa_celular_regras", maior)
        keysym "K_ESCAPE"
        pause until not screen "app_copa"
        $ rw_apl_semana(8)
        $ rw_apl_app = ("copa", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        assert "As três rodadas terminaram"
        screenshot rw_insp.cap("copa_celular_s8", maior)

    testcase copa_no_notebook:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_apl_semana(3)
        $ favor_iniciar("copa_aterro")
        $ copa_alterar("politica", "janela_sorteio")
        $ rw_apl_app = ("copa", "notebook")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        click id "copa_app_adultos_4"
        pause 0.1
        assert "Falta gente. Fica pendente e não ocupa vaga. Eu aviso o que falta."
        click id "copa_app_adultos_6"
        click id "copa_app_quinto"
        pause 0.1
        assert "Está completo. Entra no sorteio com os outros quando o prazo fechar."
        screenshot rw_insp.cap("copa_notebook_s3", maior)
        keysym "K_ESCAPE"
        pause until not screen "app_copa"

        # A conferência começou e ficou guardada: o segundo jogo anda de verdade.
        $ rw_apl_semana(4)
        $ copa_testar("cinco")
        $ rw_apl_app = ("copa", "notebook")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        assert "Os dois jogos estão na mesma hora, e o campo é um só."
        screenshot rw_insp.cap("copa_notebook_s4", maior)
        click id "copa_app_hora_900"
        pause 0.1
        assert "Aí já passou da nossa reserva. Ela vai das 14h às 15h."
        click id "copa_app_hora_870"
        pause 0.1
        assert eval copa_estado()["segundo_horario"] == 870 and copa_estado()["publica"] == 0
        keysym "K_ESCAPE"
        pause until not screen "app_copa"

        $ rw_apl_semana(6)
        python:
            _rw_s = copa_estado()
            _rw_s.update(publica=1)
            copa_gravar(_rw_s)
            copa_preparar_revisao()
        $ rw_apl_app = ("copa", "notebook")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        click id "copa_app_jogo_0"
        click id "copa_app_hora_960"
        pause 0.1
        assert "Cabe um. Falta mudar o outro jogo também."
        screenshot rw_insp.cap("copa_notebook_s6", maior)
        click id "copa_app_jogo_1"
        click id "copa_app_hora_990"
        click id "copa_app_ligar"
        click id "copa_app_comparacao_curta"
        pause 0.1
        assert eval copa_regua(2) == [960, 990] and copa_estado()["recebimentos"]["D"] == "Renato"
        assert eval copa_estado()["formato"] == "comparacao_curta" and copa_estado()["publica"] == 1
        assert eval not copa_impedimentos(2)
        screenshot rw_insp.cap("copa_notebook_s6_pronto", maior)
        keysym "K_ESCAPE"
        pause until not screen "app_copa"
        $ rw_apl_semana(7)
        $ rw_apl_app = ("copa", "notebook")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        assert not id "copa_app_ligar"
        screenshot rw_insp.cap("copa_notebook_s7", maior)

    testcase copa_salva_carrega_e_volta:
        $ rw_apl_semana(4)
        $ favor_iniciar("copa_aterro")
        $ copa_testar("cinco")
        advance until "Depois da parada."
        $ rw_apl_app = ("copa", "notebook")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        click id "copa_app_hora_870"
        pause 0.1
        run FileSave("evo_aplicativos", confirm=False)
        click id "copa_app_hora_900"
        pause 0.1
        assert eval copa_estado()["segundo_horario"] == 900
        run FileLoad("evo_aplicativos", confirm=False)
        pause until eval copa_estado()["segundo_horario"] == 870
        run FileDelete("evo_aplicativos", confirm=False)
