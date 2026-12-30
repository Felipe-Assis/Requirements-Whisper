"""Recodifica um vídeo para a página. Uso: python encolhe.py <entrada> <saida>"""
import sys, av
i = av.open(sys.argv[1]); v = i.streams.video[0]
o = av.open(sys.argv[2], "w", options={"movflags": "faststart"})
s = o.add_stream("libx264", rate=v.average_rate); s.width, s.height, s.pix_fmt = 1280, 720, "yuv420p"
s.options = {"crf": "23", "preset": "medium"}
for f in i.decode(video=0):
    g = f.reformat(1280, 720, "yuv420p"); g.pts = None
    for p in s.encode(g): o.mux(p)
for p in s.encode(): o.mux(p)
o.close()
