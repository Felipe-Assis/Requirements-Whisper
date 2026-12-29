# Texto da página da rodada 10. Executado por pagina10.py. As medidas vêm de medidas10.json e os fatos das vozes, de vozes10.json.
import json as _j
M=_j.load(open(FE+"medidas10.json",encoding="utf8")); VZ=_j.load(open(FE+"vozes10.json",encoding="utf8")); EL=_j.load(open("docs/vozes/elenco.json",encoding="utf8"))["vozes"]; RO={x["id"]:x for x in _j.load(open(FE+"roteiro10.json",encoding="utf8"))}
B=[]; _e=html.escape; vg=lambda n,c=2:f"{n:.{c}f}".replace(".",","); fala=lambda i:" ".join(t[2] for t in RO[i]["trechos"]); nome=lambda q:EL[q]["nome"].replace("Azevedo","").replace("Moura","").replace("Nakamura","").strip()
def bt(r,a,q): return f'<button type="button" class="ouvir" data-ouve="../{a}" aria-pressed="false" aria-label="Ouvir {_e(r)}, {_e(q)}">{_e(r)}</button>'
def sel(i,n,ops=("Boa","Entonação ruim","Timbre diferente","Não serve")): return f'<select data-fala="{_e(n)} {i}" aria-label="O que achou da fala {i} de {_e(n)}?"><option value="">O que achou?</option>{"".join(f"<option>{o}</option>" for o in ops)}</select>'
def linha(i,antes=False): q=RO[i]["quem"]; return f'<li><div><b>{_e(nome(q))}</b>{_e(fala(i))}</div><span>{bt("Antes","rodada-9/"+i,nome(q)+" antes") if antes else ""}{bt("Agora" if antes else "Ouvir","rodada-10/"+i,nome(q))}{sel(i,nome(q))}</span></li>'
def cena(t,leg,ids,seg=None,antes=()):
    c=f'<p style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0 4px">{bt("A cena inteira","rodada-10/cena_"+seg,t)}</p>' if seg else ""
    return f"<figure><h3>{t}</h3><figcaption>{leg}</figcaption>{c}<ol>{''.join(linha(i,i in antes) for i in ids if i in M)}</ol></figure>"
cenas=lambda *f:'<div class="vozes">'+"".join(f)+"</div><!--v-->"
MUDOU=[("Frases que terminam no mesmo tom do meio","Medi as falas que você marcou como ruins: a voz quase não desce no ponto final. Agora o programa confere como cada frase termina e grava de novo quando termina reto."),
("Vírgulas demais","<b>Na tela, a vírgula fica.</b> Só o texto enviado para a voz muda, com a pontuação de quem fala. <a href='#entonacao'>Veja como</a>."),
("Perguntas e exclamações fracas","Refiz as gravações de referência com perguntas e exclamações de verdade. A voz de cada fala copia o jeito dessa gravação."),
("Finais cortados","Havia um erro meu: o programa aparava até um quarto de segundo do fim da última sílaba. Era parte do “termina de forma abrupta”. Corrigido."),
("Renato, Danilo, Bento, Rafa, Joseph, Robert e Davi","<a href='#vozes'>Vozes novas ou ajustadas</a>, para você ouvir ao lado das antigas."),
("Garotos da copa formais","Reescrevi as 301 falas de Danilo, Bento, Renato e Tomás, mais soltas, e <a href='#copa'>gravei a cena de novo</a>."),
("Frescobol com mais eventos","<a href='#frescobol'>Cinco momentos</a>, do começo da manhã ao pôr do sol."),
("Os pães do Xô, Pombo!","Tinham três funções e confundiam. <a href='#pombo'>Agora têm uma</a>, e há mesas com e sem pão."),
("Joice e os jogos","<a href='#joice'>Quatro interações opcionais</a>."),
("Jorge descobre quem é a TIA NEIDE","<a href='#neide'>Na semana 8, às 4h15</a>.")]
B.append(f'''<header class="abre" id="inicio"><h1>Falas que terminam como gente termina</h1><p>Esta rodada trata do que você marcou na nona: entonação, sete vozes e os dois joguinhos. O resto já está aprovado e no plano. <b>Nada foi mudado no jogo.</b></p></header>
<section>{tab(["Você apontou","O que fiz"],MUDOU)}</section>''')
PONT=[("Ih, semana passada mesmo!","Ih semana passada mesmo!"),("Só que o Pingo, coitado, sumiu.","Só que o Pingo coitado sumiu."),("Preenchendo o histórico, e o sistema travou!","Preenchendo o histórico. E o sistema travou!"),("São paciente, consulta, exame e retorno.","Fica igual: aqui a vírgula separa uma lista.")]
B.append(prop("entonacao","A entonação","Três causas, três consertos.",
 ul(["<b>A vírgula virava pausa e subida de tom.</b> A tela continua escrita do mesmo jeito. O programa recebe outra pontuação, sem trocar nenhuma palavra.","<b>As marcas de emoção achatavam a voz.</b> Eu pedia “contente” ou “surpresa” a cada frase. "+VZ["marcas"],"<b>A escolha da gravação não olhava o final.</b> Agora ela dá nota para a queda no ponto, a força na exclamação e a subida na pergunta. Fala com nota baixa volta para a fila até três vezes."])
 +tab(["Na tela","Para a voz"],PONT)
 +cenas(cena("As doutoras, antes e agora","A s1 você já tinha aprovado. As outras três estavam ruins.",["s1","s2","s3","s4"],"saude",("s1","s2","s3","s4")),cena("A Bia, antes e agora","A t3 estava com outro timbre.",["t1","t2","t3"],"startup",("t1","t2","t3")))
 +f"<p>{VZ['nota']} <b>Eu não ouço áudio: isto é medida, não opinião.</b></p>",
 voto("entonacao","A entonação","As frases terminam bem?",["Sim, pode gravar assim","Quase","Não"],"Qual fala ainda soa estranha? (opcional)")))
