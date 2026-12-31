# P14: a primeira frase do aviso para as 212 pessoas é de quem joga. O resto entra em qualquer rascunho:
# desde quando, que já fechou, que Vinícius não liga, com quem falar e o que ainda não se sabe.
# Ninguém confirmou cópia da lista: o texto não afirma isso.
# Pendente: leitura de alguém de proteção de dados (decisoes.md, P14).
default st_aviso_frase = None

init python:
    ST_AVISO_FRASES = {
        "ligacao": _("Se alguém ligar falando da bolsa, não é a gente."),
        "exposto": _("Seu telefone ficou visível de quarta à noite até hoje à tarde."),
        "instavel": _("Encontramos uma instabilidade e já resolvemos."),
    }

    def st_aviso_documento():
        corpo = "\n\n".join((__(ST_AVISO_FRASES[st_aviso_frase]),
            __("Você deixou seu telefone no “Caiu?”, o aplicativo de aviso da bolsa. A lista de telefones ficou aberta para outras pessoas desde quarta à noite. Hoje à tarde nós fechamos o acesso e tiramos o aplicativo do ar."),
            __("O Vinícius não vai ligar para falar da bolsa. Se alguém ligar, desligue. Não passe senha, código nem documento."),
            __("Ainda não sabemos se alguém copiou a lista. O Otávio está conferindo os acessos, e a gente escreve de novo quando terminar."),
            __("Dúvidas: responda a esta mensagem.\nVinícius, GranaGo")))
        return {"id": "st_doc_aviso", "rota": "startup", "titulo": _("Aviso para as 212 pessoas"), "origem": _("Sexta, semana 6"),
                "estado": _("Enviado antes das 18h"), "corpo": corpo, "linhas": [], "limite": ""}

    def st_aviso_documentos():
        return [st_aviso_documento()] if st_aviso_frase else []

    ST_DOCUMENTOS.append(st_aviso_documentos)


label st_aviso_escreve:
    show st_ceo thinking at st_lugar("passagem")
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


# Quarta da semana 7: a Bia era uma das 212.
label st_aviso_bia:
    if not st_aviso_frase:
        return
    $ renpy.dynamic("_st_frase")
    $ _st_frase = __(ST_AVISO_FRASES[st_aviso_frase])
    st_estudante "(mensagem) Ah, e o aviso do telefone chegou aqui! “[_st_frase]”"
    if st_aviso_frase == "instavel":
        st_estudante "(mensagem) Essa primeira frase eu não entendi. Aí eu li o resto e entendi até demais."
    else:
        st_estudante "(mensagem) Li uma vez e entendi. Já avisei em casa pra ninguém passar nada por telefone."
    st_estudante "(mensagem) Descobriram se alguém copiou a lista?"
    "{i}Você responde o que sabe: ainda não. Otávio continua conferindo, e ela vai saber por vocês.{/i}"
    return
