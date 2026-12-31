# s02.rpy
# Tempo livre da rota Startup, semana 2 (sexta à tarde; o bandejão abre).
# Fonte: docs/design/intermissoes-startup.md (seção 3, Semana 2). A pista
# st_p_cancelar e a amizade com a Bia do "observar" são dadas pelo motor
# depois do return. A mentoria fica em mentoria.rpy.

label im_startup_abertura_2:
    scene bg startup_coworking_tarde
    with dissolve
    $ cam25_foco(0.70, 0.42, 1.08, t=7.0, desfoque=0.8)
    "{i}Sexta, três da tarde. A semana teve roteiro, entrevista e post-its.{/i}"
    "{i}Um lugar novo aparece no mapa: o bandejão da universidade, onde a [NOME_ST_ESTUDANTE] almoça e estuda.{/i}"
    if energia_cansaco():
        "{i}Você boceja antes de abrir o mapa. Hoje o tempo livre vai ser mais curto.{/i}"
    $ cam25_sai(1.0)
    return

label im_startup_s2_ajudar_st_techlead:
    show st_techlead neutral at planos_posicao(right_zoom)
    with dissolve
    $ cam25_foco(0.75, 0.34, 1.12, t=0)
    st_techlead "Chegou numa boa hora. Tô começando uma coisa que eu devia ter começado há um ano."
    "{i}Ele vira o notebook. Um documento novo, com um título só: \"Registro de decisões\".{/i}"
    $ cam25_sai(2.6)
    show st_techlead thinking at planos_posicao(right_zoom)
    st_techlead "É uma página por decisão, com quatro partes: o contexto, as opções, a que a gente escolheu e o que a gente perde com ela."
    st_techlead "Essa última parte ninguém escreve, e é a mais importante."
    st_techlead "Tenho três decisões antigas pra passar a limpo. Eu conto, você pergunta e vai escrevendo. Topa?"
    "{i}Primeira: funções na nuvem em vez de um servidor ligado o tempo todo.{/i}"
    st_techlead "O contexto é equipe pequena, dinheiro curto e o uso todo concentrado no almoço. Servidor ligado de madrugada é luz acesa em casa vazia."
    st_techlead "E o que a gente perde: quando a função fica um tempo parada, ela precisa acordar. Aí a primeira chamada demora mais."

    "{i}Segunda: o app funciona sem internet e sincroniza depois.{/i}"
    st_techlead "Essa é porque estudante anda de ônibus, entra em túnel, almoça em subsolo. Sem isso, metade dos gastos nem ia ser lançada."
    st_techlead "Em troca, ficam dois lugares guardando o mesmo dado. Se eles discordam, alguém tem que decidir."
    menu (tipo="conversa"):
        "{i}Você para a caneta em \"dois lugares\".{/i}"
        "E quem decide hoje?":
            st_techlead "Hoje? Quem chegar por último. Escreve isso também, sem enfeitar."
        "E se os dois tiverem razão?":
            st_techlead "Aí o total soma os dois. Boa, põe essa no papel."
    "{i}Terceira: React Native, um código só para Android e iPhone.{/i}"
    show st_techlead serious at planos_posicao(right_zoom)
    st_techlead "Contexto... hum."
    "{i}Ele bebe um gole de café. Depois outro. Então vira a cadeira para a outra ponta da mesa.{/i}"
    st_techlead "[NOME_ST_MOBILE], por que foi que a gente escolheu React Native?"
    show st_mobile serious at planos_posicao(left_zoom)
    with dissolve
    st_mobile "Pô, achei que tinha sido ideia sua."
    hide st_mobile
    with dissolve
    show st_techlead neutral at planos_posicao(right_zoom)
    st_techlead "Viu só? Ninguém anotou, virou lenda."
    st_techlead "Se ninguém sabe por quê, também não vai perceber quando ela deixar de ser boa."
    "{i}A terceira página fica com o contexto marcado: \"a reconstruir\".{/i}"
    st_techlead "Obrigado. Isso aqui é a planta da obra: quem vier reformar vai saber onde passa o cano."

    hide st_techlead
    with dissolve
    return

