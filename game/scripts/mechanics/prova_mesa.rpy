# Questão 1 da Prova como mesa de trabalho. A pessoa mexe no caso (retira um
# guarda-chuva, atualiza a ficha, confere o que o balcão mostra) e a mesa vira
# uma das três respostas de sempre: registro_verificacao, registro ou aparencia.
# As respostas escritas continuam como alternativa, com os mesmos ids, e só
# "Usar como resposta" entrega. O estado da mesa é de tela: voltar no tempo ou
# carregar um save reabre o suporte com quatro.

init python:
    PROVA_MESA_TOTAL = 4

    def prova_mesa_chave(suporte, ficha, conferida, destaque):
        """Resposta que a mesa representa agora; None quando ainda não cabe em nenhuma."""
        if suporte < PROVA_MESA_TOTAL and ficha == suporte:
            return "registro_verificacao" if conferida == (suporte, ficha) else "registro"
        if destaque and ficha == PROVA_MESA_TOTAL:
            return "aparencia"
        return None

    def prova_mesa_resumo(suporte, ficha, conferida, destaque):
        """Linha do rascunho: o que foi feito, em palavras, sem avaliar."""
        if suporte == PROVA_MESA_TOTAL and ficha == PROVA_MESA_TOTAL and conferida is None and not destaque:
            return _("Nada mudou na mesa ainda.")
        partes = []
        if suporte < PROVA_MESA_TOTAL:
            partes.append(_("Retirada feita."))
        partes.append(_("Suporte: %d. Ficha: %d.") % (suporte, ficha))
        if conferida == (suporte, ficha):
            if suporte == ficha:
                partes.append(_("Comparação feita: conferem."))
            else:
                partes.append(_("Comparação feita: a ficha ainda anuncia %d.") % ficha)
        if destaque:
            partes.append(_("Título destacado."))
        return " ".join(partes)

    def prova_mesa_movimento():
        return _preferences.transitions != 0 and persistent.vida_movimento

# O guarda-chuva retirado sobe e some; com movimento reduzido a vaga só aparece vazia.
transform prova_mesa_sai:
    alpha 1.0 yoffset 0
    easein 0.2 alpha 0.0 yoffset -70

style prova_mesa_vaga is frame:
    background pal_caixa(PAL["papel_coluna"], PAL["borda_papel"], 2)

screen prova_mesa_guarda_chuva(x):
    # Cabo em gancho e tecido fechado; formas nativas, sem arte nova.
    add Solid(PAL["grafite"], xysize=(5, 24)) pos (x + 12, 48)
    add Solid(PAL["grafite"], xysize=(16, 5)) pos (x + 12, 48)
    add Solid(PAL["grafite"], xysize=(5, 12)) pos (x + 23, 48)
    add Solid(PAL["petroleo_acao"], xysize=(26, 140)) pos (x + 2, 72)
    add Solid(PAL["petroleo"], xysize=(4, 140)) pos (x + 13, 72)

