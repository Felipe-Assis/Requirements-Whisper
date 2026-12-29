# Texto da página da rodada 9, primeira parte. Executado por pagina9.py. As partes de voz vêm de voz9.py.
B=[]
PERG=[("A voz é só para algumas partes do jogo?","Não. <b>É para o jogo inteiro</b>, as 5.572 falas de personagem. O que está nestas páginas é amostra, para você escolher antes de eu gravar tudo."),
("Os favores não têm falas?","Têm, <b>1.154</b>, e o texto novo delas já está nas falas que você aprovou. Faltava eu mostrar com voz. <a href='#favores'>Gravei três cenas</a>."),
("Por que o timbre do Edson mudava?","Cada fala partia de uma gravação diferente. <a href='#voz'>Agora cada pessoa tem uma só</a>, e toda fala sai dela."),
("Dá para gerar mais falas depois, com as mesmas vozes?","Dá. <a href='#receita'>Está tudo guardado e documentado</a>, com um programa que recusa a fala que destoa."),
("A Michelle pode ser mais calma e soar como médica?","<a href='#michelle'>Refiz de duas formas</a>, para você comparar."),
("As pessoas mais velhas podem soar mais velhas?","<a href='#elenco'>Nove pessoas ganharam voz mais velha</a>. Dá para ouvir o elenco inteiro."),
("As descrições das vozes batem com os personagens?","Sete não batiam. <a href='#elenco'>Refiz as sete</a> e conferi as 69 fichas com a documentação."),
("Pode ter outro joguinho?","<a href='#jogos'>São dois, e dá para jogar aqui</a>: um de bola, na linha do Pong, e um de atirar, na linha do Space Invaders."),
("E recordes de outras pessoas?","<a href='#recordes'>A tabela virou história</a>: conta quem joga com quem, quem parou numa semana ruim e quem se esconde atrás de um apelido.")]
B.append(f'''<header class="abre" id="inicio"><h1>Cada pessoa com a sua voz, e dois jogos novos no celular</h1><p>O que você aprovou na rodada passada já foi para o registro e para o plano. Esta aqui trata só do que faltava. <b>Nada foi mudado no jogo.</b></p></header>
<section>{tab(["Você perguntou","Resposta"],PERG)}</section>''')
exec(le("voz9_textos.py"))
CONV=[("Cabe Mais Um","Fim da semana 3","Rafa, nas três rotas"),("Frescobol","Semana 4","Lucas na Saúde, Vinícius na Startup, Kauã no Corporativo"),("Xô, Pombo!","Semana 5","Joseph na Saúde, Bia na Startup, Edson no Corporativo")]
B.append(prop("jogos","Dois jogos novos","Os dois usam um botão ou um dedo, têm modo Sem pressa e cabem numa espera de elevador.",
 "<h3>Frescobol</h3><p>É a ideia do Pong, com uma diferença bem carioca: <b>no frescobol ninguém ganha do outro</b>. A dupla joga junta para a bola não cair. Do outro lado está gente do elenco, e cada pessoa bate de um jeito.</p>"+P("frescobol9")
 +"<h3>Xô, Pombo!</h3><p>É a ideia do Space Invaders. Tem um pão na chapa, os pombos descem em fila e você espanta com água. <b>Nenhum pombo se machuca</b>: ele sacode a asa e vai embora.</p>"+P("pombo9")
 +"<h3>Como chegam até você</h3><p>Ficam num ícone só, Joguinhos, junto do Cabe Mais Um. Cada um chega por mensagem de alguém que tem motivo para mandar. Quem recusa continua com o link e baixa quando quiser.</p>"+tab(["Jogo","Quando","Quem manda"],CONV)
 +"<p>Os pontos vieram de jogadores simulados. <b>Me conte quanto você fez</b>, como da outra vez.</p>",
 esc("frescobol","Frescobol","O Frescobol entra?",["Entra","Entra, com mudanças","Não"],"Quantos pontos você fez? Ficou fácil, difícil? (opcional)")+esc("pombo","Xô, Pombo!","O Xô, Pombo! entra?",["Entra","Entra, com mudanças","Não"],"Quantos pontos você fez? Ficou fácil, difícil? (opcional)")))
