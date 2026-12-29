import sys
from PIL import Image
import numpy as np
O="X:/dev-tmp/requirements-whisper/evolucao-r5-20261229/vivo5/cap/"
def folha(id,ks,arq,cx=None,k=.6,cols=2):
    ims=[Image.open(O+f"{id}_{q}.png") for q in ks]
    if cx: ims=[i.crop(cx) for i in ims]
    ims=[i.resize((int(i.width*k),int(i.height*k)),Image.LANCZOS) for i in ims];w,h=ims[0].size
    o=Image.new("RGB",(w*cols,h*-(-len(ims)//cols)))
    for n,i in enumerate(ims):o.paste(i,(n%cols*w,n//cols*h))
    o.save(O+arq)
if __name__=="__main__":
    a=sys.argv;folha(a[1],a[2].split(","),a[3],tuple(map(int,a[4].split(","))) if a[4]!="-" else None,float(a[5]),int(a[6]))
