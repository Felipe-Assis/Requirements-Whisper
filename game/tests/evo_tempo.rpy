# O dia em vigor em cada narração que começa dizendo o dia ("Terça-feira de manhã."), lido do próprio roteiro.
init python:
    import re
    RW_T_NARRA = re.compile(r"(?:\{i\})?(?:Rio de Janeiro, uma |Depois do almoço de )?(?:Semana \d[,.] )?(?:É |Na |No )?"
                            r"(segunda|terça|quarta|quinta|sexta|sábado|domingo)(?:-feira| (?:à|de) (?:noite|tarde|manhã)|(?=[,.] | · | é dia))", re.I)
    RW_T_DIA = {"terça": "terca", "sábado": "sabado"}

    # Cenas em que nenhuma narração diz o dia e ele não vem da cena de antes, com o motivo.
    RW_T_SEM_NARRACAO = {
        "scene_3_reuniao_inicial": "primeiro_dia",  # Segue scene_2_escritorio, na mesma tarde.
        "scene_16_reuniao_gerenciamento": "sexta",  # O cartão que abre a semana 5 diz sexta.
        "scene_19_testes_seguranca": "testes",  # O cartão que abre a semana 7 diz só "Testes".
        "scene_21_avaliacao_final": "ultimo_dia",  # "No último dia, dá para ouvir"
        "scene_epilogo_conquistas_final": None,
    }
    # Na conta da central, "Sábado, 8h15" é a hora do chamado lido, não a da cena.
    RW_T_LEITURAS = ("co_retrospectiva_fila",)

    def rw_t_chamadas(label):
        """(label, argumentos) de cada call da cadeia, na ordem."""
        saida = []
        def visita(no):
            if isinstance(no, renpy.ast.Call) and not no.expression:
                saida.append((no.label, [a[1] for a in no.arguments.arguments] if no.arguments else []))
        renpy.game.script.lookup(label).get_children(visita)
        return saida

    def rw_t_anda(label, dia, rota, vistos):
        """Segue a cena e o que ela chama. Devolve o dia em que ela termina e [(dia em vigor, dia narrado, texto, é abertura)]."""
        agora, achados, abertura = [dia], [], [True]
        fila = [(label, dia)]
        def muda(novo):
            abertura[0] = abertura[0] and novo == agora[0]
            agora[0] = novo
        def narra(texto):
            diz = RW_T_NARRA.match(texto)
            if diz and label not in RW_T_LEITURAS:
                achados.append((agora[0], RW_T_DIA.get(diz[1].lower(), diz[1].lower()), label + ": " + texto[:60], abertura[0]))
        def visita(no):
            if isinstance(no, renpy.ast.Python):
                marca = re.search(r'\bcena_dia\((?:None|"(\w+)")\)', no.code.source)
                if marca:
                    muda(marca[1])
            elif isinstance(no, renpy.ast.Say) and no.who is None:
                narra(no.what)
            elif isinstance(no, renpy.ast.Menu):
                # A pergunta do menu sem quem fale é uma opção sem bloco.
                for item in no.items:
                    if item[2] is None:
                        narra(item[0])
            elif isinstance(no, renpy.ast.Jump) and not no.expression and no.target.startswith(label + "."):
                if no.target not in [f[0] for f in fila]:
                    fila.append((no.target, agora[0]))
            elif isinstance(no, renpy.ast.Call) and not no.expression:
                args = [a[1] for a in no.arguments.arguments] if no.arguments else []
                if no.label == "im_intermissao":
                    muda(RW_TEMPO_DIA_LIVRE[rota][int(args[0]) - 1])
                elif no.label == "im_indicador_dia" and args[0].startswith('"'):
                    achados.append((agora[0], args[0].strip('"'), label + ": cartão", abertura[0]))
                elif no.label not in vistos and rw_t_da_historia(no.label):
                    achados.extend([a[:3] + (False,) for a in rw_t_anda(no.label, agora[0], rota, vistos)[1]])
        for trecho, agora[0] in fila:
            vistos.add(trecho)
            renpy.game.script.lookup(trecho).get_children(visita)
        return agora[0], achados

    def rw_t_da_historia(label):
        return "/story/" in "/" + renpy.game.script.lookup(label).filename.replace("\\", "/")

    def rw_t_dias_errados(tabela):
        """O que não bate entre a tabela, as marcas das cenas e a história. Vazio quando está tudo certo."""
        erros, vistos = [], set()
        for rota, cadeia in (("saude", "start"), ("startup", "rota_startup"), ("corporativo", "rota_corporativo")):
            anterior = None
            for label, args in rw_t_chamadas(cadeia):
                if label.startswith("rota_") or label == "agenda_noite":
                    continue
                if label == "im_ponto_parada":
                    anterior = None
                elif label == "im_intermissao":
                    anterior = RW_TEMPO_DIA_LIVRE[rota][int(args[0]) - 1]
                elif label not in tabela:
                    erros.append("cena sem dia: " + label)
                else:
                    dia = tabela[label]
                    fim, achados = rw_t_anda(label, dia, rota, vistos)
                    erros.extend(["%s em vigor, %s na história: %s" % a[:3] for a in achados if a[0] != a[1]])
                    if not any([a[3] for a in achados]) and dia != anterior and RW_T_SEM_NARRACAO.get(label, "") != dia:
                        erros.append("sem prova de que é %s: %s" % (dia, label))
                    anterior = fim
            for semana in range(1, 9):
                abertura = "im_%s_abertura_%d" % (rota, semana)
                if renpy.has_label(abertura):
                    achados = rw_t_anda(abertura, RW_TEMPO_DIA_LIVRE[rota][semana - 1], rota, vistos)[1]
                    erros.extend(["%s em vigor, %s na história: %s" % a[:3] for a in achados if a[0] != a[1]])
        # As cenas de fim de semana, os recados e o que mais a história chamar por outro caminho: cada uma diz o seu dia.
        for label in sorted([l for l in renpy.get_all_labels() if isinstance(l, str) and rw_t_da_historia(l)]):
            if label not in vistos and "/intermissoes/" not in renpy.game.script.lookup(label).filename.replace("\\", "/"):
                erros.extend(["%s em vigor, %s na história: %s" % a[:3] for a in rw_t_anda(label, tabela.get(label.split(".")[0]), "saude", vistos)[1] if a[0] != a[1]])
        return erros

