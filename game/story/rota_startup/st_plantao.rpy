# J01: quarta da semana 8, depois do pico. A Bia está entre a primeira pessoa de cada dez que recebeu a
# exclusão nova. O defeito que ela encontra é o da versão que saiu: a A tira o gasto antes da resposta,
# a B não diz qual dos dois almoços vai embora. As três decisões valem, e nenhuma encerra nada.
default st_plantao = None
default st_plantao_uso = None

init python:
    ST_PLANTAO_DECISOES = {
        "desligar": _("Desligar o botão Excluir e avisar a Bia."),
        "corrigir": _("Corrigir no mesmo dia e repetir os testes."),
        "esperar": _("Esperar mais relatos, com o botão ligado para 1 em cada 10 pessoas."),
    }

    def st_plantao_iniciar():
        store.st_plantao = dict(versao=st_versao_bia() or st_candidata_efetiva(), decisao=None)
        store.st_plantao_uso = None

    def st_plantao_decidir(decisao):
        store.st_plantao = dict(st_plantao, decisao=decisao)
        store.st_plantao_uso = None
        if decisao == "desligar":
            store.st_granago_percentual = 0

    def st_plantao_aplicar(fase):
        """O que a decisão de quarta deixou na 1.0. Vale para o celular da Bia, o ícone e "O que mudou"."""
        decisao = (st_plantao or {}).get("decisao")
        if decisao == "desligar":
            fase.update(decidida=decisao, patch=None,
                        acoes=tuple(a for a in fase["acoes"] if a not in ("abrir", "cancelar", "confirmar", "desfazer")),
                        mudanca=_("O botão Excluir foi desligado depois da ligação da Bia. O resto da 1.0 continua no ar."),
                        pendencia=_("Ainda não dá para apagar um gasto."))
        elif decisao == "corrigir":
            # A pergunta usa o nome da linha: agora a hora separa um almoço do outro.
            nomes = {"AL-17": _("Almoço das 12h40"), "AL-18": _("Almoço das 12h41")}
            fase.update(decidida=decisao, patch="confirmar",
                        linhas=[dict(l, nome=nomes.get(l["id"], l["nome"])) for l in fase["linhas"]],
                        mudanca=_("Cancelar mantém o gasto, e a pergunta diz a hora de cada almoço."),
                        pendencia=_("Dois gastos iguais no mesmo minuto ainda ficam com o mesmo nome.") if st_granago_percentual == 100 else
                                  _("A Lorena ainda repete os passos da Bia nesta versão."))

    def st_plantao_fase(noite=False):
        versao = st_plantao["versao"]
        linhas = st_amostra_granago("bia")
        if noite and versao == "A":
            # O almoço que ela perdeu na fila não volta porque a equipe decidiu alguma coisa.
            linhas = [l for l in linhas if l["id"] != "AL-18"]
        fase = dict(linhas=linhas, versao=versao, ordem=("total", "lancamentos"), reenvio_unico=True,
                    acoes=("abrir", "cancelar", "confirmar", "desfazer"), patch="abrir" if versao == "A" else "confirmar")
        if noite:
            st_plantao_aplicar(fase)
        return fase

    def st_plantao_vista(noite=False):
        rotulo = _("Celular da Bia") if noite else _("Gastos da Bia · cópia")
        return st_vista_granago("st_plantao", st_plantao_fase(noite), rotulo, "frasco", st_plantao_operar, st_plantao_uso)

    def st_plantao_operar(uso, fase, acao, valor=None):
        repetindo = not st_plantao["decisao"]
        if repetindo and uso.get("viu"):
            # A prova fica parada na tela. Para tentar de novo, é preciso repor.
            return False
        alvo = uso["pendente"]
        inteira = [l["id"] for l in uso["linhas"]] == [l["id"] for l in fase["linhas"]]
        if app_st_operar(uso, fase, acao, valor):
            if acao == "abrir":
                uso["inteira"] = inteira
            elif acao == "cancelar" and repetindo:
                # O caminho dela, numa lista em que nada mais mudou: abrir o segundo almoço e desistir.
                uso["viu"] = alvo == "AL-18" and uso["inteira"]
                uso["outro"] = not uso["viu"]
            elif acao == "confirmar":
                uso["outro"] = True
            store.st_plantao_uso = uso
        return False

    def st_plantao_repor():
        store.st_plantao_uso = None

    def st_plantao_visto():
        uso = st_plantao_uso or {}
        if uso.get("viu"):
            if st_plantao["versao"] == "A":
                return __("Você viu o problema acontecer."), __("O gasto saiu da lista assim que a pergunta abriu, e cancelar não trouxe de volta. O total foi de R$ 100 para R$ 80.")
            return __("Você viu o problema acontecer."), __("Cancelar funciona: o almoço ficou. O que falta é dizer qual almoço, porque os dois aparecem iguais na pergunta.")
        if uso.get("outro"):
            return __("Não foi isso que a Bia fez."), __("Reponha os gastos, toque na lixeira do segundo almoço e cancele.")
        if uso.get("pendente"):
            return __("A pergunta abriu."), __("Olhe a lista e o total atrás dela. Depois faça o que a Bia fez: cancele.")
        return __("Ainda não aconteceu nada."), __("Use o celular ao lado como a Bia usou. É uma cópia: os gastos dela não mudam.")

    def st_plantao_documentos():
        if not st_plantao or not st_plantao["decisao"]:
            return []
        a = st_plantao["versao"] == "A"
        corpo = __("O que foi publicado\nVersão {v}, para 1 em cada 10 pessoas.\n\nO que a Bia encontrou\n{achou}\n\nO que você decidiu\n{decidiu}").format(
            v=st_plantao["versao"],
            achou=__("Cancelou a exclusão, e o gasto sumiu. O total foi de R$ 100,00 para R$ 80,00.") if a else __("Dois almoços iguais, e a pergunta não dizia qual seria apagado."),
            decidiu=__(ST_PLANTAO_DECISOES[st_plantao["decisao"]]))
        return [{"id": "st_doc_plantao", "titulo": _("Plantão da semana 8"), "origem": _("Quarta, depois do pico"),
                 "estado": _("Escrito a partir do que você fez"), "corpo": corpo}]

    ST_DOCUMENTOS.append(st_plantao_documentos)


