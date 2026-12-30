# P05. Rodar após aplicar o mapa da 1F e encaixar as três respostas do celular.
init python:
    RW_P05_CENAS = {
        # Entrada real, ID no mapa, fundo claro, fundo escuro.
        "reticencias": ("im_saude_s4_conversar_developer_security", 8, "escritorio_interior_tarde", "escritorio_interior_noite"),
        "exclamacao": ("im_saude_s4_estudar_sala_reunioes", 9, "sala_reunioes_tarde", "escritorio_interior_noite"),
        "interrogacao": ("im_saude_s4_ajudar_developer_test", 10, "refeitorio_tarde", "escritorio_interior_noite"),
        "rabisco": ("im_startup_s2_ajudar_st_techlead", 66, "startup_coworking_tarde", "startup_coworking_noite"),
        "gota": ("im_startup_s3_conversar_st_mobile", 67, "startup_coworking_tarde", "startup_coworking_noite"),
        "tensao": ("im_startup_s4_conversar_st_estudante", 68, "bandejao_universitario_tarde", "startup_coworking_noite"),
        "lampada": ("co_14_comemoracao", 48, "compasso_escritorio_tarde_ocupado", "compasso_escritorio_noite"),
        "pensamento": ("im_corporativo_s4_conversar_co_dev", 77, "refeitorio_torre_mesa_meio", "compasso_escritorio_noite"),
        "coracao": ("co_14_comemoracao", 23, "compasso_escritorio_festa_bolo", "compasso_escritorio_noite"),
    }

    def rw_p05_na_fala(numero):
        arquivo, linha = renpy.get_filename_line()
        origem = "%s:%s" % (arquivo.replace("\\", "/"), linha)
        return any(m.get("id") == numero and m["source"] == origem for m in VN_EMOTES_CENAS)

    def rw_p05_folha(rota):
        if rota == "saude":
            renpy.show("bg escritorio_tarde_quadro")
            config.show("developer_requirements neutral", at_list=[sa_lugar(left_zoom, 420)])
            config.show("developer_quality positive", at_list=[sa_lugar(right_zoom)])
        elif rota == "startup":
            renpy.show("bg startup_coworking_mesa_tarde")
            config.show("st_mentora neutral", at_list=[st_lugar("atras")])
            config.show("st_qualidade sentada", at_list=[st_lugar("sentada")])
        else:
            renpy.show("bg compasso_escritorio_janela_tarde")
            config.show("co_mentora mesa_neutral", at_list=[corp_mesa(585, 225, .34)])
            config.show("co_qualidade neutral", at_list=[corp_pos(1480, .62)])

    def rw_p05_livre(tag, lado):
        ponto = vn_emote_ancora(tag)
        if not ponto:
            return False
        x, y = ponto
        base = y + lado * 24 / 512.0
        if not (lado / 2 <= x <= config.screen_width - lado / 2 and lado <= base <= config.screen_height):
            return False
        if y > vn_emote_cabeca(tag)[1] + .6 * lado:
            return False
        if renpy.get_screen("vn_folha"):
            for a, b, c, d in [(630, 175, 1290, 1080), (1400, 145, 1484, 193)]:
                if x + lado / 2 > a and x - lado / 2 < c and base > b and base - lado < d:
                    return False
        for pessoa in renpy.get_showing_tags("master"):
            if pessoa in VN_EMOTES_CABECAS:
                a, b, c, d = vn_emote_cabeca(pessoa)
                if x + lado / 2 > a and x - lado / 2 < c and base > b and base - lado < d:
                    return False
        return True

