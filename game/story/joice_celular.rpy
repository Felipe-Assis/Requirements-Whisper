# joice_celular.rpy
# -------------------------------
# JOICE NO CELULAR: doze contatos curtos durante o expediente, quatro por rota
# -------------------------------
# Entram por uma linha de call, em salto de tempo ou fim de cena. Ela conta um problema do
# ateliê e nunca está na sala; quem reage é quem a cena já deixou por perto. Nada daqui
# gasta tempo livre ou energia nem muda amizade, registros, aprendizagem ou final.
# A imagem do retrato fica invisível na cena: a caixa de fala desenha o rosto (retrato_remoto).

default joice_celular = {}

init python:
    def joice_celular_pode(mid):
        return bool(store.joice_conhecida) and mid not in store.joice_celular and not renpy.showing("joice")

# -------------------------------
# SAÚDE
# -------------------------------
label joice_cel_sa_s2:
    if not joice_celular_pode("sa_s2"):
        return
    $ joice_celular["sa_s2"] = True
    call mensagem_recebida_entrada("joice") from _jc_sa_s2
    show joice portrait at retrato_remoto
    "{i}[NOME_JOICE] manda a foto de um bilhete de cliente. Está escrito: quero uma saia prática.{/i}"
    $ conversa_entregar("joice", "joice_sa_s2:foto", "joice", __("📷 O bilhete da cliente: “quero uma saia prática”"), lida=True)
    joice "(mensagem) vc que passa o dia nisso, me ajuda aqui. Saia prática é o quê? Ter bolso? Não amassar? Dar pra vestir com uma mão só?"
    $ papo_guardar("joice", "chega:joice_sa_s2")
    menu (tipo="conversa"):
        "Sugerir que ela pergunte quando a última saia atrapalhou":
            $ papo_responder("joice", "joice_sa_s2:eu", _("Pergunta pra ela quando a última saia atrapalhou"))
            joice "(mensagem) perguntei. Ela pedala e a outra saia prendeu na corrente. E eu aqui pensando em botar quatro bolsos 😅"
            $ papo_guardar("joice", "joice_sa_s2:2")
        "Responder que é o tipo de palavra que vocês circulam em vermelho":
            $ papo_responder("joice", "joice_sa_s2:eu", _("Prático? A gente circula essa palavra em vermelho aqui"))
            joice "(mensagem) circulei! Ela viu e contou que pedala e que a outra saia prendeu na corrente. Viva a caneta vermelha kkk"
            $ papo_guardar("joice", "joice_sa_s2:2")
    hide joice
    return

label joice_cel_sa_s3:
    if not joice_celular_pode("sa_s3"):
        return
    $ joice_celular["sa_s3"] = True
    call mensagem_recebida_entrada("joice") from _jc_sa_s3
    show joice portrait at retrato_remoto
    joice "(áudio) Oi. Tô escrevendo como é que se usa a máquina de costura do ateliê. Passo um, passo dois, passo três, uma beleza."
    $ papo_guardar("joice", "chega:joice_sa_s3", rotulo=_("Áudio"))
    joice "(áudio) Aí a caloura perguntou: e se a linha arrebentar no dois? Eu já ia dizer que não arrebenta, e arrebentou enquanto eu falava!"
    $ papo_guardar("joice", "joice_sa_s3:2", rotulo=_("Áudio"))
    "{i}Você responde que passou o dia escrevendo exatamente os ‘e se’.{/i}"
    $ papo_responder("joice", "joice_sa_s3:eu", _("Passei o dia escrevendo exatamente os “e se”"))
    joice "(áudio) Então me diz que isso tem fim! Eu já tô no ‘e se faltar luz’."
    $ papo_guardar("joice", "joice_sa_s3:3", rotulo=_("Áudio"))
    menu (tipo="conversa"):
        "Tem. Para quando o próximo ‘e se’ não muda nada":
            $ papo_responder("joice", "joice_sa_s3:eu2", _("Tem. Para quando o próximo ‘e se’ não muda nada"))
            joice "(áudio) Ah, então a falta de luz sai. Sem luz ninguém costura mesmo."
            $ papo_guardar("joice", "joice_sa_s3:4", rotulo=_("Áudio"))
        "Não tem. Vc só escolhe onde parar":
            $ papo_responder("joice", "joice_sa_s3:eu2", _("Não tem. Vc só escolhe onde parar"))
            joice "(áudio) Escolhi: linha, agulha e dedo. O resto a caloura me pergunta na hora."
            $ papo_guardar("joice", "joice_sa_s3:4", rotulo=_("Áudio"))
    hide joice
    return

