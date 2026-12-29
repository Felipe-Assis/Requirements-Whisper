import json
H="X:/dev-tmp/requirements-whisper/evolucao-r7-20261229/historia/"
i=json.load(open(H+"imgs.json")); pass
s=open(H+"fonte.js",encoding="utf8").read()
s=s.replace("(()=>{\n","/*H7IMG*/\n(()=>{\n",1) if "/*H7IMG*/" not in s else s
s=s.replace("/*H7IMG*/","/* Imagens do jogo reduzidas: [esquerda, topo, largura, dados] no palco de 1920x1080. */\nconst H7IMG="+json.dumps(i,separators=(",",":"))+";",1).replace("embutidos no fim do arquivo","embutidos logo abaixo")
open("C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper/docs/evolucao-2026-12-28/prototipos/historia7.js","w",encoding="utf8",newline="\n").write(s); print(len(s)//1024,"KB")
