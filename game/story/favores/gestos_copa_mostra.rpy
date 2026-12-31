# Leva 3 · FAV: dois gestos com arte e texto que já existiam.
#
# Copa: na remarcação, as duas versões do aviso aparecem no celular de Renato lado a lado.
# "Ler em voz alta" marca até onde ele lê para dizer o horário novo; não grava nada. Os botões
# de formato continuam os mesmos e devolvem ("formato", valor) ao roteiro, como antes.
#
# Mostra: os três cartões ficam na mesa. Tocar num cartão o põe primeiro e os outros seguem na
# ordem já escrita para esse começo. Só "Confirmar esta ordem" devolve "problema", "tentativa"
# ou "resultado"; voltar devolve False. A tela usa a tag favor_folha e os ids da folha, para que
# testes e autopiloto continuem respondendo por ela.

init python:
    COPA_CELULAR_MOLDURA = "#22313a"
    COPA_CELULAR_TELA = "#e9eef0"
    COPA_CELULAR_TINTA = "#1d2a30"
    COPA_CELULAR_LIDO = "#c7852a"

    # (linhas da mensagem, índice da linha em que aparece o horário novo). {a} e {b} seguem a ordem da mesa.
    COPA_AVISO_VERSOES = {
        "comparacao_curta": ([
            _("Rodada 2 · v1: 14h / 14h30 → v2: {a} / {b}"),
            _("Motivo: manutenção. Campo confirmado por Tomás."),
            _("Responda que viu. Ciência não é presença."),
        ], 0),
        "contexto_resumo": ([
            _("A manutenção mudou a reserva."),
            _("Tomás confirmou outra janela; Renato está conferindo a ciência dos times."),
            _("Resumo · Rodada 2 · v1: 14h / 14h30 → v2: {a} / {b}"),
        ], 2),
    }
    COPA_AVISO_LEITURA = {
        "comparacao_curta": _("Renato diz o horário novo já na primeira linha."),
        "contexto_resumo": _("Renato lê o motivo inteiro antes de chegar ao horário novo, na última linha."),
    }

    def copa_aviso_linhas(formato):
        """As linhas do aviso com os dois horários da segunda rodada, na ordem que vai ser publicada."""
        a, b = [copa_hora(h) for h in copa_segunda_rodada()]
        return [__(linha).format(a=a, b=b) for linha in COPA_AVISO_VERSOES[formato][0]]

    MOSTRA_MESA = "#3b4a46"
    # Cada começo já tem consequência escrita; os outros dois cartões seguem esta ordem.
    MOSTRA_ORDENS = {
        "problema": ("problema", "tentativa", "resultado"),
        "tentativa": ("tentativa", "problema", "resultado"),
        "resultado": ("resultado", "problema", "tentativa"),
    }
    MOSTRA_CARTAO_ARTE = {"problema": "cartoes_mostra_petroleo", "tentativa": "cartoes_mostra_amarelo", "resultado": "cartoes_mostra_branco"}

transform copa_linha_lida(i):
    alpha 0.35
    pause 0.45 * i
    ease 0.25 alpha 1.0

transform mostra_cartao_chega(k):
    yoffset -18
    alpha 0.6
    ease 0.22 yoffset 0 alpha 1.0

# ---------------------------------------------------------------- Copa

screen copa_celular(formato, ler, t, escolhido=False):
    $ linhas, alvo = copa_aviso_linhas(formato), COPA_AVISO_VERSOES[formato][1]
    frame:
        background Solid(COPA_CELULAR_MOLDURA)
        padding (10, 10)
        xsize 500
        frame:
            background Solid(COPA_CELULAR_TELA)
            padding (16, 12)
            xfill True
            vbox:
                spacing 10
                # A escolha aparece em palavra no próprio celular; a versão pública só muda ao publicar.
                text (_("Renato · grupo dos times · formato escolhido") if escolhido else _("Renato · grupo dos times")) size int(18 * t) color COPA_CELULAR_TINTA bold True
                for i, linha in enumerate(linhas):
                    $ lida = ler and i <= alvo
                    hbox:
                        spacing 10
                        # A barra e a palavra marcam a leitura, não só a cor.
                        add Solid(COPA_CELULAR_LIDO if lida else "#00000000") xysize (6, int(30 * t))
                        vbox:
                            xsize 420
                            if ler and gestos_movimento() and lida:
                                text linha size int(20 * t) color COPA_CELULAR_TINTA bold True substitute False at copa_linha_lida(i)
                            else:
                                text linha size int(20 * t) color COPA_CELULAR_TINTA bold lida substitute False at Transform(alpha=(0.55 if ler and not lida else 1.0))
                            if ler and i == alvo:
                                text _("Renato para aqui: horário novo dito") size int(16 * t) color "#7a4c10" italic True

