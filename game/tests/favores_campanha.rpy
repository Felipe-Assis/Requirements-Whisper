# Percurso real: da entrada da campanha (Start, nome, vaga) até um favor e o retorno dele,
# nas três rotas, com salvar/carregar e desfazer no meio. O piloto automático joga a
# campanha; só o mapa é guiado (estratégia "favores") e para depois de cada etapa de favor.
# Não chama label isolado: tudo passa pelo mapa, pelo despachante e pelo calendário.
#   & "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test favores_campanha --savedir "<pasta>"
#
# A matriz (matriz_campanha) joga a campanha inteira até o epílogo por rota e por conjunto de
# favores. Em cada pausa de etapa concluída (até seis por partida) faz salvar, apagar, carregar e
# conferir o estado; na primeira, também desfaz. No fim grava a cobertura exata em
# RW_COBERTURA_DIR (padrão: X:/dev-tmp/requirements-whisper/integracao-favores-orca/sol/cobertura).
init python:
    import json as _rw_json
    import os as _rw_os

    # Os conjuntos cobrem os favores: cabem no tempo livre das semanas 3 a 8.
    RW_COV_CONJUNTOS = {
        "A": ["jantar", "mostra", "prova"],
        "B": ["portfolio", "catalogo", "academia", "feira", "varal_chuva"],
        "C": ["voluntariado", "animais", "cineclube"],
        "D": ["concurso_joice", "campus_avesso", "jardim"],
        # Foto de Joice sozinha, e o concurso sem ir ao evento: cobre o relato que a Joice faz depois.
        "E": ["foto_joice", "concurso_joice"],
        # Campus pelo avesso e jardim sozinhos (sobra tempo na semana 8) e as duas variantes da foto.
        "F": ["campus_avesso", "jardim"],
        "G": ["foto_joice:preparar:cafe", "foto_joice:retorno", "foto_joice:continuidade"],
        "I": ["versoes_joice"],
        "J": ["pagina_joice"],
        "K": ["conta_sopa", "camisas", "plaquinha"],
        "H": ["foto_joice:preparar:curto", "foto_joice:retorno", "foto_joice:continuidade"],
    }
    RW_COV_EXCLUIR = {"E": ["concurso_joice:evento"]}
    RW_COV_COM_JOICE = ("D", "E", "F", "G", "H", "I", "J", "K")

    # Sem isto o piloto reveza as opções de um mesmo menu e acaba adiando ou recusando convites;
    # aqui o objetivo é percorrer cada favor até o fim. Recusar e adiar têm testes próprios.
    RW_COV_FORCAR = ["Aceitar este favor", "Quero ver se dá pra marcar", "Aceitar a lembrança"]

    def rw_cov_snap():
        return repr((favores_dados, favores_itens, favores_aceitos, im_minutos, energia_semana,
                     game_hour * 60 + game_minute))

    def rw_cov_invariantes():
        """Nada cobrado ou entregue em dobro; item e registro do favor concordam."""
        for fid, r in favores_dados.items():
            if len(r["cobradas"]) != len(set(r["cobradas"])) or len(r["itens"]) != len(set(r["itens"])):
                return False
            if not set(r["itens"]) <= set(favores_itens):
                return False
        for item, r in favores_itens.items():
            if item not in favores_dados.get(r["favor"], {}).get("itens", ()):
                return False
            if r["estado"] == "emprestado" and not (r["prazo"] and r["prazo"] <= 8):
                return False
            if r.get("destino") == "quarto" and r["estado"] != "posse":
                return False
        return True

    def rw_cov_gravar(rota, conjunto):
        pasta = _rw_os.environ.get("RW_COBERTURA_DIR", "X:/dev-tmp/requirements-whisper/integracao-favores-orca/sol/cobertura")
        _rw_os.makedirs(pasta, exist_ok=True)
        dados = autopiloto.cobertura()
        dados["conjunto"] = conjunto
        dados["favores_pedidos"] = [f for f in RW_COV_CONJUNTOS[conjunto] if ":" not in f] or ["foto_joice"]
        with open("%s/%s-%s.json" % (pasta, rota, conjunto), "w", encoding="utf-8") as f:
            _rw_json.dump(dados, f, ensure_ascii=False, indent=1, sort_keys=True)

