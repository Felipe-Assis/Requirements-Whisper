# evolucao_vinicius.rpy
# -------------------------------
# VINÍCIUS: a lata (semana 4), o caderno da mãe, o palco e a despedida (semana 8)
# -------------------------------
# O que ficou no pitch de três minutos. Vazio = save de antes desta cena.
default st_pitch_corte = ""

label evolucao_vinicius_lata:
    show st_ceo thinking at st_lugar("caixa")
    with dissolve
    $ cam25_foco(0.76, 0.36, 1.10, t=2.4)
    "{i}Quando a roda se desfaz, Vinícius fica junto das caixas de pizza. Ele alisa a nota fiscal, dobra em quatro e guarda na carteira.{/i}"
    st_ceo "Ih, me pegou no flagra! Eu guardo toda nota, e nem é pra contabilidade. É mania de família."
    st_ceo "Minha mãe contava as moedas na mesa da cozinha, no fim do mês, e as notas ficavam numa lata de biscoito. Eu achava que toda casa tinha uma."
    menu (tipo="conversa"):
        "Perguntar se ela já viu o app":
            $ add_friendship_point("st_ceo", 1)
            st_ceo "Instalou no primeiro dia! E me ligou pra dizer que faltava um lugar pra anotar o que pode esperar. Eu ri, mas hoje acho que ela tava certa."
        "Perguntar quanto deu a pizza":
            $ add_friendship_point("st_ceo", 1)
            st_ceo "Mais do que eu queria e menos do que eu ia te dizer. Minha mãe ia gostar dessa pergunta, é a primeira coisa que ela pergunta sobre tudo."
    show st_ceo neutral at st_lugar("caixa")
    $ cam25_sai(1.6)
    st_ceo "Mil pessoas, né? Se cada uma tiver uma lata dessas em casa, a gente tá cuidando de muita coisa."
    hide st_ceo
    with dissolve
    return


# Ocupa a espera que st_18 já desconta do relógio: não avança a hora.
label evolucao_vinicius_caderno:
    "{i}Alguém da organização passa com um rádio e mostra três dedos. O evento atrasou: cada equipe vai ter três minutos, e não cinco.{/i}"
    show st_ceo caderno_thinking at st_lugar("perto")
    with dissolve
    if im_ja_feita(6, "ajudar", "aceleradora", "st_ceo"):
        # No ensaio da semana 6 ele já tinha tirado quatro slides para caber em três minutos.
        st_ceo "Três?! Eu já tinha cortado pra três no ensaio da Maré. Mas de lá pra cá eu fui pondo coisa, e ele voltou pra cinco!"
    else:
        st_ceo "Três?! O meu pitch tem cinco. Eu ensaiei cinco, eu sonhei com cinco!"
    $ cam25_foco(0.76, 0.40, 1.14, t=2.4)
    "{i}Ele segura um caderno escolar de capa gasta, que não combina com o resto da roupa.{/i}"
    st_ceo "É da minha mãe, ela tá ali na primeira fila. Quando eu quase larguei a faculdade, foi nesse caderno que ela fez a conta pra eu poder ficar."
    "{i}A página aberta tem três colunas, a lápis: ‘tem que pagar’, ‘se der’ e ‘pode esperar’.{/i}"
    $ cam25_sai(1.6)
    st_ceo "Oito slides em três minutos. Me ajuda, o que é que fica?"
    menu (tipo="conversa"):
        "O que cabe em três minutos?"
        "O problema, quem volta a usar e a Bia com o app na mão":
            $ st_pitch_corte = "essencial"
            st_ceo "Tá, eu conto o problema, mostro quantos voltaram e chamo a Bia. O resto vai pro ‘se der’. E não vai dar."
        "Os oito slides, só que falando mais rápido":
            $ st_pitch_corte = "rapido"
            "{i}Você liga o cronômetro. Aos três minutos, ele está no quinto slide, sem fôlego, e a Bia ainda não entrou.{/i}"
            st_ceo "Nem eu entendi o que eu falei! E ainda cortei a melhor parte, que vinha no fim."
            "{i}Vocês voltam ao caderno e separam os slides nas três colunas. Na primeira cabem o problema, quem volta e a Bia.{/i}"
        "O mercado e os próximos passos, que é o que investidor quer ver":
            $ st_pitch_corte = "mercado"
            "{i}Você faz a pergunta que ele mais ouviu na vida: e quem já usa, volta?{/i}"
            st_ceo "É, aí eu passo três minutos falando do futuro e não falo nada de agora. Já fiz esse pitch, foi aquele do silêncio..."
            "{i}Vocês voltam ao caderno e separam os slides nas três colunas. Na primeira cabem o problema, quem volta e a Bia.{/i}"
    if im_ja_feita(6, "ajudar", "aceleradora", "st_ceo"):
        # Mercado e concorrentes já tinham saído naquele ensaio.
        st_ceo "O slide da equipe pode esperar, e o da festa dos mil também. Open Finance vira uma frase só."
    else:
        st_ceo "O slide dos concorrentes pode esperar, e o do tamanho do mercado também. Open Finance vira uma frase só."
    st_ceo "Era isso que ela fazia aqui, ó. Ela não contava só o que a gente tinha, ela escolhia o que vinha primeiro."
    show st_ceo caderno_neutral at st_lugar("perto")
    st_ceo "Tá, e se eu subir lá e esquecer o nome da empresa?"
    "{i}Você aponta o telão. O nome vai estar escrito atrás dele, com dois metros de altura.{/i}"
    st_ceo "Verdade! Então eu só preciso não olhar pra trás. Segura o caderno pra mim?"
    $ add_friendship_point("st_ceo", 1)
    hide st_ceo
    with dissolve
    return


