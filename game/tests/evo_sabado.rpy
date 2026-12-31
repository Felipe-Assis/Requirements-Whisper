# J03: dois convites no mesmo sábado. As capturas ficam em evo_sabado_capturas, desligada.
label rw_sabado_entrada:
    $ set_time(21, 30)
    call st_sabado_semana4
    "fim do sábado"
    return

testsuite evo_sabado:
    before testcase:
        $ rw_startup.limpar()
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"

    after testcase:
        $ rw_startup.limpar()

    # Quem fica em casa ouve os dois lados e não entra em nenhum favor sem dizer sim.
    testcase em_casa_os_dois_contam:
        parameter aceita = [True, False]
        run Jump("rw_sabado_entrada")
        advance until screen "st_sabado_escolher"
        assert eval renpy.get_widget("st_sabado_escolher", "st_sabado_ir").style.prefix.startswith("insensitive")
        click id "st_sabado_casa"
        advance until screen "choice"
        assert eval not favores_aceitos
        assert eval [m["id"] for m in conversa_mensagens("npc_roommate") if m["foto"]] == ["st_sabado_guto", "st_sabado_danilo"]
        click "Abrir a foto."
        pause until screen "st_sabado_papo"
        click id "st_sabado_guardar"
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until screen "choice"
        click "Que bom! Me conta como foi."
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until screen "choice"
        if eval aceita:
            click "Conta comigo na semana que vem."
        else:
            click "Não sei se vou conseguir."
        advance until "fim do sábado"
        assert eval st_sabado["contou"] == ("guto", "danilo")
        assert eval favor_aceito("copa_aterro") == aceita
        assert eval ("combinar" in favor_estado("copa_aterro")["etapas"]) == aceita
        assert eval not favor_aceito("jantar")
        assert eval im_semana_atual == 0

    # Quem vai vive a cena inteira do favor; só o outro lado volta para contar.
    testcase no_aterro_o_guto_conta:
        run Jump("rw_sabado_entrada")
        advance until screen "st_sabado_escolher"
        click id "st_sabado_danilo"
        click id "st_sabado_ir"
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until "É só uma página pra ninguém ter que adivinhar"
        assert eval favor_aceito("copa_aterro") and st_sabado_faltou() == ["guto"]

    testcase na_cozinha_o_danilo_conta:
        run Jump("rw_sabado_entrada")
        advance until screen "st_sabado_escolher"
        click id "st_sabado_guto"
        click id "st_sabado_ir"
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until "Agora são sete!"
        assert eval favor_aceito("jantar") and st_sabado_faltou() == ["danilo"]

    # Com um convite só, ou com encontro marcado, a semana segue como sempre.
    testcase sem_os_dois_convites_nada_muda:
        $ favor_iniciar("jantar")
        $ favor_retornar("jantar", "preparar")
        run Jump("rw_sabado_entrada")
        advance until "fim do sábado"
        assert eval st_sabado is None and not st_sabado_documentos()

    testcase salvar_na_escolha_e_voltar:
        run Jump("rw_sabado_entrada")
        advance until screen "st_sabado_escolher"
        run FileSave("rw_j03", confirm=False)
        click id "st_sabado_casa"
        pause until screen "say"
        assert eval st_sabado["escolha"] == "casa"
        run FileLoad("rw_j03", confirm=False)
        pause until screen "st_sabado_escolher"
        assert eval st_sabado is None
        $ renpy.unlink_save("rw_j03")
        click id "st_sabado_casa"
        pause until screen "say"
        run Rollback()
        pause until screen "st_sabado_escolher"
        assert eval st_sabado is None

testsuite evo_sabado_capturas:
    enabled False

    before testcase:
        $ rw_startup.limpar()
        $ renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"

    after testcase:
        $ rw_startup.limpar()

    testcase j03:
        parameter (modo, maior, so_texto) = [("caixa", False, False), ("maior", True, False), ("texto", False, True)]
        $ rw_startup.limpar(maior=maior, movimento=False, so_texto=so_texto)
        run Jump("rw_sabado_entrada")
        advance until "Rafa bate na porta aberta"
        pause 0.6
        screenshot rw_startup.cap("j03_rafa_" + modo)
        advance until screen "st_sabado_escolher"
        click id "st_sabado_guto"
        pause 0.4
        screenshot rw_startup.cap("j03_agenda_" + modo)
        click id "st_sabado_casa"
        advance until "isso aí não é arroz"
        pause 0.8
        screenshot rw_startup.cap("j03_corte_cozinha_" + modo)
        advance until "Botão que promete vaga sem ter vaga"
        pause 0.8
        screenshot rw_startup.cap("j03_corte_aterro_" + modo)
        advance until screen "choice"
        click "Abrir a foto."
        pause until screen "st_sabado_papo"
        pause 0.6
        screenshot rw_startup.cap("j03_foto_" + modo)
        click id "st_sabado_guardar"
        advance until "A Lia salvou o arroz ontem"
        pause 0.8
        screenshot rw_startup.cap("j03_guto_" + modo)
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until screen "choice"
        click "Que bom! Me conta como foi."
        advance until "Tu mora com o Rafa"
        pause 0.8
        screenshot rw_startup.cap("j03_danilo_" + modo)
