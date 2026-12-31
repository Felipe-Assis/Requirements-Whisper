# J01: quarta da semana 8, depois do pico. A Bia está entre a primeira pessoa de cada dez que recebeu a
# exclusão nova. O defeito que ela encontra é o da versão que saiu: a A tira o gasto antes da resposta,
# a B não diz qual dos dois almoços vai embora. As três decisões valem, e nenhuma encerra nada.
default st_plantao = None
default st_plantao_uso = None

init python:
    ST_PLANTAO_DECISOES = {
        "desligar": _("Desligar o botão Excluir e avisar a Bia."),
        "corrigir": _("Corrigir no mesmo dia e repetir os testes."),
        "esperar": _("Esperar mais relatos. O problema continuou até o dia seguinte."),
    }

    def st_plantao_iniciar():
        store.st_plantao = dict(versao=st_versao_bia() or st_candidata_efetiva(), decisao=None)
        store.st_plantao_uso = None

    def st_plantao_decidir(decisao):
        store.st_plantao = dict(st_plantao, decisao=decisao)
        store.st_plantao_uso = None
        if decisao == "desligar":
            store.st_granago_percentual = 0

    def st_plantao_ampliar():
        """Quinta cedo. Só cresce o que foi corrigido e testado de novo."""
        if st_plantao and st_plantao["decisao"] == "corrigir":
            store.st_granago_percentual = 100

    def st_plantao_fase(noite=False):
        versao = st_plantao["versao"]
        decisao = st_plantao["decisao"] if noite else None
        linhas = st_amostra_granago("bia")
        if decisao == "corrigir":
            # A pergunta usa o nome da linha: agora a hora separa um almoço do outro.
            nomes = {"AL-17": _("Almoço das 12h40"), "AL-18": _("Almoço das 12h41")}
            linhas = [dict(l, nome=nomes.get(l["id"], l["nome"])) for l in linhas]
        excluir = () if decisao == "desligar" else ("abrir", "cancelar", "confirmar", "desfazer")
        return dict(linhas=linhas, versao=versao, ordem=("total", "lancamentos"), acoes=excluir, reenvio_unico=True,
                    patch="abrir" if versao == "A" and decisao != "corrigir" else "confirmar")

    def st_plantao_vista(noite=False):
        rotulo = _("Celular da Bia") if noite else _("Gastos da Bia · cópia")
        return st_vista_granago("st_plantao", st_plantao_fase(noite), rotulo, "frasco", st_plantao_operar, st_plantao_uso)

    def st_plantao_operar(uso, fase, acao, valor=None):
        alvo = uso["pendente"]
        if app_st_operar(uso, fase, acao, valor):
            if acao == "cancelar":
                # O caminho dela: abrir o segundo almoço e desistir.
                uso["viu"] = uso.get("viu") or (alvo == "AL-18" and not uso.get("mexeu"))
                uso["outro"] = not uso["viu"]
            elif acao == "confirmar":
                uso["mexeu"] = uso["outro"] = True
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
            return __("Não foi isso que a Bia fez."), __("Reponha os gastos, toque na lixeira do segundo almoço, o AL-18, e cancele.")
        if uso.get("pendente"):
            return __("A pergunta abriu."), __("Olhe a lista e o total atrás dela. Depois faça o que a Bia fez: cancele.")
        return __("Ainda não aconteceu nada."), __("Use o celular ao lado como a Bia usou. É uma cópia: os gastos dela não mudam.")

    def st_plantao_documentos():
        if not st_plantao or not st_plantao["decisao"]:
            return []
        a = st_plantao["versao"] == "A"
        corpo = __("O que foi publicado\nVersão {v}, para 1 em cada 10 pessoas.\n\nO que a Bia encontrou\n{achou}\n\nO que você decidiu\n{decidiu}\n\nDavi\n“{davi}”").format(
            v=st_plantao["versao"],
            achou=__("Cancelou a exclusão, e o gasto sumiu. O total foi de R$ 100,00 para R$ 80,00.") if a else __("Dois almoços iguais, e a pergunta não dizia qual seria apagado."),
            decidiu=__(ST_PLANTAO_DECISOES[st_plantao["decisao"]]),
            davi=__("Agora eu testo o cancelar antes do confirmar.") if a else __("Agora eu testo com dois gastos iguais."))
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
            st_estudante "(chamada) Toquei na lixeira do segundo almoço. Aí eu desisti e cancelei. Depois olhei a lista e o total."
        "Você fez certo em ligar. Quantas pessoas já têm isso, Davi?":
            st_estudante "(chamada) Fico aqui na linha, tá? Tô na fila do bandejão mesmo."
            hide st_estudante
            with dissolve
            $ rw_audio_activity = True
            window hide
            call screen st_plantao_alcance
            window auto
            $ rw_audio_activity = False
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
    st_techlead "Nove em cada dez pessoas ainda não receberam o botão. Dá pra desligar pela flag, e dá pra trocar sem passar pela loja: as duas versões e o texto da pergunta já tão no servidor."
    menu (tipo="trabalho"):
        st_techlead "E agora?"
        "Desligar o botão Excluir hoje e avisar a Bia.":
            $ st_plantao_decidir("desligar")
            st_techlead "Desliguei. Ninguém mais perde nada, e ninguém mais apaga nada também. Uma coisa paga a outra."
            st_mobile "Eu escrevo pra Bia. Sem \"instabilidade\", pode deixar."
        "Corrigir hoje e repetir os mesmos testes.":
            $ st_plantao_decidir("corrigir")
            st_mobile "Bora! Eu troco e a Lorena repete os passos da Bia. Os mesmos, na mesma ordem."
            st_techlead "E segue em um pra dez até passar. Se passar, à noite vai pra metade, e amanhã cedo pra todo mundo."
        "Esperar mais relatos antes de mexer.":
            $ st_plantao_decidir("esperar")
            st_techlead "É uma escolha. Com uma ligação só, a gente não sabe se é ela ou se é todo mundo."
            st_mobile "Eu fico de olho no suporte. Mas alguém avisa a Bia, né? Ela tá esperando na fila."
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