label joice_cel_sa_s5:
    if not joice_celular_pode("sa_s5"):
        return
    $ joice_celular["sa_s5"] = True
    $ ligacao_dia_marcar(5, "sexta")
    call chamada_recebida_entrada("joice") from _jc_sa_s5
    "{i}O celular vibra em cima da mesa. É [NOME_JOICE].{/i}"
    "{i}Você atende e põe no viva-voz.{/i}"
    show joice portrait at retrato_remoto
    show screen chamada_recebida_aviso("joice", atendida=True)
    joice "(no viva-voz) Tem alguém perto de você que entende de impressora? A do ateliê se recusa a imprimir o molde! Já desliguei e liguei três vezes, cada vez com mais raiva."
    show developer_coding thinking at sa_lugar(left_zoom)
    with dissolve
    $ cam25_foco(0.28, 0.34, 1.12, t=2.4)
    developer_coding "Pode desligar mais três vezes que a raiva não vai ajudar. O que você perguntaria pra ela primeiro?"
    # O aviso da ligação sai para não cobrir as opções com texto maior.
    hide screen chamada_recebida_aviso
    menu (tipo="conversa"):
        "O que está escrito na tela?":
            developer_coding "Isso. Lê pra gente: o que aparece na tela?"
        "Qual é o tamanho do papel?":
            developer_coding "Pode ser, mas a impressora já deve estar reclamando de alguma coisa. O que aparece na tela?"
    show screen chamada_recebida_aviso("joice", atendida=True)
    joice "(no viva-voz) Apareceu uma mensagem de erro, mas eu fechei."
    developer_coding "Abre de novo, e dessa vez lê pra mim. Ela tá tentando te contar uma coisa."
    joice "(no viva-voz) ‘Papel carregado: A4. Papel do arquivo: A3.’ Ah. Ela foi até educada."
    show developer_coding neutral at sa_lugar(left_zoom)
    developer_coding "Quase sempre são. A gente é que fecha a janela na cara delas."
    joice "(no viva-voz) Quem é esse? Gostei! Pergunta se ele sabe consertar jantar também, que ontem eu queimei macarrão."
    $ cam25_sai()
    developer_coding "Pro jantar eu tenho uma receita. Vou escrever como eu faço o risoto e mando pra você passar pra ela. Não tem como errar."
    hide screen chamada_recebida_aviso
    hide joice
    hide developer_coding
    with dissolve
    return

label joice_cel_sa_s6:
    # Para quem está com ela, a mensagem desta semana é o bom-dia.
    if not joice_celular_pode("sa_s6") or not recados_cabe():
        return
    $ joice_celular["sa_s6"] = True
    call mensagem_recebida_entrada("joice") from _jc_sa_s6
    show joice portrait at retrato_remoto
    joice "(enquete) Tecido caro, molde novo. Opção um: cortar logo. Opção dois: testar primeiro no lençol velho."
    $ papo_guardar("joice", "chega:joice_sa_s6", rotulo=_("Enquete"))
    menu (tipo="conversa"):
        "Votar no lençol velho":
            $ papo_responder("joice", "joice_sa_s6:eu", _("Voto no lençol velho"))
            joice "(mensagem) ganhou o lençol. Ainda bem, pq a manga ficou curta 😅"
            $ papo_guardar("joice", "joice_sa_s6:2")
        "Votar em cortar logo":
            $ papo_responder("joice", "joice_sa_s6:eu", _("Voto em cortar logo"))
            joice "(mensagem) desculpa, ignorei seu voto 😅 Testei no lençol e a manga ficou curta msm. A amizade continua, né?"
            $ papo_guardar("joice", "joice_sa_s6:2")
    hide joice
    return