REC=[("O 720 troca de dono","A tabela começa com “Rafa, 720”. Quando você descobre a verdade, muda para “Léo, 720” e “Rafa, 510”. No epílogo, o Rafa finalmente faz 730."),
("As duplas do Frescobol","Michelle e Nathalia discordam sobre os avisos do sistema e combinaram jogar sem tocar no assunto. Começam em 6 trocas e chegam a 50. Rosângela e Edson, que passam o projeto se cobrando, vão de 5 a 42."),
("O apelido que ninguém assume","No topo do Xô, Pombo! há um por rota: SOMBRA BOA, NO DOBRO e TIA NEIDE. A pista de quem é já está numa conversa do jogo."),
("Quem para numa semana ruim","O Davi não joga na semana em que cortam as medalhas dele. O número fica parado e a tabela não explica. Quem reparou, reparou."),
("O Pingo, 10 pontos","O Bento deixou o celular no banco e o cachorro abriu uma rodada com a pata. Molhou um pombo sem querer, e fica em 10 até o fim.")]
B.append(prop("recordes","Os recordes contam história","A tabela mostra gente que você conhece e muda toda semana. Sem posição, sem seta e sem aviso de que alguém passou você.",
 tab(["O que você vê","O que acontece"],REC)+P("jogos9")
 +"<p>São seis convites e dez conversas opcionais, com 15 pessoas. Um exemplo, com o Rafa na cozinha, se você passou do Léo:</p><blockquote>O Léo voltou. Fez 1285. Passou você por pouquinho.</blockquote>"
 +ul(["<b>Quem nunca joga vê as mesmas conversas</b> e o mesmo fim. Ponto alto não abre cena nem dá amizade.","<b>No trabalho, uma rodada gasta a pausa</b>, como você aprovou.","<b>Quem jogou Frescobol com você comenta depois</b>, uma vez e sem falar de número. O Vinícius: “Meu, desculpa aquela bolada de ontem. Eu me empolgo.”","<b>A Joana joga só de ouvido.</b> Ela usa leitor de tela, e no modo Sem pressa o jogo fala a coluna do pombo. É a melhor da Startup."])
 +"<p>As falas completas e a tabela, semana por semana, estão em <a href='achados/rodada-9/jogos-na-historia.md'>jogos-na-historia.md</a>.</p>",
 voto("recordes","Os recordes e as conversas","Aprova?",ph="Algum recorde ou apelido que você mudaria? (opcional)")))
DUV=[("narracao","A narração tem voz?","A narração e as respostas que você escolhe ficariam só em texto. A personagem principal é você, e uma voz pronta tiraria isso. Vozes, só dos outros.",["Só os outros têm voz","A narração também"],""),
("leo","O primo Léo","Se você passar do recorde dele, ele volta uma vez, na semana 7, com o seu número mais 10. Quem fizer a conta percebe que é provocação.",["Pode ser assim","Prefiro um número fixo"],""),
("neide","A TIA NEIDE do placar","É a Ingrid, que joga no subsolo enquanto a cópia termina. O Jorge procura quem é e nunca descobre. Só você sabe.",["Ele nunca descobre","Ele descobre na semana 8"],""),
("idades","A idade de três pessoas","A história não diz a idade de Neusa, Dora e Celina. Para a voz, usei perto de 60 anos.",["Pode","Quero mudar"],"")]
DECIDI=[("Onde ficam os jogos","Num ícone só, Joguinhos, para a tela inicial não encher."),
("Ninguém perde por jogar mal","Os jogos não mexem em amizade, registro nem final."),
("O Mateus e a agenda","O joguinho da louça pede acesso à agenda sem precisar. É de propósito: vira assunto do Mateus, que joga sem dar o acesso."),
("Os recordes ficam por partida","Como as fotos. Uma partida nova começa do zero."),
("A idade do Kauã","Fica 24. É a conta que a fala dele dá: tinha 16 quando fez a agenda, há oito anos.")]
def fecha():
    B.append(prop("duvidas","Dúvidas para você","São quatro, todas rápidas.","".join(f"<h3>{t}</h3><p>{q} {n}</p>"+esc(v,t,"Qual?",o) for v,t,q,o,n in DUV)
     +"<h3>Fatos novos</h3><p>Dez coisas pequenas que não estavam na história:</p>"+ul(["O Seu Ivo joga e gosta dos pombos de verdade.","A Joana joga de ouvido.","A Ingrid joga no subsolo e não conta.","Michelle e Nathalia jogam juntas.","Rosângela convidou o Edson.","A filha do Otávio joga com ele na ligação de sexta.","O Mateus guarda o recorde num papel.","O Léo volta uma vez, e a tia manda foto dele lavando louça.","O Rafa faz 730 no epílogo.","E quem manda cada convite, como na tabela acima."])+esc("fatos","Fatos novos","Pode usar?",["Pode usar todos","Quero mudar algum"],"Qual, e como? (opcional)")))
    B.append(f'''<section class="faixa" id="decidi"><h2>O que resolvi sem perguntar</h2><p>Se discordar de algum, escreva em qualquer comentário.</p>{tab(["O ponto","Como fica"],DECIDI)}</section>''')
