from base import *
def fg(d,t,n):
    yy,xx=np.mgrid[0:900,0:1600]
    regiao=poli([(0,0),(600,0),(585,8),(545,8),(540,60),(425,75),(420,140),(375,255),(330,262),(290,270),(255,262),(235,225),(200,310),(165,395),(165,445),(80,468),(0,475)])>.5
    def folha(a):
        h=hsv(cv2.GaussianBlur(a,(0,0),.6));r,g,b=a[...,0],a[...,1],a[...,2]
        return (h[...,0]>12)&(h[...,0]<62)&(h[...,1]>85)&(g>b+12)
    f=(folha(d)|folha(t))&regiao
    # galhos: marrom escuro ligado as folhas
    h=hsv(d);gal=(d[...,0]>d[...,2]+8)&(d.mean(2)<135)&regiao&(h[...,1]>70)
    tronco=poli([(0,0),(150,0),(95,75),(72,150),(48,250),(44,330),(37,420),(28,560),(19,650),(18,760),(24,850),(32,900),(0,900)])>.5
    f=(f|gal|tronco).astype(np.uint8)
    f=cv2.morphologyEx(f,cv2.MORPH_CLOSE,np.ones((5,5)))
    k,l,s,_=cv2.connectedComponentsWithStats(f);
    for i in range(1,k):
        if s[i,4]<60:f[l==i]=0
    return cv2.GaussianBlur(f.astype(np.float32),(0,0),.8)
if __name__=="__main__":
    d,t,n=[arte("torre_vertice_exterior_"+x) for x in("manha","tarde","noite")]
    m=fg(d,t,n);sobre(d,m,(255,0,200),.75,"ver.png",(0,0,600,900))
