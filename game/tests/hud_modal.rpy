# Avisos do HUD (zorder 150) sobre telas modais: o currículo, o portal e o convite
# (zorder 60) ficavam cobertos por "Na mochila", "Contato adicionado" etc. Agora os
# avisos esperam enquanto houver tela modal (exceto as que os abrigam: mapa e interior):
# a fila fica intacta (nada consumido, descartado ou duplicado) e volta ao fechar.
# Saídas e saves só em pastas próprias; nenhuma suíte legada de saída fixa é usada.
# Rodar pelo nome, um SDK por vez:
#   & "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test hud_modal_partida_real --savedir "<pasta>"

screen rw_hm_modal():
    modal True
    zorder 60
    frame:
        background Solid("#101820")
        xfill True
        yfill True
        text "Modal de teste"

screen rw_hm_nao_modal():
    zorder 70
    text "Sem modalidade" xpos 900 ypos 500

init python:
    def rw_hm_coluna():
        return renpy.get_widget("hud_avisos", "hud_avisos_coluna")

    def rw_hm_ids():
        return [a["id"] for a in hud_fila.itens]

    def rw_hm_nomes():
        return [a["nome"] for a in hud_fila.itens]

    def rw_hm_estado():
        return ({n: getattr(store, "item_" + n, None) for n in ITENS_ORDER}, sorted(store.contacts),
                store.game_hour, store.game_minute)

    def rw_hm_avisos(n):
        for i in range(n):
            hud_avisar({"tipo": "texto", "titulo": "Teste", "nome": "Aviso %d" % (i + 1)})

    def rw_hm_cenario():
        """Itens, contato e avisos reais, com uma modal no meio; devolve o estado resultante."""
        renpy.show_screen("rw_hm_modal")
        add_to_inventory("bloco_de_notas")
        add_contact("developer_ai")
        renpy.hide_screen("rw_hm_modal")
        return rw_hm_estado()

default rw_hm_ids_antes = []
default rw_hm_antes = None

# Partida real: os avisos de "Na mochila" do começo ficam à espera durante currículo,
# portal (lista, comparar, detalhe, confirmação), convite e guia, e voltam depois.
testsuite hud_modal_partida_real:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            renpy._rw_hm_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            ts._test.timeout = 90
            persistent.texto_maior = False
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            hud_avisos_limpar()
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_hm_prefs
            del renpy._rw_hm_prefs

    testcase avisos_esperam_curriculo_portal_convite_e_guia:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        advance until screen "quarto_objetos"
        click id "quarto_pegar"
        advance until screen "quarto_objetos"
        click id "quarto_pegar"
        advance until screen "curriculo_inicial"
        assert eval len(hud_fila.itens) >= 2
        assert eval rw_hm_coluna() is None
        $ rw_hm_ids_antes = rw_hm_ids()
        $ rw_hm_antes = rw_hm_estado()
        # Mais do que a duração de um aviso: se algo corresse, a fila perderia itens.
        pause 5
        assert eval rw_hm_ids() == rw_hm_ids_antes
        assert eval rw_hm_coluna() is None
        type "Ana"
        click id "curriculo_genero_Outro"
        click id "curriculo_continuar"
        advance until screen "choice"
        click "Responder depois"
        advance until screen "portal_vagas"
        assert eval set(rw_hm_ids_antes) <= set(rw_hm_ids())
        assert eval rw_hm_coluna() is None
        click id "portal_comparar"
        assert eval rw_hm_coluna() is None
        click id "portal_comparar_voltar"
        click id "portal_detalhes_corporativo"
        assert eval rw_hm_coluna() is None
        click id "portal_candidatar"
        assert eval rw_hm_coluna() is None
        assert eval set(rw_hm_ids_antes) <= set(rw_hm_ids())
        click id "portal_confirmar"
        advance until screen "convite_resposta"
        assert eval rw_hm_coluna() is None
        assert eval set(rw_hm_ids_antes) <= set(rw_hm_ids())
        click id "convite_continuar"
        advance until screen "tutorial_passo"
        assert eval rw_hm_coluna() is None
        click id "tutorial_pular"
        # Sem modal, a coluna volta com os avisos que ficaram esperando.
        pause until eval rw_hm_coluna() is not None
        assert eval rw_hm_ids_antes[0] in [a["id"] for a in hud_visiveis()]
        pause until eval not hud_fila.itens timeout 60

