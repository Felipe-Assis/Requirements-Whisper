# mentoria.rpy
# Arco de mentoria da rota Startup: Clube das Testers, com a Lorena, a Bia e
# duas colegas de república dela. Fonte: docs/design/intermissoes-startup.md,
# seção 6. Labels im_startup_mentoria_<k> (k = 1..5), chamados pelo motor em
# qualquer semana a partir de semana_min; o encontro acontece onde a Lorena
# estiver (terraço na semana 6, bandejão nas outras). O motor aplica a
# amizade, a pista do encontro 3 (até a semana 5) e a conquista do encontro 5.

# Pessoas do clube: sprites centrais, sem criar contatos novos.


# ---------------- 1. Apresentar o beta ao clube ----------------

label im_startup_mentoria_1:
    if im_op["poi"] == "terraco":
        "{i}No terraço, Lorena espera com o caderno aberto. Bia sobe do café com duas amigas e o notebook debaixo do braço.{/i}"
    else:
        "{i}No bandejão, Lorena juntou duas mesas perto da janela. Bia chega com duas amigas da república e três copos de suco.{/i}"
    show st_qualidade neutral at planos_posicao(left_zoom)
    show st_estudante neutral at pessoa_da_porta(planos_posicao(right_zoom))
    with dissolve
    st_estudante "Gente, essa é a Lorena, da GranaGo, e aqui é [player_name], que trabalha com ela. Lorena, essas são a Joana e a Rayane."
    $ npc_encontro_registrar("st_npc_joana")
    show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana at planos_posicao(center_zoom)
    st_npc_joana "Oi, eu sou a Joana, da Letras. Tenho baixa visão, então eu uso leitor de tela e fonte gigante."
    show expression npc_sprite("st_npc_joana", "positive") as st_npc_joana
    $ cam25_foco(0.50, 0.36, 1.07, t=5.0)
    st_npc_joana "Já aviso: o leitor de tela não tem paciência. Nem eu!" id im_startup_mentoria_1_d7255b05
    $ npc_encontro_registrar("st_npc_rayane")
    $ cam25_sai(1.2)
    hide st_npc_joana
    show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane at planos_posicao(center_zoom)
    st_npc_rayane "Rayane, Educação Física. Faço entrega de bicicleta no sábado. Meu celular é de 2018, com a tela trincada, e o plano acaba todo dia 20."
    st_qualidade "Oxe, perfeito! Vocês usam o celular de uns jeitos que ninguém lá da GranaGo usa."
    st_qualidade "O combinado é um teste curto por semana, de uns vinte minutos. Vocês usam o app e a gente observa."
    st_qualidade "Antes de cada teste tem um termo simples. Ele diz o que a gente observa, que só a tela é gravada, nunca o rosto, e que os gastos são de mentira."
    st_qualidade "E dá pra parar quando quiser, sem explicar por quê."
    show expression npc_sprite("st_npc_rayane", "thinking") as st_npc_rayane
    st_npc_rayane "Tem camisa?"
    st_qualidade "...Não tem camisa."
    show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane
    st_npc_rayane "Ainda."
    "{i}Cada uma conta como usa o celular. Joana faz tudo pelo ouvido, com a tela quase apagada para poupar bateria. Rayane só usa internet no Wi-Fi depois do dia 20. Bia lança tudo, até o cafezinho.{/i}"
    show st_qualidade thinking
    st_qualidade "Olha que beleza: três aparelhos, três jeitos de ter internet e um leitor de tela. Cada uma vai achar um problema diferente."
    st_qualidade "Agora a regra de ouro, e essa é pra você."
    st_qualidade "Durante o teste, a gente não ajuda. Se alguém travar, você anota onde travou e não aponta o botão."
    menu (tipo="conversa"):
        "{i}As três olham para você.{/i}"
        "Vou ficar com a mão no bolso.":
            st_qualidade "Eu fico segurando o copo de suco! Já teve teste em que eu tomei três, só pra não apontar."
        "E se a pessoa pedir ajuda?":
            st_qualidade "Aí você pergunta o que ela acha que tem que fazer. Na primeira vez dá uma agonia, viu? Depois acostuma."
        "E se eu travar também?":
            st_npc_rayane "Aí quem anota sou eu! Empresta esse caderno, que eu tô doida pra ver alguém da GranaGo errar."
    hide st_npc_rayane
    show expression npc_sprite("st_npc_joana", "thinking") as st_npc_joana at planos_posicao(center_zoom)
    st_npc_joana "E se eu xingar o app?"
    st_qualidade "Pode xingar! Eu anoto até isso, que eu quero ver em que hora deu vontade."
    show st_estudante thinking
    st_estudante "Isso precisa de um nome, gente. Que tal... Clube das Testers?"
    hide st_npc_joana
    show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane at planos_posicao(center_zoom)
    st_npc_rayane "Clube precisa de camisa."
    st_estudante "E a Joana acha erro até em placa de ônibus. Imagina em app."

    show st_qualidade neutral
    show st_estudante neutral
    st_qualidade "Clube das Testers, então. Sem camisa. O primeiro teste fica pro próximo encontro."
    if energia_cansaco():
        st_qualidade "E você, toma um suco antes de ir. Observar cansa mais do que parece."
    "{i}Rayane já está desenhando uma camisa no guardanapo.{/i}"
    hide st_qualidade
    hide st_estudante
    with dissolve
    hide st_npc_joana
    hide st_npc_rayane
    call convivencia_trocar_contato("st_npc_joana")
    call convivencia_trocar_contato("st_npc_rayane")
    return