testsuite evo_emotes:
    enabled False
    before testcase:
        $ renpy._p05_idioma = _preferences.language
        $ renpy._p05_prefs = (persistent.texto_maior, persistent.vida_movimento, persistent.vn_emotes, _preferences.text_cps)
        $ persistent.vn_emotes = True
        $ persistent.vida_movimento = False
        $ _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ renpy.hide_screen("quarto_ambiente")
        $ renpy.scene()
        $ set_time(15, 0)

    after testcase:
        if eval _preferences.language != renpy._p05_idioma:
            $ renpy.change_language(renpy._p05_idioma)
        $ del renpy._p05_idioma
        $ persistent.texto_maior, persistent.vida_movimento, persistent.vn_emotes, _preferences.text_cps = renpy._p05_prefs
        $ del renpy._p05_prefs

    testcase somente_os_nove_sinais:
        assert eval set(VN_EMOTES) == set(RW_P05_CENAS) == set(VN_EMOTE_LEITURA)
        assert eval len(VN_EMOTES_CENAS) == len({(m["source"].rsplit(":", 1)[0], m["text"]) for m in VN_EMOTES_CENAS}) == 89
        assert eval {m["emote"] for m in VN_EMOTES_CENAS} == set(VN_EMOTES)
        assert eval all(renpy.loadable(VN_EMOTE_ARTE.format(t)) for t in VN_EMOTES)
        assert eval not {"riso", "preocupacao", "confusao"}.intersection(VN_EMOTES)

    testcase retratos:
        $ rw_p05_chat = {"developer_requirements": "exclamacao", "st_mentora": "gota", "st_mobile": "exclamacao"}
        assert eval all(CHAT_EMOTES_ROTEIRO[(cid, "apresentacao", None)] == tipo for cid, tipo in rw_p05_chat.items())
        assert eval set(CHAT_EMOTES_ROTEIRO.values()) <= set(VN_EMOTES)
        assert eval all(renpy.render(chat_emote_roteiro(cid, [("assistant", __(_chat_resposta_curada(cid, "apresentacao", None)))]), 100, 100, 0, 0).get_size() == (56, 56) for cid in rw_p05_chat)

    testcase folhas:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = rota
        $ rw_p05_folha(rota)
        run Jump("vn_reacao_" + rota)
        advance until screen "vn_folha"
        pause .1
        assert screen "vn_sinal_releitura"
        $ rw_p05_esperado = {"saude": ("developer_quality", "lampada"), "startup": ("st_mentora", "pensamento"), "corporativo": ("co_qualidade", "lampada")}[rota]
        assert eval [(i["tag"], i["tipo"]) for i in vn_emote_ativos()] == [rw_p05_esperado]
        screenshot rw_insp.cap("folha_" + rota, maior)
        assert eval rw_p05_livre(rw_p05_esperado[0], vn_emote_tamanho())

    testcase fala_traduzida:
        $ renpy.change_language("english")
        run Jump("scene_5_preparacao_entrevista")
        advance until eval renpy.get_translation_identifier() == "scene_5_preparacao_entrevista_ae4f2d96" timeout 30
        assert eval "/tl/english/" in renpy.get_filename_line()[0].replace("\\", "/")
        assert eval [(i["tag"], i["tipo"]) for i in vn_emote_ativos()] == [("developer_requirements", "interrogacao")]

    testcase contencao_sem_minijogo:
        $ chosen_job = "corporativo"
        $ persistent.vida_movimento = True
        assert eval not _vn_emote_movimento()
        $ _preferences.transitions = 2
        run Jump("co_16b_contencao")
        advance until eval rw_p05_na_fala(92) timeout 30
        assert eval [(i["tag"], i["tipo"], i["animado"]) for i in vn_emote_ativos()] == [("co_dev", "rabisco", True)]
        advance until eval not rw_p05_na_fala(92)
        assert eval vn_emote_ativos() == []

    testcase cena:
        parameter sinal = ["reticencias", "exclamacao", "interrogacao", "rabisco", "gota", "tensao", "lampada", "pensamento", "coracao"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_p05_lado = 130 if maior else 112
        $ rw_p05_label, rw_p05_id, rw_p05_claro, rw_p05_escuro = RW_P05_CENAS[sinal]
        $ chosen_job = "saude" if "saude" in rw_p05_label else ("startup" if "startup" in rw_p05_label else "corporativo")
        $ renpy.show("bg " + rw_p05_claro)
        run Jump(rw_p05_label)
        if eval sinal == "coracao":
            advance until screen "choice" timeout 30
            click id "choice_opcao_0"
            advance until screen "choice" timeout 30
            click id "choice_opcao_1"
        advance until eval rw_p05_na_fala(rw_p05_id) timeout 30
        assert eval [i["tipo"] for i in vn_emote_ativos()] == [sinal]
        $ rw_p05_item = vn_emote_ativos()[0]
        assert eval not rw_p05_item["animado"]
        assert eval renpy.render(vn_emote_desenho(sinal), 1920, 1080, .5, .5).get_size() == (rw_p05_lado, rw_p05_lado)
        assert eval rw_p05_livre(rw_p05_item["tag"], rw_p05_lado)
        assert eval renpy.get_screen("vn_emotes", layer="master")._tts(False) == (__(VN_EMOTE_LEITURA[sinal]) if rw_p05_item["ler"] else "")
        screenshot rw_insp.cap(sinal + "_claro", maior)
        # A gravação do primeiro PNG pode consumir toda a duração do sinal.
        $ renpy.show("bg " + rw_p05_escuro, zorder=-1)
        $ renpy.hide_screen("vn_emotes", layer="master")
        $ rw_p05_item.pop("desenho")
        $ renpy.show_screen("vn_emotes")
        $ renpy.restart_interaction()
        pause .1
        assert eval renpy.showing("bg " + rw_p05_escuro)
        screenshot rw_insp.cap(sinal + "_escuro", maior)

# Rodar com o mapa aplicado e as medidas da frente Encaixe. O padrão de
# personagem não serve como prova de que a pose exibida foi medida.
testsuite evo_emotes_encaixe:
    enabled False
    testcase todas_as_poses_com_medida_propria:
        python hide:
            por_id = {m["id"]: m["character"] for m in VN_EMOTES_CENAS}
            poses = {
                "alternativo_neutral": (37, 38),
                "base_positive": (85,),
                "cafe enthusiastic": (5, 87),
                "caixa_neutral": (30,),
                "campus_laugh": (84,),
                "digitando": (18,),
                "enthusiastic": (10, 65, 86),
                "ilha_thinking": (60,),
                "mesa": (34,),
                "mesa positive": (80,),
                "mesa serious": (1, 50, 64),
                "mesa_neutral": (53, 61, 69),
                "mesa_serious": (92,),
                "mesa_thinking": (20, 54, 62),
                "neutral": (11, 14, 16, 33, 39, 40, 42, 48, 52, 57, 66, 70, 71, 78),
                "notebook": (81, 82),
                "positive": (2, 3, 6, 32, 51),
                "retorno": (73,),
                "retorno_neutral": (40,),
                "retorno_positive": (36, 76),
                "retorno_thinking": (68,),
                "sentada": (13, 15, 43, 45, 58),
                "sentado": (44,),
                "serious": (22, 23, 26, 55, 72, 75, 83),
                "telao neutral": (12,),
                "telao serious": (12,),
                "thinking": (4, 7, 8, 9, 17, 19, 21, 24, 25, 31, 35, 46, 47, 49, 56, 59, 63, 67, 74, 77, 79, 88),
            }
            # A caneta volta na entrada do encontro. As outras falas são das
            # semanas 3, 7 e 6, com a alternativa de ficar no campus.
            roupas = {r["roupa"] for r in JOICE_ROTINA.values()} | JOICE_LOOKS_ATIVOS
            poses_joice = {
                27: [roupa + "_neutral" for roupa in sorted(roupas | {"mesa", "cafe"})],
                28: ["tapete_neutral", "casa_positive", "campus_positive", "mesa_positive"],
                29: ["praia_thinking", "passeio_thinking", "campus_thinking", "mesa_thinking"],
                41: ["escrivaninha_thinking", "campus_thinking", "mesa_thinking"],
            }
            for i, opcoes in poses_joice.items():
                for pose in opcoes:
                    poses[pose] = poses.get(pose, ()) + (i,)
            assert {i for ids in poses.values() for i in ids} == set(por_id)
            faltam = []
            for pose, ids in poses.items():
                for i in ids:
                    tag = por_id[i]
                    if tag in VN_EMOTES_CABECAS:
                        medida = VN_EMOTES_CABECAS[tag]["poses"].get(pose)
                    else:
                        medida = VN_EMOTES_FAVOR_PESSOA.get(tag.removeprefix("favor_") + "/" + pose)
                    if not medida:
                        faltam.append((i, tag, pose))
            assert not faltam, ("Depende do Encaixe", faltam)
