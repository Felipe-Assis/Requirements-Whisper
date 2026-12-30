# s04.rpy
# Rota Startup, tempo livre da semana 4: sexta, 14h30 às 18h, antes da festa
# dos mil (st_14). Design: docs/design/intermissoes-startup.md, semana 4.
# O motor (logic/intermissao.rpy) mostra o fundo do local e aplica tempo,
# energia, amizade, pista e registro extra depois de cada label.

label im_startup_abertura_4:
    scene bg startup_coworking_tarde
    with dissolve
    $ cam25_foco(0.30, 0.42, 1.08, t=7.0, desfoque=0.8)
    "{i}Sexta, duas e meia da tarde. O contador do beta marca 994 estudantes, e o Vinícius atualiza o painel a cada minuto.{/i}"
    "{i}A pizza já está encomendada, “por precaução”. O terraço fechou para arrumar a festa das seis.{/i}"
    if energia_cansaco():
        "{i}Você boceja antes de abrir o mapa. A semana pesou, e hoje o tempo livre vai ser mais curto.{/i}"
    $ cam25_sai(1.0)
    return


# -------------------------------
# Mesa da equipe
# -------------------------------
label im_startup_s4_conversar_st_mobile:
    show st_mobile neutral at planos_posicao(left_zoom)
    with dissolve
    st_mobile "Chega aí! Tô montando o id único da fila, olha que lindo."
    "{i}Na tela, cada gasto ganha um código comprido antes de sair do celular.{/i}"
    st_mobile "É tipo o número do pedido da pizza. Se a pizzaria recebe o pedido 42 duas vezes, ela não faz duas pizzas. Faz uma só e responde “já tá saindo”."
    st_mobile "O servidor vai fazer igual. Chegou o mesmo id de novo? Ele ignora e responde que já tem."
    show st_mobile thinking at planos_posicao(left_zoom)
    st_mobile "Agora, assunto sério: a playlist da festa. Me dá uma sugestão, que a do Vinícius é só podcast de pitch."
    st_mobile "Eu ia abrir com uma música chamada “Duas vezes”. Brincadeira... Talvez."
    "{i}Você sugere uma música. Davi anota no celular de teste, entre dois prints do app.{/i}"
    show st_mobile neutral at planos_posicao(left_zoom)
    $ cam25_foco(0.75, 0.36, 1.09, t=3.0)
    st_mobile "Fechou. Entra logo depois do brinde. E só toca uma vez, prometo."
    hide st_mobile
    with dissolve
    $ cam25_sai(1.4)
    return


# -------------------------------
# Sala de vidro
# -------------------------------
label im_startup_s4_conversar_st_ceo:
    show st_ceo neutral at planos_posicao(right_zoom)
    with dissolve
    # A notícia dos mil corre às 15h (st_14): antes disso o contador ainda não virou.
    if game_hour < 15:
        st_ceo "Você chegou na hora certa! Faltam seis cadastros pra mil. Seis!"
        st_ceo "O post já tá pronto, só falta o número virar. Escuta: “Mil estudantes confiam na GranaGo para cuidar do dinheiro!” Forte, né?"
    else:
        st_ceo "Você viu? Mil! Bateu às três em ponto, e eu ainda não parei de olhar o contador."
        st_ceo "O post sai daqui a pouco. Escuta: “Mil estudantes confiam na GranaGo para cuidar do dinheiro!” Forte, né?"
    menu (tipo="conversa"):
        "Ajudo a deixar o texto mais simples.":
            "{i}Você corta a parte da confiança e deixa “mil estudantes se cadastraram na GranaGo”. É isso que o painel conta.{/i}"
            st_ceo "Ficou mais curto e mais verdadeiro. Detesto quando isso acontece! Vai assim."
        "Pergunto quantos desses mil voltam a usar.":
            show st_ceo thinking at planos_posicao(right_zoom)
            st_ceo "Mil! ..."
            st_ceo "Tá, tá, quantos voltam. Eu sei que a Lorena vai me perguntar a mesma coisa daqui a pouco."
            show st_ceo base_positive at planos_posicao(right_zoom)
            st_ceo "Segunda a gente olha esse número com calma, prometo. Mas hoje me deixa sorrir!"
    show st_ceo neutral at planos_posicao(right_zoom)
    $ cam25_foco(0.75, 0.34, 1.10, t=2.2)
    if game_hour < 15:
        "{i}O celular dele vibra. Ele olha a tela e levanta os dois braços.{/i}"
        st_ceo "Mil! Bateu! Posta, posta, posta!"
    else:
        "{i}Ele aperta Publicar e levanta os dois braços, como se o post fosse gol.{/i}"
        st_ceo "Postado! Agora é pizza!"
    hide st_ceo
    with dissolve
    $ cam25_sai(1.0)
    return