# ---------------- 2. Cinco tarefas cronometradas ----------------

label im_startup_mentoria_2:
    if im_op["poi"] == "terraco":
        "{i}As três sobem do café para o terraço com o notebook da Bia debaixo do braço. Lorena já arrumou três cadeiras em fila.{/i}"
    else:
        "{i}No bandejão, o clube ocupa a mesa da janela de novo. Joana, Rayane e Bia, cada uma com o próprio celular.{/i}"
    show st_qualidade neutral at planos_posicao(left_zoom)
    with dissolve
    st_qualidade "Hoje o cronômetro é seu. São cinco tarefas, uma pessoa de cada vez. Eu leio, você marca o tempo e anota onde travou."
    st_qualidade "E elas vão pensando em voz alta. Passou pela cabeça, falou."
    "{i}Tarefa 1: lançar o bandejão de R$ 4,50. As três conseguem. Rayane é a mais rápida: doze segundos.{/i}"
    "{i}Tarefa 2: dizer o total do mês. As três conseguem.{/i}"
    "{i}Tarefa 3: achar o gasto de ontem. As três conseguem. Joana ouve a lista inteira pelo leitor de tela e acha antes da Bia.{/i}"
    if im_semana_atual <= 5:
        "{i}Tarefa 4: apagar um gasto lançado errado. As três tentam arrastar para o lado. No beta, ainda não dá para apagar.{/i}"
    else:
        "{i}Tarefa 4: apagar um gasto na versão nova. As três tentam arrastar primeiro. A lixeira fica dentro do gasto.{/i}"
    "{i}No meio da tarefa, Rayane para, aponta a tela e olha para você.{/i}"
    $ npc_encontro_registrar("st_npc_rayane")
    show expression npc_sprite("st_npc_rayane", "thinking") as st_npc_rayane at planos_posicao(center_zoom)
    st_npc_rayane "É aqui?"
    menu (tipo="conversa"):
        "\"O que você acha?\"":
            show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane
            st_npc_rayane "Acho que é arrastando. Tô arrastando... e não vai."
            st_qualidade "(baixinho) Isso, devolveu a pergunta. A tarefa é dela."
        "Apontar para a tela":
            show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane
            st_npc_rayane "Aqui? Ah, tá! Vou tentar."
            show st_qualidade serious
            st_qualidade "(baixinho) Oxe... Agora a gente nunca vai saber se ela ia achar sem ajuda."
            st_qualidade "Tudo bem, acontece com todo mundo. Anota aí \"precisou de ajuda\". Da próxima vez, você devolve: \"o que você acha?\""
            show st_qualidade neutral
    "{i}Tarefa 5: ligar o modo avião, lançar um gasto e dizer se salvou. As três lançam. Nenhuma sabe dizer se salvou.{/i}"
    $ npc_encontro_registrar("st_npc_joana")
    hide st_npc_rayane
    show expression npc_sprite("st_npc_joana", "thinking") as st_npc_joana at planos_posicao(center_zoom)
    st_npc_joana "O leitor disse \"salvo\". Salvo onde? No celular? No servidor? No além?"
    show st_qualidade thinking
    st_qualidade "Agora o relato. E não vale \"foi confuso\", hein? Tem que ter número."
    if im_semana_atual <= 5:
        "{i}Você escreve: \"Tarefa 4: 0 de 3 conseguiram apagar; 3 de 3 tentaram arrastar. Tarefa 5: 0 de 3 souberam dizer se salvou.\"{/i}"
    else:
        "{i}Você escreve: \"Tarefa 4: 3 de 3 tentaram arrastar antes de achar a lixeira. Tarefa 5: 0 de 3 souberam dizer se salvou.\"{/i}"
    show st_qualidade neutral
    $ cam25_foco(0.25, 0.34, 1.14, t=1.8, desfoque=3.0)
    st_qualidade "Cadê a evidência? Tá aqui: três de três."
    st_qualidade "E repara que nenhuma delas disse que o app é ruim. Só de ver o que elas tentaram fazer, já dá pra saber onde esperavam outra coisa."
    $ cam25_sai(1.2)
    hide st_npc_joana
    show expression npc_sprite("st_npc_rayane", "thinking") as st_npc_rayane at planos_posicao(center_zoom)
    st_npc_rayane "Isso conta como camisa?"
    st_qualidade "Conta como relatório, com o seu nome embaixo. Camisa eu vou ver, tá? Não prometo."
    hide st_qualidade
    with dissolve
    hide st_npc_joana
    hide st_npc_rayane
    call convivencia_trocar_contato("st_npc_rayane")
    call convivencia_trocar_contato("st_npc_joana")
    return


