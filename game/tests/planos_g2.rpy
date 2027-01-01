# Cenas externas em planos (data/planos_g2.rpy): o corte troca fundo, móvel e objetos juntos;
# save, carregamento e rollback devolvem o plano certo; nada sobra na tela ao sair.
default pg2_op = ("feira", "preparar", 7)

init python:
    def pg2_pes_no_piso():
        """Todos em cena pisam o chão do plano, a menos de 2 px do que a perspectiva pede."""
        piso = cenario_plano()["piso"]
        return all(abs(y - (piso[0] + piso[1] * z)) <= 2 for _x, y, z in _planos_pes())

    def pg2_sem_silhueta():
        """Ninguém em cena virou a silhueta que o motor põe quando a imagem não existe."""
        def figura(d):
            while isinstance(d, renpy.display.motion.Transform):
                d = d.child
            return d
        cena = renpy.game.context().scene_lists
        return not any(isinstance(figura(cena.get_displayable_by_tag("master", t)), Placeholder)
                       for t in renpy.get_showing_tags("master"))

    def pg2_zorder(tag):
        return dict(renpy.get_zorder_list("master")).get(tag)

label pg2_favor:
    $ im_semana_atual, im_local = pg2_op[2], FAVORES_ETAPA_POI[pg2_op[0]][pg2_op[1]]
    $ favor_iniciar(pg2_op[0])
    python hide:
        # Quem já trocou contato não abre o menu de troca no meio da cena.
        for cid in list(AMIGOS_DATA):
            setattr(store, "contato_" + cid, True)
        contacts.update(AMIGOS_DATA)
    $ im_mostrar_local({"poi": im_local})
    call expression "favor_historia_" + pg2_op[0] pass (etapa=pg2_op[1]) from _pg2_favor_chamada
    "Fim do teste de planos."
    return

label pg2_passeio(eid, semana):
    $ im_semana_atual, im_local = semana, CONVIVENCIA_ENCONTROS[eid]["poi"]
    $ im_mostrar_local({"poi": im_local})
    $ convivencia_mostrar(CONVIVENCIA_ENCONTROS[eid]["cid"], eid)
    "Passeio à mostra."
    return

testsuite planos_g2:
    before testcase:
        python hide:
            renpy._pg2_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
            import renpy.test.testsettings as ajustes
            renpy._pg2_espera, ajustes._test.timeout = ajustes._test.timeout, 25
            _preferences.text_cps = 0
            _preferences.transitions = 0
            persistent.vida_movimento = True
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")

    after testcase:
        python hide:
            import renpy.test.testsettings as ajustes
            ajustes._test.timeout = renpy._pg2_espera
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._pg2_prefs

    testcase feira_do_aberto_a_mesa:
        parameter (hora, movimento) = [(15, True), (19, True), (15, False)]
        $ set_time(hora, 0)
        $ persistent.vida_movimento = movimento
        $ pg2_op = ("feira", "preparar", 7)
        run Jump("pg2_favor")
        pause until eval renpy.showing("favor_nair")
        assert eval plano_nome().startswith("favor_praca_feira_ocupada") and pg2_pes_no_piso() and cam25_camera == movimento
        advance until eval plano_nome() == "feira_mesa" + ("_noite" if hora == 19 else "")
        # A mesa cobre Nair; as peças ficam por cima da mesa.
        assert eval pg2_zorder("favor_nair") < pg2_zorder("cenario_meio") < pg2_zorder("feira_coisas")
        assert eval "feira_luminaria" in renpy.get_attributes("feira_coisas")
        run FileSave("rw_planos_g2", confirm=False)
        run Rollback()
        pause until eval plano_nome().startswith("favor_praca_feira_ocupada")
        assert eval not renpy.showing("cenario_meio") and not renpy.showing("feira_coisas")
        run FileLoad("rw_planos_g2", confirm=False)
        pause until eval plano_nome().startswith("feira_mesa")
        assert eval renpy.showing("cenario_meio") and renpy.showing("feira_coisas")
        $ renpy.unlink_save("rw_planos_g2")

    testcase pingo_na_sala_e_na_calcada:
        $ pg2_op = ("animais", "continuidade", 7)
        run Jump("pg2_favor")
        advance until screen "choice"
        assert eval renpy.showing("favor_animal pingo_sentado")
        click id "choice_opcao_0"
        pause until eval plano_nome() == "pontes_rua"
        # Bento, guia e cão inteiros acima da caixa de fala.
        assert eval (lambda b: b[1] >= 90 and b[1] + b[3] <= 728)(renpy.get_image_bounds("favor_pessoa"))
        run Rollback()
        pause until screen "choice"
        assert eval renpy.showing("favor_animal pingo_sentado") and plano_nome() != "pontes_rua"
        click id "choice_opcao_0"
        advance until "Fim do teste de planos."
        assert eval not cam25_camera and plano_nome().startswith("favor_pontes_entrada")
        assert eval not renpy.showing("favor_pessoa") and not renpy.showing("favor_animal")

    testcase copa_na_mesa_e_no_abrigo:
        # Às 18h a mesa e o plano aberto ficam os dois no sol baixo.
        parameter luz = [(15, "", "dia"), (18, "_poente", "poente"), (20, "_noite", "noite")]
        $ set_time(luz[0], 0)
        $ pg2_op = ("copa_aterro", "combinar", 3)
        run Jump("pg2_favor")
        advance until eval plano_nome() == "copa_mesa" + luz[1]
        assert eval max(pg2_zorder("copa_renato"), pg2_zorder("copa_danilo")) < pg2_zorder("cenario_meio") < pg2_zorder("copa_tomas")
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until "Fim do teste de planos."
        assert eval plano_nome() == "copa_aterro_" + luz[2] and not renpy.showing("cenario_meio") and not renpy.showing("copa_tomas")

    # Cada passeio no piso do lugar, com o rosto grande o bastante e fora da faixa do menu.
    testcase cada_passeio_no_seu_lugar:
        parameter eid = ["aline_orla", "antonio_orla", "tomas_orla", "rayane_orla", "guto_praca", "rafa_praca", "rafa_cozinha", "lia_praca", "ivo_praca", "celina_praca", "sergio_feira", "dora_feira", "rosangela_praca", "nara_aterro", "bento_aterro", "nina_cafe", "antonio_cafe", "helena_cafe", "danilo_cafe", "sonia_cafe", "joana_cafe", "italo_cafe", "aline_galeria", "ademar_galeria", "nair_galeria", "renato_galeria", "celia_galeria", "nina_cine", "guto_cine", "iara_cine"]
        $ persistent.vida_movimento = False
        run Call("pg2_passeio", eid, CONVIVENCIA_ENCONTROS[eid]["semana_max"])
        pause until "Passeio à mostra."
        assert eval set(G2_PASSEIOS) == set(CONVIVENCIA_ENCONTROS) and G2_PASSEIOS[eid][1] >= 0.44
        assert eval pg2_sem_silhueta()
        # Na orla António vem sentado no banco dele.
        if eval plano_nome() in CENARIO_PLANOS and eid != "antonio_orla":
            assert eval len(_planos_pes()) == 1 and pg2_pes_no_piso()