# -------------------------------
# STARTUP
# -------------------------------
label joice_cel_st_s2:
    if not joice_celular_pode("st_s2"):
        return
    $ joice_celular["st_s2"] = True
    call mensagem_recebida_entrada("joice") from _jc_st_s2
    show joice portrait at retrato_remoto
    joice "(mensagem) perguntei pra cinco amigas se usariam minha capa de chuva. As cinco disseram que sim. Já tô rica? 😅"
    $ papo_guardar("joice", "chega:joice_st_s2")
    menu (tipo="conversa"):
        "Perguntar o que elas vestiram na última chuva":
            $ papo_responder("joice", "joice_st_s2:eu", _("O que elas vestiram na última chuva?"))
            joice "(mensagem) três correram, uma usou sacola de mercado e a outra nem saiu. Ninguém falou em capa. Não gostei da resposta, mas valeu por perguntar kkk"
            $ papo_guardar("joice", "joice_st_s2:2")
        "Responder que amigas dizem sim para tudo":
            $ papo_responder("joice", "joice_st_s2:eu", _("Amiga diz sim pra tudo"))
            joice "(mensagem) vrdd! Aí perguntei o que elas vestiram na última chuva. Uma usou sacola de mercado. Agora a minha concorrente é uma sacola"
            $ papo_guardar("joice", "joice_st_s2:2")
    hide joice
    return

label joice_cel_st_s3:
    if not joice_celular_pode("st_s3"):
        return
    $ joice_celular["st_s3"] = True
    $ ligacao_dia_marcar(3, "segunda")
    call chamada_recebida_entrada("joice") from _jc_st_s3
    "{i}O celular vibra em cima da mesa. É [NOME_JOICE]. Você atende no viva-voz bem na hora em que [NOME_ST_MOBILE] volta para pegar o carregador.{/i}"
    show joice portrait at retrato_remoto
    show screen chamada_recebida_aviso("joice", atendida=True)
    joice "(no viva-voz) Emergência! Como é que se desfaz um corte?"
    show st_mobile neutral at st_lugar("perto")
    with dissolve
    $ cam25_foco(0.72, 0.36, 1.12, t=2.4)
    st_mobile "Em tecido? Pô, não desfaz. É por isso que eu trabalho com tela."
    joice "(no viva-voz) Seja lá quem for, tem toda a razão e nenhum tato."
    st_mobile "Foi mal! Aqui a gente pergunta antes de apagar. E, se a pessoa muda de ideia, volta tudo como tava."
    joice "(no viva-voz) Então eu preciso de uma tesoura que pergunte ‘tem certeza?’."
    st_mobile "Precisa mesmo! E aí, o que ela já tem na mesa que pergunta isso antes do corte?"
    # O aviso da ligação sai para não cobrir as opções com texto maior.
    hide screen chamada_recebida_aviso
    menu (tipo="conversa"):
        "Um alfinete":
            st_mobile "Isso!"
        "Um risco de giz":
            st_mobile "Serve! Se errar, sai com a mão. Só não segura o pano. Pra segurar..."
    show screen chamada_recebida_aviso("joice", atendida=True)
    st_mobile "Alfinete! Prende, olha e só depois corta. É a janelinha de confirmação de vocês."
    $ cam25_sai()
    joice "(no viva-voz) Hum... Eu tenho duzentos alfinetes e nunca tinha pensado neles como janelinha. Vou almoçar. O corte vira gola."
    hide screen chamada_recebida_aviso
    hide joice
    hide st_mobile
    with dissolve
    return