# Um trecho com o seu próprio dia, no meio de uma cena de segunda.
label rw_teste_dia_do_trecho(trecho, args=()):
    $ cena_dia("segunda")
    "Antes do trecho."
    call expression trecho pass (*args)
    "Depois do trecho."
    return

label rw_teste_sai_do_trecho:
    return

label rw_teste_evo_tempo:
    $ amizade_st_mentora = 3
    $ set_time(17, 30)
    "Antes de tempo."
    $ set_time(19, 40)
    "Depois de tempo."
    return

testsuite evo_tempo:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    testcase salvar_carregar_voltar:
        run Jump("rw_teste_evo_tempo")
        pause until "Antes de tempo."
        advance until "Depois de tempo."
        assert eval rw_tempo("saude", 6, "terca")["chove"]
        run FileSave("evo_tempo", confirm=False)
        run Rollback()
        pause until "Antes de tempo."
        assert eval not rw_tempo("saude", 6, "terca")["chove"]
        assert eval amizade_st_mentora == 3
        run FileLoad("evo_tempo", confirm=False)
        pause until "Depois de tempo."
        assert eval rw_tempo("saude", 6, "terca")["chove"]
        assert eval amizade_st_mentora == 3
        run FileDelete("evo_tempo", confirm=False)

    testcase dias_das_cenas:
        python:
            rw_t_erros = rw_t_dias_errados(RW_TEMPO_CENAS)
            assert not rw_t_erros, "\n".join(rw_t_erros)
            # A conferência acusa a cena que falta e o dia trocado, com ou sem narração.
            rw_t_sem = {k: v for k, v in RW_TEMPO_CENAS.items() if k != "st_15_gestao"}
            assert "cena sem dia: st_15_gestao" in rw_t_dias_errados(rw_t_sem)
            assert rw_t_dias_errados(dict(RW_TEMPO_CENAS, st_15_gestao="sexta"))
            assert rw_t_dias_errados(dict(RW_TEMPO_CENAS, scene_12_especificacao_requisitos="terca"))
            # Sem a cena das nove do plantão, a quinta começa no túnel.
            assert rw_t_anda("st_18_lancamento", "segunda", "startup", {"st_plantao_quinta"})[0] == "quinta"
            # O cartão que abre a semana e a primeira cena dela dizem o mesmo dia.
            for rw_t_rota, rw_t_cadeia in (("saude", "start"), ("startup", "rota_startup"), ("corporativo", "rota_corporativo")):
                rw_t_nomes = [c[0] for c in rw_t_chamadas(rw_t_cadeia) if c[0] != "agenda_noite" and not c[0].startswith("rota_")]
                rw_t_abre = [rw_t_nomes[i + 1] for i, n in enumerate(rw_t_nomes) if n == "im_ponto_parada"]
                assert len(rw_t_abre) == 7, rw_t_abre
                for rw_t_n, rw_t_cena in enumerate(rw_t_abre, 1):
                    rw_t_cartao = (im_cena_semana_seguinte(rw_t_rota, rw_t_n) or (None,))[0]
                    rw_t_dia = RW_TEMPO_DIA_LIVRE[rw_t_rota][rw_t_n] if rw_t_cena == "im_intermissao" else RW_TEMPO_CENAS[rw_t_cena]
                    assert rw_t_cartao in (None, rw_t_dia), (rw_t_cena, rw_t_cartao, rw_t_dia)

    # O trecho mostra o dia dele, até dentro de um tempo livre; ao sair, volta o de antes.
    testcase o_trecho_tem_o_seu_dia:
        parameter caso = [
            ("startup", 4, "st_sabado_domingo", (), "domingo, semana 4", "Pancadas de chuva"),
            ("startup", 6, "st_rafa_quarta", (), "quarta, semana 6", "Sol"),
            ("startup", 8, "st_plantao_quinta", (), "quinta, semana 8", "Céu limpo"),
            ("startup", 5, "jogos_papo_davi", (), "domingo, semana 5", "Pancadas de chuva"),
            ("corporativo", 2, "agenda_noite", (2, "terca"), "terça, semana 2", "Chuva"),
            ("corporativo", 2, "momento_mudei_de_numero", (), "segunda, semana 2", "Sol entre nuvens"),
            ("saude", 5, "joice_tintas", (), "sexta, semana 5", "Pancadas de chuva"),
            ("saude", 5, "momento_o_aviso", (), "sábado, semana 5", "Pancadas de chuva"),
        ]
        $ chosen_job = caso[0]
        $ _preferences.transitions = 0
        $ agenda_entrar_semana(caso[1])
        $ st_sabado = {"escolha": "casa", "ficou": False, "contou": ()}
        $ st_plantao = {"versao": "A", "decisao": "corrigir"}
        $ st_ensaio_casa = {"relato": [], "esperava": list(ST_CASA_ESPERADO)[0]}
        run Call("rw_teste_dia_do_trecho", caso[2], caso[3])
        pause until "Antes do trecho."
        assert eval cel_dia_texto() == "segunda, semana %d" % caso[1]
        advance
        pause until eval renpy.get_screen("say") and renpy.get_screen("say").scope["what"] != "Antes do trecho."
        assert eval cel_dia_texto() == caso[4] and __(cel_tempo()["texto"]) == caso[5]
        run Jump("rw_teste_sai_do_trecho")
        pause until "Depois do trecho."
        assert eval cel_dia_texto() == "segunda, semana %d" % caso[1]

    # O fim de semana da Startup liga im_semana_atual para as visitas; a sexta do bloco livre não pode aparecer.
    testcase sabado_da_startup:
        $ chosen_job = "startup"
        $ _preferences.transitions = 0
        $ agenda_entrar_semana(4)
        # O dia que fica da comemoração de sexta.
        $ rw_tempo_dia("sexta")
        assert eval cel_dia_texto() == "sexta, semana 4"
        assert eval st_sabado_pode()
        run Call("st_sabado_semana4")
        pause until "Sábado, onze e meia."
        assert eval im_semana_atual == 4 and cel_dia_texto() == "sábado, semana 4" and cel_dia_atual() == "sabado"

    testcase dias_e_pancadas:
        python:
            for rota in ("startup", "corporativo", "saude"):
                for semana in range(1, 9):
                    livre = rw_tempo(rota, semana, "livre", 20)
                    assert livre["graus"] == (30, 27, 28, 30, 25, 26, 27, 24)[semana - 1]
                    assert livre == rw_tempo(rota, semana, livre["dia"], 20)
                    for dia in ("segunda", "terca", "quarta", "quinta", "sexta", "sabado", "domingo"):
                        previsao = rw_tempo(rota, semana, dia, 13)
                        assert previsao["icone"] and previsao["texto"]
                assert not rw_tempo(rota, 1, "sexta", 17)["chove"]
                assert rw_tempo(rota, 1, "sexta", 19)["chove"]
                assert rw_tempo(rota, 2, "terca", 8)["chove"]
                assert not rw_tempo(rota, 2, "sexta", 8)["chove"]
                assert rw_tempo(rota, 5, "livre", 16, "joice_casa")["chove"]
                for local in ("casa_joice", "joice_campus", "predio_projeto"):
                    assert rw_tempo(rota, 5, "livre", 19, local)["chove"]
                assert not rw_tempo(rota, 5, "livre", 16, "aterro")["chove"]
                assert not rw_tempo(rota, 5, "livre", 16, "praca_campus")["chove"]
                jardim = rw_tempo(rota, 5, "livre", 16, "jardim_joice")
                assert not jardim["chove"] and jardim["icone"] == "nuvem"
                assert rw_tempo(rota, 6, "livre", 20)["chove"] == (rota == "saude")
                assert rw_tempo(rota, 6, "segunda", 7)["chove"]
                assert rw_tempo(rota, 6, "terca", 17)["icone"] == ("sol" if rota == "startup" else "chuva")
                assert not rw_tempo(rota, 6, "terca", 17)["chove"]
                assert rw_tempo(rota, 6, "terca", 18)["chove"] == (rota != "startup")
                assert not rw_tempo(rota, 6, "quarta", 3)["chove"]
                assert not rw_tempo(rota, 8, "sabado", 3)["chove"]
            assert rw_tempo("saude", 1, "livre", 19)["chove"]
            assert rw_tempo("saude", 1, "segunda", 19) == dict(rw_tempo("saude", 1, "primeiro_dia", 19), dia="segunda")
            assert not rw_tempo("startup", 1, "segunda", 19)["chove"]
            assert rw_tempo("startup", 4, "domingo", 14)["chove"] and not rw_tempo("startup", 4, "domingo", 10)["chove"]
            assert not rw_tempo("saude", 4, "domingo", 14)["chove"]
            assert rw_tempo("startup", 5, "livre")["dia"] == "segunda"
            assert rw_tempo("saude", 7, "livre")["dia"] == "testes"
            assert rw_tempo("saude", 8, "livre")["dia"] == "ultimo_dia"
            assert rw_tempo("corporativo", 7, "livre")["dia"] == "quinta"
            assert rw_tempo("startup", 6, "sexta")["texto"] == _("Sol")

    testcase madrugada_da_terca:
        python:
            for rota in ("saude", "corporativo", "startup"):
                for hora in (0, 3, 5):
                    assert rw_tempo(rota, 6, "terca", hora)["chove"] == (rota != "startup")
                assert not rw_tempo(rota, 6, "terca", 6)["chove"]
