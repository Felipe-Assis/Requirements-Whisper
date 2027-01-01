# scene_17b_resumos_ia.rpy
# "Catorze resumos". Semana 6, segunda-feira, 14h10, antes do dia de codificação (scene_18).
# Lucas conduz, Joseph cobra o que dá para testar e a Dra. Nathalia traz o caso por chamada.
# As decisões entram no resumo final, sem tocar nos oito registros nem no desfecho. Nenhuma cena
# depois desta depende dela: save que já passou da semana 5 segue sem o episódio.
# Conferido na Resolução CFM 2.454/2026 (IA como apoio, médico responde, dado sensível só em
# sistema com segurança). Número e prazo de norma ficam fora das falas, de propósito.

default sa_ia_ok_hoje = False
default sa_ia_ok_requisito = False

label scene_17b_resumos_ia:
    $ set_available("developer_requirements", "developer_management", "developer_quality", "developer_project", "developer_security", "developer_test")
    $ set_time(14, 10)

    $ cam25_corta()
    scene bg escritorio_interior_tarde_ocupado
    with fade
    "{i}Semana 6, segunda-feira, duas e dez da tarde. O escritório voltou do almoço, e a tela da reunião já está ligada.{/i}"

    scene bg escritorio_tarde_bancada
    show developer_ai mesa positive at sa_lugar(left_zoom)
    show developer_coding neutral at sa_lugar(right_zoom)
    with corte_de_plano
    $ cam25_foco(0.42, 0.36, 1.10, t=2.6)
    developer_ai "Senta aqui com a gente! A Dra. Nathalia ligou e disse que tem uma novidade."
    show doutora_2 portrait at retrato_remoto
    with dissolve
    $ cam25_sai()
    $ rw_audio_direct("revelacao")
    doutora_2 "(chamada) Posso contar uma coisa e vocês não ficam bravos comigo? Eu fiz os resumos do grupo de quarta num chat de IA. Catorze, em dez minutos! Eu costumo levar a noite inteira."
    developer_ai "Que bom! E qual você usou? ... Espera. O que foi que você colou lá, exatamente?"
    doutora_2 "(chamada) A anotação. Ela toda."
    show developer_ai mesa serious at sa_lugar(left_zoom)
    show developer_coding serious at sa_lugar(right_zoom)
    $ cam25_foco(0.66, 0.34, 1.12, t=1.8)
    "{i}Joseph para de digitar.{/i}"
    developer_coding "Com o nome das pessoas?"
    doutora_2 "(chamada) Com tudo. E ficou bonito! Só que um deles diz que o paciente usa adesivo e goma, e eu suspendi o adesivo faz duas semanas, porque deu alergia nele."
    developer_coding "E esse texto chegou nele?"
    doutora_2 "(chamada) Não, eu li antes de salvar. Mas li cansada, tá? Podia ter passado."
    $ cam25_foco(0.38, 0.34, 1.14, t=2.0)
    developer_ai "Eu falei dessas ferramentas pra todo mundo aqui. Contei tudo que elas fazem, e não contei o que não dá pra colar nelas."
    developer_coding "Então são duas coisas. O texto saiu do Instituto com dado de saúde, e a resposta veio errada com cara de certa."
    doutora_2 "(chamada) E hoje eu faço como? Vou passar a noite inteira escrevendo os resumos de novo?"
    developer_coding "Por enquanto, usa a sua anotação, que tá certa. A gente vai escrever uma regra pra isso e ver como testar."
    $ cam25_sai()

    doutora_2 "(chamada) E você? Já colou num chat desses uma coisa que não devia?"
    menu (tipo="conversa"):
        "A Dra. Nathalia espera a sua resposta."
        "Já. Só fui pensar nisso depois":
            doutora_2 "(chamada) Então não fui só eu. Não conserta nada, mas é um alívio, viu?"
        "Ainda não, mas podia ter sido eu":
            doutora_2 "(chamada) Podia mesmo. Eram onze da noite, eu tava cansada, e a página tava ali, aberta."

    developer_ai "Bora testar com uma ficha inventada? Assim a gente vê onde dá errado sem expor ninguém."
    hide doutora_2
    with dissolve

    # Minijogo opcional. Quem prefere não jogar ouve o mesmo teste contado.
    $ rw_audio_direct("investigacao")
    call minijogo("fio") from _sa_17b_fio
    if _return == "equipe":
        call scene_17b_teste_contado from _sa_17b_teste_contado

    call scene_17b_antes_de_escolher from _sa_17b_antes_de_escolher
    call scene_17b_hoje from _sa_17b_hoje
    call scene_17b_requisito from _sa_17b_requisito

    # Fim da tarde.
    $ set_time(16, 20)
    $ cam25_corta()
    scene bg escritorio_interior_tarde_ocupado
    show developer_ai positive at sa_lugar(left_zoom)
    show developer_coding neutral at sa_lugar(right_zoom)
    with passa_o_tempo
    $ cam25_foco(0.40, 0.36, 1.10, t=2.4)
    developer_ai "Entrou na lista de pedidos futuros. Não muda a entrega desse mês, mas agora tá escrito."
    developer_coding "E dá pra testar. Foi o que eu pedi."
    $ im_registrar_extra("saude_extra_fonte")
    show developer_ai thinking at sa_lugar(left_zoom)
    developer_ai "Na próxima vez que eu recomendar uma ferramenta, eu começo contando pra onde o texto vai. Me cobra, tá?"
    $ cam25_sai()
    call mensagem_recebida_entrada("doutora_2") from _sa_17b_mensagem
    show doutora_2 portrait at retrato_remoto
    with dissolve
    doutora_2 "(mensagem) Falei com a encarregada. O Instituto vai avaliar se precisa avisar também a ANPD, que cuida da proteção de dados. Com os catorze pacientes, ela e eu vamos conversar."
    $ papo_guardar("doutora_2", "chega:sa_s6_encarregada")
    doutora_2 "(mensagem) Hoje eu escrevo os resumos à mão, e saio mais tarde. Obrigada por não terem brigado comigo 🙂"
    $ papo_guardar("doutora_2", "sa_s6_encarregada:2")
    hide doutora_2
    hide developer_ai
    hide developer_coding
    with dissolve
    "{i}Você fecha o dia com o pedido anotado e vai para casa.{/i}"
    scene black
    with fade
    return


