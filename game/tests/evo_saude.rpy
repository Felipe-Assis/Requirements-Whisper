# Frente 3B: o que se joga na Saúde (H15, J02, H11, C07 na história, P11, J14).
init python in rw_evo_sa:
    import store

    def modo(maior=False, so_texto=False, parado=False):
        import renpy.test.testsettings as ts
        ts._test.timeout = 60
        store.persistent.texto_maior = maior
        store.persistent.rw_so_texto = so_texto
        store._preferences.text_cps = 0
        store._preferences.transitions = 0 if parado else 2
        renpy.set_physical_size((1920, 1080))

    def falou(trecho):
        """A frase já passou pelo histórico ou está na tela agora."""
        tela = renpy.get_screen("say")
        agora = (tela.scope.get("what") or "") if tela else ""
        return trecho in agora or any(trecho in (h.what or "") for h in store._history_list)

testsuite evo_saude:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ rw_evo_sa.modo()
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"

    after testcase:
        $ rw_evo_sa.modo()

    # H15 ----------------------------------------------------------------
    testcase telefone_cada_ponto:
        parameter caso = [("ficha", "sa_ponto_ficha", "Eu já tinha digitado tudo"), ("salvar", "sa_ponto_salvar", "Nele eu nem cheguei"), ("aviso", "sa_ponto_aviso", "o que eu digitei some")]
        run Jump("saude_telefone")
        advance until screen "chamada_recebida_aviso"
        assert eval renpy.get_screen("chamada_recebida_aviso").scope["atendida"] is False
        advance until screen "choice"
        click "O que você estava fazendo na hora?"
        advance until screen "sa_apontar"
        click id caso[1]
        pause until screen "say"
        assert eval saude_telefone_ponto == caso[0]
        advance until eval rw_evo_sa.falou(caso[2])

    testcase telefone_salva_no_meio:
        run Jump("saude_telefone")
        advance until screen "choice"
        click "O que apareceu na tela?"
        advance until screen "sa_apontar"
        run FileSave("evo_sa_tel", confirm=False)
        click id "sa_ponto_aviso"
        pause until screen "say"
        assert eval saude_telefone_ponto == "aviso"
        run FileLoad("evo_sa_tel", confirm=False)
        pause until screen "sa_apontar"
        assert eval saude_telefone_ponto == ""
        click id "sa_ponto_salvar"
        pause until screen "say"
        assert eval saude_telefone_ponto == "salvar"
        run Rollback()
        pause until screen "sa_apontar"
        assert eval saude_telefone_ponto == ""
        run FileDelete("evo_sa_tel", confirm=False)

    testcase telefone_teclado:
        run Jump("saude_telefone")
        advance until screen "choice"
        click "Já tinha acontecido antes?"
        advance until screen "sa_apontar"
        keysym "K_DOWN"
        keysym "K_DOWN"
        assert eval renpy.display.focus.get_focused() is not None
        keysym "K_RETURN"
        pause until screen "say"
        assert eval saude_telefone_ponto in ("ficha", "salvar", "aviso")

    testcase telefone_volta_na_reuniao:
        parameter resposta = ["Na conversa com quem usa, antes de fazer", "Na especificação, escrevendo o que acontece se a pessoa parar no meio", "Nos testes, largando uma ficha pela metade"]
        $ saude_telefone_ponto = "ficha"
        run Jump("scene_3_reuniao_inicial")
        advance until screen "choice"
        click expression resposta
        advance until screen "choice"
        assert eval rw_evo_sa.falou("Quanto mais cedo, menos coisa pra refazer")

    testcase telefone_capturas:
        parameter modo = [(False, False), (True, False), (False, True)]
        $ rw_evo_sa.modo(maior=modo[0], so_texto=modo[1])
        $ sufixo = "_so_texto" if modo[1] else ""
        run Jump("saude_telefone")
        advance until screen "chamada_recebida_aviso"
        pause 1.0
        screenshot rw_insp.cap("h15_1_toca" + sufixo, modo[0])
        advance until screen "choice"
        pause 0.5
        screenshot rw_insp.cap("h15_2_pergunta" + sufixo, modo[0])
        click "O que apareceu na tela?"
        advance until screen "sa_apontar"
        pause 1.3
        screenshot rw_insp.cap("h15_3_aponta" + sufixo, modo[0])
        click id "sa_ponto_aviso"
        pause until screen "say"
        pause 0.5
        screenshot rw_insp.cap("h15_4_resposta" + sufixo, modo[0])
