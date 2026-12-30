# Acha a beira da espuma e o limite da areia molhada, coluna por coluna.
import numpy as np
from PIL import Image, ImageDraw
R="C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper/game/images/"
A=(700,300); B=(560,300)
def pts(o,l): return [(x+o[0],y+o[1]) for x,y in l]
G={
"manha":(R+"evolucao/cidade/praia_areia_manha.png",366,
  pts(A,[(104,133),(130,152),(200,180),(300,207),(400,226),(500,245),(600,264),(700,285),(800,306),(900,328),(971,338)]),
  pts(A,[(60,140),(100,185),(150,215),(250,252),(400,295),(550,330),(700,362),(800,385),(900,408),(971,425)])),
"orla":(R+"cgs/encontro_orla.png",354,
  pts(B,[(110,207),(200,234),(290,264),(390,292),(480,318),(500,342),(590,365),(600,382),(700,413),(770,435),(820,460),(900,489),(1000,519),(1111,556)]),
  pts(B,[(110,285),(200,322),(300,365),(420,410),(500,450),(600,480),(700,510),(800,545),(900,590),(1000,620),(1111,650)])),
}
G["tarde"]=(R+"evolucao/cidade/praia_areia_tarde.png",)+G["manha"][1:]
G["noite"]=(R+"evolucao/cidade/praia_areia_noite.png",)+G["manha"][1:]
if __name__=="__main__":
    for k,(f,h,e,d) in G.items():
        im=Image.open(f).convert("RGB"); dr=ImageDraw.Draw(im)
        dr.line(e,fill=(255,0,0),width=1); dr.line(d,fill=(0,80,255),width=1); dr.line([(0,h),(1671,h)],fill=(255,0,255))
        im.crop((640,330,1672,941)).save("g_%s.png"%k)
