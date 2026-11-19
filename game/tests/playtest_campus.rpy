# Gerador opt-in do piloto GH. Use RW_PLAYTEST_CAMPUS=S-OF-AUS, S-OF-GUA
# ou S-OF-PRE e RENPY_PATH_TO_SAVES apontando para uma pasta descartável.
# O autopiloto percorre a campanha real, e este callback só prepara a folha
# na quinta da semana 3 e salva antes da escolha de reler a folha na semana 6.
init 1000 python in playtest_campus:
    import os
    import store

    renpy = store.renpy
    variante = os.environ.get("RW_PLAYTEST_CAMPUS")
    numeros = {"S-OF-AUS": 1, "S-OF-GUA": 2, "S-OF-PRE": 3}
    estados = {"S-OF-AUS": "nova", "S-OF-GUA": "guardada", "S-OF-PRE": "preparada"}
    folha_processada = False

    def iniciar(label, abnormal):
        if label == "start":
            store.user_id = "USER20261119"

    def preparar_folha():
        if variante == "S-OF-AUS":
            return
        assert store.universidade_iniciar("criterio")
        assert store.universidade_modo("experimentar")
        assert store.universidade_experimentar("defeito")
        assert store.universidade_experimentar("cancelar")
        assert store.universidade_experimentar("defeito")
        assert store.universidade_experimentar("cancelar")
        assert store.universidade_ideia("antes_depois")
        assert store.universidade_concluir(preparar=variante == "S-OF-PRE")
        # A folha concluída já tem uma cópia do experimento no caderno.
        store.universidade_atividade = {}

    def gravar():
        global folha_processada
        noite = renpy.get_screen("im_noite_escolha")
        if (not folha_processada and noite and noite.scope["semana"] == 3
                and noite.scope["noite"] == "quinta"):
            preparar_folha()
            folha_processada = True

        fala = renpy.get_screen("say")
        arquivo, _linha = renpy.get_filename_line()
        if not (fala and arquivo.endswith("/st_16_codificacao.rpy")
                and fala.scope["what"].startswith("Na versão antiga, o erro está no momento de remover.")):
            return

        assert folha_processada and store.agenda_semana_atual == 6
        assert store.current_route() == "startup"
        assert renpy.get_return_stack() == ["_rota_startup", "_st_16_codificacao"]
        assert store.universidade_estado_tema("criterio") == estados[variante]
        assert not store.st_oficina_gastos
        assert not store.autopiloto.ap.erros, store.autopiloto.ap.erros

        slot = "1-{}".format(numeros[variante])
        assert not renpy.can_load(slot), "Use uma pasta de saves nova."
        renpy.take_screenshot()
        renpy.save(slot, "{} · Startup · Semana 6".format(variante))
        print("Playtest campus: gravado {} em {}".format(variante, slot), flush=True)
        renpy.quit()

    if variante:
        if variante not in numeros or not os.path.isabs(os.environ.get("RENPY_PATH_TO_SAVES", "")):
            raise Exception("Informe a variante e uma pasta isolada absoluta em RENPY_PATH_TO_SAVES.")
        store.autopiloto.ligar("startup", mapa="pular")
        store.autopiloto.ap.avulso = True
        store.config.label_callbacks.append(iniciar)
        # A captura precisa ocorrer antes que o autopiloto avance a fala.
        store.config.periodic_callbacks.insert(0, gravar)
