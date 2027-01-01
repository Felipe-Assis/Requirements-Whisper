# anexo_perfis.rpy
# O anexo de perfis da RFC: o que prova que uma pessoa não lê nem altera o chamado de outro setor.
# Semana 5 (co_15): o que entra. Semana 7 (co_17): os ensaios da bancada são anexados.
# Semana 8 (co_18): a equipe relê o anexo antes dos testes, e o Compasso só liga com as recusas verificadas.
# Nada aqui conta ponto. A prova do sábado não mexe na bancada: o que a pessoa testou fica como ela deixou.

# "consulta" (só o Edson lendo o 48214) ou "dois" (também o Kauã tentando reabrir). Vazio: não passou pela cena.
default co_anexo_pedido = ""
# Cópia do que foi anexado: {"revisao", "patch", "casos": {caso: evidência ou None}}.
default co_anexo = {}
# Quando interromper a implantação: "alterar", "lento" ou "comite".
default co_anexo_parada = ""
# No sábado a regra do servidor precisou entrar antes do passo seis.
default co_anexo_corrigido = False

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
        """"antigo" (a solução mudou depois), "falhou", "falta" ou "ok". Falha conhecida vem antes do que falta."""
        if anexo["revisao"] != store.co_farol_revisao or anexo["patch"] != store.co_farol_patch:
            return "antigo"
        if any(e and e["resultado"] != "passou" for e in anexo["casos"].values()):
            return "falhou"
        return "ok" if all(anexo["casos"].values()) else "falta"

    def co_anexo_ensaiar():
        for caso in co_anexo_lista():
            co_farol_ensaiar(caso)

    def co_anexo_provar(patch, casos=None):
        """O mesmo anexo, calculado agora com esta solução, sem gravar nada na bancada."""
        return {"revisao": store.co_farol_revisao, "patch": patch,
                "casos": {c: co_farol_provar_perfil(c, patch) for c in casos or CO_ANEXO_CASOS}}

    def co_anexo_caso_texto(caso, evidencia):
        if not evidencia:
            return _("Ainda não rodou nesta versão.")
        if evidencia["resultado"] == "passou":
            return _("Recusado. O chamado ficou igual, antes e depois.")
        if caso == "atendente_setor":
            return _("Passou direto. O 48214 foi reaberto por alguém de fora do setor.")
        return _("Passou direto. O 48214 apareceu inteiro para quem não é dono dele.")

    def co_anexo_documento(anexo, correcao=False):
        n = anexo["revisao"] + 1
        situacao = co_anexo_situacao(anexo)
        linhas = [(renpy.substitute(__(CO_ANEXO_CASOS[c])), __(co_anexo_caso_texto(c, e))) for c, e in anexo["casos"].items()]
        if "atendente_setor" not in anexo["casos"]:
            linhas.append((_("Sem ensaio"), _("Se alguém de outro setor consegue alterar o chamado.")))
        return {"id": "co_doc_anexo_perfis", "rota": "corporativo", "titulo": _("Compasso · Anexo de perfis da RFC"),
            "origem": _("Correção de sábado, antes de ligar") if correcao else __("Versão {n} da solução").format(n=n),
            "estado": _("Feito com o Compasso ainda desligado") if correcao else _("Vale só como registro: a solução mudou depois") if situacao == "antigo" else _("Feito na versão de agora"),
            "corpo": "“" + __(dict(CO_FAROL_PATCHES)[anexo["patch"]]) + "”", "linhas": linhas,
            "limite": _("O anexo cobre estas operações. A mudança inteira depende dos outros testes da RFC.")}

# Semana 5, na reunião sobre o comitê. A Ingrid está na ponta da mesa, sentada.
label co_anexo_comite:
    show co_qualidade mesa_thinking at corp_mesa(1500, 190, 0.48)
    with dissolve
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
            co_qualidade "Vou mandar assim e explicar embaixo o que a gente não testou."
        "A consulta e uma tentativa do [NOME_CO_DEV] de reabrir o 48214, que não é do setor dele.":
            $ co_anexo_pedido = "dois"
            show co_qualidade mesa_neutral at corp_mesa(1500, 190, 0.48)
            co_qualidade "Um tenta ler e o outro tenta mudar. Nos dois eu quero ver a recusa e o chamado igual, antes e depois."
            co_qualidade "Isso cobre duas operações. A trilha e os outros perfis têm ensaio próprio."
        "Pedir revisão. O protótipo ainda vai mudar.":
            $ co_anexo_pedido = "dois"
            show co_qualidade mesa_neutral at corp_mesa(1500, 190, 0.48)
            co_qualidade "Eu devolvo. Quem tentou reabrir o 48214 de outro setor?"
            $ advance_minutes(10)
            "{i}Em dez minutos, a lista tem dois ensaios: ler um chamado que é de outra pessoa e tentar reabri-lo de fora do setor.{/i}"
    co_qualidade "Na semana de testes a gente roda o que entrou na lista. Mudou a versão, roda de novo."
    return

