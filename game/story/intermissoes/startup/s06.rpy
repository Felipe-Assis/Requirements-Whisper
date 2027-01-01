# s06.rpy
# Rota Startup, tempo livre da semana 6: terça, 18h às 21h, dentro da st_16
# (depois dos testes da Lorena). Design: docs/design/intermissoes-startup.md,
# semana 6. O motor aplica tempo, energia, amizade, pistas e registro extra
# depois de cada label; aqui só as falas.

label im_startup_abertura_6:
    $ cam25_foco(0.30, 0.42, 1.08, t=7.0, desfoque=0.8)
    "{i}Terça, seis da tarde. Os dois PRs passaram no celular da Lorena. O coworking esvazia, mas quase ninguém foi para casa.{/i}"
    "{i}No mapa, um lugar novo: a Aceleradora Maré, no Cais da Maré, onde o Vinícius ensaia o pitch hoje.{/i}"
    if energia_cansaco():
        "{i}Você boceja olhando para a janela. O dia foi longo, e a noite livre vai ser mais curta.{/i}"
    $ cam25_sai(1.0)
    return


# -------------------------------
# Mesa da equipe
# -------------------------------
label im_startup_s6_ajudar_st_mobile:
    show st_mobile neutral at planos_posicao(left_zoom)
    with dissolve
    st_mobile "Bora montar o pacote das lojas? É print, descrição, lista de envio... A parte chata do lançamento."
    st_mobile "Regra número um: nada de gasto de verdade nos prints. Nem da Bia, nem de ninguém."
    "{i}Vocês criam uma conta de teste e lançam gastos inventados: bandejão R$ 4,50, xerox R$ 2,40, passagem R$ 4,70. Um estudante que não existe, com um mês bem comportado.{/i}"
    "{i}Você tira os prints no Tijolo e no Foguete. Davi confere um por um, procurando qualquer nome real escondido.{/i}"

    show st_mobile thinking at planos_posicao(left_zoom)
    st_mobile "Agora a lista de envio. Abre o histórico das versões do beta, que eu quero ver quanto tempo a loja levou."
    "{i}O histórico é uma tabela comprida. Você procura a última versão enviada para o Google.{/i}"

    "{i}Enviada numa quarta. Liberada na sexta. Dois dias inteiros parada em revisão.{/i}"
    "{i}Duas linhas acima, uma versão anterior tem uma marca vermelha: rejeitada. O motivo, em inglês curto: faltava o link da política de privacidade.{/i}"
    show st_mobile serious at planos_posicao(left_zoom)
    $ cam25_foco(0.75, 0.36, 1.09, t=3.0)
    st_mobile "Ah, essa eu lembro. Perdi três dias por causa de um link. Um link!"
    st_mobile "E a última ainda ficou dois dias na fila. Loja não tem pressa nenhuma."

    show st_mobile neutral at planos_posicao(left_zoom)
    menu (tipo="conversa"):
        "{i}Você anota as duas datas e o motivo da rejeição no caderno, ao lado da lista de envio.{/i}"
        "Então a gente envia com folga.":
            st_mobile "Com muita folga! Eu já deixei uma semana na agenda, e ainda tô achando pouco. Eu nunca vi loja rápida, mano."
        "Eu confiro o link, você confere os prints?":
            st_mobile "Fechou! Abre o link no celular também, que da outra vez no meu computador abria. Foi assim que eu perdi três dias."
    st_mobile "Então tá: política de privacidade com link, confere. Prints sem dado real, confere. Pô, a gente tá ficando profissional!"
    hide st_mobile
    with dissolve
    $ cam25_sai(1.4)
    return


