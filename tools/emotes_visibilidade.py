"""Conferência estática: o personagem do emote está em cena naquela fala?

Percorre o arquivo da cena até a linha do momento, em ordem textual, aplicando
`scene` (limpa), `show <tag>` e `hide <tag>`. Ramos de menu são achatados, então
o resultado é uma conferência editorial, não prova de runtime (o runtime também
recusa emote sem o personagem visível).
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SHOW = re.compile(r"^\s*show\s+(\w+)")
SHOW_AS = re.compile(r"^\s*show\s+expression\s+.*\bas\s+(\w+)")
HIDE = re.compile(r"^\s*hide\s+(\w+)")
SCENE = re.compile(r"^\s*scene\b")
LABEL = re.compile(r"^label\s+")
# Helpers de cena que mostram personagens por Python (ex.: config.show / renpy.show).
PYSHOW = re.compile(r"""renpy\.show\(\s*["'](\w+)""")
FAVOR_PESSOA = re.compile(r"""favor_(?:historia_pessoa|pose)\(\s*["'](\w+)""")
CG_ON = re.compile(r"\bcg_mostrar\(")
CG_OFF = re.compile(r"\bcg_retirar\(")


def visible_at(relative, line):
    tags = set()
    cg = False
    lines = (ROOT / relative).read_text(encoding="utf-8").splitlines()[:line]
    for raw in lines:
        if LABEL.match(raw):
            tags, cg = set(), False
        elif SCENE.match(raw):
            tags = set()
        elif m := SHOW_AS.match(raw):
            tags.add(m[1])
        elif (m := SHOW.match(raw)) and m[1] not in ("screen", "layer", "expression"):
            tags.add(m[1])
        elif (m := HIDE.match(raw)) and m[1] not in ("screen", "layer"):
            tags.discard(m[1])
        else:
            for tag in PYSHOW.findall(raw):
                tags.add(tag)
            # Favores: a pessoa aparece como favor_pessoa; o runtime resolve
            # favor_<nome> para essa tag. Uma pessoa por vez.
            for nome in FAVOR_PESSOA.findall(raw):
                tags = {t for t in tags if not t.startswith("favor_")} | {"favor_" + nome}
            if CG_ON.search(raw):
                cg = True
            if CG_OFF.search(raw):
                cg = False
    return set() if cg else tags


if __name__ == "__main__":
    import sys
    for arg in sys.argv[1:]:
        relative, number = arg.rsplit(":", 1)
        print(arg, sorted(visible_at(relative, int(number))))
