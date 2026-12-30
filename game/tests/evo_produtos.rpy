# Os aplicativos das três empresas nos quatro momentos (C07). As capturas ficam numa suíte
# à parte, desligada, com destino em RW_INSPECAO_DIR.
label rw_teste_evo_produtos:
    "Antes de usar."
    call screen app_empresa(aparelho="notebook")
    "Depois de usar."
    return

init python in rw_produtos:
    from store import store, _

    def preparar(rota, semana, versao="A"):
        """Uma partida que chegou até a semana, com os aplicativos já apresentados."""
        store.chosen_job = rota
        store.agenda_semana_atual = semana
        store.st_viu_duplicado = True
        store.contato_doutora_2 = True
        store.rw_app_apresentar("chegada_" + rota, rota, 1)
        if semana >= 6 and rota == "startup":
            store.st_candidata_original = versao
            store.rw_app_apresentar("copia_rafa", rota, 6)
        if semana == 8:
            if rota == "startup":
                store.st_enviar_revisao()
                store.st_liberar_granago()
            store.rw_app_apresentar("implantacao_compasso", rota, 8)
            store.rw_app_apresentar("publicacao_byebyefumo", rota, 8)

    LADOS = {"startup": "app_st_lados", "saude": "app_sa_lados", "corporativo": "app_co_lados", "sgc": "app_sgc_lados"}

    def vista(rota, aparelho="notebook", momento=None, lado=None):
        return store.app_vista("corporativo" if rota == "sgc" else rota, aparelho, getattr(store, LADOS[rota]), momento, lado)

    def usar(rota, *toques, **lugar):
        operar = {"startup": store.app_st_operar, "saude": store.app_sa_operar}.get(rota, store.app_co_operar)
        for toque in toques:
            store.app_usar(vista(rota, **lugar), operar, *(toque if isinstance(toque, tuple) else (toque,)))
        return vista(rota, **lugar)["uso"]

    def textos(tela):
        """Tudo o que está escrito na tela aberta, tenha foco ou não."""
        from renpy.text.text import Text
        achados = []
        store.renpy.get_screen(tela).visit_all(
            lambda d: achados.append("".join(str(t) for t in d.text)) if isinstance(d, Text) else None)
        return " | ".join(achados)

    def total(uso):
        return sum(l["valor"] for l in uso["linhas"])

    def historia():
        """O que os aplicativos não podem mexer."""
        nomes = [n for n in vars(store) if n.startswith((
            "st_", "co_", "sa_", "amizade_", "contato_", "disponivel_", "game_", "im_", "agenda_",
            "registros", "decis", "pistas", "projeto", "saude_"))]
        return {n: repr(getattr(store, n)) for n in nomes
                if isinstance(getattr(store, n), (int, str, list, dict, set, tuple, type(None)))}

