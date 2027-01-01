# "Catorze resumos" (scene_17b), "Programei em duas noites" (st_16b), o cartaz da sopa, os cinco
# momentos curtos e as conversas opcionais, com os três minijogos.
# O runner avalia assert eval duas vezes: ações ficam em linhas "$".
init python in rw_tr:
    import store

    def estados(jogo):
        return {c[0]: c[2] for c in store.mj_crit(jogo)}

    def nova(jogo):
        store.mj_recomecar(jogo)
        store.mj_comecar(jogo)
        return store.mj_s(jogo)

    def por_ajuda(jogo):
        """Só pela ajuda, do começo ao fim. Devolve quantos pedidos foram precisos."""
        n = 0
        while not store.mj_pronta(jogo) and n < 90:
            store.mj_ajudar(jogo)
            n += 1
        return n

    def cel_testa(*pares):
        for pessoa, botao in pares:
            if store.mj_celular["dono"] != pessoa:
                store.mj_soltar("celular", "celular", pessoa)
            store.mj_fazer("celular", "apertar", botao)

    CEL_BOA = (("davi", "lista"), ("davi", "mudar"), ("davi", "aviso"), ("otavio", "lista"), ("otavio", "mudar"), ("vini", "lista"))
    FIO_LIGA = (("goma", "n1"), ("adesivo", "n2"), ("faltou", "n3"), ("sono", "nada"))

    def focar(peca):
        foco = store.renpy.display.focus
        foco.change_focus([f for f in foco.focus_list if getattr(f.widget, "drag_name", None) == peca][0])

    def vinculos(sopa, jantar, tarefa="mesa"):
        """Deixa feitos os favores que trazem Rafa (segunda visita da sopa) e Lia (jantar) ao cartaz."""
        if sopa:
            store.favor_iniciar("conta_sopa")
            store.favor_retornar("conta_sopa", "preparar")
            store.favor_retornar("conta_sopa", "retorno")
        if jantar:
            store.favor_iniciar("jantar")
            store.favor_escolher("jantar", "tarefa", tarefa)
            store.favor_retornar("jantar", "preparar")
            store.favor_concluir("jantar", "prato")

    def rota(nome, semana=6):
        store.chosen_job = nome
        store.im_semana_atual = semana
        store.joice_conhecida = True

label rw_tr_jogo(jogo):
    "Antes do minijogo."
    call minijogo(jogo)
    "Depois do minijogo."
    return

label rw_tr_sub(alvo, *args):
    call expression alvo pass (*args)
    "Fim do trecho."
    return