label im_startup_s4_conversar_st_mentora:
    show st_mentora neutral at planos_posicao(left_zoom)
    with dissolve
    st_mentora "Senta aqui um minuto, antes que o Vinícius me chame de novo por causa do post."
    st_mentora "Como foi negociar com ele na segunda? O que tá no documento eu já sei, eu quero saber o que você achou."
    "{i}Você conta. Tainá escuta e abre o registro do acordo no notebook.{/i}"
    show st_mentora thinking at planos_posicao(left_zoom)
    $ cam25_foco(0.25, 0.34, 1.10, t=2.2)
    if st_acordo_opcao == "investigar_agora":
        st_mentora "Ficou de investigar agora, né? O Otávio já marcou a primeira call com a instituição, terça de manhã."
        st_mentora "E a data nova da 1.0, o Vinícius vai conversar com o fundo. Foi ele que pediu pra ficar com essa parte."
    else:
        st_mentora "Ficou a base primeiro, né? E o protótipo do consentimento já tem dono: é o Davi, uma tarde, semana que vem."
        st_mentora "O Vinícius já contou o acordo pro fundo do mesmo jeito que tá aqui. Eu conferi."
    show st_mentora neutral at planos_posicao(left_zoom)
    st_mentora "Eu sempre pergunto do acordo uns dias depois. Se os dois ainda contam do mesmo jeito, é porque foi bom."
    st_mentora "Agora bora, que eu preciso tirar três exclamações daquele post."
    hide st_mentora
    with dissolve
    $ cam25_sai(1.0)
    return


label im_startup_s4_estudar_sala_vidro:
    $ cam25_foco(0.30, 0.42, 1.08, t=7.0, desfoque=0.8)
    "{i}O diagrama da reunião de segunda ainda está no vidro: o celular, a fila, a nuvem, o banco. Ao lado, alguém desenhou uma pizza com o número 42.{/i}"
    "{i}Você pega uma folha e escreve duas frases, uma embaixo da outra.{/i}"
    "{i}“Excluir o gasto X.” Se o pedido chegar duas vezes, o gasto continua excluído. Nada muda.{/i}"
    "{i}“Somar R$ 20 ao total.” Se chegar duas vezes, o total sobe R$ 40. Tudo muda.{/i}"
    if energia_cansaco():
        "{i}Você relê a mesma linha três vezes até ela entrar. A cabeça está lenta hoje, mas a ideia fica.{/i}"
    else:
        "{i}A diferença cabe numa página: uma operação que pode repetir sem estrago, e outra que precisa de uma chave para saber se já aconteceu.{/i}"
    "{i}No fim da folha, você anota a receita: o app manda o id do gasto, e o servidor guarda os ids que já viu.{/i}"
    $ cam25_sai(1.0)
    return


# -------------------------------
# Café da esquina
# -------------------------------
label im_startup_s4_conversar_st_techlead:
    show st_techlead neutral at planos_posicao(right_zoom)
    with dissolve
    "{i}Otávio está na mesinha mais longe da escada, com um espresso e a caneca esmaltada vazia ao lado, só por companhia.{/i}"
    st_techlead "Vim antes do barulho. Lá em cima já tão testando o som."
    st_techlead "Minha filha diz que eu sou o único pai que sai de festa pra descansar. Ela estuda Física em Niterói, e toda sexta me liga pra saber se o manjericão sobreviveu."
    show st_techlead thinking at planos_posicao(right_zoom)
    st_techlead "Veja bem: manjericão é igual a sistema em produção. Não pode faltar água, nem sobrar. E ninguém lembra dele até morrer."
    if energia_cansaco():
        st_techlead "E, pela sua cara, você também tá precisando ir mais devagar hoje. Ninguém vai te dar medalha por ficar até o fim."
    show st_techlead neutral at planos_posicao(right_zoom)
    $ cam25_foco(0.75, 0.34, 1.14, t=1.8, desfoque=3.0)
    st_techlead "Eu vou na festa, sim. Só que eu vou que nem servidor: ligado, mas em modo econômico."
    hide st_techlead
    with dissolve
    $ cam25_sai(1.2)
    return


