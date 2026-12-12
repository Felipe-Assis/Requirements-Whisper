# Suites opt-in: compatibilidade_base grava; compatibilidade_continuidade carrega.
# Copiar este mesmo harness para a base 76dda90, sem copiar runtime/defaults novos.
init python:
    import os as _rw_compat_os
    import json as _rw_compat_json

    def rw_compat_normalizar(valor):
        if isinstance(valor, dict):
            return {str(k): rw_compat_normalizar(v) for k, v in valor.items()}
        if isinstance(valor, (set, frozenset)):
            return sorted(rw_compat_normalizar(v) for v in valor)
        if isinstance(valor, (list, tuple)):
            return [rw_compat_normalizar(v) for v in valor]
        return valor

    def rw_compat_estado():
        campos = ("player_name", "chosen_job", "game_hour", "game_minute", "energia_semana",
                  "inventario", "registros", "aprendizagem", "escritas", "planejamentos",
                  "contacts", "pistas", "pistas_usadas", "mentoria_passos", "im_feitas",
                  "im_semana_atual", "im_minutos", "im_fim", "im_local", "im_hora_extra",
                  "item_notebook", "item_celular", "item_caneta", "garrafinha_cheia")
        estado = {campo: getattr(store, campo) for campo in campos}
        estado["amizades"] = {cid: get_friendship_point(cid) for cid in store.contacts}
        return rw_compat_normalizar(estado)

    def rw_compat_exportar(slot):
        caminho = _rw_compat_os.path.join(config.savedir, slot + ".json")
        with open(caminho, "w", encoding="utf-8") as arquivo:
            _rw_compat_json.dump(rw_compat_estado(), arquivo, ensure_ascii=False, indent=2, sort_keys=True)

    def rw_compat_ler(slot):
        with open(_rw_compat_os.path.join(config.savedir, slot + ".json"), encoding="utf-8") as arquivo:
            return _rw_compat_json.load(arquivo)

    def rw_compat_diferencas(slot):
        esperado, atual = rw_compat_ler(slot), rw_compat_estado()
        return {k: (esperado[k], atual[k]) for k in esperado if esperado[k] != atual[k]}

# Só prepara dados já existentes na base; custos, telas, falas e recompensas
# pertencem aos labels produtivos. Os dois checkpoints evitam salvar setup volátil.
label rw_compat_preparar(rota):
    $ chosen_job = rota
    $ player_name = "Compatibilidade"
    $ energia_semana = 7
    $ item_notebook = True
    $ item_celular = True
    $ inventario.append("rw_compat_item")
    $ registrar(route_records()[0]["id"])
    $ decisao("rw_compat_primeira", False)
    $ escritas["rw_compat_texto"] = {"req": "Texto preservado", "crit": "Critério preservado", "checks": 2, "status": "pendente", "marcas": [True, False, True, False]}
    $ planejamentos["rw_compat_plano"] = {"selecionados": [1, 3], "cobertura": 2, "total": 4, "primeira_cobertura": 1}
    $ add_contact({"saude": "developer_requirements", "startup": "st_mentora", "corporativo": "co_mentora"}[rota])
    $ add_friendship_point({"saude": "developer_requirements", "startup": "st_mentora", "corporativo": "co_mentora"}[rota], 1.5)
    $ set_time(14, 17)
    $ im_hora_extra = 10
    $ persistent.im_pular = False
    $ persistent.im_mapa_lista = True
    "Estado antigo preparado para a prova de compatibilidade."
    "A próxima tela pertence ao fluxo normal da semana 3."
    call im_intermissao(3) from _rw_compat_inter_s3
    "Intermissão antiga concluída sem perder o retorno."
    call im_intermissao(4) from _rw_compat_inter_s4
    "Próxima intermissão concluída."
    return