testsuite temas_restantes:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
            persistent.texto_maior = False
            persistent.vida_movimento = True
            _preferences.transitions = 0
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ rw_tr.rota("saude")
        $ store.player_name = "Ravi"
        # As ligações têm suíte própria (evo_ligacoes); aqui elas não tocam no meio dos momentos.
        $ ligacoes = {lid: "atendida" for lid in LIGACOES}

    testcase regras_do_fio:
        $ rw_s = rw_tr.nova("fio")
        assert eval fio_de_pe(rw_s) == 1 and rw_tr.estados("fio")["quem"] == "falta"
        # Só o nome não basta; com três campos tapados sobra gente.
        $ mj_soltar("fio", "fita", "nome")
        assert eval fio_de_pe(rw_s) == 1
        $ mj_soltar("fio", "fita", "idade")
        $ mj_soltar("fio", "lapis", "prof")
        assert eval fio_de_pe(rw_s) >= 3 and rw_s["espera"]
        $ mj_fazer("fio", "ouvir")
        assert eval fio_de_pe(rw_s) == 1 and rw_s["novo"]
        # Na internet, sempre fica um critério de fora: nem tapando tudo fecha.
        $ mj_soltar("fio", "fita", "alergia")
        assert eval rw_tr.estados("fio")["serve"] == "nao"
        $ mj_soltar("fio", "ficha", "net")
        assert eval rw_s["lugar"] == ""
        $ mj_soltar("fio", "ficha", "ok")
        assert eval rw_s["lugar"] == "ok" and not rw_s["tapa"] and not mj_pronta("fio")
        $ mj_fazer("fio", "virar")
        $ mj_soltar("fio", "goma", "n2")
        assert eval rw_s["erros"] == 1 and "goma" not in rw_s["fios"]
        python:
            for rw_f, rw_n in rw_tr.FIO_LIGA:
                mj_soltar("fio", rw_f, rw_n)
        assert eval rw_tr.estados("fio") == {"conf": "ok", "contra": "nao", "fora": "falta", "ass": "falta"}
        $ mj_soltar("fio", "n2", "adesivo")
        $ mj_soltar("fio", "n4", "faltava")
        $ mj_soltar("fio", "rascunho", "doutora")
        assert eval mj_pronta("fio") and not MJ["fio"]["fim"](rw_s)["ok"]

    testcase regras_do_celular:
        $ rw_s = rw_tr.nova("celular")
        # Com quem fez o app, tudo parece certo.
        $ rw_tr.cel_testa(("vini", "cad"), ("vini", "lista"), ("vini", "aviso"))
        assert eval not rw_s["achou"] and rw_tr.estados("celular")["davi"] == "falta"
        $ rw_tr.cel_testa(("davi", "lista"))
        assert eval rw_s["achou"] and rw_tr.estados("celular")["davi"] == "nao"
        # Mudou o app, os testes voltam a zero. Senha na entrada não fecha a lista.
        $ mj_soltar("celular", "trava", "porta")
        assert eval rw_s["ok"] == {} and rw_s["versao"] == 2
        $ rw_tr.cel_testa(*rw_tr.CEL_BOA)
        assert eval rw_tr.estados("celular")["davi"] == "nao" and rw_tr.estados("celular")["otavio"] == "nao"
        $ mj_soltar("celular", "trava", "lista")
        $ rw_tr.cel_testa(*rw_tr.CEL_BOA)
        assert eval rw_tr.estados("celular")["aviso"] == "nao" and rw_tr.estados("celular")["otavio"] == "ok"
        $ mj_soltar("celular", "trava", "linha")
        assert eval not mj_pronta("celular")
        $ rw_tr.cel_testa(*rw_tr.CEL_BOA)
        assert eval mj_pronta("celular") and not MJ["celular"]["fim"](rw_s)["ok"]

    testcase texto_do_cartaz:
        # Uma peça fora das caixas de colisão não pode encobrir as letras.
        python hide:
            papel = cart_papel(CART_TINTAS[0][0])
            for alvo, linha in zip(("titulo", "dia"), papel.children[1:]):
                largura, altura = renpy.render(linha, CART_L, CART_A, 0, 0).get_size()
                assert largura <= CART_TEXTO[alvo][2] and altura <= CART_TEXTO[alvo][3]

    testcase regras_do_cartaz:
        $ rw_s = rw_tr.nova("cartaz")
        $ mj_soltar("cartaz", "flor", "cartaz", (300, 30))
        assert eval rw_tr.estados("cartaz")["ler"] == "nao"
        $ mj_fazer("cartaz", "pendurar")
        assert eval not rw_s["pendurado"]
        $ mj_soltar("cartaz", "flor", None)
        assert eval rw_s["pos"] == {} and rw_tr.estados("cartaz")["ler"] == "ok"
        $ mj_pegar("cartaz", "joice")
        $ mj_pegar("cartaz", "guto")
        $ mj_pegar("cartaz", "colher")
        assert eval rw_tr.estados("cartaz") == {"ler": "ok", "comida": "ok", "nomes": "ok", "parede": "falta"}
        # Cobrir um nome reprova; por baixo do nome, não.
        $ mj_soltar("cartaz", "panela", "cartaz", (60, 380))
        assert eval rw_tr.estados("cartaz")["nomes"] == "nao"
        $ mj_pegar("cartaz", "joice")
        assert eval rw_tr.estados("cartaz")["nomes"] == "ok"
        # As peças nunca saem do papel.
        python:
            for rw_n in range(40):
                mj_fazer("cartaz", "mover", 24, 24)
        assert eval rw_s["pos"]["joice"][0] <= CART_L - 250 and rw_s["pos"]["joice"][1] <= CART_A - 62

    testcase ajuda_sempre_chega_ao_fim:
        parameter jogo = ["fio", "celular", "cartaz"]
        $ rw_tr.rota("startup" if jogo == "celular" else "saude")
        $ rw_tr.nova(jogo)
        $ rw_n = rw_tr.por_ajuda(jogo)
        assert eval mj_pronta(jogo) and mj_s(jogo)["apoio"]
        $ mj_concluir(jogo)
        assert eval mj_s(jogo)["fase"] == "fim"
        if eval MJ[jogo]["decisao"]:
            assert eval aprendizagem[MJ[jogo]["decisao"]] is False

    testcase fio_na_tela:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_antes = (registros_contagem(), len(conquistas_extra()), len(route_achievements()))
        run Call("rw_tr_jogo", "fio")
        advance until screen "mj_tela"
        pause 0.5
        screenshot rw_insp.cap("fio_1_abertura", maior)
        click id "mj_comecar"
        pause 0.3
        screenshot rw_insp.cap("fio_2_inicio", maior)
        # A fita já vem escolhida: tocar basta. Depois, arrastar o lápis.
        click id "mj_bt_nome"
        pause 0.2
        assert eval mj_fio["tapa"] == {"nome": "fita"}
        click id "mj_bt_idade"
        drag id "mj_peca_lapis" to id "mj_bt_prof"
        pause 0.3
        assert eval mj_fio["tapa"] == {"nome": "fita", "idade": "fita", "prof": "lapis"} and mj_fio["espera"]
        screenshot rw_insp.cap("fio_3_tapada", maior)
        click id "mj_ouvir"
        pause 0.3
        screenshot rw_insp.cap("fio_4_lugares", maior)
        drag id "mj_peca_ficha" to id "mj_bt_net"
        pause 0.3
        assert eval mj_fio["lugar"] == ""
        click id "mj_peca_ficha"
        pause 0.2
        assert eval mj_fio["mao"] == "ficha"
        click id "mj_bt_ok"
        pause 0.3
        assert eval mj_fio["lugar"] == "ok"
        click id "mj_virar"
        pause 0.3
        screenshot rw_insp.cap("fio_5_parte2", maior)
        drag id "mj_peca_goma" to id "mj_bt_n1"
        pause 0.2
        assert eval mj_fio["fios"] == {"goma": "n1"}
        click id "mj_peca_adesivo"
        pause 0.2
        click id "mj_bt_n2"
        pause 0.2
        python:
            mj_soltar("fio", "faltou", "n3")
            mj_soltar("fio", "sono", "nada")
            renpy.restart_interaction()
        pause 0.3
        screenshot rw_insp.cap("fio_6_ligado", maior)
        drag id "mj_nota_n2" to id "mj_bt_adesivo"
        pause 0.2
        click id "mj_nota_n4"
        pause 0.2
        click id "mj_bt_faltava"
        pause 0.2
        assert eval mj_fio["certa"] and mj_fio["extra"]
        drag id "mj_peca_rascunho" to id "mj_bt_doutora"
        pause 0.3
        assert eval mj_pronta("fio")
        screenshot rw_insp.cap("fio_7_pronto", maior)
        click id "mj_concluir"
        pause 0.4
        screenshot rw_insp.cap("fio_8_resumo", maior)
        assert eval aprendizagem["sa_ia_conferir"] is True and sa_conq_fio and "saude_extra_fonte" in registros
        assert eval rw_antes == (registros_contagem(), len(conquistas_extra()), len(route_achievements()))
        assert eval ["Cenas"] == [t for t, l in conquistas_biblioteca() if any(c["id"] == "conq_sa_conq_fio" for c in l)]
        click id "mj_seguir"
        advance until "Depois do minijogo."
        assert eval mj_fio == {} and mj_jogo == ""

    testcase celular_na_tela:
        parameter maior = [False, True]
        $ rw_tr.rota("startup")
        $ persistent.texto_maior = maior
        run Call("rw_tr_jogo", "celular")
        advance until screen "mj_tela"
        pause 0.5
        screenshot rw_insp.cap("celular_1_abertura", maior)
        click id "mj_comecar"
        pause 0.2
        click id "mj_app_lista"
        pause 0.3
        screenshot rw_insp.cap("celular_2_vinicius", maior)
        drag id "mj_peca_celular" to id "mj_bt_davi"
        pause 0.3
        assert eval mj_celular["dono"] == "davi"
        click id "mj_app_lista"
        pause 0.3
        assert eval mj_celular["achou"]
        screenshot rw_insp.cap("celular_3_davi_ve_tudo", maior)
        click id "mj_bt_otavio"
        pause 0.2
        click id "mj_app_mudar"
        pause 0.2
        drag id "mj_peca_trava" to id "mj_bt_porta"
        pause 0.3
        assert eval mj_celular["trava"] == "porta"
        click id "mj_app_lista"
        pause 0.2
        screenshot rw_insp.cap("celular_4_senha", maior)
        click id "mj_peca_trava"
        pause 0.2
        click id "mj_bt_linha"
        pause 0.3
        assert eval mj_celular["trava"] == "linha" and mj_celular["ok"] == {}
        python:
            rw_tr.cel_testa(*rw_tr.CEL_BOA)
            renpy.restart_interaction()
        pause 0.3
        screenshot rw_insp.cap("celular_5_pronto", maior)
        click id "mj_concluir"
        pause 0.4
        screenshot rw_insp.cap("celular_6_resumo", maior)
        assert eval aprendizagem["st_vc_trava"] is False and st_conq_mao and "st_extra_prototipo" in registros
        # Jogar de novo não muda o que ficou anotado.
        click id "mj_denovo"
        pause 0.2
        assert eval mj_celular["fase"] == "abre"
        click id "mj_pular"
        advance until "Depois do minijogo."

    testcase cartaz_na_tela:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Call("rw_tr_jogo", "cartaz")
        advance until screen "mj_tela"
        pause 0.5
        screenshot rw_insp.cap("cartaz_1_abertura", maior)
        click id "mj_comecar"
        pause 0.3
        screenshot rw_insp.cap("cartaz_2_inicio", maior)
        drag id "mj_peca_flor" to id "mj_lugar_cartaz" pos (0.25, 0.45)
        pause 0.3
        assert eval "flor" in mj_cartaz["pos"]
        click id "mj_peca_panela"
        pause 0.2
        assert eval mj_cartaz["ultima"] == "panela"
        click id "mj_girar"
        click id "mj_crescer"
        click id "mj_seta_dir"
        pause 0.2
        assert eval mj_cartaz["pos"]["panela"][2:] == [20, 1.3]
        click id "mj_peca_caracol"
        click id "mj_peca_joice"
        click id "mj_peca_guto"
        click id "mj_tinta_verde"
        pause 0.3
        screenshot rw_insp.cap("cartaz_3_montado", maior)
        python:
            while cart_coberto(mj_cartaz):
                mj_cartaz["pos"].pop(cart_coberto(mj_cartaz)[1])
                mj_cartaz["ordem"] = [i for i in mj_cartaz["ordem"] if i in mj_cartaz["pos"]]
                mj_cartaz["ultima"] = None
            renpy.restart_interaction()
        pause 0.2
        click id "mj_pendurar"
        pause 0.3
        assert eval mj_pronta("cartaz")
        click id "mj_concluir"
        pause 0.4
        screenshot rw_insp.cap("cartaz_4_resumo", maior)
        assert eval conq_dois_nomes and cartaz_sopa_pronto["cor"] == "verde"
        assert eval not any(k.startswith("cart") for k in aprendizagem)
        click id "mj_seguir"
        advance until "Depois do minijogo."
        # O cartaz pronto fica na cozinha.
        assert eval "cartaz_sopa" in [o["id"] for o in favor_objetos_visiveis("favor_republica_cozinha")]
        run Show("favor_explorar", sala="favor_republica_cozinha")
        pause until screen "favor_explorar"
        pause 0.4
        screenshot rw_insp.cap("cartaz_5_cozinha", maior)

    testcase so_teclado_e_sem_movimento:
        parameter (jogo, peca, lugar) = [("fio", "lapis", "mj_bt_idade"), ("celular", "celular", "mj_bt_davi"), ("cartaz", "guto", "mj_pendurar")]
        $ rw_tr.rota("startup" if jogo == "celular" else "saude")
        $ persistent.vida_movimento = False
        run Call("rw_tr_jogo", jogo)
        advance until screen "mj_tela"
        pause 0.3
        $ renpy.set_focus("mj_tela", "mj_comecar")
        pause 0.2
        keysym "K_RETURN"
        pause 0.3
        assert eval mj_s(jogo)["fase"] == "jogo"
        # O foco chega às peças pelas setas; aqui vai direto para conferir o Enter.
        $ rw_tr.focar(peca)
        pause 0.3
        keysym "K_RETURN"
        pause 0.3
        if eval jogo == "cartaz":
            assert eval "guto" in mj_cartaz["pos"]
        else:
            assert eval mj_s(jogo)["mao"] == peca
            $ renpy.set_focus("mj_tela", lugar)
            pause 0.2
            keysym "K_RETURN"
            pause 0.3
        if eval jogo == "fio":
            assert eval mj_fio["tapa"] == {"idade": "lapis"}
            keysym "K_ESCAPE"
            pause 0.3
            assert eval mj_fio["mao"] is None and renpy.get_screen("mj_tela") is not None
        if eval jogo == "celular":
            assert eval mj_celular["dono"] == "davi"
        click id "mj_sair"
        advance until "Depois do minijogo."

    testcase save_no_meio:
        run Call("rw_tr_jogo", "fio")
        advance until screen "mj_tela"
        click id "mj_comecar"
        pause 0.2
        click id "mj_bt_nome"
        pause 0.2
        run FileSave("rw_tr_fio", confirm=False)
        pause 0.3
        click id "mj_recomecar"
        pause 0.2
        run FileLoad("rw_tr_fio", confirm=False)
        pause until screen "mj_tela"
        assert eval mj_fio["fase"] == "jogo" and mj_fio["tapa"] == {"nome": "fita"}
        click id "mj_sair"
        advance until "Depois do minijogo."
        assert eval not sa_fio_feito and "sa_ia_conferir" not in aprendizagem

    testcase catorze_resumos:
        parameter (hoje, pedido) = [("Contar para a encarregada", "Cada frase mostra"), ("Continuar, sem o nome", "Cada resumo avisa"), ("Trocar por um modelo", "Cada resumo acerta")]
        $ rw_antes = registros_contagem()
        run Call("rw_tr_sub", "scene_17b_resumos_ia")
        advance until "Senta aqui com a gente"
        pause 0.8
        screenshot rw_insp.cap("saude_1_abertura")
        advance until "Com o nome das pessoas"
        pause 0.8
        screenshot rw_insp.cap("saude_2_chamada")
        run Rollback()
        pause until screen "say"
        advance until screen "choice"
        if eval hoje == "Contar para a encarregada":
            click "Já. Só fui"
        else:
            click "Ainda não"
        advance until screen "mj_tela"
        click id "mj_pular"
        advance until "Agora o texto. Eu conferi"
        assert eval renpy.showing("developer_ai mesa serious")
        advance until screen "ia_antes_de_escolher"
        pause 0.3
        screenshot rw_insp.cap("saude_3_antes_de_escolher")
        click id "ia_seguir"
        click id "ia_voltar"
        click id "ia_pular"
        advance until screen "choice"
        pause 0.3
        screenshot rw_insp.cap("saude_4_decisao")
        if eval hoje == "Contar para a encarregada":
            click "Contar para a encarregada"
        elif eval hoje == "Continuar, sem o nome":
            click "Continuar, sem o nome"
        elif eval hoje == "Trocar por um modelo":
            click "Trocar por um modelo"
        if eval hoje != "Contar para a encarregada":
            advance until screen "choice"
            click "Pela confirmação de quem"
        advance until "Agora a minha parte"
        assert eval sa_ia_ok_hoje and aprendizagem["sa_ia_ok_hoje"] == (hoje == "Contar para a encarregada")
        advance until screen "choice"
        if eval pedido == "Cada frase mostra":
            click "Cada frase mostra"
        elif eval pedido == "Cada resumo avisa":
            click "Cada resumo avisa"
        elif eval pedido == "Cada resumo acerta":
            click "Cada resumo acerta"
        if eval pedido != "Cada frase mostra":
            advance until screen "choice"
            click "A frase de que ele mora"
        advance until "São dois testes"
        assert eval aprendizagem["sa_ia_ok_requisito"] == (pedido == "Cada frase mostra")
        advance until "Na próxima vez que eu recomendar"
        pause 0.8
        screenshot rw_insp.cap("saude_5_fim")
        advance until "Fim do trecho."
        assert eval "saude_extra_fonte" in registros and registros_contagem() == rw_antes and (game_hour, game_minute) == (16, 20)

    testcase duas_noites:
        parameter (lista, codigo) = [("Tirar do ar", "A ideia."), ("Pôr uma senha", "O código."), ("Apagar a lista", "Nada.")]
        $ rw_tr.rota("startup")
        $ rw_antes = registros_contagem()
        run Call("rw_tr_sub", "st_16b_duas_noites")
        advance until "Boa tarde, pessoal"
        pause 0.8
        screenshot rw_insp.cap("startup_1_chegada")
        advance until "Duas noites, meu"
        pause 0.8
        screenshot rw_insp.cap("startup_2_ilustracao")
        advance until screen "choice"
        if eval lista == "Tirar do ar":
            click "Ia, sim"
        else:
            click "Antes eu ia"
        advance until "Eu gostei, já até me inscrevi"
        pause 0.8
        screenshot rw_insp.cap("startup_3_lista")
        advance until "Me empresta"
        pause 0.8
        screenshot rw_insp.cap("startup_4_otavio")
        assert eval not renpy.showing("st_qualidade")
        advance until screen "choice"
        if eval lista == "Tirar do ar":
            click "Tirar do ar"
        elif eval lista == "Pôr uma senha":
            click "Pôr uma senha"
        elif eval lista == "Apagar a lista":
            click "Apagar a lista"
        if eval lista != "Tirar do ar":
            advance until screen "choice"
            click "Tirar o app do ar"
        advance until screen "mj_tela"
        assert eval st_vc_ok_lista and aprendizagem["st_vc_ok_lista"] == (lista == "Tirar do ar")
        click id "mj_pular"
        advance until screen "choice"
        if eval codigo == "A ideia.":
            click "A ideia."
        elif eval codigo == "O código.":
            click "O código."
        elif eval codigo == "Nada.":
            click "Nada."
        if eval codigo != "A ideia.":
            advance until screen "choice"
            click "Alguém leu, testou"
        advance until "Li a sua mensagem"
        pause 0.8
        screenshot rw_insp.cap("startup_5_taina")
        assert eval aprendizagem["st_vc_ok_codigo"] == (codigo == "A ideia.")
        # O aviso às 212 pessoas: escolher a primeira frase e ler como ficou.
        advance until screen "choice"
        pause 0.5
        click id "choice_opcao_0"
        advance until screen "av_documento_tela"
        click id "av_documento_voltar"
        advance until "Fim do trecho."
        assert eval "st_extra_prototipo" in registros and registros_contagem() == rw_antes

    testcase cartaz_cena:
        # Rafa vem se fez o convite ou se já esteve na segunda visita da sopa; Lia, se o jantar foi feito.
        parameter (rota, vai, conhece, ajuda) = [("saude", True, True, []), ("startup", True, False, ["rafa"]), ("saude", True, True, ["rafa"]),
            ("startup", True, True, ["lia"]), ("corporativo", True, True, ["rafa", "lia"]), ("corporativo", False, True, []), ("saude", False, False, [])]
        $ contato_favor_guto = conhece
        $ rw_tr.rota(rota)
        # A sopa feita sem Joice não apresenta Guto a ela: a apresentação continua acontecendo aqui.
        $ rw_tr.vinculos(conhece and "rafa" in ajuda, "lia" in ajuda)
        assert eval not guto_conhece_joice()
        $ rw_antes = len(aprendizagem)
        run Call("rw_tr_sub", "momentos_da_semana", 6)
        advance until screen "choice"
        if eval vai:
            click "Ir até a cozinha"
            if eval not conhece:
                advance until "Eu sou o Guto"
                pause 0.6
                screenshot rw_insp.cap("cartaz_cena_0_apresentacao")
            # Guto e quem joga começam sozinhos; Joice só entra depois de ser chamada.
            advance until screen "choice"
            assert eval renpy.showing("favor_guto") and not renpy.showing("joice")
            click "Está bonito. E essa folha"
            advance until screen "choice"
            assert eval not renpy.showing("joice")
            screenshot rw_insp.cap("cartaz_cena_1_sozinhos")
            click "Chamar Joice"
            advance until screen "choice"
            click "Joice, esse é o Guto"
            advance until "Tá bonito, Guto"
            pause 0.8
            assert eval guto_joice_apresentados and renpy.get_attributes("joice") == ("casa_neutral",)
            screenshot rw_insp.cap("cartaz_cena_1")
            advance until screen "choice"
            if eval rota == "saude":
                click "Que me perguntassem"
            else:
                click "Com o meu nome"
            if eval ajuda:
                if eval "rafa" in ajuda:
                    # Quem fez o convite fala do convite; quem viveu a segunda visita da sopa fala da planilha.
                    advance until eval ("Hoje não tem planilha" if conhece else "Sabe quando eu falei") in _last_say_what
                advance until eval ("[NOME_NPC_ROOMMATE] puxa a terceira" if ajuda == ["rafa"] else "Hoje eu faço os caules") in _last_say_what
                pause 0.6
                assert eval bool(renpy.showing("npc_roommate")) == ("rafa" in ajuda) and bool(renpy.showing("favor_lia")) == ("lia" in ajuda)
                screenshot rw_insp.cap("cartaz_cena_2_chegam_" + "_".join(ajuda))
            else:
                advance until "Hoje é só a gente mesmo"
            advance until "Vocês espalham papel"
            pause 0.8
            assert eval cg_ativa == "_".join(["j11"] + ajuda) and lia_joice_apresentadas == ("lia" in ajuda)
            assert eval not any(renpy.showing(t) for t in ("joice", "favor_guto", "npc_roommate", "favor_lia"))
            screenshot rw_insp.cap("cartaz_cena_3_ilustracao_" + "_".join(ajuda))
            if eval len(ajuda) == 2:
                advance until "A minha folha você cola meio escondida"
            advance until screen "mj_tela"
            click id "mj_pular"
            advance until "Guto cola o que falta"
            pause 0.6
            assert eval bool(renpy.showing("npc_roommate")) == ("rafa" in ajuda) and bool(renpy.showing("favor_lia")) == ("lia" in ajuda)
            screenshot rw_insp.cap("cartaz_cena_4_fim_" + "_".join(ajuda))
        else:
            click "Responder que hoje"
        advance until "Fim do trecho."
        assert eval cartaz_sopa_visto and len(aprendizagem) == rw_antes and cartaz_sopa_pronto is None
        assert eval len([a for a in conquistas_extra() if a["id"] == "conq_dois_nomes"]) == 1

    # O cartaz lembra de como Joice foi chamada para a sopa e do que quem joga fez no jantar.
    testcase cartaz_lembra_do_que_quem_joga_fez:
        parameter (convite, recado, tarefa, guto, mensagem, lia) = [
            ("vago", "Chamar Joice", "lavar", "Aquela do ‘é urgente’", "dessa vez vc explicou", "No jantar você lavou a louça"),
            ("vago", "Mandar uma foto", "mesa", "Aquela do ‘é urgente’", "hoje nem legenda tem", "No jantar você pôs a mesa"),
            ("claro", "Mandar uma foto", "mesa", "Eu conheço a Joice", "ué, essa folha é minha??", "No jantar você pôs a mesa"),
            ("nenhum", "Chamar Joice", "lavar", "O desenho tem dona?", "ué, essa folha é minha??", "No jantar você lavou a louça")]
        $ contato_favor_guto = True
        $ rw_tr.rota("saude")
        $ rw_tr.vinculos(True, True, tarefa)
        $ favor_escolher("conta_sopa", "convite_joice", convite)
        $ guto_joice_apresentados = convite == "claro"
        run Call("rw_tr_sub", "momentos_da_semana", 6)
        advance until screen "choice"
        click "Ir até a cozinha"
        advance until screen "choice"
        click "Está bonito. E essa folha"
        advance until eval guto in _last_say_what
        advance until screen "choice"
        if eval recado == "Chamar Joice":
            click "Chamar Joice"
        else:
            click "Mandar uma foto"
        advance until eval mensagem in _last_say_what
        if eval convite == "claro":
            advance until "de chinelo e sem pão"
        else:
            advance until screen "choice"
            click "Joice, esse é o Guto"
        advance until screen "choice"
        click "Que me perguntassem"
        advance until eval lia in _last_say_what
        advance until screen "mj_tela"
        click id "mj_pular"
        advance until "Fim do trecho."

    testcase momentos_em_toda_rota:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_tr.rota(rota)
        $ set_time(18, 5)
        $ im_semana_atual = 1
        run Call("rw_tr_sub", "momentos_da_semana", 1)
        advance until screen "momento_foto"
        pause 0.4
        assert eval renpy.get_widget("momento_foto", "momento_foto_ponto") is None
        assert eval "com os braços abaixados" in renpy.get_screen("momento_foto")._tts_all(False)
        screenshot rw_insp.cap("momento_1_mangas", maior)
        click id "momento_foto_ver"
        pause 0.3
        screenshot rw_insp.cap("momento_1_mangas_braco", maior)
        click id "momento_foto_ponto"
        pause 0.3
        assert eval momento_foto_braco and momento_foto_achou
        screenshot rw_insp.cap("momento_1_mangas_ponto", maior)
        # Carregar volta à segunda foto, com o ponto já achado.
        run FileSave("rw_blusa", confirm=False)
        click id "momento_foto_voltar"
        advance until screen "choice"
        run FileLoad("rw_blusa", confirm=False)
        pause until screen "momento_foto" timeout 10
        assert eval momento_foto_braco and momento_foto_achou
        assert eval renpy.get_widget("momento_foto", "momento_foto_ponto") is not None
        assert eval momentos_vistos.count("mangas") == 1
        run FileDelete("rw_blusa", confirm=False)
        click id "momento_foto_voltar"
        advance until screen "choice"
        if eval maior:
            click "O que mudou de uma"
        else:
            click "Solta aí atrás"
        advance until "Fim do trecho."
        run Call("rw_tr_sub", "momento_mudei_de_numero")
        advance until "Meu primo trocou de número"
        pause 0.8
        screenshot rw_insp.cap("momento_2_rafa", maior)
        advance until screen "choice"
        if eval maior:
            click "Espera. Você"
        else:
            click "Liga para ele"
        advance until screen "momento_contatos"
        click id "momento_ligar_novo"
        pause 0.3
        screenshot rw_insp.cap("momento_2_contatos", maior)
        click id "momento_ligar_leo"
        advance until "Você tá em casa"
        pause 0.8
        assert eval renpy.showing("npc_roommate celular")
        screenshot rw_insp.cap("momento_2_ligacao", maior)
        advance until "Fim do trecho."
        $ im_semana_atual = 3
        run Call("rw_tr_sub", "momentos_do_sabado", 3)
        advance until screen "momento_pudim_mesa"
        pause 0.4
        screenshot rw_insp.cap("momento_3_pudim_a", maior)
        drag id "pudim_peca" to id "pudim_bt_ana"
        pause 0.3
        assert eval momento_pudim["vez"] == 1
        screenshot rw_insp.cap("momento_3_pudim_b", maior)
        click id "pudim_bt_voce"
        pause 0.3
        assert eval momento_pudim["vez"] == 2 and momento_pudim["mudou"] and renpy.get_screen("momento_pudim_mesa") is not None
        screenshot rw_insp.cap("momento_3_pudim_c", maior)
        click id "pudim_seguir"
        advance until screen "choice"
        if eval maior:
            click "Para dividir"
        else:
            click "Só depois"
        advance until "Fim do trecho."
        $ im_semana_atual = 4
        run Call("rw_tr_sub", "momentos_da_semana", 4)
        advance until "somou as duas"
        pause 0.4
        screenshot rw_insp.cap("momento_4_formula", maior)
        advance until screen "choice"
        if eval maior:
            click "Blz!"
        else:
            click "Valeu por"
        advance until "Fim do trecho."
        $ im_semana_atual = 5
        run Call("rw_tr_sub", "momentos_do_sabado", 5)
        advance until screen "momento_aviso_papel"
        click id "aviso_endereco"
        pause 0.3
        screenshot rw_insp.cap("momento_5_aviso", maior)
        if eval maior:
            click id "aviso_tirinha"
        else:
            click id "aviso_passar"
        advance until "Fim do trecho."
        # Cada um passa uma vez só, sem mexer no relógio, em registros ou em decisões.
        assert eval momentos_vistos == ["lista", "mangas", "numero", "pudim", "formula", "aviso"]
        assert eval (game_hour, game_minute) == (18, 5) and not aprendizagem
        $ im_semana_atual = 3
        run Call("rw_tr_sub", "momentos_do_sabado", 3)
        advance until "Fim do trecho."

    testcase conversas_opcionais:
        parameter (aceita, outra) = [(True, False), (True, True), (False, False)]
        $ rw_tr.rota("saude", 5)
        $ im_mostrar_local({"poi": "praca"})
        run Call("rw_tr_sub", "im_saude_s5_trinta_testes")
        advance until screen "choice"
        if eval aceita:
            click "Pedir para ver"
            advance until "Nenhum deles abre a ficha"
            pause 0.6
            screenshot rw_insp.cap("conversa_cesar")
            advance until screen "choice"
            if eval outra:
                click "Aproveitaria"
            else:
                click "Jogaria fora"
        else:
            click "Deixar para depois"
        advance until "Fim do trecho."
        $ rw_tr.rota("startup", 7)
        $ store.im_local = "bandejao"
        $ im_mostrar_local({"poi": "bandejao"})
        run Call("rw_tr_sub", "im_startup_s7_conversar_st_estudante")
        advance until screen "choice"
        if eval aceita:
            click "Sentar com os dois"
            advance until "ela mandou eu cortar"
            pause 0.6
            screenshot rw_insp.cap("conversa_bia_davi")
            advance until screen "choice"
            if eval outra:
                click "Não. Eu também"
            else:
                click "Ia, se fosse"
        else:
            click "Deixar os dois"
        advance until "Fim do trecho."
        $ rw_tr.rota("corporativo", 5)
        $ store.im_local = "central"
        $ im_mostrar_local({"poi": "central"})
        run Call("rw_tr_sub", "im_corporativo_s5_conversar_co_supervisora")
        advance until screen "choice"
        if eval aceita:
            click "Perguntar que história"
            advance until "eu quero a Neusa"
            pause 0.6
            screenshot rw_insp.cap("conversa_rosangela_edson")
            advance until screen "choice"
            if eval outra:
                click "Com uma pessoa"
            else:
                click "Com o robô"
        else:
            click "Voltar para os modelos"
        advance until "Fim do trecho."
        $ rw_tr.rota("corporativo", 6)
        $ store.im_local = "mesa"
        $ im_mostrar_local({"poi": "mesa"})
        run Call("rw_tr_sub", "im_corporativo_s6_conversar_co_dev")
        advance until screen "choice"
        if eval aceita:
            click "Ficar para ouvir"
            advance until "Que tabela"
            pause 0.6
            screenshot rw_insp.cap("conversa_kaua_jorge")
            advance until screen "choice"
            if eval outra:
                click "Eu teria procurado"
            else:
                click "Ia. O texto"
        else:
            click "Deixar os dois"
        advance until "Fim do trecho."

    testcase livro_na_biblioteca:
        $ rw_tr.rota("saude", 3)
        $ cenario_exibir("biblioteca")
        run Call("rw_tr_sub", "biblioteca_livro_que_nao_existe")
        advance until screen "choice"
        click "Prestar atenção"
        advance until "mas esse título, não"
        pause 0.4
        screenshot rw_insp.cap("conversa_livro")
        advance until screen "choice"
        click "Já. Agora eu"
        advance until "Fim do trecho."
        assert eval livro_inexistente_visto

    testcase credito_da_arte:
        run Call("rw_tr_sub", "creditos_finais")
        advance until "foram geradas com ferramentas de inteligência artificial"
        pause 0.3
        screenshot rw_insp.cap("credito")
