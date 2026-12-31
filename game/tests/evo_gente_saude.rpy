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
        run Jump("scene_3_reuniao_inicial")
        advance until eval "Design e arquitetura" in (_last_say_what or "")
        assert eval renpy.showing("developer_project mesa") and renpy.showing("developer_requirements")
        pause 0.6
        screenshot rw_insp.cap("j19_ciclo")
        advance until eval "Codificação" in (_last_say_what or "")
        assert eval renpy.showing("developer_coding mesa")
        advance until eval "Testes e validação" in (_last_say_what or "")
        assert eval renpy.showing("developer_test mesa")
        advance until eval "Implantação" in (_last_say_what or "")
        assert eval renpy.showing("developer_ai mesa")
        advance until eval "volta a ouvir" in (_last_say_what or "")
        assert eval renpy.showing("developer_requirements")

    testcase sms:
        run Jump("im_saude_s5_estudar_sala_reunioes")
        advance until eval "lembrete por SMS" in (_last_say_what or "")
        assert eval renpy.showing("developer_ai") and not renpy.showing("developer_requirements")
        advance until eval "deixar esse pro lint" in (_last_say_what or "")

    testcase apaga:
        parameter novo = [True, False]
        $ rw_evo_sa.modo(maior=novo, parado=novo)
        run Jump("sa_equipe_apaga")
        advance until screen "choice"
        pause 0.5
        screenshot rw_insp.cap("j19_apaga", novo)
        if novo:
            click "Cadastrar de novo"
            advance until eval "Esse é outro Zero" in (_last_say_what or "")
        else:
            click "Procurar a ficha"
            advance until eval "mesmo número de ficha" in (_last_say_what or "")
        advance until eval "registra a restauração" in (_last_say_what or "")
        assert eval rw_evo_sa.falou("A lista fica vazia")

    testcase avisos:
        parameter cedo = [True, False]
        $ rw_evo_sa.modo(maior=cedo, parado=cedo)
        run Jump("sa_equipe_avisos")
        advance until screen "choice"
        pause 0.5
        screenshot rw_insp.cap("j19_avisos", cedo)
        if cedo:
            click "Avisar na primeira queda"
        else:
            click "Só avisar se a segunda tentativa"
        pause until screen "say"
        assert eval sa_aviso_testes == ("primeira" if cedo else "segunda")
        run FileSave("j19_avisos", confirm=False)
        $ sa_aviso_testes = ""
        run FileLoad("j19_avisos", confirm=False)
        pause until eval bool(sa_aviso_testes)
        run Jump("sa_equipe_retorno")
        advance until eval ("O café esfriou" if cedo else "Na segunda tentativa, passou tudo") in (_last_say_what or "")
        run FileDelete("j19_avisos", confirm=False)
