# Mesmo papel, contraste e foco do notebook; o rodapé nunca rola com os casos.
screen projeto_painel(rota=None, em_cena=False, publicar=False):
    modal True
    zorder 150
    $ rota = rota or current_route()
    $ avaliacao = projeto_avaliar(rota)
    $ aprendizado = projeto_aprendizagem(rota)
    $ relacoes = projeto_relacoes(rota)
    $ entrega = projeto_entrega(rota)
    $ candidato = projeto_candidato(rota)
    $ tam = 34 if texto_maior_ativo() else 28
    $ fechar = Return() if em_cena else Hide("projeto_painel")
    key "game_menu" action fechar
    key "K_s" action ShowMenu("save")
    add PAINEL_VEU
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1800
        ysize 1000
        padding (40, 28)
        vbox:
            spacing 16
            text _("Demonstração da entrega") style "nb_titulo"
            text route_data(rota)["produto"] style "nb_texto" size tam
            hbox:
                spacing 16
                for coluna in ("projeto", "aprendizagem", "relacoes"):
                    frame:
                        style "nb_documento"
                        xsize 560
                        ysize 560
                        padding (24, 20)
                        viewport:
                            id ("projeto_coluna_" + coluna)
                            style_prefix "nb"
                            xfill True
                            ysize 516
                            mousewheel True
                            draggable True
                            scrollbars "vertical"
                            vscrollbar_keyboard_focus True
                            vbox:
                                xsize 478
                                spacing 18
                                if coluna == "projeto":
                                    text _("Comportamentos da entrega") style "nb_documento_titulo" size (tam + 4)
                                    text projeto_status_texto(avaliacao["status"]) style "nb_documento_texto" size tam bold True id "projeto_status"
                                    if entrega:
                                        text (_("Revisão demonstrada: ") + str(entrega["revisao"])) style "nb_documento_meta" size tam
                                        for caso in avaliacao["casos"].values():
                                            text caso["titulo"] style "nb_documento_texto" size tam bold True
                                            text projeto_caso_texto(caso["resultado"]) style "nb_documento_texto" size tam
                                            if caso["critica"]:
                                                text _("Falha crítica observada") style "nb_documento_texto" size tam bold True
                                    else:
                                        text _("Não registrado nesta versão. Uma oficina ensaiada só entra na demonstração quando você decide incorporá-la.") style "nb_documento_texto" size tam
                                    text projeto_escopo(rota) style "nb_documento_meta" size tam
                                    if entrega and rota == "corporativo":
                                        for numero, registro in entrega.get("retorno", {}).items():
                                            text ("#" + numero + " · " + registro["estado_publico"]) style "nb_documento_texto" size tam
                                            for evento in registro["historico"]:
                                                if evento.get("motivo"):
                                                    $ motivo_demonstrado = evento["motivo"]
                                                    text _("Retorno registrado: [motivo_demonstrado!q]") style "nb_documento_meta" size tam
                                                    text _("A solução anterior permanece no histórico. Reabrir não comprova reparo.") style "nb_documento_meta" size tam
                                elif coluna == "aprendizagem":
                                    text _("Trajetória de aprendizagem") style "nb_documento_titulo" size (tam + 4)
                                    if aprendizado["tentativas"]:
                                        text (_("Primeiras escolhas sem apoio: ") + str(aprendizado["sem_apoio"])) style "nb_documento_texto" size tam
                                        text (_("Precisaram de orientação: ") + str(aprendizado["com_apoio"])) style "nb_documento_texto" size tam
                                    else:
                                        text _("Primeiras decisões: não registrado nesta versão.") style "nb_documento_texto" size tam
                                    text (_("Registros observados: ") + str(aprendizado["observados"])) style "nb_documento_texto" size tam
                                    text (_("Operações verificadas nesta entrega:") if aprendizado["demonstrada"] else _("Ainda sem operação verificada na entrega demonstrada.")) style "nb_documento_texto" size tam bold True
                                    for titulo in aprendizado["demonstradas"]:
                                        text titulo style "nb_documento_texto" size tam
                                    if aprendizado["com_apoio"]:
                                        text _("A orientação recebida permanece registrada depois da correção.") style "nb_documento_meta" size tam
                                    if aprendizado["primeiro_ensaio"]:
                                        text (_("Primeiro ensaio preservado · revisão ") + str(aprendizado["primeiro_ensaio"]["revisao"])) style "nb_documento_meta" size tam
                                        text projeto_status_texto(aprendizado["primeiro_status"]) style "nb_documento_meta" size tam
                                    text _("Leituras e autoavaliações são registros da trajetória. Não comprovam uma operação nem certificam domínio profissional.") style "nb_documento_meta" size tam
                                else:
                                    text _("Relações com a equipe") style "nb_documento_titulo" size (tam + 4)
                                    text (_("Equipe próxima") if relacoes["proxima"] else _("Vínculos em construção")) style "nb_documento_texto" size tam bold True
                                    text _("A convivência aparece na despedida e na disposição para continuar juntos.") style "nb_documento_texto" size tam
                                    text _("Os casos do produto mantêm seus próprios resultados.") style "nb_documento_meta" size tam
                                    if rota in projeto_resultados_historicos:
                                        text _("Resultado apresentado anteriormente · histórico") style "nb_documento_titulo" size tam
                                        text projeto_resultados_historicos[rota] style "nb_documento_texto" size tam
            if publicar:
                if candidato:
                    $ previa = projeto_avaliar(rota, candidato=True)
                    text (_("Bancada atual · revisão ") + str(candidato["revisao"]) + " · " + projeto_status_texto(previa["status"])) style "nb_texto" size tam
                    text _("Incorporar substitui a cópia demonstrada. A versão anterior fica no histórico. Pendências são mantidas, sem aprovação de produção.") style "nb_dica" size (tam - 2) xmaximum 1700
                else:
                    text _("Abra a oficina e encerre a operação em andamento antes de incorporar uma revisão.") style "nb_texto" size tam
            elif projeto_entrega_diferente(rota):
                text _("A bancada mudou. Este painel conserva a última cópia incorporada à demonstração.") style "nb_dica" size tam
            hbox:
                spacing 22
                if publicar:
                    textbutton _("Incorporar revisão atual"):
                        style "painel_principal"
                        text_size tam
                        sensitive candidato is not None and projeto_entrega_diferente(rota)
                        action Function(ui_manter_tela, projeto_publicar, rota)
                        id "projeto_incorporar"
                textbutton (_("Manter entrega e voltar") if publicar else _("Continuar")):
                    style ("painel_botao" if publicar else "painel_principal")
                    text_size tam
                    action fechar
                    id "projeto_fechar"
                textbutton _("Salvar jogo"):
                    style "painel_botao"
                    text_size tam
                    action ShowMenu("save")
