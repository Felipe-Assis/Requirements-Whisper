# anexo_perfis.rpy
# O anexo de perfis da RFC: o que prova que uma pessoa não lê nem altera o chamado de outro setor.
# Semana 5 (co_15): o que entra. Semana 7 (co_17): os ensaios da bancada são anexados.
# Semana 8 (co_18): a equipe relê o anexo antes dos testes. Nada aqui conta ponto.

# "consulta" (só o Edson lendo o 48214) ou "dois" (também o Kauã tentando reabrir). Vazio: não passou pela cena.
default co_anexo_pedido = ""
# Cópia do que foi anexado: {"revisao", "patch", "casos": {caso: evidência ou None}}.
default co_anexo = {}
# Quando interromper a implantação: "alterar", "lento" ou "comite".
default co_anexo_parada = ""

init python:
    CO_ANEXO_CASOS = {
        "solicitante_alheio": _("[NOME_CO_SOLICITANTE] tenta ler o 48214"),
        "atendente_setor": _("[NOME_CO_DEV] tenta reabrir o 48214, de outro setor"),
    }

    def co_anexo_lista():
        return ["solicitante_alheio", "atendente_setor"] if store.co_anexo_pedido == "dois" else ["solicitante_alheio"]

    def co_anexo_copiar():
        """O estado dos ensaios de agora, pronto para anexar."""
        return {"revisao": store.co_farol_revisao, "patch": store.co_farol_patch,
                "casos": {c: copy.deepcopy(store.co_farol_evidencias.get(c)) for c in co_anexo_lista()}}

    def co_anexo_situacao(anexo):
        """"antigo" (a solução mudou depois), "falta", "falhou" ou "ok"."""
        if anexo["revisao"] != store.co_farol_revisao or anexo["patch"] != store.co_farol_patch:
            return "antigo"
        if not all(anexo["casos"].values()):
            return "falta"
        return "ok" if all(e["resultado"] == "passou" for e in anexo["casos"].values()) else "falhou"

    def co_anexo_ensaiar():
        for caso in co_anexo_lista():
            co_farol_ensaiar(caso)

    def co_anexo_caso_texto(caso, evidencia):
        if not evidencia:
            return _("Ainda não rodou nesta versão.")
        if evidencia["resultado"] == "passou":
            return _("Recusado. O chamado ficou igual, antes e depois.")
        if caso == "atendente_setor":
            return _("Passou direto. O 48214 foi reaberto por alguém de fora do setor.")
        return _("Passou direto. O 48214 apareceu inteiro para quem não é dono dele.")

    def co_anexo_documento(anexo):
        n = anexo["revisao"] + 1
        situacao = co_anexo_situacao(anexo)
        linhas = [(renpy.substitute(__(CO_ANEXO_CASOS[c])), __(co_anexo_caso_texto(c, e))) for c, e in anexo["casos"].items()]
        if "atendente_setor" not in anexo["casos"]:
            linhas.append((_("Sem ensaio"), _("Se alguém de outro setor consegue alterar o chamado.")))
        return {"id": "co_doc_anexo_perfis", "rota": "corporativo", "titulo": _("Compasso · Anexo de perfis da RFC"),
            "origem": __("Versão {n} da solução").format(n=n),
            "estado": _("Vale só como registro: a solução mudou depois") if situacao == "antigo" else _("Feito na versão de agora"),
            "corpo": "“" + __(dict(CO_FAROL_PATCHES)[anexo["patch"]]) + "”", "linhas": linhas,
            "limite": _("O anexo cobre estas operações. A mudança inteira depende dos outros testes da RFC.")}

# Semana 5, na reunião sobre o comitê. A Ingrid está na ponta da mesa, sentada.
label co_anexo_comite:
    show co_qualidade mesa_thinking at corp_mesa(1500, 190, 0.48)
    $ corp_foco("co_qualidade", 1.12)
    co_qualidade "Falta o anexo de perfis. No protótipo, o [NOME_CO_SOLICITANTE] digitou o 48214, que é do Financeiro, e a tela recusou."
    co_qualidade "Esse ensaio basta para liberar a mudança de perfis?"
    $ cam25_sai()
    menu (tipo="trabalho"):
        "O que vai no anexo de perfis?"
        "Só a consulta do [NOME_CO_SOLICITANTE].":
            $ co_anexo_pedido = "consulta"
            show co_qualidade mesa_serious at corp_mesa(1500, 190, 0.48)
            co_qualidade "Ela mostra que ele não lê o chamado dos outros. Se alguém de fora do setor consegue alterar esse chamado, o anexo não diz."
            co_qualidade "Eu mando assim, com essa falta escrita embaixo."
        "A consulta e uma tentativa do [NOME_CO_DEV] de reabrir o 48214, que não é do setor dele.":
            $ co_anexo_pedido = "dois"
            show co_qualidade mesa_neutral at corp_mesa(1500, 190, 0.48)
            co_qualidade "Um tenta ler e o outro tenta mudar. Nos dois eu quero ver a recusa e o chamado igual, antes e depois."
            co_qualidade "Isso cobre duas operações. A trilha e os outros perfis têm ensaio próprio."
        "Pedir revisão. O protótipo ainda vai mudar.":
            $ co_anexo_pedido = "dois"
            show co_qualidade mesa_neutral at corp_mesa(1500, 190, 0.48)
            co_qualidade "Devolvido, com a falta anotada: ninguém tentou alterar o 48214 de fora do setor. Vamos rever a lista agora."
            $ advance_minutes(10)
            "{i}Em dez minutos, a lista tem dois ensaios: ler um chamado que é de outra pessoa e tentar reabri-lo de fora do setor.{/i}"
    co_qualidade "Eles rodam na semana de testes, e valem para a versão em que rodarem. Se a solução mudar depois, a gente repete."
    return

