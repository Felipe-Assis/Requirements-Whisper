import os,numpy as np,cv2
from PIL import Image
G="C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper/game/images/"
W="X:/dev-tmp/requirements-whisper/evolucao-r5-20261229/vivo5/"
OFF={"torre_vertice_exterior":30,"empresa_exterior":80,"mercado_exterior":76,"cineclube_exterior":160,"cafe_esquina_exterior":80}
def arte(nome):
    """Arte do jogo cortada em 16:9 (sem mudar a proporcao) e levada a 1600x900, RGB float."""
    if nome=="copa":
        im=Image.open(G+"planos/copa_maquina_fundo.webp").convert("RGB").resize((1600,900),Image.LANCZOS)
    else:
        o=next(v for k,v in OFF.items() if nome.startswith(k))
        im=Image.open(G+"bg/"+nome+".png").convert("RGB").crop((0,o,1536,o+864)).resize((1600,900),Image.LANCZOS)
    return np.asarray(im).astype(np.float32)
def hsv(a): return cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32)
def poli(*ps,borda=0):
    m=np.zeros((900*4,1600*4),np.uint8)
    for p in ps: cv2.fillPoly(m,[np.int32(np.array(p)*4)],255)
    m=cv2.resize(m,(1600,900),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    return cv2.GaussianBlur(m,(0,0),borda) if borda else m
def sobre(a,m,cor=(255,0,80),f=.55,arq=None,cx=None,k=1):
    o=a*(1-m[...,None]*f)+np.array(cor,np.float32)*m[...,None]*f
    im=Image.fromarray(o.clip(0,255).astype(np.uint8))
    if cx: im=im.crop(cx); im=im.resize((int(im.width*k),int(im.height*k)),Image.LANCZOS)
    if arq: im.save(W+"arte/"+arq,quality=90)
    return im
