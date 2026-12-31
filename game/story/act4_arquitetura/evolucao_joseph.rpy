# evolucao_joseph.rpy
# -------------------------------
# JOSEPH: o defeito na biblioteca do Renan (semana 4) e o risoto prometido (semana 8)
# -------------------------------
# Renan é o estagiário que Joseph conta, no tempo livre, ter perdido por só escrever "refazer".
# A cena se explica para quem não ouviu essa conversa. Vazio = save de antes desta cena.
default joseph_relato = ""
default joseph_recado = ""

label evolucao_joseph_renan:
    $ cam25_sai(0)
    scene bg escritorio_tarde_quadro
    show developer_coding thinking at sa_lugar(center_zoom, 900, 0.80)
    with dissolve
    "{i}A sala esvazia. [NOME_DEVELOPER_CODING] continua na frente do quadro, com um e-mail aberto e nenhuma palavra escrita.{/i}"
    developer_coding "Você tem dez minutos? Eu preciso escrever uma coisa e tô enrolando. Já organizei até os cabos."
    $ joseph_quadro(1)
    developer_coding "Eu testei a biblioteca de datas que a gente quer usar. Marquei um retorno pro dia 10, às 21h30, e ela me devolveu dia 11."
    $ joseph_quadro(2)
    "{i}Você testa às 20h. Dia 10. Às 21h, dia 11.{/i}"
    developer_coding "Ela converte pro horário universal, que tá três horas na frente, e depois mostra só a data. Aí o paciente da noite aparece no dia errado."
    show developer_coding serious at sa_lugar(center_zoom, 900, 0.80)
    $ cam25_foco(0.50, 0.30, 1.16, t=2.4)
    developer_coding "O defeito é fácil. O difícil é quem cuida da biblioteca, o Renan. Ele foi meu estagiário."
    developer_coding "Eu revisava o código dele com uma palavra só: refazer. Ele durou dois meses. E agora eu tenho que avisar que ele errou. De novo."
    menu (tipo="conversa"):
        "Como o relato começa?"
        "Com os passos, o que você esperava e o que apareceu":
            $ joseph_relato = "passos"
            show developer_coding neutral at sa_lugar(center_zoom, 900, 0.80)
            developer_coding "Passo, esperado, obtido. Qualquer um repete sem precisar me perguntar. E sem precisar gostar de mim."
        "‘A conversão de data está errada, favor corrigir’":
            $ joseph_relato = "curto"
            "{i}Ele escreve, lê em voz alta e fica olhando para a frase.{/i}"
            developer_coding "Isso é ‘refazer’ com mais letras."
            "{i}Quem recebe não sabe qual data, qual hora nem o que deveria aparecer. Vocês trocam a frase por três partes: passos, esperado e obtido.{/i}"
        "Já com a correção pronta, sem explicar o problema":
            $ joseph_relato = "correcao"
            developer_coding "Mas a correção eu já tenho, são quatro linhas. Mando e pronto."
            "{i}Você pergunta se ela funciona em Manaus, uma hora atrás do Rio. Ele abre a boca e fecha.{/i}"
            developer_coding "É... Eu ia mandar as quatro linhas e ele nem ia saber que eu só pensei no horário daqui."
            "{i}A correção pode ir junto, mas depois. Primeiro entram os passos, o esperado e o obtido.{/i}"
    $ joseph_quadro(3)
    # O quadro é o assunto: a câmera desliza até ele.
    $ cam25_foco(0.36, 0.34, 1.12, t=1.8, desfoque=0.0)
    "{i}No quadro: marcar retorno, dia 10, 21h30. Esperado: dia 10. Obtido: dia 11. Só acontece a partir das 21h.{/i}"
    $ cam25_foco(0.50, 0.30, 1.16, t=1.6)
    developer_coding "Falta a parte que não cabe no modelo."
    menu (tipo="conversa"):
        "Sugerir que ele diga o que gostou na biblioteca":
            $ joseph_recado = "gostou"
            show developer_coding thinking at sa_lugar(center_zoom, 900, 0.80)
            developer_coding "Os nomes das funções são ótimos, dá pra ler sem manual. Eu passei dois meses sem dizer uma coisa dessas pra ele. Vou escrever agora."
        "Sugerir que ele assine só com o próprio nome":
            $ joseph_recado = "nome"
            show developer_coding thinking at sa_lugar(center_zoom, 900, 0.80)
            developer_coding "Só Joseph. Sem cargo, sem ‘à disposição’. Se ele quiser responder pra mim, eu tô ali. Se quiser falar só do defeito, também serve."
    show developer_coding serious at sa_lugar(center_zoom, 900, 0.80)
    developer_coding "Enviei. Não dá pra desfazer. Isso eu também já testei uma vez."
    show developer_coding neutral at sa_lugar(center_zoom, 900, 0.80)
    $ cam25_sai(1.6)
    developer_coding "Vai pra casa. Eu fico mais um minuto, pra ver se chega resposta. Um minuto, pode cronometrar."
    $ add_friendship_point("developer_coding", 1)
    hide developer_coding
    with dissolve
    return


