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


def visible_at(relative, line):
    tags = set()
    lines = (ROOT / relative).read_text(encoding="utf-8").splitlines()[:line]
    for raw in lines:
        if LABEL.match(raw):
            tags = set()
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
    return tags


if __name__ == "__main__":
    import sys
    for arg in sys.argv[1:]:
        relative, number = arg.rsplit(":", 1)
        print(arg, sorted(visible_at(relative, int(number))))
