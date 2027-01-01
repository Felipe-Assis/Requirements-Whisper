# Cenas internas dos favores em planos (docs/evolucao25d/g3.md). Percorre cada etapa pelo roteiro real,
# confere câmera, fundo e sobras em toda fala e, com RW_G3_CAP definida, grava um quadro por fala.
# Desligada por padrão; saves e capturas fora do repositório:
#   $env:RW_G3_CAP = "X:/dev-tmp/requirements-whisper/<tarefa>/cap"
# RW_G3_SALVAR = "2,7": grava um save (g3-<caso>-<passo>) nesses passos. Para conferir saves antigos, copie este arquivo para
# a versão anterior, rode evolucao25d_g3 com RW_G3_SALVAR, passe o jogo atual por cima mantendo os .rpyc e rode
# evolucao25d_g3_saves com o mesmo --savedir exclusivo.
# RW_G3_FILME = outra pasta: liga as transições e grava também o movimento, vários quadros pequenos por fala.
#   & "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test evolucao25d_g3 --savedir "<pasta>"
default rw_g3_caso = None
default rw_g3_retorno = None
default rw_g3_fim = False
default rw_g3_bg = None

label rw_g3_cena:
    scene bg quarto_manha
    $ rw_g3_fim = False
    $ im_local = FAVORES_ETAPA_POI[rw_g3_caso["favor"]][rw_g3_caso["etapa"]]
    $ im_mostrar_local({"poi": im_local})
    $ rw_g3.fundo_inicial()
    call expression "favor_historia_" + rw_g3_caso["favor"] pass (etapa=rw_g3_caso["etapa"]) from _rw_g3_cena
    $ rw_g3_retorno = _return
    $ rw_g3_fim = True
    "Fim da cena g3."
    return

# Uma fala antes da cena: depois de um Jump do teste, o save volta ao último ponto em que se avançou.
label rw_g3_save:
    "Antes da cena g3."
    jump rw_g3_cena

label rw_g3_epilogo:
    scene bg tela_conquistas
    $ rw_g3_fim = False
    $ rw_g3.fundo_inicial()
    call favores_historias_epilogo from _rw_g3_epilogo
    $ rw_g3_fim = True
    "Fim da cena g3."
    return