# Esquerda: caso e mesa (suporte, ficha na folha em branco, consulta do balcão) rolam;
# os gestos ficam fixos embaixo. Direita: rascunho fixo no topo, orientação e respostas escritas,
# na mesma posição da folha de sempre.
screen prova_mesa(titulo, cartoes, opcoes=(), origem="", imagem=None, solucao="", orientacao=""):
    default selecionada = None
    default orientada = False
    default mesa_suporte = PROVA_MESA_TOTAL
    default mesa_ficha = PROVA_MESA_TOTAL
    default mesa_conferida = None
    default mesa_destaque = False
    default mesa_aviso = _("Faça no caso o que você escreveria. Nada é entregue até você usar a resposta.")
    $ tam = 34 if texto_maior_ativo() else 28
    $ larg_doc = 960 - 82 - 30
    $ larg_opc = 700 - 40 - 30
    $ larg_gesto = (larg_doc - 14) // 2
    $ total = PROVA_MESA_TOTAL
    $ leitura_atual = mesa_conferida == (mesa_suporte, mesa_ficha)
    $ movimento = prova_mesa_movimento()
    key "game_menu" action Return(False)
    add Solid("#000000c0")
    frame:
        style "prova_painel"
        align (0.5, 0.5)
        xysize (1760, 1000)
        vbox:
            spacing 18
            text titulo style "prova_titulo" substitute False
            text origem style "prova_dica" substitute False
            hbox:
                spacing 28
                frame:
                    style "prova_coluna_doc"
                    xysize (960, 730)
                    side "c b":
                      spacing 10
                      viewport:
                          id "favor_folha_documento"
                          style_prefix "prova"
                          mousewheel True
                          draggable True
                          arrowkeys True
                          pagekeys True
                          scrollbars "vertical"
                          vscrollbar_keyboard_focus True
                          vbox:
                              xsize larg_doc
                              spacing 16
                              if orientada:
                                  frame:
                                      style "prova_anotacao"
                                      vbox:
                                          spacing 12
                                          text _("Orientação de Helena · compare antes de escolher") style "prova_documento_titulo" size tam color PAL["caneta_verde"]
                                          text orientacao style "prova_documento_texto" size tam substitute False
                                          text _("A próxima pessoa lê a ficha, não o suporte. A orientação não mexe na mesa nem escolhe por você.") style "prova_documento_meta" size (tam - 2)
                              for cabecalho, corpo in cartoes:
                                  frame:
                                      style "prova_documento"
                                      vbox:
                                          spacing 8
                                          text cabecalho style "prova_documento_titulo" size (tam + 2) substitute False
                                          text corpo style "prova_documento_texto" size tam substitute False
                              hbox:
                                  spacing 20
                                  fixed:
                                      xysize (230, 280)
                                      text _("Suporte") style "prova_documento_titulo" size (tam - 6) pos (0, 0)
                                      for vaga in range(total):
                                          $ vx = 21 + vaga * 50
                                          frame:
                                              style "prova_mesa_vaga"
                                              pos (vx - 4, 40)
                                              xysize (38, 178)
                                          if vaga < mesa_suporte:
                                              use prova_mesa_guarda_chuva(vx)
                                          elif movimento:
                                              fixed:
                                                  at prova_mesa_sai
                                                  use prova_mesa_guarda_chuva(vx)
                                      add Solid(PAL["grafite"], xysize=(220, 12)) pos (5, 212)
                                      text (_("No suporte: %d") % mesa_suporte) id "prova_mesa_suporte" style "prova_documento_texto" size (tam - 4) bold True pos (0, 236)
                                  # A folha em branco da prova serve de ficha do registro.
                                  fixed:
                                      xysize (198, 280)
                                      if imagem and renpy.loadable(imagem):
                                          add Transform(imagem, xysize=(198, 280), fit="contain")
                                      else:
                                          add Solid(PAL["cartao"], xysize=(198, 280))
                                      text _("Ficha") style "prova_documento_meta" size 18 pos (30, 2)
                                      text _("Guarda-chuvas") style "prova_documento_titulo" size 18 pos (26, 42) color ("#8f3a2c" if mesa_destaque else PAL["tinta"]) underline mesa_destaque
                                      text _("Disponíveis") style "prova_documento_texto" size 22 pos (30, 82)
                                      if mesa_ficha == total:
                                          text str(mesa_ficha) id "prova_mesa_ficha" style "prova_documento_titulo" size 64 pos (30, 110)
                                      else:
                                          # O número antigo fica anotado ao lado, como numa ficha corrigida a lápis.
                                          text str(mesa_ficha) id "prova_mesa_ficha" style "prova_documento_titulo" size 64 pos (30, 110) color PAL["grafite"]
                                          text (_("era %d") % total) style "prova_documento_meta" size 20 pos (90, 150)
                                      if mesa_destaque:
                                          text _("título destacado") style "prova_documento_meta" size 16 pos (30, 200)
                                  frame:
                                      xsize (larg_doc - 230 - 198 - 40)
                                      yminimum 280
                                      padding (18, 14)
                                      background pal_caixa(PAL["cartao"], (PAL["caneta_verde"] if leitura_atual and mesa_suporte == mesa_ficha else PAL["borda_papel"]), (4 if leitura_atual else 2))
                                      vbox:
                                          spacing 8
                                          text _("Consulta do balcão") style "prova_documento_titulo" size (tam - 4)
                                          text _("O que a próxima pessoa lê") style "prova_documento_meta" size (tam - 8)
                                          if mesa_conferida is None:
                                              text _("Ainda não conferido.") id "prova_mesa_balcao" style "prova_documento_texto" size (tam - 2)
                                          else:
                                              $ s_lida, f_lida = mesa_conferida
                                              text (_("Ficha: %d disponíveis · suporte: %d") % (f_lida, s_lida)) style "prova_documento_texto" size (tam - 4)
                                              if s_lida == f_lida:
                                                  text _("Conferem.") id "prova_mesa_balcao" style "prova_documento_titulo" size tam color PAL["caneta_verde"]
                                              else:
                                                  text (_("Não conferem: a ficha anuncia %d.") % f_lida) id "prova_mesa_balcao" style "prova_documento_titulo" size (tam - 2)
                                              if not leitura_atual:
                                                  text _("Leitura de antes da última mudança. Confira de novo.") style "prova_documento_meta" size (tam - 8)
                      vbox:
                        spacing 10
                        # Gestos fora da rolagem: com texto maior a mesa rola, e
                        # retirar/atualizar/conferir continuam à mão.
                        grid 2 2:
                            spacing 14
                            textbutton (_("Retirar um guarda-chuva") if mesa_suporte == total else _("Retirada feita")):
                                id "prova_mesa_retirar"
                                style "prova_opcao"
                                xsize larg_gesto
                                selected False
                                text_size tam
                                sensitive mesa_suporte == total
                                action [SetLocalVariable("mesa_suporte", total - 1),
                                        SetLocalVariable("selecionada", prova_mesa_chave(total - 1, mesa_ficha, mesa_conferida, mesa_destaque)),
                                        SetLocalVariable("mesa_aviso", _("Uma pessoa levou um guarda-chuva. O suporte tem três; a ficha ainda não mudou."))]
                            textbutton _("Atualizar a ficha"):
                                id "prova_mesa_registrar"
                                style "prova_opcao"
                                xsize larg_gesto
                                selected False
                                text_size tam
                                alt (_("Atualizar a ficha. Ela mostra %d disponíveis.") % mesa_ficha)
                                if mesa_ficha == mesa_suporte:
                                    action SetLocalVariable("mesa_aviso", (_("Ninguém retirou ainda. A ficha continua %d.") % mesa_ficha) if mesa_suporte == total else (_("A ficha já mostra %d.") % mesa_ficha))
                                else:
                                    action [SetLocalVariable("mesa_ficha", mesa_suporte),
                                            SetLocalVariable("selecionada", prova_mesa_chave(mesa_suporte, mesa_suporte, mesa_conferida, mesa_destaque)),
                                            SetLocalVariable("mesa_aviso", _("Você anotou a retirada. A ficha passa a mostrar %d.") % mesa_suporte)]
                            textbutton _("Conferir no balcão"):
                                id "prova_mesa_conferir"
                                style "prova_opcao"
                                xsize larg_gesto
                                selected False
                                text_size tam
                                alt _("Conferir no balcão: ler a ficha como a próxima pessoa e comparar com o suporte.")
                                action [SetLocalVariable("mesa_conferida", (mesa_suporte, mesa_ficha)),
                                        SetLocalVariable("selecionada", prova_mesa_chave(mesa_suporte, mesa_ficha, (mesa_suporte, mesa_ficha), mesa_destaque)),
                                        SetLocalVariable("mesa_aviso", _("Você leu a ficha como a próxima pessoa leria e comparou com o suporte."))]
                            textbutton (_("Voltar a cor do título") if mesa_destaque else _("Mudar a cor do título")):
                                id "prova_mesa_titulo"
                                style "prova_opcao"
                                xsize larg_gesto
                                selected False
                                text_size tam
                                action [SetLocalVariable("mesa_destaque", not mesa_destaque),
                                        SetLocalVariable("selecionada", prova_mesa_chave(mesa_suporte, mesa_ficha, mesa_conferida, not mesa_destaque)),
                                        SetLocalVariable("mesa_aviso", _("O título ficou mais visível. O número da ficha não mudou.") if not mesa_destaque else _("O título voltou à cor original."))]
                frame:
                    style "prova_coluna_opcoes"
                    xysize (700, 730)
                    # O retorno do último gesto fica fixo no topo desta coluna, à vista
                    # dos gestos; só as respostas escritas rolam.
                    side "t c":
                      spacing 12
                      frame:
                        style "prova_rascunho"
                        xfill True
                        vbox:
                            spacing 4
                            text _("Rascunho na mesa · último gesto") style "prova_documento_meta" size (tam - 8)
                            text mesa_aviso id "prova_mesa_aviso" style "prova_documento_texto" size (tam - 6)
                            text prova_mesa_resumo(mesa_suporte, mesa_ficha, mesa_conferida, mesa_destaque) id "prova_mesa_rascunho" style "prova_documento_texto" size (tam - 6) bold True
                            if selecionada is not None:
                                for valor, titulo_opcao, previa in opcoes:
                                    if valor == selecionada:
                                        text (__("Sua resposta, ainda não confirmada: ") + __(previa)) id "favor_previa" style "prova_documento_texto" size (tam - 6) color PAL["caneta_verde"] substitute False
                            else:
                                text _("Ainda não há resposta para usar. Continue na mesa ou escolha uma resposta escrita.") style "prova_documento_meta" size (tam - 8)
                      viewport:
                          id "favor_folha_opcoes"
                          style_prefix "prova"
                          mousewheel True
                          draggable True
                          arrowkeys True
                          pagekeys True
                          scrollbars "vertical"
                          vscrollbar_keyboard_focus True
                          vbox:
                              xsize larg_opc
                              spacing 18
                              if solucao:
                                  textbutton _("Ver uma orientação"):
                                      id "prova_resolver"
                                      style "prova_ajuda"
                                      xfill True
                                      text_size tam
                                      alt _("Explica o critério, sem mexer na mesa nem escolher por você.")
                                      action SetLocalVariable("orientada", True)
                              text _("Prefere responder por escrito?") style "prova_documento_titulo" size (tam - 2)
                              for indice, (valor, titulo_opcao, previa) in enumerate(opcoes):
                                  $ recomendada = orientada and valor == solucao
                                  $ rotulo = (_("Solução possível · %s") % titulo_opcao) if recomendada else titulo_opcao
                                  $ marcada = selecionada == valor
                                  textbutton rotulo:
                                      id ("favor_opcao_" + str(indice))
                                      style "prova_opcao"
                                      xfill True
                                      text_size tam
                                      text_bold (recomendada or marcada)
                                      text_idle_color (PAL["caneta_verde"] if recomendada else PAL["tinta"])
                                      selected marcada
                                      alt ((rotulo + __(" · marcada, ainda não confirmada")) if marcada else rotulo)
                                      action SetLocalVariable("selecionada", valor)
                              text _("A mesa e as respostas escritas marcam a mesma resposta. Ao carregar um save, a mesa recomeça.") style "prova_opcoes_dica" size (tam - 2)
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
                    textbutton _("Recomeçar o caso"):
                        id "prova_mesa_recomecar"
                        style "pal_acao_secundaria"
                        text_size tam
                        action [SetLocalVariable("mesa_suporte", total), SetLocalVariable("mesa_ficha", total),
                                SetLocalVariable("mesa_conferida", None), SetLocalVariable("mesa_destaque", False),
                                SetLocalVariable("selecionada", None),
                                SetLocalVariable("mesa_aviso", _("O suporte voltou a quatro e a ficha também."))]
                    textbutton _("Desfazer seleção"):
                        id "favor_desfazer"
                        style "pal_acao_secundaria"
                        text_size tam
                        sensitive selecionada is not None
                        action SetLocalVariable("selecionada", None)
                    textbutton _("Usar como resposta"):
                        id "favor_confirmar"
                        style "pal_acao_primaria"
                        text_size tam
                        sensitive selecionada is not None
                        action Return(selecionada)