label joice_cel_st_s4:
    if not joice_celular_pode("st_s4"):
        return
    $ joice_celular["st_s4"] = True
    $ time_at_least(12, 20)
    call mensagem_recebida_entrada("joice") from _jc_st_s4
    show joice portrait at retrato_remoto
    "{i}Na hora do almoço aparece ‘mensagem apagada’. Depois outra. Na terceira, ela desiste de apagar.{/i}"
    joice "(mensagem) dividi um metro de fita em três. Deu 33,3. Marquei 33, 33 e 33. Faz dez minutos que tô tentando decidir qual das três vai levar o centímetro que sobrou"
    $ papo_guardar("joice", "chega:joice_st_s4")
    menu (tipo="conversa"):
        "É de um dos três, e vc anota de qual":
            $ papo_responder("joice", "joice_st_s4:eu", _("É de um dos três, e vc anota de qual"))
            joice "(mensagem) tá. Vou escolher um antes que eles briguem kkk"
            $ papo_guardar("joice", "joice_st_s4:2")
        "Divide o centímetro também":
            $ papo_responder("joice", "joice_st_s4:eu", _("Divide o centímetro também"))
            joice "(mensagem) em três de novo? Vc quer que eu fique sem almoçar hj 😅"
            $ papo_guardar("joice", "joice_st_s4:2")
    show st_techlead neutral at st_lugar("vidro")
    with dissolve
    $ cam25_foco(0.40, 0.36, 1.12, t=2.4)
    st_techlead "Esse centímetro aí me lembrou uma coisa que acontece com dinheiro. Sobra um centavo e ninguém sabe onde foi parar. Ela decidiu quem fica com a sobra?"
    joice "(mensagem) a do meio ficou com 34. Anotei no molde, pq senão vão achar que foi erro"
    $ papo_guardar("joice", "joice_st_s4:3")
    $ cam25_sai()
    st_techlead "A regra tá escrita e a soma dá cem. Diz pra ela que tem gente do ramo que não faz isso."
    hide joice
    hide st_techlead
    with dissolve
    return

label joice_cel_st_s5:
    if not joice_celular_pode("st_s5"):
        return
    $ joice_celular["st_s5"] = True
    call mensagem_recebida_entrada("joice") from _jc_st_s5
    show joice portrait at retrato_remoto
    "{i}Uma captura de tela: a foto de uma jaqueta, com 412 curtidas.{/i}"
    $ conversa_entregar("joice", "joice_st_s5:foto", "joice", __("📷 Captura de tela: a foto da jaqueta, com 412 curtidas"), lida=True)
    joice "(mensagem) quatrocentas e doze! Sabe quantas pessoas perguntaram o tamanho? Duas. E uma delas era minha tia kkk"
    $ papo_guardar("joice", "chega:joice_st_s5")
    menu (tipo="conversa"):
        "Perguntar qual dos números paga o tecido":
            $ papo_responder("joice", "joice_st_s5:eu", _("E qual dos dois números paga o tecido?"))
            joice "(mensagem) as duas perguntas, né? Adorei as 412 curtidas, mas agora vou responder minha tia"
            $ papo_guardar("joice", "joice_st_s5:2")
        "Comemorar as curtidas e as duas perguntas":
            $ papo_responder("joice", "joice_st_s5:eu", _("Parabéns pelas 412! E pelas duas perguntas"))
            joice "(mensagem) comemorei as 412 curtidas e as duas perguntas tb. Aí fui responder. Vai que alguém encomenda a jaqueta"
            $ papo_guardar("joice", "joice_st_s5:2")
    hide joice
    return

