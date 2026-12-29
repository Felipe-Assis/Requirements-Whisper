import sys
from base import *
from PIL import ImageDraw
def grade(a,cx,k,arq,passo=50):
    im=Image.fromarray(a.clip(0,255).astype(np.uint8)).crop(cx);im=im.resize((int(im.width*k),int(im.height*k)),3);d=ImageDraw.Draw(im)
    for x in range((cx[0]//passo+1)*passo,cx[2],passo): d.line([((x-cx[0])*k,0),((x-cx[0])*k,im.height)],fill=(255,0,0) if x%100==0 else (255,160,160));d.text(((x-cx[0])*k+2,2),str(x),fill=(255,255,0))
    for y in range((cx[1]//passo+1)*passo,cx[3],passo): d.line([(0,(y-cx[1])*k),(im.width,(y-cx[1])*k)],fill=(255,0,0) if y%100==0 else (255,160,160));d.text((2,(y-cx[1])*k+2),str(y),fill=(255,255,0))
    im.save(W+"arte/"+arq)
if __name__=="__main__":
    n,arq,k=sys.argv[1],sys.argv[2],float(sys.argv[3]);grade(arte(n),tuple(map(int,sys.argv[4].split(","))),k,arq)