label evolucao_joseph_risoto:
    $ cam25_sai(0)
    show developer_coding panela at sa_lugar(center_zoom)
    with dissolve
    "{i}[NOME_DEVELOPER_CODING] abre espaço entre as caixas de pizza e põe na bancada uma panela enrolada num pano de prato.{/i}"
    developer_coding "Risoto. Eu tinha prometido pra um dia de deploy, e tá escrito em algum lugar que hoje foi um."
    show developer_coding retorno_positive at sa_lugar(center_zoom)
    developer_coding "Quarenta minutos mexendo, uma concha de cada vez. E eu trouxe prato, que ninguém vai comer isso num guardanapo."
    if encontro_feito("saude"):
        call mensagem_recebida_entrada("joice") from _s20_joice_risoto
        show joice portrait at retrato_remoto
        joice "(mensagem) me contaram que o sistema foi ao ar! E que tem risoto tb. Adivinha qual das duas notícias me interessa mais kkk"
        $ papo_guardar("joice", "chega:sa_s8_risoto")
        joice "(mensagem) pergunta pro seu colega se na receita dele tá escrito que o caldo é quente, pq a da [NOME_SAUDE_NPC_RECEPCAO] agora diz"
        $ papo_guardar("joice", "sa_s8_risoto:2")
        joice "(mensagem) guarda um pote pra mim! E parabéns, de verdade. Vc passou oito semanas falando desse povo como quem fala de gente da família"
        $ papo_guardar("joice", "sa_s8_risoto:3")
        menu (tipo="conversa"):
            "O que você responde a [NOME_JOICE]?"
            "Vou guardar. O pote é seu":
                $ papo_responder("joice", "sa_s8_risoto:eu", _("Vou guardar. O pote é seu"))
                joice "(mensagem) oba! Devolvo lavado, prometo 😅"
                $ papo_guardar("joice", "sa_s8_risoto:4")
            "Falei tanto assim deles?":
                $ papo_responder("joice", "sa_s8_risoto:eu", _("Falei tanto assim deles?"))
                joice "(mensagem) falou! E eu gostei de ouvir"
                $ papo_guardar("joice", "sa_s8_risoto:4")
            "Responder depois":
                "{i}Você guarda o celular. O risoto não espera.{/i}"
        hide joice
    show developer_coding retorno_thinking at sa_lugar(center_zoom)
    $ cam25_foco(0.55, 0.36, 1.18, t=2.4)
    if joseph_relato:
        developer_coding "O Renan respondeu. Corrigiu em dois dias, com um teste pras 21h30. E outro pra Manaus, que eu nem pedi."
        developer_coding "No fim ele escreveu: ‘Obrigado por explicar.’ Quatro anos depois. Eu li três vezes. Na quarta, fui picar cebola."
    else:
        developer_coding "Eu passei anos revisando código sem explicar o motivo. Hoje, no meio do deploy, todo mundo perguntou, todo mundo respondeu, e deu certo."
    show developer_coding retorno_positive at sa_lugar(center_zoom)
    $ cam25_sai(1.6)
    developer_coding "Agora come. Tá no ponto por mais quatro minutos. Isso eu testei."
    hide developer_coding
    with dissolve
    return