# -------------------------------
# CORPORATIVO
# -------------------------------
label joice_cel_co_s2:
    if not joice_celular_pode("co_s2"):
        return
    $ joice_celular["co_s2"] = True
    call mensagem_recebida_entrada("joice") from _jc_co_s2
    show joice portrait at retrato_remoto
    "{i}A foto mostra um molde amarelado. Na manga, a lápis: tirar 2 cm sempre.{/i}"
    joice "(mensagem) molde antigo do ateliê. Todo mundo tira dois centímetros da manga e ninguém sabe pq. Posso parar?"
    $ papo_guardar("joice", "chega:joice_co_s2")
    menu (tipo="conversa"):
        "pergunta primeiro por que tiram esses dois centímetros":
            $ papo_responder("joice", "joice_co_s2:eu", _("pergunta primeiro por que tiram esses dois centímetros"))
            joice "(mensagem) tá, vc venceu. Vou perguntar pras mais antigas daqui"
            $ papo_guardar("joice", "joice_co_s2:2")
        "Testa numa manga só":
            $ papo_responder("joice", "joice_co_s2:eu", _("Testa numa manga só"))
            joice "(mensagem) testei sem tirar nada. Ficou certinha! Agora quero saber pq mandaram tirar"
            $ papo_guardar("joice", "joice_co_s2:2")
    show co_legado thinking
    with dissolve
    $ corp_foco("co_legado", 1.12, t=2.4)
    co_legado "É amiga sua? Diz para ela procurar quem escreveu antes de parar. Quando eu deixo um ‘sempre’ desses é porque alguma coisa já deu errado."
    joice "(mensagem) achei! Foi uma senhora que ainda mora aqui perto. O tecido daquela época esticava e o de hj não estica. Posso parar!"
    $ papo_guardar("joice", "joice_co_s2:3")
    show co_legado neutral
    co_legado "Agora sim. E ela apaga o recado ou escreve embaixo?"
    joice "(mensagem) anotei embaixo, com data. Quem é esse senhor? Parece que conhece o molde melhor q eu"
    $ papo_guardar("joice", "joice_co_s2:4")
    $ cam25_sai()
    co_legado "Vou aceitar como elogio."
    hide joice
    show co_legado serious
    return

label joice_cel_co_s3:
    if not joice_celular_pode("co_s3"):
        return
    $ joice_celular["co_s3"] = True
    call mensagem_recebida_entrada("joice") from _jc_co_s3
    show joice portrait at retrato_remoto
    "{i}No vídeo, [NOME_JOICE] gira com um vestido de pano cru, cheio de alfinetes.{/i}"
    joice "(mensagem) vestido de mentira! Pano barato, só pra ver onde puxa. Minha colega achou tão bonito que quer usar na festa de sábado"
    $ papo_guardar("joice", "chega:joice_co_s3")
    show co_dev mesa_serious
    with dissolve
    $ corp_foco("co_dev", 1.12, t=2.0)
    co_dev "Não deixa! Eu conheço essa história. A gente empresta o protótipo uma vez pra alguém usar e depois não consegue pegar de volta."
    joice "(mensagem) avisei que tem alfinete. Ela disse que toma cuidado na hora de sentar"
    $ papo_guardar("joice", "joice_co_s3:2")
    menu (tipo="conversa"):
        "fala pra ela não ir com esse vestido cheio de alfinete":
            $ papo_responder("joice", "joice_co_s3:eu", _("fala pra ela não ir com esse vestido cheio de alfinete"))
            co_dev "Obrigado! Alguém aqui tem juízo."
            joice "(mensagem) vou tentar. Ela já escolheu o sapato 😅"
            $ papo_guardar("joice", "joice_co_s3:3")
        "É só uma festa":
            $ papo_responder("joice", "joice_co_s3:eu", _("É só uma festa"))
            joice "(mensagem) foi o que ela disse! Com essas palavras mesmo kkk"
            $ papo_guardar("joice", "joice_co_s3:3")
            co_dev "Pô, até você?"
    co_dev "É assim que começa, com ‘só esse fim de semana’. Quando você vê, já tão usando o protótipo há oito anos."
    $ cam25_sai()
    joice "(mensagem) vou esconder o vestido e dizer que um menino do seu trabalho ficou muito nervoso"
    $ papo_guardar("joice", "joice_co_s3:4")
    hide joice
    return

