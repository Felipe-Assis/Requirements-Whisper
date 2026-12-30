# Texto da página da rodada 11. Executado por pagina11.py. As medidas vêm de medidas11.json, os textos de roteiro11.json e as opções do Joseph de joseph11.json.
import json as _j
le11=lambda n:_j.load(open(FE+n,encoding="utf8")); M=le11("medidas11.json"); JS=le11("joseph11.json"); RO={x["id"]:x for x in le11("roteiro11.json")}; EL=_j.load(open("docs/vozes/elenco.json",encoding="utf8"))["vozes"]
B=[]; _e=html.escape; vg=lambda n,c=2:f"{n:.{c}f}".replace(".",","); nome=lambda q:EL[q]["nome"].replace("Azevedo","").replace("Moura","").replace("Nakamura","").strip()
fala=lambda i:re.sub(r"\[(riso|suspiro|pausa)\]\s*","","  ".join(t[1] for t in RO[i]["trechos"])).replace("  "," ")
tem=lambda r,i:os.path.exists(D+f"vozes/rodada-{r}/{i}.mp3")
def bt(r,a,q): return f'<button type="button" class="ouvir" data-ouve="../{a}" aria-pressed="false" aria-label="Ouvir {_e(r)}, {_e(q)}">{_e(r)}</button>'
def sel(i,n,ops=("Boa","Entonação ruim","Exagerada","Timbre diferente","Não serve")): return f'<select data-fala="{_e(n)} {i}" aria-label="O que achou da fala {i} de {_e(n)}?"><option value="">O que achou?</option>{"".join(f"<option>{o}</option>" for o in ops)}</select>'
def linha(i,antes=()): q=RO[i]["quem"]; return f'<li><div><b>{_e(nome(q))}</b>{_e(fala(i).replace('[baixo]',''))}</div><span>{"".join(bt(f"Rodada {r}",f"rodada-{r}/{i}",nome(q)) for r in antes if tem(r,i))}{bt("Agora" if antes else "Ouvir","rodada-11/"+i,nome(q))}{sel(i,nome(q))}</span></li>'
def cena(t,leg,ids,seg=None,antes=()):
    c=f'<p style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0 4px">{bt("A cena inteira","rodada-11/cena_"+seg,t)}</p>' if seg else ""
    return f"<figure><h3>{t}</h3><figcaption>{leg}</figcaption>{c}<ol>{''.join(linha(i,antes) for i in ids if i in M['falas'])}</ol></figure>"
cenas=lambda *f:'<div class="vozes">'+"".join(f)+"</div><!--v-->"
MUDOU=[("Exclamações e perguntas monótonas","<b>O erro foi meu.</b> Na rodada 10 eu tirei as tags de emoção do Higgs. Elas voltaram, do jeito que o guia oficial manda, e <a href='#animo'>regravei as falas</a>."),
("“Documente para não esquecer e não regredir”","Escrevi <a href='../vozes/diretrizes-higgs.md'>Como dirigir o Higgs</a>. E o programa agora se recusa a gravar uma frase com ! ou ? sem emoção."),
("“Reveja globalmente”","Gravei uma fala do jogo com cada pessoa do <a href='#elenco'>elenco</a>, para você achar quem ainda soa chapado."),
("Joseph","<a href='#joseph'>Vozes novas</a>. Você escolheu a terceira, rouca e impaciente. Também envelheci: as anteriores soavam com 38 a 40 anos, e no desenho ele tem uns 55."),
("Gírias da Copa e do Bento: “Pode mais”","Mudei 155 das 301 falas. <a href='#copa'>Ouça a cena</a>."),
("Diálogo da TIA NEIDE forçado","<a href='#neide'>Reescrito</a>. O Jorge descobre na hora, na sua frente."),
("Itens do Xô, Pombo!","Eram só aparência. <a href='#pombo'>Agora coisa leve sobe mais rápido</a>.")]
B.append(f'''<header class="abre" id="inicio"><h1>As emoções voltaram para as vozes</h1><p>Esta página mostra o que mudou no que você marcou na décima rodada. <b>Você já respondeu a tudo isto em 29/12</b>, e a implementação está em andamento. A página fica como registro, com o Joseph regravado na voz que você escolheu.</p></header>
<section>{tab(["Você apontou","O que fiz"],MUDOU)}</section>''')
B.append(prop("animo","Exclamações e perguntas","Compare as três versões da mesma fala.",
 cenas(cena("As doutoras","A primeira é a fala da Nathalia que você citou.",["s1","s2","s3","s4"],"saude",(9,10)),cena("A Bia","",["t1","t2","t3"],"startup",(9,10)),cena("A Joice e a pilha de louça","Você aprovou o texto e pediu mais entonação.",["jo1","jo2","jo3","jo4"],"joice",(10,)),cena("Robert, Davi e Rafa","",["rb1","rb2","dv1","dv2","rf1","rf2","rf3"],None,(10,)))
 +"<h3>O que mudou no jeito de gravar</h3>"
 +ul(["<b>Cada frase com ! ou ? leva a emoção da cena</b>, escrita no começo dela: susto, graça, cobrança, carinho.","<b>Exclamação sai com a voz projetada</b>, menos em segredo, cansaço ou madrugada. Aí ela sai baixa.","<b>Riso, suspiro e pausa</b> entram só onde a pessoa faria isso.","<b>O programa cobra ânimo.</b> Exclamação precisa de energia, e pergunta de sim ou não precisa subir. A fraca volta para a fila."])
 +f"<p>{M['nota']} <b>Eu não ouço áudio: isto é medida, não opinião.</b></p>",
 voto("animo","Exclamações e perguntas","Resolveu?",["Sim, pode gravar assim","Quase","Exagerou","Não"],"Qual fala ainda soa monótona, ou exagerada? (opcional)")))
