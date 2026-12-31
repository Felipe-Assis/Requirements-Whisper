# Opt-in. Medição de uma sequência realista de avisos com imagem (voo até a mochila): quando cada
# cartão passa a contar como visível, quanto ele espera para entrar e quando sai. Registra amostras em
# renpy._rw_hmv_log (fora do store) e grava um JSON em RW_INSPECAO_DIR. Capturas em normal e maior.
#   $env:RW_INSPECAO_DIR = "X:/dev-tmp/Requirements-Whisper/<pasta>"
init python:
    import time as _rw_time

    def rw_hmv_amostra():
        if not getattr(renpy, "_rw_hmv_ativo", False):
            return
        renpy._rw_hmv_log.append((round(_rw_time.time() - renpy._rw_hmv_t0, 2),
                                  [(a["id"], a["atraso"]) for a in hud_visiveis()], len(hud_fila.itens)))

    config.periodic_callbacks.append(rw_hmv_amostra)

    def rw_hmv_iniciar():
        renpy._rw_hmv_log = []
        renpy._rw_hmv_t0 = _rw_time.time()
        renpy._rw_hmv_ativo = True

    def rw_hmv_enfileirar(n):
        itens = ["notebook", "celular", "bloco_de_notas", "caneta", "garrafinha"]
        for i in range(n):
            hud_avisar({"tipo": "entrada", "titulo": "Na mochila", "nome": "Item %d" % (i + 1),
                        "img": "item " + itens[i % len(itens)], "voo": True})

    def rw_hmv_gravar(rotulo):
        import json, os
        renpy._rw_hmv_ativo = False
        pasta = os.environ.get("RW_INSPECAO_DIR", ".")
        with open(pasta + "/hmv_" + rotulo + ".json", "w", encoding="utf8") as f:
            json.dump({"atrasos": renpy._rw_hmv_atrasos, "log": renpy._rw_hmv_log}, f)

testsuite hud_modal_voos_medicao:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            renpy._rw_hmv_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
            ts._test.timeout = 120
            persistent.texto_maior = False
            persistent.vida_movimento = True
            _preferences.text_cps = 0
            _preferences.transitions = 2
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        run Function(cg_retirar, False)
        run Function(hud_avisos_limpar)

    after testcase:
        python hide:
            hud_avisos_limpar()
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._rw_hmv_prefs
            del renpy._rw_hmv_prefs

    testcase dez_avisos_com_imagem:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Function(rw_hmv_iniciar)
        run Function(rw_hmv_enfileirar, 10)
        $ renpy._rw_hmv_atrasos = [a["atraso"] for a in hud_fila.itens]
        pause 0.6
        screenshot rw_insp.cap("voos10_t0", maior)
        pause 2.4
        screenshot rw_insp.cap("voos10_t3", maior)
        pause until eval len(hud_fila.itens) <= 6 timeout 60
        screenshot rw_insp.cap("voos10_meio", maior)
        pause until eval not hud_fila.itens timeout 120
        run Function(rw_hmv_gravar, "normal" if not maior else "maior")
