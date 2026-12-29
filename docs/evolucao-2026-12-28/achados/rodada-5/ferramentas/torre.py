from base import *
from scipy import ndimage as nd
d,t,n=[arte("torre_vertice_exterior_"+x) for x in("manha","tarde","noite")]
yy,xx=np.mgrid[0:900,0:1600].astype(np.float32)
# ---- vidros da torre: azul na tarde (sem piso aceso), dentro das duas faces
faces=poli([(531,133),(660,117),(797,100),(799,686),(601,684),(578,694),(524,698)],[(815,120),(899,160),(899,726),(813,726)])
nb=cv2.GaussianBlur(n,(0,0),.7);hn=hsv(nb);ln=nb.mean(2);tb=cv2.GaussianBlur(t,(0,0),.6)
pedra=((ln>72)&(ln<185)&(hn[...,1]<98)&(nb[...,0]>nb[...,2])).astype(np.uint8)   # frente: laje a noite, cinza-quente
pedra=cv2.morphologyEx(pedra,cv2.MORPH_OPEN,np.ones((3,9)))
azul=((tb[...,2]-tb[...,0])>10)|((tb[...,1]-tb[...,0])>10)                       # lado: vidro azul ou arvore refletida
vid=(np.where(xx<806,pedra==0,azul)&(faces>.5)).astype(np.uint8)
vid=cv2.morphologyEx(vid,cv2.MORPH_CLOSE,np.ones((3,3)));vid=cv2.morphologyEx(vid,cv2.MORPH_OPEN,np.ones((5,5)))
# folha das arvores da calcada na frente da face direita (verde-claro na manha)
h=hsv(d);folha=((h[...,0]>22)&(h[...,0]<48)&(h[...,1]>95)&(yy>520)&((xx>880)|(xx<540))).astype(np.uint8)
vid[cv2.dilate(folha,np.ones((5,5)))>0]=0
# caixilhos: linhas verticais escuras na media da manha e da tarde
gl=(d.mean(2)+t.mean(2))/2
cx=nd.maximum_filter1d(gl,7,axis=1);cx=nd.minimum_filter1d(cx,7,axis=1)-gl
cx=nd.uniform_filter1d(cx,15,axis=0);cx=np.clip((cx-4)/8,0,1)
mv=cv2.GaussianBlur(vid.astype(np.float32),(0,0),.7)
mv=np.clip(mv*1.6-.6,0,1)*(1-.85*cx)
# ---- quanto de nuvem ja esta pintado em cada vidro
def nuvem(a):
    b=cv2.GaussianBlur(a,(0,0),1.6);r,g,z=b[...,0],b[...,1],b[...,2]
    k=np.clip((r-88)/(205-88),0,1)*np.clip((z-r+16)/12,0,1)*(vid>0)
    return k
aA,aB=nuvem(d),nuvem(t)
# preenche os vaos (lajes e caixilhos) para a nuvem poder andar por tras deles
def cheia(k):
    w=(vid>0).astype(np.float32);s=6
    return cv2.GaussianBlur(k*w,(0,0),s)/(cv2.GaussianBlur(w,(0,0),s)+1e-3)*(poli([(500,80),(920,80),(920,740),(500,740)],borda=6))
if __name__=="__main__":
    Image.fromarray(np.hstack([sobre(d,mv,cx=(505,80,915,740)),sobre(d,aA,(255,0,0),.9,cx=(505,80,915,740)),sobre(t,aB,(255,0,0),.9,cx=(505,80,915,740))])).save(W+"arte/ver.png")