EE=[i for i in RO if i.startswith("e_") and i in M["falas"]]
B.append(prop("elenco","O elenco todo","Uma fala do jogo por pessoa, com exclamação ou pergunta. Falta a Neusa, que ainda não tem fala própria no jogo. Não precisa ouvir todas: marque só quem incomodar.",
 cenas(cena("Quem não apareceu nas cenas acima",f"{len(EE)} pessoas, em ordem de história.",EE)),voto("elenco","O elenco todo","Como ficou?",["Pode gravar assim","Alguns ainda não"],"Quem? (opcional)")))
B.append(prop("joseph","O Joseph",JS["texto"],
 cenas('<figure><ol>'+"".join(f'<li><div><b>{o["nome"]}</b>{_e(o["como"])}</div><span>{bt("Ouvir",o["arq"],"Joseph, "+o["nome"])}</span></li>' for o in JS["opcoes"])+'</ol></figure>',cena("Em cena, com a terceira, que você escolheu","",["jp4","jp1","jp2","jp3"],None,(10,))),
 esc("joseph","O Joseph","Qual combina?",[o["nome"] for o in JS["opcoes"] if o.get("vota",1)]+["Nenhuma"],"Se nenhuma: mais grave, mais jovem, mais seco? (opcional)")))
B.append(prop("copa","A Copa e o Bento, com mais gíria","Danilo é o mais solto, Tomás é empolgado, Renato ironiza e o Bento é carinhoso.",
 cenas(cena("A Copa do bairro","Tomás, Renato e Danilo.",[f"fc{k}" for k in range(1,12)]+["fd1","fd2"],"copa"),cena("Danilo, com a gíria mais forte","Falas soltas do favor das camisas.",["fg1","fg2","fg3","fg4"]),cena("Bento","O cachorro Pingo fugiu na chuva.",[f"bt{k}" for k in range(1,6)],"bento"))
 +tab(["Rodada 10","Agora"],[("Só que teve gente que ensaiou se inscrever nele, pô!","Pois é, mané. Teve gente que ensaiou se inscrever nele!"),("E aí, dá uma força pra gente?","E aí, fortalece a gente?"),("Então já sabe. Antes de prometer, vê quem vai contar com isso.","Então pega a visão: antes de prometer, vê quem vai contar com isso."),("Me dá uma força, uns quarenta e cinco minutos?","Tu me dá uma moral? É coisa de quarenta e cinco minutos.")])
 +"<p>Quando explicam uma regra, todos falam limpo. Na lembrança triste, a gíria sai da frente. A tabela completa está em <a href='achados/rodada-11/girias.md'>girias.md</a>.</p>",
 voto("copa","Copa e Bento","E agora?",["Está na medida","Pode mais ainda","Passou do ponto"])))
B.append(prop("neide","A TIA NEIDE, refeita","Antes o Jorge interrogava. Agora ele estranha um horário, pega o celular e você junta as peças com ele.",
 cenas(cena("Escritório do Compasso, 4h15","Todos falam baixo. Depois de “Olha a hora aqui!” você responde: “São dois minutos de diferença” ou “Pode ser coincidência”.",[f"tn{k}" for k in range(1,11)],"neide"))
 +tab(["Antes","Agora"],[("Já que está tudo registrado, falta um chamado meu. Quem é a TIA NEIDE?","Ué. Você estava aqui às onze e doze da noite?"),("Eu terminei a rodada e fui conferir a cópia. Não me orgulho da ordem.","Tá. Sou eu. Eu jogo lá embaixo enquanto espero a cópia."),("Vai. Mas confere a cópia primeiro.","Agora? São quatro da manhã!")])
 +"<p>Todo mundo do Corporativo vê a cena. O texto completo está em <a href='achados/rodada-11/tia-neide.md'>tia-neide.md</a>.</p>",voto("neide","A TIA NEIDE","Aprova?")))
