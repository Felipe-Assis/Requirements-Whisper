# Abertura, pergunta do portal, papel da louça e as voltas deles (H16 e H17).
# Capturas em RW_INSPECAO_DIR (rw_insp, inspecao.rpy).
#
# As outras suítes partem da segunda manhã e de uma fala no quarto. O motor não guarda o ponto de quem
# salta de dentro de um menu, e carregar depois de um Jump de teste voltaria para antes dele.
init 900 python:
    if getattr(renpy.game.args, "command", None) == "test":
        persistent.abertura_vista = True
        config.label_overrides["abertura_mar"] = "rw_ab_partida"

label rw_ab_partida:
    # Sem o nível da chamada, o return de quem salta daqui cai no script, e não no menu da abertura.
    $ renpy.pop_call()
    scene bg quarto_manha
    $ rw_pausa_musica = False
    $ set_time(7, 0)
    "Partida de teste."
    jump _abertura_mar

label rw_ab_sub(alvo, *args):
    call expression alvo pass (*args)
    "Fim do trecho."
    return

init python:
    def rw_ab_prefs(maior=False, anima=False):
        persistent.texto_maior = maior
        persistent.vida_movimento = anima
        _preferences.transitions = 2 if anima else 0
        _preferences.text_cps = 0

    def rw_ab_texto(tela, wid):
        return renpy.get_widget(tela, wid).text[0]

    def rw_ab_cabe(tela, *ids):
        """Todos os botões pedidos inteiros dentro da tela."""
        renpy.display.render.redraw(renpy.get_screen(tela), 0)
        focos = {id(f.widget): f for f in renpy.display.focus.focus_list if f.x is not None}
        for wid in ids:
            f = focos.get(id(renpy.get_widget(tela, wid, base=True)))
            if f is None or f.x < 0 or f.y < 0 or f.x + f.w > 1920 or f.y + f.h > 1080:
                return False
        return True

    def rw_ab_fala(trecho):
        """A fala na tela. O seletor de texto da suíte não acha a que vem junto de um menu."""
        tela = renpy.get_screen("say")
        return tela is not None and trecho in (tela.scope.get("what") or "")

    def rw_ab_presa():
        return renpy.showing("geladeira_papel", layer="quarto")