label im_startup_s2_conversar_st_techlead:
    show st_techlead neutral at planos_posicao(right_zoom)
    with dissolve
    st_techlead "Então, como foi a entrevista com a [NOME_ST_ESTUDANTE]?"
    "{i}Você conta: o almoço de R$ 20, o ônibus, a rodinha girando, o toque repetido em Salvar, os três dias sem usar o app.{/i}"
    "{i}Ele escuta calado, os dedos em volta da caneca. Não interrompe nenhuma vez.{/i}"
    show st_techlead thinking at planos_posicao(right_zoom)
    $ cam25_foco(0.75, 0.34, 1.10, t=2.2)
    st_techlead "Só uma pergunta: ela disse a hora?"
    menu (tipo="conversa"):
        "{i}Nas suas anotações: semana passada, voltando do campus. Hora, nenhuma.{/i}"
        "Não disse, e eu não perguntei.":
            st_techlead "Não tem problema, ela contou o que importava pra ela."
        "Posso escrever e perguntar.":
            st_techlead "Pode. Sem pressa, senão ela inventa uma."
    st_techlead "Toda história boa tem hora e lugar. Bug também."
    show st_techlead neutral at planos_posicao(right_zoom)
    st_techlead "\"O molho azedou\" não ajuda ninguém. \"Azedou na quarta\" já é meio caminho."

    st_techlead "Se já aconteceu um bug desses com você, guarda a hora, que eu vou querer saber."
    hide st_techlead
    with dissolve
    $ cam25_sai(1.0)
    return

label im_startup_s2_conversar_st_mobile:
    show st_mobile neutral at planos_posicao(left_zoom)
    with dissolve
    "{i}[NOME_ST_MOBILE] lança gastos de teste no Tijolo, um atrás do outro, e confere a lista a cada três.{/i}"
    st_mobile "Quer ouvir uma história de terror? Meu primeiro bug em produção."
    show st_mobile thinking at planos_posicao(left_zoom)
    $ cam25_foco(0.25, 0.36, 1.07, t=5.0)
    st_mobile "Foi no primeiro app que eu publiquei, um controle de mesada. O gasto que a pessoa lançava às 23h50 aparecia no dia seguinte."
    st_mobile "Passei dois dias procurando, e era o fuso! O servidor tava em outro horário, aí dez minutos viravam um dia inteiro."
    show st_mobile neutral at planos_posicao(left_zoom)
    menu (tipo="conversa"):
        st_mobile "Fuso horário? Pra mim é confuso horário."
        "Essa você ensaiou.":
            st_mobile "Várias vezes, mano. Nunca falha."
        "Dois dias por dez minutos?":
            st_mobile "Dois dias! Até hoje eu confiro horário três vezes."
    if st_partida_combinada:
        st_mobile "Amanhã tem a partida online. O link já tá no seu celular."
        "{i}Você confirma. Ele promete falar menos durante o jogo.{/i}"
    else:
        st_mobile "Mudando de assunto, sábado tem partida online de novo. A vaga continua aberta, hein?"
        "{i}Você diz que vai pensar. Ele finge que acredita.{/i}"
        st_mobile "Fechou. Se não aparecer, eu digo pro time que você tava descansando. É a única desculpa que a [NOME_ST_QUALIDADE] aceita."
    hide st_mobile
    with dissolve
    $ cam25_sai(1.2)
    return

label im_startup_s2_conversar_st_ceo:
    show st_ceo neutral at planos_posicao(center_zoom)
    with dissolve
    "{i}[NOME_ST_CEO] fecha o notebook com cuidado, como quem acabou de sair de uma prova.{/i}"
    st_ceo "Acabei de sair de uma call com o fundo. Quarenta minutos! Falei \"tração\" umas dez vezes, acho que é recorde."
    show st_ceo thinking at planos_posicao(center_zoom)
    st_ceo "Posso te perguntar uma coisa? Sem filtro."
    st_ceo "O que a [NOME_ST_ESTUDANTE] achou de mim na entrevista? Eu falei de Open Finance e ela fez uma cara..."
    menu (tipo="conversa"):
        "{i}Você lembra da frase dela: medalha não paga almoço.{/i}"
        "Ela falou de almoço, e você, de banco.":
            st_ceo "Ai. Duas conversas na mesma mesa."
        "Ela prestou atenção em você.":
            st_ceo "Prestar atenção não é gostar, né? Pode falar."
        "Por que você não pergunta pra ela?":
            st_ceo "Porque ela responde! Mas você tem razão."
    st_ceo "Sabe por que eu falo desse jeito, \"tração\", \"engajamento\", \"escala\"? É a língua do fundo. Se eu não falo assim, eles nem me escutam."
    show st_ceo neutral at planos_posicao(center_zoom)
    $ cam25_foco(0.50, 0.34, 1.14, t=1.8, desfoque=3.0)
    st_ceo "Mas quando eu fecho o olho, eu vejo a minha mãe contando moeda na mesa da cozinha, no fim do mês."
    st_ceo "Acho que eu devia contar isso pra [NOME_ST_ESTUDANTE]. Dez segundos da minha mãe valem mais que cem slides!"
    "{i}Ele abre o notebook de novo e apaga um slide inteiro. Depois sorri, meio sem graça.{/i}"
    hide st_ceo
    with dissolve
    $ cam25_sai(1.2)
    return

