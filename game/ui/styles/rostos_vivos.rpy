# rostos_vivos.rpy
# -------------------------------
# ROSTOS VIVOS: piscar e mexer a boca em cima do desenho original
# -------------------------------
# data/rostos.json diz, para cada sprite, onde ficam os recortes dos olhos
# fechados e da boca trocada (gerados por tools/rostos/). Toda imagem declarada
# que use um desses arquivos vira um RostoVivo sozinha: cenas, apelidos de pose
# e figurinos não precisam mudar. Sprite sem entrada no JSON continua parado.
# Quem mostra o arquivo direto, sem imagem declarada, chama rosto_vivo(arquivo).
# Os colegas dos favores dividem o tag favor_pessoa: "quem" é o id de quem fala.
#
# Piscar: intervalos sorteados por personagem, às vezes duplo. A agenda é da
# personagem e não da pose, então trocar de expressão não recomeça o piscar.
# Quem só mostrava os dentes cerrados tem uma forma a mais (ver RostoVivo.formas),
# e a fala passa a alternar fechada e aberta, com os dentes de vez em quando.
# Boca: só na fala da própria personagem e pelo tempo de dizer o texto; depois
# volta ao desenho original, mesmo com a caixa ainda aberta.
# "Movimento dos personagens: não" mostra só o desenho original.