# ---------------- 3. O leitor de tela da Joana ----------------

label im_startup_mentoria_3:
    if im_op["poi"] == "terraco":
        "{i}As três sobem do café para o terraço com o notebook da Bia debaixo do braço. Joana senta no lugar mais perto da tomada.{/i}"
    else:
        "{i}No bandejão, Joana escolhe a mesa mais longe da caixa de som. Hoje o teste é dela.{/i}"
    show st_qualidade neutral at planos_posicao(left_zoom)
    with dissolve
    $ npc_encontro_registrar("st_npc_joana")
    show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana at planos_posicao(center_zoom)
    st_npc_joana "Hoje eu mostro como eu uso, e vocês só escutam. Aviso logo: eu ouço no dobro da velocidade."
    "{i}Ela liga o leitor de tela. A voz sai tão rápida que você entende uma palavra em cada três.{/i}"
    show expression npc_sprite("st_npc_joana", "positive") as st_npc_joana
    menu (tipo="conversa"):
        "{i}Ela inclina o celular na sua direção.{/i}"
        "Eu entendi \"GranaGo\" e mais nada.":
            st_npc_joana "Já é um começo! Todo mundo se assusta na primeira vez. Na velocidade normal eu durmo."
        "Pode repetir mais devagar?":
            st_npc_joana "Posso, vou pôr na velocidade normal. Só não demora, que assim eu durmo antes de chegar no total."
        "O que eu escuto primeiro?":
            st_npc_joana "O nome de cada coisa. Eu passo o dedo, ele fala o nome, e eu decido se toco. O problema é quando não tem nome."
    "{i}Ela abre o GranaGo. O leitor fala o total do mês certinho, com reais e centavos. Depois passa pelo ícone de categoria do primeiro gasto e diz só: \"imagem\".{/i}"
    show expression npc_sprite("st_npc_joana", "thinking") as st_npc_joana
    $ cam25_foco(0.28, 0.36, 1.09, t=3.0)
    st_npc_joana "Imagem de quê? Se é a categoria, diz a categoria: alimentação, transporte. Não é segredo!"
    if im_semana_atual <= 5:
        "{i}Depois ela abre o protótipo da confirmação do Davi, instalado como versão de teste. Passa o dedo até a lixeira.{/i}"
        "{i}O leitor diz: \"botão\".{/i}"
        show expression npc_sprite("st_npc_joana", "thinking") as st_npc_joana
        st_npc_joana "Botão. Botão de quê? Eu vou apagar qual gasto, o almoço? Ou a conta inteira?"
        show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana
        st_npc_joana "App especial eu dispenso. Eu só preciso que o botão diga o nome."
        show st_qualidade thinking
        if im_semana_atual <= 4:
            st_qualidade "Anotado. Isso vai pra definição de pronto: nenhum botão sai sem um nome que o leitor fale. Semana que vem eu levo pra equipe."
        else:
            st_qualidade "Anotado! Hoje cedo eu levei isso pra definição de pronto. Agora eu tenho a prova, com a sua voz."
    else:
        "{i}Depois ela abre a versão nova. Passa o dedo até a lixeira.{/i}"
        "{i}O leitor diz: \"Excluir Almoço, R$ 20, botão\".{/i}"
        show expression npc_sprite("st_npc_joana", "thinking") as st_npc_joana
        st_npc_joana "Viu? Quando o botão diz o nome, eu nem lembro que existe leitor de tela."
        show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana
        st_npc_joana "App especial eu dispenso, eu só preciso que o botão diga o nome. Esse aprendeu. O ícone da categoria, ainda não."
        show st_qualidade thinking
        st_qualidade "Anotado. Na próxima versão, a categoria também ganha nome, igual à lixeira."
    st_qualidade "Então vamos lá. Primeiro: o rótulo diz a ação e o objeto. É \"Excluir Almoço, R$ 20\", e não \"lixeira\"."
    st_qualidade "Segundo: nada só por ícone, nada só por cor. Terceiro: botão grande, que dê pra acertar com o polegar no ônibus."
    st_qualidade "Quarto: a ordem de leitura segue a ordem da tela. Se o leitor pula do topo pro rodapé, a pessoa se perde."
    show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana
    st_npc_joana "E quinto: testa com quem usa, no lugar onde a pessoa usa. No simulador ninguém tá em pé num ônibus lotado, né?" id im_startup_mentoria_3_2ba39f27
    show st_qualidade neutral
    st_qualidade "Oxe, o quinto é o melhor! Vou roubar."
    if energia_cansaco():
        "{i}Você fecha os olhos por um segundo e só escuta o leitor. Dá para entender mais do que parecia.{/i}"
    hide st_qualidade
    with dissolve
    $ cam25_sai(1.4)
    hide st_npc_joana
    call convivencia_trocar_contato("st_npc_joana")
    return


