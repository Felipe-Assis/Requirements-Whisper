testsuite evo_gente_saude:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ rw_evo_sa.modo()
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"

    after testcase:
        $ rw_evo_sa.modo()

    testcase ciclo:
        $ set_time(14, 0)
        run Jump("scene_3_reuniao_inicial")
        advance until eval "Design e arquitetura" in (_last_say_what or "")
        assert eval renpy.showing("developer_project mesa") and renpy.showing("developer_requirements")
        pause 0.6
        screenshot rw_insp.cap("j19_ciclo")
        advance until eval "Codificação" in (_last_say_what or "")
        assert eval renpy.showing("developer_coding mesa")
        pause 0.6
        screenshot rw_insp.cap("j19_codigo")
        advance until eval "Testes e validação" in (_last_say_what or "")
        assert eval renpy.showing("developer_test mesa")
        pause 0.6
        screenshot rw_insp.cap("j19_testes")
        advance until eval "Implantação" in (_last_say_what or "")
        assert eval renpy.showing("developer_ai mesa")
        pause 0.6
        screenshot rw_insp.cap("j19_implantacao")
        advance until eval "volta a ouvir" in (_last_say_what or "")
        assert eval _last_say_who == "developer_requirements" and renpy.showing("developer_requirements")

    testcase riscos:
        $ set_time(10, 0)
        run Jump("_pl_s16_plano")
        advance until screen "planejamento_quadro"
        click id "planejamento_item_0"
        pause until eval planejamento_sel == [0]
        click id "planejamento_item_1"
        pause until eval planejamento_sel == [0, 1]
        click id "planejamento_conferir"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        click id "planejamento_concluir"
        advance until "Criar um documento de riscos"
        click "Criar um documento de riscos"
        advance until eval "Cada um anota o risco" in (_last_say_what or "")
        assert eval flag_risco == "documento" and _last_say_who == "developer_project"
        assert eval renpy.showing("developer_project") and not disponivel_developer_project
        screenshot rw_insp.cap("j19_riscos")

    testcase sms:
        $ set_time(16, 0)
        run Jump("im_saude_s5_estudar_sala_reunioes")
        advance until eval "lembrete por SMS" in (_last_say_what or "")
        assert eval renpy.showing("developer_ai") and not renpy.showing("developer_requirements")
        screenshot rw_insp.cap("j19_sms")
        advance until eval "deixar esse pro lint" in (_last_say_what or "")

    testcase apaga:
        parameter novo = [True, False]
        $ set_time(11, 0)
        $ rw_evo_sa.modo(maior=novo, parado=novo)
        run Jump("sa_equipe_apaga")
        advance until screen "choice"
        pause 0.5
        screenshot rw_insp.cap("j19_apaga", novo)
        if eval novo:
            click "Cadastrar de novo"
            advance until eval "Esse é outro Zero" in (_last_say_what or "")
        else:
            click "Procurar a ficha"
            advance until eval "mesmo número de ficha" in (_last_say_what or "")
        advance until eval "registra a restauração" in (_last_say_what or "")
        assert eval rw_evo_sa.falou("A lista fica vazia")

    testcase avisos:
        parameter cedo = [True, False]
        $ set_time(15, 40)
        $ rw_evo_sa.modo(maior=cedo, parado=cedo)
        run Jump("sa_equipe_avisos")
        advance until screen "choice"
        pause 0.5
        screenshot rw_insp.cap("j19_avisos", cedo)
        if eval cedo:
            click "Avisar na primeira queda"
        else:
            click "Só avisar se a segunda tentativa"
        pause until screen "say"
        assert eval sa_aviso_testes == ("primeira" if cedo else "segunda")
        run FileSave("j19_avisos", confirm=False)
        $ sa_aviso_testes = ""
        run FileLoad("j19_avisos", confirm=False)
        pause until eval bool(sa_aviso_testes)
        run Jump("scene_20_deploy_final")
        advance until screen "choice"
        click "Sim, revisamos e está no Wiki da equipe."
        advance until screen "choice"
        click "Sim, cobertura acima de 85% e sem falhas."
        advance until screen "choice"
        click "Sim, já salvei o backup em nuvem e local."
        advance until eval "quem quer café" in (_last_say_what or "")
        advance until eval "Eu quero!" in (_last_say_what or "")
        advance until eval ("O celular vibra" if cedo else "O café já está pela metade") in (_last_say_what or "")
        screenshot rw_insp.cap("j19_cafe", cedo)
        advance until eval ("O café esfriou" if cedo else "Na segunda tentativa, passou tudo") in (_last_say_what or "")
        advance until eval "No café, vocês lembram" in (_last_say_what or "")
        run FileDelete("j19_avisos", confirm=False)

    testcase geladeira:
        $ chosen_job = "startup"
        $ NOME_NPC_ROOMMATE = "Rafael"
        $ st_sabado = dict(escolha="guto", ficou=True, contou=())
        assert eval "Guto, Lia e Rafael" in st_sabado_documentos()[0]["corpo"]
        assert eval renpy.substitute(ST_CASA_RECIBOS["ME-01"]) == "Rafael pagou"
        run Call("rw_ab_sub", "momentos_da_semana", 2)
        advance until screen "choice"
        click "Quando foi a última vez"
        advance until screen "choice"
        click "Cansa"
        advance until screen "choice"
        click "Escrever RAFAEL"
        pause until eval louca_nome() == "RAFAEL" and not renpy.get_screen("choice")
        pause 0.5
        screenshot rw_insp.cap("j19_escala")
        advance until eval rw_ab_fala("A lista de compras vai para o lado")
        assert eval rw_ab_presa()
        pause 0.5
        screenshot rw_insp.cap("j19_porta")
        run Jump("papel_no_epilogo")
        advance until eval rw_ab_fala("O papel da geladeira é novo")
        assert screen "geladeira_papeis"
        pause 0.5
        screenshot rw_insp.cap("j19_epilogo")

    testcase nome:
        parameter caso = [("saude", "Fael"), ("startup", "Rafael"), ("corporativo", "Rafa")]
        $ chosen_job, apelido = caso
        $ set_time(20, 30)
        $ rw_evo_sa.modo(maior=chosen_job == "startup", parado=chosen_job == "startup")
        assert eval NOME_NPC_ROOMMATE == im_nome("npc_roommate") == "Rafa"
        run Jump("j19_cozinha")
        advance until screen "choice"
        pause 0.4
        screenshot rw_insp.cap("j19_nome_" + chosen_job)
        click expression apelido
        pause until eval renpy.get_widget("say", "who") is not None
        pause 0.5
        screenshot rw_insp.cap("j19_fala_" + chosen_job)
        assert eval renpy.get_screen("say").scope["who"] == apelido
        assert eval renpy.substitute(_last_say_what).startswith(apelido)
        if eval chosen_job == "saude":
            run Rollback()
            pause until screen "choice"
            assert eval im_nome("npc_roommate") == "Rafa"
            click "Fael"
            pause until screen "say"
        advance until screen "choice"
        click expression ("Trocar contato com " + apelido)
        pause until screen "say"
        assert eval contato_npc_roommate and "npc_roommate" in chat_contatos_ordem()
        run FileSave("j19_nome", confirm=False)
        $ NOME_NPC_ROOMMATE = "Outro"
        run FileLoad("j19_nome", confirm=False)
        pause until eval NOME_NPC_ROOMMATE == apelido
        assert eval im_nome("npc_roommate") == papo_nome("npc_roommate") == AMIGOS_DATA["npc_roommate"]["name"] == apelido
        run FileDelete("j19_nome", confirm=False)
        run Jump("rw_contatos_completos_fluxo")
        advance until screen "contacts_screen"
        pause 0.6
        assert eval apelido in renpy.get_widget("contacts_screen", "contato_npc_roommate")._tts_all(False)
        screenshot rw_insp.cap("j19_contato_" + chosen_job)

label j19_cozinha:
    scene bg cozinha_noite_mesa
    if chosen_job == "startup":
        show npc_roommate retorno_positive at sa_lugar(right_zoom)
    else:
        show npc_roommate mesa at cozinha_mesa_rafa
    call escolher_nome_rafael from _j19_nome
    if chosen_job == "saude":
        jump _s4_nome_rafael
    if chosen_job == "startup":
        jump _st03_nome_rafael
    jump _co03_nome_rafael