testsuite evo_produtos:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    # Abre pela tela, toca, salva com o aplicativo aberto, mexe mais, carrega e volta.
    testcase salvar_carregar_voltar:
        parameter (rota, semana, versao, toques) = [
            ("startup", 2, "A", ("app_tunel", "app_lancar")),
            ("startup", 3, "A", ("app_excluir_AL-18", "app_confirmar")),
            ("startup", 6, "A", ("app_excluir_AL-18", "app_cancelar")),
            ("startup", 6, "B", ("app_excluir_AL-18", "app_confirmar")),
            ("startup", 8, "A", ("app_excluir_AL-18", "app_cancelar")),
            ("startup", 8, "B", ("app_excluir_AL-18", "app_confirmar")),
            ("saude", 2, "A", ("app_abrir", "app_preencher")),
            ("saude", 3, "A", ("app_abrir", "app_preencher")),
            ("saude", 6, "A", ("app_abrir", "app_queda")),
            ("saude", 8, "A", ("app_abrir", "app_campo_documento")),
            ("corporativo", 2, "A", ("app_chamado_48213", "app_voltar")),
            ("corporativo", 3, "A", ("app_chamado_48213", "app_reabrir")),
            ("corporativo", 6, "A", ("app_chamado_48213", "app_resolver")),
            ("corporativo", 8, "A", ("app_chamado_48213", "app_reabrir"))]
        run Jump("rw_teste_evo_produtos")
        pause until "Antes de usar."
        $ rw_produtos.preparar(rota, semana, versao)
        advance until screen "app_empresa"
        click id toques[0]
        click id toques[1]
        $ renpy._rw_uso = repr(rw_app_uso)
        assert eval len(rw_app_uso) == 1
        run FileSave("evo_produtos", confirm=False)
        click id "app_recomecar"
        assert eval rw_app_uso == {}
        run FileLoad("evo_produtos", confirm=False)
        pause until screen "app_empresa"
        assert eval repr(rw_app_uso) == renpy._rw_uso
        click id "notebook_voltar"
        pause until "Depois de usar."
        run Rollback()
        pause until screen "app_empresa"
        run Rollback()
        pause until "Antes de usar."
        assert eval rw_app_uso == {}
        run FileDelete("evo_produtos", confirm=False)

    testcase esc_fecha_a_pergunta_e_depois_o_aplicativo:
        run Jump("rw_teste_evo_produtos")
        pause until "Antes de usar."
        $ rw_produtos.preparar("startup", 6, "B")
        advance until screen "app_empresa"
        click id "app_excluir_AL-18"
        pause until id "app_confirmar"
        keysym "K_ESCAPE"
        pause until not id "app_confirmar"
        assert screen "app_empresa"
        assert eval rw_produtos.total(rw_produtos.vista("startup")["uso"]) == 10000
        keysym "K_ESCAPE"
        pause until "Depois de usar."

    testcase granago_quatro_momentos:
        python:
            r = rw_produtos
            r.preparar("startup", 1)
            store.st_viu_duplicado = False
            assert r.total(r.vista("startup", "celular")["uso"]) == 500
            store.st_viu_duplicado = True
            assert r.total(r.vista("startup", "celular")["uso"]) == 1900
            # Beta: dois toques no túnel viram dois gastos, e nada apaga.
            u = r.usar("startup", ("item", "LA-02"), "novo", "tunel", "salvar", "salvar", aparelho="celular")
            assert u["fila"] == 2 and r.total(u) == 1900
            assert r.total(r.usar("startup", "tunel", aparelho="celular")) == 3300
            assert "abrir" not in r.vista("startup", "celular")["fase"]["acoes"]
            # Desenho: cancelar preserva, confirmar tira um, desfazer devolve, lançar não existe.
            store.agenda_semana_atual = 3
            u = r.usar("startup", ("abrir", "AL-18"), "cancelar")
            assert r.total(u) == 10000 and u["aviso"] == "cancelar"
            assert r.total(r.usar("startup", ("abrir", "AL-18"), "confirmar")) == 8000
            assert r.total(r.usar("startup", "desfazer")) == 10000
            assert r.usar("startup", "novo")["aviso"] == "sem_lancar"
            assert r.usar("startup", ("ordem", "acoes"))["ordem"][0] == "acoes"
            assert st_interface_ordem == ["total", "lancamentos", "acoes"]

    testcase granago_duas_candidatas:
        parameter (versao, cancelado) = [("A", 8000), ("B", 10000)]
        python:
            r = rw_produtos
            r.preparar("startup", 6, versao)
            assert r.vista("startup", "celular")["lado"]["id"] == versao
            for semana in (6, 8):
                r.preparar("startup", semana, versao)
                assert r.vista("startup", "celular")["momento"] == semana
                u = r.usar("startup", ("abrir", "AL-18"))
                assert r.total(u) == cancelado and u["pendente"]
                assert r.total(r.usar("startup", "cancelar")) == cancelado
                store.rw_app_uso = {}
                assert r.total(r.usar("startup", ("abrir", "AL-18"), "confirmar")) == 8000
                # O reenvio entra uma vez só.
                assert r.total(r.usar("startup", ("tela", "novo"), ("categoria", "cafe"), "tunel", "salvar", "salvar", "tunel")) == 8500
            # As duas versões ficam separadas, e quem está sem a novidade não tem lixeira.
            outra = "B" if versao == "A" else "A"
            assert r.total(r.vista("startup", momento=6, lado=outra)["uso"]) == 10000
            sem = r.vista("startup", lado="sem")
            assert "abrir" not in sem["fase"]["acoes"] and sem["fase"]["percentual"] == 90
            assert st_candidata_original == versao and st_versao_bia() == versao

    testcase granago_sem_a_copia_do_rafa:
        python:
            r = rw_produtos
            store.chosen_job, store.agenda_semana_atual = "startup", 7
            rw_app_apresentar("chegada_startup", "startup", 1)
            assert [l["id"] for l in r.vista("startup", "celular")["lados"]] == ["beta"]
            assert [l["id"] for l in r.vista("startup")["lados"]] == ["A", "B"]
            store.agenda_semana_atual = 8
            assert r.vista("startup", "celular")["lado"]["id"] == "beta"
            assert r.vista("startup")["fase"]["selo"] == _("Cópia de teste")

    testcase saude_quatro_momentos:
        python:
            r = rw_produtos
            store.chosen_job, store.agenda_semana_atual = "saude", 1
            for aparelho in ("celular", "notebook"):
                assert [l["id"] for l in r.vista("saude", aparelho)["lados"]] == ["pagina"]
            for semana in range(1, 9):
                store.agenda_semana_atual = semana
                assert [l["id"] for l in r.vista("saude", "celular")["lados"]] == ["pagina"]
                assert len(app_sa_pagina_linhas(r.vista("saude", "celular")["fase"])) >= 3
            r.preparar("saude", 2)
            u = r.usar("saude", "abrir", "preencher", "salvar")
            assert u["aviso"] == "nao_salvou" and u["erros"] == ["documento"]
            u = r.usar("saude", "queda")
            assert not u["campos"] and u["tela"] == "ficha" and not u["guardada"]
            store.agenda_semana_atual = 3
            assert r.usar("saude", "abrir", "preencher", "salvar")["aviso"] == "sem_resposta"
            assert r.usar("saude", "queda")["campos"] == {}
            store.rw_app_uso, store.pistas_usadas = {}, {"saude_p_cpf"}
            assert r.usar("saude", "abrir", "preencher", "salvar")["situacao"] == "provisoria"
            # Cópia de teste: o rascunho volta. Na semana 7, a última resposta volta cortada.
            store.agenda_semana_atual = 6
            store.sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
            u = r.usar("saude", "abrir", "preencher", "queda", "abrir")
            assert u["campos"]["tentativas"] == 2 and u["aviso"] == "retomada"
            u = r.usar("saude", "repetido", "salvar")
            assert u["aviso"] == "repetido" and not u["indevida"]
            store.sa_cadastro_ordem = ["gravar", "validar", "duplicidade"]
            assert r.usar("saude", "salvar")["indevida"]
            store.rw_app_uso, store.agenda_semana_atual = {}, 7
            u = r.usar("saude", "abrir", "preencher", "queda", "abrir")
            assert app_sa_valor(u["campos"], "tentativas", u["cortadas"]) == "2 v"
            u = r.usar("saude", ("campo", "tentativas"))
            assert app_sa_valor(u["campos"], "tentativas", u["cortadas"]) == "2 vezes"
            # Publicado: o CPF completa a ficha. No teste final, a busca trava tudo.
            r.preparar("saude", 8)
            assert r.usar("saude", "buscar", "abrir", ("campo", "documento"), "salvar")["situacao"] == "completa"
            assert r.usar("saude", "buscar", "abrir", lado="teste")["tela"] == "lista"
            assert r.vista("saude", lado="teste")["uso"]["travou"]

    testcase compasso_e_sgc:
        python:
            r = rw_produtos
            r.preparar("corporativo", 2)
            assert r.usar("corporativo", ("chamado", "48213"))["chamados"]["48213"]["solucao"] == ""
            store.agenda_semana_atual = 3
            u = r.usar("corporativo", ("chamado", "48213"), "reabrir")
            assert u["onde"]["notebook"]["aviso"] == "sem_reabrir" and u["chamados"]["48213"]["solucao"]
            assert r.vista("sgc")["uso"]["chamados"]["48213"]["solucao"] == ""
            # A mesma tentativa nos dois: o SGC fecha em branco, o Compasso recusa.
            store.agenda_semana_atual = 6
            toques = (("chamado", "48213"), ("texto", "espacos"), "resolver")
            u = r.usar("sgc", *toques, lado="teste")
            assert u["chamados"]["48213"]["estado"] == _("Resolvido") and not u["chamados"]["48213"]["solucao"]
            u = r.usar("corporativo", *toques)
            assert u["onde"]["notebook"]["aviso"] == "recusado" and u["chamados"]["48213"]["estado"] == _("Em atendimento")
            u = r.usar("corporativo", "prazo")
            assert u["onde"]["notebook"]["aviso"] == "prazo_vpn" and u["chamados"]["48215"]["solucao"] == CO_FAROL_RN07
            assert u["chamados"]["48213"]["estado"] == _("Em atendimento")
            assert r.usar("corporativo", ("texto", "ok"), "resolver")["chamados"]["48213"]["solucao"] == "ok"
            assert r.vista("corporativo", "celular")["uso"]["chamados"]["48213"]["solucao"] == "ok"
            assert not r.usar("sgc", "prazo", lado="teste")["chamados"]["48215"]["solucao"]
            # Na última semana, reabrir num aparece no outro, sem perder a solução anterior.
            assert "reabrir" not in r.vista("corporativo", "celular")["fase"]["acoes"]
            r.preparar("corporativo", 8)
            r.usar("corporativo", ("chamado", "48213"), "reabrir", "enviar", aparelho="celular")
            c = r.vista("sgc")["uso"]["chamados"]["48213"]
            assert c["reaberto"] and c["solucao"] and c["estado"] == _("Em atendimento")

    # O repetido só aparece na história depois. Ter mexido antes não pode escondê-lo.
    testcase toque_antes_do_tunel_nao_esconde_o_repetido:
        python:
            r = rw_produtos
            r.preparar("startup", 1)
            store.st_viu_duplicado = False
            r.usar("startup", ("item", "CA-01"), aparelho="celular")
            store.st_viu_duplicado = True
            u = r.vista("startup", "celular")["uso"]
            assert r.total(u) == 1900 and [l["id"] for l in u["linhas"]] == ["CA-01", "LA-01", "LA-02"]
            # O que a pessoa lançou antes também fica, uma vez só.
            store.rw_app_uso, store.st_viu_duplicado = {}, False
            r.usar("startup", "novo", ("categoria", "cafe"), "salvar", aparelho="celular")
            store.st_viu_duplicado = True
            r.usar("startup", ("item", "LA-02"), aparelho="celular")
            u = r.usar("startup", ("item", "LA-02"), aparelho="celular")
            assert r.total(u) == 2400 and [l["id"] for l in u["linhas"]] == ["CA-01", "LA-01", "LA-02", "NV-01"]

    testcase resposta_cortada_precisa_ser_conferida:
        parameter pista = [False, True]
        python:
            r = rw_produtos
            store.sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
            r.preparar("saude", 7)
            store.pistas_usadas = {"saude_p_cpf"} if pista else set()
            u = r.usar("saude", "abrir", "preencher", "repetido", "queda", "abrir", "salvar")
            assert u["situacao"] == "rascunho" and u["erros"] == ["documento"], u
            # Cair de novo, ou responder outro campo, não confirma o que veio cortado.
            u = r.usar("saude", ("campo", "nome"), ("campo", "nome"), "queda", "abrir", "salvar")
            assert u["situacao"] == "rascunho" and set(u["erros"]) == {"nome", "documento"}, u
            u = r.usar("saude", ("campo", "nome"), "repetido", "salvar")
            assert u["aviso"] == "repetido" and u["situacao"] == "rascunho"
            u = r.usar("saude", ("campo", "documento"), "salvar")
            assert (u["situacao"], u["aviso"]) == (("provisoria", "provisoria") if pista else ("rascunho", "sem_resposta"))

    # A frase com o número só existe na tela: trocar o idioma depois não deixa texto antigo no save.
    testcase resposta_guardada_sem_idioma:
        python:
            r = rw_produtos
            r.preparar("saude", 6)
            u = r.usar("saude", "abrir", "preencher")
            assert (u["guardada"]["cigarros"], u["guardada"]["anos"], u["guardada"]["tentativas"]) == (20, 15, 2)
            assert app_sa_valor(u["campos"], "anos") == __("{n} anos").format(n=15)

    # A central escreve no notebook; quem abriu o chamado só lê depois de enviado.
    testcase rascunho_da_central_fica_na_central:
        python:
            rw_produtos.preparar("corporativo", 6)
            modelo = "VPN configurada; confira"
        run Show("app_empresa", aparelho="notebook")
        click id "app_chamado_48213"
        click id "app_texto_modelo"
        pause 0.3
        assert eval modelo in rw_produtos.textos("app_empresa")
        run Hide("app_empresa")
        run Show("app_empresa", aparelho="celular")
        if eval renpy.get_widget("app_empresa", "app_chamado_48213"):
            click id "app_chamado_48213"
        pause 0.3
        assert eval "O que foi feito" in rw_produtos.textos("app_empresa")
        assert eval modelo not in rw_produtos.textos("app_empresa")
        click id "app_voltar"
        run Hide("app_empresa")
        run Show("app_empresa", aparelho="notebook")
        if eval renpy.get_widget("app_empresa", "app_chamado_48213"):
            click id "app_chamado_48213"
        pause 0.3
        assert eval modelo in rw_produtos.textos("app_empresa")
        click id "app_resolver"
        run Hide("app_empresa")
        run Show("app_empresa", aparelho="celular")
        if eval renpy.get_widget("app_empresa", "app_chamado_48213"):
            click id "app_chamado_48213"
        pause 0.3
        assert eval modelo in rw_produtos.textos("app_empresa")

    testcase sgc_de_teste_e_sgc_em_uso:
        python:
            r = rw_produtos
            r.preparar("corporativo", 6)
            r.usar("corporativo", ("chamado", "48213"), ("texto", "modelo"), "resolver", "sgc")
        run Show("app_empresa", aparelho="notebook")
        pause 0.3
        # A mesma pergunta em dois lugares: cada cópia diz a regra que tem e em que difere da outra.
        assert eval "SGC com a regra nova" in rw_produtos.textos("app_empresa") and "só fecha com a solução escrita. O SGC em uso não muda" in rw_produtos.textos("app_empresa")
        click id "app_ver_sgc"
        pause 0.3
        assert eval "Ver no SGC com a regra nova" in rw_produtos.textos("app_empresa")
        run Hide("app_empresa")
        run Show("app_sgc")
        click id "app_chamado_48213"
        pause 0.3
        assert eval "O registro oficial dos chamados" in rw_produtos.textos("app_sgc") and "VPN configurada" not in rw_produtos.textos("app_sgc")
        assert eval not renpy.get_widget("app_sgc", "app_resolver")
        click id "app_lado_teste"
        pause 0.3
        click id "app_chamado_48213"
        pause 0.3
        assert eval "Em atendimento" in rw_produtos.textos("app_sgc") and "VPN configurada" not in rw_produtos.textos("app_sgc")
        assert eval rw_produtos.textos("app_sgc").count("SGC com a regra antiga") == 2 and "fecha o chamado mesmo sem a solução" in rw_produtos.textos("app_sgc")
        assert eval renpy.get_widget("app_sgc", "app_chamado_48213")._tts_all(False).startswith("SGC com a regra antiga, 48213")
        assert eval "SGC de teste" not in rw_produtos.textos("app_sgc")
        python:
            r = rw_produtos
            oficial = dict(r.vista("sgc")["uso"]["chamados"]["48213"])
            r.usar("sgc", ("chamado", "48213"), ("texto", "ok"), "resolver", lado="teste")
            assert r.vista("sgc")["uso"]["chamados"]["48213"] == oficial
            assert oficial["estado"] == _("Resolvido") and not oficial["solucao"]
            # Na semana 8, só a implantação muda o registro oficial.
            store.agenda_semana_atual = 8
            assert not r.vista("sgc")["uso"]["chamados"]["48213"]["solucao"]
            r.preparar("corporativo", 8)
            assert r.vista("sgc")["uso"]["chamados"] == r.vista("corporativo")["uso"]["chamados"]
            assert r.vista("sgc")["uso"]["chamados"]["48213"]["solucao"]

    testcase prazo_chega_a_72_horas:
        $ rw_produtos.preparar("corporativo", 6)
        run Show("app_empresa", aparelho="notebook")
        pause 0.3
        assert eval "sem retorno há 71" in rw_produtos.textos("app_empresa")
        click id "app_prazo"
        pause 0.3
        assert eval "sem retorno há 72" in rw_produtos.textos("app_empresa") and "sem retorno há 71" not in rw_produtos.textos("app_empresa")

    # A semana vira antes das cenas. Quem publica é a história.
    testcase semana_8_espera_a_publicacao:
        parameter rota = ["startup", "saude", "corporativo"]
        python:
            r = rw_produtos
            r.preparar(rota, 7, "B")
            store.agenda_semana_atual = 8
            for aparelho in ("celular", "notebook"):
                vista = r.vista(rota, aparelho)
                assert vista["momento"] == 6 and vista["fase"]["semana"] == 8
                for lado in vista["lados"]:
                    assert lado["fase"]["selo"] not in (_("Publicado"), _("Piloto")), lado["id"]
                    assert lado["id"] not in ("publicado", "teste", "com", "sem")
            if rota == "saude":
                assert "travou" not in repr(app_sa_pagina_linhas(r.vista("saude", "celular")["fase"]))
            r.preparar(rota, 8, "B")
            assert [r.vista(rota, a)["momento"] for a in ("celular", "notebook")] == [8, 8]
            assert r.vista(rota, momento=6)["fase"]["semana"] == 7

    testcase minha_conta_so_quando_existe:
        parameter pronta = [False, True]
        python:
            r = rw_produtos
            store.st_d17_exclusao = pronta
            r.preparar("startup", 7, "B")
            assert "excluir_conta" not in r.vista("startup")["fase"]["acoes"]
            store.agenda_semana_atual = 8
            for lado in r.vista("startup")["lados"]:
                assert ("excluir_conta" in lado["fase"]["acoes"]) == pronta == ("prazo_conta_dias" in lado["fase"])
        run Show("app_empresa", aparelho="notebook")
        pause 0.3
        assert eval bool(renpy.get_widget("app_empresa", "app_conta")) == pronta
        if eval pronta:
            click id "app_conta"
            pause 0.3
            assert eval "15 dias" in rw_produtos.textos("app_empresa")
        run Hide("app_empresa")
        python:
            r.preparar("startup", 8, "B")
            assert all("excluir_conta" in l["fase"]["acoes"] for l in r.vista("startup")["lados"])
        # A versão da semana 7 não tinha a tela, mesmo que a conta tenha ficado aberta nela.
        run Show("app_empresa", aparelho="notebook")
        click id "app_momento_6"
        pause 0.3
        assert eval "Total" in rw_produtos.textos("app_empresa") and not renpy.get_widget("app_empresa", "app_conta")

    # Usar tudo, em toda semana, e a história continua igual.
    testcase nao_muda_a_historia:
        parameter rota = ["startup", "saude", "corporativo"]
        python:
            r = rw_produtos
            r.preparar(rota, 8, "B")
            antes = r.historia()
            for semana in (1, 3, 6, 8):
                for lado in r.vista(rota, momento=semana)["lados"]:
                    lugar = dict(momento=semana, lado=lado["id"])
                    if rota == "startup":
                        r.usar(rota, *([("ordem", "acoes")] if lado["id"] == "desenho" else []), **lugar)
                        r.usar(rota, ("abrir", lado["fase"]["linhas"][0]["id"]) if "abrir" in lado["fase"]["acoes"] else "novo", "cancelar", "tunel", "salvar", "tunel", **lugar)
                    elif lado["id"] != "pagina" and rota == "saude":
                        r.usar(rota, "abrir", "preencher", "repetido", "salvar", "queda", **lugar)
                    elif rota == "corporativo":
                        r.usar(rota, ("chamado", "48213"), ("texto", "ok"), "resolver", "prazo", "reabrir", "enviar", **lugar)
            assert len(rw_app_uso) >= 4
            assert r.historia() == antes

    testcase so_mostra_o_que_ja_chegou:
        python:
            r = rw_produtos
            store.chosen_job, store.agenda_semana_atual = "corporativo", 1
            assert [m for m, _s in r.vista("corporativo")["momentos"]] == [1]
            store.agenda_semana_atual = 8
            assert [m for m, _s in r.vista("corporativo")["momentos"]] == [1, 3, 6]

    # A faixa de baixo do notebook vai de 746 a 966. A fala mais longa precisa caber nela.
    testcase fala_cabe_no_notebook:
        parameter maior = [False, True]
        parameter (rota, semana) = [(r, s) for r in ("saude", "corporativo", "sgc") for s in (1, 3, 6, 8)]
        python:
            persistent.texto_maior = maior
            store.pistas_usadas = {"saude_p_cpf"}
            store.co_farol_iniciado, store.co_farol_patch = True, "atomico"
            rw_produtos.preparar("corporativo" if rota == "sgc" else rota, semana)
        run If(rota == "sgc", Show("app_sgc"), Show("app_empresa", aparelho="notebook"))
        pause 0.3
        python:
            import renpy.display.render as rw_render
            quem = renpy.get_widget("app_sgc" if rota == "sgc" else "app_empresa", "app_quem")
            altura = rw_render.render(quem, 1118, 2000, 0, 0).get_size()[1]
            persistent.texto_maior = False
            assert altura <= 216, (rota, semana, maior, altura)

