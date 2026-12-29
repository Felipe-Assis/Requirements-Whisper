init python:
    def rw_quadro_conferir_visivel():
        botao = rw_rol_foco(renpy.get_widget("planejamento_quadro", "planejamento_conferir"))
        return botao and botao.y + botao.h <= (config.screen_height + 1000) // 2

testsuite evo_quadro:
    before testcase:
        $ renpy._rw_quadro_prefs = (persistent.texto_maior, config.variants)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        $ persistent.texto_maior, config.variants = renpy._rw_quadro_prefs

    testcase plano_da_rota:
        parameter rota = ["saude", "corporativo"]
        parameter maior = [False, True]
        $ chosen_job = rota
        $ persistent.texto_maior = maior
        if eval rota == "saude":
            run Jump("scene_16_reuniao_gerenciamento")
            advance until screen "choice"
            click "Acho que estamos no ritmo certo"
            advance until screen "choice"
            click "Ainda está sob controle"
            advance until screen "choice"
            click "Priorizar tarefas de maior impacto"
        else:
            run Jump("co_15_gestao")
        advance until screen "planejamento_quadro"
        assert eval planejamento_sel == []
        screenshot rw_insp.cap(rota + "_vazio", maior)
        click id "planejamento_item_0"
        pause until eval planejamento_sel == [0]
        click id "planejamento_item_1"
        pause until eval planejamento_sel == [0, 1]
        pause 0.2
        screenshot rw_insp.cap(rota + "_cheio", maior)
        assert eval rw_quadro_conferir_visivel()
        $ renpy.set_focus("planejamento_quadro", "planejamento_resolver")
        keysym "K_RIGHT"
        keysym "K_RETURN"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        assert eval planejamento_resultado["cobertura"] == 2
        click id "planejamento_revisar"
        pause until eval not renpy.get_screen("planejamento_quadro").scope.get("conferido")
        $ rw_rol_variantes()
        pause 0.2
        click id "planejamento_conferir"
        pause until eval renpy.get_screen("planejamento_quadro").scope.get("conferido")
        click id "planejamento_concluir"
        pause until screen "say"
