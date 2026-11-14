# Website ficcional; os botões retornam ações ao roteiro, sem escrita na previsão da screen.
screen copa_site(etapa="consulta", aba_inicial="Inscrições", em_cena=True):
    modal True
    zorder 145
    default aba = aba_inicial
    default caso = "cinco"
    default time_teste = "A"
    default quantidade = 5
    default canal = "digital"
    default duplicado = False
    $ site = copa_estado()
    $ tam = 34 if texto_maior_ativo() else 28
    key "game_menu" action (Return(("guardar", aba)) if em_cena else Hide("copa_site"))
    add Solid("#000000c0")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xysize (1760, 1000)
        padding (32, 26)
        vbox:
            spacing 16
            text _("Copa do Aterro") style "nb_titulo"
            text _("Quatro times · três rodadas · organização comunitária") style "nb_dica"
            hbox:
                spacing 20
                for titulo in ("Inscrições", "Jogos", "Avisos"):
                    textbutton _(titulo):
                        id ("copa_aba_" + titulo)
                        style "nb_botao"
                        text_size tam
                        selected aba == titulo
                        action SetScreenVariable("aba", titulo)
                textbutton _("Regulamento") style "nb_botao" text_size tam action (Return(("regulamento", aba)) if em_cena else SetScreenVariable("aba", "Regulamento"))
            viewport:
                id "copa_conteudo"
                style_prefix "nb"
                xsize 1660
                ysize 660
                mousewheel True
                draggable True
                arrowkeys True
                pagekeys True
                scrollbars "vertical"
                vscrollbar_keyboard_focus True
                frame:
                    style "nb_documento"
                    padding (20, 18)
                    vbox:
                        xsize 1590
                        spacing 18
                        if aba == "Regulamento":
                            text COPA_REGULAMENTO style "nb_documento_texto" size tam substitute False
                        elif aba == "Inscrições":
                            text _("Bancada de teste · nenhum pedido de pessoa real") style "nb_documento_titulo" size tam
                            text _("Enviar pedido → recebido → conferência por Danilo → confirmado ou espera. Pendência não ocupa vaga.") style "nb_documento_texto" size tam
                            $ politica = (_("ordem dos pedidos completos, por qualquer canal") if site["politica"] == "ordem_completos" else _("janela de recebimento e sorteio documentado") if site["politica"] == "janela_sorteio" else _("a combinar"))
                            text _("Política escolhida: [politica]") style "nb_documento_texto" size tam
                            if etapa == "conferir":
                                text _("Pedido de demonstração · todos os identificadores abaixo são inventados") style "nb_documento_titulo" size tam
                                hbox:
                                    spacing 12
                                    for tid in "ABCDE":
                                        textbutton COPA_TIMES[tid] style "nb_botao" text_size tam selected time_teste == tid action SetScreenVariable("time_teste", tid)
                                text _("Quantidade de adultos no elenco") style "nb_documento_texto" size tam
                                hbox:
                                    spacing 12
                                    for n in range(4, 10):
                                        textbutton str(n) style "nb_botao" text_size tam selected quantidade == n action SetScreenVariable("quantidade", n)
                                hbox:
                                    spacing 18
                                    textbutton _("Digital") style "nb_botao" text_size tam selected canal == "digital" action SetScreenVariable("canal", "digital")
                                    textbutton _("Presencial · Danilo registra") style "nb_botao" text_size tam selected canal == "presencial" action SetScreenVariable("canal", "presencial")
                                textbutton (_("Pessoa repetida: sim") if duplicado else _("Pessoa repetida: não")) style "nb_botao" text_size tam action ToggleScreenVariable("duplicado")
                                textbutton _("Enviar pedido de teste") id "copa_enviar_pedido" style "nb_botao" text_size tam action Return(("pedido", (time_teste, quantidade, canal, duplicado)))
                                textbutton _("Conferir pedido com Danilo") style "nb_botao" text_size tam action Return(("conferir_pedido", time_teste))
                                textbutton _("Danilo confirma a vaga de teste") style "nb_botao" text_size tam action Return(("confirmar_pedido", time_teste))
                                if site["politica"] == "janela_sorteio":
                                    textbutton _("Simular fechamento da janela e sorteio documentado") style "nb_botao" text_size tam action Return(("sorteio", aba))
                                    text _("Exemplo com cinco pedidos validados: ordem do sorteio de teste B, D, A, C, E. Não é sorteio de participantes reais.") style "nb_documento_meta" size tam
                            for tid, pedido in site["pedidos"].items():
                                text (__(COPA_TIMES[tid]) + " · " + pedido["estado"] + " · " + pedido["comprovante"]) style "nb_documento_titulo" size tam substitute False
                                text (_("{n} adultos · canal {c} · conferência: Danilo").format(n=len(pedido["elenco"]), c=pedido["canal"])) style "nb_documento_texto" size tam
                                if pedido["erros"]:
                                    text (_("Corrigir: ") + ", ".join(pedido["erros"])) style "nb_documento_texto" size tam
                            if etapa == "conferir":
                                text _("Casos rápidos · exemplos já preparados") style "nb_documento_titulo" size tam
                                for cid, descricao in COPA_CASOS.items():
                                    if cid not in ("saldo", "igualdade"):
                                        textbutton descricao:
                                            id ("copa_caso_" + cid)
                                            style "nb_botao"
                                            text_size tam
                                            selected caso == cid
                                            action SetScreenVariable("caso", cid)
                                textbutton _("Executar este caso"):
                                    id "copa_executar"
                                    style "nb_botao"
                                    text_size tam
                                    action Return(("teste", caso))
                                textbutton _("Pedir que Danilo confira comigo") style "nb_botao" text_size tam action Return(("ajuda", aba))
                            for cid, resultado in site["casos"].items():
                                if cid not in ("saldo", "igualdade"):
                                    text COPA_CASOS[cid] style "nb_documento_titulo" size tam substitute False
                                    text resultado["resultado"] style "nb_documento_texto" size tam substitute False
                                    text (_("Conferência: ") + resultado["autor"]) style "nb_documento_meta" size (tam - 2) substitute False
                            if not site["casos"]:
                                text _("Nenhum caso executado ainda. Você pode conferir ou pedir ajuda; olhar a página não registra teste.") style "nb_documento_texto" size tam
                        elif aba == "Jogos":
                            text _("Reserva: 14h–15h · jogo de 20 min + 10 min de troca") style "nb_documento_titulo" size tam
                            if etapa == "conferir":
                                text _("Dados de teste · R1: Amendoeiras × Maré Alta às 14h") style "nb_documento_texto" size tam
                                $ horario = "%02d:%02d" % divmod(site["segundo_horario"], 60)
                                text _("Trilhos × Palmeiras: [horario]") style "nb_documento_texto" size tam
                                for h, texto in ((840, _("14h · reproduzir colisão")), (870, _("14h30 · conferir reserva com Tomás")), (900, _("15h · propor fora da reserva"))):
                                    textbutton texto style "nb_botao" text_size tam action Return(("horario", h))
                                textbutton _("Só trocar a ordem dos times") style "nb_botao" text_size tam action Return(("trocar", aba))
                                $ erros = copa_validar_horarios(site["segundo_horario"])
                                if "sobreposicao" in erros:
                                    text _("Conflito: duas partidas usam o mesmo campo ao mesmo tempo. A troca de ordem não cria outro campo.") style "nb_documento_texto" size tam
                                if "reserva" in erros:
                                    text _("Pendente: 15h está fora da reserva. Não publicar como disponibilidade confirmada.") style "nb_documento_texto" size tam
                                if not erros:
                                    text _("Sem sobreposição; segunda entrada às 14h30, dentro da reserva.") style "nb_documento_texto" size tam
                                for cid in ("saldo", "igualdade"):
                                    textbutton COPA_CASOS[cid] style "nb_botao" text_size tam action Return(("teste", cid))
                            for cid in ("saldo", "igualdade"):
                                if cid in site["casos"]:
                                    text site["casos"][cid]["resultado"] style "nb_documento_texto" size tam substitute False
                            text _("Tabela publicada" if site["publica"] else "Prévia · inscrições ainda em preparação") style "nb_documento_titulo" size tam
                            for jogo in copa_jogos((site["externa"]["versao"] if site["externa"] else site["publica"]) or 1):
                                $ linha = _("R{r} · sábado da semana {s} · {a} × {b} · {h}").format(r=jogo["rodada"], s=jogo["semana"], a=__(COPA_TIMES[jogo["times"][0]]), b=__(COPA_TIMES[jogo["times"][1]]), h="%02d:%02d" % divmod(jogo["inicio"], 60))
                                text linha style "nb_documento_texto" size tam substitute False
                            text _("Sem placares registrados. Dados de teste não decidem o campeão.") style "nb_documento_meta" size tam
                        else:
                            $ versao = site["externa"]["versao"] if site["externa"] else site["publica"]
                            if site["externa"]:
                                text _("Atualização feita pela organização fora do seu encontro; não conclui sua etapa.") style "nb_documento_texto" size tam
                            text _("Versão pública: [versao]") style "nb_documento_titulo" size tam
                            if site["revisao"]:
                                if site["formato"] == "contexto_resumo":
                                    text _("A manutenção mudou a reserva. Tomás confirmou outra janela; Renato está conferindo a ciência dos times.") style "nb_documento_texto" size tam
                                text _("Rodada 2 · v1: 14h / 14h30 → v2: 16h / 16h30") style "nb_documento_titulo" size tam
                                text _("Motivo: manutenção. Campo confirmado por Tomás. Renato confirma a ciência de cada time; ciência não é presença.") style "nb_documento_texto" size tam
                                for time in "ABCD":
                                    $ recebido = site["recebimentos"].get(time, "pendente")
                                    text (__(COPA_TIMES[time]) + ": " + (_("sem confirmação") if recebido == "pendente" else _("ciente · conversa confirmada por Renato"))) style "nb_documento_texto" size tam
                            if etapa == "remarcar" and versao == 1:
                                textbutton _("Antigo e novo lado a lado; motivo depois") style "nb_botao" text_size tam action Return(("formato", "comparacao_curta"))
                                textbutton _("Contexto primeiro; resumo dos horários no fim") style "nb_botao" text_size tam action Return(("formato", "contexto_resumo"))
                                textbutton _("Conferir com Renato pelo canal do time") style "nb_botao" text_size tam action Return(("recebimento", aba))
                                textbutton _("Aguardar resposta e guardar proposta") style "nb_botao" text_size tam action Return(("aguardar", aba))
                                textbutton _("Deixar Renato concluir a confirmação") style "nb_botao" text_size tam action Return(("delegar", aba))
                                textbutton _("Publicar revisão pela organização") id "copa_publicar_v2" style "nb_botao" text_size tam action Return(("publicar", 2))
                                for motivo in copa_impedimentos(2):
                                    text motivo style "nb_documento_texto" size tam substitute False
                            for registro in site["historico"]:
                                $ estado_versao = _("Substituída pela v2") if registro["estado"] == "substituida" else _("Pública")
                                text (_("v{v} · {estado} · {motivo}").format(v=registro["versao"], estado=estado_versao, motivo=registro["motivo"])) style "nb_documento_texto" size tam substitute False
                            if etapa == "conferir":
                                textbutton _("Entregar versão conferida para a organização abrir") id "copa_publicar_v1" style "nb_botao" text_size tam action Return(("publicar", 1))
                                textbutton _("Entregar rascunho e pedir revisão final") style "nb_botao" text_size tam action Return(("revisao", aba))
                                for motivo in copa_impedimentos(1):
                                    text motivo style "nb_documento_texto" size tam substitute False
            hbox:
                spacing 20
                if etapa in ("conferir", "remarcar") and em_cena:
                    textbutton _("Resolver comigo"):
                        id "copa_resolver"
                        style "nb_botao"
                        text_size tam
                        alt _("Mostra uma solução e resolve este desafio para você continuar.")
                        action Return(("revisao" if etapa == "conferir" else "delegar", aba))
                textbutton (_("Voltar") if etapa == "consulta" else _("Guardar rascunho e sair")):
                    id "copa_guardar"
                    style "nb_botao"
                    text_size tam
                    action (Return(("guardar", aba)) if em_cena else Hide("copa_site"))
                if etapa != "consulta":
                    text _("A atividade já iniciada não será cobrada novamente ao retomar.") style "nb_dica" size (tam - 2) xmaximum 1000

init python:
    config.overlay_screens.append("copa_mesa_consulta")

screen copa_mesa_consulta():
    zorder 64
    if renpy.get_screen("im_interior") and im_local == "copa_mesa" and im_bloco_atual in FAVORES_BLOCOS and 3 <= im_semana_atual <= 8:
        if not any(renpy.get_screen(t) for t in ("say", "choice", "copa_site", "favor_folha", "inventory_screen", "notebook_registros", "game_menu")):
            textbutton _("Conversar sobre a copa · sem nova tarefa"):
                id "copa_conversa_publica"
                style "nb_botao"
                xpos 180 ypos 195 xmaximum 820
                text_size (30 if texto_maior_ativo() else 25)
                action Call("copa_visita_publica", _return, from_current=True)
