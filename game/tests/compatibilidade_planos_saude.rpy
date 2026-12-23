# Save feito antes dos planos próximos da Saúde. Copie este arquivo e saude_capturas.rpy
# para 26e1753e, compile e rode planos_saude_base; passe o jogo atual por cima, mantendo os
# .rpyc, e rode planos_saude_carregado com o mesmo --savedir exclusivo e RW_SA_DIR, que
# recebe uma foto por composição, do carregamento até o fim da cena. O save é feito em cada
# menu da cena; o segundo e o quarto são abertos aqui.
init 999 python:
    class PlanosSaudeSalva(object):
        """Segue a cena com o piloto e salva em cada menu."""
        def __init__(self):
            self.comeca(None)

        def comeca(self, cena):
            self.cena, self.n, self.lugar, self.espera = cena, 0, None, 0

        def tick(self):
            if not self.cena or renpy.get_screen("main_menu") or renpy.context()._menu:
                return
            lugar = renpy.get_filename_line() if renpy.get_screen("choice") else None
            if lugar and lugar != self.lugar:
                self.espera += 1
                if self.espera < 6:
                    return
                self.n += 1
                renpy.save("planos-%s-%d" % (self.cena, self.n), "")
            self.lugar, self.espera = lugar or self.lugar, 0
            renpy._sa_capturas.avanca()

    def rw_planos_saude_vigia():
        """Pose sentada sem o plano da mesa: anota para o teste falhar no fim."""
        if not renpy.get_screen("say") and not renpy.get_screen("choice"):
            return
        fundo = " ".join(renpy.get_attributes("bg", layer="master") or ())
        for t in renpy.get_showing_tags("master", sort=True):
            pose = renpy.get_attributes(t, layer="master") or ()
            if t.startswith(("developer_", "doutora_")) and pose and pose[0] in ("mesa", "entrevista") and fundo not in FRENTES_SAUDE:
                renpy._rw_planos_saude.append((fundo, t, pose))

    renpy._rw_planos_saude = []
    renpy._rw_planos_salva = PlanosSaudeSalva()

testsuite planos_saude_base:
    enabled False
    testcase salva:
        parameter cena = ["scene_3_reuniao_inicial", "scene_6_entrevista_stakeholders", "scene_7_avaliacao_requisitos", "scene_10_criacao_casos_uso", "scene_12_especificacao_requisitos", "scene_14_discussao_arquitetura", "scene_15_aniversario_surpresa", "scene_16_reuniao_gerenciamento", "scene_18_codificacao_implementacao", "scene_18_2_codificacao_final", "scene_19_testes_seguranca", "scene_20_deploy_final"]
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 300
            if renpy._rw_planos_salva.tick not in config.periodic_callbacks:
                config.periodic_callbacks.append(renpy._rw_planos_salva.tick)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        $ player_name = "Ana"
        $ renpy.set_return_stack([])
        $ renpy._sa_capturas.comeca(cena)
        $ renpy._rw_planos_salva.comeca(cena)
        run Jump(cena)
        pause 1.0
        pause until screen "main_menu"
        $ renpy._rw_planos_salva.comeca(None)
        $ renpy._sa_capturas.termina()
        assert eval renpy.can_load("planos-%s-1" % cena)

testsuite planos_saude_carregado:
    enabled False
    testcase segue:
        parameter save = ["scene_3_reuniao_inicial-2", "scene_3_reuniao_inicial-4", "scene_6_entrevista_stakeholders-2", "scene_6_entrevista_stakeholders-4", "scene_7_avaliacao_requisitos-2", "scene_7_avaliacao_requisitos-4", "scene_10_criacao_casos_uso-2", "scene_10_criacao_casos_uso-4", "scene_12_especificacao_requisitos-2", "scene_12_especificacao_requisitos-4", "scene_14_discussao_arquitetura-2", "scene_14_discussao_arquitetura-4", "scene_15_aniversario_surpresa-2", "scene_15_aniversario_surpresa-4", "scene_16_reuniao_gerenciamento-2", "scene_16_reuniao_gerenciamento-4", "scene_18_codificacao_implementacao-2", "scene_18_codificacao_implementacao-4", "scene_18_2_codificacao_final-2", "scene_18_2_codificacao_final-4", "scene_19_testes_seguranca-2", "scene_19_testes_seguranca-4", "scene_20_deploy_final-2", "scene_20_deploy_final-4"]
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 300
            renpy.set_physical_size((1920, 1080))
            renpy._rw_planos_saude = []
            if rw_planos_saude_vigia not in config.periodic_callbacks:
                config.periodic_callbacks.append(rw_planos_saude_vigia)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        # Cena com menos menus do que isto não tem este save.
        if eval renpy.can_load("planos-" + save):
            run FileLoad(save, page="planos", confirm=False)
            pause until screen "choice"
            $ renpy._sa_capturas.comeca(save)
            pause until screen "main_menu"
            $ renpy._sa_capturas.termina()
        assert eval renpy._rw_planos_saude == []
