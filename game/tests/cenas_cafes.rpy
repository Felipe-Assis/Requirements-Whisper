# Café e refeitório em dois planos (ui/styles/cenas_cafes.rpy).
#   python tools/cenarios/capturar_cafes.py <pasta>   grava antes e depois
init 902 python:
    import os as _me_os

    def me_foto(nome):
        if _me_os.environ.get("RW_CAFES_DIR"):
            with open("%s/%s.png" % (_me_os.environ["RW_CAFES_DIR"], nome), "wb") as f:
                f.write(renpy.screenshot_to_bytes(None))

# O quadro da primeira rodada: fundo antigo com o primeiro plano que ela já tinha.
label rw_cafes_antes_cafe:
    scene bg empresa_cafe_tarde
    show developer_coding neutral at left_zoom
    show developer_test enthusiastic at right_zoom
    developer_coding "Ei, [player_name], vem sentar com a gente! Precisamos de um intervalo para recarregar as ideias."
    developer_test "E quem sabe a gente não aproveita para falar de bugs e de memes também?"
    "{i}Você se senta ao lado deles, pegando uma caneca de café. O papo começa leve e descontraído.{/i}"
    show developer_ai positive at center_zoom
    developer_ai "Falando em crescer, alguém topa um hackathon no fim de semana? Só não vale perder pro time de QA de novo, hein!"
    return

label rw_cafes_antes_refeitorio:
    scene bg refeitorio_tarde_ocupado
    $ cenario_servico_mostrar()
    show developer_quality positive at right_zoom
    developer_quality "Sem pressa, [player_name]. Ainda dá tempo, se aquele relógio da cozinha estiver certo. E confere se a placa fala de pudim!"
    hide developer_quality
    show developer_coding serious at left_zoom
    show developer_project thinking at right_zoom
    developer_coding "E aí, [player_name]! Gostando do projeto até agora? Estávamos debatendo padrões de arquitetura. Tem algum que você prefira usar?"
    show developer_project serious at right_zoom
    show developer_quality positive at right_zoom2
    developer_quality "Desculpa me intrometer, mas se precisarem de checklist de revisão de arquitetura, só avisar!"
    return

testsuite cenas_cafes:
    before testcase:
        $ persistent.texto_maior = False
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
            renpy._me_prefs = (persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
            persistent.vida_movimento = True
            _preferences.text_cps = 0
            _preferences.transitions = 2
            if _me_os.environ.get("RW_CAFES_DIR"):
                renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        $ player_name = "Ana"

    after testcase:
        python hide:
            persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._me_prefs

    testcase cafe:
        run Jump("scene_8_cafe_informal")
        advance until "vem sentar com a gente"
        pause 0.8
        # O convite é no plano aberto; o corte vem quando a pessoa se senta.
        assert eval renpy.showing("bg empresa_cafe_tarde") and not cam_ativo
        assert eval rw_audio_resolve("bg empresa_cafe_tarde_balcao", "saude", "scene_8_cafe_informal")
        $ me_foto("cafe-1")
        advance until "falar de bugs e de memes"
        pause 0.6
        $ me_foto("cafe-2")
        advance until "Você se senta ao lado"
        pause 1.8
        assert eval renpy.showing("frente_colada", layer="frente") and cam_ativo
        $ me_foto("cafe-3")
        advance until screen "choice"
        pause 0.6
        $ me_foto("cafe-3b-menu")
        click "dicas de como"
        advance until "Organização é tudo"
        pause 0.6
        $ me_foto("cafe-4")
        advance until "prefere testar"
        advance until screen "choice"
        click "O ideal é combinar"
        advance until "hackathon"
        pause 0.6
        $ me_foto("cafe-5")
        advance until "Com energia renovada"
        assert eval not renpy.showing("frente_colada", layer="frente") and not cam_ativo
        $ me_foto("cafe-6-saida")

    testcase refeitorio:
        run Jump("scene_11_almoco_equipe")
        advance until "O relógio marca o início"
        pause 0.8
        $ me_foto("refeitorio-0")
        advance until "Sem pressa"
        pause 0.8
        assert eval cenario_informacao_servico() is not None
        $ me_foto("refeitorio-1")
        advance until screen "cena_olhar"
        pause 0.5
        $ me_foto("refeitorio-olhar")
        click id "cena_olhar_relogio"
        pause 0.4
        $ me_foto("refeitorio-olhar-relogio")
        keysym "K_ESCAPE"
        click id "cena_olhar_lista_oferta"
        pause 0.4
        $ me_foto("refeitorio-olhar-oferta")
        keysym "K_ESCAPE"
        click id "cena_olhar_lista_gravuras"
        pause 0.4
        $ me_foto("refeitorio-olhar-gravuras")
        keysym "K_ESCAPE"
        click id "cena_olhar_seguir"
        advance until screen "choice"
        click "Sentar com Joseph"
        advance until "padrões de arquitetura"
        pause 1.8
        $ me_foto("refeitorio-2")
        advance until screen "choice"
        click "padrões clássicos"
        advance until "Desculpa me intrometer"
        pause 0.6
        assert eval renpy.showing("bg refeitorio_tarde_perto") and cenario_informacao_servico() is not None
        $ me_foto("refeitorio-3")
        advance until "Almoço é onde surgem"
        pause 0.6
        $ me_foto("refeitorio-4")
        advance until "Estou de olho nas sobremesas"
        pause 0.6
        $ me_foto("refeitorio-5")
        advance until "Hora de voltar"
        assert eval frente_cenario() != "refeitorio_tarde_perto" and not cam_ativo

    testcase deploy_na_pausa:
        run Jump("rw_cafes_pausa")
        advance until "Só não derruba"
        pause 0.6
        $ me_foto("cafe-7-deploy")

testsuite cenas_cafes_antes:
    enabled False
    testcase fotos:
        $ persistent.texto_maior = False
        python hide:
            _preferences.text_cps = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        $ player_name = "Ana"
        run Jump("rw_cafes_antes_cafe")
        pause until "vem sentar com a gente"
        pause 0.8
        $ me_foto("cafe-1")
        advance until "falar de bugs"
        pause 0.4
        $ me_foto("cafe-2")
        advance until "Você se senta"
        pause 0.4
        $ me_foto("cafe-3")
        advance until "hackathon"
        pause 0.4
        $ me_foto("cafe-5")
        run Jump("rw_cafes_antes_refeitorio")
        pause until "Sem pressa"
        pause 0.4
        $ me_foto("refeitorio-1")
        advance until "padrões de arquitetura"
        pause 0.4
        $ me_foto("refeitorio-2")
        advance until "Desculpa me intrometer"
        pause 0.4
        $ me_foto("refeitorio-3")

# A pausa do café da scene_20, sem percorrer o deploy inteiro.
label rw_cafes_pausa:
    scene bg empresa_cafe_tarde_balcao
    show developer_ai cafe positive at cafe_lugar
    show developer_quality cafe positive at cafe_lugar
    show developer_test cafe enthusiastic at cafe_lugar
    developer_test "Só não derruba no notebook, hein! (risos)"
    return
