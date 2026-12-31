# Quem põe o aplicativo no ar é a cena, não a virada da semana (C07). O piloto joga a cena e cada
# fala anota se a versão já estava no ar.
init python in rw_publicacao:
    from store import store, config

    # Fora dos saves e do voltar.
    _constant = True
    falas, medir, parada = [], None, None

    def anotar(h):
        global parada
        # O Ren'Py avisa duas vezes: "current" quando a fala aparece e de novo quando termina.
        if medir and h.kind != "current":
            falas.append((h.what, bool(medir())))
        elif medir and parada and parada in h.what:
            # O piloto larga o jogo com esta fala na tela.
            parada = None
            store.autopiloto.desligar()

    config.history_callbacks.append(anotar)

    def preparar(rota, semana, medida, parar_em=None):
        global medir, parada
        falas[:] = []
        medir, parada = medida, parar_em
        store.chosen_job, store.agenda_semana_atual = rota, semana

    def em_volta(trecho):
        """O estado na fala do acontecimento e na fala seguinte. None enquanto a cena não chega lá."""
        i = next((i for i, (texto, _no_ar) in enumerate(falas) if trecho in texto), None)
        return None if i is None or i + 1 >= len(falas) else (falas[i][1], falas[i + 1][1])

    def em(trecho):
        return next((no_ar for texto, no_ar in falas if trecho in texto), None)

testsuite evo_publicacao:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 40
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        $ autopiloto.desligar()
        $ rw_publicacao.medir = rw_publicacao.parada = None

    testcase envio_para_as_lojas:
        parameter escolha = ["Peço à Lorena", "Tento resolver por conta própria"]
        $ rw_publicacao.preparar("startup", 7, lambda: st_granago_revisao)
        $ autopiloto.ligar("startup", "primeira", forcar=[escolha], mapa="pular")
        run Jump("st_17_testes_seguranca")
        pause until eval rw_publicacao.em("Fim da Semana 7") is not None
        assert eval st_bug_adiado == (escolha == "Tento resolver por conta própria")
        assert eval rw_publicacao.em("Ainda tem gente online") is False and rw_publicacao.em("Fim da Semana 7") is True

    testcase granago_no_ar:
        parameter (conta, trecho) = [(True, "Às 16h, a loja do Google aprova"), (False, "Davi termina o ajuste no fim da tarde")]
        $ rw_publicacao.preparar("startup", 8, lambda: rw_fase_produto("startup", 8)["desde"] == 8)
        $ st_d17_exclusao = conta
        $ st_enviar_revisao()
        $ autopiloto.ligar("startup", "primeira", mapa="pular")
        run Jump("st_18_lancamento")
        pause until eval rw_publicacao.em_volta(trecho)
        assert eval rw_publicacao.em_volta(trecho) == (False, True)

    testcase byebyefumo_no_ar:
        $ rw_publicacao.preparar("saude", 8, lambda: rw_fase_produto("saude", 8)["desde"] == 8)
        $ autopiloto.ligar("saude", "primeira", mapa="pular")
        run Jump("scene_20_deploy_final")
        pause until eval rw_publicacao.em_volta("Deploy realizado com sucesso")
        assert eval rw_publicacao.em_volta("Deploy realizado com sucesso") == (False, True)

    testcase compasso_no_ar:
        parameter acordo = ["investigar_agora", ""]
        $ rw_publicacao.preparar("corporativo", 8, lambda: rw_fase_produto("corporativo", 8)["desde"] == 8)
        $ co_negociacao_opcao = acordo
        $ autopiloto.ligar("corporativo", "primeira", mapa="pular")
        run Jump("co_18_implantacao_avaliacao")
        pause until eval rw_publicacao.em_volta("às 3h52, o Compasso é ligado")
        assert eval rw_publicacao.em_volta("às 3h52, o Compasso é ligado") == (False, True)
        assert eval rw_fase_produto("corporativo", 8)["piloto"] == (acordo == "investigar_agora")

    # Salva com a fala do acontecimento na tela, recarrega, segue, e salva de novo já com tudo no ar.
    testcase recarregar_no_meio_da_cena:
        parameter (rota, semana, cena, trecho) = [
            ("startup", 7, "st_17_testes_seguranca", "Davi envia a 1.0 para as lojas"),
            ("startup", 8, "st_18_lancamento", "Às 16h, a loja do Google aprova"),
            ("saude", 8, "scene_20_deploy_final", "Deploy realizado com sucesso"),
            ("corporativo", 8, "co_18_implantacao_avaliacao", "às 3h52, o Compasso é ligado")]
        python:
            st_d17_exclusao = True
            if semana == 8:
                rw_publicacao.preparar(rota, 8, lambda: store.chosen_job and rw_fase_produto(store.chosen_job, 8)["desde"] == 8, trecho)
                st_enviar_revisao()
            else:
                rw_publicacao.preparar(rota, 7, lambda: st_granago_revisao, trecho)
            autopiloto.ligar(rota, "primeira", mapa="pular")
        run Jump(cena)
        pause until eval rw_publicacao.parada is None
        pause until screen "say"
        assert eval not rw_publicacao.medir()
        run FileSave("evo_publicacao", confirm=False)
        advance until eval rw_publicacao.medir()
        run FileLoad("evo_publicacao", confirm=False)
        pause until eval not rw_publicacao.medir()
        pause until screen "say"
        assert eval trecho in _history_list[-1].what
        advance until eval rw_publicacao.medir()
        pause until screen "say"
        run FileSave("evo_publicacao", confirm=False)
        run MainMenu(confirm=False)
        pause until screen "main_menu"
        assert eval not rw_publicacao.medir()
        run FileLoad("evo_publicacao", confirm=False)
        pause until screen "say"
        assert eval rw_publicacao.medir()
        run FileDelete("evo_publicacao", confirm=False)
