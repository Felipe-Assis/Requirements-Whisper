# Confere o plano contra o registro de decisões: códigos, suítes, links. Uso: python confere-plano.py (da raiz do repositório)
import re,glob,os,sys
D="docs/evolucao-2026-12-28/"; P="docs/plans/2026-12-29-evolucao-implementacao.md"
d=open(D+"decisoes.md",encoding="utf8").read(); p=open(P,encoding="utf8").read(); m=open(D+"achados/rodada-6/mapa-tecnico.md",encoding="utf8").read()
cods=[c for c in dict.fromkeys(re.findall(r"^\| ([JCTMVHDE]\d\d) \|",d,re.M)) if c!="D00"]+["D%d"%i for i in range(1,13)]
ondas=p[p.index("## Ondas"):p.index("## Riscos")]; tem=lambda c,s:re.search(r"\b%s\b"%c,s)
ruim=0
for nome,s in(("ondas do plano",ondas),("mapa técnico",m)):
    f=[c for c in cods if not tem(c,s)]; ruim+=len(f); print(nome,"sem:",f or "nenhum")
lin=[l for l in ondas.splitlines() if re.match(r"\| \d[A-E] ",l)]; dono={}
for l in lin:
    for c in set(re.findall(r"\b[JCTMVHDE]\d{1,2}\b",l.split("|")[2])): dono.setdefault(c,[]).append(l[2:4])
print("em mais de uma frente:",{c:v for c,v in dono.items() if len(v)>1}); print("sem linha de frente:",[c for c in cods if c not in dono])
su=set(re.findall(r"^testsuite (\w+)","\n".join(open(f,encoding="utf8").read() for f in glob.glob("game/tests/**/*.rpy",recursive=True)),re.M))
ci=set(x for b in re.findall(r"[Ss]uítes:?([^\n]*)",ondas) for x in re.findall(r"`([a-z0-9_]+)`",b)); f=sorted(ci-su); ruim+=len(f); print(len(ci),"suítes citadas; inexistentes:",f or "nenhuma")
q=[l for l in re.findall(r"\]\(([^)#]+)",p) if not l.startswith("http") and not os.path.exists(os.path.join("docs/plans",l))]; print("links quebrados:",q or "nenhum")
sys.exit(bool(ruim))