# ---------------- 4. Calouros e o pico ----------------

label im_startup_mentoria_4:
    if im_op["poi"] == "terraco":
        "{i}O clube sobe do café para o terraço com uma pessoa a mais: um rapaz de camisa de time do interior, olhando a vista como se fosse um mapa.{/i}"
    else:
        "{i}No bandejão, o clube chega com uma pessoa a mais: um rapaz de camisa de time do interior, segurando a bandeja com as duas mãos.{/i}"
    show st_qualidade neutral at planos_posicao(left_zoom)
    show st_estudante neutral at pessoa_da_porta(planos_posicao(right_zoom))
    with dissolve
    $ cam25_foco(0.50, 0.34, 1.12, t=0)
    $ npc_encontro_registrar("st_npc_rayane")
    show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane at planos_posicao(center_zoom)
    st_npc_rayane "Gente, esse é o Ítalo, meu primo. Ele veio do interior pra matrícula de Engenharia e nunca usou app de finanças."
    $ npc_encontro_registrar("st_npc_italo")
    hide st_npc_rayane
    show expression npc_sprite("st_npc_italo", "neutral") as st_npc_italo at planos_posicao(center_zoom)
    st_npc_italo "Eu anoto num caderno... quando eu lembro."
    st_qualidade "Perfeito. São as mesmas cinco tarefas. Com quem nunca usou, já é outro teste."
    "{i}Tarefa 1: lançar o bandejão. Ítalo encara o botão de mais por vinte segundos antes de tocar.{/i}"
    $ cam25_sai(2.6)
    show expression npc_sprite("st_npc_italo", "neutral") as st_npc_italo
    st_npc_italo "Achei que o mais era pra pôr dinheiro, tipo depósito."
    "{i}Tarefa 2: dizer o total do mês. Ítalo passa o dedo pela tela inteira, duas vezes.{/i}"
    show expression npc_sprite("st_npc_italo", "thinking") as st_npc_italo
    st_npc_italo "Total do mês? Total de quê? Cadê o saldo?"
    "{i}Rayane abre a boca para ajudar. Lorena levanta um dedo, e ela fecha.{/i}"
    show st_qualidade thinking
    st_qualidade "A gente reescreve a tarefa com as palavras dele. Ítalo, quanto você já gastou esse mês?"
    "{i}Ele acha em cinco segundos.{/i}"
    st_qualidade "Viu? A gente tinha escrito a tarefa com as nossas palavras, e quem chega não conhece."
    "{i}Tarefa 3. Achar o gasto de ontem. [NOME_ST_NPC_ITALO] procura a palavra “ontem”, passa direto pela data e volta ao começo da lista.{/i}"
    hide st_npc_italo
    show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane at planos_posicao(center_zoom)
    st_npc_rayane "E ele achou três problemas que a gente nem vê mais!"
    st_qualidade "Três de uma vez! Por isso que eu queria gente diferente. Quem já conhece o app nem tropeça mais nessas coisas."

    show st_estudante thinking
    if im_semana_atual >= 8:
        st_estudante "E hoje foi o primeiro dia de aula, vocês viram? O bandejão abriu às 11h30 e a fila foi até a escada."
        show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane
        st_npc_rayane "Todo mundo lançou o almoço no mesmo minuto. Só do meu lado tinha três celulares com o GranaGo aberto."
    else:
        st_estudante "Agora imagina o primeiro dia de aula. O bandejão abre às 11h30 e a fila vai até a escada."
        show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane
        st_npc_rayane "E todo mundo lança o almoço no mesmo minuto, na saída do caixa. Eu faço isso, todo mundo faz."
    hide st_npc_rayane
    show expression npc_sprite("st_npc_italo", "neutral") as st_npc_italo at planos_posicao(center_zoom)
    st_npc_italo "Então eu vou fazer também, agora que eu sei onde fica o \"quanto gastei\"."
    show st_qualidade neutral
    st_qualidade "Anota aí: comportamento coletivo. É quando mil pessoas fazem a mesma coisa ao mesmo tempo."
    st_qualidade "Se a gente testar com o app vazio, às três da tarde, não vai ver nada disso."
    show st_estudante neutral
    show expression npc_sprite("st_npc_italo", "positive") as st_npc_italo
    menu (tipo="conversa"):
        st_npc_italo "Posso voltar no próximo?"
        "Pode. Você achou três problemas.":
            st_npc_italo "Achei? Eu tava aqui pensando que tinha errado três vezes, e com vergonha da Rayane."
        "Traz o caderno também.":
            st_npc_italo "Trago, se eu lembrar onde ele tá. Tem conta ali de março que eu nem sei mais o que é."
        "Do que você mais gostou?":
            st_npc_italo "De poder errar e ninguém achar ruim. Na matrícula eu errei uma folha e voltei pro fim da fila."
    hide st_npc_italo
    show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane at planos_posicao(center_zoom)
    st_npc_rayane "Ele quer a camisa."
    hide st_qualidade
    hide st_estudante
    with dissolve
    hide st_npc_rayane
    hide st_npc_italo
    call convivencia_trocar_contato("st_npc_rayane")
    call convivencia_trocar_contato("st_npc_italo")
    return


