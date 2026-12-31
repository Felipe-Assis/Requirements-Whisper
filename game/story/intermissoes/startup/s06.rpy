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

    show st_mobile thinking at planos_posicao(left_zoom)
    st_mobile "Agora a lista de envio. Abre o histórico das versões do beta, que eu quero ver quanto tempo a loja levou."

    "{i}Enviada numa quarta. Liberada na sexta. Dois dias inteiros parada em revisão.{/i}"
    "{i}Duas linhas acima, uma versão anterior tem uma marca vermelha: rejeitada. O motivo, em inglês curto: faltava o link da política de privacidade.{/i}"
    show st_mobile serious at planos_posicao(left_zoom)
    $ cam25_foco(0.75, 0.36, 1.09, t=3.0)
    st_mobile "Ah, essa eu lembro. Perdi três dias por causa de um link. Um link!"

    show st_mobile neutral at planos_posicao(left_zoom)
    menu (tipo="conversa"):
        "{i}As duas datas e o motivo ficam no seu caderno.{/i}"
        "Então a gente envia com folga.":
            st_mobile "Com muita. Loja rápida, mano, isso aí é lenda."
        "Eu confiro o link, você confere os prints?":
            st_mobile "Fechou! Pô, a gente tá ficando profissional."
    hide st_mobile
    with dissolve
    $ cam25_sai(1.4)
    return


label im_startup_s6_conversar_st_mobile:
    show st_mobile neutral at planos_posicao(left_zoom)
    with dissolve
    $ cam25_foco(0.25, 0.34, 1.12, t=0)
    "{i}Davi come uma fatia de pizza fria que sobrou do almoço, direto da caixa.{/i}"
    st_mobile "Quer? Tá fria, mas é honesta."
    st_mobile "Hoje foi o dia mais calmo de PR desde que eu entrei aqui."
    $ cam25_sai(2.6)
    show st_mobile thinking at planos_posicao(left_zoom)
    st_mobile "O seu PR eu li em dez minutos. O meu, a Lorena testou em meia hora. Pequeno é outra vida."
    if energia_cansaco():
        st_mobile "E, mano, daqui a pouco vai pra casa. Amanhã a gente vai precisar de você."
    show st_mobile neutral at planos_posicao(left_zoom)
    menu (tipo="conversa"):
        "{i}Ele vira a caixa para o seu lado. Sobrou uma fatia.{/i}"
        "Aceito a pizza honesta.":
            st_mobile "Sabia! Só não esquenta, que perde o respeito."
        "Calmo demais. Desconfio.":
            st_mobile "Não fala isso perto do servidor!"
        "Come você, foi seu PR que deu trabalho.":
            st_mobile "Pô, essa doeu. Mas eu como."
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
        st_techlead "Na noite da festa dos mil, o banco reclamou de uma coisa. Quero ver se ele reclama de novo com menos gente."
    show st_techlead thinking at planos_posicao(right_zoom)
    $ cam25_foco(0.75, 0.34, 1.10, t=2.2)
    st_techlead "Fica de olho nas conexões abertas do banco, que eu cuido do resto."
    "{i}Otávio aperta Enter. No painel, o tempo de resposta mal se mexe.{/i}"
    "{i}A linha das conexões, não. Ela estava em dez e sobe de uma vez: trinta, quarenta, sessenta.{/i}"
    menu (tipo="conversa"):
        "{i}A linha encosta no sessenta.{/i}"
        "Sessenta!":
            st_techlead "Parei. E são só cinquenta pessoas de mentira."
        "Para, para!":
            st_techlead "Parei. Bom reflexo. Quanto deu? Sessenta."
    st_techlead "A panela ainda não queimou, mas já deu pra sentir o gosto."
    show st_techlead serious at planos_posicao(right_zoom)

    show st_techlead neutral at planos_posicao(right_zoom)
    st_techlead "Hoje foi só pra afinar a ferramenta. O cenário de verdade quem define é você, semana que vem: quantas pessoas, fazendo o quê, em que horário."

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
        "{i}Ele olha a hora. Faltam alguns minutos para as nove.{/i}"
        "E se cair às nove e cinco?":
            st_techlead "Eu desligo o que é novo e vou dormir. Conserto de manhã."
        "Por que ninguém te ajudou naquela noite?":
            st_techlead "Porque eu não chamei. Essa devia ser a quarta regra."
        "Você cumpre mesmo?":
            st_techlead "Quase sempre. Hoje eu cumpro."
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
    "{i}Você lê sobre teste de carga. A primeira frase que fica: teste sem meta vira opinião.{/i}"
    "{i}Numa folha, você desenha um painel imaginário. No meio, o tempo da lista. Em volta, o que também precisa de olho: erros, conexões abertas no banco, a fila de envios e o custo da nuvem no fim do mês.{/i}"

    if energia_cansaco():
        "{i}Você percebe que leu o mesmo parágrafo duas vezes e decide parar na próxima página.{/i}"
    menu (tipo="vida"):
        "{i}O painel do desenho tem espaço para mais uma linha.{/i}"
        "Usar só pessoas de mentira.":
            "{i}Você dá um nome à primeira. Ela já tem um bandejão lançado.{/i}"
        "Marcar o horário do almoço.":
            "{i}Você sombreia as onze e meia. É ali que aperta.{/i}"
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
        st_estudante "Deixa eu te apresentar. Essa é a Joana, da Letras, e essa é a Rayane, da Educação Física. Elas moram comigo na república."
        $ npc_encontro_registrar("st_npc_joana")
        show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana at planos_posicao(center_zoom)
        st_npc_joana "E testers oficiais da GranaGo. Sem crachá, mas com opinião."

    show st_estudante thinking at planos_posicao(left_zoom)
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
            st_npc_rayane "Guardo. Chegou tarde, fica com a que balança."
        "Se eu for, eu fico só olhando?":
            st_estudante "Só. É mais difícil do que parece."
        "Quem paga o pão de queijo?":
            st_npc_rayane "Agora você falou a minha língua."
    hide st_estudante
    with dissolve
    $ cam25_sai(1.4)
    hide st_npc_joana
    hide st_npc_rayane
    return


