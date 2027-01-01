# P14: a primeira frase do aviso para as 212 pessoas é de quem joga. O resto entra em qualquer rascunho:
# desde quando, que já fechou, que Vinícius não liga, com quem falar e o que ainda não se sabe.
# Ninguém confirmou cópia da lista: o texto não afirma isso.
# Conferido em 31/12/2026 com o art. 9º da Resolução CD/ANPD nº 15/2024. Não é parecer jurídico.
default st_aviso_frase = None
# Os dois avisos só entram no notebook depois de enviados.
default st_aviso_enviado = False
default st_aviso_segundo = None

init python:
    ST_AVISO_FRASES = {
        "ligacao": _("Se alguém ligar falando da bolsa, não é a gente."),
        "exposto": _("Seu telefone ficou visível de quarta à noite até hoje à tarde."),
        "instavel": _("Encontramos uma instabilidade e já resolvemos."),
    }

    def st_aviso_documento():
        corpo = "\n\n".join((__(ST_AVISO_FRASES[st_aviso_frase]),
            __("Você deixou seu nome e seu telefone no “Caiu?”, o aplicativo de aviso da bolsa. Hoje nós descobrimos que qualquer pessoa com o link conseguia ver essa lista desde quarta à noite. À tarde fechamos o acesso e tiramos o aplicativo do ar."),
            __("Quem viu a lista pode ligar fingindo que é da GranaGo. O Vinícius não vai ligar para falar da bolsa. Se alguém ligar, desligue. Não passe senha, código nem documento."),
            __("Ainda não sabemos se alguém copiou a lista. O Otávio está conferindo os acessos, e a gente escreve de novo quando terminar."),
            __("Dúvidas: responda a esta mensagem.\nVinícius, GranaGo")))
        return {"id": "st_doc_aviso", "rota": "startup", "titulo": _("Aviso para as 212 pessoas"), "origem": _("Sexta, semana 6"),
                "estado": _("Enviado antes das 18h") if st_aviso_enviado else _("Rascunho para assinar"), "corpo": corpo, "linhas": [], "limite": ""}

    def st_aviso_segundo_documento():
        partes = [__("Já ligaram para uma pessoa em nosso nome, falando da bolsa. Se ligarem para você, desligue. Nós não ligamos."),
                  __("Na quinta de manhã, a lista de telefones foi aberta duas vezes por alguém de fora. Não sabemos quem foi, nem se a lista foi copiada.")]
        if st_aviso_segundo == "acesso":
            partes.reverse()
        partes.append(__("O acesso está fechado desde a tarde de sexta.\n\nDúvidas: responda a esta mensagem.\nVinícius, GranaGo"))
        return {"id": "st_doc_aviso_2", "rota": "startup", "titulo": _("Segundo aviso para as 212 pessoas"), "origem": _("Quarta, semana 7"),
                "estado": _("Enviado"), "corpo": "\n\n".join(partes), "linhas": [], "limite": ""}

    def st_aviso_documentos():
        return ([st_aviso_documento()] if st_aviso_enviado else []) + ([st_aviso_segundo_documento()] if st_aviso_segundo else [])

    ST_DOCUMENTOS.append(st_aviso_documentos)


label st_aviso_escreve:
    show st_ceo thinking at st_lugar("passagem")
    with dissolve
    st_ceo "O resto eu já escrevi. Só não consigo começar. Como é que se começa um negócio desses?"

label st_aviso_escreve.pergunta:
    menu (tipo="conversa"):
        "Qual é a primeira frase?"
        "“Se alguém ligar falando da bolsa, não é a gente.”":
            $ st_aviso_frase = "ligacao"
            st_mentora "Começa pelo que a pessoa pode fazer agora. Gostei."
        "“Seu telefone ficou visível de quarta à noite até hoje à tarde.”":
            $ st_aviso_frase = "exposto"
            st_ceo "Dói de ler. Então deve ser essa mesmo."
        "“Encontramos uma instabilidade e já resolvemos.”":
            $ st_aviso_frase = "instavel"
            st_mentora "Se fosse o seu telefone, você entendia?"
            menu (tipo="conversa"):
                "Trocar a primeira frase.":
                    jump st_aviso_escreve.pergunta
                "Deixar essa e contar tudo logo embaixo.":
                    st_ceo "Então o segundo parágrafo tem que explicar sem enrolar."
    window hide
    call screen av_documento_tela(st_aviso_documento())
    window auto
    return


# Quarta da semana 7: ligaram para uma das 212 pessoas. A primeira frase muda o que ela fez; ninguém perde nada.
label st_aviso_bia:
    if not st_aviso_enviado:
        return
    $ renpy.dynamic("_st_ordem")
    st_estudante "(mensagem) Ah, e ligaram hoje cedo pra Rayane, que mora comigo e também tava na lista. \"Aqui é da GranaGo, é sobre a bolsa.\""
    if st_aviso_frase == "ligacao":
        st_estudante "(mensagem) Ela falou \"vocês avisaram que não ligam\" e desligou na cara. Tô orgulhosa."
    elif st_aviso_frase == "exposto":
        st_estudante "(mensagem) Ela desconfiou, mas ficou na dúvida. Me ligou antes de responder."
    else:
        st_estudante "(mensagem) Ela já tinha falado o nome do banco quando estranhou. Desligou a tempo."
    st_estudante "(mensagem) Pode contar pros outros, ela deixou. Só não põe o nome dela."
    hide st_estudante
    with dissolve
    st_techlead "Terminei de olhar os acessos. Aqueles dois que não eram nossos vieram do mesmo lugar, na quinta de manhã."
    st_techlead "Não sei dizer quem abriu a lista. Mas agora eu posso confirmar que alguém de fora abriu."
    call mensagem_recebida_entrada("st_ceo") from _st_aviso_segundo
    show st_ceo portrait at retrato_remoto
    with dissolve
    st_ceo "(mensagem) Então vou escrever pra elas de novo. Comecei com \"nosso sistema\", mas apaguei. Se fosse comigo, eu ia querer saber o que aconteceu com o meu telefone."
    menu (tipo="conversa"):
        st_ceo "(mensagem) O que vem primeiro?"
        "“Já ligaram em nosso nome. Desligue.”":
            $ _st_ordem = "ligacao"
            st_ceo "(mensagem) Isso. Quem ler uma linha só já sabe o que fazer."
        "“Alguém de fora abriu a lista.”":
            $ _st_ordem = "acesso"
            st_ceo "(mensagem) Justo. Foi o que mais me perguntaram, e eu não vou esconder no meio."
    $ st_aviso_segundo = _st_ordem
    "{i}Minutos depois, o segundo aviso sai para as 212 pessoas. Vinícius passa o almoço respondendo uma por uma.{/i}"
    hide st_ceo
    with dissolve
    return
