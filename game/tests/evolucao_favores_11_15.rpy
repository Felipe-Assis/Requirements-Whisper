# Lote H3 da evolução de favores: Catálogo, Academia, Voluntariado, Animais e Campeonato.
# Referência: docs/superpowers/plans/2026-11-20-evolucao-agenda-campus-e-aprendizagem.md, tabela
# "Favores que deixam pistas na cidade". Cada caso roda a cena real por etapa com um piloto que escolhe
# opções e avança falas, e confere o que ficou escrito no histórico, nas folhas e no registro do favor.
# Executar: renpy.py <projeto> test evolucao_favores_11_15 --savedir <pasta em X:/dev-tmp/...>.
default rw_f1115_label = ""
default rw_f1115_etapa = "preparar"
default rw_f1115_prefere = ()
default rw_f1115_fim = False
default rw_f1115_retorno = None

init 998 python in rw_f1115:
    import types
    import store
    renpy = store.renpy
    estado = types.SimpleNamespace(ativo=False, prefere=(), passos=0, folhas=[])

    def ligar(prefere):
        estado.ativo = True
        estado.prefere = tuple(prefere)
        estado.passos = 0
        estado.folhas = []

    def desligar():
        estado.ativo = False

    def falou(trecho):
        return any(trecho in h.what for h in store._history_list)

    def folha(titulo):
        """Texto dos cartões da última folha aberta com esse título, ou None."""
        textos = [t for tit, t in estado.folhas if tit == titulo]
        return textos[-1] if textos else None

    def _menu(itens):
        for desejo in estado.prefere:
            for item in itens:
                if desejo in str(item.caption):
                    return item
        return itens[0]

    def passo():
        if not estado.ativo or renpy.context()._menu:
            return
        estado.passos += 1
        if estado.passos > 1500:
            estado.ativo = False
            raise AssertionError("Cena de favor sem término após 1500 interações")
        tela = renpy.get_screen("favor_folha")
        menu = renpy.get_screen("choice")
        if tela:
            opcoes = tela.scope.get("opcoes", ())
            cartoes = tela.scope.get("cartoes", ())
            estado.folhas.append((str(tela.scope.get("titulo")), " | ".join(str(c) + ": " + str(t) for c, t in cartoes)))
            valor = False
            if opcoes:
                valor = next((o[0] for d in estado.prefere for o in opcoes if o[0] == d), opcoes[0][0])
            renpy.end_interaction(valor)
        elif menu:
            itens = [i for i in menu.scope.get("items", ()) if i.action is not None]
            if itens:
                renpy.end_interaction(_menu(itens).action())
        elif renpy.get_screen("cinema_quadro"):
            renpy.end_interaction(True)
        elif renpy.get_screen("say"):
            renpy.end_interaction(True)

    store.config.periodic_callbacks.append(passo)

label rw_f1115_cena:
    $ rw_f1115_fim = False
    $ rw_f1115.ligar(rw_f1115_prefere)
    call expression rw_f1115_label pass (etapa=rw_f1115_etapa)
    $ rw_f1115_retorno = _return
    $ rw_f1115.desligar()
    $ rw_f1115_fim = True
    "Fim da cena de teste."
    return

