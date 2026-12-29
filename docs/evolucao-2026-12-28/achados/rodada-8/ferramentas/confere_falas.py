# Confere um lote revisado: python confere_falas.py <lote.tsv> <lote.jsonl>. Rodar da raiz do repositório.
# Cada linha do jsonl: {"a":arquivo,"n":linha,"depois":texto,"nota":opcional}. Só as falas que mudam. "depois":"" não é aceito.
import sys,json,re,collections
B={}
for l in open(sys.argv[1],encoding="utf8"):
    a,n,q,t=l.rstrip("\n").split("\t"); B[(a,int(n))]=(q,t)
FORMAL={"co_legado","co_mentora","co_qualidade","doutora_1"}; E=[];A=[];N=[];vis=set()
num=lambda t:sorted(re.findall(r"\d+",t)); tg=lambda t:sorted(re.findall(r"\[(?!player_name)[^\]]*\]",t)); st=lambda t:sorted(re.findall(r"\{[^}]*\}",t))
for i,l in enumerate(open(sys.argv[2],encoding="utf8"),1):
    if not l.strip(): continue
    try: x=json.loads(l)
    except Exception as e: E.append(f"{i}: json {e}"); continue
    k=(x["a"],x["n"]); d=x["depois"]
    if k not in B: E.append(f"{i}: {k} não existe no lote"); continue
    if k in vis: E.append(f"{i}: {k} repetida")
    vis.add(k); q,t=B[k]; o=f"{k[0]}:{k[1]}"
    if d==t: E.append(f"{o}: igual ao original")
    if not d.strip(): E.append(f"{o}: vazia")
    if tg(d)!=tg(t) and not x.get("nota"): E.append(f"{o}: nomes entre colchetes mudaram, explique em nota {tg(t)} -> {tg(d)}")
    if st(d)!=st(t): E.append(f"{o}: marcas {{}} mudaram {st(t)} -> {st(d)}")
    if num(d)!=num(t) and not x.get("nota"): E.append(f"{o}: números mudaram, explique em nota")
    if re.search(r'(?<!\\)"',d): E.append(f"{o}: aspas sem barra")
    if len(re.findall(r"(?<!%)%(?!%)",d))>len(re.findall(r"(?<!%)%(?!%)",t)): E.append(f"{o}: use %% ou \\% como no original")
    if "—" in d or ";" in d: A.append(f"{o}: travessão ou ponto e vírgula")
    if len(re.sub(r"\{[^}]*\}|\[[^\]]*\]","",d))>240: A.append(f"{o}: {len(d)} caracteres, divida ou encurte")
    if q in FORMAL and re.search(r"\b(tá|tô|tava|pra|pro|pras|pros)\b",d,re.I): E.append(f"{o}: {q} usa 'está' e 'para'")
    N.append((q,t,d))
tot=len(B); print(f"{len(N)} de {tot} mudam ({100*len(N)//tot}%)")
c=lambda r,j:sum(bool(re.search(r,x[j],re.I)) for x in N)
for n,r in(("né",r"\bné\b"),("olha",r"\bolha\b"),("então",r"\bentão\b"),("aí",r"\baí\b"),("viu?",r"\bviu\?"),("tipo",r"\btipo\b"),("pronto",r"\bpronto\b"),("ué",r"\bué\b"),("exclamação","!"),("está",r"\b(está|estou|estava)\b"),("tá",r"\b(tá|tô|tava)\b")): print(f"  {n}: {c(r,1)} -> {c(r,2)}")
print("com nome de quem joga, ainda:",sum("[player_name" in x[2] for x in N),"| lote:",sum("[player_name" in t for _,t in B.values()))
print("AVISOS",len(A),*A[:15],sep="\n  "); print("ERROS",len(E),*E[:40],sep="\n  ")