# Fila, tempo e efeitos em cenas controladas.
testsuite hud_modal_controlado:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            renpy._rw_hm_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            ts._test.timeout = 90
            persistent.texto_maior = False
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        # A partida abre numa CG, e a CG segura os avisos.
        $ cg_retirar(animar=False, restaurar=False)
        run Hide("quarto_ambiente")
        run Function(hud_avisos_limpar)

    after testcase:
        run Hide("rw_hm_modal")
        run Hide("rw_hm_nao_modal")
        python hide:
            hud_avisos_limpar()
            _preferences.set_mute("sfx", False)
            _preferences.set_mute("music", False)
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_hm_prefs
            del renpy._rw_hm_prefs

    testcase sem_modal_a_coluna_aparece:
        # Controle positivo: o id da coluna é observável quando há avisos e nenhuma modal.
        $ rw_hm_avisos(1)
        pause 0.4
        assert eval rw_hm_coluna() is not None

    testcase varios_avisos_esperam_a_modal_e_voltam_na_mesma_ordem:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_hm_avisos(4)
        pause 0.5
        assert eval rw_hm_coluna() is not None
        assert eval len(hud_visiveis()) == 3
        $ rw_hm_ids_antes = rw_hm_ids()
        run Show("rw_hm_modal")
        pause 0.4
        assert eval rw_hm_coluna() is None
        assert eval rw_hm_ids() == rw_hm_ids_antes
        pause 5
        assert eval rw_hm_ids() == rw_hm_ids_antes
        run Hide("rw_hm_modal")
        pause 0.4
        assert eval rw_hm_coluna() is not None
        assert eval [a["id"] for a in hud_visiveis()] == rw_hm_ids_antes[:3]
        # Voltou com o tempo inteiro: dois segundos depois nenhum saiu.
        pause 2
        assert eval rw_hm_ids() == rw_hm_ids_antes
        # E acaba no ritmo normal, sem duplicar.
        pause until eval not hud_fila.itens timeout 40
        assert not screen "hud_avisos"

    testcase modal_durante_aviso_nao_consome_o_tempo:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_hm_avisos(1)
        $ rw_hm_ids_antes = rw_hm_ids()
        pause 1.5
        run Show("rw_hm_modal")
        pause 5
        assert eval rw_hm_ids() == rw_hm_ids_antes
        run Hide("rw_hm_modal")
        pause 0.4
        assert eval rw_hm_ids() == rw_hm_ids_antes
        assert eval rw_hm_coluna() is not None
        pause until eval not hud_fila.itens timeout 15

    # No corte corporativo, os avisos das apresentações ainda na fila cobriam o rosto da mentora na CG.
    testcase avisos_esperam_a_cg:
        $ rw_hm_avisos(1)
        pause 0.4
        assert eval rw_hm_coluna() is not None
        $ rw_hm_ids_antes = rw_hm_ids()
        run Function(cg_mostrar, "c1")
        pause 4.5
        assert eval rw_hm_coluna() is None
        assert eval rw_hm_ids() == rw_hm_ids_antes
        run Function(cg_retirar)
        pause 0.4
        assert eval rw_hm_coluna() is not None
        pause until eval not hud_fila.itens timeout 15

    # Voos em sequência longa: o escalonamento de 0,4 s vale só entre os cartões que aparecem juntos (no
    # máximo HUD_VISIVEIS); um aviso mais atrás na fila não espera mais por causa do tamanho da fila.
    testcase voos_em_sequencia_longa_nao_acumulam_atraso:
        $ rw_hmv_enfileirar(10)
        assert eval [round(a["atraso"], 2) for a in hud_fila.itens[:3]] == [0.0, 0.4, 0.8]
        assert eval max(a["atraso"] for a in hud_fila.itens) <= 0.4 * HUD_TEMPO * (HUD_VISIVEIS - 1) + 0.001
        assert eval rw_hm_nomes() == ["Item %d" % i for i in range(1, 11)]

    testcase tela_nao_modal_nao_esconde_os_avisos:
        $ rw_hm_avisos(2)
        run Show("rw_hm_nao_modal")
        pause 0.4
        assert eval rw_hm_coluna() is not None
        run Hide("rw_hm_nao_modal")

    # Contrato: a fila é transitória. Fica preservada durante a suspensão NA MESMA SESSÃO; o load a
    # limpa (política existente: after_load_callbacks) e NÃO reemite avisos antigos. Itens e contatos
    # continuam como estavam no save. Este teste não prova preservação de avisos através do save.
    testcase load_limpa_avisos_sem_reemitir_e_preserva_itens_e_contatos:
        $ rw_hm_avisos(2)
        pause 0.3
        # O snapshot fica fora do store: o load volta ao último checkpoint e desfaria uma variável do store.
        $ renpy._rw_hm_snap = rw_hm_estado()
        run FileSave("rw_hm_slot", confirm=False)
        pause 0.4
        run FileLoad("rw_hm_slot", confirm=False)
        pause until screen "say"
        assert eval rw_hm_ids() == []
        # Nada é reemitido depois do load, nem pela comparação feita a cada interação.
        pause 1.0
        assert eval rw_hm_ids() == []
        assert not screen "hud_avisos"
        assert eval rw_hm_estado()[0] == renpy._rw_hm_snap[0] and rw_hm_estado()[1] == renpy._rw_hm_snap[1]

    # Mais de oito avisos enquanto uma modal está aberta: nenhum se perde (a fila transitória não
    # trunca), a ordem é a de chegada, no máximo três cartões por vez e sem duplicação ao drenar.
    testcase mais_de_oito_avisos_sob_modal_drenam_na_ordem_sem_perda:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Show("rw_hm_modal")
        pause 0.3
        $ rw_hm_avisos(10)
        pause 0.4
        assert eval rw_hm_nomes() == ["Aviso %d" % i for i in range(1, 11)]
        assert eval len(set(rw_hm_ids())) == 10
        assert eval rw_hm_coluna() is None
        pause 5
        assert eval rw_hm_nomes() == ["Aviso %d" % i for i in range(1, 11)]
        run Hide("rw_hm_modal")
        pause 0.4
        assert eval rw_hm_coluna() is not None
        assert eval [a["nome"] for a in hud_visiveis()] == ["Aviso 1", "Aviso 2", "Aviso 3"]
        # Drena em ordem: cada rodada de três sai antes da seguinte entrar.
        pause until eval rw_hm_nomes()[:1] == ["Aviso 4"] timeout 20
        assert eval rw_hm_nomes() == ["Aviso %d" % i for i in range(4, 11)]
        assert eval len(hud_visiveis()) == 3
        pause until eval rw_hm_nomes()[:1] == ["Aviso 7"] timeout 20
        assert eval rw_hm_nomes() == ["Aviso %d" % i for i in range(7, 11)]
        pause until eval rw_hm_nomes()[:1] == ["Aviso 10"] timeout 20
        assert eval rw_hm_nomes() == ["Aviso 10"]
        pause until eval not hud_fila.itens timeout 20
        assert not screen "hud_avisos"

    testcase mute_nao_muda_itens_nem_contatos:
        # Mesma sequência com e sem mute: o som é só um efeito, o estado é o mesmo.
        $ rw_hm_antes = rw_hm_estado()
        $ rw_hm_com_som = rw_hm_cenario()
        pause 0.3
        python hide:
            store.item_bloco_de_notas = False
            store.contacts.discard("developer_ai")
            setattr(store, "contato_developer_ai", False)
            hud_avisos_limpar()
            _preferences.set_mute("sfx", True)
            _preferences.set_mute("music", True)
        assert eval rw_hm_estado()[:2] == rw_hm_antes[:2]
        $ rw_hm_mudo = rw_hm_cenario()
        pause 0.3
        assert eval rw_hm_mudo == rw_hm_com_som
        assert eval item_bloco_de_notas and "developer_ai" in contacts

default rw_hm_com_som = None
default rw_hm_mudo = None

# Mapa e interior abrigam os avisos por projeto: continuam aparecendo ali.
testsuite hud_modal_interior:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            renpy._rw_hm_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            ts._test.timeout = 90
            persistent.texto_maior = False
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            hud_avisos_limpar()
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_hm_prefs
            del renpy._rw_hm_prefs

    testcase interior_continua_mostrando_avisos:
        $ rw_exploracao_sala = "central"
        run Jump("rw_exploracao_fluxo_real")
        pause until screen "im_interior"
        pause 0.3
        $ rw_hm_avisos(1)
        pause 0.4
        assert eval rw_hm_coluna() is not None
