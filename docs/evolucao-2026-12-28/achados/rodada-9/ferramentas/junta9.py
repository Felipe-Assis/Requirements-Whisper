# Junta as medidas da rodada 9 em voz9.json, que a página lê. Rodar depois de entrega9.py, da raiz.
# uso: junta9.py "<resultado do teste de recriação>"
import json,sys
F="docs/evolucao-2026-12-28/achados/rodada-9/ferramentas/"; le=lambda n:json.load(open(F+n,encoding="utf8")); m,z=le("medidas9.json"),le("matrizes-medidas.json"); C={n:(a,b) for n,a,_,b,_ in m["consistencia"]}
V=dict(falas=m["falas"],edson=dict(antes=C["Edson"][0],agora=C["Edson"][1]),consistencia=[[n,a,b] for n,(a,b) in C.items()],
 michelle={k:dict(idade=z[q]["idade"],nathalia=m["michelle_"+k]["nathalia"]) for k,q in(("a","doutora_1"),("b","doutora_1_b"))},
 novas=["favor_nair","neusa","favor_dora","favor_celina","favor_ademar","saude_npc_ivo","saude_npc_celia","st_techlead","co_legado","copa_tomas","copa_danilo","copa_renato","developer_project"],
 novas_texto="as nove mais velhas (Dona Nair, Neusa, Dora, Celina, Seu Ademar, Seu Ivo, Dona Célia, Otávio e Jorge), as três da Copa, que não tinham voz, e a do Heitor, porque a gravação antiga soava feminina na medida",
 coerencia="Sete das vozes novas não batiam: eu tinha feito da Dora uma professora de voz trêmula e do Seu Ivo um resmungão, e a história não diz nada disso. Refiz as sete. Depois, uma segunda conferência passou pelas 69 fichas, e corrigi também a documentação: o Vinícius, por exemplo, é de Campinas, e dois documentos ainda pediam sotaque carioca. Faltam só 19 figurantes, com 49 falas ao todo; eles entram antes da gravação. Um ponto para você ouvir: a Valéria tem 46 anos na ficha e soa mais nova. É a voz do elenco antigo, e não troquei.",
 recria=sys.argv[1])
json.dump(V,open(F+"voz9.json","w",encoding="utf8",newline="\n"),ensure_ascii=False,indent=1); print(V["edson"],V["consistencia"],V["michelle"],len(V["falas"]))
