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
        assert eval [m["id"] for m in conversa_mensagens("npc_roommate") if m["foto"]] == ["chega:st_sabado", "st_sabado:danilo"]
        # A transcrição está à vista, e o som existe de verdade.
        assert eval all(renpy.loadable(m["audio"]) and m["texto"].startswith("Áudio: ") for m in conversa_mensagens("npc_roommate") if m["audio"])
        $ rw_novas = conversa_nao_lidas("npc_roommate")
        assert eval rw_novas == 4 and recados_da_semana() == [("npc_roommate", "chega:st_sabado")]
        if eval aceita:
            click "Abrir a foto."
            pause until screen "st_sabado_papo"
            assert eval conversa_nao_lidas("npc_roommate") == 0
            click id "st_sabado_guardar"
        else:
            click "Ver depois."
            assert eval conversa_nao_lidas("npc_roommate") == 4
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
        # Quem disse sim no domingo acha a Copa no celular na semana 5, também depois de carregar.
        $ im_semana_atual = 5
        run FileSave("rw_j03_copa", confirm=False)
        run FileLoad("rw_j03_copa", confirm=False)
        pause until "fim do sábado"
        $ renpy.unlink_save("rw_j03_copa")
        assert eval ("copa" in rw_apps("celular", "startup", 5)) == aceita
        assert eval (_favor_etapa_regra(favor_alvo("copa_aterro:conferir"), 5) is None) == aceita

    # A semana comporta três conversas. Sem lugar, a foto não chega e o domingo conta do mesmo jeito.
    testcase semana_cheia_sem_foto:
        $ im_semana_atual = 4
        python hide:
            for cid in ("joice", "st_estudante", "st_ceo"):
                conversa_entregar(cid, "chega:rw_cheia", cid, "Oi")
        run Jump("rw_sabado_entrada")
        advance until screen "st_sabado_escolher"
        click id "st_sabado_casa"
        advance until screen "choice"
        assert eval not conversa_mensagens("npc_roommate")
        click "Deixar a troca de contato para outra ocasião"
        advance until screen "choice"
        click "Que bom! Me conta como foi."

    # Joice e Bia já escreveram: o recado comum espera, a foto chega. Só com Bia, ela chega e sobra um lugar.
    testcase lugar_guardado_para_a_foto:
        parameter joice_escreveu = [True, False]
        $ rw_msg.preparar("startup", 4)
        $ im_semana_atual = 4
        $ conversa_entregar("st_estudante", "chega:rw_quarta", "st_estudante", "Oi")
        if eval joice_escreveu:
            $ conversa_entregar("joice", "chega:rw_quarta", "joice", "Oi")
        assert eval recados_reservas() == {"sabado": "npc_roommate"}
        if eval joice_escreveu:
            assert eval recado_proximo() is None and not recados_cabe() and recados_cabe("sabado", de="npc_roommate")
        run Jump("rw_sabado_entrada")
        advance until screen "st_sabado_escolher"
        click id "st_sabado_casa"
        advance until screen "choice"
        assert eval ("npc_roommate", "chega:st_sabado") in recados_da_semana() and recados_reservas() == {}
        assert eval len(recados_da_semana()) == (3 if joice_escreveu else 2) and recados_cabe() != joice_escreveu
        assert eval (recado_proximo() is None) == joice_escreveu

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

    # Quem sai antes da comida não cozinhou, não gasta energia e não avança o favor.
    testcase sair_da_cozinha_nao_conta_como_cozinhar:
        run Jump("rw_sabado_entrada")
        advance until screen "st_sabado_escolher"
        click id "st_sabado_guto"
        click id "st_sabado_ir"
        $ rw_energia = (energia_diaria, energia_semana)
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        pause 0.2
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        pause 0.2
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        pause 0.2
        advance until screen "favor_folha"
        keysym "K_ESCAPE"
        pause 0.2
        advance until screen "favor_folha"
        keysym "K_ESCAPE"
        advance until "isso aí não é arroz" or "se o botão disser que tem vaga"
        assert eval not st_sabado["ficou"] and "preparar" not in favor_estado("jantar")["etapas"]
        assert eval (energia_diaria, energia_semana) == rw_energia
        assert eval "saiu antes" in st_sabado_documentos()[0]["corpo"] and "Cozinhou" not in st_sabado_documentos()[0]["corpo"]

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
        advance until "se o botão disser que tem vaga"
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
