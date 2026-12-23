# Presença do colega de República nas falas do jantar (05_jantar.rpy). Percorre a cena real; o estado de
# entrada é controlado, não é uma campanha inteira. Desligada por padrão; rodar pelo nome, com saves e
# capturas fora do repositório:
#   $env:RW_INSPECAO_DIR = "X:/dev-tmp/requirements-whisper/jantar-colega-13nov/capturas"
#   & "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test colega_jantar --savedir "<pasta>" --overwrite-screenshots
init python:
    def rw_colega_fala_ok():
        """Fala do colega: sprite na tela, no lugar próprio ou à mesa, sem retrato herdado e sem CG."""
        a_mesa = (renpy.get_attributes("bg") or ("",))[0].startswith("favor_cozinha_mesa_g3")
        return (renpy.get_say_image_tag() == "npc_roommate" and renpy.showing("npc_roommate")
                and (a_mesa or favor_colega_cozinha in (renpy.get_at_list("npc_roommate") or []))
                and retrato_remoto_na_fala() is None and cg_ativa is None)

    def rw_colega_com(*tags):
        return renpy.showing("npc_roommate") and all(renpy.showing(t) for t in tags) and retrato_remoto_na_fala() is None

    def rw_colega_vazou():
        return any(renpy.showing(t) for t in ("npc_roommate", "favor_lia", "favor_guto"))

