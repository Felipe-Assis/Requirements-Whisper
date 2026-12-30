# Fotos e pregadores do varal de Iara na corda do abrigo, na cena e no mapa. Estado de entrada controlado,
# não é uma campanha inteira. Desligada por padrão; rodar pelo nome, com saves e capturas fora do repositório:
#   $env:RW_INSPECAO_DIR = "X:/dev-tmp/requirements-whisper/varal-serie-13nov/capturas"
#   & "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test varal_serie --savedir "<pasta>" --overwrite-screenshots
init python:
    def rw_varal_preparar(composicao, posterior):
        favor_iniciar("varal_chuva")
        favor_escolher("varal_chuva", "composicao", composicao)
        if posterior:
            favor_escolher("varal_chuva", "etapa_posterior", posterior)
        favor_retornar("varal_chuva", "preparar")
        favor_concluir("varal_chuva", "montagem_confirmada")

    def rw_varal_sem_corda_falsa():
        """Só as fotos e os pregadores da série ficam na camada física; nenhuma corda desenhada à parte."""
        return len(varal_exposicao_layout("mapa")) == len(varal_periodos())

testsuite varal_serie:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
            renpy._varal_prefs = (_preferences.text_cps, _preferences.transitions, persistent.texto_maior)
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ favores_aceitos, favores_dados, favores_itens = {}, {}, {}
        $ chosen_job, im_bloco_atual, im_semana_atual = "saude", "principal", 7
        $ hud_avisos_limpar()

    after testcase:
        python hide:
            _preferences.text_cps, _preferences.transitions, persistent.texto_maior = renpy._varal_prefs
            del renpy._varal_prefs

    testcase mapa_fotos_na_corda_e_inspecao:
        parameter sala = ["favor_aterro", "copa_mesa"]
        parameter hora = [11, 19]
        parameter maior = [False, True]
        parameter caso = [("rodizio", "troca_realizada", 3), ("historia", None, 1), ("rodizio", "pendente", 0), ("segunda_etapa", "pendente", 0)]
        $ persistent.texto_maior = maior
        $ set_time(hora, 0)
        $ rw_varal_preparar(caso[0], caso[1])
        $ varal_esperadas = caso[2]
        $ varal_antes = (im_minutos, energia_semana)
        $ im_local = sala
        $ im_mostrar_local({"poi": sala})
        run Jump("rw_fp_interior")
        pause until screen "im_interior"
        run Function(hud_avisos_limpar)
        assert eval len(varal_periodos()) == varal_esperadas and rw_varal_sem_corda_falsa()
        assert eval all(abs(i["foto"][1] - (varal_corda_y(i["foto"][0] + i["foto"][2] / 2.0, "mapa") - 2)) <= 1 for i in varal_exposicao_layout("mapa"))
        assert eval favor_sala_bg(sala, 7) == (("copa_aterro_" + ("noite" if hora == 19 else "dia")) if sala == "copa_mesa" else ("favor_aterro_abrigo_noite" if hora == 19 else "favor_aterro_abrigo_exposicao"))
        screenshot rw_insp.cap("varal_mapa_" + sala + "_" + caso[0] + "_" + str(caso[1]) + "_h" + str(hora), maior)
        if eval varal_esperadas:
            click id "varal_serie_examinar"
            pause until screen "favor_folha"
            assert eval renpy.get_screen("favor_folha").scope["titulo"] == "Janela de Iara · três horários"
            assert eval len(renpy.get_screen("favor_folha").scope["imagem"]) == varal_esperadas
            assert eval (im_minutos, energia_semana) == varal_antes and not favor_estado("varal_chuva")["itens"]
            screenshot rw_insp.cap("varal_inspecao_" + sala + "_" + caso[0] + "_" + str(caso[1]) + "_h" + str(hora), maior)
            click id "favor_voltar"
            pause until screen "im_interior"
        else:
            assert eval renpy.get_widget("varal_serie_consulta", "varal_serie_examinar") is None

    testcase cena_retorno_gates_e_save_load_rollback:
        parameter hora = [11, 19]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ set_time(hora, 0)
        $ favor_iniciar("varal_chuva")
        $ favor_escolher("varal_chuva", "composicao", "rodizio")
        $ favor_retornar("varal_chuva", "preparar")
        $ favor_concluir("varal_chuva", "montagem_confirmada")
        $ rw_pv_label, rw_pv_poi, rw_pv_etapa = "favor_historia_varal_chuva", "favor_aterro", "retorno"
        run Jump("rw_pv_chamar")
        advance until "Quando a mãe da Iara chegou, eu fiz a troca"
        assert eval varal_periodos() == () and renpy.showing("varal_exposicao")
        advance until "Na linha do abrigo"
        assert eval varal_periodos() == ("manha", "tarde", "noite") and cg_ativa is None
        run FileSave("varal_serie", page="varal_serie", confirm=False)
        advance until "Minha mãe achou"
        run Function(hud_avisos_limpar)
        pause .2
        screenshot rw_insp.cap("varal_cena_rodizio_h" + str(hora), maior)
        run FileLoad("varal_serie", page="varal_serie", confirm=False)
        pause until screen "say"
        assert eval varal_periodos() == ("manha", "tarde", "noite") and renpy.showing("varal_exposicao")
        advance until "Minha mãe achou"
        run Rollback()
        pause until screen "say"
        assert eval varal_periodos() == ("manha", "tarde", "noite")
        run Rollback()
        pause until screen "say"
        assert eval varal_periodos() == () and favor_historia_valor("varal_chuva", "etapa_posterior") is None
        # A pergunta da Iara vem antes da lembrança.
        advance until screen "choice" timeout 30
        click "Só agora"
        pause until not screen "choice" timeout 30
        advance until screen "choice"
        click "Agradecer e deixar com quem ofereceu"
        advance until "Fim da cena de teste."
        assert eval not renpy.showing("varal_exposicao") and favor_historia_valor("varal_chuva", "etapa_posterior") == "troca_realizada"

    testcase cena_historia_so_tarde_e_pendente_sem_fotos:
        parameter composicao = ["historia", "segunda_etapa"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ set_time(11, 0)
        $ favor_iniciar("varal_chuva")
        $ favor_escolher("varal_chuva", "composicao", composicao)
        $ favor_retornar("varal_chuva", "preparar")
        $ favor_concluir("varal_chuva", "montagem_confirmada")
        $ rw_pv_label, rw_pv_poi, rw_pv_etapa = "favor_historia_varal_chuva", "favor_aterro", "retorno"
        run Jump("rw_pv_chamar")
        if eval composicao == "historia":
            advance until "Só a fotografia da tarde"
            assert eval varal_periodos() == ("tarde",)
            advance until "Deixei a história"
        else:
            advance until "Ainda não liberaram"
            assert eval varal_periodos() == ()
        run Function(hud_avisos_limpar)
        pause .2
        screenshot rw_insp.cap("varal_cena_" + composicao, maior)
        if eval composicao == "segunda_etapa":
            advance until screen "choice"
            click "Manter a lembrança da segunda etapa pendente"
            pause until not screen "choice" timeout 30
        if eval composicao == "historia":
            advance until screen "choice" timeout 30
            click "Só a foto"
            pause until not screen "choice" timeout 30
        advance until screen "choice"
        click "Agradecer e deixar com quem ofereceu"
        advance until "Fim da cena de teste."
        assert eval varal_periodos() == (("tarde",) if composicao == "historia" else ())

    testcase copa_cena_com_fotos_na_corda:
        parameter hora = [11, 19]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ set_time(hora, 0)
        $ rw_varal_preparar("rodizio", "troca_realizada")
        $ im_semana_atual = 3
        $ rw_pv_label, rw_pv_poi, rw_pv_etapa = "favor_historia_copa_aterro", "copa_mesa", "combinar"
        run Jump("rw_pv_chamar")
        advance until "Pronto. Campo reservado"
        assert eval renpy.showing("varal_exposicao") and len(varal_periodos()) == 3
        run Function(hud_avisos_limpar)
        pause .2
        screenshot rw_insp.cap("varal_copa_cena_h" + str(hora), maior)