screen copa_aviso_celulares(formato_atual, tam):
    default ler = False
    $ t = tam / 28.0
    # Sem título próprio: o cabeçalho de cada celular já diz de onde vem a mensagem, e a
    # altura extra empurraria os botões de publicar para fora da primeira rolagem.
    hbox:
        spacing 24
        for formato in ("comparacao_curta", "contexto_resumo"):
            vbox:
                xsize 510
                spacing 8
                use copa_celular(formato, ler, t, formato_atual == formato)
                if ler:
                    text COPA_AVISO_LEITURA[formato] style "nb_documento_texto" size (tam - 4)
        vbox:
            xsize 500
            yalign 1.0
            spacing 10
            text _("Renato lê cada versão para quem está sem internet. É só um ensaio. Escolher o formato ainda não publica o aviso.") style "nb_documento_meta" size (tam - 4)
            textbutton (_("Parar a leitura") if ler else _("Ler em voz alta")):
                id "copa_ler_voz_alta"
                style "nb_botao"
                text_size tam
                xfill True
                alt _("Ensaio sem efeito: Renato lê cada versão para alguém sem internet e o celular marca até onde ele precisou ler para dizer o horário novo.")
                action ToggleLocalVariable("ler")
    hbox:
        spacing 24
        textbutton _("Antigo e novo lado a lado; motivo depois") style "nb_botao" text_size tam xsize 770 selected formato_atual == "comparacao_curta" action Return(("formato", "comparacao_curta"))
        textbutton _("Contexto primeiro; resumo dos horários no fim") style "nb_botao" text_size tam xsize 770 selected formato_atual == "contexto_resumo" action Return(("formato", "contexto_resumo"))

# ---------------------------------------------------------------- Mostra

screen mostra_mesa_cartoes(titulo, cartoes, opcoes=(), origem="", imagem=None):
    tag favor_folha
    modal True
    zorder 145
    default selecionada = None
    default mexidas = 0
    $ maior = texto_maior_ativo() or renpy.variant("small")
    $ tam = 32 if maior else 26
    $ t = 1.2 if maior else 1.0
    $ previas = {valor: (rotulo, previa) for valor, rotulo, previa in opcoes}
    $ indices = {valor: i for i, (valor, _r, _p) in enumerate(opcoes)}
    $ textos = dict(zip(("problema", "tentativa", "resultado"), cartoes))
    $ ordem = MOSTRA_ORDENS[selecionada or "problema"]
    key "game_menu" action Return(False)
    add Solid("#000000c0")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xysize (1760, 1000)
        padding (32, 24)
        vbox:
            spacing 12
            hbox:
                xfill True
                text titulo style "nb_titulo" substitute False
                text origem style "nb_dica" size (tam - 4) xalign 1.0 yalign 0.5 substitute False
            # Antes da escolha, a tela diz que são só três ordens e mostra quais.
            text _("Escolha por onde começar. O cartão tocado vai primeiro e os outros dois seguem numa ordem já combinada, então há três ordens possíveis:") style "nb_dica" size (tam - 4)
            hbox:
                spacing 40
                for k in ("problema", "tentativa", "resultado"):
                    text " → ".join(__(textos.get(c, (c, ""))[0]) for c in MOSTRA_ORDENS[k]) style "nb_dica" size (tam - 6) color "#d7dee0" xsize 540 substitute False
            frame:
                background Solid(MOSTRA_MESA)
                xfill True
                padding (24, 18)
                hbox:
                    spacing 28
                    xalign 0.5
                    for posicao, chave in enumerate(ordem):
                        $ cabecalho, corpo = textos.get(chave, ("", ""))
                        vbox:
                            xsize 500
                            spacing 6
                            # A ordem é uma sequência real; o número diz a posição sem depender da cor.
                            text (_("1º cartão") if posicao == 0 else _("2º cartão") if posicao == 1 else _("3º cartão")) size int(20 * t) color "#f2efe6" bold (posicao == 0)
                            button:
                                id ("favor_opcao_" + str(indices.get(chave, posicao)))
                                xfill True
                                padding (10, 10)
                                # Fundos escuros em todos os estados: o texto claro mantém contraste.
                                background Solid("#26323a")
                                hover_background Solid("#33525f")
                                selected_background Solid("#2b5a86")
                                selected_hover_background Solid("#346a9a")
                                selected selecionada == chave
                                alt (__(cabecalho) + ". " + __(corpo) + ". " + __("Começar por este cartão."))
                                action [SetScreenVariable("selecionada", chave), SetScreenVariable("mexidas", mexidas + 1)]
                                vbox:
                                    spacing 6
                                    if gestos_movimento() and selecionada:
                                        add gestos_imagem(MOSTRA_CARTAO_ARTE[chave], "objetos", (420, 280)) xalign 0.5 at mostra_cartao_chega(mexidas)
                                    else:
                                        add gestos_imagem(MOSTRA_CARTAO_ARTE[chave], "objetos", (420, 280)) xalign 0.5
                                    text cabecalho size int(22 * t) color "#ffffff" bold True substitute False
                                    text corpo size int(18 * t) color "#e6ecea" substitute False
            if selecionada:
                $ rotulo, previa = previas.get(selecionada, ("", ""))
                text rotulo style "nb_secao" size tam substitute False
                text previa style "nb_texto" size (tam - 2) substitute False
            else:
                text _("Nenhum começo escolhido. Os cartões estão na ordem em que Helena os deixou.") style "nb_texto" size (tam - 2)
            text _("Mexer nos cartões não grava nada. A ordem só muda quando você confirmar. Ao carregar um save, escolha novamente.") style "nb_dica" size (tam - 4)
            # Voltar à esquerda e confirmar à direita, como na Prova; cada saída com sua forma.
            hbox:
                xfill True
                textbutton _("Voltar à conversa"):
                    id "favor_voltar"
                    style "pal_acao_voltar"
                    text_size tam
                    action Return(False)
                hbox:
                    xalign 1.0
                    spacing 22
                    textbutton _("Desfazer"):
                        id "favor_desfazer"
                        style "pal_acao_secundaria"
                        text_size tam
                        sensitive selecionada is not None
                        selected False
                        action SetScreenVariable("selecionada", None)
                    textbutton _("Confirmar esta ordem"):
                        id "favor_confirmar"
                        style "pal_acao_primaria"
                        text_size tam
                        sensitive selecionada is not None
                        action Return(selecionada)
