# Leva 3 · FAV: celular da Copa e mesa da Mostra (gestos_copa_mostra.rpy).
# Executar: renpy.py <projeto> test gestos_copa_mostra --savedir <pasta em X:/dev-tmp/...>.

label rw_gcm_mostra:
    call favor_historia_mostra("preparar")
    "Fim da Mostra dos gestos."
    return

testsuite gestos_copa_mostra:
    before testcase:
        python hide:
            renpy._rw_gcm_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ chosen_job = "saude"
        $ favores_aceitos, favores_dados, favores_itens = {}, {}, {}

    after testcase:
        run Hide("copa_site")
        run Hide("favor_folha")
        run Hide("favor_aceito_aviso")
        run Function(renpy.hide, "favor_pessoa")
        run Function(renpy.hide, "favor_banco")
        run Hide("informacoes_mostra")
        $ favor_cena_limpar()
        python hide:
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._rw_gcm_prefs
            del renpy._rw_gcm_prefs

    # A ordem mostrada na mesa é a mesma que a cena projeta depois; tocar não grava.
    testcase mostra_mesa_igual_a_projecao:
        parameter primeira = ["problema", "tentativa", "resultado"]
        parameter movimento = [False, True]
        $ persistent.vida_movimento = movimento
        $ _preferences.transitions = 2 if movimento else 0
        run Function(add_contact, "favor_helena")
        run Jump("rw_gcm_mostra")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until screen "choice"
        click "Apresentar uma tentativa com o exemplo da optativa"
        advance until screen "mostra_mesa_cartoes"
        assert eval renpy.get_screen("favor_folha") is renpy.get_screen("mostra_mesa_cartoes")
        assert eval not renpy.get_widget("mostra_mesa_cartoes", "favor_confirmar", base=True).is_sensitive()
        screenshot rw_insp.cap("mostra_mesa_" + primeira + ("_mov" if movimento else ""))
        click id ("favor_opcao_%d" % ["problema", "tentativa", "resultado"].index(primeira))
        assert eval renpy.get_screen("mostra_mesa_cartoes").scope["ordem"] == MOSTRA_ORDENS[primeira]
        assert eval favor_historia_valor("mostra", "ordem", None) is None
        pause 0.5
        screenshot rw_insp.cap("mostra_mesa_escolhida_" + primeira + ("_mov" if movimento else ""))
        click id "favor_confirmar"
        advance until screen "choice"
        assert eval favor_historia_valor("mostra", "ordem") == primeira
        assert eval tuple(mostra_ordem_cartoes()) == MOSTRA_ORDENS[primeira]

    # Ler em voz alta só ensaia; o formato e a publicação continuam no caminho de antes.
    testcase copa_leitura_nao_grava:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 30
            # Contatos já trocados: o menu de troca não é o objeto deste teste.
            for cid in ("copa_tomas", "copa_danilo", "copa_renato"):
                setattr(store, "contato_" + cid, True)
        $ im_blocos, im_feitas = {}, {}
        $ favor_iniciar("copa_aterro")
        $ favor_retornar("copa_aterro", "combinar")
        $ im_semana_atual = 4
        $ copa_alterar("politica", "ordem_completos")
        $ copa_alterar("botao", "Enviar pedido")
        $ copa_ajudar_testes()
        $ copa_horario(870, "Tomás")
        $ copa_publicar(1, "organização")
        $ favor_retornar("copa_aterro", "conferir")
        $ im_iniciar(6)
        $ im_local = "copa_mesa"
        $ im_minutos = 210
        $ energia_semana = 8
        $ rw_copa_etapa = "remarcar"
        run Jump("rw_copa_encontro")
        advance until screen "choice"
        click "O Renato, que cuida dos avisos"
        advance until screen "copa_site"
        keysym "K_PAGEDOWN"
        screenshot rw_insp.cap("copa_celulares", maior)
        click id "copa_ler_voz_alta"
        pause 1.5
        screenshot rw_insp.cap("copa_celulares_leitura", maior)
        keysym "K_UP"
        keysym "K_UP"
        keysym "K_UP"
        keysym "K_UP"
        pause 0.3
        screenshot rw_insp.cap("copa_celulares_leitura_acima", maior)
        keysym "K_PAGEDOWN"
        assert eval copa_estado()["formato"] is None and copa_estado()["publica"] == 1
        click "Antigo e novo lado a lado; motivo depois"
        pause until eval copa_estado()["formato"] == "comparacao_curta"
        advance until screen "copa_site"
        keysym "K_PAGEDOWN"
        click "Deixar Renato concluir a confirmação"
        advance until eval copa_estado()["recebimentos"].get("D") == "Renato"
        advance until screen "copa_site"
        keysym "K_PAGEDOWN"
        click id "copa_publicar_v2"
        advance until "Fim do encontro da copa."
        assert eval copa_estado()["publica"] == 2
        assert eval copa_estado()["historico"][-1]["formato"] == "comparacao_curta"