init 998 python in rw_g3:
    import os
    import time
    import store
    renpy = store.renpy
    E = {"ativo": False, "erros": []}

    def caso(favor, etapa, semana, hora, escolhas=None, menus=(), folha=0):
        return {"favor": favor, "etapa": etapa, "semana": semana, "hora": hora, "escolhas": escolhas or {}, "menus": menus, "folha": folha,
                "nome": "%s_%s%s%s" % (favor, etapa, "_noite" if hora >= 18 else "", "_" + "_".join(str(v) for v in (escolhas or {}).values()) if escolhas else ("_%d" % folha if folha else ""))}

    CASOS = [
        caso("jantar", "preparar", 7, 11), caso("jantar", "preparar", 7, 18, folha=1), caso("jantar", "preparar", 7, 15, folha=2),
        caso("jantar", "retorno", 8, 15, {"panela": "emprestada", "cardapio": "turnos", "tarefa": "mesa"}),
        caso("jantar", "retorno", 8, 18, {"panela": "ficou", "cardapio": "prato", "tarefa": "lavar"}),
        caso("jantar", "continuidade", 8, 15, {"panela": "devolvida"}),
        caso("cineclube", "preparar", 5, 15), caso("cineclube", "evento", 7, 19), caso("cineclube", "evento", 7, 15, {"formato": "roda"}),
        caso("cineclube", "retorno", 8, 15, {"formato": "comentada", "trecho_autorizado": True}), caso("cineclube", "continuidade", 8, 15),
        caso("portfolio", "preparar", 4, 15), caso("portfolio", "retorno", 5, 15, {"abertura": "tema", "legenda": "sombra"}),
        caso("portfolio", "retorno", 5, 18, {"abertura": "processo"}), caso("portfolio", "continuidade", 6, 15),
        caso("catalogo", "preparar", 5, 15), caso("catalogo", "preparar", 5, 18), caso("catalogo", "retorno", 6, 15, {"formato": "vitrine", "manutencao": "lista"}),
        caso("catalogo", "continuidade", 7, 15),
        caso("academia", "preparar", 3, 9), caso("academia", "preparar", 3, 18), caso("academia", "retorno", 5, 15), caso("academia", "continuidade", 6, 15),
        caso("voluntariado", "preparar", 5, 10), caso("voluntariado", "retorno", 7, 15, {"tarde": "adiada"}), caso("voluntariado", "continuidade", 8, 15),
    ]
    TODOS = CASOS
    filtro = os.environ.get("RW_G3_SO")
    if filtro:
        CASOS = [c for c in CASOS if any(c["nome"].startswith(f) for f in filtro.split(","))]

    def preparar(numero, casos=None):
        """Estado de entrada do caso; False quando o filtro RW_G3_SO deixou menos casos."""
        casos = casos or CASOS
        if numero >= len(casos):
            return False
        c = casos[numero]
        store.persistent.texto_maior = os.environ.get("RW_G3_MAIOR") == "1"
        store.rw_g3_caso, store.im_semana_atual = c, c["semana"]
        store.set_time(c["hora"], 0)
        store.hud_avisos_limpar()
        if c["etapa"] != "preparar":
            store.favor_iniciar(c["favor"])
            store.favor_escolher(c["favor"], "convite", "aceito")
            for chave, valor in c["escolhas"].items():
                store.favor_escolher(c["favor"], chave, valor)
            if c["escolhas"].get("panela") == "emprestada":
                store.favor_emprestar("jantar", "jantar_panela_funda", store.NOME_NPC_ROOMMATE, 8)
        ligar(c["nome"])
        return True

    def preparar_epilogo():
        store.im_semana_atual = 8
        for fid in store.FAVORES_ETAPA_POI:
            store.favor_iniciar(fid)
            store.favor_escolher(fid, "convite", "aceito")
            for etapa in ("preparar", "evento", "retorno"):
                store.favor_retornar(fid, etapa)
            store.favor_concluir(fid, store.FAVORES_HISTORIAS[fid]["conclusao"])
        ligar("epilogo")

    def fundo_inicial():
        store.rw_g3_bg = renpy.get_attributes("bg")

    def ligar(nome):
        E.update(ativo=True, nome=nome, n=0, erros=[], visto=None, desde=0.0, passos=0)

    def foto():
        pasta = os.environ.get("RW_G3_CAP")
        if pasta:
            os.makedirs(pasta, exist_ok=True)
            with open("%s/%s-%02d.png" % (pasta, E["nome"], E["n"]), "wb") as f:
                f.write(renpy.screenshot_to_bytes(None))
        E["n"] += 1

    def filma():
        """Um quadro pequeno a cada 0,1 s, para montar a prévia animada: caso-passo-instante."""
        agora = time.time()
        if agora - E.get("quadro", 0.0) < 0.1 or renpy.context()._menu:
            return
        E["quadro"] = agora
        if E.get("passo_filme") != E["passos"]:
            E.update(passo_filme=E["passos"], inicio=agora)
        pasta = os.environ["RW_G3_FILME"]
        os.makedirs(pasta, exist_ok=True)
        with open("%s/%s-%03d-%05d.png" % (pasta, E["nome"], E["passos"], int((agora - E["inicio"]) * 1000)), "wb") as f:
            f.write(renpy.screenshot_to_bytes((768, 432)))

    def confere():
        """O que nunca pode acontecer, em qualquer fala."""
        if store.cg_ativa and store.cam_ativo:
            E["erros"].append("%s %d: câmera ligada na CG" % (E["nome"], E["n"]))
        if renpy.get_screen("favor_folha") and store.cam_ativo:
            E["erros"].append("%s %d: câmera ligada na folha" % (E["nome"], E["n"]))
        if E["nome"] == "epilogo" and not store.rw_g3_fim and renpy.get_attributes("bg") != store.rw_g3_bg and store.show_clock:
            E["erros"].append("epilogo %d: relógio de agora sobre a lembrança" % E["n"])
        if not renpy.showing("bg"):
            E["erros"].append("%s %d: sem fundo" % (E["nome"], E["n"]))
        for tag, fundo, lugares in (("favor_pessoa", "favor_galeria_balcao", ("SERGIO_BALCAO", "SERGIO_VOLTA", "SERGIO_DEPOSITO")),
                ("favor_ademar", "favor_cine_sala", ("CINE_ADEMAR_FRENTE", "CINE_ADEMAR_SENTADO")), ("celina", "favor_cine_sala", ("CINE_CELINA_CORREDOR",))):
            bg = " ".join(renpy.get_attributes("bg") or ())
            if bg.startswith(fundo) and not bg.endswith(("_g3", "_g3_noite")) and any(getattr(store, l, None) in (renpy.get_at_list(tag) or []) for l in lugares):
                E["erros"].append("%s %d: %s no lugar novo e no fundo antigo" % (E["nome"], E["n"], tag))
        if store.rw_g3_fim:
            if renpy.get_attributes("bg") != store.rw_g3_bg:
                E["erros"].append("%s: fundo final %r" % (E["nome"], renpy.get_attributes("bg")))
            sobras = [t for t in getattr(store, "G3_TAGS", ()) + ("favor_pessoa", "celina", "npc_roommate", "favor_lia", "favor_guto", "favor_ademar") if renpy.showing(t)]
            if sobras or store.cam_ativo:
                E["erros"].append("%s: sobrou %r câmera %r" % (E["nome"], sobras, store.cam_ativo))

    def passo():
        if not E["ativo"] or renpy.context()._menu:
            return
        if os.environ.get("RW_G3_FILME"):
            filma()
        if store.rw_jogos.piloto():
            renpy.end_interaction(store.rw_jogos.piloto()[1])
            return
        folha, menu = renpy.get_screen("favor_folha"), renpy.get_screen("choice")
        quadro = renpy.get_screen("cinema_quadro") or renpy.get_screen("jantar_mesa_passagem") or renpy.get_screen("campus_mesa_montagem")
        if not (folha or menu or quadro or renpy.get_screen("say")):
            return
        # O estado de interação muda a cada fala, escolha ou folha.
        agora = (renpy.last_say().what, bool(folha), bool(menu), renpy.get_filename_line())
        if agora != E["visto"]:
            E.update(visto=agora, desde=time.time())
            return
        # A câmera leva até 3 s; sem capturas, basta a tela existir.
        if time.time() - E["desde"] < (float(os.environ.get("RW_G3_ESPERA", "0.6")) if os.environ.get("RW_G3_CAP") else 0.05):
            return
        E.update(visto=None, passos=E["passos"] + 1)
        foto()
        confere()
        if str(E["passos"]) in os.environ.get("RW_G3_SALVAR", "").split(",") and not store.rw_g3_fim:
            renpy.save("g3-%s-%02d" % (E["nome"], E["passos"]))
        if store.rw_g3_fim or E["passos"] > 150:
            E["ativo"] = False
            for erro in E["erros"]:
                print("RW_G3 " + erro)
            return
        if folha:
            opcoes = folha.scope.get("opcoes", ())
            renpy.end_interaction(opcoes[min(store.rw_g3_caso["folha"], len(opcoes) - 1)][0] if opcoes else False)
        elif menu:
            itens = [i for i in menu.scope.get("items", ()) if i.action is not None]
            renpy.end_interaction(itens[0].action())
        else:
            renpy.end_interaction(True)

    def saves():
        return sorted(s for s in renpy.list_slots(r"g3-") if any(s[3:].startswith(f) for f in (filtro or "").split(",")))

    store.config.periodic_callbacks.append(passo)