label st_plantao_quarta:
    $ renpy.dynamic("rw_audio_activity")
    $ st_plantao_iniciar()
    $ time_at_least(12, 50)
    $ cam25_sai(0)
    show st_mobile sentado at st_lugar("lado")
    show st_techlead neutral at st_lugar("ponta")
    with dissolve
    call chamada_recebida_entrada("st_estudante") from _st_plantao_chamada
    pause 1.2
    show st_estudante portrait at retrato_remoto
    show screen chamada_recebida_aviso("st_estudante", atendida=True)
    with dissolve
    if st_plantao["versao"] == "A":
        st_estudante "(chamada) Oi! O botão de excluir chegou pra mim! Só que eu toquei, desisti, cancelei... e o almoço sumiu mesmo assim! O total caiu pra R$ 80."
    else:
        st_estudante "(chamada) Oi! O botão de excluir chegou pra mim! Ele me perguntou se eu quero apagar o almoço. Mas eu tenho dois almoços de R$ 20. Qual dos dois é?"
    hide screen chamada_recebida_aviso
    menu (tipo="conversa"):
        "O que você diz à Bia?"
        "Me conta passo a passo. Vou repetir aqui.":
            pass
        "Você fez certo em ligar. Quantas pessoas já têm isso, Davi?":
            st_estudante "(chamada) Fico aqui na linha, tá? Tô na fila do bandejão mesmo."
            hide st_estudante
            with dissolve
            $ rw_audio_activity = True
            window hide
            call screen st_plantao_alcance
            window auto
            $ rw_audio_activity = False
            show st_estudante portrait at retrato_remoto
            with dissolve
    st_estudante "(chamada) Toquei na lixeira do segundo almoço. Aí eu desisti e cancelei. Depois olhei a lista e o total."
    hide st_estudante
    with dissolve

