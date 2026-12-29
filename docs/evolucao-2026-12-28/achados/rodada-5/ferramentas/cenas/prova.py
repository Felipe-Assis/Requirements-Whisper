import sys,time,base64,io,numpy as np
sys.path.insert(0,"X:/dev-tmp/requirements-whisper/evolucao-r5-20261229")
from nav import Nav
from PIL import Image
URL="file:///X:/dev-tmp/requirements-whisper/evolucao-r5-20261229/teste-vivo5.html"
O="X:/dev-tmp/requirements-whisper/evolucao-r5-20261229/vivo5/cap/"
import os;os.makedirs(O,exist_ok=True)
class P:
    def __init__(s,porta=9510,extra=()): s.n=Nav(URL,1500,1000,porta,extra);time.sleep(1)
    def abre(s,id):
        s.n.js(f"document.getElementById('s-{id}').scrollIntoView()")
        for _ in range(80):
            if s.n.js(f"!!VIVO5.{id}.ok"):break
            time.sleep(.1)
        else: raise SystemExit("nao abriu "+id+str(s.n.log))
        s.n.js(f"VIVO5.{id}.fixo=1");time.sleep(.1)
    def passo(s,id,seg): s.n.js(f"(()=>{{for(let i=0;i<{round(seg*50)};i++)VIVO5.{id}.passo(.02)}})()")
    def toca(s,id,k): s.n.js(f"document.querySelector('#s-{id} [data-v={k}]').click()")
    def hora(s,id,h): s.n.js(f"(()=>{{const r=document.querySelector('#s-{id} [data-v=hora]');r.value={h};r.dispatchEvent(new Event('input',{{bubbles:true}}))}})()")
    def cap(s,id,nome=None):
        s.n.js(f"VIVO5.{id}.passo(0)")
        b=base64.b64decode(s.n.js(f"document.querySelector('#s-{id} canvas').toDataURL('image/png')").split(",")[1]);im=Image.open(io.BytesIO(b)).convert("RGB")
        if nome: im.save(O+nome+".png")
        return np.asarray(im).astype(np.float32)