B.append(prop("pombo","Os itens do Xô, Pombo!","Você tinha razão: colher, chave, óculos e açúcar só mudavam o desenho. Agora há uma regra só.",
 tab(["O que o pombo pega","O que acontece"],[("Óculos e açúcar, leves","Ele sobe rápido, em 1,6 segundo. Molhe primeiro."),("Colher e chave, pesadas","Ele sobe devagar, em 3 segundos. Dá tempo.")])
 +"<p>Uma etiqueta embaixo de cada prato diz “leve” ou “pesada”. Os pontos não mudaram, mas as peças leves ficaram mais difíceis de salvar. O Frescobol ficou como você aprovou. Para ir direto, escolha a mesa 2.</p>"+P("pombo10"),
 esc("pombo","Os itens do pombo","Deu para sentir a diferença?",["Deu, aprovo","Deu, mas prefiro só aparência","Não deu"])))
DEC=[("A voz do Joseph","Eu tinha ficado com a primeira. Você trocou pela terceira.","Valeu o seu ouvido."),
("“Os cara acha a maior graça”","Fica.","Você pediu mais gíria, e o Danilo já fala “os cara” em outras cenas."),
("“Três já dá um bonde”, do Bento","Volta para “grupo”.","No Rio, “bonde” também é gente armada. E a graça da fala é ele saber cuidar de grupo."),
("“Caraca, mané!”, do Danilo","Fica só “Caraca!”.","Sem ouvir o tom, dá para ler como xingamento."),
("Placar da TIA NEIDE","A cena mostra o recorde dela, sem dizer que está em primeiro.","Quem joga bem pode ter passado dela."),
("Atividade de escolha embaralhada (J05)","Vai para as três rotas depois de revisada na Startup.","Já estava aprovada, faltava você jogar o piloto."),
("Voz no jogo","Três cenas primeiro. A opção começa desligada.","Ninguém aqui ouve. Assim nada ruim aparece para quem joga.")]
B.append(prop("decidi","O que decidi por você","Você pediu que eu decidisse com o Fable 5.2 e o Astra 6.3. Se algo não agradar, escreva aqui e eu troco.",tab(["Questão","Decisão","Por quê"],DEC)+"<p>A lista completa, com o jeito de desfazer, está em <a href='decisoes-na-ausencia.md'>decisoes-na-ausencia.md</a>.</p>",voto("decidi","O que decidi por você","Concorda?",["Concordo com tudo","Quero trocar algo"],"O que trocar? (opcional)")))
g=open(D+"achados/rodada-9/ferramentas/pagina9.py",encoding="utf8").read(); g=g[g.index("# lista de aprovados"):g.index('exec(le("textos9b.py"))')]
def _t(a,c):
    global g; assert g.count(a)==1,(g.count(a),a); g=g.replace(a,c)
_t("for n in(8,7,6,5,4,3)","for n in(10,9,8,7,6,5,4,3)"); _t("R([2-8])","R(1?[0-9])"); _t('novo={"V02":"#voz","V05":"#receita","C17":"#jogos","H04":"#vo","H12":"#vo"}','novo={"V02":"#animo","V05":"#joseph","C17":"#pombo"}'); _t('L={}; cont=0','L={}; cont=0; FX9=dict(H04="rodada-9.html#vo",H12="rodada-9.html#vo")'); _t("FX.get(c) or","FX9.get(c) or FX.get(c) or")
exec(g)
B.append('''<section><h2>Como esta rodada foi feita</h2><p><b>Quem fez.</b> Claude Opus 5.6 coordenou e fez as vozes, os textos, o jogo e a página. Claude Sonnet 5.6 revisou o programa das vozes, sem ter escrito nada dele. Claude Fable 5.2 criticou falas, emoções e esta página. GPT-6.3-Astra criticou as decisões e o plano.</p><p><b>Vozes.</b> Geradas neste computador, sem custo, com Higgs Audio v3. As do Joseph foram criadas por descrição no VoxCPM2 e não imitam ninguém. Crédito: Boson AI.</p><p><b>Limites.</b> Eu não ouço áudio, só meço. O jogo roda nesta página, não no Ren’Py, e só robôs jogaram a versão nova.</p><p>Os textos completos: <a href="achados/rodada-11/voz.md">voz</a>, <a href="achados/rodada-11/girias.md">gírias</a>, <a href="achados/rodada-11/tia-neide.md">TIA NEIDE</a>, <a href="achados/rodada-11/itens-do-pombo.md">itens do pombo</a>. Esta página em texto: <a href="propostas-rodada-11.md">propostas-rodada-11.md</a>.</p><p>Rodadas anteriores: <a href="rodada-10.html">décima</a>, <a href="rodada-9.html">nona</a>, <a href="rodada-8.html">oitava</a>, <a href="rodada-7.html">sétima</a>, <a href="rodada-6.html">sexta</a>, <a href="rodada-5.html">quinta</a>, <a href="rodada-4.html">quarta</a>, <a href="rodada-3.html">terceira</a>, <a href="rodada-2.html">segunda</a>.</p></section>
<section class="faixa" id="fim"><h2>Suas respostas</h2><p>As respostas ficam guardadas neste navegador. Copie e cole na conversa.</p><textarea id="respostas" rows="26" readonly aria-label="Respostas reunidas"></textarea><button type="button" class="bto" id="copiar">Copiar respostas</button></section>''')
