label rw_vida_coworking:
    $ renpy.scene()
    $ renpy.show("bg startup_coworking_" + rw_vida_luz)
    $ localidades_conteudo_mostrar("coworking", rw_vida_etapa)
    "Material de trabalho visível na tela do notebook."
    $ localidades_conteudo_limpar()
    "Material retirado."
    return

label rw_vida_cinema:
    $ renpy.show("bg favor_cine_sala_acesa" + ("_publico" if rw_vida_publico else ""))
    "Antes da projeção."
    call cinema_curta(publico=rw_vida_publico)
    "Sessão encerrada."
    return

label rw_vida_festa:
    scene bg escritorio_interior_festa
    show developer_security serious at center_zoom
    developer_security "Pessoal, por que está tudo tão quieto por aqui...?"
    $ cg_mostrar("s4")
    "Surpresa em enquadramento complementar."
    $ cg_retirar()
    show developer_ai positive at left_zoom_2
    show developer_test enthusiastic at right_zoom
    show developer_quality positive at right_zoom2
    show developer_coding positive at left_zoom
    "Retorno à sala decorada."
    return

testsuite cenarios_vida:
    enabled False
    setup:
        $ _test.timeout = 20
    teardown:
        $ _test.timeout = 5
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0
        $ hud_avisos_limpar()

    testcase homografia_nos_quatro_cantos:
        python hide:
            h0, h1, h2 = coworking_projecao(COWORKING_TELA_QUAD)
            rw_vida_uv = []
            for x, y in COWORKING_TELA_QUAD:
                p = (x / 1536.0, (y - 80.0) / 864.0, 1)
                d = h2[0]*p[0] + h2[1]*p[1] + h2[2]
                rw_vida_uv.append(((h0[0]*p[0] + h0[1]*p[1] + h0[2])/d,
                                   (h1[0]*p[0] + h1[1]*p[1] + h1[2])/d))
            erro = 0
            for uv, alvo in zip(rw_vida_uv, ((0,0),(1,0),(1,1),(0,1))):
                erro = max(erro, abs(uv[0]-alvo[0]), abs(uv[1]-alvo[1]))
            renpy.store.rw_vida_erro = erro
        assert eval rw_vida_erro < 0.000001

    testcase material_na_tela:
        parameter etapa = ["metricas", "kanban", "lancamento", "demonstracao"]
        parameter luz = ["manha", "tarde", "noite"]
        $ chosen_job = "startup"
        $ planejamentos = {"st_plano": {"selecionados": [0, 1]}}
        $ st_gastos_iniciar()
        $ projeto_publicar("startup")
        $ rw_vida_etapa, rw_vida_luz = etapa, luz
        run Jump("rw_vida_coworking")
        advance until "Material de trabalho"
        assert eval renpy.showing("coworking_conteudo")
        keysym "K_h"
        pause 0.3
        screenshot rw_insp.cap("tela_" + etapa + "_" + luz)
        keysym "K_h"
        advance until "Material retirado"
        assert eval not renpy.showing("coworking_conteudo")

    testcase publico_persiste_entre_luzes:
        parameter publico = [False, True]
        $ rw_vida_publico = publico
        $ persistent.texto_maior = True
        run Jump("rw_vida_cinema")
        advance until "Antes da projeção"
        screenshot rw_insp.cap("cinema_acesa_publico_" + str(publico))
        advance until screen "cinema_quadro"
        assert eval renpy.get_attributes("bg") == ("favor_cine_sala_projecao" + ("_publico" if publico else ""),)
        screenshot rw_insp.cap("cinema_projecao_publico_" + str(publico))
        click "Próximo quadro"
        click "Próximo quadro"
        click "Próximo quadro"
        click "Próximo quadro"
        advance until "A tela escurece"
        assert eval renpy.get_attributes("bg") == ("favor_cine_sala_escura" + ("_publico" if publico else ""),)
        screenshot rw_insp.cap("cinema_blackout_publico_" + str(publico))
        advance until "Sessão encerrada"
        assert eval renpy.get_attributes("bg") == ("favor_cine_sala_acesa" + ("_publico" if publico else ""),)

    testcase tela_salva_e_oculta_pela_cg:
        $ rw_vida_etapa, rw_vida_luz = "lancamento", "manha"
        run Jump("rw_vida_coworking")
        advance until "Material de trabalho"
        run FileSave("rw_tela", page="cenarios", confirm=False)
        advance until "Material retirado"
        assert eval not renpy.showing("coworking_conteudo")
        run FileLoad("rw_tela", page="cenarios", confirm=False)
        pause until "Material de trabalho"
        assert eval renpy.showing("coworking_conteudo")

        $ cg_mostrar("s1")
        pause 0.4
        screenshot rw_insp.cap("tela_oculta_por_s1")
        assert eval cg_ativa == "s1"
        $ cg_retirar(animar=False)
        assert eval renpy.showing("coworking_conteudo")
        advance until "Material retirado"
        run Rollback()
        pause until "Material de trabalho"
        assert eval renpy.showing("coworking_conteudo")

    testcase festa_antes_cg_e_retorno:
        $ persistent.texto_maior = True
        run Jump("rw_vida_festa")
        advance until "Pessoal, por que"
        screenshot rw_insp.cap("festa_antes_s4")
        advance until "Surpresa em enquadramento"
        assert eval cg_ativa == "s4"
        screenshot rw_insp.cap("festa_s4")
        advance until "Retorno à sala decorada"
        assert eval cg_ativa is None
        screenshot rw_insp.cap("festa_depois_s4")

    testcase cartaz_no_foyer:
        parameter formato = ["curta", "roda", "comentada"]
        parameter noite = [False, True]
        $ rw_cl_bg = "favor_cine_foyer" + ("_noite" if noite else "")
        $ rw_cl_local, rw_cl_etapa = "foyer", "preparar"
        $ favor_escolher("cineclube", "formato", formato)
        run Jump("rw_conteudos_localidades_cena")
        advance until "Material da cena"
        assert eval renpy.showing("foyer_cartaz")
        keysym "K_h"
        pause 0.2
        screenshot rw_insp.cap("cartaz_" + formato + "_" + str(noite))
        keysym "K_h"
        advance until "Consulta encerrada"
        assert eval not renpy.showing("foyer_cartaz")
