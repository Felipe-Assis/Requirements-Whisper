# Escreve esbocos.md: que protótipo cada frente segue, em que página ele está e que imagens abrir. Rodar da raiz: python mapa_esbocos.py <pasta das imagens>
import sys,json,glob,os,re
S=sys.argv[1].rstrip("/")+"/"; D="docs/evolucao-2026-12-28/"
I=[x for a in sorted(glob.glob(S+"_*.json")) for x in json.load(open(a,encoding="utf8"))]; T={}
for x in I: T.setdefault(x["proto"],{}).setdefault(x["rodada"],[]).append(x)
rod=lambda p:next((r for r in ("rodada-11","rodada-10","rodada-9","rodada-8","rodada-7","rodada-6","rodada-5","rodada-4","rodada-3") if r in T.get(p,{})),None)
# frente: [(códigos, o que é, vale, só para entender a origem)]
F=[("1A Movimento",[("M01","Oito cenas vivas",["vivo:onibus","vivo:casarao","vivo:terraco","vivo:republica","vivo:servidores","vivo:quarto","vivo:escritorio","vivo:final"],[]),
 ("M02","Seis chegadas",["vivo6:torre","vivo6:saude","vivo6:mercado","vivo6:cineclube","vivo5:cafe","vivo5:copa"],["vivo5:torre","vivo5:saude","vivo5:mercado","vivo5:cineclube"]),
 ("M05","Telas acesas, com luz para a frente a 150%, e vapor do café",["vivo7:saude7","vivo7:startup7","vivo7:central7","vivo7:compasso7","vivo6:cafe-vapor"],["vivo6:telas"])]),
("1B Telas",[("T01","Uma cara por empresa",["marca4"],["defeitos"]),("T02","Telas do sistema",["cara"],[]),("T03","Preferências de voz e movimento",["prefs4"],[]),("T04","Carregar que explica",["volta"],[]),("T05","Onde eu parei",["parei7"],["volta5"]),("J10","Palavra difícil",["toque"],[])]),
("1C História",[("H01","A blusa",["blusa5"],[]),("H03","Pausas",["silencio5","pausa7"],["silencio4"]),("V03","A ligação inteira",["ligacao4"],[])]),
("1D Bancadas",[("J07, J08","Régua das 72 horas e desafio do Kauã",["limite"],[]),("C07","Teste animado",["teste7"],[]),("D12","Tela do GranaGo com verde e ícones",["fases6","marca4"],["defeitos"])]),
("2A Celular",[("C01, C09","Tela inicial, arrumação, Guardados e papel de parede",["celular8","celular7"],["celular4"]),("C02, C03","Papo",["papo5","celular4"],[]),("C05, C13","Mapa e aonde ir",["mapa5","aonde"],[]),("C16","Tempo de hoje",["celular8"],[])]),
("2B Notebook",[("C10","Mesa do notebook",["notebook4"],[]),("H06","Livro do estágio",["frases5"],[]),("H07","Tem exceção?",["volta5"],[])]),
("2C Mensagens",[("C03, C04","Uma conversa só e mensagens que chegam",["papo5"],["celular4"])]),
("2D Empresas",[("C07","O aplicativo que evolui, quatro momentos",["fases6"],["fases5"])]),
("2E Outros aplicativos",[("C09","Copa, Contas, Portal do Aluno, Joice, tocador, Vagas e wiki",["apps6"],["apps5"])]),
("2F Câmera",[("C14","Câmera e álbum",["camera8"],[])]),
("2G Joguinhos",[("C15","Cabe Mais Um",["joguinho8"],[]),("C17","Frescobol, Xô, Pombo! e menu",["pombo10","frescobol10","jogos10"],["jogos9","frescobol9","pombo9"])]),
("3A Startup",[("J01","Plantão",["plantao"],[]),("J03","Sábado",["sabado"],[]),("J05","Leitura",["leitura"],[]),("J06","A Bia responde",["bia"],[]),("J09","Comece fazendo",["comece"],[]),("J12","Ao pé da letra",["letra4"],[]),("C06","GranaGo com o Rafa",["celular"],[]),("J14","Bastão",["bastao5"],["bastao4"])]),
("3B Saúde",[("J02","Balcão",["balcao"],[]),("H11","A ficha que volta",["ficha7"],[])]),
("3C Corporativo",[("J13","Por que isso está aqui?",["porque4"],[])]),
("3D Fim e quarto",[("J04","Três empresas",["empresas"],[]),("J11","Por que terminou assim?",["porque"],[]),("H05","Curta do estágio",["curta6"],["curta","curta4","curta5"])]),
("4B Tocador de voz",[("V01","Voz da cena e Repetir fala",["voz"],[])]),
("3E Cenas comuns",[("C08","O aplicativo da outra rota",["vizinho5"],[]),("H04","A Vó",["vo7","casa6"],["casa5"]),("H12","Ligações",["ligacoes8"],[])])]
L=["# Que esboço cada frente segue","","O dono aprovou o que viu nas páginas. **Quem implementa abre a página e as imagens antes de escrever a tela, e entrega uma captura do jogo ao lado do esboço.** A tela do jogo não precisa ser igual ponto a ponto, porque o Ren'Py desenha diferente. Precisa ter as mesmas partes, a mesma ordem, a mesma identidade e o mesmo capricho. Diferença grande é explicada no relatório.","","- **Vale** é a versão aprovada por último. **Origem** serve só para entender de onde veio: se divergir, vence a coluna Vale, e acima dela o texto de [decisoes.md](../../decisoes.md).","- As imagens ficam em `X:/dev-tmp/requirements-whisper/evolucao/referencias/`. O nome começa pelo protótipo. Para refazer: `python docs/evolucao-2026-12-28/achados/implementacao/ferramentas/fotografa.py <saída> <porta> <página>`.","- Para mexer no protótipo, abra a página no navegador. O código está em `prototipos/`.","- As imagens de cenário e de pessoas usadas nos esboços estão em `telas/` e saíram do próprio jogo.",""]
falta=set(); usados=set()
def li(ps):
    r=[]
    for p in ps:
        q=rod(p); usados.add(p)
        if not q: falta.add(p); r.append(f"`{p}` (sem imagem)"); continue
        r.append(f"`{p}` ([{q.replace('rodada-','R')}](../../{'index' if q=='rodada-11' else q}.html), {len(T[p][q])} imagens)")
    return ", ".join(r) or "—"
for f,x in F:
    L+=[f"## {f}","","| Código | O que é | Vale | Origem |","|---|---|---|---|"]+[f"| {c} | {o} | {li(v)} | {li(g)} |" for c,o,v,g in x]+[""]
s=set(T)-usados
L+=["## Sem protótipo próprio","","J15, C11, C12, D1 a D11, H02, H08, H09, H10, H13, M03, M04, M06, M07 e E01 valem pelo texto de [decisoes.md](../../decisoes.md) e das páginas em texto (`propostas-rodada-*.md`). Os doze momentos de M03 têm os tempos no [parecer de movimento](../rodada-4/parecer-movimento.md)."]
if s: L+=["","Fora da lista acima: "+", ".join(f"`{p}`" for p in sorted(s))+"."]
open(D+"achados/implementacao/esbocos.md","w",encoding="utf8",newline="\n").write("\n".join(L)+"\n"); print(len(I),"imagens; sem imagem:",sorted(falta),"; sobrando:",sorted(s))
