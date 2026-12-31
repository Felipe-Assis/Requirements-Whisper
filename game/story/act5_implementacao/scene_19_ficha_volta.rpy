# H11, semana 7. De manhã o teste passou na bancada. À tarde é com a médica digitando.
# Quase tudo volta: a última resposta fica pela metade, e só ela é perguntada de novo.
# Quantas respostas havia quando o cabo saiu; 0 enquanto o teste não aconteceu.
default saude_ficha_corte = 0

label saude_ficha_volta:
    $ time_at_least(14, 45)
    call cidade_passagem("interno", "instituto") from _cv_sa_ficha_volta
    scene bg escritorio_medica_mesa
    show doutora_2 mesa neutral at cafe_lugar
    show developer_test mesa confident at saude_paciente_lugar
    with corte_de_plano

    "{i}No consultório da ala antiga, o [NOME_DEVELOPER_TEST] abre a versão de teste no notebook e puxa o cabo de rede até a parede.{/i}"
    doutora_2 "A encarregada e eu já falamos com os catorze. Teve um que só queria saber se o computador achou que ele ia conseguir parar."
    developer_test "Doutora, hoje eu tenho sessenta anos e fumo desde os quinze."
    show doutora_2 mesa positive
    doutora_2 "Sessenta, com essa barba? Tá. Senta aí."
    show doutora_2 mesa serious
    if pista_tem("saude_p_autosave"):
        doutora_2 "Você já viu ficha sumir aqui dentro, né? Então nem explico."
    else:
        doutora_2 "Você só me ouviu reclamar, não viu acontecer. Eu digitando, o paciente falando, e a ficha em branco. Foi assim."
    doutora_2 "Fica perto do cabo, então. E não me avisa quando for tirar. Naquele dia ninguém me avisou."
    show doutora_2 mesa neutral
    show screen saude_ficha_quadro(1)
    $ time_at_least(14, 51)
    developer_test "Uns vinte por dia. Já foi mais."

    $ time_at_least(14, 52)
    show screen saude_ficha_quadro(2)
    $ renpy.say(developer_test, _("Parei duas vezes. Na segunda eu fiquei três meses."), interact=False)
    call screen saude_ficha_acoes(2, acoes=(("cabo", _("Tirar o cabo da rede")), ("esperar", _("Esperar mais uma resposta"))))
    $ saude_ficha_corte = 2
    if _return == "esperar":
        $ time_at_least(14, 53)
        show screen saude_ficha_quadro(3)
        $ renpy.say(developer_test, _("Voltei numa festa. Um amigo ofereceu."), interact=False)
        call screen saude_ficha_acoes(3, acoes=(("cabo", _("Tirar o cabo da rede")), ("esperar", _("Esperar mais uma resposta"))))
        $ saude_ficha_corte = 3
        if _return == "esperar":
            $ time_at_least(14, 54)
            show screen saude_ficha_quadro(4)
            $ renpy.say(developer_test, _("A pior hora é depois do café da manhã."), interact=False)
            call screen saude_ficha_acoes(4, acoes=(("cabo", _("Tirar o cabo da rede")),))
            $ saude_ficha_corte = 4

    show screen saude_ficha_quadro(saude_ficha_corte, "fora")
    show doutora_2 mesa serious
    doutora_2 "Ih. Parou."
    developer_test "Agora a pior parte. Fecha tudo e abre de novo."
    $ renpy.say(doutora_2, _("Eu não. Fecha você."), interact=False)
    call screen saude_ficha_acoes(saude_ficha_corte, "fora", acoes=(("religar", _("Pôr o cabo e abrir de novo")),))
    hide screen saude_ficha_quadro
    $ time_at_least(14, 58)
    "{i}O sistema leva uns segundos para abrir.{/i}"
    window hide
    call screen saude_ficha_lista(saude_ficha_corte)
    show screen saude_ficha_quadro(saude_ficha_corte, "volta")
    pause 1.2
    window auto
    "{i}Ela passa o dedo pela tela, linha por linha.{/i}"
    show doutora_2 mesa neutral
    doutora_2 "Tá aqui. Só faltou o fim dessa última."
    if saude_ficha_corte == 2:
        doutora_2 "A maior durou quanto?"
        developer_test "Três meses, doutora."
    elif saude_ficha_corte == 3:
        doutora_2 "Numa festa, um am... um amigo?"
        developer_test "Um amigo. Ofereceu."
    else:
        doutora_2 "Depois do ca... do quê?"
        developer_test "Do café da manhã, doutora."
    $ time_at_least(14, 59)
    show screen saude_ficha_quadro(saude_ficha_corte, "completa")
    show doutora_2 mesa positive
    if saude_pausa_nathalia:
        doutora_2 "Uma pergunta só. Da outra vez eu refiz a consulta, e umas três eu pus de cabeça."
    else:
        doutora_2 "Uma pergunta só. Da outra vez foi a consulta inteira."
    "{i}O café dela já esfriou. Ela toma assim mesmo.{/i}"
    hide screen saude_ficha_quadro
    show doutora_2 mesa neutral
    menu (tipo="conversa"):
        developer_test "Anotei aqui: “voltou”. Voltou tudo?"
        "Quase. O fim da última frase não voltou.":
            doutora_2 "Essa eu perguntei de novo. Foi rápido."
            developer_test "Boa. Vai assim pro registro, com o horário."
        "Voltou tudo.":
            doutora_2 "Tudo, não. O fim da última eu tive que perguntar."
            developer_test "Então escrevo “quase”, com o horário."
        "E se a rede ficar fora a tarde toda?":
            developer_test "Aí não salva nada novo. A tela avisa, e quem atende escreve no papel."
            doutora_2 "Papel eu tenho. O que eu não tinha era o aviso."
    $ time_at_least(15, 10)
    show screen sa_folha(_("Teste do rascunho com a rede caindo"), _("Semana 7, consultório da Dra. Nathalia. Paciente de teste."), [
        (_("Guarda"), [_("O que foi digitado até o horário do “Salvo às”. A última resposta pode voltar cortada.")]),
        (_("Não guarda"), [_("O que foi digitado depois desse horário."), _("O que o paciente falou e ninguém digitou."), _("Nada novo enquanto a rede estiver fora.")])],
        _("Rascunho não conta como consulta terminada. Falta ela concluir."), 1330)
    developer_test "[NOME_DEVELOPER_PROJECT] ia perguntar o que ficou salvo. Agora tá escrito."
    doutora_2 "Posso ficar com essa hoje?"
    developer_test "Hoje não, doutora. Semana que vem."
    show doutora_2 mesa positive
    doutora_2 "Semana que vem. Tá. Vou cobrar."
    hide screen sa_folha
    $ time_at_least(15, 15)
    scene bg escritorio_interior_tarde_ocupado
    with corte_de_plano
    return