# -------------------------------
# Bandejão da universidade
# -------------------------------
label im_startup_s4_conversar_st_estudante:
    show st_estudante retorno at planos_posicao(left_zoom)
    "{i}[NOME_ST_ESTUDANTE] está de moletom lilás e calça de bolsos. O boto-cor-de-rosa continua pendurado na mochila.{/i}"
    with dissolve
    st_estudante "Égua, olha isso! Metade da república baixou o app hoje. Sete pessoas, numa tarde só!"
    st_estudante "Eu mostrei o caderno, mostrei o total, contei do almoço duplicado e falei que vocês tão consertando."
    show st_estudante retorno_thinking at planos_posicao(left_zoom)
    st_estudante "Agora eu tô com medo. Se duplicar pra elas, eu mudo de república!"
    "{i}Você conta, sem detalhe técnico, que a equipe está montando uma forma de o servidor reconhecer um gasto repetido.{/i}"
    show st_estudante retorno_positive at planos_posicao(left_zoom)
    $ cam25_foco(0.75, 0.36, 1.09, t=3.0)
    st_estudante "Então eu posso falar que tá chegando? Data eu não prometo, isso eu aprendi com vocês."
    hide st_estudante
    with dissolve
    $ cam25_sai(1.4)
    return


label im_startup_s4_observar_bandejao:
    "{i}Na mesa comprida, a Bia e mais cinco estudantes da república, no lanche da tarde: seis copos de suco e seis celulares. Lorena senta duas mesas para trás, sem chamar atenção.{/i}"
    "{i}Você abre o caderno e faz uma coluna para cada pessoa: quando abre o app e o que faz lá dentro. Sem nomes, só letras.{/i}"
    show st_estudante neutral at planos_posicao(left_zoom)
    with dissolve
    $ cam25_foco(0.25, 0.34, 1.12, t=0)
    "{i}A Bia lança o suco antes de sentar: R$ 6. Confere o total. Guarda o celular.{/i}"
    st_estudante "Vocês lançaram o lanche? É rapidinho, olha."
    hide st_estudante
    with dissolve
    "{i}A primeira colega abre o app só porque a Bia pediu, olha a tela inicial e fecha. Não lança nada.{/i}"
    "{i}A segunda e a terceira instalaram nesta semana, pelo boca a boca da república. O ícone está lá, na segunda página do celular. Nenhuma das duas lançou um gasto até hoje.{/i}"
    "{i}A quarta é a Rayane, colega de república da Bia. Ela nem abre.{/i}"
    $ npc_encontro_registrar("st_npc_rayane")
    show expression npc_sprite("st_npc_rayane", "thinking") as st_npc_rayane at planos_posicao(center_zoom)
    st_npc_rayane "Eu só abro no dia 10, pra ver quanto eu tenho. Depois dá medo."
    "{i}A primeira colega concorda com a cabeça. A quinta também: abre quando a bolsa cai, olha o número e some até o mês seguinte.{/i}"
    show st_estudante thinking at planos_posicao(left_zoom)
    with dissolve
    $ cam25_sai(2.6)
    st_estudante "Nossa... Eu achava que todo mundo fazia igual a mim."
    hide st_estudante
    with dissolve
    show st_qualidade thinking at planos_posicao(right_zoom)
    with dissolve
    st_qualidade "Anota do jeitinho que ela falou: “depois dá medo”. Não traduz."
    st_qualidade "E repara: uma coisa é quem instala, outra é quem usa. E abrir uma vez por mês também não é usar todo dia."
    hide st_qualidade
    with dissolve
    "{i}No caderno, a conta da mesa fica assim: das cinco colegas, três só abrem no dia da bolsa e duas nunca lançaram nada. Só a Bia lança todo dia.{/i}"
    hide st_npc_rayane
    return


label im_startup_s4_conversar_st_qualidade:
    show st_qualidade neutral at planos_posicao(right_zoom)
    with dissolve
    st_qualidade "Oxe, chegou! Senta, que eu tô fechando uma lista."
    "{i}No tablet, uma lista com os nomes de quem mais mandou feedback no beta. A Bia em primeiro, com trinta e uma mensagens.{/i}"
    st_qualidade "Eu contei quem mandou mais e depois fui ver quem explicou melhor. A Bia ganha nos dois."
    show st_qualidade thinking at planos_posicao(right_zoom)
    $ cam25_foco(0.75, 0.34, 1.10, t=2.2)
    st_qualidade "Hoje ainda eu mando uma mensagem pra cada um. É gente que escreve pra gente às onze da noite, irritada, e ainda conta o passo a passo."
    st_qualidade "Quase ninguém agradece quem reclama direitinho, né? Pois eu vou agradecer."
    show st_qualidade neutral at planos_posicao(right_zoom)
    st_qualidade "A da Bia eu deixo por último, pra escrever com calma. Ela merece."
    hide st_qualidade
    with dissolve
    $ cam25_sai(1.0)
    return
