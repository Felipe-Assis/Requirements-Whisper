# Planos próximos da rota corporativa: artes no lugar, quadro que se enche com a conversa,
# rollback entre planos e volta ao plano aberto no fim da conversa do tempo livre.
testsuite evolucao25d_corp:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    testcase artes_existem:
        # O lint não acusa imagem cujo arquivo falta.
        python:
            rw_corp_faltam = [n for n, d in CENARIO_PLANOS.items() if not renpy.has_image("bg " + n, exact=True)
                              or d.get("meio") and not renpy.loadable(d["meio"])]
            for rw_corp_q in ("co_mentora", "co_legado", "co_dev", "co_qualidade"):
                for rw_corp_e in ("neutral", "thinking", "serious"):
                    for rw_corp_p in ("mesa", "ilha") if rw_corp_q in ("co_legado", "co_qualidade") else ("mesa",):
                        rw_corp_a = "images/characters/%s/%s_%s.png" % (rw_corp_q, rw_corp_p, rw_corp_e)
                        if not renpy.loadable(rw_corp_a) or not renpy.has_image("%s %s_%s" % (rw_corp_q, rw_corp_p, rw_corp_e), exact=True):
                            rw_corp_faltam.append(rw_corp_a)
        assert eval not rw_corp_faltam

    testcase quadro_acompanha_a_conversa:
        $ chosen_job = "corporativo"
        run Jump("co_06_avaliacao")
        advance until "Vamos por partes"
        assert eval renpy.showing("bg compasso_escritorio_telas_tarde") and renpy.showing("cenario_meio")
        advance until "Ela desenha quatro colunas"
        assert eval renpy.get_attributes("quadro_corp") == ("colunas_0",) and not renpy.showing("cenario_meio")
        run Rollback()
        pause until screen "say"
        assert eval not renpy.showing("quadro_corp")
        advance until "Agora é com você. Este aqui"
        assert eval renpy.get_attributes("quadro_corp") == ("colunas_1",)

    testcase tempo_livre_volta_ao_plano_aberto:
        $ chosen_job = "corporativo"
        python:
            im_semana_atual, im_local = 6, "baia"
            set_time(15, 0)
            im_mostrar_local({"poi": "baia"})
        run Call("im_corporativo_s6_conversar_co_mentora")
        advance until screen "choice"
        click "Achei bobeira trocar o nome do teste"
        pause until screen "say" and not screen "choice"
        assert eval renpy.showing("bg compasso_escritorio_quadro_tarde") and cam_ativo
        advance until eval not renpy.showing("bg compasso_escritorio_quadro_tarde")
        pause until screen "say" or eval renpy.showing("bg compasso_escritorio_tarde_ocupado")
        assert eval plano_nome() == "compasso_escritorio_tarde_ocupado"
        assert eval not cam_ativo
