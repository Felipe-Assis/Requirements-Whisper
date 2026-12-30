# Os aplicativos da história no celular e no notebook. A tela lê a partida; só a mesa da Copa, a planilha
# e a senha do portal guardam alguma coisa. Capturas em RW_INSPECAO_DIR.
label rw_apl_parada:
    "Parada dos aplicativos."
    "Depois da parada."
    jump rw_apl_parada

label rw_apl_tela:
    $ hud_avisos_limpar()
    $ renpy.call_screen("app_" + rw_apl_app[0], aparelho=rw_apl_app[1])
    return

default rw_apl_app = ("copa", "celular")

init python:
    def rw_apl_semana(n, rota="saude"):
        store.chosen_job = rota
        im_iniciar(n)
        store.agenda_semana_atual = n


testsuite evo_aplicativos:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
            renpy.set_physical_size((1920, 1080))
            _preferences.text_cps = 0
            _preferences.transitions = 0
            persistent.texto_maior = False
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ favores_dados = {}
        $ favores_aceitos = {}
        $ favores_itens = {}
        run Jump("rw_apl_parada")
        pause until "Parada dos aplicativos."

    after testcase:
        $ persistent.texto_maior = False

    testcase copa_no_celular:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_apl_semana(3)
        $ favor_iniciar("copa_aterro")
        $ copa_alterar("politica", "ordem_completos")
        $ copa_alterar("botao", "Enviar pedido")
        $ rw_apl_app = ("copa", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        $ rw_apl_antes = copa_estado()
        click id "copa_app_pedir"
        pause 0.1
        assert "Pedido recebido"
        screenshot rw_insp.cap("copa_celular_s3", maior)
        click id "copa_app_rodadas"
        assert "Ainda sem tabela"
        assert eval copa_estado() == rw_apl_antes
        keysym "K_ESCAPE"
        pause until not screen "app_copa"

        # Quem não foi à conferência encontra a tabela que os três publicaram.
        $ rw_apl_semana(6)
        $ rw_apl_app = ("copa", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        assert "Segunda rodada no sábado"
        click id "celular_voltar"
        pause until not screen "app_copa"

        python:
            _rw_s = copa_estado()
            _rw_s.update(publica=1)
            copa_gravar(_rw_s)
            copa_preparar_revisao()
        $ rw_apl_app = ("copa", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        assert "Só a organização vê"
        assert "sem resposta"
        screenshot rw_insp.cap("copa_celular_s6_antes", maior)
        keysym "K_ESCAPE"
        pause until not screen "app_copa"
        python:
            copa_confirmar_recebimento("D", "Renato")
            copa_alterar("formato", "comparacao_curta")
            assert copa_publicar(2, "teste")
        $ rw_apl_app = ("copa", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        assert "Mudou das 14h para as 16h"
        screenshot rw_insp.cap("copa_celular_s6", maior)
        if eval maior:
            scroll amount 20 id "copa_app_rolagem"
            pause 0.1
        click id "copa_app_velha"
        pause 0.1
        assert "Esta tabela foi substituída"
        screenshot rw_insp.cap("copa_celular_s6_velha", maior)
        click id "copa_app_rodadas"
        pause 0.1
        screenshot rw_insp.cap("copa_celular_rodadas", maior)
        click id "copa_app_regras"
        pause 0.1
        screenshot rw_insp.cap("copa_celular_regras", maior)
        keysym "K_ESCAPE"
        pause until not screen "app_copa"
        $ rw_apl_semana(8)
        $ rw_apl_app = ("copa", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        assert "As três rodadas terminaram"
        screenshot rw_insp.cap("copa_celular_s8", maior)

    testcase copa_no_notebook:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_apl_semana(3)
        $ favor_iniciar("copa_aterro")
        $ copa_alterar("politica", "janela_sorteio")
        $ rw_apl_app = ("copa", "notebook")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        click id "copa_app_adultos_4"
        pause 0.1
        assert "Falta gente. Fica pendente e não ocupa vaga. Eu aviso o que falta."
        click id "copa_app_adultos_6"
        click id "copa_app_quinto"
        pause 0.1
        assert "Está completo. Entra no sorteio com os outros quando o prazo fechar."
        screenshot rw_insp.cap("copa_notebook_s3", maior)
        keysym "K_ESCAPE"
        pause until not screen "app_copa"

        # A conferência começou e ficou guardada: o segundo jogo anda de verdade.
        $ rw_apl_semana(4)
        $ copa_testar("cinco")
        $ rw_apl_app = ("copa", "notebook")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        assert "Os dois jogos estão na mesma hora, e o campo é um só."
        screenshot rw_insp.cap("copa_notebook_s4", maior)
        click id "copa_app_hora_900"
        pause 0.1
        assert "Aí já passou da nossa reserva. Ela vai das 14h às 15h."
        click id "copa_app_hora_870"
        pause 0.1
        assert eval copa_estado()["segundo_horario"] == 870 and copa_estado()["publica"] == 0
        keysym "K_ESCAPE"
        pause until not screen "app_copa"

        $ rw_apl_semana(6)
        python:
            _rw_s = copa_estado()
            _rw_s.update(publica=1)
            copa_gravar(_rw_s)
            copa_preparar_revisao()
        $ rw_apl_app = ("copa", "notebook")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        click id "copa_app_jogo_0"
        click id "copa_app_hora_960"
        pause 0.1
        assert "Cabe um. Falta mudar o outro jogo também."
        screenshot rw_insp.cap("copa_notebook_s6", maior)
        click id "copa_app_jogo_1"
        click id "copa_app_hora_990"
        click id "copa_app_ligar"
        click id "copa_app_comparacao_curta"
        pause 0.1
        assert eval copa_regua(2) == [960, 990] and copa_estado()["recebimentos"]["D"] == "Renato"
        assert eval copa_estado()["formato"] == "comparacao_curta" and copa_estado()["publica"] == 1
        assert eval not copa_impedimentos(2)
        screenshot rw_insp.cap("copa_notebook_s6_pronto", maior)
        keysym "K_ESCAPE"
        pause until not screen "app_copa"
        $ rw_apl_semana(7)
        $ rw_apl_app = ("copa", "notebook")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        assert not id "copa_app_ligar"
        screenshot rw_insp.cap("copa_notebook_s7", maior)

    testcase copa_salva_carrega_e_volta:
        $ rw_apl_semana(4)
        $ favor_iniciar("copa_aterro")
        $ copa_testar("cinco")
        advance until "Depois da parada."
        $ rw_apl_app = ("copa", "notebook")
        run Call("rw_apl_tela")
        pause until screen "app_copa"
        click id "copa_app_hora_870"
        pause 0.1
        run FileSave("evo_aplicativos", confirm=False)
        click id "copa_app_hora_900"
        pause 0.1
        assert eval copa_estado()["segundo_horario"] == 900
        run FileLoad("evo_aplicativos", confirm=False)
        pause until eval copa_estado()["segundo_horario"] == 870
        run FileDelete("evo_aplicativos", confirm=False)

    testcase contas_no_celular_lanca_valor:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_apl_semana(4)
        $ favor_iniciar("conta_sopa")
        $ favor_retornar("conta_sopa", "preparar")
        $ rw_apl_app = ("contas", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_contas"
        assert eval contas_brl(contas_total(contas_folha("vale"))) == "480" and contas_cada(contas_folha("vale")) == "60"
        screenshot rw_insp.cap("contas_celular_s4", maior)
        click id "contas_aba_copia"
        pause 0.1
        assert eval contas_total(contas_folha("copia")) == 400
        # O celular lança valor e não oferece nenhuma ferramenta de fórmula.
        assert not id "contas_ate_5"
        assert not id "contas_trava"
        click id "contas_B4"
        pause 0.1
        if eval maior:
            scroll amount 20 id "contas_rolagem"
            pause 0.1
        click id "contas_abrir_teclado"
        pause 0.1
        if eval maior:
            scroll amount 20 id "contas_rolagem"
            pause 0.1
        click id "contas_tecla_6"
        click id "contas_tecla_0"
        click id "contas_tecla_reais"
        pause 0.1
        screenshot rw_insp.cap("contas_celular_teclado", maior)
        click id "contas_lancar"
        pause 0.1
        assert eval contas_folha("copia")["v"][2] == "60 reais" and contas_total(contas_folha("copia")) == 340
        assert eval contas_folha("vale")["v"][2] == "60"
        screenshot rw_insp.cap("contas_celular_reais", maior)
        keysym "K_ESCAPE"
        pause until not screen "app_contas"

        # Na semana seguinte, o Rafa lança por extenso e a conta que vale cai.
        $ rw_apl_semana(5)
        $ rw_apl_app = ("contas", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_contas"
        assert eval contas_cada(contas_folha("vale")) == "52,50"
        screenshot rw_insp.cap("contas_celular_s5", maior)
        keysym "K_ESCAPE"
        pause until not screen "app_contas"
        $ favor_retornar("conta_sopa", "retorno")
        $ rw_apl_semana(6)
        $ favor_retornar("conta_sopa", "continuidade")
        $ rw_apl_app = ("contas", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_contas"
        assert "Avisou até terça, não paga aquele mês."
        screenshot rw_insp.cap("contas_celular_leia", maior)
        click id "contas_aba_vale"
        pause 0.1
        assert eval contas_folha("vale")["trava"] and contas_quantas(contas_folha("vale")) == 4
        keysym "K_ESCAPE"
        pause until not screen "app_contas"

    testcase contas_no_notebook_mexe_na_formula:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_apl_semana(4)
        $ favor_iniciar("conta_sopa")
        $ favor_retornar("conta_sopa", "preparar")
        $ rw_apl_app = ("contas", "notebook")
        run Call("rw_apl_tela")
        pause until screen "app_contas"
        assert not id "contas_ate_5"
        click id "contas_ir_copia"
        pause 0.1
        assert "A planilha diz 400 e 50."
        screenshot rw_insp.cap("contas_notebook_erro", maior)
        click id "contas_B10"
        pause 0.1
        click id "contas_cima"
        pause 0.1
        assert eval contas_cada(contas_folha("copia")) == "60" and contas_total(contas_folha("copia")) == 400
        click id "contas_cima"
        click id "contas_B7"
        click id "contas_ate_6"
        pause 0.1
        assert "✓ A planilha bate com o papel."
        click id "contas_trava"
        click id "contas_B4"
        pause 0.1
        click id "contas_tecla_6"
        click id "contas_tecla_0"
        click id "contas_tecla_reais"
        click id "contas_lancar"
        pause 0.1
        assert "Recusado: em B4 só entra número."
        assert eval contas_folha("copia")["v"][2] == "60"
        screenshot rw_insp.cap("contas_notebook_trava", maior)
        # Sem a trava, a palavra entra e a soma pula a linha.
        click id "contas_trava"
        click id "contas_tecla_6"
        click id "contas_tecla_0"
        click id "contas_tecla_reais"
        click id "contas_lancar"
        pause 0.1
        assert eval contas_total(contas_folha("copia")) == 420
        screenshot rw_insp.cap("contas_notebook_reais", maior)
        $ rw_apl_semana(6)
        $ favor_retornar("conta_sopa", "retorno")
        $ favor_retornar("conta_sopa", "continuidade")
        keysym "K_ESCAPE"
        pause until not screen "app_contas"
        $ rw_apl_app = ("contas", "notebook")
        run Call("rw_apl_tela")
        pause until screen "app_contas"
        screenshot rw_insp.cap("contas_notebook_leia", maior)

    testcase contas_salva_carrega_e_volta:
        $ rw_apl_semana(4)
        $ favor_iniciar("conta_sopa")
        $ favor_retornar("conta_sopa", "preparar")
        advance until "Depois da parada."
        $ rw_apl_app = ("contas", "notebook")
        run Call("rw_apl_tela")
        pause until screen "app_contas"
        click id "contas_aba_copia"
        click id "contas_ate_6"
        pause 0.1
        run FileSave("evo_contas", confirm=False)
        click id "contas_ate_4"
        pause 0.1
        assert eval contas_folha("copia")["ate"] == 4
        run FileLoad("evo_contas", confirm=False)
        pause until eval contas_folha("copia")["ate"] == 6
        run FileDelete("evo_contas", confirm=False)

    testcase portal_do_aluno:
        parameter caso = [("celular", False), ("celular", True), ("notebook", False), ("notebook", True)]
        $ rw_apl_onde, rw_apl_maior = caso
        $ persistent.texto_maior = rw_apl_maior
        $ momentos_vistos = []
        $ rede_convite = None
        $ rw_apl_semana(4)
        $ rw_apl_app = ("portal", rw_apl_onde)
        run Call("rw_apl_tela")
        pause until screen "app_portal"
        assert "Projeto e Sociedade"
        click id "portal_aula_aberta"
        pause 0.1
        screenshot rw_insp.cap("portal_aulas_" + rw_apl_onde, rw_apl_maior)
        # Antes do cartaz e do roubo, o portal não fala deles.
        assert eval [a[0] for a in portal_avisos()] == ["prova"]
        click id "portal_conferir"
        pause 0.1
        assert not "O cartaz do mural"
        keysym "K_ESCAPE"
        pause until not screen "app_portal"
        $ momento_marcar("aviso")
        $ rede_convite = "contado"
        $ rw_apl_semana(8)
        $ rw_apl_app = ("portal", rw_apl_onde)
        run Call("rw_apl_tela")
        pause until screen "app_portal"
        assert "Senhas roubadas: troque a sua"
        screenshot rw_insp.cap("portal_roubo_" + rw_apl_onde, rw_apl_maior)
        click id "portal_conferir"
        pause 0.1
        assert "O cartaz do mural"
        screenshot rw_insp.cap("portal_endereco_" + rw_apl_onde, rw_apl_maior)
        click id "portal_pag_cadastro"
        pause 0.1
        screenshot rw_insp.cap("portal_cadastro_" + rw_apl_onde, rw_apl_maior)
        click id "portal_pag_senha"
        pause 0.1
        click id "portal_trocar"
        pause 0.1
        click id "portal_senha_igual"
        pause 0.1
        assert eval portal_senha is None
        screenshot rw_insp.cap("portal_senha_" + rw_apl_onde, rw_apl_maior)
        click id "portal_senha_frase"
        pause 0.1
        assert eval portal_senha == "frase" and not portal_chave
        keysym "K_ESCAPE"
        pause until not screen "app_portal"

    testcase joice_nas_quatro_fases:
        parameter caso = [("celular", False), ("celular", True), ("notebook", False), ("notebook", True)]
        $ rw_apl_onde, rw_apl_maior = caso
        $ persistent.texto_maior = rw_apl_maior
        $ atelie_pecas = []
        $ rw_apl_semana(3)
        $ favor_iniciar("pagina_joice")
        $ favor_retornar("pagina_joice", "preparar")
        $ favor_escolher("pagina_joice", "permissao", "usos")
        $ rw_apl_app = ("joice", rw_apl_onde)
        run Call("rw_apl_tela")
        pause until screen "app_joice"
        assert eval len(joice_mesa()) == 3 and joice_descricao("bruxa_lua") == "Ainda sem descrição."
        screenshot rw_insp.cap("joice_s3_" + rw_apl_onde, rw_apl_maior)
        assert eval pagina_titulo() == "Página sem título"
        keysym "K_ESCAPE"
        pause until not screen "app_joice"
        $ favor_escolher("pagina_joice", "titulo", "claro")
        python:
            for etapa in ("catalogo", "cor", "bilhetes", "painel", "robo", "continuidade"):
                rw_apl_semana(8)
                favor_retornar("pagina_joice", etapa)
        $ rw_apl_app = ("joice", rw_apl_onde)
        run Call("rw_apl_tela")
        pause until screen "app_joice"
        assert eval len(joice_mesa()) == 9
        screenshot rw_insp.cap("joice_s8_" + rw_apl_onde, rw_apl_maior)
        click id "pagina_obra_girassol"
        pause 0.1
        click id "joice_copiar"
        pause 0.1
        assert id "joice_copiado"
        screenshot rw_insp.cap("joice_perto_" + rw_apl_onde, rw_apl_maior)
        if eval rw_apl_onde == "celular":
            click id "joice_aba_pode"
            pause 0.1
            assert "Me pergunte antes."
            screenshot rw_insp.cap("joice_pode_" + rw_apl_onde, rw_apl_maior)
        keysym "K_ESCAPE"
        pause until not screen "app_joice"

    testcase tocador_por_musica:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_apl_semana(5)
        $ rw_player_found = []
        $ rw_player_owned = False
        $ rw_apl_app = ("tocador", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_tocador"
        screenshot rw_insp.cap("tocador_antes", maior)
        keysym "K_ESCAPE"
        pause until not screen "app_tocador"
        assert eval "tocador" not in rw_apps("celular", cel_rota(), cel_semana())
        $ favores_dados = {"prova": {"concluido": True}}
        $ rw_player_receive()
        assert eval rw_player_owned and "tocador" in rw_apps("celular", cel_rota(), cel_semana())
        $ favores_dados = {}
        $ rw_player_found = ["joice_calma", "joice_media", "jogador_calma", "emily_media", "favor_campeonato", "onibus"]
        assert eval [j[2] for j in tocador_jeitos("Linha e agulha")] == [True, True, False]
        assert eval tocador_listas() == (["Linha e agulha", "Tempo de escuta"], ["A janela", "Um campo, quatro times", "Pela janela"])
        assert eval tocador_de("favor_campeonato") == ("Um campo, quatro times", "média")
        $ rw_player_select("joice_calma")
        $ rw_apl_app = ("tocador", "celular")
        run Call("rw_apl_tela")
        pause until screen "app_tocador"
        screenshot rw_insp.cap("tocador_lista", maior)
        click id "tocador_faixa_joice_media"
        pause 0.1
        assert eval rw_player_selected == "joice_media"
        assert not id "tocador_faixa_joice_agitada"
        click id "tocador_agora"
        pause 0.1
        screenshot rw_insp.cap("tocador_capa", maior)
        click id "tocador_proxima"
        pause 0.1
        assert eval rw_player_selected == "jogador_calma"
        click id "tocador_trilha"
        pause 0.1
        assert eval rw_player_selected is None
        keysym "K_ESCAPE"
        pause until not screen "app_tocador"

    testcase vagas_so_para_reler:
        parameter caso = [("celular", False), ("celular", True), ("notebook", False), ("notebook", True)]
        $ rw_apl_onde, rw_apl_maior = caso
        $ persistent.texto_maior = rw_apl_maior
        $ persistent.rw_finais = {"carreira": [], "vida": [], "rotas": {}, "faixas": {"saude": "B"}}
        $ epi_vaga = None
        $ rw_apl_semana(5, "startup")
        $ rw_apl_app = ("vagas", rw_apl_onde)
        run Call("rw_apl_tela")
        pause until screen "app_vagas"
        assert "Estágio com bolsa"
        # T06: a marca é símbolo e texto, só na vaga já vivida.
        assert eval vagas_marca("saude") == "✓ Você já viveu esta" and not vagas_marca("corporativo")
        assert id "vaga_marca_saude"
        assert not id "vaga_marca_corporativo"
        assert not id "portal_candidatar"
        screenshot rw_insp.cap("vagas_meio_" + rw_apl_onde, rw_apl_maior)
        click id "vagas_ler_corporativo"
        pause 0.1
        screenshot rw_insp.cap("vagas_lendo_" + rw_apl_onde, rw_apl_maior)
        assert not id "vagas_recomecar"
        $ epi_vaga = {"rota": "corporativo"}
        $ rw_apl_semana(8, "startup")
        $ rw_apl_app = ("vagas", rw_apl_onde)
        run Call("rw_apl_tela")
        pause 0.1
        assert eval vagas_epilogo()
        if eval rw_apl_onde == "notebook":
            assert id "vagas_recomecar"
        screenshot rw_insp.cap("vagas_fim_" + rw_apl_onde, rw_apl_maior)
        keysym "K_ESCAPE"
        pause until not screen "app_vagas"
        $ persistent.rw_finais = None
        $ epi_vaga = None

    testcase vagas_na_primeira_manha:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ persistent.rw_finais = {"carreira": [], "vida": [], "rotas": {}, "faixas": {"corporativo": "A"}}
        $ chosen_job = ""
        run Show("portal_vagas")
        pause until screen "portal_vagas"
        assert id "vaga_marca_corporativo"
        assert not id "vaga_marca_saude"
        screenshot rw_insp.cap("vagas_abertura", maior)
        click id "portal_detalhes_corporativo"
        pause 0.1
        screenshot rw_insp.cap("vagas_abertura_detalhe", maior)
        run Hide("portal_vagas")
        $ persistent.rw_finais = None

    testcase wiki_cresce_com_a_historia:
        parameter caso = [("celular", False), ("celular", True), ("notebook", False), ("notebook", True)]
        $ rw_apl_onde, rw_apl_maior = caso
        $ persistent.texto_maior = rw_apl_maior
        $ wiki_feito = []
        $ mentoria_passos = {}
        $ im_feitas = {}
        $ co_reg_inspecao = False
        $ co_homenagem_jorge = ""
        $ co_conq_memoria = False
        $ rw_apl_semana(2, "corporativo")
        assert eval wiki_paginas() == ["trg"] and not wiki_decidida()
        $ rw_apl_semana(3, "corporativo")
        $ co_reg_inspecao = True
        $ rw_apl_app = ("wiki", rw_apl_onde)
        run Call("rw_apl_tela")
        pause until screen "app_wiki"
        assert eval wiki_falta("trg") and wiki_conversa("trg")[1] == "Falta a data da decisão."
        screenshot rw_insp.cap("wiki_s3_" + rw_apl_onde, rw_apl_maior)
        if eval rw_apl_onde == "notebook":
            click id "wiki_completa_data"
            pause 0.1
            assert eval wiki_feito == ["data"] and not wiki_falta("trg")
        else:
            assert not id "wiki_completa_data"
        click id "wiki_aba_hist"
        pause 0.1
        screenshot rw_insp.cap("wiki_historico_" + rw_apl_onde, rw_apl_maior)
        keysym "K_ESCAPE"
        pause until not screen "app_wiki"
        python:
            rw_apl_semana(8, "corporativo")
            im_feitas = {"corporativo": {1: {"acoes": [["trabalho", "ajudar", "co_dev"]]}, 2: {"acoes": [["arquivo", "mentoria", "co_legado"]]},
                         4: {"acoes": [["arquivo", "mentoria", "co_legado"], ["arquivo", "mentoria", "co_legado"]]},
                         6: {"acoes": [["arquivo", "mentoria", "co_legado"]]}, 7: {"acoes": [["arquivo", "mentoria", "co_legado"]]}}}
            mentoria_passos = {"corporativo": 5}
            co_homenagem_jorge = "wiki"
            co_conq_memoria = True
        assert eval wiki_paginas() == ["mapa", "neide", "norte", "trg", "instalar"]
        assert eval wiki_encontro(4) == 6 and wiki_encontro(5) == 7
        $ rw_apl_app = ("wiki", rw_apl_onde)
        run Call("rw_apl_tela")
        pause until screen "app_wiki"
        screenshot rw_insp.cap("wiki_mapa_" + rw_apl_onde, rw_apl_maior)
        click id "wiki_pag_trg"
        pause 0.1
        screenshot rw_insp.cap("wiki_seis_" + rw_apl_onde, rw_apl_maior)
        click id "wiki_pag_norte"
        pause 0.1
        screenshot rw_insp.cap("wiki_norte_" + rw_apl_onde, rw_apl_maior)
        keysym "K_ESCAPE"
        pause until not screen "app_wiki"
