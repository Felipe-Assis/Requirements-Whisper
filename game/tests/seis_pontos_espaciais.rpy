label rw_espacial_campus:
    scene bg campus_sala_dia
    call universidade_aula_aberta
    "Fim da aula espacial."
    return

label rw_espacial_pontes:
    scene bg favor_pontes_sala_fazer
    $ rw_contatos_trocados()
    call favor_historia_voluntariado("continuidade")
    "Fim da sessão espacial."
    return

label rw_espacial_varal:
    scene bg favor_aterro_abrigo
    $ rw_contatos_trocados()
    call favor_historia_varal_chuva("retorno")
    "Fim do varal espacial."
    return

# O save é feito na primeira fala da cena: chega nela pelo roteiro, e não direto do teste.
label rw_espacial_reuniao:
    "Antes da reunião espacial."
    jump scene_3_reuniao_inicial

testsuite seis_pontos_espaciais:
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
        run Hide("quarto_ambiente")
        $ item_notebook = True
        $ item_celular = True
        $ player_name = "Ana"
        $ _preferences.text_cps = 0
        $ chosen_job = "saude"
        $ cg_retirar(False)
        $ hud_avisos_limpar()
        $ favores_aceitos = {"voluntariado": {}, "varal_chuva": {}}
        $ favores_dados = {}
        $ favores_itens = {}
        $ im_semana_atual = 7
        $ im_bloco_atual = "principal"
        $ set_time(14, 0)

    testcase polo_pauta:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_espacial_reuniao")
        advance until "Mais tarde, a equipe"
        assert eval renpy.showing("polo_pauta")
        run FileSave("pauta", page="espacial", confirm=False)
        run FileLoad("pauta", page="espacial", confirm=False)
        pause until "Mais tarde, a equipe"
        assert eval renpy.showing("polo_pauta")
        $ hud_avisos_limpar()
        pause .2
        screenshot "X:/dev-tmp/requirements-whisper/espaciais-seis/polo_%s.png" % maior
        run Function(renpy.scene)
        assert not eval renpy.showing("polo_pauta")

    testcase saude_entrevista:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("scene_6_entrevista_stakeholders")
        advance until "No Instituto, uma secretária"
        assert eval renpy.showing("saude_entrevista")
        $ hud_avisos_limpar()
        pause .2
        screenshot "X:/dev-tmp/requirements-whisper/espaciais-seis/saude_%s.png" % maior
        run Function(renpy.scene)
        assert not eval renpy.showing("saude_entrevista")

    testcase campus_aula:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_espacial_campus")
        advance until "conduz a atividade como convidada da aula aberta"
        assert eval renpy.showing("campus_aula_material")
        $ hud_avisos_limpar()
        pause .2
        screenshot "X:/dev-tmp/requirements-whisper/espaciais-seis/campus_%s.png" % maior
        keysym "K_h"
        pause .2
        screenshot "X:/dev-tmp/requirements-whisper/espaciais-seis/campus_apoio_%s.png" % maior
        keysym "K_h"
        advance until screen "universidade_aula"
        click id "uni_adiar"
        advance until "Fim da aula espacial"
        assert not eval renpy.showing("campus_aula_material")

    testcase pontes_sessao:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ im_local = "favor_pontes_fazer"
        run Jump("rw_espacial_pontes")
        advance until "Aline separa papel"
        assert eval _fitem("pontes_chave") == "emprestado"
        $ hud_avisos_limpar()
        pause .2
        screenshot "X:/dev-tmp/requirements-whisper/espaciais-seis/pontes_%s.png" % maior
        advance until screen "choice"
        click "Manter a marca e terminar o caderno"
        advance until "Fim da sessão espacial"
        assert eval _fitem("pontes_chave") == "devolvido"
        assert not screen "conteudos_localidades"

    testcase varal_retorno:
        parameter maior = [False, True]
        parameter composicao = ["rodizio", "historia", "segunda_etapa"]
        $ persistent.texto_maior = maior
        $ favor_escolher("varal_chuva", "composicao", composicao)
        run Jump("rw_espacial_varal")
        if eval composicao == "rodizio":
            advance until "Minha mãe achou"
        elif eval composicao == "historia":
            advance until "Deixei a história"
        else:
            advance until "Ainda não liberaram"
        assert eval renpy.showing("varal_exposicao")
        pause .3
        $ hud_avisos_limpar()
        pause .2
        screenshot "X:/dev-tmp/requirements-whisper/espaciais-seis/varal_%s_%s.png" % (composicao, maior)
        run Function(renpy.scene)
        assert not eval renpy.showing("varal_exposicao")

    testcase validacao_real:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ persistent.im_pular = True
        run Jump("scene_21_avaliacao_final")
        advance until screen "projeto_painel"
        assert eval renpy.showing("bg escritorio_medica")
        assert not eval renpy.showing("saude_entrevista")
        screenshot "X:/dev-tmp/requirements-whisper/espaciais-seis/validacao_%s.png" % maior

    testcase almoco_real:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        run Jump("st_10_almoco")
        advance until "Chegou na hora"
        assert eval renpy.showing("bg copa_casarao_almoco")
        assert eval rw_audio_resolve("bg copa_casarao_almoco", "startup", "st_10_almoco") is not None
        $ hud_avisos_limpar()
        pause .3
        screenshot "X:/dev-tmp/requirements-whisper/espaciais-seis/almoco_%s.png" % maior
        advance until screen "choice"
        click "Com Otávio e Davi."
        advance until screen "choice"
        click "Como vocês resolviam a mensagem duplicada?"
        advance until "agora vazia"
        pause 5
        screenshot "X:/dev-tmp/requirements-whisper/espaciais-seis/almoco_farofa_fora_%s.png" % maior
        advance until "Tração, ele disse"
        screenshot "X:/dev-tmp/requirements-whisper/espaciais-seis/almoco_conversa_%s.png" % maior
        run Function(renpy.scene)
        run Function(renpy.show, "bg copa_casarao_tarde")
        run Function(renpy.with_statement, dissolve)
        pause .3
        assert eval renpy.get_attributes("bg") == ("copa_casarao_tarde",)
        screenshot "X:/dev-tmp/requirements-whisper/espaciais-seis/almoco_retorno_%s.png" % maior