label im_startup_s2_estudar_sala_vidro:
    $ cam25_foco(0.30, 0.42, 1.08, t=7.0, desfoque=0.8)
    "{i}No canto da sala de vidro, longe da call do [NOME_ST_CEO], você abre o roteiro de segunda e as anotações da entrevista.{/i}"
    "{i}Você passa por todas as perguntas com duas canetas: verde para as que abrem a conversa, vermelha para as que fecham.{/i}"
    "{i}\"Qual funcionalidade você mais quer: modo escuro ou medalhas?\" Vermelho. A resposta seria um palpite entre duas soluções prontas.{/i}"
    "{i}\"Me conta a última vez em que isso aconteceu?\" Verde. Daí saíram o ônibus, o almoço de R$ 20 e os três dias sem usar.{/i}"
    "{i}No fim, o padrão aparece sozinho: quem pergunta \"como\" e \"me conta\" ouve um episódio. Quem pergunta \"você gostaria\" ouve uma opinião.{/i}"
    menu (tipo="vida"):
        "{i}Sobra um canto da folha para a sua próxima pergunta.{/i}"
        "\"Como você confere o total?\"":
            "{i}Verde. O caderno dela deve aparecer nessa resposta.{/i}"
        "\"O que você faz quando trava?\"":
            "{i}Verde. Ninguém responde isso com sim ou não.{/i}"
    $ cam25_sai(1.0)
    call interior_examinar("trocado_roteiro") from _interior_trocado_roteiro
    return

label im_startup_s2_conversar_st_mentora:
    show st_mentora neutral at planos_posicao(left_zoom)
    with dissolve
    $ cam25_foco(0.25, 0.34, 1.12, t=0)
    "{i}No café, [NOME_ST_MENTORA] relê as anotações da entrevista, com uma caneta coral atrás da orelha.{/i}"
    st_mentora "Senta aqui. Tô relendo a parte da discussão. Você lembra de alguma coisa que eu não anotei?"
    "{i}Você lembra: a [NOME_ST_ESTUDANTE] dizendo que não dá acesso ao banco, e o [NOME_ST_CEO] insistindo na praticidade.{/i}"
    $ cam25_sai(2.6)
    show st_mentora thinking at planos_posicao(left_zoom)
    st_mentora "Isso. Repara que os dois tavam brigando por solução: ele queria importar do banco, e ela queria apagar o gasto repetido."
    st_mentora "Quando a briga é por solução, eu volto pro problema, porque pelo problema ninguém briga."
    st_mentora "E repito com as palavras da pessoa, nunca com as minhas. \"Você quer abrir o app e confiar no número.\" Pronto, nisso os dois concordam."
    show st_mentora neutral at planos_posicao(left_zoom)
    menu (tipo="conversa"):
        st_mentora "Aprendi isso no banco, atendendo cliente bravo. Me conta, o que você teria feito?"
        "Tentado convencer um dos dois.":
            st_mentora "Todo mundo tenta, na primeira vez. E aí são três brigando."
        "Ficado em silêncio até passar.":
            st_mentora "Às vezes funciona! Só que o assunto volta, na pior hora."
        "Perguntado o que os dois queriam.":
            st_mentora "Olha só. Eu demorei um ano de balcão pra chegar nisso."
    hide st_mentora
    with dissolve
    return

label im_startup_s2_conversar_st_estudante:
    show st_estudante neutral at planos_posicao(right_zoom)
    with dissolve
    "{i}No bandejão, [NOME_ST_ESTUDANTE] estuda Cálculo com o caderno de capa de flores embaixo da apostila.{/i}"
    st_estudante "Oi! Senta. Já almocei, ó: bandejão, R$ 4,50, lançado e conferido."
    "{i}Você pergunta do caderno. Ela passa a mão na capa.{/i}"
    show st_estudante thinking at planos_posicao(right_zoom)
    $ cam25_foco(0.75, 0.34, 1.10, t=2.2)
    st_estudante "Minha avó mora na beira do Rio Negro. Lá, sinal de celular é luxo. Só pega num canto do quintal, e se não chover."
    st_estudante "Ela anota tudo no papel: o que vendeu, o que comprou, quem ficou devendo... Eu cresci vendo isso."
    st_estudante "Quando eu vim estudar no Rio, trouxe o costume. O caderno nunca ficou sem sinal, né?"
    show st_estudante base_positive at planos_posicao(right_zoom)
    "{i}Ela balança o chaveiro de boto-cor-de-rosa preso no zíper da mochila.{/i}"
    menu (tipo="conversa"):
        st_estudante "Foi ela que me deu. Disse que boto encanta gente."
        "E funciona?":
            st_estudante "Com o professor de Cálculo, ainda não. Mas faltam duas provas!"
        "Você sente falta de lá?":
            st_estudante "Do barulho do rio. Aqui o que não para é o ônibus."
        "O que ela acha do app?":
            st_estudante "Ela pergunta onde fica a última página."
    hide st_estudante
    with dissolve
    $ cam25_sai(1.0)
    return