testsuite compatibilidade_base:
    enabled False
    before testcase:
        $ renpy._rw_compat_prefs = persistent.im_pular, persistent.im_mapa_lista
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    after testcase:
        $ persistent.im_pular, persistent.im_mapa_lista = renpy._rw_compat_prefs
        $ del renpy._rw_compat_prefs

    testcase base_mapa:
        parameter rota = ["saude", "startup", "corporativo"]
        run Start()
        pause until screen "say"
        run Call("rw_compat_preparar", rota)
        advance until screen "im_abertura_cartao"
        click id "im_abrir_mapa"
        advance until screen "im_mapa" timeout 30
        assert eval im_semana_atual == 3 and current_route() == rota
        assert eval not hasattr(store, "joice_conhecida") and not hasattr(store, "im_blocos")
        run FileSave("mapa_" + rota, page="compat76", confirm=False)
        pause 0.3
        $ rw_compat_exportar("mapa_" + rota)

    testcase base_fala_paga:
        run Start()
        pause until screen "say"
        run Call("rw_compat_preparar", "saude")
        advance until screen "im_abertura_cartao"
        click id "im_abrir_mapa"
        advance until screen "im_mapa" timeout 30
        # O estado preparado escolhe a lista; o mapa já abre nela.
        if eval not renpy.get_screen("im_mapa").scope["lista"]:
            click id "im_lista"
        $ renpy.get_displayable("im_mapa", "im_lista_vp").yadjustment.change(800)
        pause 0.2
        click id "im_acao_sala_reunioes_estudar_sala_reunioes"

        advance until "Você estuda e me explica? Uma hora. Eu pago o café."
        assert eval im_minutos == 140 and energia_semana == 6
        assert eval "_im_conteudo_acao" in renpy.get_return_stack()
        run FileSave("fala_saude", page="compat76", confirm=False)
        pause 0.3
        $ rw_compat_exportar("fala_saude")
        run FileLoad("fala_saude", page="compat76", confirm=False)
        pause until "Você estuda e me explica? Uma hora. Eu pago o café."
        assert eval rw_compat_diferencas("fala_saude") == {}
        assert eval "_im_conteudo_acao" in renpy.get_return_stack()

testsuite compatibilidade_continuidade:
    enabled False
    before testcase:
        $ renpy._rw_compat_prefs = persistent.im_pular, persistent.im_mapa_lista
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    after testcase:
        $ persistent.im_pular, persistent.im_mapa_lista = renpy._rw_compat_prefs
        $ del renpy._rw_compat_prefs

    testcase atual_mapa:
        parameter rota = ["saude", "startup", "corporativo"]
        # A preferência do perfil pode pular o cartão da semana seguinte.
        $ persistent.im_pular = False
        run FileLoad("mapa_" + rota, page="compat76", confirm=False)
        pause until screen "im_mapa" timeout 30
        assert eval rw_compat_diferencas("mapa_" + rota) == {}
        assert eval not joice_conhecida and not contato_joice and not joice_encontros and not joice_fatos
        assert eval joice_entrada_semana is None and not joice_intro_vista
        assert eval not agenda_noite_disponivel(3, "terca") and not agenda_editavel(3, "quinta")
        assert eval im_bloco_atual == "legado" and set(im_blocos[rota][3]) == {"legado"}
        click id "im_encerrar"
        pause until eval renpy.get_screen("cenario_endereco") or renpy.get_screen("im_resumo") timeout 15
        if screen "cenario_endereco":
            assert eval renpy.get_screen("cenario_endereco").scope["lugar"] == "republica"
            keysym "K_RETURN"
        pause until screen "im_resumo" timeout 15
        click id "im_resumo_continuar"
        pause until "Intermissão antiga concluída sem perder o retorno."
        assert eval im_feitas[rota][3]["concluida"] and im_semana_atual == 0
        assert eval (game_hour, game_minute) == tuple(rw_compat_ler("mapa_" + rota)[k] for k in ("game_hour", "game_minute"))
        assert eval not joice_conhecida and not im_noites_inicio
        advance until screen "im_abertura_cartao"
        click id "im_abrir_mapa"
        advance until screen "im_mapa" timeout 30
        assert eval joice_entrada_semana == 5 and not joice_conhecida
        assert eval joice_local(4) is None and joice_local(5) == "joice_campus"
        assert eval not agenda_noite_disponivel(3, "terca")

    testcase atual_fala_paga:
        run FileLoad("fala_saude", page="compat76", confirm=False)
        pause until "pede para ver a mensagem"
        assert eval rw_compat_diferencas("fala_saude") == {}
        assert eval "_im_conteudo_acao" in renpy.get_return_stack()
        assert eval not joice_conhecida and not agenda_noite_disponivel(3, "quinta")
        advance until screen "im_interior"
        assert eval im_minutos == 140 and energia_semana == 6
        assert eval (game_hour, game_minute) == (16, 0)
        assert eval im_feitas["saude"][3]["minutos_usados"] == 60
        assert eval im_feitas["saude"][3]["acoes"] == [["sala_reunioes", "estudar", "sala_reunioes"]]
        assert eval im_feitas["saude"][3]["extra"] == "saude_extra_acoplamento"
        assert eval aprendizagem == rw_compat_ler("fala_saude")["aprendizagem"]
        assert eval escritas == rw_compat_ler("fala_saude")["escritas"]
        assert eval not im_preparar(3, ("acao", "sala_reunioes", "estudar", "sala_reunioes"))
        run FileSave("fala_atual_depois", page="compat76", confirm=False)
        pause 0.3
        run FileLoad("fala_atual_depois", page="compat76", confirm=False)
        pause until screen "im_interior"
        assert eval im_minutos == 140 and energia_semana == 6 and (game_hour, game_minute) == (16, 0)
        assert eval len(im_feitas["saude"][3]["acoes"]) == 1