label im_startup_s6_observar_cafe:
    "{i}No café da esquina, três celulares em cima da mesinha. A Bia, a Joana e a Rayane testam a versão que vai para as lojas.{/i}"
    "{i}Você senta na mesa ao lado e abre o caderno, sem ajudar.{/i}"
    show st_estudante neutral at planos_posicao(left_zoom)
    with dissolve
    $ cam25_foco(0.50, 0.34, 1.12, t=0)
    if mentoria_feitos() < 1:
        st_estudante "Ah, oi! Essas são a Joana e a Rayane, lá da minha república. Elas testam tudo comigo."
        st_estudante "Pode olhar à vontade, a gente finge que você é a parede."
    "{i}A Joana usa o celular com a fonte enorme e o leitor de tela ligado. Ela passa o dedo pela lista, e uma voz rápida lê cada linha.{/i}"
    "{i}Ela para na lixeira ao lado de um gasto. A voz diz: “Excluir Xerox, R$ 2,40”.{/i}"
    $ npc_encontro_registrar("st_npc_joana")
    show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana at planos_posicao(center_zoom)
    st_npc_joana "Olha só, agora ele diz o nome! Antes era só “botão”, e eu tinha que adivinhar."
    $ cam25_sai(2.6)
    show expression npc_sprite("st_npc_joana", "positive") as st_npc_joana
    st_npc_joana "Esse aqui eu aprovo."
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
            st_estudante "Ontem eu esqueci de conferir no caderno. Esqueci!"
        "Não digo nada.":
            "{i}Ela percebe o seu silêncio e agradece com a cabeça.{/i}"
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
            st_mentora "Que alívio! Achei que era só eu fingindo."
        "O que você faria se desse errado?":
            st_mentora "Desligava, avisava e respirava. Nessa ordem."
        "Você parece calma.":
            st_mentora "É o casaco. Ele engana todo mundo."
    st_mentora "Sexta tem revisão da semana com bolo. Faltar não pode!"
    hide st_mentora
    with dissolve
    $ cam25_sai(1.0)
    return