testsuite evo_abertura:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            renpy._rw_ab = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions, ts._test.timeout)
            ts._test.timeout = 30
            config.label_overrides.pop("abertura_mar", None)
            renpy.set_physical_size((1920, 1080))
            rw_ab_prefs()
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    after testcase:
        python hide:
            import renpy.test.testsettings as ts
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions, ts._test.timeout = renpy._rw_ab
            persistent.abertura_vista = True
            config.label_overrides["abertura_mar"] = "rw_ab_partida"

    testcase primeira_partida:
        parameter (maior, anima) = [(False, True), (True, False)]
        $ rw_ab_prefs(maior, anima)
        $ persistent.abertura_vista = False
        run Start()
        pause until screen "abertura_letreiro"
        if eval anima:
            # O mar fica sozinho por alguns segundos.
            pause 2.5
            assert not screen "say"
            assert eval renpy.music.get_playing("rw_ambience") is not None and rw_pausa_musica
            # O letreiro não segura a água.
            assert eval mar_visivel().animado and mar_visivel().velocidade == 1.
            screenshot rw_insp.cap("ab_01_mar_sem_texto", maior)
        pause until eval rw_ab_fala("O calor já chegou") timeout 12
        pause 0.4
        screenshot rw_insp.cap("ab_02_mar", maior)
        advance until eval rw_ab_fala("A padaria já entregou")
        pause 0.6
        screenshot rw_insp.cap("ab_03_rua", maior)
        advance until screen "choice"
        assert eval not rw_pausa_musica and (game_hour, game_minute) == (7, 0)
        pause 0.4
        screenshot rw_insp.cap("ab_04_alarme", maior)
        click "Desligar o despertador"
        pause until eval rw_ab_fala("Você pediu pra eu te acordar")
        pause 0.8
        screenshot rw_insp.cap("ab_05_porta", maior)
        click "Pôr um pé no chão"
        pause until eval rw_ab_fala("Um.")
        if eval anima:
            click "Bater o mesmo pé de novo"
            pause until eval rw_ab_fala("Um de novo.")
            pause 0.4
            screenshot rw_insp.cap("ab_06_um_de_novo", maior)
        click "Levantar"
        pause until eval rw_ab_fala("Aí! Tem café.")
        advance until screen "quarto_objetos"
        assert eval not item_celular
        pause 0.4
        screenshot rw_insp.cap("ab_07_celular", maior)
        click id "quarto_pegar"
        advance until screen "choice"
        assert eval item_celular and rw_ab_presa() and not geladeira_na_mao()
        assert not screen "hud_avisos"
        if eval anima:
            pause 4.2
        pause 0.3
        screenshot rw_insp.cap("ab_08_geladeira", maior)
        click "Levantar a lista"
        pause until eval rw_ab_fala("Embaixo está a escala da louça")
        pause 0.6
        assert eval geladeira_na_mao()
        screenshot rw_insp.cap("ab_09_escala", maior)
        click "Apontar o celular"
        pause until eval rw_ab_fala("Funciona. Só que")
        pause 0.6
        assert not screen "hud_avisos"
        screenshot rw_insp.cap("ab_10_aplicativo", maior)
        advance until eval rw_ab_fala("Usei o restinho do pó")
        pause 1.8
        screenshot rw_insp.cap("ab_11_rafa", maior)
        advance until eval rw_ab_fala("Do lado fica a planilha")
        pause 0.6
        assert eval not geladeira_na_mao()
        screenshot rw_insp.cap("ab_12_planilha", maior)
        advance until eval rw_ab_fala("(mensagem de voz)")
        pause 0.4
        assert not screen "geladeira_papeis"
        screenshot rw_insp.cap("ab_13_vo", maior)
        advance until eval rw_ab_fala("Hoje entram três vagas")
        assert eval not rw_ab_presa()
        pause 0.8
        screenshot rw_insp.cap("ab_14_quarto", maior)
        advance until screen "quarto_objetos"
        click id "quarto_pegar"
        advance until eval rw_ab_fala("O bloco de notas e a caneta azul")
        # Até aqui ninguém disse o nome nem como quer ser tratado.
        assert eval player_name == "" and player_gender == ""
        advance until screen "curriculo_inicial"
        assert eval persistent.abertura_vista and item_notebook and item_celular and item_bloco_de_notas and item_caneta
        assert eval game_hour == 7
        click id "curriculo_continuar"
        advance until screen "choice"
        click "Responder depois"
        advance until screen "portal_vagas"
        click id "portal_detalhes_startup"
        click id "portal_candidatar"
        pause 0.4
        assert eval not renpy.get_widget("portal_confirmacao", "portal_confirmar", base=True).is_sensitive()
        assert eval rw_ab_cabe("portal_confirmacao", "portal_motivo_casa", "portal_motivo_ajudar", "portal_confirm_voltar")
        screenshot rw_insp.cap("ab_15_pergunta", maior)
        click id "portal_motivo_curiosidade"
        pause 0.3
        assert eval rw_ab_cabe("portal_confirmacao", "portal_motivo_casa", "portal_motivo_ajudar", "portal_confirm_voltar", "portal_confirmar")
        screenshot rw_insp.cap("ab_16_resposta", maior)
        assert eval not chosen_job
        click id "portal_confirmar"
        advance until eval rw_ab_fala("Você clica em Enviar")
        assert eval chosen_job == "startup" and motivo_estagio == "curiosidade"

    testcase segunda_partida:
        parameter n = [0, 1]
        run Start()
        pause until screen "choice"
        pause 0.3
        screenshot rw_insp.cap("ab_20_segunda_partida", False)
        click id ("choice_opcao_%d" % n)
        if eval n == 0:
            advance until eval rw_ab_fala("O calor já chegou")
        else:
            advance until screen "curriculo_inicial"
            assert eval item_notebook and item_celular and item_bloco_de_notas and item_caneta and game_hour == 7
            assert eval not rw_pausa_musica and show_clock and renpy.showing("bg quarto_manha")
            assert screen "inventory_button"

    testcase cada_motivo:
        parameter mid = ["casa", "medo", "usar", "curiosidade", "gente", "ajudar"]
        run Start()
        pause until screen "say"
        run Jump("rw_portal_candidatura_teste")
        pause until screen "portal_vagas"
        click id "portal_detalhes_saude"
        click id "portal_candidatar"
        # Outra resposta antes: dá para trocar até enviar.
        click id ("portal_motivo_" + ("casa" if mid != "casa" else "ajudar"))
        click id ("portal_motivo_" + mid)
        assert eval motivo_estagio == mid
        assert eval rw_ab_texto("portal_confirmacao", "portal_motivo_frase") == motivo_dados()[2]
        assert eval rw_ab_texto("portal_confirmacao", "portal_motivo_nota") == motivo_dados()[3]
        assert eval not chosen_job
        click id "portal_confirmar"
        advance until eval rw_ab_fala("Teste concluído.")
        assert eval chosen_job == "saude" and motivo_estagio == mid

    testcase portal_pelo_teclado:
        run Start()
        pause until screen "say"
        run Jump("rw_portal_candidatura_teste")
        pause until screen "portal_vagas"
        click id "portal_detalhes_saude"
        # Aberta pelo teclado, a pergunta já começa na primeira resposta.
        move pos (5, 5)
        pause 0.3
        $ renpy.set_focus("portal_vagas", "portal_candidatar")
        keysym "K_RETURN"
        pause until screen "portal_confirmacao"
        keysym "K_RETURN"
        assert eval motivo_estagio == "casa"
        keysym "K_DOWN"
        keysym "K_RETURN"
        assert eval motivo_estagio == "usar"
        keysym "K_ESCAPE"
        assert not screen "portal_confirmacao"
        assert eval not chosen_job
        # A resposta espera quem voltou aos detalhes.
        click id "portal_candidatar"
        assert eval rw_ab_texto("portal_confirmacao", "portal_motivo_frase") == motivo_dados()[2]

    testcase salvar_na_pergunta:
        run Start()
        pause until screen "choice"
        click "Ir direto ao currículo"
        advance until screen "curriculo_inicial"
        click id "curriculo_continuar"
        advance until screen "choice"
        click "Responder depois"
        advance until screen "portal_vagas"
        click id "portal_detalhes_corporativo"
        click id "portal_candidatar"
        click id "portal_motivo_gente"
        run FileSave("rw_abertura", confirm=False)
        click id "portal_motivo_medo"
        run FileLoad("rw_abertura", confirm=False)
        pause until screen "portal_vagas"
        # Carregar volta à lista de vagas, e a pergunta é feita de novo.
        assert not screen "portal_confirmacao"
        assert eval not motivo_estagio and not chosen_job
        run FileDelete("rw_abertura", confirm=False)
        click id "portal_detalhes_corporativo"
        click id "portal_candidatar"
        assert eval not renpy.get_widget("portal_confirmacao", "portal_confirmar", base=True).is_sensitive()
        click id "portal_motivo_gente"
        click id "portal_confirmar"
        advance until eval rw_ab_fala("Você clica em Enviar")
        assert eval chosen_job == "corporativo" and motivo_estagio == "gente"

    testcase salvar_e_voltar_na_cozinha:
        $ persistent.abertura_vista = False
        run Start()
        advance until screen "choice" timeout 20
        click "Desligar o despertador"
        click "Pôr um pé no chão"
        click "Levantar"
        advance until screen "quarto_objetos"
        click id "quarto_pegar"
        advance until screen "choice"
        click "Levantar a lista"
        pause until eval rw_ab_fala("Embaixo está a escala")
        run FileSave("rw_abertura", confirm=False)
        click "Apontar o celular"
        advance until eval rw_ab_fala("Hoje entram três vagas")
        run FileLoad("rw_abertura", confirm=False)
        pause until eval rw_ab_fala("Embaixo está a escala")
        assert screen "geladeira_papeis"
        assert eval rw_ab_presa() and item_celular
        run FileDelete("rw_abertura", confirm=False)
        run Rollback()
        pause until eval rw_ab_fala("A lista de compras está presa")
        assert not screen "geladeira_papeis"
        assert eval rw_ab_presa()
        click "Levantar a lista"
        pause until eval rw_ab_fala("Embaixo está a escala")
        assert screen "geladeira_papeis"

    testcase semana_1_mostra_os_dois_papeis:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter maior = [False, True]
        run Start()
        pause until screen "say"
        $ rw_ab_prefs(maior)
        $ chosen_job = rota
        $ joice_conhecida = False
        run Call("rw_ab_sub", "momentos_da_semana", 1)
        advance until eval rw_ab_fala("A lista de compras ganhou café")
        pause 0.4
        screenshot rw_insp.cap("ab_30_semana_1", maior)
        advance until eval rw_ab_fala("Fim do trecho.")
        assert eval "lista" in momentos_vistos and not rw_ab_presa()
        assert not screen "geladeira_papeis"

    testcase louca_de_hoje:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter (n, papel, resposta) = [(0, "rafa", "Nem dá pra recorrer"), (1, "inicial", "Assumiu por escrito"), (2, "branco", "quem escolhe é a louça")]
        run Start()
        pause until screen "say"
        $ rw_ab_prefs(rota == "startup", rota == "saude")
        $ chosen_job = rota
        $ player_name = "Joana"
        $ motivo_estagio = "usar"
        $ set_time(18, 5)
        run Call("rw_ab_sub", "momentos_da_semana", 2)
        advance until screen "choice"
        pause 0.8
        screenshot rw_insp.cap("ab_40_pia", persistent.texto_maior)
        click "Quando foi a última vez"
        advance until screen "choice"
        pause 0.4
        screenshot rw_insp.cap("ab_41_estagio", persistent.texto_maior)
        click id ("choice_opcao_%d" % n)
        advance until eval rw_ab_fala("Tem uma caneta em cima")
        assert eval papel_louca == "branco"
        pause 0.6
        screenshot rw_insp.cap("ab_42_caneta", persistent.texto_maior)
        click id ("choice_opcao_%d" % n)
        pause until eval rw_ab_fala(resposta)
        assert eval papel_louca == papel
        pause 0.4
        screenshot rw_insp.cap("ab_43_resposta_" + papel, persistent.texto_maior)
        advance
        pause 0.6
        assert eval rw_ab_presa()
        screenshot rw_insp.cap("ab_44_geladeira_" + papel, persistent.texto_maior)
        advance until eval rw_ab_fala("Fim do trecho.")
        assert eval momentos_vistos == ["louca"] and (game_hour, game_minute) == (18, 5) and not rw_ab_presa()
        run Call("rw_ab_sub", "momentos_da_semana", 2)
        advance until eval rw_ab_fala("Fim do trecho.")
        assert eval papel_louca == papel

    testcase voltar_a_fala_troca_o_nome:
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        run Call("rw_ab_sub", "momentos_da_semana", 2)
        advance until screen "choice"
        click "Quando foi a última vez"
        advance until screen "choice"
        click "Cansa"
        advance until screen "choice"
        click "Escrever RAFA"
        pause until eval rw_ab_fala("Nem dá pra recorrer")
        run Rollback()
        pause until screen "choice"
        assert eval papel_louca == "branco"
        assert screen "geladeira_papeis"
        click "Deixar em branco"
        advance until eval rw_ab_fala("Fim do trecho.")
        assert eval papel_louca == "branco" and momentos_vistos == ["louca"]

    testcase inicial_de_qualquer_nome:
        run Start()
        pause until screen "say"
        $ papel_louca = "inicial"
        $ player_name = "élida"
        assert eval louca_nome() == "É."
        $ player_name = "  (7) anos"
        assert eval louca_nome() == "7."
        $ player_name = "???"
        assert eval louca_nome() == "A."
        $ player_name = ""
        assert eval louca_nome() == "A."
        $ papel_louca = None
        assert eval louca_nome() == ""

    testcase folha_volta_na_despedida:
        parameter mid = ["casa", "medo", "usar", "curiosidade", "gente", "ajudar"]
        run Start()
        pause until screen "say"
        $ rw_ab_prefs(mid in ("curiosidade", "gente"))
        # O nome mais longo que o currículo aceita.
        $ player_name = "Maximiliana W. Mendonçaa"
        $ motivo_estagio = mid
        $ chosen_job = {"casa": "startup", "medo": "corporativo"}.get(mid, "saude")
        run Call("rw_ab_sub", "folha_da_candidatura", chosen_job)
        pause until screen "folha_candidatura"
        assert eval rw_ab_texto("folha_candidatura", "folha_nome") == player_name
        assert eval rw_ab_texto("folha_candidatura", "folha_motivo") == motivo_dados()[2]
        pause 0.4
        screenshot rw_insp.cap("ab_50_folha_" + mid, persistent.texto_maior)
        advance
        pause until eval rw_ab_fala(motivo_dados()[4])
        advance until eval rw_ab_fala("Fim do trecho.")
        assert not screen "folha_candidatura"

    testcase epilogo_com_o_papel:
        parameter papel = ["rafa", "inicial", "branco", None]
        parameter ligou = [True, False]
        run Start()
        pause until screen "say"
        $ rw_ab_prefs(papel == "branco")
        $ player_name = "Joana"
        $ chosen_job = {"rafa": "saude", "inicial": "corporativo"}.get(papel, "startup")
        $ motivo_estagio = "medo" if papel else ""
        $ papel_louca = papel
        $ momentos_vistos = ["numero"] if ligou else []
        run Jump("scene_epilogo_conquistas_final")
        # Sem motivo guardado, a despedida segue sem a folha.
        if eval papel:
            advance until screen "choice"
            click "Agradecer e guardar o plano"
            advance until screen "folha_candidatura"
            pause 0.6
            screenshot rw_insp.cap("ab_51_folha_" + chosen_job, persistent.texto_maior)
            advance until eval rw_ab_fala("O papel da geladeira é novo")
            assert screen "geladeira_papeis"
            pause 0.6
            screenshot rw_insp.cap("ab_60_epilogo_" + papel, persistent.texto_maior)
            advance until eval rw_ab_fala("na planilha das contas, março")
            pause 0.5
            screenshot rw_insp.cap("ab_61_marco", persistent.texto_maior)
        else:
            advance until screen "choice"
            click "Agradecer e guardar o plano"
        advance until screen "epilogo_quarto"
        assert eval not rw_ab_presa()
        assert not screen "geladeira_papeis"
        assert not screen "folha_candidatura"