testsuite evolucao25d_g3:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 240
            renpy._g3_prefs = (_preferences.text_cps, _preferences.transitions, persistent.texto_maior, persistent.vida_movimento)
            _preferences.text_cps = 0
            _preferences.transitions = 2 if rw_g3.os.environ.get("RW_G3_FILME") else 0
            persistent.vida_movimento = True
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ favores_aceitos, favores_dados, favores_itens = {}, {}, {}
        $ player_name, chosen_job, im_bloco_atual = "Ana", "saude", "principal"

    after testcase:
        $ rw_g3.E["ativo"] = False
        python hide:
            _preferences.text_cps, _preferences.transitions, persistent.texto_maior, persistent.vida_movimento = renpy._g3_prefs
            del renpy._g3_prefs

    testcase percurso:
        # A lista de casos ainda não existe quando o parâmetro é lido; por isso o índice.
        parameter numero = list(range(26))
        if eval rw_g3.preparar(numero):
            run Jump("rw_g3_cena")
            pause until eval not rw_g3.E["ativo"]
            assert eval rw_g3_fim and not rw_g3.E["erros"]

    testcase epilogo:
        $ rw_g3.preparar_epilogo()
        run Jump("rw_g3_epilogo")
        pause until eval not rw_g3.E["ativo"]
        assert eval rw_g3_fim and not rw_g3.E["erros"]

    # Save, carregamento e rollback no meio de um plano novo; com o movimento desligado, a composição é a mesma.
    testcase save_e_rollback:
        parameter movimento = [True, False]
        $ _preferences.transitions = 2 if movimento else 0
        $ persistent.vida_movimento = movimento
        $ rw_g3.preparar(0, [c for c in rw_g3.TODOS if c["nome"].startswith("catalogo_retorno")])
        $ rw_g3.E["ativo"] = False
        run Jump("rw_g3_save")
        pause until "Antes da cena g3."
        advance until eval renpy.get_screen("say") and renpy.showing("bg favor_galeria_balcao_g3")
        assert eval cam_ativo == movimento
        run FileSave("rw_g3", confirm=False)
        advance until screen "choice"
        assert eval renpy.showing("bg favor_galeria_balcao_g3") and not cam_ativo
        run Rollback()
        pause until eval renpy.get_screen("say") and not renpy.get_screen("choice")
        assert eval renpy.showing("bg favor_galeria_balcao_g3") and renpy.showing("favor_pessoa")
        run FileLoad("rw_g3", confirm=False)
        pause until eval renpy.get_screen("say") and cam_ativo == movimento
        assert eval renpy.showing("bg favor_galeria_balcao_g3") and renpy.showing("favor_pessoa")
        run FileDelete("rw_g3", confirm=False)
        $ rw_g3.E["ativo"] = True
        pause until eval not rw_g3.E["ativo"]
        assert eval rw_g3_fim and not rw_g3.E["erros"]

# Cada save antigo carrega e segue até o fim da cena, sem erro nem sobra na tela.
testsuite evolucao25d_g3_saves:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    after testcase:
        $ rw_g3.E["ativo"] = False

    testcase carregado:
        parameter numero = list(range(80))
        if eval numero < len(rw_g3.saves()):
            $ rw_g3.ligar("save-" + rw_g3.saves()[numero][3:])
            $ rw_g3.E["ativo"] = False
            run Function(renpy.load, rw_g3.saves()[numero])
            pause until eval not renpy.get_screen("main_menu") and not renpy.context()._menu and any(renpy.get_screen(s) for s in ("say", "choice", "favor_folha", "nara_vitrines", "cinema_quadro"))
            $ _preferences.text_cps, _preferences.transitions, persistent.vida_movimento = 0, 0, True
            $ rw_g3.E["ativo"] = True
            pause until eval not rw_g3.E["ativo"]
            assert eval rw_g3_fim and not rw_g3.E["erros"]
