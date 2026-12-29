# Gera a página da rodada 10 (index.html) e a versão em texto. Rodar da raiz do repositório.
import re,json,os,html
D="docs/evolucao-2026-12-28/"; A=D+"achados/rodada-10/"; FE=A+"ferramentas/"
src=open(D+"rodada-9.html",encoding="utf8").read(); css=src[src.index("<style>")+7:src.index("</style>")]; js=src[src.rindex("<script>document"):src.rindex("</body>")]
g=open(D+"achados/rodada-5/ferramentas/pagina5.py",encoding="utf8").read()
exec(g[g.index("voto_n=[]"):g.index("VV=json")]); exec(g[g.index("def md(b):"):g.index('open(D+"propostas-rodada-5.md"')])
g=open(D+"achados/rodada-9/ferramentas/pagina9.py",encoding="utf8").read(); exec(g[g.index("def esc(v,t"):g.index("def viva(")])
NAV=[("",[("inicio","O que mudou")]),("Voz",[("entonacao","A entonação"),("vozes","As vozes trocadas"),("copa","Os garotos da copa"),("guia","Como gerar mais falas")]),("Joguinhos",[("frescobol","Frescobol com fases"),("pombo","Xô, Pombo! com mesas"),("joice","A Joice e os jogos"),("neide","O Jorge descobre")]),
("Decidir",[("duvidas","Dúvidas para você"),("decidi","O que resolvi sem perguntar"),("aprovado","Tudo o que já está aprovado"),("plano","O plano da execução"),("comecar","Posso começar?"),("fim","Suas respostas")])]
exec(open(FE+"textos10.py",encoding="utf8").read())
nav='<nav class="lado" aria-label="Nesta página"><details class="navm" open><summary>Nesta página</summary>'+"".join((f"<p>{t}</p>" if t else "")+"<ul>"+"".join(f'<li><a href="#{a}">{b}</a></li>' for a,b in l)+"</ul>" for t,l in NAV)+"</details></nav>"
js=js.replace("evolucao-r9","evolucao-r10"); assert "evolucao-r10" in js
ss="".join(f'<script src="prototipos/{x}.js"></script>' for x in("kit","kit4","vivo","vivo7","jogos10")); cc="".join(f'<link rel="stylesheet" href="prototipos/{x}.css">' for x in("kit","kit4","kit5","ideias5"))
H=f'<!DOCTYPE html>\n<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Rodada 10: entonação, vozes e joguinhos com fases</title>{cc}<style>{css}</style></head><body><div class="pag">{nav}<main>\n'+"".join(B)+f"\n</main></div><script>window.FORCA_LUZ=1.5</script>{ss}{js}</body></html>"
for q in re.findall(r'(?:href|src)=["\']([^"\']+)["\']',H):
    if q.startswith("#"): assert f'id="{q[1:]}"' in H,q
    elif not q.startswith("http") and not os.path.exists(D+q.split("#")[0]): print("FALTA",q)
for q in re.findall(r'data-ouve="\.\./([^"]+)"',H):
    if not os.path.exists(D+"vozes/"+q+".mp3"): print("FALTA ÁUDIO",q)
open(D+"index.html","w",encoding="utf8",newline="\n").write(H); print(len(H),len(voto_n),"votos")
t="".join(B[:-1]); t=re.sub(r'<div class="vozes">.*?</div><!--v-->',"<p>As falas estão na página, com botão para ouvir. Os arquivos ficam em `vozes/rodada-10/`.</p>",t,flags=re.S); t=md(t); t=re.sub(r"</?details>|</?summary>|</?small>|<!--v-->","",t)
open(D+"propostas-rodada-10.md","w",encoding="utf8",newline="\n").write("# Propostas da décima rodada, 29/12/2026\n\nMesmo conteúdo da [página](index.html), em texto. Nada foi implementado no jogo.\n"+t.rstrip()+"\n")
