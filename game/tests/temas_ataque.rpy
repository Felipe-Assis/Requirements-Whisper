# "Foi o Edson que ligou?" (co_16b), o minijogo "Porta fechada, luz acesa" e as duas conversas
# opcionais de segurança. O runner avalia assert eval duas vezes: ações ficam em linhas "$".
init python in rw_ta:
    import store

    def joga(*rodadas):
        """Partida sem tela: cada rodada é um dict pessoa -> lugar."""
        s = store.co_porta_nova()
        s["fase"] = "jogo"
        for pos in rodadas:
            s["pos"] = dict(pos)
            store.co_porta_agir(s)
        return s

    def estados(s):
        return {c[0]: c[2] for c in store.co_porta_criterios(s)}

    BOA = ({"jorge": "agenda", "kaua": "registro"}, {"kaua": "senhas"}, {"kaua": "senhas", "jorge": "telefone"})

label rw_ta_minijogo:
    "Antes do minijogo."
    call co_minijogo_porta_luz
    "Depois do minijogo."
    return

label rw_ta_fatura:
    call im_startup_s5_conversar_st_techlead
    "Fim da conversa."
    return

label rw_ta_ensaio:
    call im_saude_s7_ensaio
    "Fim da conversa."
    return

testsuite temas_ataque:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
            persistent.texto_maior = False
            persistent.vida_movimento = True
            _preferences.transitions = 0
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ store.chosen_job = "corporativo"
        $ store.player_name = "Ravi"

    testcase regras_da_primeira_hora:
        # Trocar só a senha não tira quem já entrou; encerrar só a sessão deixa voltar.
        $ rw_s = rw_ta.joga({"kaua": "senhas"})
        assert eval rw_s["dentro"] and rw_s["senha"] and rw_s["nomes"] == 4300
        $ rw_s = rw_ta.joga({"jorge": "agenda"}, {"kaua": "telefone"})
        assert eval rw_s["dentro"] and rw_s["voltou"] == 1 and rw_ta.estados(rw_s)["fora"] == "falta"
        # Cópia a tempo mostra a segunda conta e cria um critério.
        $ rw_s = rw_ta.joga(rw_ta.BOA[0])
        assert eval rw_s["viu"] and rw_ta.estados(rw_s)["conta2"] == "falta" and "conta2" in rw_s["novos"]
        $ rw_s = rw_ta.joga(*rw_ta.BOA)
        assert eval co_porta_pronta(rw_s) and co_porta_resumo(rw_s)["ok"]
        # Registro lido tarde perde a madrugada, e o jogo termina assim mesmo.
        $ rw_s = rw_ta.joga({"kaua": "senhas"}, {"kaua": "telefone"}, {"jorge": "agenda"}, {"jorge": "registro"})
        assert eval rw_s["salvo"] and not rw_s["viu"] and "conta2" not in rw_ta.estados(rw_s)
        assert eval co_porta_pronta(rw_s) and not co_porta_resumo(rw_s)["ok"]
        # Desligar tudo: "Não passou", religa na rodada seguinte, e o registro da memória se perde.
        $ rw_s = rw_ta.joga({"kaua": "chave"})
        assert eval rw_ta.estados(rw_s)["luz"] == "nao" and len(rw_s["registro"]) == 1 and rw_s["caiu"]
        $ rw_s = rw_ta.joga({"kaua": "chave"}, {})
        assert eval rw_s["luz"] and rw_s["voltou"] == 1

    testcase ajuda_sempre_chega_ao_fim:
        python:
            store.co_porta = co_porta_nova()
            co_porta_comecar()
            rw_n = 0
            while not co_porta_pronta(co_porta) and rw_n < 60:
                co_porta_ajudar()
                rw_n += 1
        assert eval co_porta_pronta(co_porta) and co_porta["apoio"]
        $ co_porta_concluir()
        assert eval aprendizagem["co_inc_conter"] is False and co_porta["resumo"]["titulo"] == "Com apoio."

    testcase partida_na_tela:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_antes = (registros_contagem(), co_score, len(conquistas_extra()), len(route_achievements()))
        run Jump("rw_ta_minijogo")
        advance until screen "co_porta_tela"
        pause 0.5
        screenshot rw_insp.cap("porta_1_abertura", maior)
        click id "co_porta_comecar"
        pause 0.3
        screenshot rw_insp.cap("porta_2_inicio", maior)
        # Arrastar uma peça; escolher e apontar a outra.
        drag id "co_porta_peca_jorge" to id "co_porta_lugar_agenda"
        pause 0.3
        assert eval co_porta["pos"] == {"jorge": "agenda"}
        click id "co_porta_peca_kaua"
        pause 0.2
        assert eval co_porta["mao"] == "kaua"
        click id "co_porta_lugar_registro" pos (0.2, 0.5)
        pause 0.3
        assert eval co_porta["pos"] == {"jorge": "agenda", "kaua": "registro"}
        screenshot rw_insp.cap("porta_3_ordens", maior)
        click id "co_porta_agir"
        pause 0.3
        assert eval co_porta["viu"] and not co_porta["dentro"] and co_porta["pos"] == {}
        screenshot rw_insp.cap("porta_4_criterio_novo", maior)
        # Desfazer e refazer.
        click id "co_porta_desfazer"
        pause 0.2
        assert eval co_porta["dentro"] and co_porta["rodada"] == 0
        python:
            for rw_pos in rw_ta.BOA:
                co_porta["pos"] = dict(rw_pos)
                co_porta_mandar()
            renpy.restart_interaction()
        pause 0.4
        screenshot rw_insp.cap("porta_5_tudo_pronto", maior)
        click id "co_porta_concluir"
        pause 0.4
        screenshot rw_insp.cap("porta_6_resumo", maior)
        assert eval aprendizagem["co_inc_conter"] is True and co_conq_plantao and "co_extra_incidente" in registros
        assert eval rw_antes == (registros_contagem(), co_score, len(conquistas_extra()), len(route_achievements()))
        assert eval ["Cenas"] == [t for t, l in conquistas_biblioteca() if any(c["id"] == "conq_co_conq_plantao" for c in l)]
        # Jogar de novo não muda o que ficou anotado.
        click id "co_porta_denovo"
        pause 0.2
        assert eval co_porta["fase"] == "abre" and aprendizagem["co_inc_conter"] is True
        click id "co_porta_pular"
        advance until "Depois do minijogo."

    testcase so_teclado:
        # Também sem movimento: a tela não pode depender da animação do invasor.
        $ persistent.vida_movimento = False
        run Jump("rw_ta_minijogo")
        advance until screen "co_porta_tela"
        pause 0.3
        keysym "K_DOWN"
        pause 0.2
        $ renpy.set_focus("co_porta_tela", "co_porta_comecar")
        pause 0.2
        keysym "K_RETURN"
        pause 0.3
        assert eval co_porta["fase"] == "jogo"
        python:
            # O foco chega às peças pelas setas; aqui vai direto para conferir o Enter.
            renpy.display.focus.change_focus(next(f for f in renpy.display.focus.focus_list if getattr(f.widget, "drag_name", None) == "kaua"))
        pause 0.3
        keysym "K_RETURN"
        pause 0.3
        assert eval co_porta["mao"] == "kaua"
        keysym "K_ESCAPE"
        pause 0.3
        assert eval co_porta["mao"] is None and screen_ta_aberta()
        click id "co_porta_sair"
        advance until "Depois do minijogo."

    testcase save_no_meio_e_saida:
        run Jump("rw_ta_minijogo")
        advance until screen "co_porta_tela"
        click id "co_porta_comecar"
        pause 0.2
        python:
            co_porta["pos"] = {"kaua": "senhas"}
            co_porta_mandar()
            renpy.retain_after_load()
            renpy.restart_interaction()
        pause 0.2
        run FileSave("rw_ta_porta", confirm=False)
        pause 0.3
        $ store.co_porta = co_porta_nova()
        run FileLoad("rw_ta_porta", confirm=False)
        pause until screen "co_porta_tela"
        assert eval co_porta["senha"] and co_porta["rodada"] == 1
        click id "co_porta_sair"
        advance until "São sete e quinze"
        advance until "Depois do minijogo."
        assert eval co_porta == {} and not co_porta_feita and not co_conq_plantao and "co_inc_conter" not in aprendizagem

    testcase cena_inteira:
        parameter (aviso, regra) = [("Avisar agora", "Ligar para o número do cadastro"), ("Esperar a investigação", "Conferir CPF"), ("Escrever no grupo", "Ligar para o número que ela passar")]
        $ rw_antes = co_score
        run Jump("co_16b_incidente")
        advance until screen "co_porta_tela"
        click id "co_porta_pular"
        advance until "confirma pra eu anotar"
        assert eval renpy.showing("co_solicitante campo")
        run Rollback()
        pause until screen "say"
        advance until "O chamado foi resolvido"
        advance until screen "choice"
        if eval aviso == "Avisar agora":
            click "Avisar agora"
        elif eval aviso == "Esperar a investigação":
            click "Esperar a investigação"
        elif eval aviso == "Escrever no grupo":
            click "Escrever no grupo"
        if eval aviso != "Avisar agora":
            advance until screen "choice"
            click "Primeiro para quem decide"
        advance until "Então são quatro linhas"
        assert eval co_inc_ok_avisar and aprendizagem["co_inc_ok_avisar"] == (aviso == "Avisar agora")
        advance until screen "choice"
        if eval regra == "Ligar para o número do cadastro":
            click "Ligar para o número do cadastro"
        elif eval regra == "Conferir CPF":
            click "Conferir CPF"
        elif eval regra == "Ligar para o número que ela passar":
            click "Ligar para o número que ela passar"
        if eval regra != "Ligar para o número do cadastro":
            advance until screen "choice"
            click "Espera, e passa para o plantão."
        advance until screen "co_cartao_confirmacao"
        assert eval co_inc_ok_regra and aprendizagem["co_inc_ok_regra"] == (regra == "Ligar para o número do cadastro")
        advance until "O Edson mandou uma foto"
        assert eval "co_extra_incidente" in registros and co_score == rw_antes and (game_hour, game_minute) == (15, 10)

    testcase aviso_espera_o_cartao:
        # O aviso da decisão cobria o título do cartão; agora espera e volta depois dele.
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ _preferences.transitions = 2
        run Jump("co_16b_regra")
        advance until screen "choice"
        click "Ligar para o número do cadastro"
        pause until screen "hud_avisos"
        $ _preferences.transitions = 0
        advance until screen "co_cartao_confirmacao"
        pause 0.6
        assert eval renpy.get_screen("hud_avisos") and hud_avisos_esperam()
        assert eval renpy.get_widget("hud_avisos", "hud_avisos_coluna") is None
        screenshot rw_insp.cap("cartao", maior)
        advance until "esse tempo aparece separado"
        assert eval not hud_avisos_esperam()

    testcase conversas_opcionais:
        parameter aceita = [True, False]
        $ store.chosen_job = "startup"
        $ store.im_semana_atual, store.im_local = 5, "mesa"
        $ im_mostrar_local({"poi": "mesa"})
        run Jump("rw_ta_fatura")
        advance until screen "choice"
        if eval aceita:
            click "Perguntar o que é"
            advance until "a conta subindo"
            pause 0.8
            screenshot rw_insp.cap("fatura")
            advance until screen "choice"
            click "Umas três"
        else:
            click "Deixar o Otávio"
        advance until "Fim da conversa."
        $ store.chosen_job = "saude"
        $ store.im_semana_atual, store.im_local = 7, "servidores"
        $ im_mostrar_local({"poi": "servidores"})
        run Jump("rw_ta_ensaio")
        advance until screen "choice"
        if eval aceita:
            click "Ir com ele"
            advance until "O sistema caiu"
            pause 0.8
            screenshot rw_insp.cap("ensaio")
            assert eval cenario_local_ativo == "saude_recepcao"
            advance until screen "choice"
            click "Quem atendeu digita"
        else:
            click "Deixar para outro dia"
        advance until "Fim da conversa."
        assert eval cenario_local_ativo is None

init python:
    def screen_ta_aberta():
        return bool(renpy.get_screen("co_porta_tela"))