label st_plantao_quarta.repetir:
    $ rw_audio_activity = True
    window hide
    call screen st_plantao_repetir
    window auto
    $ rw_audio_activity = False
    $ advance_minutes(20)

    # A conversa volta para a mesa, com os dois que podem mexer no aplicativo.
    show st_mobile sentado at st_lugar("lado")
    show st_techlead thinking at st_lugar("ponta")
    with dissolve
    if st_plantao["versao"] == "A":
        st_mobile "Pô, é a versão antiga. Ela tira da lista e só depois pergunta."
    else:
        st_mobile "Mano, o cancelar tá certinho. É a pergunta que não diz qual almoço."
    st_techlead "Nove em cada dez pessoas ainda não receberam o botão. Dá pra desligar, e dá pra trocar sem passar pela loja: as duas versões e o texto da pergunta já tão no servidor."
    menu (tipo="trabalho"):
        st_techlead "E agora?"
        "Desligar o botão Excluir hoje e avisar a Bia.":
            $ st_plantao_decidir("desligar")
            st_techlead "Pronto, desliguei. Agora ninguém mais corre o risco de perder um gasto assim. Só que, por enquanto, quem quiser apagar um gasto também não vai conseguir."
            st_mobile "Eu escrevo pra Bia. Sem \"instabilidade\", pode deixar."
            "{i}Chega a resposta da [NOME_ST_ESTUDANTE]. Ela quer mostrar como ficou a lista no celular dela. Vocês combinam de se encontrar à noite no ponto de ônibus.{/i}"
        "Corrigir hoje e repetir os mesmos testes.":
            $ st_plantao_decidir("corrigir")
            st_mobile "Bora! Eu troco e a Lorena repete os passos da Bia. Os mesmos, na mesma ordem."
            st_techlead "E segue em um pra dez até passar. Se passar tudo, amanhã cedo vai pra todo mundo."
            "{i}Você avisa à [NOME_ST_ESTUDANTE] que vai ter uma correção hoje. Ela quer testar no celular dela e combina de encontrar você à noite no ponto de ônibus.{/i}"
        "Esperar mais relatos antes de mexer.":
            $ st_plantao_decidir("esperar")
            st_techlead "É uma escolha. Com uma ligação só, a gente não sabe se é ela ou se é todo mundo."
            st_mobile "Eu fico de olho no suporte. Mas alguém avisa a Bia, né? Ela tá esperando na fila."
            "{i}Você avisa à [NOME_ST_ESTUDANTE] que o botão vai ficar ligado como está. Ela vai usar o caderno e mostrar a tela a você à noite, no ponto de ônibus.{/i}"
    hide st_mobile
    hide st_techlead
    with dissolve
    return


# Quarta à noite, no ponto: a Bia mostra o que mudou no celular dela.
label st_plantao_noite:
    if not st_plantao or not st_plantao["decisao"]:
        return
    $ renpy.dynamic("rw_audio_activity")
    $ time_at_least(19, 40)
    $ cam25_sai(0)
    play music music_streets_focused fadein 1.0
    scene bg ponto_noite
    show st_estudante neutral at planos_posicao(left_zoom)
    with (fade if im_animacoes_ligadas() else None)
    "{i}Sete e quarenta, no ponto de ônibus. A Bia chega com a mochila na frente e o celular já desbloqueado.{/i}"
    $ rw_audio_activity = True
    window hide
    call screen st_plantao_bia
    window auto
    $ rw_audio_activity = False
    if st_plantao["decisao"] == "corrigir":
        show st_estudante base_positive at planos_posicao(left_zoom)
        st_estudante "Amanhã eu subo naquele palco. Agora eu posso falar do botão de excluir também!"
    elif st_plantao["decisao"] == "desligar":
        st_estudante "Prefiro sem botão do que com botão que me assusta. Amanhã eu conto isso no palco, posso?"
    else:
        show st_estudante thinking at planos_posicao(left_zoom)
        st_estudante "Amanhã eu subo naquele palco. Se me perguntarem do botão, eu vou falar a verdade, tá?"
    call st_letra_ponto from _st_plantao_letra
    hide st_estudante
    with dissolve
    return


