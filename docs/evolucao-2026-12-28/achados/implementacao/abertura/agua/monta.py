import base64,io,json,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
sys.path.insert(0,"."); from beira import G
def b64(im,f,**k):
    b=io.BytesIO(); im.save(b,f,**k); return "data:image/%s;base64,"%f.lower()+base64.b64encode(b.getvalue()).decode()
V={"manha":(1610,120,(1,.98,.92),7.5),"tarde":(1600,150,(1,.97,.88),7.5),"noite":(1420,190,(1,.78,.42),8.5),"orla":(856,60,(1,.80,.45),7.0)}
J=[(560,300),(640,354),(660,375),(672,400),(695,425),(700,455),(693,482),(672,505),(668,555),(673,600),(694,650),(705,720),(708,765),(727,800),(730,832),(718,852),(720,900),(728,941),(560,941)]
O={}
for k,(f,h,e,d) in G.items():
    im=Image.open(f).convert("RGB"); W,H=im.size
    x=np.arange(W); ex,ey=zip(*e); dx,dy=zip(*d)
    E=np.interp(x,ex,ey,left=0,right=ey[-1]); D=np.interp(x,dx,dy)
    # nas pontas a onda morre aos poucos
    D=E+(D-E)*np.clip((x-ex[0])/70.,0,1)
    g=np.exp(-(np.arange(-120,121)/50.)**2/2); g/=g.sum()
    i0=int(ex[0]); v=E[i0:]; f_=np.convolve(np.r_[2*v[0]-v[120:0:-1],v,2*v[-1]-v[-2:-122:-1]],g,"valid"); S_=E.copy(); S_[i0:]=f_
    D=D-E+S_
    a=np.zeros((2,W,4),np.uint8)
    for l,j,v in ((0,0,S_),(0,2,np.maximum(D,0)),(1,0,E)):
        q=np.round(np.maximum(v,0)*32).astype(int); a[l,:,j]=q>>8; a[l,:,j+1]=q&255
    m=Image.new("L",(W//2,H//2),0)
    if k=="orla": ImageDraw.Draw(m).polygon([(a_/2,b_/2) for a_,b_ in J],fill=255); m=m.filter(ImageFilter.GaussianBlur(.8))
    s,l,b,p=V[k]
    O[k]=dict(img=b64(im,"JPEG",quality=91),beira=a.ravel().tolist(),corpo=b64(m,"PNG"),w=W,h=H,horiz=h,sol=s,solL=l,brilho=b,per=p)
open("mar.js","w",encoding="utf8").write("window.MAR_FS="+json.dumps(open("mar.glsl",encoding="utf8").read())+";\nwindow.MAR="+json.dumps(O,separators=(",",":"))+";\n"+open("motor.js",encoding="utf8").read())
