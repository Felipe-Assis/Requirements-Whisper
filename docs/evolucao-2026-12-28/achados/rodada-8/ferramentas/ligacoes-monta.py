# Reduz os retratos e fundos do jogo e junta tudo com ligacoes-fonte.js em prototipos/ligacoes8.js. uso: python ligacoes-monta.py
import base64,io,json,os
from PIL import Image
A=os.path.dirname(os.path.abspath(__file__)); D=A+"/../../.."; G=D+"/../../game/images/"; o={}
def poe(n,i,q):
    b=io.BytesIO(); i.save(b,"WEBP",quality=q,method=6); o[n]="data:image/webp;base64,"+base64.b64encode(b.getvalue()).decode()
P="characters/%s/portrait.png"
for n,p in {"rafa":P%"amigo","davi":P%"st_mobile","vini":P%"st_ceo","jorge":P%"co_legado","cesar":P%"developer_test","heitor":P%"developer_project","ingrid":P%"co_qualidade","lorena":"evolucao/harmonizacao/lorena_portrait.png"}.items():
    i=Image.open(G+p).convert("RGBA"); i.thumbnail((420,420)); poe(n,i,74)
poe("cozinha",Image.open(G+"favores/bg/republica_cozinha_noite.png").convert("RGB").resize((1200,800)),70)
i=Image.open(G+"characters/joice/colher_thinking.png").convert("RGBA"); i=i.crop(i.getbbox()); i.thumbnail((700,1000)); poe("colher",i,76)
s=open(A+"/ligacoes-fonte.js",encoding="utf8").read().replace("/*L8IMG*/","const L8IMG="+json.dumps(o,separators=(",",":"))+";",1)
open(D+"/prototipos/ligacoes8.js","w",encoding="utf8",newline="\n").write(s); print(len(s)//1024,"KB")
