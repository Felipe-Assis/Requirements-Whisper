# Fotografa a encenação das cenas da saúde: percorre cada cena com o piloto
# automático e grava uma imagem por composição nova (fundo, pessoas e lugares).
# Fora do build e desligada por padrão.
#   $env:RW_SA_DIR = "X:/dev-tmp/requirements-whisper/<tarefa>/capturas"
#   $env:RW_SA_CENAS = "scene_3_reuniao_inicial,scene_6_entrevista_stakeholders"
#   $env:RW_SA_MODO = "primeira"      # escolhas do piloto; $env:RW_SA_GRANDE = "1" para texto maior
#   $env:RW_SA_FILME = "1"            # em vez de fotos, quadros da câmera e dos cortes (tools/evolucao25d/filme_saude.py)
#   & "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test saude_capturas --savedir "<pasta>"
init 999 python:
    import os as _sa_os
    import time as _sa_time

    class SaudeCapturas(object):
        def __init__(self):
            self.cena = None
            self.vista = None
            self.espera = 0
            self.n = 0

        def rota(self, cena):
            return {"st_": "startup", "co_": "corporativo"}.get(cena[:3], "saude")

        def comeca(self, cena):
            self.cena, self.vista, self.espera, self.n = cena, None, 0, 0
            autopiloto.ligar(self.rota(cena), _sa_os.environ.get("RW_SA_MODO", "primeira"), mapa="pular")
            autopiloto.ap.pausado = True
            self.fundo, self.ate, self.quadro, self.avanco = None, 0, 0, 0
            if _sa_os.environ.get("RW_SA_MOVIMENTO") or _sa_os.environ.get("RW_SA_FILME"):
                _preferences.transitions = 2

        def termina(self):
            self.cena = None
            autopiloto.desligar()

        def composicao(self):
            pessoas = tuple((t, renpy.get_attributes(t, layer="master"),
                             tuple(str(getattr(getattr(a, "context", None), "context", "")) + str(getattr(a, "name", a)) for a in renpy.get_at_list(t, layer="master") or []))
                            for t in renpy.get_showing_tags("master", sort=True))
            return pessoas, bool(getattr(store, "cg_ativa", None)), bool(renpy.get_screen("choice"))

        def avanca(self):
            autopiloto.ap.pausado = False
            try:
                autopiloto._tick()
            finally:
                autopiloto.ap.pausado = True

        def filma(self):
            """Grava só os trechos em que a câmera anda ou o plano muda, com a hora no nome."""
            agora = _sa_time.time()
            fundo = renpy.get_attributes("bg", layer="master")
            if store.cam_ativo or fundo != self.fundo:
                self.fundo, self.ate = fundo, agora + 1.6
            filmando = agora < self.ate
            if filmando and agora - self.quadro >= 0.1:
                pasta = "%s/%s" % (_sa_os.environ["RW_SA_DIR"], self.cena.replace("@", "__"))
                if not _sa_os.path.isdir(pasta):
                    _sa_os.makedirs(pasta)
                with open("%s/%d.png" % (pasta, int(agora * 1000)), "wb") as f:
                    f.write(renpy.screenshot_to_bytes((960, 540)))
                self.quadro = agora
            if agora - self.avanco >= (2.6 if filmando else 0.3):
                self.avanco = agora
                self.avanca()

        def tick(self):
            if not self.cena or renpy.get_screen("main_menu") or renpy.context()._menu:
                return
            if _sa_os.environ.get("RW_SA_FILME"):
                self.filma()
                return
            agora = self.composicao()
            if agora != self.vista and (renpy.get_screen("say") or renpy.get_screen("choice")):
                self.espera += 1
                if self.espera < int(_sa_os.environ.get("RW_SA_ESPERA", "12")):
                    return
                pasta = "%s/%s" % (_sa_os.environ["RW_SA_DIR"], self.cena.replace("@", "__"))
                if not _sa_os.path.isdir(pasta):
                    _sa_os.makedirs(pasta)
                self.n += 1
                with open("%s/%03d.png" % (pasta, self.n), "wb") as f:
                    f.write(renpy.screenshot_to_bytes((1920, 1080)))
                self.vista, self.espera = agora, 0
                return
            self.espera = 0
            self.avanca()

    renpy._sa_capturas = SaudeCapturas()
    if _sa_os.environ.get("RW_SA_DIR"):
        config.periodic_callbacks.append(renpy._sa_capturas.tick)

testsuite saude_capturas:
    enabled False
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 400
            renpy._sa_grande = persistent.texto_maior
            persistent.texto_maior = bool(_sa_os.environ.get("RW_SA_GRANDE"))
            renpy.set_physical_size((1920, 1080))

    after testcase:
        python hide:
            renpy._sa_capturas.termina()
            persistent.texto_maior = renpy._sa_grande

    testcase cenas:
        parameter cena = __import__("os").environ.get("RW_SA_CENAS", "scene_3_reuniao_inicial").split(",")
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = renpy._sa_capturas.rota(cena)
        $ player_name = "Ana"
        # Sem retorno na pilha, o fim da cena volta ao menu em vez de seguir a história.
        $ renpy.set_return_stack([])
        # "rotulo@fundo" abre um trecho que conta com o fundo de quem chama (intermissões).
        if eval "@" in cena:
            $ renpy.scene()
            $ renpy.show("bg " + cena.split("@")[1])
        $ renpy._sa_capturas.comeca(cena)
        run Jump(cena.split("@")[0])
        pause 1.0
        pause until screen "main_menu"
        $ renpy._sa_capturas.termina()