init -1 python:
    import bisect as _rv_bisect
    import json as _rv_json
    import random as _rv_random
    import re as _rv_re

    def _rv_agenda(semente, ciclo, inicio, trechos):
        """Instantes, em ordem, em que o estado alterna (ímpar = trocado)."""
        r = _rv_random.Random(semente)
        t, instantes = r.uniform(*inicio), []
        while t < ciclo:
            for parado in trechos(r):
                instantes.append(t)
                t += parado
        # Termina no estado original para o ciclo emendar sem salto.
        return instantes[:len(instantes) // 2 * 2]

    def _rv_piscadas(r):
        fechado = 0.13
        if r.random() < 0.18:
            return (fechado, 0.14, fechado, r.uniform(2.6, 6.4))
        return (fechado, r.uniform(2.2, 6.4))

    def _rv_estado(agenda, ciclo, t):
        """(trocado?, segundos até a próxima mudança)."""
        t %= ciclo
        i = _rv_bisect.bisect_right(agenda, t)
        return i % 2 == 1, (agenda[i] if i < len(agenda) else ciclo + agenda[0]) - t

    def _rv_fala_formas(ciclo):
        """[(instante, forma)] da fala com três formas: f fechada, a aberta, d dentes."""
        r = _rv_random.Random(11)
        t, formas, antes = 0.06, [(0.0, "f")], "f"
        while t < ciclo - 0.2:
            # Os dentes só aparecem de passagem, depois da boca aberta.
            forma = {"f": "a", "d": "f"}.get(antes) or ("d" if r.random() < 0.35 else "f")
            formas.append((t, forma))
            t += {"f": r.uniform(0.09, 0.2), "a": r.uniform(0.1, 0.18), "d": r.uniform(0.07, 0.1)}[forma]
            antes = forma
        formas.append((t, "f"))
        return formas

    class RostoVivo(renpy.Displayable):
        PISCAR = 90.0
        FALAR = 8.0
        fala_agenda = _rv_agenda(7, FALAR - 0.4, (0.05, 0.1), lambda r: (r.uniform(0.09, 0.17), r.uniform(0.08, 0.2)))
        fala_formas = _rv_fala_formas(FALAR)
        # (início, duração) da fala atual. Na classe: não entra em save nem rollback.
        fala = (0.0, 0.0)
        falante = None
        quem = None

        def __init__(self, arquivo, pecas, tag=None, quem=None, **kwargs):
            super(RostoVivo, self).__init__(**kwargs)
            self.filename = arquivo
            self.tag = tag
            self.quem = quem
            self.base = Image(arquivo)
            self.encaixar(pecas)
            self.agenda = _rv_agenda(quem or tag or arquivo, self.PISCAR - 7, (0.8, 4.0), _rv_piscadas)

        def __setstate__(self, estado):
            # O save guarda o rosto da versão em que foi feito: as peças são sempre as de hoje.
            super(RostoVivo, self).__setstate__(estado)
            self.encaixar(ROSTOS.get(self.filename) or {})

        def encaixar(self, pecas):
            self.pecas = {nome: (Image(p["arquivo"]), tuple(p["pos"])) for nome, p in pecas.items()}
            # Recorte de cada forma (None é o desenho original). Sem forma a mais, a boca só alterna.
            self.formas = None
            if "boca_aberta" in self.pecas:
                self.formas = {"f": "boca", "a": "boca_aberta", "d": None}
            elif "boca_dentes" in self.pecas:
                self.formas = {"f": None, "a": "boca", "d": "boca_dentes"}

        def fala_dela(self):
            if self.quem:
                falante = RostoVivo.falante
                if falante == self.quem:
                    return True
                if falante and falante.startswith("favor_"):
                    return False
            return bool(self.tag) and renpy.get_say_image_tag() == self.tag

        def trocas(self, agora):
            """(peças à mostra, segundos até mudar ou None se nada vai mudar)."""
            # Na pausa dramática só quem fala mexe o rosto.
            if not persistent.vida_movimento or (store.rw_pausa and not self.fala_dela()):
                return [], None
            mostra, espera = [], None
            if "olhos" in self.pecas:
                fechado, espera = _rv_estado(self.agenda, self.PISCAR, agora)
                if fechado:
                    mostra.append("olhos")
            inicio, duracao = RostoVivo.fala
            t = agora - inicio
            if "boca" in self.pecas and 0 <= t < duracao and self.fala_dela():
                if self.formas:
                    i = _rv_bisect.bisect_right(self.fala_formas, (t, "z")) - 1
                    peca = self.formas[self.fala_formas[i][1]]
                    falta = (self.fala_formas[i + 1][0] if i + 1 < len(self.fala_formas) else self.FALAR) - t
                else:
                    trocada, falta = _rv_estado(self.fala_agenda, self.FALAR, t)
                    peca = "boca" if trocada else None
                if peca:
                    mostra.append(peca)
                falta = min(falta, duracao - t)
                espera = falta if espera is None else min(espera, falta)
            return mostra, espera

        def render(self, width, height, st, at):
            base = renpy.render(self.base, width, height, st, at)
            rv = renpy.Render(*base.get_size())
            rv.blit(base, (0, 0))
            mostra, espera = self.trocas(renpy.display.interface.frame_time)
            for nome in mostra:
                peca, pos = self.pecas[nome]
                rv.blit(renpy.render(peca, width, height, st, at), pos)
            if espera is not None:
                renpy.redraw(self, max(espera, 0.01))
            return rv

        def per_interact(self):
            # Uma fala começou ou terminou, ou a preferência mudou.
            renpy.redraw(self, 0)

        def visit(self):
            return [self.base] + [peca for peca, _pos in self.pecas.values()]

    def rosto_fala(event, interact=True, what=None, **kwargs):
        if event == "begin" and interact:
            letras = len(_rv_re.sub(r"\{[^}]*\}", "", what or ""))
            segundos = letras * 0.06
            if _preferences.text_cps:
                segundos = max(segundos, letras / float(_preferences.text_cps))
            RostoVivo.falante = renpy.store._last_say_who
            RostoVivo.fala = (renpy.display.core.get_time(), min(RostoVivo.FALAR, max(0.6, segundos)))

    config.all_character_callbacks.append(rosto_fala)

    ROSTOS = _rv_json.loads(renpy.file("data/rostos.json").read().decode("utf-8"))

    def rosto_vivo(arquivo, tag=None, quem=None):
        """O sprite com rosto vivo, ou a imagem comum se não houver recortes."""
        pecas = ROSTOS.get(arquivo)
        return RostoVivo(arquivo, pecas, tag, quem) if pecas else Image(arquivo)

# Depois de todas as declarações "image" (init 500).
init 900 python hide:
    for nome in renpy.list_images():
        imagem = renpy.get_registered_image(nome)
        if isinstance(imagem, renpy.display.im.Image) and imagem.filename in ROSTOS:
            renpy.image(nome, rosto_vivo(imagem.filename, nome.split()[0]))