# O teste sem o minijogo.
label scene_17b_teste_contado:
    $ cam25_corta()
    scene bg escritorio_tarde_bancada
    show developer_ai mesa concentrated at sa_lugar(left_zoom)
    show developer_coding thinking at sa_lugar(right_zoom)
    with corte_de_plano
    $ cam25_foco(0.62, 0.34, 1.12, t=2.0)
    developer_coding "Eu tapei o nome da ficha. Sobraram a idade, o trabalho, o bairro e o dia do grupo, e só um senhor do grupo combina com tudo isso."
    show developer_ai mesa serious at sa_lugar(left_zoom)
    developer_ai "E se eu tapar a alergia também, a IA volta a sugerir o adesivo. Ela não tem como saber."
    "{i}Vocês levam a ficha para um ambiente de teste do Instituto, onde só a equipe do cuidado entra. Lá ela pode ficar inteira.{/i}"
    show developer_coding neutral at sa_lugar(right_zoom)
    developer_coding "Agora o texto. Eu conferi frase por frase na anotação: duas batem, uma diz o contrário e uma não tá escrita em lugar nenhum."
    $ cam25_sai()
    return


# A tela de Lucas: uma pergunta por vez.
label scene_17b_antes_de_escolher:
    $ cam25_corta()
    scene bg escritorio_tarde_bancada
    show developer_ai mesa positive at sa_lugar(left_zoom)
    show developer_coding neutral at sa_lugar(right_zoom)
    with corte_de_plano
    $ cam25_foco(0.38, 0.36, 1.10, t=2.2)
    developer_ai "Eu ia abrir uma discussão sobre qual é a melhor. ChatGPT, Claude, Gemini, um modelo aberto rodando aqui dentro... Só que eu tava começando pela pergunta errada."
    $ cam25_sai()
    window hide
    call screen ia_antes_de_escolher
    window auto
    developer_coding "A última linha é igual dos dois lados."
    developer_ai "Pois é. Em qualquer uma, alguém tem que conferir."
    return


