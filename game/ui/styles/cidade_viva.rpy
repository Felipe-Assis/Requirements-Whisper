# cidade_viva.rpy
# -------------------------------
# CIDADE VIVA: como um plano da cidade se move na tela
# -------------------------------
# Cada plano (data/cidade_viva.rpy) é uma arte com três profundidades: a cena, a
# chuva e quem cruza perto da câmera. Tudo para com "Movimento: não" ou com as
# transições desligadas, e também nas pausas dos lugares vivos (rw_movimento_parar).

init 1 python:
    # O cartão da semana mostra um plano destes; a tela dele não pede leitura longa nem resposta.
    RW_MOVIMENTO_SEGUE.add("im_indicador_dia")

    def _cidade_suave(x):
        return .5 - math.cos(math.pi * max(0.0, min(1.0, x))) / 2

    # Altura do balanço no fim de cada trecho, em segundos e pixels.
    CIDADE_BALANCO = ((.45, 2.0), (.35, -1.5), (.60, 1.0), (.50, -2.0))

    def cidade_balanco(t):
        """Quem está dentro do ônibus ou do metrô balança com ele."""
        antes = CIDADE_BALANCO[-1][1] if t >= 1.9 else 0.0
        t %= 1.9
        for dura, y in CIDADE_BALANCO:
            if t < dura:
                return antes + (y - antes) * _cidade_suave(t / dura)
            t, antes = t - dura, y
        return antes

    class RwRua(RwVivo):
        """Um plano da cidade. O tempo é o dos lugares vivos: para com as mesmas pausas e segue de onde estava."""
        nosave = RwVivo.nosave + ["comeco", "visto", "lido", "acabou"]
        comeco = visto = lido = None
        acabou = False
        ate = property(lambda self: 0 if self.acabou else 1e9)
        # A câmera anda por nove segundos; quem passa cruza em 3,4.
        CAMERA, PASSA = 9.0, 3.4

        def __init__(self, pid, **properties):
            p = CIDADE_PLANOS[pid]
            arte = cidade_arquivo(pid)
            if p.get("poente"):
                arte = ConditionSwitch("sol_baixo() or time_period() == 'noite'", arte, "True", cidade_arquivo(pid + "_dia"))
            elif p.get("dourada"):
                arte = ConditionSwitch("sol_baixo() or time_period() == 'noite'", cidade_arquivo(pid + "_poente"), "True", arte)
            super(RwRua, self).__init__(cidade_arquivo(pid), parado=Transform(arte, xysize=(1920, 1080)), **properties)
            self.pid = pid
            self.pessoa = None
            if p.get("passa"):
                self.pessoa = Transform("images/cidade/passante_%s.webp" % CIDADE_PASSANTES[p["passa"]][0], zoom=1.1, blur=8.0,
                    matrixcolor=TintMatrix("#5d668c" if p["luz"] == ("noite",) else "#c4c6d2"))

        def programas(self):
            return ()

        def figuras(self):
            return []

        def visit(self):
            return [self.parado] + ([self.pessoa] if self.pessoa else [])

        def render(self, width, height, st, at):
            # A mesma imagem serve a todas as vezes em que o plano aparece: st menor é outra vez.
            if self.visto is None or st < self.visto:
                self.comeco = None
            self.visto = st
            return super(RwRua, self).render(width, height, st, at)

        def onde(self, t):
            """Zoom e canto da arte no instante t."""
            p = CIDADE_PLANOS[self.pid]
            passo = _cidade_suave(t / self.CAMERA)
            x, y, z = [a + (b - a) * passo for a, b in zip(p["olhar"][:3], p["olhar"][3:])]
            x, y = x * 1920 * (1 - z), y * 1080 * (1 - z)
            if p.get("dentro"):
                z, x, y = z * 1.012, x * 1.012 - 11.52, y * 1.012 - 6.48 + cidade_balanco(t)
            return z, x, y

        def poe(self, rv, escala, tempo):
            if self.comeco is None:
                self.comeco = tempo
            self.lido = t = tempo - self.comeco
            p = CIDADE_PLANOS[self.pid]
            z, x, y = self.onde(t)
            cena = renpy.Render(1920 * z, 1080 * z)
            cena.zoom(z, z)
            cena.blit(renpy.render(self.parado, 1920, 1080, self.desde, self.desde), (0, 0))
            rv.subpixel_blit(cena, (x, y))
            if self.pessoa and t < self.PASSA:
                _arquivo, x0, x1 = CIDADE_PASSANTES[p["passa"]]
                pessoa = renpy.render(self.pessoa, 1920, 1080, 0, 0)
                rv.subpixel_blit(pessoa, (x0 + (x1 - x0) * t / self.PASSA, 1340 - pessoa.height - 9 * (.5 - math.cos(math.pi * t / .28) / 2)))
            self.acabou = t >= self.CAMERA and not p.get("dentro")
