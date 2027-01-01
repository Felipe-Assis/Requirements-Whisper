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
    def rw_ab_prefs(maior=False, anima=False, so_texto=False):
        persistent.rw_so_texto = so_texto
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

    def rw_ab_foco(tela, wid):
        """O foco do teclado está neste botão?"""
        return renpy.display.focus.get_focused() is renpy.get_widget(tela, wid, base=True)

    # O que é próprio de cada caminho: a marca da escolha, a câmera, o som, a ilustração e a rua vistas.
    # Os dois últimos são sorteados a cada partida.
    RW_AB_SO_DO_CAMINHO = ("abertura_direto", "cam25_", "cg_", "rw_audio", "rw_player", "hud_",
        "cidade_vistos", "rw_movimento_marco", "autosave_partida", "user_id")

    def rw_ab_estado():
        """Tudo o que a partida guarda em valores simples: relógio, itens, contatos, amizades e registros."""
        def simples(v):
            if isinstance(v, (list, tuple, set, frozenset)):
                return all(simples(x) for x in v)
            if isinstance(v, dict):
                return all(simples(x) for par in v.items() for x in par)
            return v is None or isinstance(v, (bool, int, float, str))
        return {n: repr(sorted(v, key=repr) if isinstance(v, (set, frozenset)) else v) for n, v in vars(renpy.store).items()
            if n in renpy.python.store_dicts["store"].ever_been_changed and not n.startswith("_")
            and not n.startswith(RW_AB_SO_DO_CAMINHO) and simples(v)}

    def rw_ab_leitura():
        """O que a leitura em voz diz dos papéis na mão."""
        return renpy.get_screen("geladeira_papeis")._tts_all(False)

    def rw_ab_diferencas(a, b):
        return sorted((n, a.get(n), b.get(n)) for n in set(a) | set(b) if a.get(n) != b.get(n))

    def rw_ab_presa():
        return renpy.showing("geladeira_papel", layer="quarto")

