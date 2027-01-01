"""O encaixe que ficou com a coordenação. python encaixes.py <raiz com game/>; o trecho antigo tem de aparecer uma vez."""
import sys, pathlib
raiz = pathlib.Path(sys.argv[1])
def troca(arquivo, *pares):
    p = raiz / arquivo; b = p.read_bytes().decode("utf-8"); crlf = "\r\n" in b; s = b.replace("\r\n", "\n")
    for a, n in pares:
        assert s.count(a) == 1, (arquivo, s.count(a), a[:80]); s = s.replace(a, n)
    p.write_bytes((s.replace("\n", "\r\n") if crlf else s).encode("utf-8")); print("ok", arquivo)
troca("game/ui/styles/movimento_ambientes.rpy",
      ("for regra in dados[\"solta\"] for i in range(regra[3])]",
       "for regra in dados[\"solta\"]\n                               for i in range((regra[3] + 1) // 2 if renpy.variant(\"web\") else regra[3])]"))
