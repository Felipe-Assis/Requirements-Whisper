"""Cenas do roteiro que nenhuma partida visitou. Uso: cenas_sem_visita.py <projeto> <relatorio.json>..."""
import collections, glob, json, os, re, sys
J = sys.argv[1]
vis = collections.Counter()
for g in sys.argv[2:]:
    for f in glob.glob(g):
        vis.update(json.load(open(f, encoding="utf-8")).get("cenas_visitadas", ()))
labs = {}
for p in glob.glob(J + "/game/story/**/*.rpy", recursive=True):
    for m in re.finditer(r"^label (\w+)", open(p, encoding="utf-8-sig").read(), re.M):
        labs[m[1]] = os.path.relpath(p, J + "/game/story").replace("\\", "/")
c = collections.defaultdict(list)
for l, arq in labs.items():
    if not vis[l]:
        c[arq].append(l)
print(len(labs), "cenas;", sum(map(len, c.values())), "sem visita")
for k, v in sorted(c.items(), key=lambda x: -len(x[1])):
    print(len(v), k, *v)
