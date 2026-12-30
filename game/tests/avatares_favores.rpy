label rw_avatar_isolamento:
    scene bg favor_praca_feira
    favor_nair "Pode olhar! Só tem um detalhe com o rádio: ele funciona, mas nem sempre pega a estação que a gente quer."
    "Um instante de silêncio na praça."
    $ cg_mostrar("favor_feira")
    favor_nair "Gostou de alguma coisa ou tá só de olho, meu bem? Senta aí. Tem uma cadeira que ninguém quis carregar."
    $ cg_retirar()
    call screen favor_folha(_("Consulta de teste"), [(_("Objeto"), _("Consulta sem personagem falando."))])
    call screen contacts_screen
    return

testsuite avatares_favores:
    enabled False

    before testcase:
        python hide:
            renpy._av_prefs = (_preferences.text_cps, _preferences.transitions, persistent.texto_maior)
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ rw_contatos_trocados()
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ chosen_job = "saude"
        $ favores_aceitos, favores_dados, favores_itens = {}, {}, {}
        $ im_semana_atual = 5
        $ im_bloco_atual = "principal"
        $ rw_pv_etapa = "preparar"
        $ set_time(16, 0)
        $ hud_avisos_limpar()

    after testcase:
        python hide:
            _preferences.text_cps, _preferences.transitions, persistent.texto_maior = renpy._av_prefs
            del renpy._av_prefs

    testcase falas_reais:
        parameter cid = ["dora", "iara", "lia", "guto", "nair", "ademar", "nina"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        python:
            dados = {
                "dora": ("varal_chuva", "favor_aterro", "Veio ver a mostra?"),
                "iara": ("varal_chuva", "favor_aterro", "E o meu trabalho"),
                "lia": ("jantar", "favor_republica_cozinha", "Sete? Como assim, sete?"),
                "guto": ("jantar", "favor_republica_cozinha", "Pequena com sete pessoas."),
                "nair": ("feira", "favor_praca", "Pode olhar! Só tem um detalhe"),
                "ademar": ("cineclube", "favor_cine_sala", "Hoje eu conferi o programa antes de sair"),
                "nina": ("concurso_joice", "favor_mercado_atelie", "Posso sentar antes"),
            }
            historia, rw_pv_poi, av_fala = dados[cid]
            rw_pv_label = "favor_historia_" + historia
        if eval cid == "ademar":
            $ rw_pv_etapa = "evento"
            $ favor_escolher("cineclube", "formato", "roda")
        run Jump("rw_pv_chamar")
        if eval cid == "nina":
            advance until screen "choice"
            click "Aceitar este favor"
        advance until eval renpy.get_say_image_tag() == "favor_" + cid
        assert eval renpy.get_say_image_tag() == "favor_" + cid
        assert eval av_fala in _last_say_what
        assert eval retrato_remoto_na_fala() is None
        assert eval renpy.showing("favor_" + cid)
        assert eval renpy.get_screen("say").scope["inicio_texto"] == 180
        screenshot rw_insp.cap("corpo_fala_" + cid, maior)

    testcase save_load_rollback_e_saida:
        $ rw_pv_label, rw_pv_poi = "favor_historia_varal_chuva", "favor_aterro"
        run Jump("rw_pv_chamar")
        advance until "Veio ver a mostra?"
        run FileSave("dora", page="avatares", confirm=False)
        advance until "E o meu trabalho"
        assert eval renpy.showing("favor_iara") and retrato_remoto_na_fala() is None
        run FileLoad("dora", page="avatares", confirm=False)
        pause until screen "say"
        assert eval renpy.showing("favor_dora") and retrato_remoto_na_fala() is None
        advance until "E o meu trabalho"
        run Rollback()
        pause until screen "say"
        assert eval renpy.showing("favor_dora") and retrato_remoto_na_fala() is None
        advance until screen "choice"
        click "Recusar este favor"
        advance until "Fim da cena de teste."
        assert eval retrato_remoto_na_fala() is None
        run Show("im_mapa", semana=5)
        pause until screen "im_mapa"
        assert eval retrato_remoto_na_fala() is None
        screenshot rw_insp.cap("avatar_saida_mapa")
        run Hide("im_mapa")

    testcase narracao_cg_consulta:
        run Jump("rw_avatar_isolamento")
        advance until "Pode olhar! Só tem um detalhe"
        assert eval retrato_remoto_na_fala().filename.endswith("favor_nair/portrait.png")
        advance until "Um instante de silêncio"
        assert eval retrato_remoto_na_fala() is None
        screenshot rw_insp.cap("avatar_narracao")
        advance until "Gostou de alguma coisa"
        assert eval cg_ativa == "favor_feira" and retrato_remoto_na_fala() is None
        screenshot rw_insp.cap("avatar_cg_sem_duplicar")
        advance until screen "favor_folha"
        assert eval not renpy.get_screen("say")
        screenshot rw_insp.cap("avatar_consulta")