testsuite favores_campanha:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    after testcase:
        $ autopiloto.desligar()

    testcase jantar_da_campanha_ao_retorno:
        parameter rota = ["saude", "startup", "corporativo"]
        $ autopiloto.ligar(rota, "primeira", mapa="favores", favores=["jantar:preparar", "jantar:retorno"], pausar=True)
        run Start()
        pause until eval autopiloto.ap.pausado timeout 600

        # 1. Semana 3: a etapa saiu do mapa, aceitou, cobrou uma vez e registrou o que aconteceu.
        assert eval chosen_job == rota and current_route() == rota and im_semana_atual == 3
        assert eval favor_aceito("jantar") and favor_estado("jantar")["etapas"] == ["preparar"]
        assert eval favor_estado("jantar")["concluido"] and favores_dados["jantar"]["cobradas"] == ["preparar"]
        assert eval [a for a in im_registro_semana()["acoes"] if a[1] == "favor"] == [["favor_republica_cozinha", "favor", "jantar:preparar"]]
        assert eval not [a for a in im_registro_semana()["acoes"] if a[1] != "favor"]
        # Variável de teste fora do save: um carregamento apaga o que o `$` criou depois do último ponto salvo.
        python hide:
            renpy._rw_fc_1 = (im_minutos, energia_semana, game_hour * 60 + game_minute, sorted(favores_itens), favores_dados["jantar"]["escolhas"].get("panela"))

        # 2. Salvar e carregar no meio do tempo livre devolvem o mesmo estado, sem repetir nada.
        run FileSave("rw_fc", confirm=False)
        pause 0.3
        $ favores_dados = {}
        $ favores_itens = {}
        $ im_minutos = 0
        run FileLoad("rw_fc", confirm=False)
        pause until eval favor_aceito("jantar") and favor_estado("jantar")["etapas"] == ["preparar"] timeout 20
        assert eval (im_minutos, energia_semana, game_hour * 60 + game_minute, sorted(favores_itens), favores_dados["jantar"]["escolhas"].get("panela")) == renpy._rw_fc_1
        assert eval favores_dados["jantar"]["cobradas"] == ["preparar"] and not favor_concluir("jantar", "de novo")

        # 3. Desfazer volta para dentro da cena. Ao refazê-la, nada é cobrado nem entregue em dobro e
        #    o estado combina com a escolha final (a alternativa desfeita não deixa rastro).
        $ autopiloto.ap.favor_etapas_vistas = 0
        run Rollback()
        $ autopiloto.retomar()
        pause until eval autopiloto.ap.pausado timeout 120
        assert eval favor_estado("jantar")["etapas"] == ["preparar"] and favor_estado("jantar")["concluido"]
        assert eval favores_dados["jantar"]["cobradas"] == ["preparar"]
        assert eval len(favor_estado("jantar")["itens"]) == len(set(favor_estado("jantar")["itens"]))
        assert eval (favores_dados["jantar"]["escolhas"].get("panela") == "emprestada") == ("jantar_panela_funda" in favores_itens)
        assert eval (im_minutos, energia_semana, game_hour * 60 + game_minute) == renpy._rw_fc_1[:3]

        # 4. A campanha segue até a semana 4, onde o retorno só é oferecido depois de uma semana.
        $ autopiloto.retomar()
        pause until eval autopiloto.ap.pausado timeout 600
        assert eval im_semana_atual == 4 and favor_estado("jantar")["etapas"] == ["preparar", "retorno"]
        assert eval favor_estado("jantar")["concluido"]
        assert eval (favores_dados["jantar"]["escolhas"].get("panela") == "devolvida") == (favores_itens.get("jantar_panela_funda", {}).get("estado") == "devolvido")
        assert eval not [o for o in im_opcoes(4) if o["acao"] == "favor" and o["alvo"].startswith("jantar:")]

    testcase matriz_campanha:
        parameter rota = ["saude", "startup", "corporativo"]
        # RW_PARTE="2/4" roda só aquela parte: as 33 campanhas seguidas levam perto de duas horas.
        parameter conjunto = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K"][(lambda p: slice(int(p[0]) - 1, None, int(p[1])))(__import__("os").environ.get("RW_PARTE", "1/1").split("/"))]
        $ autopiloto.ligar(rota, "primeira", forcar=RW_COV_FORCAR, mapa="favores", favores=[a for a in autopiloto.alvos_de(RW_COV_CONJUNTOS[conjunto]) if a not in RW_COV_EXCLUIR.get(conjunto, [])], pausar=True, joice=(conjunto in RW_COV_COM_JOICE))
        run Start()
        pause until eval autopiloto.ap.pausado or autopiloto.terminou() timeout 1200
        if eval autopiloto.ap.pausado:
            assert eval rw_cov_invariantes()
            python hide:
                renpy._rw_cov = rw_cov_snap()
            run FileSave("rw_cov", confirm=False)
            pause 0.3
            python hide:
                renpy.store.favores_dados = {}
                renpy.store.favores_itens = {}
            run FileLoad("rw_cov", confirm=False)
            pause until eval rw_cov_snap() == renpy._rw_cov timeout 30
            assert eval rw_cov_invariantes()
            $ autopiloto.ap.favor_etapas_vistas = 0
            run Rollback()
            $ autopiloto.retomar()
            pause until eval autopiloto.ap.pausado timeout 180
            assert eval rw_cov_invariantes()
            $ autopiloto.retomar()
        pause until eval autopiloto.ap.pausado or autopiloto.terminou() timeout 1200
        if eval autopiloto.ap.pausado:
            assert eval rw_cov_invariantes()
            python hide:
                renpy._rw_cov = rw_cov_snap()
            run FileSave("rw_cov", confirm=False)
            pause 0.3
            python hide:
                renpy.store.favores_dados = {}
                renpy.store.favores_itens = {}
            run FileLoad("rw_cov", confirm=False)
            pause until eval rw_cov_snap() == renpy._rw_cov timeout 30
            assert eval rw_cov_invariantes()
            $ autopiloto.retomar()
        pause until eval autopiloto.ap.pausado or autopiloto.terminou() timeout 1200
        if eval autopiloto.ap.pausado:
            assert eval rw_cov_invariantes()
            python hide:
                renpy._rw_cov = rw_cov_snap()
            run FileSave("rw_cov", confirm=False)
            pause 0.3
            python hide:
                renpy.store.favores_dados = {}
                renpy.store.favores_itens = {}
            run FileLoad("rw_cov", confirm=False)
            pause until eval rw_cov_snap() == renpy._rw_cov timeout 30
            assert eval rw_cov_invariantes()
            $ autopiloto.retomar()
        pause until eval autopiloto.ap.pausado or autopiloto.terminou() timeout 1200
        if eval autopiloto.ap.pausado:
            assert eval rw_cov_invariantes()
            python hide:
                renpy._rw_cov = rw_cov_snap()
            run FileSave("rw_cov", confirm=False)
            pause 0.3
            python hide:
                renpy.store.favores_dados = {}
                renpy.store.favores_itens = {}
            run FileLoad("rw_cov", confirm=False)
            pause until eval rw_cov_snap() == renpy._rw_cov timeout 30
            assert eval rw_cov_invariantes()
            $ autopiloto.retomar()
        pause until eval autopiloto.ap.pausado or autopiloto.terminou() timeout 1200
        if eval autopiloto.ap.pausado:
            assert eval rw_cov_invariantes()
            python hide:
                renpy._rw_cov = rw_cov_snap()
            run FileSave("rw_cov", confirm=False)
            pause 0.3
            python hide:
                renpy.store.favores_dados = {}
                renpy.store.favores_itens = {}
            run FileLoad("rw_cov", confirm=False)
            pause until eval rw_cov_snap() == renpy._rw_cov timeout 30
            assert eval rw_cov_invariantes()
            $ autopiloto.retomar()
        pause until eval autopiloto.ap.pausado or autopiloto.terminou() timeout 1200
        if eval autopiloto.ap.pausado:
            assert eval rw_cov_invariantes()
            python hide:
                renpy._rw_cov = rw_cov_snap()
            run FileSave("rw_cov", confirm=False)
            pause 0.3
            python hide:
                renpy.store.favores_dados = {}
                renpy.store.favores_itens = {}
            run FileLoad("rw_cov", confirm=False)
            pause until eval rw_cov_snap() == renpy._rw_cov timeout 30
            assert eval rw_cov_invariantes()
            $ autopiloto.retomar()
        $ autopiloto.ap.pausar_em_favor = False
        $ autopiloto.retomar()
        pause until eval autopiloto.terminou() timeout 1500
        assert eval autopiloto.relatorio()["motivo"] == "ok" and autopiloto.relatorio()["erros"] == []
        assert eval autopiloto.relatorio()["chosen_job"] == rota
        assert eval rw_cov_invariantes()
        $ rw_cov_gravar(rota, conjunto)