# Quinta cedo: só cresce o que foi corrigido e testado de novo.
label st_plantao_quinta:
    if not st_plantao or st_plantao["decisao"] != "corrigir":
        return
    $ cena_dia("quinta")
    $ set_time(9, 0)
    scene bg startup_coworking_chegada
    show st_qualidade neutral at st_lugar("entre")
    show st_techlead neutral at st_lugar("ponta")
    with (fade if im_animacoes_ligadas() else None)
    "{i}Quinta-feira, nove da manhã. Lorena chega com um celular em cada mão.{/i}"
    st_qualidade "Repeti os passos da Bia três vezes, nos dois. Cancelei, e ficou tudo no lugar. Confirmei, e saiu só o que eu pedi."
    $ st_granago_percentual = 100
    st_techlead "Agora sim, vai pra todo mundo! São nove da manhã e a equipe inteira tá acordada pra acompanhar. Depois daquela sexta eu aprendi!"
    hide st_qualidade
    hide st_techlead
    with dissolve
    return


init python:
    def st_plantao_fala_noite():
        uso = st_plantao_uso or {}
        decisao, a = st_plantao["decisao"], st_plantao["versao"] == "A"
        pendente, aviso = uso.get("pendente"), uso.get("aviso")
        alvo = (uso.get("alvo") or {}).get("id")
        if decisao == "desligar":
            if a:
                return _("O botão de excluir sumiu daqui. O almoço que foi embora era o repetido, por sorte. Vocês me avisam quando o botão voltar?")
            return _("O botão de excluir sumiu, mas os meus gastos estão certos. Vocês me avisam quando ele voltar?")
        if decisao == "esperar":
            if a:
                if pendente:
                    return _("Olha a lista atrás da pergunta. Eu nem respondi, e ele já saiu.")
                if aviso == "cancelar":
                    return _("Foi bem assim que eu perdi o outro. Esse eu lanço de novo, pode deixar.")
                return _("Continua igual por aqui, com um almoço a menos. Eu tô anotando no papel enquanto isso.")
            if pendente in ("AL-17", "AL-18"):
                return _("Viu? São dois almoços, e ele não diz qual é.")
            if aviso == "confirmar" and alvo in ("AL-17", "AL-18"):
                return _("E agora, foi o certo? Não dá pra saber! Toca em Desfazer.")
            return _("Continua igual por aqui. Pode testar. Eu tô anotando no papel enquanto isso.")
        if pendente:
            if a:
                return _("Abriu a pergunta, e o gasto continua na lista, tá vendo? Agora cancela.")
            if pendente in ("AL-17", "AL-18"):
                return _("Olha aí, agora ele diz qual almoço é! Cancela, pra você ver.")
            return _("Esse não é almoço, mas ele também diz direitinho qual é. Cancela.")
        if aviso == "cancelar":
            return _("Cancelou, e o gasto ficou. Brigada por terem mexido nisso hoje!")
        if aviso == "confirmar":
            if alvo == "AL-18":
                return _("Esse eu queria mesmo apagar, era o repetido. E o total bateu!")
            if alvo == "AL-17" and not a:
                return _("Esse era o das 12h40, o primeiro. O repetido é o outro! Toca em Desfazer.")
            return _("Opa, esse não era pra sair! Toca em Desfazer.")
        if aviso == "desfazer":
            return _("Voltou. Ufa!")
        if a:
            return _("Dessa vez eu cancelo, e o gasto fica. Testa aí: toca na lixeira e cancela.")
        return _("Agora ele diz qual almoço é, com a hora. Testa aí: toca na lixeira e cancela.")


# Opcional. Os números são os do lançamento: uma pessoa em cada dez, um relato.
screen st_plantao_alcance():
    modal True
    zorder 100
    $ tam = 34 if texto_maior_ativo() else 28
    use notebook_moldura(_("GranaGo"), APP_CORES["startup"]["cor"], sub=_("Lançamento da 1.0"), voltar_id="st_alcance_voltar"):
        vbox:
            pos (70, 50)
            xsize 1480
            spacing 30
            text (__("A versão {v} chegou a 1 em cada 10 pessoas").format(v=st_plantao["versao"])) style "doc_titulo" font gui.aparelho_text_font
            hbox:
                spacing 10
                for i in range(10):
                    add rw_placa("#5b3bc4" if i == 0 else "#d9d5e6") xysize (139, 64)
            text _("Quem ainda não recebeu continua como estava, sem o botão Excluir.") style "doc_texto" font gui.aparelho_text_font size tam
            frame:
                background Fixed(Solid("#ffffff"), Solid("#c98a00", xsize=8))
                padding (34, 24)
                xfill True
                vbox:
                    spacing 10
                    text _("Bia · agora há pouco") style "doc_secao" font gui.aparelho_text_font size tam
                    text (_("“Cancelei, e o almoço sumiu mesmo assim.”") if st_plantao["versao"] == "A" else _("“Tenho dois almoços iguais. Qual ele vai apagar?”")) style "doc_texto" font gui.aparelho_text_font size (tam + 2)
            text _("Nenhum outro relato até agora.") style "doc_meta" font gui.aparelho_text_font size tam
            textbutton _("Repetir o que a Bia fez") style "doc_botao" text_font gui.aparelho_text_font text_size tam id "st_alcance_repetir" default_focus True action Return(True)