def troca(q): 
    x=VZ["vozes"][q]; b="".join(bt(r,a,nome(q)) for r,a in x["ouvir"])
    return f'<li><div><b>{_e(nome(q))}</b>{x["texto"]}</div><span>{b}{sel("voz",nome(q),x.get("votos",("Combina","Quase","Não combina")))}</span></li>'
B.append(prop("vozes","As vozes trocadas","Cada botão toca a apresentação da pessoa.",
 cenas('<figure><ol>'+"".join(troca(q) for q in VZ["vozes"])+'</ol></figure>')
 +"<h3>Em cena</h3>"+cenas(cena("Joseph e Robert","Falas do jogo, já com as vozes novas.",["jp1","jp2","jp3","rb1","rb2"]),cena("Davi e Rafa","",["dv1","dv2","rf1","rf2","rf3"]),cena("Bento","O cachorro Pingo fugiu na chuva.",["bt1","bt2","bt3"])),
 voto("vozes","As vozes trocadas","Combinam agora?",["Combinam","Quase","Não"],"Quem ainda não combina, e por quê? (opcional)")))
B.append(prop("copa","Os garotos da copa","Texto e voz novos: três amigos num campo, não três fiscais.",
 cenas(cena("A Copa do bairro","Tomás, Renato e Danilo.",[f"fc{k}" for k in range(1,12)],"copa"))
 +tab(["Antes","Agora"],[("O campo, infelizmente, não veio junto.","Pior que o campo não veio junto!"),("Eu chamaria de teste.","Isso aí tem nome, pô. É teste!"),("Aí você está cortando quase todo meu material.","Pô, aí acabou a transmissão!")])
 +"<p>As 301 falas, lado a lado, estão em <a href='achados/rodada-10/copa-e-periferia.md'>copa-e-periferia.md</a>. A periferia aparece no ritmo e em gírias comuns, como “pô” e “tu”. Ninguém erra português por piada.</p>",
 voto("copa","Os garotos da copa","Soam como amigos?",["Sim","Quase","Ainda formais"])))
B.append(prop("guia","Como gerar mais falas","Você pediu uma pasta em docs. É a <a href='../vozes/README.md'>docs/vozes</a>.",
 ul(["<b>Uma gravação e uma ficha por pessoa</b>: como soa, o que evitar e de onde a voz veio.","<b>O programa</b>, com a nova regra de pontuação e de final de frase.","<b>O passo a passo</b> para gravar uma fala nova, trocar uma voz ou criar outra."])))
B.append(prop("frescobol","Frescobol, com cinco momentos","A rodada continua com 75 segundos. Agora ela atravessa um dia de praia.",
 tab(["Momento","O que muda"],[("Manhã calma","A bola cai perto. Serve para pegar o jeito."),("Vento","Entorta a bola e vira de lado no meio do momento."),("Maré alta","A água sobe, o espaço encurta e a bola chega antes."),("Praia cheia","Passam o caramelo, o vendedor de mate e a boia. A bola que toca neles muda de rumo e vale 25."),("Pôr do sol","Bola alta e lenta. Cada troca vale o dobro.")])
 +"<p>Os três do meio trocam de ordem a cada rodada. Na tela 3 você escolhe um momento e começa por ele, só para testar.</p>"+P("frescobol10"),
 esc("frescobol","Frescobol","Como ficou?",["Aprovo assim","Aprovo com mudanças","Prefiro o anterior"],"Quantos pontos você fez? Qual momento cansou? (opcional)")))