label im_startup_s6_conversar_st_mobile:
    show st_mobile neutral at planos_posicao(left_zoom)
    with dissolve
    $ cam25_foco(0.25, 0.34, 1.12, t=0)
    "{i}Davi come uma fatia de pizza fria que sobrou do almoço, direto da caixa, com o celular de teste apoiado na lata de guaraná.{/i}"
    st_mobile "Quer? Tá fria, mas é honesta."
    st_mobile "Hoje foi o dia mais calmo de PR desde que eu entrei aqui. Sério! Ninguém gritou, ninguém reverteu nada."
    $ cam25_sai(2.6)
    show st_mobile thinking at planos_posicao(left_zoom)
    st_mobile "O seu PR eu li em dez minutos. O meu, a Lorena testou em meia hora. Mandar coisa pequena é outra vida."
    if energia_cansaco():
        st_mobile "E, mano, daqui a pouco vai pra casa. Amanhã a gente vai precisar de você."
    show st_mobile neutral at planos_posicao(left_zoom)
    menu (tipo="conversa"):
        "{i}Ele vira a caixa para o seu lado. Sobrou uma fatia.{/i}"
        "Aceito a pizza honesta.":
            st_mobile "Sabia que você ia querer! Pega guardanapo, que essa aí escorre. E nem precisa esquentar, fria é até melhor."
        "Calmo demais. Desconfio.":
            st_mobile "Não fala isso perto do servidor! Eu também tô desconfiado, mano. Já olhei o painel umas três vezes hoje."
        "Come você, foi seu PR que deu trabalho.":
            st_mobile "Pô, não precisava lembrar! Meia hora a Lorena ficou em cima dele. Mas eu como, que hoje eu nem jantei."
    hide st_mobile
    with dissolve
    return


label im_startup_s6_ajudar_st_techlead:
    show st_techlead neutral at planos_posicao(right_zoom)
    with dissolve
    st_techlead "Chegou na hora do ensaio. Eu vou montar a ferramenta do teste de carga e queria alguém olhando junto."
    st_techlead "Antes de tudo: dado real não entra aqui. Os usuários são de mentira, e os gastos também."
    "{i}Ele abre um script que cria cinquenta estudantes inventados. Cada um abre o app, lança um gasto e pede a lista.{/i}"
    if pista_tem("st_p_conexoes"):
        st_techlead "Lembra da festa? Duzentas pessoas, e as conexões foram pra 80%%. Vamos ver se acontece com menos gente."
    else:
        st_techlead "Na noite da festa dos mil, eu vi uma coisa no painel do banco que me preocupou. Quero ver se acontece de novo com menos gente."
    show st_techlead thinking at planos_posicao(right_zoom)
    $ cam25_foco(0.75, 0.34, 1.10, t=2.2)
    st_techlead "Fica de olho nas conexões abertas do banco, que eu cuido do resto."
    "{i}Otávio aperta Enter. No painel, o tempo de resposta mal se mexe.{/i}"
    "{i}A linha das conexões, não. Ela estava em dez e sobe de uma vez: trinta, quarenta, sessenta.{/i}"
    menu (tipo="conversa"):
        "{i}A linha encosta no sessenta, e ele está olhando para o outro gráfico.{/i}"
        "Sessenta!":
            st_techlead "Sessenta? Parei. E isso com cinquenta pessoas de mentira, lançando um gasto cada uma."
        "Para, para!":
            st_techlead "Parei, parei. Deixa eu ver... Sessenta. E olha que são cinquenta pessoas de mentira, com um gasto cada uma."
    st_techlead "Veja bem: o banco ainda tá aguentando. Mas olha como as conexões já subiram com tão pouca gente."
    st_techlead "Se com cinquenta já foi assim, imagina o bandejão no primeiro dia de aula."
    show st_techlead serious at planos_posicao(right_zoom)

    show st_techlead neutral at planos_posicao(right_zoom)
    st_techlead "Hoje foi só pra afinar a ferramenta. O cenário de verdade quem define é você, semana que vem: quantas pessoas, fazendo o quê, em que horário."
    "{i}Você anota no caderno: dez conexões paradas, sessenta com cinquenta usuários de mentira.{/i}"

    hide st_techlead
    with dissolve
    $ cam25_sai(1.0)
    return