testsuite evolucao_favores_11_15:
    before testcase:
        python hide:
            renpy._rw_f1115_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        # O primeiro say do jogo abre a CG do quarto: fecha antes de montar a cena.
        run Function(cg_retirar, False)
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ chosen_job = "saude"
        $ im_semana_atual = 6
        $ joice_conhecida = True
        $ contato_joice = True
        $ joice_intro_vista = True
        $ joice_entrada_semana = 1
        $ im_bloco_atual = "principal"
        $ rw_f1115_fim = False

    after testcase:
        $ rw_f1115.desligar()
        run Hide("favor_aceito_aviso")
        run Hide("favor_concluido_aviso")
        run Function(renpy.hide, "favor_pessoa")
        run Function(renpy.hide, "favor_banco")
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_f1115_prefs
            del renpy._rw_f1115_prefs

    # Catálogo · objeto: a luminária só sai da página pública quando Sérgio a atualiza.
    testcase catalogo_rascunho_nao_muda_a_pagina_publica:
        $ rw_f1115_label = "favor_historia_catalogo"
        $ rw_f1115_etapa = "preparar"
        $ rw_f1115_prefere = ("catalogo", "Guardar apenas o rascunho")
        run Jump("rw_f1115_cena")
        pause until eval rw_f1115_fim timeout 60
        assert eval rw_f1115_retorno is False
        assert eval rw_f1115.falou("segue lá na página com aquele")
        assert eval not favor_historia_valor("catalogo", "aprovado")

    # Academia · condição de participação: pedido, visita a combinar e presença são estados diferentes.
    testcase academia_pedido_visita_e_presenca_sao_estados_distintos:
        parameter cartao = [True, False]
        $ rw_f1115_label = "favor_historia_academia"
        assert eval not favor_historia_valor("academia", "acesso")
        $ rw_f1115_etapa = "preparar"
        $ rw_f1115_prefere = ("pedido",) if cartao else ("pedido", "Agradecer e deixar")
        run Jump("rw_f1115_cena")
        pause until eval rw_f1115_fim timeout 60
        assert eval favor_historia_valor("academia", "formato") == "pedido"
        $ rw_f1115_etapa = "retorno"
        $ rw_f1115_prefere = ("Prefiro ficar com o encontro",)
        run Jump("rw_f1115_cena")
        pause until eval rw_f1115_fim timeout 60
        assert eval favor_historia_valor("academia", "acesso") is False
        assert eval not favor_historia_valor("academia", "visita")
        assert eval rw_f1115.falou("ninguém leu ‘recebi’ e entendeu ‘pode vir’")
        $ rw_f1115_prefere = ("Quero ver se dá pra marcar",)
        run Jump("rw_f1115_cena")
        pause until eval rw_f1115_fim timeout 60
        assert eval favor_historia_valor("academia", "acesso") is True
        assert eval not favor_historia_valor("academia", "visita")
        $ rw_f1115_etapa = "continuidade"
        $ rw_f1115_prefere = ("Participar da conversa",)
        run Jump("rw_f1115_cena")
        pause until eval rw_f1115_fim timeout 60
        assert eval favor_historia_valor("academia", "visita") == "conversa"
        assert eval favor_historia_valor("academia", "carimbo") is cartao
        assert eval rw_f1115.falou("carimbo de hoje") is cartao
        assert eval rw_f1115.falou("Sem o cartão") is not cartao

    # Voluntariado · escala: o aviso do mural separa o que coube, o que ficou adiado e quem ouviu o relato.
    testcase voluntariado_mural_mostra_a_escala_sem_inventar_presenca:
        parameter plano = ["turnos", "menor"]
        $ rw_f1115_label = "favor_historia_voluntariado"
        $ rw_f1115_etapa = "preparar"
        $ rw_f1115_prefere = (plano, "Duas mesas" if plano == "menor" else "Uma mesa")
        run Jump("rw_f1115_cena")
        pause until eval rw_f1115_fim timeout 60
        assert eval favor_historia_valor("voluntariado", "calendario_aprovado") is True
        $ rw_f1115_etapa = "retorno"
        $ rw_f1115_prefere = ("Guardar só uma anotação",)
        run Jump("rw_f1115_cena")
        pause until eval rw_f1115_fim timeout 60
        assert eval rw_f1115.folha("Mural do sábado") is not None
        assert eval "Manhã · realizada" in rw_f1115.folha("Mural do sábado")
        assert eval ("Tarde · adiada" if plano == "turnos" else "Tarde · sem data") in rw_f1115.folha("Mural do sábado")
        assert eval "Não esteve na oficina" in rw_f1115.folha("Mural do sábado")
        assert eval favor_historia_valor("voluntariado", "tarde") == ("adiada" if plano == "turnos" else "nao_programada")
        assert eval rw_f1115.falou("Anota a parte da cola" if plano == "menor" else "Anota a parte da tesoura")
        assert eval "continuidade" not in favor_estado("voluntariado")["etapas"]

    # Animais · tutela temporária: Jujuba segue em lar temporário; Pingo volta para casa com Bento.
    testcase animais_lar_temporario_e_passeio_conforme_a_escolha:
        parameter passeio = ["caminhar", "banco"]
        $ rw_f1115_label = "favor_historia_animais"
        $ rw_f1115_etapa = "preparar"
        $ rw_f1115_prefere = ()
        run Jump("rw_f1115_cena")
        pause until eval rw_f1115_fim timeout 60
        assert eval "Onde Jujuba está" in rw_f1115.folha("Revisão com Bento")
        $ rw_f1115_etapa = "retorno"
        run Jump("rw_f1115_cena")
        pause until eval rw_f1115_fim timeout 60
        assert eval rw_f1115.falou("lar temporário")
        $ rw_f1115_etapa = "continuidade"
        $ rw_f1115_prefere = ("Caminhar junto",) if passeio == "caminhar" else ("Preferir conversar no banco",)
        run Jump("rw_f1115_cena")
        pause until eval rw_f1115_fim timeout 60
        assert eval favor_historia_valor("animais", "passeio") == passeio
        assert eval rw_f1115.falou("de acompanhante") is (passeio == "caminhar")

    # Campeonato · política de espera: a saída atual já entrega a regra aplicada; este caso a protege.
    testcase campeonato_retorno_explica_a_regra_de_espera:
        parameter politica = ["ordem_completos", "janela_sorteio"]
        $ favor_iniciar("copa_aterro")
        $ copa_alterar("politica", politica)
        $ rw_f1115_label = "favor_historia_copa_aterro"
        $ rw_f1115_etapa = "retorno"
        $ rw_f1115_prefere = ()
        run Jump("rw_f1115_cena")
        pause until eval rw_f1115_fim timeout 60
        assert eval rw_f1115.falou("a hora que cada um completou o pedido") is (politica == "ordem_completos")
        assert eval rw_f1115.falou("Mostrei o sorteio pro quinto time") is (politica == "janela_sorteio")
        assert eval copa_estado()["relato"] is True
        assert eval copa_estado()["politica"] == politica
