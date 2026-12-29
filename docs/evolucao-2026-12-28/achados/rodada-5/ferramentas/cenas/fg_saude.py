from base import *
def fg(t):
    yy,xx=np.mgrid[0:900,0:1600]
    h=hsv(cv2.GaussianBlur(t,(0,0),.6));r,g,b=t[...,0],t[...,1],t[...,2]
    verde=(h[...,0]>18)&(h[...,0]<70)&(h[...,1]>70)&(g>b+10)
    # copa da esquerda: contra o ceu; a arvore atras (y>235) fica fora
    esq=poli([(0,0),(305,0),(312,190),(240,262),(205,232),(150,250),(112,238),(78,262),(60,240),(0,228)])>.5
    dirr=poli([(1200,0),(1600,0),(1600,185),(1440,195),(1385,200),(1300,165),(1262,110),(1200,50)])>.5
    ceu=(b>r+38)&(b>165)&(b>g+8)                 # perto do ceu limpo, tudo o que nao e ceu e palmeira
    alto=poli([(0,0),(306,0),(312,192),(312,266),(158,266),(158,245),(112,240),(101,264),(88,264),(80,252),(75,240),(0,226)])>.5
    f=(verde&esq)|(~ceu&alto)|(~ceu&dirr)
    tr=poli([(118,180),(156,180),(153,250),(153,400),(159,700),(160,790),(175,834),(98,834),(111,790),(117,600),(121,400),(122,240)],
            [(1447,60),(1492,60),(1488,250),(1492,600),(1498,800),(1517,887),(1435,887),(1449,800),(1451,500)],
            [(20,845),(85,814),(280,822),(205,853)],[(1366,866),(1555,873),(1582,900),(1382,900)])>.5
    tr|=poli([(0,0),(85,0),(40,30),(0,72)])>.5
    f=(f|tr).astype(np.uint8)
    f=cv2.morphologyEx(f,cv2.MORPH_CLOSE,np.ones((5,5)))
    k,l,s,_=cv2.connectedComponentsWithStats(f)
    for i in range(1,k):
        if s[i,4]<(4 if s[i,1]+s[i,3]<275 else 80):f[l==i]=0
    return f
if __name__=="__main__":
    t=arte("empresa_exterior_tarde");m=fg(t).astype(np.float32);sobre(t,m,(255,0,200),.75,"ver.png")