label im_startup_s6_conversar_st_qualidade:
    show st_qualidade neutral at planos_posicao(right_zoom)
    with dissolve
    st_qualidade "Senta aqui. Tô juntando as anotações do teste com o pessoal do primeiro ano."
    "{i}No tablet, cinco colunas e uma anotação repetida em quatro delas.{/i}"
    show st_qualidade thinking at planos_posicao(right_zoom)
    st_qualidade "A tarefa era “lance o almoço de hoje”. Aí quatro dos cinco foram no “+” e ficaram procurando onde botar o dinheiro que entrou."

    st_qualidade "Oxe, eu nunca tinha pensado nisso! Pra quem tá chegando, “+” é dinheiro entrando."
    show st_qualidade neutral at planos_posicao(right_zoom)
    $ cam25_foco(0.75, 0.36, 1.07, t=5.0)
    menu (tipo="conversa"):
        st_qualidade "A gente que fez o app nem enxerga mais."
        "Eu também leria “dinheiro entrando”.":
            st_qualidade "Tá vendo? Cinco de seis! Amanhã eu levo pro Davi."
        "E o quinto, como acertou?":
            st_qualidade "Já usava outro app. Ele nem leu, foi de memória."
        "Escreve “Novo gasto” no botão.":
            st_qualidade "Pode ser! Eu levo pro Davi, e a gente testa de novo."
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
    st_ceo "A mentora da aceleradora vai assistir. Ninguém sai igual de um ensaio com ela."
    "{i}O auditório do galpão está quase vazio. Na terceira fila, uma mulher de cabelo grisalho e caderno fechado no colo. Você prepara o cronômetro.{/i}"
    "{i}Vinícius sobe ao palco. Mil estudantes, festa, curva de cadastros, mercado, concorrentes, a história da mãe e a lista do futuro.{/i}"
    "{i}O cronômetro passa de três minutos. Você levanta a mão, como combinaram. Ele não vê.{/i}"
    "{i}Quatro minutos e quarenta segundos.{/i}"
    show st_ceo thinking at planos_posicao(right_zoom)
    st_ceo "E então? Pode falar, eu aguento!"
    "{i}A mentora abre o caderno pela primeira vez. Não anota nada. Faz uma pergunta só:{/i}"
    "{i}“Dos estudantes que entraram há um mês, quantos ainda usam?”{/i}"
    "{i}Silêncio no auditório.{/i}"

    "{i}Vocês descem para a última fila. Você lê o tempo de cada parte, e ele decide o que sai.{/i}"
    "{i}Sai o mercado. Saem os concorrentes. Sai a lista do futuro. Sai a curva de cadastros.{/i}"
    show st_ceo neutral at planos_posicao(right_zoom)
    $ cam25_foco(0.75, 0.34, 1.14, t=1.8, desfoque=3.0)
    menu (tipo="conversa"):
        st_ceo "Quatro slides a menos. Dói..."
        "E a história da sua mãe?":
            st_ceo "Essa fica. Nessa ninguém mexe."
        "Ficou melhor.":
            st_ceo "Ficou. Que raiva."
        "Dói mais que aquele silêncio?":
            st_ceo "Não. Nada dói mais que aquele silêncio."
    st_ceo "Se a pergunta é essa, a resposta tem que estar no centro do pitch. No apêndice ninguém vê!"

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
            st_ceo "Minha mãe, então. Primeira fila. Pronto, já suei menos!"
        "Ninguém ia adivinhar.":
            st_ceo "É treino. Pitch eu faço dormindo. Acordado é que é difícil!"
        "Se esquecer o nome, lê na camiseta.":
            st_ceo "Gênio! Vou de camiseta da empresa!"
    hide st_ceo
    with dissolve
    $ cam25_sai(1.4)
    return