# Decisão 1: o que fazer hoje.
label scene_17b_hoje:
    show developer_ai mesa serious at sa_lugar(left_zoom)
    show doutora_2 portrait at retrato_remoto
    with dissolve
    "{i}A Dra. Nathalia continua na chamada.{/i}"
    doutora_2 "(chamada) Tá, e hoje? Eu tenho o grupo de segunda, às cinco."

    hide developer_coding
    show developer_ai mesa serious at sa_leitura_perto
    show screen leitura_papel(_("Já saíram do Instituto"), _("14 anotações, com idade, bairro, trabalho e dia do grupo."))
    with corte_de_plano
    menu (tipo="trabalho", questao="sa_ia_ok_hoje", coluna=LEITURA_OPCOES):
        developer_ai "E aí, qual é a primeira coisa que ela faz hoje?"
        "Continuar, sem o nome dos pacientes.":
            $ decisao("sa_ia_ok_hoje", False)
            hide developer_ai
            show developer_coding thinking at sa_lugar(right_zoom, 1590)
            with dissolve
            $ cam25_foco(0.83, 0.34, z=1.10, t=1.8)
            developer_coding "Idade, bairro, trabalho, grupo de quarta. A gente acabou de fazer isso com a ficha inventada, e sobrou uma pessoa só. Com as de verdade vai ser igual."
            $ cam25_sai(0)
        "Contar para a encarregada de dados." (ajuda=True, orientacao=_("Dado de saúde já saiu do Instituto. Quem cuida dos dados precisa saber o que foi enviado para decidir o próximo passo. E a médica precisa de um caminho para pedir a ferramenta do jeito certo, não só de um “não pode”.")):
            $ sa_ia_ok_hoje = True
            $ decisao("sa_ia_ok_hoje", True)
        "Trocar por um modelo do Instituto.":
            $ decisao("sa_ia_ok_hoje", False)
            show developer_ai mesa concentrated at sa_leitura_perto
            $ cam25_foco(0.82, 0.34, z=1.08, t=1.8)
            developer_ai "Dá vontade, porque o texto não ia mais sair de lá. Mas quem cuida dessa máquina na semana que vem? E quem pode entrar nela?"
            developer_ai "E o adesivo ia continuar errado. Rodar aqui dentro não faz a resposta ficar certa."
            $ cam25_sai(0)

    if not sa_ia_ok_hoje:
        call sa_caso_catorze from _sa_caso_catorze
        $ sa_ia_ok_hoje = True
    hide screen leitura_papel
    show developer_ai mesa serious at sa_lugar(left_zoom)
    show developer_coding neutral at sa_lugar(right_zoom)
    with corte_de_plano

    doutora_2 "(chamada) Eu tenho a lista do que mandei, com a hora, passo pra ela agora. E vou pedir a ferramenta pra direção, por escrito, porque eu quero usar, viu?"
    show developer_ai mesa positive at sa_lugar(left_zoom)
    developer_ai "E tem que querer mesmo! Uma noite inteira de resumo é muita coisa. Eu te ajudo a escrever o pedido."
    developer_coding "E o grupo das cinco, enquanto isso?"
    doutora_2 "(chamada) Enquanto isso eu faço à mão, né? Não colo mais nada em chat nenhum até alguém me dizer onde pode."
    return