init python:
    def st_plantao_fala_noite():
        uso = st_plantao_uso or {}
        decisao, versao = st_plantao["decisao"], st_plantao["versao"]
        if decisao == "desligar":
            return _("O botão de excluir sumiu, mas os meus gastos estão certos. Vocês me avisam quando ele voltar?")
        if decisao == "esperar":
            return _("Continua igual por aqui. Pode testar. Eu tô anotando no papel enquanto isso.")
        if uso.get("pendente"):
            return _("Olha aí, agora ele diz qual almoço é! Cancela, pra você ver.")
        if uso.get("aviso") == "cancelar":
            return _("Cancelou e o almoço ficou. Brigada por terem mexido nisso hoje!")
        if uso.get("aviso") == "confirmar":
            return _("Esse eu queria mesmo apagar, era o repetido. E o total bateu!")
        if versao == "B":
            return _("Agora ele diz qual almoço é, com a hora e o número. Testa aí: toca na lixeira e cancela.")
        return _("Agora eu cancelo e o almoço fica. Testa aí: toca na lixeira e cancela.")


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
            text (__("A versão {v} chegou a 1 em cada 10 pessoas").format(v=st_plantao["versao"])) style "doc_titulo"
            hbox:
                spacing 10
                for i in range(10):
                    add rw_placa("#5b3bc4" if i == 0 else "#d9d5e6") xysize (139, 64)
            text _("Quem ainda não recebeu continua como estava, sem o botão Excluir.") style "doc_texto" size tam
            frame:
                background Fixed(Solid("#ffffff"), Solid("#c98a00", xsize=8))
                padding (34, 24)
                xfill True
                vbox:
                    spacing 10
                    text _("Bia · agora há pouco") style "doc_secao" size tam
                    text (_("“Cancelei, e o almoço sumiu mesmo assim.”") if st_plantao["versao"] == "A" else _("“Tenho dois almoços iguais. Qual ele vai apagar?”")) style "doc_texto" size (tam + 2)
            text _("Nenhum outro relato até agora.") style "doc_meta" size tam
            textbutton _("Repetir o que a Bia fez") style "doc_botao" text_size tam id "st_alcance_repetir" default_focus True action Return(True)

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
            for n, (passo, feito) in enumerate(((_("Tocou na lixeira do segundo almoço, o AL-18"), viu or uso["pendente"] == "AL-18"), (_("Desistiu e cancelou"), viu), (_("Olhou a lista e o total"), viu))):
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
