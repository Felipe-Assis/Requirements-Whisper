# P05. Rodar após aplicar o mapa da 1F e encaixar as três respostas do celular.
init python:
    RW_P05_CENAS = {
        # Entrada real, trecho da fala, fundo claro, fundo escuro.
        "reticencias": ("im_saude_s4_conversar_developer_security", "Um dia comum. Log", "escritorio_interior_tarde", "escritorio_interior_noite"),
        "exclamacao": ("im_saude_s4_estudar_sala_reunioes", "É quase o tamanho do cadastro", "sala_reunioes_tarde", "escritorio_interior_noite"),
        "interrogacao": ("im_saude_s4_ajudar_developer_test", "Me lembra a regra?", "refeitorio_tarde", "escritorio_interior_noite"),
        "rabisco": ("im_startup_s2_ajudar_st_techlead", "achei que tinha sido ideia sua", "startup_coworking_tarde", "startup_coworking_noite"),
        "gota": ("im_startup_s3_conversar_st_mobile", "Fui pesquisar. Agora eu sei", "startup_coworking_tarde", "startup_coworking_noite"),
        "tensao": ("im_startup_s4_conversar_st_estudante", "se duplicar pra elas", "bandejao_universitario_tarde", "startup_coworking_noite"),
        "lampada": ("co_14_comemoracao", "Tenho uma ideia de bolo", "compasso_escritorio_tarde_ocupado", "compasso_escritorio_noite"),
        "pensamento": ("im_corporativo_s4_conversar_co_dev", "Mas pensei nisso a semana toda", "refeitorio_torre_mesa_meio", "compasso_escritorio_noite"),
        "coracao": ("co_14_comemoracao", "Até as bobas.", "compasso_escritorio_festa_bolo", "compasso_escritorio_noite"),
    }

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
        for pessoa in renpy.get_showing_tags("master"):
            if pessoa in VN_EMOTES_CABECAS:
                a, b, c, d = vn_emote_cabeca(pessoa)
                if x + lado / 2 > a and x - lado / 2 < c and base > b and base - lado < d:
                    return False
        return True

testsuite evo_emotes:
    enabled False
    before testcase:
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
        $ persistent.texto_maior, persistent.vida_movimento, persistent.vn_emotes, _preferences.text_cps = renpy._p05_prefs
        $ del renpy._p05_prefs

    testcase somente_os_nove_sinais:
        assert eval set(VN_EMOTES) == set(RW_P05_CENAS) == set(VN_EMOTE_LEITURA)
        assert eval len(VN_EMOTES_CENAS) == len({(m["source"].rsplit(":", 1)[0], m["text"]) for m in VN_EMOTES_CENAS}) == 89
        assert eval {m["emote"] for m in VN_EMOTES_CENAS} == set(VN_EMOTES)
        assert eval all(renpy.loadable(VN_EMOTE_ARTE.format(t)) for t in VN_EMOTES)
        assert eval not {"riso", "preocupacao", "confusao"}.intersection(VN_EMOTES)

    testcase retratos:
        $ rw_p05_chat = {"developer_requirements": "reticencias", "st_mentora": "gota", "st_mobile": "exclamacao"}
        assert eval all(CHAT_EMOTES_ROTEIRO[(cid, "apresentacao", None)] == tipo for cid, tipo in rw_p05_chat.items())
        assert eval set(CHAT_EMOTES_ROTEIRO.values()) <= set(VN_EMOTES)
        assert eval all(renpy.render(chat_emote_roteiro(cid, [("assistant", __(_chat_resposta_curada(cid, "apresentacao", None)))]), 100, 100, 0, 0).get_size() == (56, 56) for cid in rw_p05_chat)

    testcase contencao_sem_minijogo:
        $ chosen_job = "corporativo"
        $ persistent.vida_movimento = True
        assert eval not _vn_emote_movimento()
        $ _preferences.transitions = 2
        run Jump("co_16b_contencao")
        advance until "e a lista continua descendo" timeout 30
        assert eval [(i["tag"], i["tipo"], i["animado"]) for i in vn_emote_ativos()] == [("co_dev", "rabisco", True)]
        advance until "Tem que encerrar a sessão também."
        assert eval vn_emote_ativos() == []

    testcase cena:
        parameter sinal = ["reticencias", "exclamacao", "interrogacao", "rabisco", "gota", "tensao", "lampada", "pensamento", "coracao"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_p05_lado = 130 if maior else 112
        $ rw_p05_label, rw_p05_trecho, rw_p05_claro, rw_p05_escuro = RW_P05_CENAS[sinal]
        $ chosen_job = "saude" if "saude" in rw_p05_label else ("startup" if "startup" in rw_p05_label else "corporativo")
        $ renpy.show("bg " + rw_p05_claro)
        run Jump(rw_p05_label)
        if eval sinal == "coracao":
            advance until screen "choice" timeout 30
            click id "choice_opcao_0"
            advance until screen "choice" timeout 30
            click id "choice_opcao_1"
        advance until expression rw_p05_trecho timeout 30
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