# Decisão 2: o requisito.
label scene_17b_requisito:
    show developer_coding serious at sa_lugar(right_zoom)
    with dissolve
    $ cam25_foco(0.66, 0.34, 1.12, t=2.0)
    developer_coding "Agora a minha parte. \"O sistema sugere um resumo.\" O que é que eu testo aí?"
    $ cam25_sai()

    hide developer_ai
    show developer_coding serious at sa_lugar(right_zoom, 1590)
    show screen leitura_papel(_("O pedido"), _("O sistema sugere um resumo."))
    with corte_de_plano
    menu (tipo="trabalho", questao="sa_ia_ok_requisito", coluna=LEITURA_OPCOES):
        developer_coding "Escreve comigo. A doutora precisa conferir o resumo na anotação dela. O que eu ponho aí, que dê pra testar?"
        "Cada resumo avisa que pode ter erros.":
            $ decisao("sa_ia_ok_requisito", False)
            doutora_2 "(chamada) Que pode ter erro eu já sei. O que eu não sei é onde ele tá. Com esse aviso eu ia ler do mesmo jeito, cansada."
        "Cada resumo acerta 95%% do que diz.":
            $ decisao("sa_ia_ok_requisito", False)
            show developer_coding thinking at sa_lugar(right_zoom, 1590)
            developer_coding "95%% de quê? Se eu conto por frase, trocar uma vírgula pesa igual a trocar um remédio. E os outros cinco, quem confere?"
        "Cada frase mostra de onde ela saiu." (ajuda=True, orientacao=_("A médica precisa conferir o resumo na anotação. Com o trecho ao lado, ela vê de onde veio cada frase. Uma frase sem origem aparece marcada, e isso pode ser testado.")):
            $ sa_ia_ok_requisito = True
            $ decisao("sa_ia_ok_requisito", True)

    if not sa_ia_ok_requisito:
        call sa_caso_origem from _sa_caso_origem
        $ sa_ia_ok_requisito = True
    hide screen leitura_papel
    show developer_ai mesa serious at sa_lugar(left_zoom)
    show developer_coding neutral at sa_lugar(right_zoom)
    with corte_de_plano
    developer_ai "Foi assim que a gente achou o erro do adesivo, lembra? Com a anotação aberta do lado do resumo."
    doutora_2 "(chamada) E só entra no prontuário depois que eu assinar. Até lá é rascunho."

    show developer_coding neutral at sa_lugar(right_zoom)
    $ cam25_foco(0.66, 0.34, 1.12, t=2.0)
    developer_coding "São dois testes. Frase sem origem aparece marcada, e rascunho sem assinatura não entra no prontuário. Esses eu sei escrever."
    doutora_2 "(chamada) E o paciente precisa saber antes que eu uso isso, tá? Se ele não quiser, eu escrevo na mão."
    show developer_ai mesa concentrated at sa_lugar(left_zoom)
    developer_ai "Anotei junto. No prontuário vai aparecer quando a IA ajudou e quem assinou."
    hide doutora_2
    with dissolve
    $ cam25_sai()
    return


# Os casos de quem errou a primeira. Quem erra o caso ouve o porquê e responde de novo.
label sa_caso_catorze:
    $ leitura_enganos = []
    hide developer_coding
    show developer_ai mesa serious at sa_leitura_perto
    show screen leitura_papel(_("Já saíram do Instituto"), _("14 anotações, com idade, bairro, trabalho e dia do grupo."))
    with dissolve

label sa_caso_catorze.pergunta:
    menu (tipo="trabalho", questao="sa_ia_ok_hoje", coluna=LEITURA_OPCOES):
        developer_ai "Faz de conta que ela trocou de ferramenta e apagou a conversa. Como a gente sabe se as catorze sumiram de lá também?"
        "Pela ferramenta nova que ela usa.":
            if leitura_errar("ferramenta"):
                jump sa_caso_catorze.outra_vez
            developer_ai "A troca muda pra onde vai o próximo texto. E o que já foi?"
            jump sa_caso_catorze.pergunta
        "Pela confirmação de quem guardou." (ajuda=True, orientacao=_("Trocar de ferramenta e limpar a tela não confirmam o que aconteceu com as cópias enviadas. Só quem guardou pode confirmar, e a encarregada de dados precisa saber do envio.")):
            $ leitura_certo()
        "Pela conversa, que sumiu da tela.":
            if leitura_errar("tela"):
                jump sa_caso_catorze.outra_vez
            developer_ai "Ela viu a conversa sumir da tela. E o que ficou guardado do outro lado, ela viu?"
            jump sa_caso_catorze.pergunta
    developer_ai "Por isso a encarregada de dados tem que saber hoje. Quem decide o próximo passo é ela."
    return

