from torre import *
mv0=np.clip(cv2.GaussianBlur(vid.astype(np.float32),(0,0),.7)*1.6-.6,0,1)
WC=np.array([212,222,236],np.float32)
def limpa(a,k):
    """Vidro sem a nuvem pintada: tira o branco onde e pouco; onde e muito, usa a cor do proprio andar."""
    k=cv2.GaussianBlur(k,(0,0),1.2);quente=((a[...,0]-a[...,2])>6)
    w=((vid>0)&(k<.14)&~cv2.dilate(quente.astype(np.uint8),np.ones((5,5))).astype(bool)&(np.abs(np.gradient(faces)[1])<.1)).astype(np.float32)
    lado=(xx>806).astype(np.float32);g0=np.zeros_like(a)
    for L in(1-lado,lado):
        ww=w*L;s=dict(sigmaX=26,sigmaY=5)
        den=cv2.GaussianBlur(ww,(0,0),**s)+1e-4
        g0+=(cv2.GaussianBlur(a*ww[...,None],(0,0),**s)/den[...,None])*L[...,None]
    g0*=(1-.22*cx[...,None])
    ku=np.minimum(k,.55)[...,None];u=((a-WC*ku)/(1-ku)).clip(0,255)
    f=np.clip((k-.22)/.25,0,1)[...,None]
    r=u*(1-f)+g0*f
    m=(mv0*np.clip(k/.06,0,1)*(1-cv2.GaussianBlur(quente.astype(np.float32),(0,0),1.5)))[...,None]
    return a*(1-m)+r*m
cA,cB=limpa(d,aA),limpa(t,aB)
if __name__=="__main__":
    c=(505,80,915,740);f=lambda a:Image.fromarray(a.clip(0,255).astype(np.uint8)).crop(c)
    Image.fromarray(np.hstack([f(d),f(cA),f(t),f(cB)])).save(W+"arte/ver.png")