# Semana 7, depois dos ensaios de perfil na bancada.
label co_anexo_montar:
    if not co_anexo_pedido:
        return
    $ co_farol_iniciar()
    show co_qualidade neutral at corp_pos(1010, 0.64)
    with dissolve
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
        "Levar a regra para o servidor e rodar de novo." if _co_situacao == "falhou":
            $ co_farol_escolher_patch("atomico")
            $ co_anexo_ensaiar()
            jump co_anexo_montar_rever
        "Rodar os ensaios que faltam." if not all(co_anexo_copiar()["casos"].values()):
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
        co_qualidade "Vou incluir a falha no anexo. O comitê precisa saber que o sistema ainda deixa fazer isso."
        if not all(co_anexo["casos"].values()):
            co_qualidade "O outro ensaio não rodou nesta versão. Isso também está escrito."
    elif _co_situacao == "falta":
        show co_qualidade serious at corp_pos(1010, 0.64)
        co_qualidade "Vou avisar no anexo que a gente ainda não fez o ensaio desta versão."
    elif co_anexo_pedido == "consulta":
        co_qualidade "Vai só a consulta. Embaixo eu escrevi o que falta: provar que ninguém de fora do setor altera o chamado."
    else:
        co_qualidade "Duas recusas, e o 48214 igual antes e depois. O anexo está fechado."
    $ cam25_sai()
    return

# Semana 8, sábado, antes dos testes de fumaça. O Compasso está no ar, desligado.
label co_anexo_sabado:
    if not co_anexo:
        return
    $ co_anexo_corrigido = False
    show co_qualidade neutral at corp_pos(640, 0.68)
    with dissolve
    $ corp_foco("co_qualidade", 1.10)
    co_qualidade "Antes do passo cinco, me mostra o que a gente testou."
    $ cam25_sai()
    window hide
    call screen av_documento_tela(co_anexo_documento(co_anexo))
    window auto
    $ _co_situacao = co_anexo_situacao(co_anexo)
    if _co_situacao in ("antigo", "falta"):
        show co_qualidade serious at corp_pos(640, 0.68)
        if _co_situacao == "antigo":
            co_qualidade "A solução mudou depois deste anexo. O papel continua valendo como registro. Para a versão de hoje, falta repetir."
        else:
            co_qualidade "Tem ensaio aqui que não rodou nesta versão."
        menu (tipo="trabalho"):
            "O que vocês fazem?"
            "Rodar os ensaios na cópia, agora.":
                $ co_anexo = co_anexo_provar(co_farol_patch, co_anexo["casos"])
                $ advance_minutes(5)
                window hide
                call screen av_documento_tela(co_anexo_documento(co_anexo))
                window auto
                $ _co_situacao = co_anexo_situacao(co_anexo)
                if _co_situacao == "ok":
                    co_qualidade "Anotado, com a versão certa."
            "Seguir, com a falta anotada.":
                co_qualidade "Está escrito que falta. Então esse é o primeiro teste do passo cinco, com o Compasso ainda desligado."
    if _co_situacao == "falhou":
        show co_qualidade serious at corp_pos(640, 0.68)
        $ corp_foco("co_qualidade", 1.14)
        $ _co_alterou = (co_anexo["casos"].get("atendente_setor") or {}).get("resultado") == "falhou"
        if _co_alterou:
            co_qualidade "Está escrito aqui: alguém de fora do setor reabriu o 48214."
        else:
            co_qualidade "Está escrito aqui: o [NOME_CO_SOLICITANTE] abriu o 48214, que não é dele."
        call co_anexo_corrigir from _co_anexo_corrigir_conhecida
    show co_qualidade neutral at corp_pos(640, 0.68)
    $ corp_foco("co_qualidade", 1.14)
    co_qualidade "Agora olha o passo cinco. Por causa dos perfis, em que situação a gente interrompe a implantação?"
    $ cam25_sai()
    menu (tipo="trabalho"):
        "Quando vocês param?"
        "Se alguém de fora do setor conseguir alterar um chamado.":
            $ co_anexo_parada = "alterar"
            co_qualidade "Isso. Nesse caso o passo seis espera, e o Compasso só liga depois que a recusa aparecer."
        "Se a consulta demorar mais do que no ensaio.":
            $ co_anexo_parada = "lento"
            co_qualidade "Lentidão a gente mede e registra. O que para tudo é um chamado alterado por quem não podia. Com isso, o Compasso fica desligado."
        "Se o chamado mudar, aviso o CAB e espero a resposta antes de parar.":
            $ co_anexo_parada = "comite"
            co_qualidade "Até o CAB responder, quantos chamados podem mudar? A gente para na primeira alteração indevida."
    # Quem seguiu com a falta anotada ainda não viu o que a solução escolhida deixa passar.
    if not co_anexo_corrigido and co_anexo_situacao(co_anexo_provar(co_farol_patch)) == "falhou":
        "{i}[NOME_CO_DEV] cola o endereço do 48214, que é de outro setor, e pede para reabrir. O chamado muda para Em atendimento.{/i}"
        show co_qualidade serious at corp_pos(640, 0.68)
        $ corp_foco("co_qualidade", 1.14)
        co_qualidade "Mudou. A gente para aqui."
        call co_anexo_corrigir from _co_anexo_corrigir_passo_cinco
    hide co_qualidade
    with dissolve
    return

# A versão que o CAB aprovou tem a regra no servidor (co_17). Aqui ela entra e a recusa é conferida.
label co_anexo_corrigir:
    $ co_anexo_corrigido = True
    show co_dev serious at corp_pos(1190, 0.54)
    with dissolve
    $ corp_foco("co_dev", 1.14)
    co_dev "Subiu com a regra só na tela. A do servidor tá testada desde a semana passada e tá na RFC. Vou pôr e rodar os dois de novo."
    $ cam25_sai()
    $ advance_minutes(5)
    window hide
    call screen av_documento_tela(co_anexo_documento(co_anexo_provar("atomico"), correcao=True))
    window auto
    show co_qualidade neutral at corp_pos(640, 0.68)
    with dissolve
    $ corp_foco("co_qualidade", 1.14)
    co_qualidade "Recusou nos dois, e o 48214 ficou igual. Este papel vai junto do outro, sem apagar nada."
    hide co_dev
    with dissolve
    $ cam25_sai()
    return
