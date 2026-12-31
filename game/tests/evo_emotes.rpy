# Sinais de reação nas falas e nos retratos.
init python:
    RW_P05_CENAS = {
        # Entrada real, ID no mapa, fundo claro, fundo escuro.
        "sono": ("im_saude_s4_conversar_developer_security", 8, "escritorio_interior_tarde", "escritorio_interior_noite"),
        "exclamacao": ("im_saude_s4_estudar_sala_reunioes", 9, "sala_reunioes_tarde", "escritorio_interior_noite"),
        "interrogacao": ("im_saude_s4_ajudar_developer_test", 10, "refeitorio_tarde", "escritorio_interior_noite"),
        "duvida_davi": ("im_startup_s2_ajudar_st_techlead", 66, "startup_coworking_tarde", "startup_coworking_noite"),
        "gota": ("im_startup_s3_conversar_st_mobile", 67, "startup_coworking_tarde", "startup_coworking_noite"),
        "tensao": ("im_startup_s4_conversar_st_estudante", 68, "bandejao_universitario_tarde", "startup_coworking_noite"),
        "lampada": ("co_14_comemoracao", 48, "compasso_escritorio_tarde_ocupado", "compasso_escritorio_noite"),
        "pensamento": ("im_corporativo_s4_conversar_co_dev", 77, "refeitorio_torre_mesa_meio", "compasso_escritorio_noite"),
        "maos_juntas": ("co_14_comemoracao", 23, "compasso_escritorio_festa_bolo", "compasso_escritorio_noite"),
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

    def rw_p05_livre(tag):
        tipo = next(i["tipo"] for i in vn_emote_ativos() if i["tag"] == tag)
        p = vn_emote_lugar(tag, tipo)
        if not p:
            return False
        a,b,c,d = p.caixa
        x,y,x1,y1 = vn_emote_cabeca(tag)
        w = x1-x
        if max(a-x1, x-c, b-y1, y-d) > w*.13:
            return False
        if _vn_sinais.cruza(p.caixa, (x+.10*w, y+.275*w, x1-.10*w, y1)):
            return False
        camera = cam25_estado()
        if camera and camera[0]:
            _, ox, oy, z = camera
            zoom = config.perspective[1] / (config.perspective[1] + z)
            a, b, c, d = (960+(a-960-ox)*zoom, 540+(b-540-oy)*zoom,
                          960+(c-960-ox)*zoom, 540+(d-540-oy)*zoom)
        if min(a, b, 1920-c, 1080-altura_caixa_fala(texto_maior_ativo())-d) < 0:
            return False
        return not any(_vn_sinais.cruza((a,b,c,d), o) for o in _vn_emote_obstaculos() + [(1720,0,1920,100)])

testsuite evo_emotes:
    enabled False
    before testcase:
        $ renpy._p05_idioma = _preferences.language
        $ renpy._p05_prefs = (persistent.texto_maior, persistent.vida_movimento, persistent.vn_emotes, _preferences.text_cps, _preferences.transitions)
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
        $ persistent.texto_maior, persistent.vida_movimento, persistent.vn_emotes, _preferences.text_cps, _preferences.transitions = renpy._p05_prefs
        $ del renpy._p05_prefs

    testcase catalogo_e_falas:
        assert eval len(VN_EMOTES) == 21 and set(VN_EMOTES) == set(VN_EMOTE_LEITURA)
        assert eval len(VN_EMOTES_CENAS) == len({(m["source"].rsplit(":", 1)[0], m["text"]) for m in VN_EMOTES_CENAS}) == 89
        assert eval all(m["emote"] in VN_EMOTES for m in VN_EMOTES_CENAS)
        assert eval all(renpy.loadable(VN_EMOTE_ARTE.format(t)) for t in VN_EMOTES)
        assert eval not {"riso", "preocupacao", "confusao"}.intersection(VN_EMOTES)

    testcase retratos:
        parameter cid = ["developer_requirements", "st_mentora", "st_mobile"]
        $ rw_p05_chat = {"developer_requirements": "exclamacao", "st_mentora": "gota", "st_mobile": "exclamacao"}
        assert eval CHAT_EMOTES_ROTEIRO[(cid, "apresentacao", None)] == rw_p05_chat[cid]
        assert eval set(CHAT_EMOTES_ROTEIRO.values()) <= set(VN_EMOTES)
        $ conversa_entregar(cid, "roteiro:apresentacao::assistant", cid, "Oi!")
        assert eval chat_sinal(cid) is not None
        assert eval renpy.render(chat_sinal(cid), 100, 100, 0, 0).get_size() == (56, 56)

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
        assert eval rw_p05_livre(rw_p05_esperado[0])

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
        parameter caso = ["sono", "exclamacao", "interrogacao", "duvida_davi", "gota", "tensao", "lampada", "pensamento", "maos_juntas"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_p05_label, rw_p05_id, rw_p05_claro, rw_p05_escuro = RW_P05_CENAS[caso]
        if eval rw_p05_id in (9, 23):
            $ persistent.vida_movimento = True
            $ _preferences.transitions = 0
        $ rw_p05_sinal = "interrogacao" if caso == "duvida_davi" else caso
        $ chosen_job = "saude" if "saude" in rw_p05_label else ("startup" if "startup" in rw_p05_label else "corporativo")
        $ renpy.show("bg " + rw_p05_claro)
        run Jump(rw_p05_label)
        if eval rw_p05_sinal == "maos_juntas":
            advance until screen "choice" timeout 30
            click id "choice_opcao_0"
            advance until screen "choice" timeout 30
            click id "choice_opcao_1"
        if eval caso == "duvida_davi":
            advance until screen "choice" timeout 30
            pause 0.5
            click id "choice_opcao_0"
        advance until eval rw_p05_na_fala(rw_p05_id) timeout 30
        assert eval [i["tipo"] for i in vn_emote_ativos()] == [rw_p05_sinal]
        $ rw_p05_item = vn_emote_ativos()[0]
        if eval rw_p05_id in (23, 66):
            assert eval renpy.get_attributes(rw_p05_item["tag"]) == (("chegada",) if rw_p05_id == 23 else ("serious",))
        assert eval not rw_p05_item["animado"]
        assert eval rw_p05_livre(rw_p05_item["tag"])
        assert eval renpy.get_screen("vn_emotes", layer="master")._tts(False) == (__(VN_EMOTE_LEITURA[rw_p05_sinal]) if rw_p05_item["ler"] else "")
        screenshot rw_insp.cap(caso + "_claro", maior)
        # A gravação do primeiro PNG pode consumir toda a duração do sinal.
        $ renpy.show("bg " + rw_p05_escuro, zorder=-1)
        $ renpy.hide_screen("vn_emotes", layer="master")
        $ rw_p05_item.pop("desenho")
        $ renpy.show_screen("vn_emotes")
        $ renpy.restart_interaction()
        pause .1
        assert eval renpy.showing("bg " + rw_p05_escuro)
        screenshot rw_insp.cap(caso + "_escuro", maior)

    testcase enquadramento:
        parameter numero = [19, 20, 32, 34, 35, 36, 37, 38, 39, 40, 88]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        # A câmera aplica o foco já no primeiro quadro, sem esperar o gesto acabar.
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 0
        $ chosen_job = "corporativo" if numero == 20 else "startup" if numero in (19, 40) else "saude"
        if eval numero == 19:
            $ renpy.show("bg startup_coworking_tarde")
            run Jump("im_startup_s4_conversar_st_ceo")
            advance until screen "choice" timeout 30
            click id "choice_opcao_1"
        elif eval numero == 88:
            run Jump("_feedback_scene_20_deploy_final_140")
            advance until screen "choice" timeout 30
            click id "choice_opcao_0"
        elif eval numero >= 37:
            $ rw_p05_visita = {37: "nina_cafe", 38: "guto_cine", 39: "antonio_cafe", 40: "joana_cafe"}[numero]
            $ renpy.show("bg favor_cine_foyer" if numero == 38 else "bg cafe_esquina_tarde")
            $ convivencia_mostrar(CONVIVENCIA_ENCONTROS[rw_p05_visita]["cid"], rw_p05_visita)
            run Jump(CONVIVENCIA_ENCONTROS[rw_p05_visita]["label"])
        elif eval numero == 20:
            run Jump("co_05_entrevista")
            advance until screen "choice" timeout 30
            click id "choice_opcao_1"
        elif eval numero == 32:
            run Call("favor_historia_prova_cena", "evento")
        elif eval numero == 34:
            $ contato_favor_nara = True
            $ sa_cadastro_aberta = True
            $ sa_cadastro_ensaiar("nome_ausente")
            run Call("favor_historia_portfolio", "continuidade")
            advance until screen "choice" timeout 30
            click id "choice_opcao_1"
            advance until screen "favor_folha" timeout 30
            click id "favor_voltar"
        else:
            $ contato_favor_sergio = True
            run Call("favor_historia_catalogo", "preparar" if numero == 35 else "retorno")
        advance until eval rw_p05_na_fala(numero) timeout 30
        pause .12
        assert screen "say"
        assert eval len(vn_emote_ativos()) == 1
        $ rw_p05_alvo = vn_emote_ativos()[0]["tag"]
        if eval numero in (19, 88):
            assert eval renpy.get_attributes(rw_p05_alvo) == ("positive",)
        if eval numero in (20, 32, 35):
            assert eval cam25_estado() and cam25_estado()[0] and cam25_estado()[3] < 0
        screenshot rw_insp.cap("fala_%02d" % numero, maior)
        assert eval rw_p05_livre(rw_p05_alvo)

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
                "chegada": (23,),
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
                "neutral": (11, 14, 16, 33, 39, 40, 42, 48, 52, 57, 70, 71, 78),
                "notebook": (81, 82),
                "positive": (2, 3, 6, 19, 32, 51, 88),
                "retorno": (73,),
                "retorno_neutral": (40,),
                "retorno_positive": (36, 76),
                "retorno_thinking": (68,),
                "sentada": (13, 15, 43, 45, 58),
                "sentado": (44,),
                "serious": (22, 26, 55, 66, 72, 75, 83),
                "telao neutral": (12,),
                "telao serious": (12,),
                "thinking": (4, 7, 8, 9, 17, 21, 24, 25, 31, 35, 46, 47, 49, 56, 59, 63, 67, 74, 77, 79),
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