testsuite evo_produtos_capturas:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 40
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        $ persistent.texto_maior = False

    # Os mesmos doze estados do esboço fases6, cada um no fim do teste.
    testcase doze:
        parameter maior = [False, True]
        parameter (nome, rota, semana, aparelho, toques) = [
            ("startup0", "startup", 2, "celular", (("item", "LA-02"),)),
            ("startup1", "startup", 3, "celular", (("abrir", "AL-18"), "confirmar")),
            ("startup2", "startup", 6, "celular", (("abrir", "AL-18"), "cancelar")),
            ("startup3", "startup", 8, "celular", (("tela", "novo"), ("categoria", "cafe"), "tunel", "salvar", "salvar", "tunel", ("abrir", "AL-18"), "confirmar")),
            ("saude0", "saude", 2, "notebook", ("abrir", "preencher", "queda")),
            ("saude1", "saude", 3, "notebook", ("abrir", "preencher", "salvar")),
            ("saude2", "saude", 6, "notebook", ("abrir", "preencher", "queda", "abrir", "salvar")),
            ("saude3", "saude", 8, "notebook", ("buscar", "abrir", ("campo", "documento"), "salvar")),
            ("corporativo0", "corporativo", 2, "notebook", (("chamado", "48213"),)),
            ("corporativo1", "corporativo", 3, "notebook", (("chamado", "48213"), "reabrir")),
            ("corporativo2", "corporativo", 6, "notebook", (("chamado", "48215"), "prazo")),
            ("corporativo3", "corporativo", 8, "celular", (("chamado", "48213"), "reabrir", "enviar"))]
        python:
            persistent.texto_maior = maior
            store.pistas_usadas = {"saude_p_cpf"}
            rw_produtos.preparar(rota, semana, "B")
            rw_produtos.usar(rota, *toques, aparelho=aparelho)
        run Show("app_empresa", aparelho=aparelho)
        pause 0.4
        screenshot rw_insp.cap(nome, maior)

    # O que o esboço não mostra: página no celular, sistemas ao lado, perguntas e fichas abertas.
    testcase outras:
        parameter maior = [False, True]
        parameter (nome, tela, rota, semana, aparelho, toques) = [
            ("pagina_semana1", "app_empresa", "saude", 1, "celular", ()),
            ("pagina_semana6", "app_empresa", "saude", 6, "celular", ()),
            ("pergunta_b", "app_empresa", "startup", 6, "celular", (("abrir", "AL-18"),)),
            ("tunel", "app_empresa", "startup", 2, "celular", ("novo", "tunel", "salvar", "salvar")),
            ("conta", "app_empresa", "startup", 8, "celular", (("tela", "conta"),)),
            ("saude_cortada", "app_empresa", "saude", 7, "notebook", ("abrir", "preencher", "queda", "abrir", "salvar")),
            ("saude_cpf", "app_empresa", "saude", 6, "notebook", ("abrir", "preencher", "repetido", "salvar")),
            ("compasso_resolver", "app_empresa", "corporativo", 6, "notebook", (("chamado", "48213"), ("texto", "espacos"), "resolver")),
            ("compasso_lista", "app_empresa", "corporativo", 6, "celular", ()),
            ("sgc_semana2", "app_sgc", "sgc", 2, "notebook", (("chamado", "48213"),)),
            ("sgc_semana6", "app_sgc", "sgc", 6, "notebook", (("chamado", "48213"),)),
            ("sgc_antiga", "app_sgc", "sgc", 6, "notebook", (("chamado", "48213"), ("texto", "espacos"))),
            ("compasso_sgc_celular", "app_empresa", "corporativo", 6, "celular", (("chamado", "48213"), "sgc")),
            ("compasso_sgc_teste", "app_empresa", "corporativo", 6, "notebook", (("chamado", "48213"), ("texto", "modelo"), "resolver", "sgc")),
            ("compasso_rascunho", "app_empresa", "corporativo", 6, "celular", (("chamado", "48213"), ("texto", "modelo"))),
            ("sgc_semana8", "app_sgc", "sgc", 8, "notebook", (("chamado", "48213"), "reabrir", "enviar"))]
        python:
            persistent.texto_maior = maior
            store.pistas_usadas = {"saude_p_cpf"}
            store.sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
            rw_produtos.preparar("corporativo" if rota == "sgc" else rota, semana, "B")
            rw_produtos.usar(rota, *toques, aparelho=aparelho, lado="teste" if nome == "sgc_antiga" else None)
        run If(tela == "app_sgc", Show("app_sgc"), Show("app_empresa", aparelho=aparelho))
        if eval nome == "sgc_antiga":
            click id "app_lado_teste"
        pause 0.4
        screenshot rw_insp.cap(nome, maior)