testsuite evo_abertura:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            renpy._rw_ab = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions, ts._test.timeout, persistent.rw_so_texto)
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
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions, ts._test.timeout, persistent.rw_so_texto = renpy._rw_ab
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
        screenshot rw_insp.cap("ab_20_segunda_partida_%s" % n, False)
        click id ("choice_opcao_%d" % n)
        if eval n == 0:
            advance until eval rw_ab_fala("O calor já chegou")
        else:
            advance until screen "curriculo_inicial"
            assert eval item_notebook and item_celular and item_bloco_de_notas and item_caneta and game_hour == 7
            assert eval not rw_pausa_musica and show_clock and renpy.showing("bg quarto_manha")
            assert screen "inventory_button"

    testcase da_mesa_ao_guia:
        # Pedido de quem jogou a 2.0.0: o notebook fica na mesa enquanto se procura vaga, o cartão da Joice
        # não cobre as respostas e o guia não tampa o celular.
        parameter maior = [False, True]
        python:
            persistent.texto_maior = maior
            persistent.vida_movimento = True
            _preferences.transitions = 2
        run Start()
        pause until screen "choice"
        click "Ir direto ao currículo"
        advance until screen "curriculo_inicial"
        click id "curriculo_continuar"
        advance until eval rw_ab_fala("Você puxa a cadeira")
        assert eval renpy.showing("notebook", layer="quarto")
        pause 3.4
        screenshot rw_insp.cap("201_mesa_camera", maior)
        advance until screen "choice"
        assert eval renpy.showing("notebook", layer="quarto")
        pause 1.2
        screenshot rw_insp.cap("201_mesa_menu", maior)
        click "Ouvir a mensagem"
        advance until screen "joice_mensagem_abertura"
        pause 0.8
        screenshot rw_insp.cap("201_joice_cartao", maior)
        advance until screen "choice"
        assert not screen "joice_mensagem_abertura"
        pause 0.8
        screenshot rw_insp.cap("201_joice_respostas", maior)
        click "Mandar um coração"
        advance until screen "portal_vagas"
        pause 0.6
        screenshot rw_insp.cap("201_portal", maior)
        click id "portal_detalhes_startup"
        click id "portal_candidatar"
        click id "portal_motivo_curiosidade"
        click id "portal_confirmar"
        advance until screen "convite_resposta"
        click id "convite_continuar"
        advance until screen "tutorial_passo"
        assert eval not renpy.showing("notebook", layer="quarto")
        click id "tutorial_proximo"
        click id "tutorial_proximo"
        assert screen "celular_inicio"
        pause 0.5
        screenshot rw_insp.cap("201_guia_celular", maior)
        click id "tutorial_proximo"
        click id "tutorial_proximo"
        pause 0.5
        screenshot rw_insp.cap("201_guia_notebook", maior)

    testcase os_dois_caminhos_chegam_iguais:
        run Start()
        pause until screen "choice"
        click "Ir direto ao currículo"
        advance until screen "curriculo_inicial"
        $ renpy._rw_ab_atalho = rw_ab_estado()
        run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "choice"
        click "Ver a manhã"
        advance until screen "choice"
        click "Desligar o despertador"
        click "Pôr um pé no chão"
        click "Levantar"
        advance until screen "quarto_objetos"
        click id "quarto_pegar"
        advance until screen "choice"
        click "Levantar a lista"
        click "Apontar o celular"
        advance until screen "quarto_objetos"
        click id "quarto_pegar"
        advance until screen "curriculo_inicial"
        assert eval (game_hour, game_minute) == (7, 23) and item_notebook and item_celular and item_bloco_de_notas and item_caneta
        # O estado comparado tem de incluir o que importa, e não pode sobrar diferença.
        assert eval {"game_hour", "game_minute", "item_celular"} <= set(renpy._rw_ab_atalho)
        python hide:
            sobra = rw_ab_diferencas(renpy._rw_ab_atalho, rw_ab_estado())
            assert not sobra, sobra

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
        # E o envio também sai só com as teclas.
        move pos (5, 5)
        pause 0.3
        $ renpy.set_focus("portal_confirmacao", "portal_motivo_usar")
        keysym "K_DOWN"
        keysym "K_DOWN"
        keysym "K_RIGHT"
        assert eval rw_ab_foco("portal_confirmacao", "portal_confirmar")
        assert eval not chosen_job
        keysym "K_RETURN"
        advance until eval rw_ab_fala("Teste concluído.")
        assert eval chosen_job == "saude" and motivo_estagio == "usar" and not portal_rascunho

    testcase salvar_na_pergunta:
        parameter fim = ["enviar", "voltar"]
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
        # Outra vaga e outro motivo por cima: quem manda é o que foi salvo.
        click id "portal_confirm_voltar"
        click id "portal_detalhe_voltar"
        click id "portal_detalhes_saude"
        click id "portal_candidatar"
        click id "portal_motivo_medo"
        run FileLoad("rw_abertura", confirm=False)
        pause until screen "portal_confirmacao"
        move pos (5, 5)
        pause 0.5
        assert eval renpy.get_screen("portal_confirmacao").scope["rota"] == "corporativo"
        assert eval motivo_estagio == "gente" and not chosen_job
        assert eval rw_ab_texto("portal_confirmacao", "portal_motivo_frase") == motivo_dados()[2]
        assert eval renpy.get_widget("portal_confirmacao", "portal_confirmar", base=True).is_sensitive()
        screenshot rw_insp.cap("ab_17_rascunho_carregado", False)
        if eval fim == "voltar":
            # Esc fecha só a confirmação e deixa nos detalhes da mesma vaga.
            keysym "K_ESCAPE"
            pause 0.3
            assert not screen "portal_confirmacao"
            assert eval rw_ab_cabe("portal_vagas", "portal_candidatar", "portal_detalhe_voltar")
            assert eval renpy.get_screen("portal_vagas").scope["escolhida"] == "corporativo"
            assert eval not chosen_job and not portal_rascunho and motivo_estagio == "gente"
            # Fechada, a confirmação não volta sozinha ao carregar de novo.
            run FileSave("rw_abertura", confirm=False)
            run FileLoad("rw_abertura", confirm=False)
            pause until screen "portal_vagas"
            pause 0.3
            assert not screen "portal_confirmacao"
            assert eval not chosen_job and motivo_estagio == "gente"
            click id "portal_detalhes_corporativo"
            $ renpy.set_focus("portal_vagas", "portal_candidatar")
            keysym "K_RETURN"
            pause until screen "portal_confirmacao"
        run FileDelete("rw_abertura", confirm=False)
        $ renpy.set_focus("portal_confirmacao", "portal_motivo_gente")
        keysym "K_DOWN"
        assert eval not chosen_job
        keysym "K_RIGHT"
        assert eval rw_ab_foco("portal_confirmacao", "portal_confirmar")
        keysym "K_RETURN"
        advance until eval rw_ab_fala("Você clica em Enviar")
        assert eval chosen_job == "corporativo" and motivo_estagio == "gente" and not portal_rascunho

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
        screenshot rw_insp.cap("ab_30_semana_1_%s" % rota, maior)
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
        screenshot rw_insp.cap("ab_40_pia_%s_%s" % (rota, papel), persistent.texto_maior)
        click "Quando foi a última vez"
        advance until screen "choice"
        pause 0.4
        screenshot rw_insp.cap("ab_41_estagio_%s_%s" % (rota, papel), persistent.texto_maior)
        click id ("choice_opcao_%d" % n)
        advance until eval rw_ab_fala("Tem uma caneta em cima")
        assert eval papel_louca == "branco"
        pause 0.6
        screenshot rw_insp.cap("ab_42_caneta_%s_%s" % (rota, papel), persistent.texto_maior)
        click id ("choice_opcao_%d" % n)
        pause until eval rw_ab_fala(resposta)
        assert eval papel_louca == papel
        pause 0.4
        screenshot rw_insp.cap("ab_43_resposta_%s_%s" % (rota, papel), persistent.texto_maior)
        advance
        pause 0.6
        assert eval rw_ab_presa()
        screenshot rw_insp.cap("ab_44_geladeira_%s_%s" % (rota, papel), persistent.texto_maior)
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

    testcase salvar_a_resposta_da_louca:
        parameter (n, papel) = [(0, "rafa"), (1, "inicial"), (2, "branco")]
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"
        $ player_name = "Joana"
        run Call("rw_ab_sub", "momentos_da_semana", 2)
        advance until screen "choice"
        click "Quando foi a última vez"
        advance until screen "choice"
        click "Cansa"
        advance until screen "choice"
        click id ("choice_opcao_%d" % n)
        pause until eval papel_louca == papel and not renpy.get_screen("choice")
        pause 0.3
        run FileSave("rw_abertura", confirm=False)
        advance until eval rw_ab_fala("Fim do trecho.")
        # Outra partida no meio: carregar tem de trazer a cozinha e a resposta de volta.
        $ papel_louca = None
        run FileLoad("rw_abertura", confirm=False)
        pause until screen "geladeira_papeis"
        assert eval papel_louca == papel and rw_ab_presa()
        assert eval not show_clock
        run FileDelete("rw_abertura", confirm=False)
        advance until eval rw_ab_fala("Fim do trecho.")
        assert eval papel_louca == papel and momentos_vistos == ["louca"] and show_clock
        assert eval not rw_ab_presa()

    testcase nome_so_com_simbolo:
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        $ player_name = "???"
        run Call("rw_ab_sub", "momentos_da_semana", 2)
        advance until screen "choice"
        click "Quando foi a última vez"
        advance until screen "choice"
        click "Cansa"
        advance until screen "choice"
        pause 0.4
        screenshot rw_insp.cap("ab_45_nome_sem_letra", False)
        # Sem nome no papel, o código está livre e a leitura manda apontar.
        assert eval "Aponte o celular" in rw_ab_leitura()
        click "Escrever a letra A"
        pause until eval papel_louca == "inicial"
        pause 0.3
        assert eval louca_nome() == "A."
        # Com o nome por cima, a leitura diz isso e não manda mais apontar.
        assert eval "por cima do QR code: A." in rw_ab_leitura() and "Aponte" not in rw_ab_leitura()

    testcase inicial_de_qualquer_nome:
        run Start()
        pause until screen "say"
        $ papel_louca = "inicial"
        $ player_name = "élida"
        assert eval louca_nome() == "É." and louca_opcao_inicial() == __("Escrever a sua inicial")
        # O mesmo nome com o acento separado da letra.
        $ player_name = "E\u0301lida"
        assert eval louca_nome() == "É."
        $ player_name = "  (7) anos"
        assert eval louca_nome() == "7."
        $ player_name = "📘"
        assert eval louca_nome() == "A." and "A" in louca_opcao_inicial() and louca_opcao_inicial() != __("Escrever a sua inicial")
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
        parameter (papel, ligou) = [("rafa", True), ("inicial", False), ("branco", True), (None, True), (None, False)]
        # A hora em que cada rota termina sem extras.
        parameter (rota, hora) = [("saude", (14, 0)), ("corporativo", (19, 10)), ("startup", (22, 0))]
        run Start()
        pause until screen "say"
        $ rw_ab_prefs(papel == "branco")
        $ player_name = "Joana"
        $ chosen_job = rota
        $ set_time(*hora)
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
            screenshot rw_insp.cap("ab_60_epilogo_%s_%s" % (rota, papel), persistent.texto_maior)
            if eval hora == (22, 0):
                # A rota acabou mais tarde que o quarto: sem relógio, a noite não volta no tempo.
                assert eval not show_clock and (game_hour, game_minute) == (22, 0)
            else:
                assert eval show_clock and (game_hour, game_minute) == (20, 40) and time_period() == "noite"
            advance until eval rw_ab_fala("na planilha das contas, março")
            pause 0.5
            screenshot rw_insp.cap("ab_61_marco_%s_%s_%s" % (rota, papel, ligou), persistent.texto_maior)
        else:
            advance until screen "choice"
            click "Agradecer e guardar o plano"
        advance until screen "epilogo_quarto"
        assert eval show_clock and (game_hour, game_minute) == (21, 30)
        assert eval not rw_ab_presa()
        assert not screen "geladeira_papeis"
        assert not screen "folha_candidatura"

    # "Só o texto" tira a caixa: as mesmas cenas, para olhar a leitura sobre o cenário.
    testcase so_o_texto:
        parameter maior = [False, True]
        $ rw_ab_prefs(maior, False, True)
        run Start()
        pause until screen "choice"
        click "Ver a manhã"
        pause until eval rw_ab_fala("O calor já chegou")
        pause 0.6
        screenshot rw_insp.cap("st_01_mar", maior)
        advance until eval rw_ab_fala("A padaria já entregou")
        pause 0.6
        screenshot rw_insp.cap("st_02_rua", maior)
        advance until screen "choice"
        pause 0.4
        screenshot rw_insp.cap("st_03_alarme", maior)
        click "Desligar o despertador"
        pause until eval rw_ab_fala("Você pediu pra eu te acordar")
        pause 0.4
        screenshot rw_insp.cap("st_04_porta", maior)
        click "Pôr um pé no chão"
        click "Levantar"
        advance until screen "quarto_objetos"
        click id "quarto_pegar"
        advance until screen "choice"
        pause 0.4
        screenshot rw_insp.cap("st_05_geladeira", maior)
        click "Levantar a lista"
        pause until eval rw_ab_fala("Embaixo está a escala")
        pause 0.4
        screenshot rw_insp.cap("st_06_escala", maior)
        click "Apontar o celular"
        pause until eval rw_ab_fala("Funciona. Só que")
        pause 0.4
        screenshot rw_insp.cap("st_07_aplicativo", maior)
        advance until eval rw_ab_fala("Usei o restinho do pó")
        pause 0.4
        screenshot rw_insp.cap("st_08_rafa", maior)
        advance until eval rw_ab_fala("Do lado fica a planilha")
        pause 0.4
        screenshot rw_insp.cap("st_09_planilha", maior)
        advance until eval rw_ab_fala("Hoje entram três vagas")
        pause 0.4
        screenshot rw_insp.cap("st_10_quarto", maior)

    testcase so_o_texto_nas_voltas:
        parameter maior = [False, True]
        run Start()
        pause until screen "say"
        $ rw_ab_prefs(maior, False, True)
        $ chosen_job = "startup" if maior else "saude"
        $ player_name = "Joana"
        $ joice_conhecida = False
        $ motivo_estagio = "gente"
        run Call("rw_ab_sub", "momentos_da_semana", 1)
        advance until eval rw_ab_fala("A lista de compras ganhou café")
        pause 0.4
        screenshot rw_insp.cap("st_20_semana_1", maior)
        advance until eval rw_ab_fala("Fim do trecho.")
        run Call("rw_ab_sub", "momentos_da_semana", 2)
        advance until screen "choice"
        pause 0.4
        screenshot rw_insp.cap("st_21_pia", maior)
        click "Quando foi a última vez"
        advance until screen "choice"
        click "Cansa"
        advance until screen "choice"
        pause 0.4
        screenshot rw_insp.cap("st_22_caneta", maior)
        click "Escrever RAFA"
        pause until eval rw_ab_fala("Nem dá pra recorrer")
        pause 0.4
        screenshot rw_insp.cap("st_23_resposta", maior)
        advance until eval rw_ab_fala("Fim do trecho.")
        run Jump("scene_epilogo_conquistas_final")
        advance until screen "choice"
        click "Agradecer e guardar o plano"
        advance until screen "folha_candidatura"
        pause 0.4
        screenshot rw_insp.cap("st_24_folha", maior)
        advance until eval rw_ab_fala("O papel da geladeira é novo")
        pause 0.4
        screenshot rw_insp.cap("st_25_epilogo", maior)
        advance until eval rw_ab_fala("na planilha das contas, março")
        pause 0.4
        screenshot rw_insp.cap("st_26_marco", maior)