label im_startup_s6_conversar_st_techlead:
    show st_techlead neutral at planos_posicao(right_zoom)
    with dissolve
    st_techlead "Às nove eu fecho o notebook, aconteça o que acontecer. Já avisei o Davi."
    "{i}Ele aponta para um post-it amarelo colado na tampa do notebook: “21h”.{/i}"
    show st_techlead thinking at planos_posicao(right_zoom)
    $ cam25_foco(0.75, 0.36, 1.07, t=5.0)
    st_techlead "Eu não publico na sexta, não publico tudo junto e não fico depois das nove. As três regras nasceram na mesma noite."
    st_techlead "Aquela sexta de 2009. Publiquei às seis da tarde, caiu às sete, e eu fiquei até de madrugada consertando sozinho. E quanto mais eu mexia, mais eu estragava."
    show st_techlead neutral at planos_posicao(right_zoom)
    menu (tipo="conversa"):
        "{i}Ele confere a hora e alisa a ponta do post-it que começou a soltar.{/i}"
        "E se cair às nove e cinco?":
            st_techlead "Aí eu desligo o que é novo, aviso vocês e vou dormir. O conserto mesmo eu faço de manhã, depois do café."
        "Por que ninguém te ajudou naquela noite?":
            st_techlead "Porque eu não chamei ninguém. Fiquei com vergonha de ligar no meio do aniversário. Hoje eu ligava."
        "Você cumpre mesmo?":
            st_techlead "Quase sempre. Semana passada eu fiquei até as nove e meia, e o Davi veio me mostrar o post-it, sem falar nada."
    st_techlead "Com a cabeça cansada a gente não conserta nada, só deixa mais trabalho pro dia seguinte."
    hide st_techlead
    with dissolve
    $ cam25_sai(1.2)
    return


# -------------------------------
# Sala de vidro (luz apagada)
# -------------------------------
label im_startup_s6_estudar_sala_vidro:
    $ cam25_foco(0.70, 0.42, 1.08, t=7.0, desfoque=0.8)
    "{i}A sala de vidro está escura. Você acende só a luminária do canto, e os post-its da parede viram sombras coloridas.{/i}"
    "{i}Você lê sobre teste de carga devagar. Sem uma meta marcada antes, como saber se o resultado foi bom?{/i}"
    "{i}Numa folha, você desenha um painel imaginário. No meio, o tempo da lista. Em volta, o que também precisa de olho: erros, conexões abertas no banco, a fila de envios e o custo da nuvem no fim do mês.{/i}"
    "{i}Embaixo, três perguntas para o cenário: quantas pessoas, fazendo o quê, em que horário.{/i}"

    if energia_cansaco():
        "{i}A luminária é a única luz acesa no andar. Você percebe que leu o mesmo parágrafo duas vezes e decide parar na próxima página.{/i}"
    menu (tipo="vida"):
        "{i}O painel do desenho tem espaço para mais uma linha.{/i}"
        "Usar só pessoas de mentira.":
            "{i}Nunca dados reais de pessoas. Você inventa um nome para a primeira, e ela já ganha um bandejão lançado.{/i}"
        "Marcar o horário do almoço.":
            "{i}Você sombreia as onze e meia. E sublinha, embaixo: usuários de mentira, dados de mentira.{/i}"
    $ cam25_sai(1.0)
    return


# -------------------------------
# Café da esquina
# -------------------------------
label im_startup_s6_conversar_st_estudante:
    show st_estudante neutral at planos_posicao(left_zoom)
    with dissolve
    if mentoria_feitos() >= 1:
        st_estudante "Olha quem chegou! Você já conhece a Joana e a Rayane, né? Hoje a gente veio testar a versão nova antes de todo mundo."
    else:
        st_estudante "Olha a turma da minha república aqui! A [NOME_ST_NPC_JOANA] é da Letras, a [NOME_ST_NPC_RAYANE] é da Educação Física, e hoje a gente se juntou pra testar a versão nova."
        $ npc_encontro_registrar("st_npc_joana")
        show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana at planos_posicao(center_zoom)
        st_npc_joana "E a gente já é tester oficial da GranaGo, viu? Só falta o crachá."

    show st_estudante thinking at planos_posicao(left_zoom)
    st_estudante "A gente começou ajudando a Lorena, e agora não para mais."
    st_estudante "Quando a gente viu, tinha virado equipe de qualidade sem salário!"
    $ npc_encontro_registrar("st_npc_rayane")
    hide st_npc_joana
    show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane at planos_posicao(center_zoom)
    st_npc_rayane "Salário não tem. Mas o pão de queijo daqui conta como benefício."
    show st_estudante neutral at planos_posicao(left_zoom)
    $ cam25_foco(0.75, 0.36, 1.09, t=3.0)
    menu (tipo="conversa"):
        st_estudante "Sexta tem teste do clube, com o pessoal do primeiro ano. Se você quiser vir, tem cadeira."
        "Guarda uma pra mim.":
            st_npc_rayane "Guardo, guardo! Mas chega cedo, que tem uma que balança, e da última vez fui eu que fiquei com ela."
        "Se eu for, eu fico só olhando?":
            st_estudante "Só olhando! Eu achei que ia ser moleza. Aí a menina travou no botão, e eu tive que sentar em cima da mão."
        "Quem paga o pão de queijo?":
            st_npc_rayane "Então, é isso que eu quero saber! Semana passada foi a Joana, e ela já avisou que não vai ser ela de novo."
    hide st_estudante
    with dissolve
    $ cam25_sai(1.4)
    hide st_npc_joana
    hide st_npc_rayane
    return