label im_startup_s2_observar_bandejao:
    show st_qualidade neutral at planos_posicao(left_zoom)
    with dissolve
    st_qualidade "Chegou na hora. A [NOME_ST_ESTUDANTE] topou que a gente observe a tarde dela por aqui. Eu pedi antes, ela sabe de tudo."
    st_qualidade "A gente olha a tela, nunca o rosto, e não filma nada. E se ela quiser mandar a gente embora, pode mandar a qualquer hora."
    show st_qualidade thinking at planos_posicao(left_zoom)
    st_qualidade "Agora vem o mais difícil: a gente não ajuda. Nem com um dedinho apontando."
    hide st_qualidade
    with dissolve
    "{i}Vocês sentam duas mesas atrás. A [NOME_ST_ESTUDANTE] está com duas amigas da república, entre apostilas e celulares.{/i}"
    show st_estudante neutral at planos_posicao(right_zoom)
    with dissolve
    "{i}Ela vai até o balcão da lanchonete e volta com um suco. Na mesa, começa a lançar: R$ 6. Antes de salvar, a amiga empurra uma nota para ela: \"Esse é por minha conta.\"{/i}"
    "{i}Ela toca em Cancelar e abre a lista. Desce, sobe, confere. Depois tira o caderno da mochila e confere de novo.{/i}"
    "{i}Você anota: cancelou, conferiu a lista, conferiu o caderno. Doze segundos.{/i}"
    "{i}Nos vinte minutos seguintes, ela abre o total três vezes. Não lança nada novo. Só olha o número e fecha.{/i}"
    "{i}Sua mão quer levantar para perguntar por quê. A [NOME_ST_QUALIDADE] percebe e balança a cabeça, devagar.{/i}"
    "{i}Quarenta minutos depois, as amigas vão para a aula. A [NOME_ST_ESTUDANTE] acena para vocês e puxa duas cadeiras.{/i}"
    show st_qualidade neutral at planos_posicao(left_zoom)
    with dissolve
    $ cam25_foco(0.25, 0.36, 1.07, t=5.0)
    st_estudante "E aí? Fui uma boa cobaia?"
    st_qualidade "Cobaia nada! Você é especialista no próprio uso."
    show st_estudante thinking at planos_posicao(right_zoom)
    menu (tipo="conversa"):
        "{i}Na sua folha, uma linha sublinhada: doze segundos.{/i}"
        "O que você foi ver depois de cancelar o suco?":
            st_estudante "Ah... Nem percebi que eu fiz isso."
        "O que o caderno te diz que o app não diz?":
            st_estudante "Que ficou do jeito que eu deixei."
    st_estudante "Depois daquele almoço duplicado, toda vez que eu desisto de um gasto, eu vou lá conferir se nada mudou."
    st_estudante "Tipo assim, eu cancelei, mas será que o app fez o que eu mandei? Prefiro olhar."
    show st_qualidade thinking at planos_posicao(left_zoom)
    "{i}[NOME_ST_QUALIDADE] se inclina para você e fala baixinho.{/i}"
    st_qualidade "Tá vendo? Isso ninguém conta numa entrevista."
    "{i}No seu caderno, a frase da [NOME_ST_ESTUDANTE] ganha um círculo.{/i}"
    hide st_estudante
    hide st_qualidade
    with dissolve
    $ cam25_sai(1.2)
    return

label im_startup_s2_conversar_st_qualidade:
    show st_qualidade neutral at planos_posicao(left_zoom)
    with dissolve
    st_qualidade "Já provou o bandejão? R$ 4,50, com suco! Oxe, é o melhor negócio do Rio."
    st_qualidade "Arroz, feijão, farofa e uma carne que muda de nome todo dia."
    show st_qualidade thinking at planos_posicao(left_zoom)
    menu (tipo="conversa"):
        "{i}Ela olha uma mesa em que alguém mexe no celular.{/i}"
        "É difícil só olhar?":
            st_qualidade "Difícil é ficar quieta quando a pessoa erra. A mão chega a coçar."
        "Você nunca ajuda? Nem um pouquinho?":
            st_qualidade "Ajudei uma vez. Perdi o teste e ganhei um obrigada."
    st_qualidade "Só que, se eu ajudo, eu descubro como eu uso o app, e eu queria saber como ela usa."
    show st_qualidade neutral at planos_posicao(left_zoom)
    $ cam25_foco(0.25, 0.34, 1.14, t=1.8, desfoque=3.0)
    st_qualidade "Eu faço assim: sento bem longe, levo um caderno pra ocupar a mão e como devagar, que aí a boca também fica ocupada."

    hide st_qualidade
    with dissolve
    $ cam25_sai(1.2)
    return
