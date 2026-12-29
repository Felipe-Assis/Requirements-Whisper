# Navegador sem janela por CDP. n=Nav(url,w,h,porta); n.js(expr); n.foto(arq); n.log; n.fecha(). Uma porta por processo. Perfil temporário em RW_TMP.
import subprocess,json,time,base64,urllib.request,os,shutil,glob,websocket
EXE=sorted(glob.glob(os.path.expanduser("~/AppData/Local/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-win64/chrome-headless-shell.exe")))[-1]
T=os.environ.get("RW_TMP","X:/dev-tmp/requirements-whisper/evolucao-r8-20261229")+"/"
class Nav:
    def __init__(s,url,w=1500,h=1000,porta=9500):
        s.d=T+"nav%d"%porta; shutil.rmtree(s.d,ignore_errors=True)
        s.p=subprocess.Popen([EXE,f"--remote-debugging-port={porta}","--remote-allow-origins=*","--use-angle=d3d11","--enable-gpu","--ignore-gpu-blocklist",f"--user-data-dir={s.d}",f"--window-size={w},{h}","--autoplay-policy=no-user-gesture-required","--mute-audio","about:blank"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
        for _ in range(80):
            try: t=json.load(urllib.request.urlopen(f"http://127.0.0.1:{porta}/json")); break
            except Exception: time.sleep(.15)
        s.ws=websocket.create_connection([x for x in t if x["type"]=="page"][0]["webSocketDebuggerUrl"],timeout=40); s.n=0; s.log=[]
        s.cmd("Runtime.enable"); s.cmd("Page.enable"); s.cmd("Log.enable"); s.cmd("Emulation.setDeviceMetricsOverride",width=w,height=h,deviceScaleFactor=1,mobile=w<600); s.cmd("Page.navigate",url=url)
    def cmd(s,m,**p):
        s.n+=1; k=s.n; s.ws.send(json.dumps(dict(id=k,method=m,params=p)))
        while 1:
            r=json.loads(s.ws.recv())
            if r.get("method") in("Runtime.exceptionThrown","Log.entryAdded"): s.log.append(json.dumps(r["params"])[:600])
            if r.get("method")=="Runtime.consoleAPICalled" and r["params"]["type"]=="error": s.log.append(json.dumps(r["params"]["args"])[:400])
            if r.get("id")==k: return r.get("result",r)
    def js(s,e):
        r=s.cmd("Runtime.evaluate",expression=e,returnByValue=True,awaitPromise=True)
        if "exceptionDetails" in r: raise RuntimeError(str(r["exceptionDetails"])[:500])
        return r["result"].get("value")
    def foto(s,arq,q=82): open(arq,"wb").write(base64.b64decode(s.cmd("Page.captureScreenshot",format="jpeg",quality=q)["data"]))
    def fecha(s):
        try: s.cmd("Browser.close")
        except Exception: pass
        try: s.p.wait(5)
        except Exception: s.p.kill()
        shutil.rmtree(s.d,ignore_errors=True)
