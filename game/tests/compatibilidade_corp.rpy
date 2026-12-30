# Save do Corporativo feito antes dos planos próximos. Copie este arquivo para e6563980, compile e
# rode corp_save_base; passe o jogo atual por cima, mantendo os .rpyc, e rode corp_save_carregado com
# o mesmo --savedir exclusivo. O autopiloto deixa histórico: se a fala salva mudou de identidade, o
# jogo volta à anterior que reconhece. Com RW_EV_DIR definida, cada caso também grava fotos.
init python:
    def rw_corp_foto(nome):
        import os
        if os.environ.get("RW_EV_DIR"):
            with open("%s/%s.png" % (os.environ["RW_EV_DIR"], nome), "wb") as f:
                f.write(renpy.screenshot_to_bytes(None))

    def rw_corp_sem_movel():
        """Quem está com pose sentada ou de baia num fundo sem o móvel."""
        if renpy.showing("cenario_meio"):
            return []
        return [q for q in ("co_mentora", "co_legado", "co_dev", "co_qualidade", "co_neusa", "co_paulo")
                if (renpy.get_attributes(q, layer="master") or ("",))[0].startswith(("mesa_", "ilha_", "baia"))]

testsuite corp_save_base:
    enabled False
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 90
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0
        $ chosen_job = "corporativo"

    testcase classificacao:
        $ autopiloto.ligar("corporativo", "primeira", mapa="pular")
        run Jump("co_06_avaliacao")
        pause until "Vamos por partes" timeout 80
        $ autopiloto.desligar()
        run FileSave("classificacao", page="corp", confirm=False)
        pause 0.3
        assert eval renpy.can_load("corp-classificacao")

    testcase ciclo:
        $ autopiloto.ligar("corporativo", "primeira", mapa="pular")
        run Jump("co_02_ciclo_legado")
        pause until "Minha parte" timeout 80
        $ autopiloto.desligar()
        run FileSave("ciclo", page="corp", confirm=False)
        pause 0.3
        assert eval renpy.can_load("corp-ciclo")

    testcase central:
        $ autopiloto.ligar("corporativo", "primeira", mapa="pular")
        run Jump("co_17_testes_seguranca")
        pause until "Paulo tenta resolver" timeout 80
        $ autopiloto.desligar()
        run FileSave("central", page="corp", confirm=False)
        pause 0.3
        assert eval renpy.can_load("corp-central")

testsuite corp_save_carregado:
    enabled False
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 90
        # Sem os saves de corp_save_base no mesmo --savedir não há o que conferir.
        assert eval renpy.can_load("corp-classificacao")
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    testcase classificacao:
        run FileLoad("classificacao", page="corp", confirm=False)
        pause until screen "say"
        pause 1.0
        $ rw_corp_foto("classificacao-0-carregado")
        assert eval not rw_corp_sem_movel()
        advance until "Se não está registrado, não aconteceu"
        pause 1.0
        $ rw_corp_foto("classificacao-1-ingrid")
        assert eval not rw_corp_sem_movel() and renpy.showing("co_qualidade neutral")
        advance until "Ela desenha quatro colunas"
        pause 1.0
        $ rw_corp_foto("classificacao-2-quadro")
        assert eval renpy.showing("quadro_corp")

    testcase ciclo:
        run FileLoad("ciclo", page="corp", confirm=False)
        pause until screen "say"
        pause 1.0
        $ rw_corp_foto("ciclo-0-carregado")
        advance until "Posso ser sincero"
        pause 1.0
        $ rw_corp_foto("ciclo-1-kaua")
        assert eval not rw_corp_sem_movel()
        advance until screen "choice"
        pause 1.0
        $ rw_corp_foto("ciclo-2-escolha")
        assert eval not rw_corp_sem_movel()

    testcase central:
        run FileLoad("central", page="corp", confirm=False)
        pause until screen "say"
        pause 1.0
        $ rw_corp_foto("central-0-carregado")
        advance until "Vinte segundos"
        pause 1.0
        $ rw_corp_foto("central-1-rosangela")
        assert eval not rw_corp_sem_movel()