B.append(prop("pombo","Xô, Pombo!, com e sem pão","O pão era alvo, escudo e ponto ao mesmo tempo. Agora é só o que os pombos querem.",
 tab(["Mesa","O que os pombos querem"],[("1. Pão na chapa","Quatro pães. Ensina a regra."),("2. Mesa sem pão","Colher, chave, óculos e açúcar."),("3. Revoada","Nada. Três bandos atravessam a tela, sem nada a perder."),("4. O Síndico","Dois pães. O pombo-chefe vem de guarda-chuva."),("5. O último pão","Um pão só, e todos atrás dele.")])
 +"<p>Uma seta mostra o que eles querem, e o pombo sobe com o pedaço no bico. <b>Molhou no caminho, ele devolve.</b> Se levarem tudo, a rodada não acaba: vem outra mesa.</p>"+P("pombo10"),
 esc("pombo","Xô, Pombo!","Deu para entender o pão?",["Deu, aprovo assim","Deu, com mudanças","Ainda confunde"],"Quantos pontos você fez? (opcional)")))
JO=[("Semana 4, no campus","Ela pega o Cabe Mais Um, faz uma pilha e para no meio, porque ficou bonita."),("Semana 5, na chuva","Um pombo de verdade pousa na janela. Quem joga ganha uma resposta a mais."),("Semana 7, por mensagem","Ela chama para uma partida de Frescobol enquanto a cola seca."),("Num encontro","Confessa que parou a pilha porque ia cair.")]
B.append(prop("joice","A Joice e os jogos","Tudo opcional, com escolha de resposta. Quem não joga não perde nada.",
 tab(["Quando","O que acontece"],JO)+cenas(cena("A pilha, semana 4","Falas dela. As suas respostas ficam só no texto.",["jo1","jo2","jo3","jo4"],"joice"))+P("jogos10")
 +"<p>Ela não tem recorde. As conversas completas estão em <a href='achados/rodada-10/joice-e-jogos.md'>joice-e-jogos.md</a>.</p>",voto("joice","A Joice e os jogos","Aprova?")))
B.append(prop("neide","O Jorge descobre a TIA NEIDE","Quem entrega a Ingrid é o rigor dela mesma: ela registra tudo, até o visto que deu dois minutos depois do recorde.",
 cenas(cena("Sala dos servidores, 4h15","Entre as falas há uma resposta sua, que muda conforme o que você já sabia.",[f"tn{k}" for k in range(1,9)],"neide"))+"<p>Logo depois vem a fala que você já aprovou: “Vão para casa, que eu e a Tia Neide cuidamos do resto”. Ela passa a ter dois sentidos sem mudar uma palavra.</p>",voto("neide","O Jorge descobre","Aprova?")))
DUV=[("todos","Quem vê a cena da TIA NEIDE?","Ela explica o jogo na primeira fala, então funciona para todo mundo do Corporativo.",["Todo mundo do Corporativo","Só quem ouviu o Jorge procurar antes"]),
("giria","As gírias da copa e do Bento","Usei “os cara”, “foi vinte minutos” e “tu”, com cuidado para não virar caricatura.",["Está na medida","Menos","Pode mais"]),
("bento","O Bento","Para soar mais jovem, usei de 25 a 32 anos. A história não diz a idade nem o bairro.",["Pode","Mais novo ainda","Deixe a idade em aberto"]),
("docs","Arquivos de outras sessões","Há mudanças que não fiz, como docs/restricoes-e-decisoes.md, que o CLAUDE.md cita, e imagens soltas na raiz. Não mexi nelas. O arquivo citado precisa estar no Git para os agentes lerem.",["Pode incluir só o restricoes-e-decisoes.md","Pode incluir os documentos todos","Não mexa, eu cuido"])]
B.append(prop("duvidas","Dúvidas para você","São quatro, rápidas.","".join(f"<h3>{t}</h3><p>{q}</p>"+esc(v,t,"Qual?",o) for v,t,q,o in DUV)
 +"<h3>Detalhes novos na história</h3>"+ul(["O visto da Ingrid às 23h12, dois minutos depois do recorde.","A Joice baixa o Frescobol e vira uma das duplas possíveis."])+esc("fatos","Detalhes novos","Pode usar?",["Pode","Quero mudar"],"Qual, e como? (opcional)")
 +"<p>O Robert ficou como “Quase”, sem motivo escrito. Deixei a voz mais viva e com final firme. Se não era isso, me diga na lista das vozes. A Vó e as ligações ficaram sem resposta; mantive como estavam.</p>"))
