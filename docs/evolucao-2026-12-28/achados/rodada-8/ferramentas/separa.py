# Separa as falas de personagem do roteiro em lotes para a revisão "para ser dita". Rodar da raiz. Saída: <pasta>/lote-N.tsv (arquivo, linha, quem, texto).
import re,glob,sys,json,collections
S=sys.argv[1]; C=set()
for a in glob.glob("game/**/*.rpy",recursive=True): C|=set(re.findall(r"^\s*(?:define|default)\s+(\w+)\s*=\s*Character\(",open(a,encoding="utf8").read(),re.M))
F=[]
for a in sorted(glob.glob("game/story/**/*.rpy",recursive=True)):
    a=a.replace("\\","/")
    for n,l in enumerate(open(a,encoding="utf8"),1):
        m=re.match(r'\s+(\w+)((?: [\w@-]+)*) "((?:[^"\\]|\\.)*)"',l)
        if m and m[1] in C: F.append((a[11:],n,m[1],m[3]))
def lote(a):
    if a.startswith("rota_startup/"): return "startup-a" if re.match(r"rota_startup/(st_0|st_1[0-2])",a) else "startup-b"
    if a.startswith("rota_corporativo/"): return "corp-a" if re.match(r"rota_corporativo/(co_0|co_1[0-2])",a) else "corp-b"
    if a.startswith("intermissoes/") and a.count("/")>1: return "inter-"+a.split("/")[1]
    if a.startswith("favores/"): return "favores-a" if a[8:10]<"10" else "favores-b"
    if a.startswith("act"): return "saude"
    return "cidade"
L=collections.defaultdict(list)
for f in F: L[lote(f[0])].append(f)
for k,v in L.items():
    open(f"{S}/{k}.tsv","w",encoding="utf8",newline="\n").write("\n".join("\t".join(map(str,x)) for x in v)+"\n"); print(k,len(v),"com nome de quem joga:",sum("[player_name" in x[3] for x in v),sorted({x[0] for x in v})[:3])
print(len(F))