# Ele já está no púlpito. A ilustração mostra o palco da plateia e devolve a coxia como estava.
label evolucao_vinicius_palco:
    $ cg_mostrar("st_vinicius_palco")
    st_ceo "Quem descobriu que dava pra eu ficar foi a minha mãe, com um lápis e três colunas. Ela tá ali, filmando na vertical."
    # O celular da mãe, de perto. Fica aqui, e não num label chamado: entrar num label fecha a ilustração aberta.
    window hide
    $ renpy.show("cg_detalhe_celular", layer="cg")
    with corte_de_plano
    pause 2.6
    $ renpy.hide("cg_detalhe_celular", layer="cg")
    with corte_de_plano
    window auto
    $ cg_retirar()
    return


label evolucao_vinicius_despedida:
    $ cam25_sai(0)
    if st_pitch_corte:
        show st_ceo caderno_neutral at st_lugar("perto")
    else:
        show st_ceo neutral at st_lugar("perto")
    with dissolve
    $ cam25_foco(0.76, 0.34, 1.12, t=2.4, desfoque=3.0)
    if ligacoes.get("vinicius_s7") in ("atendida", "avisou"):
        "{i}Na primeira fila, no corredor, uma senhora filma tudo com um pote de bolo no colo.{/i}"
        if ligacoes["vinicius_s7"] == "avisou":
            st_ceo "Olha lá o bolo no colo dela! Eu liguei de novo, falei que ia ter comida. Adiantou muito, né?"
        else:
            st_ceo "Olha o bolo no colo dela! E o celular em pé! Eu liguei de novo, expliquei as duas coisas direitinho. Tá vendo como ela me escuta?"
    if st_pitch_corte:
        st_ceo "Meu caderno! Obrigado. Eu vi do palco, você ficou segurando com as duas mãos o tempo todo."
        st_ceo "Vieram me perguntar quem cortou o pitch. Eu falei que foi a equipe, e a minha mãe acha que foi ela. Tá todo mundo certo."
    if get_friendship_point("st_ceo") >= 6:
        st_ceo "No começo eu só queria mostrar o gráfico subindo, e você vinha com “quantos voltam?”. Agora, se ninguém pergunta, eu mesmo pergunto."
        $ cam25_sai(1.4)
        if st_pitch_corte:
            show st_ceo caderno_thinking at st_lugar("perto")
        st_ceo "Minha mãe pediu pra você escrever alguma coisa aqui, na coluna do ‘tem que’. Escreve ‘voltar pra visitar’."
    else:
        $ cam25_sai(1.4)
        st_ceo "Quando você abrir a loja de aplicativos e a gente aparecer lá, conta pra alguém que teve um lápis no meio dessa história."
    hide st_ceo
    with dissolve
    return