label joice_cel_co_s4:
    if not joice_celular_pode("co_s4"):
        return
    $ joice_celular["co_s4"] = True
    call mensagem_recebida_entrada("joice") from _jc_co_s4
    show joice portrait at retrato_remoto
    joice "(áudio) Consegui! Sabe a calça do meu avô? Eu tinha um cós novo pra pôr nela, só que a medida não batia e o tecido também era outro. Não encaixava de jeito nenhum."
    $ papo_guardar("joice", "chega:joice_co_s4", rotulo=_("Áudio"))
    joice "(áudio) Aí eu costurei uma faixa no meio. Prendi um lado na calça e o outro no cós. Deu certinho, sem ter que alterar nem a calça nem o cós novo!"
    $ papo_guardar("joice", "joice_co_s4:2", rotulo=_("Áudio"))
    "{i}Você olha para o diagrama do dia, com uma caixa estreita entre o SGC e o Compasso.{/i}"
    menu (tipo="conversa"):
        "Mandar uma foto só da caixa":
            $ papo_responder("joice", "joice_co_s4:eu", _("📷 Só a caixa do meio do meu diagrama"))
            joice "(áudio) Olha aí a minha faixa! Ficou meio quadrada no seu desenho, mas é ela."
            $ papo_guardar("joice", "joice_co_s4:3", rotulo=_("Áudio"))
        "Perguntar se a faixa aguenta":
            $ papo_responder("joice", "joice_co_s4:eu", _("E a faixa aguenta?"))
            joice "(áudio) Aguenta, se eu cuidar das duas costuras, que é nelas que arrebenta. No meio ninguém puxa."
            $ papo_guardar("joice", "joice_co_s4:3", rotulo=_("Áudio"))
    hide joice
    return

label joice_cel_co_s5:
    if not joice_celular_pode("co_s5"):
        return
    $ joice_celular["co_s5"] = True
    call mensagem_recebida_entrada("joice") from _jc_co_s5
    show joice portrait at retrato_remoto
    joice "(mensagem) alinhavei a bainha em vez de costurar"
    $ papo_guardar("joice", "chega:joice_co_s5")
    joice "(mensagem) aí a cliente experimentou e mudou de ideia"
    $ papo_guardar("joice", "joice_co_s5:2")
    joice "(mensagem) puxei a linha e pronto! Trinta segundos. Se eu tivesse costurado, ia ficar descosturando até domingo"
    $ papo_guardar("joice", "joice_co_s5:3")
    menu (tipo="conversa"):
        "O que você responde a [NOME_JOICE]?"
        "Trinta segundos! Quero essa bainha no trabalho":
            $ papo_responder("joice", "joice_co_s5:eu", _("Trinta segundos! Quero essa bainha no trabalho"))
            joice "(mensagem) te ensino! Só não vale deixar alinhavado pra sempre 😅"
            $ papo_guardar("joice", "joice_co_s5:4")
        "Ufa, salvou seu domingo":
            $ papo_responder("joice", "joice_co_s5:eu", _("Ufa, salvou seu domingo"))
            joice "(mensagem) salvou msm! Já marquei de não fazer nada kkk"
            $ papo_guardar("joice", "joice_co_s5:4")
        "Responder depois":
            "{i}Você deixa a resposta para mais tarde.{/i}"
    show co_legado neutral at corp_pos(900, 0.62)
    with dissolve
    $ corp_foco("co_legado", 1.10, t=2.0)
    co_legado "Li por cima do ombro, desculpa. Trinta segundos para voltar atrás. Eu queria ter tido essa bainha em 2013."
    co_legado "E você, ia alinhavar também?"
    menu (tipo="conversa"):
        "Sempre que desse para voltar atrás":
            co_legado "Então você já começa melhor do que eu, que costurei muita coisa direto."
        "Só se a cliente fosse indecisa":
            co_legado "Toda cliente é. Umas avisam."
    hide joice
    hide co_legado
    with dissolve
    $ cam25_sai()
    return