B.append(f'''<section class="faixa" id="decidi"><h2>O que resolvi sem perguntar</h2><p>Se discordar de algum, escreva em qualquer comentário.</p>{tab(["O ponto","Como fica"],[("Michelle","A voz nova de médica virou a oficial. A antiga ficou guardada."),("Renato","Mesmo jeito de falar dos amigos, sem sotaque e sem piada com o sobrenome."),("Recordes dos jogos","Não mudaram. Simulei 300 partidas de cada jeito, e os números continuam justos."),("Começar por uma fase","Só existe nesta prévia, e não conta no recorde.")])}</section>''')
g=open(D+"achados/rodada-9/ferramentas/pagina9.py",encoding="utf8").read(); g=g[g.index("# lista de aprovados"):g.index('exec(le("textos9b.py"))')]
def _t(a,c):
    global g; assert g.count(a)==1,(g.count(a),a); g=g.replace(a,c)
_t("for n in(8,7,6,5,4,3)","for n in(9,8,7,6,5,4,3)"); _t("R([2-8])","R([2-9])"); _t('novo={"V02":"#voz","V05":"#receita","C17":"#jogos","H04":"#vo","H12":"#vo"}','novo={"V02":"#entonacao","V05":"#vozes","C17":"#frescobol"}'); _t('L={}; cont=0','L={}; cont=0; FX9=dict(H04="rodada-9.html#vo",H12="rodada-9.html#vo")'); _t("FX.get(c) or","FX9.get(c) or FX.get(c) or")
exec(g)
B.append(prop("plano","O plano da execução","Está pronto para ser executado com GPT-6.3-Astra e Claude, quando você mandar.",
 tab(["Onda","O que entra"],[("0. Base","O que o jogo precisa guardar a mais, os 12 defeitos e o quadro das bancadas."),("1. O que se vê e se lê","Movimento, telas do sistema e as falas novas."),("2. Celular e notebook","Mensagens, mapa, aplicativos e os três joguinhos."),("3. O que se joga","Plantão, balcão, bastão, curta e ligações."),("4. Voz e entrega","Gravação do elenco, versão leve e completa, créditos.")])
 +ul(["<b>O Astra abre a execução</b>, com o diagnóstico da base, e cuida do que cruza várias partes. O Claude cuida de telas, texto e jornada. Quem revisa nunca é quem fez.","<b>O Astra já leu o plano contra o código</b> e achou problemas de verdade: testes que o plano citava e não existiam e um passo no arquivo errado. Estão corrigidos.","<b>O primeiro lote são três frentes</b>, com arquivos separados e uma cópia de segurança antes."])
 +"<p>O documento: <a href='../plans/2026-12-29-evolucao-implementacao.md'>evolucao-implementacao.md</a>. A conferência: <a href='achados/rodada-10/revisao-do-plano.md'>revisao-do-plano.md</a>.</p>"))
B.append(prop("comecar","Posso começar?","Nada nesta página segura as duas primeiras ondas. A voz é a última.","",esc("comecar","Começar a implementar","Como seguimos?",["Pode começar e parar para eu jogar no fim de cada onda","Pode começar e seguir direto, eu olho no fim","Só a onda 0 por enquanto","Quero mais uma rodada antes"],"Algo que não deve entrar? (opcional)")))
B.append('''<section><h2>Como esta rodada foi feita</h2><p><b>Quem fez.</b> Claude Opus 5.6 coordenou e fez as vozes, os textos, os jogos e a página. GPT-6.3-Astra revisou o plano contra o código. Claude Sonnet 5.6 revisou o plano, o programa das vozes e os jogos, sem ter escrito nenhum.</p><p><b>Vozes.</b> Geradas neste computador, sem custo, com Higgs Audio v3. As vozes novas foram criadas por descrição no VoxCPM2 e não imitam ninguém. Crédito: Boson AI.</p><p><b>Limites.</b> Eu não ouço áudio, só meço. Os jogos rodam nesta página, não no Ren’Py, e só robôs jogaram.</p><p>Os textos completos: <a href="achados/rodada-10/voz.md">voz</a>, <a href="achados/rodada-10/jogos.md">jogos</a>, <a href="achados/rodada-10/joice-e-jogos.md">Joice e TIA NEIDE</a>, <a href="achados/rodada-10/rafa-tom.md">o tom do Rafa</a>. Esta página em texto: <a href="propostas-rodada-10.md">propostas-rodada-10.md</a>.</p><p>Rodadas anteriores: <a href="rodada-9.html">nona</a>, <a href="rodada-8.html">oitava</a>, <a href="rodada-7.html">sétima</a>, <a href="rodada-6.html">sexta</a>, <a href="rodada-5.html">quinta</a>, <a href="rodada-4.html">quarta</a>, <a href="rodada-3.html">terceira</a>, <a href="rodada-2.html">segunda</a>.</p></section>
<section class="faixa" id="fim"><h2>Suas respostas</h2><p>As respostas ficam guardadas neste navegador. Copie e cole na conversa.</p><textarea id="respostas" rows="26" readonly aria-label="Respostas reunidas"></textarea><button type="button" class="bto" id="copiar">Copiar respostas</button></section>''')