screen st_plantao_repetir():
    modal True
    zorder 100
    on "show" action Function(renpy.retain_after_load)
    $ tam = 33 if texto_maior_ativo() else 28
    $ vista = st_plantao_vista()
    $ uso = vista["uso"]
    $ viu = bool(uso.get("viu"))
    $ titulo, texto = st_plantao_visto()
    frame:
        style "nb_painel"
        pos (40, 40)
        xysize (1160, 1000)
        vbox:
            spacing 22
            text _("O que a Bia contou") style "nb_titulo"
            for n, (passo, feito) in enumerate(((_("Tocou na lixeira do segundo almoço"), viu or uso["pendente"] == "AL-18"), (_("Desistiu e cancelou"), viu), (_("Olhou a lista e o total"), viu))):
                text (("✓ " if feito else "%d. " % (n + 1)) + __(passo)) style "nb_texto" size tam
            frame:
                style "nb_cartao"
                ysize (340 if texto_maior_ativo() else 270)
                background Fixed(Solid("#1f2730"), Solid("#8dd694" if viu else "#99ccff", xsize=8))
                vbox:
                    spacing 12
                    text titulo style "nb_texto" size (tam + 2) bold True id "st_plantao_titulo"
                    text texto style "nb_texto" size tam id "st_plantao_texto"
        if not viu:
            text _("O botão Decidir abre depois que você repetir os passos.") style "nb_dica" size (tam - 4) yalign 1.0 yoffset -96
        hbox:
            yalign 1.0
            spacing 24
            textbutton _("Repor os gastos") style "nb_botao" text_size tam id "st_plantao_repor" sensitive (not uso["pendente"]) action Function(ui_manter_tela, st_plantao_repor)
            textbutton _("Decidir o que fazer") style "nb_botao" text_size tam id "st_plantao_decidir" sensitive (viu and not uso["pendente"]) action Return(True)
    fixed:
        pos ST_APARELHO
        xysize (646, 1042)
        use celular_moldura(_("GranaGo"), APP_CORES["startup"]["cor"], sub=__(vista["lado"]["rotulo"]), fundo=APP_CORES["startup"]["papel"], voltar=(_("Cancelar") if uso["pendente"] else _("Repor")), voltar_acao=(app_toque(vista, app_st_operar, "cancelar") if uso["pendente"] else Function(ui_manter_tela, st_plantao_repor)), voltar_id="st_plantao_voltar", veu=False):
            use app_granago(vista, tam - 1)

screen st_plantao_bia():
    modal True
    zorder 100
    on "show" action Function(renpy.retain_after_load)
    $ tam = 32 if texto_maior_ativo() else 27
    $ vista = st_plantao_vista(True)
    $ pendente = vista["uso"]["pendente"]
    fixed:
        pos ST_APARELHO
        xysize (646, 1042)
        use celular_moldura(_("GranaGo"), APP_CORES["startup"]["cor"], sub=__(vista["lado"]["rotulo"]), fundo=APP_CORES["startup"]["papel"], voltar=(_("Cancelar") if pendente else _("Devolver")), voltar_acao=(app_toque(vista, app_st_operar, "cancelar") if pendente else Return()), voltar_id="st_plantao_bia_voltar", veu=False):
            use app_granago(vista, tam)
    use st_fala_ao_lado("st_estudante", st_plantao_fala_noite(), None if pendente else _("Devolver o celular"), Return(), "st_plantao_devolver")