label im_startup_s6_observar_cafe:
    "{i}No café da esquina, três celulares em cima da mesinha, ao lado de uma cesta de pão de queijo. A Bia, a Joana e a Rayane testam a versão que vai para as lojas.{/i}"
    "{i}Você senta na mesa ao lado e abre o caderno, em silêncio. Hoje é só olhar, sem ajudar.{/i}"
    show st_estudante neutral at planos_posicao(left_zoom)
    with dissolve
    $ cam25_foco(0.50, 0.34, 1.12, t=0)
    if mentoria_feitos() < 1:
        st_estudante "Ah, oi! Hoje eu trouxe reforço lá da república. A [NOME_ST_NPC_JOANA] e a [NOME_ST_NPC_RAYANE] testam tudo comigo, viu?"
        st_estudante "Pode olhar à vontade, a gente finge que você é a parede."
    "{i}A Joana usa o celular com a fonte enorme e o leitor de tela ligado. Ela passa o dedo pela lista, e uma voz rápida lê cada linha.{/i}"
    "{i}Ela para na lixeira ao lado de um gasto. A voz diz: “Excluir Xerox, R$ 2,40”.{/i}"
    $ npc_encontro_registrar("st_npc_joana")
    show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana at planos_posicao(center_zoom)
    st_npc_joana "Olha só, agora ele diz o nome! Antes era só “botão”, e eu tinha que adivinhar."
    $ cam25_sai(2.6)
    show expression npc_sprite("st_npc_joana", "positive") as st_npc_joana
    st_npc_joana "Eu já tava sem paciência com esse botão, viu? Agora eu aprovo."
    "{i}A Rayane está na janela, onde o 4G dela pega pela metade. Ela toca em Excluir num café de R$ 3,50.{/i}"
    "{i}A confirmação aparece. Ela toca em Cancelar. Depois desce a lista inteira, devagar, e confere o total duas vezes.{/i}"
    $ npc_encontro_registrar("st_npc_rayane")
    hide st_npc_joana
    show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane at planos_posicao(center_zoom)
    if st_candidata_efetiva() == "A":
        show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane
        st_npc_rayane "Ué. Eu cancelei, e o café foi embora assim mesmo."
        st_npc_rayane "Vou anotar pra Lorena. Com hora e tudo, que ela gosta."
    else:
        st_npc_rayane "Ficou! O café ficou, o total ficou... Não mudou nada!"
        show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane
        st_npc_rayane "E com internet ruim e tudo. Antes eu não confiava nem com internet boa."
    show st_estudante thinking at planos_posicao(left_zoom)
    "{i}A Bia lança o bandejão do dia, R$ 4,50, e fica olhando o total por um tempo, sem dizer nada.{/i}"
    st_estudante "R$ 312,40 até a bolsa cair. E eu acredito nesse número."
    show st_estudante neutral at planos_posicao(left_zoom)
    menu (tipo="conversa"):
        "{i}Ela sorri para a tela. Não para vocês: para o total.{/i}"
        "O que mudou para você?":
            st_estudante "Ontem eu fui dormir e só hoje lembrei que não tinha conferido no caderno. Eu esqueci! Eu nunca esqueço."
        "Não digo nada.":
            "{i}Ela passa o dedo no canto do caderno de capa de flores e deixa ele fechado. Depois repara em você, e ri.{/i}"
    hide st_estudante
    with dissolve
    if st_candidata_efetiva() == "A":
        "{i}No seu caderno, três linhas: o rótulo da lixeira funcionou com o leitor de tela; cancelar tirou o café da lista; a Bia ainda confia no total.{/i}"
    else:
        "{i}No seu caderno, três linhas: o rótulo da lixeira funcionou com o leitor de tela; cancelar no 4G fraco não mudou nada; a Bia confia no total.{/i}"
    hide st_npc_joana
    hide st_npc_rayane
    return