label sa_caso_catorze.outra_vez:
    if leitura_dica():
        developer_ai "Pensa nas catorze que já foram, e deixa as próximas pra depois."
    else:
        call leitura_lembrar from _sa_caso_catorze_lembrar
    jump sa_caso_catorze.pergunta

label sa_caso_origem:
    $ leitura_enganos = []
    show screen leitura_papel(_("Ficha de teste"), _("Resumo: \"Vem ao grupo de quarta. Mora sozinho.\"\nAnotação: \"Vem ao grupo de quarta.\""))
    with dissolve

label sa_caso_origem.pergunta:
    menu (tipo="trabalho", questao="sa_ia_ok_requisito", coluna=LEITURA_OPCOES):
        developer_coding "Qual frase a tela marca como sem origem?"
        "A frase de que ele mora sozinho." (ajuda=True, orientacao=_("A tela procura cada frase na anotação. A do grupo está escrita lá. A de morar sozinho não está, então fica marcada.")):
            $ leitura_certo()
        "A frase do grupo de quarta-feira.":
            if leitura_errar("grupo"):
                jump sa_caso_origem.outra_vez
            developer_coding "Essa tá na anotação, igualzinha."
            jump sa_caso_origem.pergunta
        "Nenhuma, porque as duas conferem.":
            if leitura_errar("nenhuma"):
                jump sa_caso_origem.outra_vez
            developer_coding "Procura \"sozinho\" na anotação. Cadê?"
            jump sa_caso_origem.pergunta
    developer_coding "Essa a IA pôs por conta dela. E a tela mostrou na hora."
    return

label sa_caso_origem.outra_vez:
    if leitura_dica():
        developer_coding "Passa o dedo na anotação, uma frase de cada vez."
    else:
        call leitura_lembrar from _sa_caso_origem_lembrar
    jump sa_caso_origem.pergunta


# Uma pergunta por vez, com as duas respostas uma embaixo da outra.
screen ia_antes_de_escolher():
    modal True
    zorder 125
    default n = 0
    $ tam = 34 if texto_maior_ativo() else 28
    $ pergunta, servico, aberto = IA_PERGUNTAS[n]
    add Solid("#0b2522f2")
    vbox:
        pos (260, 110)
        xsize 1400
        spacing 26
        text __("Antes de escolher") style "nb_titulo" size (tam + 22) color "#ffe2a0"
        text __("Pergunta {a} de {b}").format(a=n + 1, b=len(IA_PERGUNTAS)) style "co_porta_texto" size (tam - 4) color "#c3d3cc"
        text __(pergunta) style "co_porta_texto" size (tam + 10) bold True
        for titulo, resposta, cor in ((IA_SERVICOS, servico, "#1a403c"), (IA_ABERTOS, aberto, "#4a3a2c")):
            frame:
                background Solid(cor)
                xfill True
                padding (28, 22)
                vbox:
                    spacing 8
                    text __(titulo) style "co_porta_texto" size (tam - 2) color "#ffe2a0" bold True
                    text __(resposta) style "co_porta_texto" size tam
        hbox:
            spacing 18
            textbutton (__("Próxima pergunta") if n + 1 < len(IA_PERGUNTAS) else __("Voltar para a conversa")):
                id "ia_seguir"
                style "co_porta_botao"
                text_size tam
                default_focus 10
                action (SetScreenVariable("n", n + 1) if n + 1 < len(IA_PERGUNTAS) else Return(True))
            if n:
                textbutton __("Pergunta anterior"):
                    id "ia_voltar"
                    style "co_porta_botao"
                    text_size tam
                    action SetScreenVariable("n", n - 1)
            if n + 1 < len(IA_PERGUNTAS):
                textbutton __("Já vi o bastante"):
                    id "ia_pular"
                    style "co_porta_botao"
                    text_size tam
                    action Return(True)