# Semana 7, depois dos ensaios de perfil na bancada.
label co_anexo_montar:
    if not co_anexo_pedido:
        return
    $ co_farol_iniciar()
    show co_qualidade neutral at corp_pos(1010, 0.64)
    $ corp_foco("co_qualidade", 1.12)
    co_qualidade "Agora o anexo de perfis. Vai para o comitê o que a bancada mostrou nesta versão."
    $ cam25_sai()

label co_anexo_montar_rever:
    window hide
    call screen av_documento_tela(co_anexo_documento(co_anexo_copiar()))
    window auto
    $ _co_situacao = co_anexo_situacao(co_anexo_copiar())
    menu (tipo="trabalho"):
        "O que vocês fazem com o anexo?"
        "Rodar os ensaios que faltam." if _co_situacao == "falta":
            $ co_anexo_ensaiar()
            jump co_anexo_montar_rever
        "Levar a regra para o servidor e rodar de novo." if _co_situacao == "falhou":
            $ co_farol_escolher_patch("atomico")
            $ co_anexo_ensaiar()
            jump co_anexo_montar_rever
        "Juntar a tentativa do [NOME_CO_DEV] de reabrir o 48214." if co_anexo_pedido == "consulta":
            $ co_anexo_pedido = "dois"
            jump co_anexo_montar_rever
        "Fechar o anexo assim.":
            pass
    $ co_anexo = co_anexo_copiar()
    $ corp_foco("co_qualidade", 1.12)
    if _co_situacao == "falhou":
        show co_qualidade serious at corp_pos(1010, 0.64)
        co_qualidade "Vai com a falha escrita. O comitê precisa saber que essa porta ainda abre."
    elif _co_situacao == "falta":
        show co_qualidade serious at corp_pos(1010, 0.64)
        co_qualidade "Vai sem o ensaio desta versão, e está escrito que falta."
    elif co_anexo_pedido == "consulta":
        co_qualidade "Vai só a consulta. Embaixo eu escrevi o que falta: provar que ninguém de fora do setor altera o chamado."
    else:
        co_qualidade "Duas recusas, e o 48214 igual antes e depois. O anexo está fechado."
    $ cam25_sai()
    return

# Semana 8, sábado, antes dos testes de fumaça.
label co_anexo_sabado:
    if not co_anexo:
        return
    show co_qualidade neutral at corp_pos(640, 0.68)
    with dissolve
    $ corp_foco("co_qualidade", 1.10)
    co_qualidade "Antes dos testes, o anexo de perfis. Quero todo mundo lembrando do que ele cobre."
    $ cam25_sai()
    window hide
    call screen av_documento_tela(co_anexo_documento(co_anexo))
    window auto
    if co_anexo_situacao(co_anexo) == "antigo":
        show co_qualidade serious at corp_pos(640, 0.68)
        co_qualidade "A solução mudou depois deste anexo. O papel continua valendo como registro. Para a versão de hoje, falta repetir."
        menu (tipo="trabalho"):
            "O que vocês fazem?"
            "Repetir os ensaios na cópia, agora.":
                $ co_anexo_ensaiar()
                $ co_anexo = co_anexo_copiar()
                $ advance_minutes(5)
                window hide
                call screen av_documento_tela(co_anexo_documento(co_anexo))
                window auto
                co_qualidade "Anotado, com a versão certa."
            "Seguir, com a falta anotada.":
                co_qualidade "Está escrito que falta, com o meu nome e o seu."
        show co_qualidade neutral at corp_pos(640, 0.68)
    $ corp_foco("co_qualidade", 1.14)
    co_qualidade "Agora olha o passo cinco. Por causa dos perfis, em que situação a gente interrompe a implantação?"
    $ cam25_sai()
    menu (tipo="trabalho"):
        "Quando vocês param?"
        "Se alguém de fora do setor conseguir alterar um chamado.":
            $ co_anexo_parada = "alterar"
            co_qualidade "Isso. Nesse caso o passo seis não acontece, e o Compasso fica desligado até segunda."
        "Se a consulta demorar mais do que no ensaio.":
            $ co_anexo_parada = "lento"
            co_qualidade "Lentidão a gente mede e registra. O que para tudo é um chamado alterado por quem não podia. Com isso, o Compasso fica desligado."
        "Só se o comitê mandar.":
            $ co_anexo_parada = "comite"
            co_qualidade "Às quatro da manhã o comitê está dormindo. Escreve aí: chamado alterado por quem não podia, a gente para."
    hide co_qualidade
    with dissolve
    return