# -------------------------------
# Terraço
# -------------------------------
label im_startup_s6_conversar_st_mentora:
    show st_mentora neutral at planos_posicao(left_zoom)
    with dissolve
    "{i}Tainá está encostada no guarda-corpo, de casaco, olhando a enseada.{/i}"
    st_mentora "Acabei de voltar da aceleradora. Foi uma hora de reunião que podia ter sido um e-mail."
    show st_mentora thinking at planos_posicao(left_zoom)
    $ cam25_foco(0.25, 0.34, 1.10, t=2.2)
    st_mentora "Posso confessar uma coisa? Eu tô nervosa com a 1.0. Desde o banco eu não lançava nada tão grande."
    st_mentora "Aí eu olho pro quadro e vejo cartão pequeno, teste escrito, risco com dono... e o nervoso diminui um pouco."
    show st_mentora neutral at planos_posicao(left_zoom)
    menu (tipo="conversa"):
        "{i}Lá embaixo, um ônibus fecha a porta e sai.{/i}"
        "Eu também tô com medo.":
            st_mentora "Ai, que bom ouvir isso! Eu passei o dia todo achando que era só eu, e fazendo cara de tranquila."
        "O que você faria se desse errado?":
            st_mentora "Eu desligava o que a gente acabou de lançar, avisava todo mundo e só depois ia tentar entender o que foi."
        "Você parece calma.":
            st_mentora "É costume do banco! Lá eu aprendi a fazer cara de calma com a fila na porta. Mas eu dormi mal, viu?"
    st_mentora "Sexta tem revisão da semana com bolo. Cada um conta uma coisa que deu certo e uma que deu errado."
    st_mentora "E virar a noite ninguém precisa, tá? Agora, faltar no bolo não pode!"
    hide st_mentora
    with dissolve
    $ cam25_sai(1.0)
    return


label im_startup_s6_conversar_st_qualidade:
    show st_qualidade neutral at planos_posicao(right_zoom)
    with dissolve
    st_qualidade "Senta aqui. Tô juntando as anotações do teste com o pessoal do primeiro ano."
    "{i}No tablet, cinco colunas, uma por estudante, e uma anotação repetida em quatro delas.{/i}"
    show st_qualidade thinking at planos_posicao(right_zoom)
    st_qualidade "A tarefa era “lance o almoço de hoje”. Aí quatro dos cinco foram no “+” e ficaram procurando onde botar o dinheiro que entrou."
    st_qualidade "Eles acharam que o “+” era pra adicionar dinheiro, e não gasto."

    st_qualidade "Oxe, eu nunca tinha pensado nisso! Pra quem tá chegando, “+” é dinheiro entrando."
    show st_qualidade neutral at planos_posicao(right_zoom)
    $ cam25_foco(0.75, 0.36, 1.07, t=5.0)
    menu (tipo="conversa"):
        st_qualidade "A gente que fez o app lê “+” como “novo gasto” há meses, nem enxerga mais."
        "Eu também leria “dinheiro entrando”.":
            st_qualidade "Tá vendo? E você trabalha aqui! Na conta você não entra, que não vale, mas me ajuda. Eu achava que o problema era a letra pequena."
        "E o quinto, como acertou?":
            st_qualidade "Esse já usava outro app parecido, nem leu nada. Foi direto no “+”, de memória. Por isso eu não conto ele como prova."
        "Escreve “Novo gasto” no botão.":
            st_qualidade "Pode ser, e pode ser que eles entendam outra coisa! Vou levar a ideia, e a gente testa de novo com outros cinco."
    st_qualidade "Cadê a evidência? Tá aqui: quatro de cinco. Amanhã eu levo pro Davi."
    hide st_qualidade
    with dissolve
    $ cam25_sai(1.2)
    return


