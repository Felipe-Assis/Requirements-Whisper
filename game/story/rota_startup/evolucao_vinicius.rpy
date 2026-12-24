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
    st_ceo "Pegou no flagra! Eu guardo toda nota. Não é para a contabilidade, não. É mania de família."
    st_ceo "Minha mãe contava as moedas na mesa da cozinha, no fim do mês. As notas ficavam numa lata de biscoito. Eu achava que toda casa tinha uma lata."
    menu (tipo="conversa"):
        "Perguntar se ela já viu o app":
            $ add_friendship_point("st_ceo", 1)
            st_ceo "Instalou no primeiro dia! Me ligou para dizer que faltava lugar para anotar o que pode esperar. Eu ri. Hoje acho que ela estava certa."
        "Perguntar quanto deu a pizza":
            $ add_friendship_point("st_ceo", 1)
            st_ceo "Mais do que eu queria e menos do que eu ia dizer. Ela ia gostar dessa pergunta. É a primeira que ela faz sobre tudo."
    show st_ceo neutral at st_lugar("caixa")
    $ cam25_sai(1.6)
    st_ceo "Mil pessoas, né? Se cada uma tiver uma lata dessas em casa, a gente está cuidando de muita coisa."
    hide st_ceo
    with dissolve
    return


# Ocupa a espera que st_18 já desconta do relógio: não avança a hora.
label evolucao_vinicius_caderno:
    "{i}Alguém da organização passa com um rádio e mostra três dedos. O evento atrasou: cada equipe vai ter três minutos, e não cinco.{/i}"
    show st_ceo caderno_thinking at st_lugar("perto")
    with dissolve
    st_ceo "Três. O meu pitch tem cinco. Eu ensaiei cinco. Eu sonhei com cinco."
    $ cam25_foco(0.76, 0.40, 1.14, t=2.4)
    "{i}Ele segura um caderno escolar de capa gasta, que não combina com o resto da roupa.{/i}"
    st_ceo "É da minha mãe. Ela está na primeira fila. Quando eu quase larguei a faculdade, foi aqui que ela fez a conta para eu ficar."
    "{i}A página aberta tem três colunas, a lápis: ‘tem que pagar’, ‘se der’ e ‘pode esperar’.{/i}"
    $ cam25_sai(1.6)
    st_ceo "Oito slides e três minutos. Me ajuda. O que fica?"
    menu (tipo="conversa"):
        "O que cabe em três minutos?"
        "O problema, quem volta a usar e a Bia com o app na mão":
            $ st_pitch_corte = "essencial"
            st_ceo "O problema, a prova e a pessoa. O resto é ‘se der’. E não vai dar."
        "Os oito slides, só que falando mais rápido":
            $ st_pitch_corte = "rapido"
            "{i}Você liga o cronômetro. Aos três minutos, ele está no quinto slide, sem fôlego, e a Bia ainda não entrou.{/i}"
            st_ceo "Eu mesmo não entendi o que falei. E cortei justo a melhor parte, que vinha no fim."
            "{i}Vocês voltam ao caderno e separam os slides nas três colunas. Na primeira cabem o problema, quem volta e a Bia.{/i}"
        "O mercado e os próximos passos, que é o que investidor quer ver":
            $ st_pitch_corte = "mercado"
            "{i}Você faz a pergunta que ele mais ouviu na vida: e quem já usa, volta?{/i}"
            st_ceo "Eu teria três minutos de futuro e nenhum de agora. Já fiz esse pitch. Foi aquele do silêncio."
            "{i}Vocês voltam ao caderno e separam os slides nas três colunas. Na primeira cabem o problema, quem volta e a Bia.{/i}"
    st_ceo "O slide dos concorrentes pode esperar. O do tamanho do mercado também. Open Finance vira uma frase só."
    st_ceo "Era isso que ela fazia aqui. Não era a conta do que a gente tinha. Era a escolha do que vinha primeiro."
    show st_ceo caderno_neutral at st_lugar("perto")
    st_ceo "Tá. E se eu subir lá e esquecer o nome da empresa?"
    "{i}Você aponta o telão. O nome vai estar escrito atrás dele, com dois metros de altura.{/i}"
    st_ceo "Verdade. Então eu só preciso não olhar para trás. Segura o caderno para mim?"
    $ add_friendship_point("st_ceo", 1)
    hide st_ceo
    with dissolve
    return


# Ele já está no púlpito. A ilustração mostra o palco da plateia e devolve a coxia como estava.
label evolucao_vinicius_palco:
    $ cg_mostrar("st_vinicius_palco")
    st_ceo "Quem descobriu que dava para eu ficar foi a minha mãe, com um lápis e três colunas. Ela está ali, filmando na vertical."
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
    if st_pitch_corte:
        st_ceo "Meu caderno. Obrigado. Você ficou segurando com as duas mãos o tempo todo, eu vi do palco."
        st_ceo "Vieram me perguntar quem cortou o pitch. Falei que foi a equipe. A minha mãe achou que foi ela. Os dois estão certos."
    if get_friendship_point("st_ceo") >= 6:
        st_ceo "No começo eu só queria mostrar o gráfico subindo. Você vinha com “quantos voltam?”. Hoje, se ninguém pergunta, eu mesmo pergunto."
        $ cam25_sai(1.4)
        if st_pitch_corte:
            show st_ceo caderno_thinking at st_lugar("perto")
        st_ceo "Ela pediu para você escrever alguma coisa aqui, na coluna do ‘tem que’. Escreve ‘voltar para visitar’."
    else:
        $ cam25_sai(1.4)
        st_ceo "Quando você passar por uma loja de aplicativos e vir a gente lá, conta para alguém que tinha um lápis no meio."
    hide st_ceo
    with dissolve
    return