# ---------------- 5. O primeiro relato de bug do clube ----------------

label im_startup_mentoria_5:
    if im_op["poi"] == "terraco":
        "{i}As três sobem do café para o terraço com o notebook da Bia debaixo do braço. Rayane vem na frente, com o celular trincado na mão.{/i}"
    else:
        "{i}No bandejão, Rayane chega antes de todo mundo, com o celular trincado na mão e cara de quem tem uma denúncia.{/i}"
    show st_qualidade neutral at planos_posicao(left_zoom)
    show st_estudante neutral at pessoa_da_porta(planos_posicao(right_zoom))
    with dissolve
    $ npc_encontro_registrar("st_npc_rayane")
    show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane at planos_posicao(center_zoom)
    st_npc_rayane "Mandei no grupo do clube agora há pouco: \"o app bugou\"."
    st_qualidade "Oxe, bugou como?"
    show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane
    $ cam25_foco(0.50, 0.34, 1.10, t=2.2)
    st_npc_rayane "Bugou, ué! Bugou bugado."
    show st_qualidade thinking
    st_qualidade "Mostra a receita pra ela."
    "{i}Você escreve no guardanapo, uma linha por item: o que fez, o que aconteceu, o que esperava, os passos, o aparelho, a versão do app, se acontece sempre, e um print sem dado real.{/i}"
    st_qualidade "Começa pelo que você fez, depois o que aconteceu e o que você esperava. O resto ajuda o Davi a chegar no mesmo lugar."
    "{i}Rayane reescreve, devagar, apagando duas vezes.{/i}"
    show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane
    st_npc_rayane "\"Celular de 2018, teclado sem vírgula. Digitei 4.50 no bandejão. Salvou R$ 450,00. Esperava R$ 4,50. Acontece sempre que uso ponto.\""
    st_estudante "Égua! Tá melhor que os relatórios da minha monitoria."
    show st_qualidade neutral
    st_qualidade "Agora o Davi consegue repetir sem te ligar. Quem não tava lá lê isso e chega no mesmo lugar."
    "{i}Rayane manda no grupo. Cinco minutos depois, o celular da Lorena vibra.{/i}"
    $ cam25_sai(1.0)
    hide st_estudante
    hide st_npc_rayane
    call mensagem_recebida_entrada("st_mobile") from _feedback_mentoria_281
    show st_mobile portrait at retrato_remoto
    with dissolve
    st_mobile "(mensagem) Pô, reproduzi de primeira! Teclado sem vírgula, o ponto vira separador de milhar. 4.50 vira 450,00."
    st_mobile "(mensagem) Vai pra fila com prioridade. E se a Bia digitou 4.5, virou 45: acho que isso explica aquele R$ 45 dela na inspeção. Valeu, clube!"
    st_qualidade "De primeira, viu? O Davi nem precisou perguntar que celular era."
    hide st_mobile
    show st_estudante neutral at planos_posicao(right_zoom)
    with dissolve
    show st_qualidade neutral

    show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane at planos_posicao(center_zoom)
    menu (tipo="conversa"):
        st_npc_rayane "Eu achei um bug. Eu. Com um celular de 2018."
        "E escreveu melhor do que eu.":
            st_npc_rayane "Sério? Escreve isso no guardanapo, com data, que eu vou mandar no grupo da república agora!"
        "\"Bugou bugado\" também tinha seu charme.":
            st_npc_rayane "Tinha, né? Agora imagina o Davi lendo só aquilo e tentando adivinhar o que eu fiz. Ia me ligar umas dez vezes!"
        "O que você quer achar agora?":
            st_npc_rayane "Agora eu quero achar um no celular da Joana, que ela vive dizendo que o problema é o meu!"
    $ npc_encontro_registrar("st_npc_joana")
    hide st_npc_rayane
    show expression npc_sprite("st_npc_joana", "positive") as st_npc_joana at planos_posicao(center_zoom)
    st_npc_joana "Foi por isso que você achou. Num celular novo, ninguém ia ver."
    "{i}Lorena tira da bolsa o caderninho de frases das avaliações, gasto nas pontas, e põe na frente da Bia.{/i}"
    st_qualidade "Bia, a partir de hoje quem coordena o clube é você."
    show st_estudante thinking
    st_estudante "Eu? Tipo assim... eu?"
    st_qualidade "Vocês acham o que eu não acho, e ainda sabem relatar. Mas eu vou continuar aparecendo, que eu gosto do suco."
    show st_estudante neutral
    st_estudante "Então eu cuido do caderno, e a Rayane cuida da camisa."
    hide st_npc_joana
    show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane at planos_posicao(center_zoom)
    st_npc_rayane "FINALMENTE!"
    "{i}Você olha para a mesa: um guardanapo com uma receita de relato, um caderno passando de mão e três pessoas que agora testam sem precisar de ninguém da GranaGo do lado.{/i}"
    hide st_qualidade
    hide st_estudante
    with dissolve
    hide st_npc_joana
    hide st_npc_rayane
    call convivencia_trocar_contato("st_npc_rayane")
    call convivencia_trocar_contato("st_npc_joana")
    return