# -------------------------------
# Aceleradora Maré
# -------------------------------
label im_startup_s6_ajudar_st_ceo:
    show st_ceo neutral at planos_posicao(right_zoom)
    with dissolve
    st_ceo "Você veio! Eu preciso de alguém com cronômetro e coragem, porque eu vou tentar fazer o pitch em três minutos."
    st_ceo "A mentora da aceleradora vai assistir. Ela foi investidora por dez anos. Meu, todo mundo que ensaia com ela sai mudando um monte de coisa!"
    "{i}O auditório do galpão está quase vazio. Na terceira fila, uma mulher de cabelo grisalho e caderno fechado no colo. Você senta duas cadeiras ao lado e prepara o cronômetro.{/i}"
    "{i}Vinícius sobe ao palco. Mil estudantes, festa, curva de cadastros, mercado, concorrentes, a história da mãe e uma lista de tudo o que a GranaGo ainda vai fazer.{/i}"
    "{i}O cronômetro passa de três minutos. Você levanta a mão, como combinaram. Ele não vê.{/i}"
    "{i}Quatro minutos e quarenta segundos.{/i}"
    show st_ceo thinking at planos_posicao(right_zoom)
    st_ceo "E então? Pode falar, eu aguento!"
    "{i}A mentora abre o caderno pela primeira vez. Não anota nada. Faz uma pergunta só:{/i}"
    "{i}“Dos estudantes que entraram há um mês, quantos ainda usam?”{/i}"
    "{i}Silêncio no auditório. Vinícius olha para os slides, depois para você.{/i}"
    st_ceo "Ela ouviu quatro minutos de mim e só quis saber isso."
    "{i}Vocês descem para a última fila com o notebook. Você lê o tempo de cada parte em voz alta, e ele decide o que sai.{/i}"
    "{i}Sai o mercado. Saem os concorrentes. Sai a lista do futuro. Sai a curva de cadastros.{/i}"
    show st_ceo neutral at planos_posicao(right_zoom)
    $ cam25_foco(0.75, 0.34, 1.14, t=1.8, desfoque=3.0)
    menu (tipo="conversa"):
        st_ceo "Quatro slides a menos. Dói..."
        "E a história da sua mãe?":
            st_ceo "Essa fica! Meu, se eu tirar a minha mãe do pitch, ela descobre. E aí eu tenho que me explicar no domingo."
        "Ficou melhor.":
            st_ceo "Ficou, né? Que raiva! Eu passei um fim de semana inteiro naquele slide dos concorrentes, e ele não faz falta nenhuma."
        "Dói mais que aquele silêncio?":
            st_ceo "Não, o silêncio foi pior! Uma coisa é saber quantos voltam na semana seguinte. Ela perguntou de um mês. E eu lá, de boca aberta."
    st_ceo "Se a pergunta é essa, a resposta tem que estar no centro do pitch. No apêndice ninguém vê!"
    "{i}No caderno, você anota a pergunta da mentora, palavra por palavra.{/i}"

    hide st_ceo
    with dissolve
    $ cam25_sai(1.2)
    return


label im_startup_s6_conversar_st_ceo:
    show st_ceo neutral at planos_posicao(right_zoom)
    with dissolve
    st_ceo "Olha esse palco! No demo day, essas cadeiras vão estar todas ocupadas."
    show st_ceo thinking at planos_posicao(right_zoom)
    $ cam25_foco(0.25, 0.36, 1.09, t=3.0)
    st_ceo "Sabe o que eu não conto pra ninguém? Eu tenho medo de palco. Muito!"
    st_ceo "Em reunião eu falo sem parar. Aí eu subo num palco, a mão sua e eu esqueço o nome da empresa. Da minha empresa!"
    show st_ceo neutral at planos_posicao(right_zoom)
    menu (tipo="conversa"):
        "{i}Ele olha para as cadeiras vazias.{/i}"
        "Escolhe um rosto e fala pra ele.":
            st_ceo "Um rosto só? Então é a minha mãe, que vai tá na primeira fila. Tomara que ela não chore, senão eu choro junto!"
        "Ninguém ia adivinhar.":
            st_ceo "É que eu disfarço falando! Reparou que eu não paro de andar no palco? É pra ninguém ver a perna tremendo."
        "Se esquecer o nome, lê na camiseta.":
            st_ceo "Meu, é isso! Vou de camiseta da empresa. Só que o nome fica no meu peito, eu vou ter que ler de cabeça pra baixo..."
    st_ceo "Hoje eu ensaio até a voz cansar. No demo day, eu quero estar entediado de tanto saber o texto."
    hide st_ceo
    with dissolve
    $ cam25_sai(1.4)
    return
