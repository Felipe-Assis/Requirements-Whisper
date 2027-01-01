# Acusa fundo que entrou no jogo sem imagem, vida, som, luz ou horário. Roda depois do init porque
# é ali que nascem os planos e os apelidos de áudio, que não aparecem nos JSON.
init python:
    def fundos_faltantes(registros, exigidos, excecoes):
        faltas = []
        for destino, nomes in exigidos.items():
            for nome in sorted(nomes - registros[destino]):
                if excecoes.get((destino, nome)):
                    continue
                origem = ", ".join(k for k, grupo in registros.items() if nome in grupo)
                faltas.append("%s sem %s (em %s)" % (nome, destino, origem))
        return faltas

    def conferir_fundos():
        import json
        with renpy.file("data/audio_local.json") as arquivo:
            manifesto = json.load(arquivo)["bindings"]
        imagens = {n[3:] for n in renpy.list_images() if n.startswith("bg ")}
        # cenario_chegada passa a própria imagem em what=. No Pontes o
        # som vem da entrada, mesmo quando se vê o exterior.
        fachadas = {n for n, d in VIDA_LUGARES.items()
            if d.get("arquivo") in RW_AMBIENTES_ARTE and renpy.loadable(d["arquivo"])}
        som_da_entrada = {"favor_pontes_exterior": "favor_pontes_entrada",
            "favor_pontes_exterior_noite": "favor_pontes_entrada_noite"}
        registros = {
            "declaração": {" ".join(no.imgname[1:]) for no in renpy.game.script.all_stmts
                if isinstance(no, renpy.ast.Image) and no.filename.startswith("game/data/")
                and no.imgname[0] == "bg"},
            "audio_local.json": {k[3:] for k in manifesto if k.startswith("bg ")},
            "roteiro": {" ".join(no.imspec[0][1:]) for no in renpy.game.script.all_stmts
                if isinstance(no, (renpy.ast.Scene, renpy.ast.Show)) and no.imspec
                and no.filename.startswith("game/story/") and not no.imspec[1]
                and no.imspec[0][:1] == ("bg",) and len(no.imspec[0]) > 1},
            "imagem": imagens | fachadas,
            "fachada": fachadas,
            "vida_lugares": set(VIDA_LUGARES),
            "LUZ_PLANOS": set(LUZ_PLANOS),
            "SOMBRA_PLANOS": set(SOMBRA_PLANOS),
            "CENARIO_PLANOS": set(CENARIO_PLANOS),
            "CENARIO_FRENTE": set(CENARIO_FRENTE),
            "RW_VIVOS_FUNDOS": set(RW_VIVOS_FUNDOS),
            "trajeto": {"cidade_" + p for p in CIDADE_PLANOS},
            "horário": {"cidade_" + p for p, d in CIDADE_PLANOS.items() if d.get("luz")},
            "vínculo": {k[3:] for k in RW_AUDIO["bindings"] if k.startswith("bg ")},
            "apelido": {k[3:] for k in RW_AUDIO.get("planos", {}) if k.startswith("bg ")},
        }
        # evolucao25d_g3.rpy cria som noturno até para a cabine e a plateia
        # sem janelas. Só descarte o vínculo gerado, nunca um uso no roteiro.
        for nome, (_, _, muda_a_noite) in G3_PLANOS.items():
            if not muda_a_noite:
                registros["vínculo"].discard(nome + "_noite")
        todos = set().union(*registros.values())
        registros["som"] = {n for n in todos if rw_audio_resolve(
            "bg " + som_da_entrada.get(n, n), "saude", "")}
        # Só as cenas com gente, piso visível ou móveis separados pedem esses
        # registros. Os planos de referência abaixo têm essa obrigação.
        exigidos = {
            "imagem": todos,
            "vida_lugares": todos,
            # Um apelido do diretor de áudio pode mascarar uma linha ausente
            # do manifesto. É o caso do terraço antes de 235082fb.
            "audio_local.json": registros["declaração"],
            "som": todos,
            "horário": {n for n in imagens if n.startswith("cidade_")},
            "fachada": {n for n, d in VIDA_LUGARES.items() if d["grupo"] == "fachadas"},
            "LUZ_PLANOS": {"escritorio_noite_bancada", "startup_terraco_noite",
                "startup_coworking_noite", "compasso_escritorio_janela_poente",
                "sala_servidores_neide", "joice_sofa_chuva_noite"},
            "SOMBRA_PLANOS": {"escritorio_interior_tarde", "startup_terraco_noite",
                "ponto_noite", "compasso_escritorio_noite", "cafe_torre_terreo_noite"},
            "CENARIO_PLANOS": {"startup_coworking_chegada", "compasso_escritorio_aberto"},
        }
        excecoes = {
            ("som", "camadas_fundo"): "Demonstração exclusiva de tests/camadas_demo.rpy.",
            ("som", "praia_areia_janeiro"): "mar_virada toca as ondas diretamente, sem trilha.",
            ("vida_lugares", "central_atendimento_baia_tarde"): "Arte de central_atendimento_baia em telas_vivas.rpy.",
            ("som", "central_atendimento_baia_tarde"): "A cena mantém o nome central_atendimento_baia.",
        }
        for arte in ("compasso_escritorio_poente", "compasso_escritorio_poente_ocupado",
                     "escritorio_interior_poente_ocupado"):
            excecoes["som", arte] = "ConditionSwitch em telas_vivas.rpy mantém o nome da tarde."
        return fundos_faltantes(registros, exigidos, excecoes)

testsuite conferir_fundos:
    testcase ausencia_e_excecao:
        python hide:
            registros = {"imagem": {"startup_terraco_poente", "praia_areia_janeiro"},
                "som": {"startup_terraco_poente"}, "audio_local.json": set()}
            erros = fundos_faltantes(registros, {"som": registros["imagem"],
                "audio_local.json": {"startup_terraco_poente"}},
                {("som", "praia_areia_janeiro"): "Ondas tocadas pela cena."})
            assert erros == ["startup_terraco_poente sem audio_local.json (em imagem, som)"], erros

    testcase registros_do_jogo:
        python hide:
            faltas = conferir_fundos()
            assert not faltas, "\n".join(faltas)