testsuite colega_jantar:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
            renpy._colega_prefs = (_preferences.text_cps, _preferences.transitions, persistent.texto_maior)
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ favores_aceitos, favores_dados, favores_itens = {}, {}, {}
        $ chosen_job, im_bloco_atual, im_semana_atual = "saude", "principal", 7
        $ set_time(11, 0)
        $ hud_avisos_limpar()
        $ rw_pv_label, rw_pv_poi = "favor_historia_jantar", "favor_republica_cozinha"

    after testcase:
        python hide:
            _preferences.text_cps, _preferences.transitions, persistent.texto_maior = renpy._colega_prefs
            del renpy._colega_prefs

    testcase abertura_e_recusa:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_pv_etapa = "preparar"
        $ colega_custos = (game_hour, game_minute, energia_diaria)
        run Jump("rw_pv_chamar")
        advance until "Vai comer por aqui"
        assert eval rw_colega_fala_ok()
        screenshot rw_insp.cap("colega_abertura", maior)
        advance until "Como assim sete?"
        assert eval renpy.get_say_image_tag() == "favor_lia" and rw_colega_com("favor_lia", "favor_guto")
        advance until "O número acabou de ser atualizado."
        assert eval rw_colega_fala_ok() and rw_colega_com("favor_lia", "favor_guto")
        advance until screen "choice"
        click "Recusar este favor"
        advance until "Fechado. Não vou guardar prato"
        assert eval rw_colega_fala_ok()
        screenshot rw_insp.cap("colega_recusa", maior)
        advance until "Fim da cena de teste."
        assert eval rw_pv_retorno is False and not rw_colega_vazou()
        assert eval colega_custos == (game_hour, game_minute, energia_diaria)

    testcase prato_turnos_partes:
        parameter maior = [False, True]
        parameter caso = [("prato", 0, None), ("turnos", 1, "Eu fico para limpar e guardar as cadeiras"), ("partes", 2, "Esse é o prato mais comum daqui")]
        $ persistent.texto_maior = maior
        $ rw_pv_etapa = "preparar"
        $ colega_opcao = caso[1]
        $ colega_fala = caso[2]
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until "Vocês começam a cozinhar para o almoço"
        assert eval renpy.get_say_image_tag() is None and rw_colega_com("favor_lia", "favor_guto") and cg_ativa is None
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until eval cg_ativa is not None
        assert eval not rw_colega_vazou() and retrato_remoto_na_fala() is None
        advance until eval cg_ativa is None
        assert eval rw_colega_com("favor_lia", "favor_guto")
        advance until eval renpy.get_screen("favor_folha") and renpy.get_screen("favor_folha").scope["titulo"] == "Uma refeição possível"
        click id ("favor_opcao_%d" % colega_opcao)
        click id "favor_confirmar"
        if eval colega_fala is not None:
            advance until eval colega_fala in (_last_say_what or "")
            assert eval rw_colega_fala_ok() and rw_colega_com("favor_lia", "favor_guto")
            screenshot rw_insp.cap("colega_" + caso[0], maior)
        if eval caso[0] == "partes":
            run Rollback()
            pause until screen "say"
            assert eval renpy.get_say_image_tag() == "favor_guto" and rw_colega_com("favor_lia", "favor_guto")
            advance until eval colega_fala in (_last_say_what or "")
        advance until screen "choice"
        click "Pôr a mesa mantendo a passagem livre"
        advance until "Uma hora, você falou."
        assert eval rw_colega_fala_ok() and renpy.showing("favor_lia mesa")
        # Em dois momentos, Guto e o colega servem de pé; nos outros cardápios os três estão sentados.
        assert eval renpy.showing("favor_guto mesa") == renpy.showing("npc_roommate jantar") == (caso[0] != "turnos")
        screenshot rw_insp.cap("colega_final_" + caso[0], maior)
        advance until screen "choice"
        click "Agradecer e deixar com quem ofereceu"
        advance until screen "choice"
        click "Deixar a panela lavada na cozinha"
        advance until "Obrigado. Amanhã cedo eu preciso dela."
        assert eval rw_colega_fala_ok()
        advance until "Fim da cena de teste."
        assert eval rw_pv_retorno is True and not rw_colega_vazou()

    testcase retorno_com_panela_emprestada:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_pv_etapa = "retorno"
        python:
            favores_aceitos = {"jantar": {"semana": 7, "rota": "saude", "hora": 11, "minuto": 0}}
            favor_escolher("jantar", "convite", "aceito")
            favor_escolher("jantar", "cardapio", "turnos")
            favor_escolher("jantar", "panela", "emprestada")
            favor_emprestar("jantar", "jantar_panela_funda", NOME_NPC_ROOMMATE, 8)
        run Jump("rw_pv_chamar")
        advance until "Opa. A sobrevivente."
        assert eval rw_colega_fala_ok() and rw_colega_com("favor_lia", "favor_guto")
        screenshot rw_insp.cap("colega_retorno", maior)
        advance until "Dos dois."
        assert eval rw_colega_fala_ok()
        advance until screen "choice"
        click "Devolver a panela limpa"
        advance until "O segundo grupo veio depois que você saiu."
        assert eval rw_colega_fala_ok() and rw_colega_com("favor_lia", "favor_guto")
        advance until "O pessoal concordou em separar uma prateleira"
        assert eval renpy.get_say_image_tag() == "favor_lia" and rw_colega_com("favor_lia", "favor_guto")
        advance until screen "choice"
        click "Café"
        advance until screen "choice"
        click "Prefiro ficar com o encontro de hoje"
        advance until "Fim da cena de teste."
        assert eval rw_pv_retorno is True and not rw_colega_vazou()
        assert eval favor_estado("jantar")["escolhas"]["panela"] == "devolvida"

    testcase continuidade_panela_devolvida:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_pv_etapa = "continuidade"
        python:
            favores_aceitos = {"jantar": {"semana": 7, "rota": "saude", "hora": 11, "minuto": 0}}
            favor_escolher("jantar", "convite", "aceito")
            favor_escolher("jantar", "panela", "devolvida")
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "A funda"
        advance until "A minha voltou limpa."
        assert eval rw_colega_fala_ok() and rw_colega_com("favor_lia")
        screenshot rw_insp.cap("colega_continuidade", maior)
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until "Fim da cena de teste."
        assert eval not rw_colega_vazou()
