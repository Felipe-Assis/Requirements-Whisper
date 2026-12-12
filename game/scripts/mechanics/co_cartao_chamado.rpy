# co_cartao_chamado.rpy
# Cartão nativo do chamado 48213 para "mostrar e continuar" (co_09 e co_16). Fica na área
# de artefato_tela, acima da caixa de fala, e não recebe foco: o clique segue o diálogo.
# Dados em logic/co_cartao_chamado.rpy; estilos compasso_* e co_monitor_selo reaproveitados.

# Botão desenhado na tela do produto. Contorno em vez de preenchimento: não parece clicável
# no jogo, e a legenda diz que é parte da tela mostrada.
style co_cartao_botao_tela is frame:
    background Solid("#42283f")
    padding (3, 3)

screen co_cartao_chamado(tipo):
    zorder 20
    $ tam = 32 if texto_maior_ativo() else 26
    $ dados = {"prototipo": co_cartao_prototipo, "homologacao": co_cartao_homologacao,
               "corrigido": co_cartao_corrigido}[tipo]()
    $ r = dados["registro"]
    $ subtitulos = {"exemplo": _("Protótipo de [NOME_CO_DEV] · dados de exemplo"),
                    "amostra": _("Homologação · amostra da última rodada da bancada"),
                    "inicial": _("Homologação · chamado antes da mudança"),
                    "corrigido": _("Homologação · com a regra no servidor")}
    $ divergente = r["estado"] != r["estado_publico"]
    $ atendente = r["atendente"] or __("ninguém ainda")
    $ solucao_literal = r["solucao"]
    $ historico = r["historico"][-3:]
    frame:
        style "compasso_documento"
        xsize 1500
        ymaximum 620
        xalign 0.5
        ypos 20
        padding (26, 18)
        vbox:
            spacing 12
            use produto_assinatura("corporativo", subtitulos[dados["fonte"]], tam)
            hbox:
                spacing 36
                vbox:
                    xsize 780
                    spacing 8
                    text ("#48213 · " + r["titulo"]) style "compasso_titulo" size (tam + 4)
                    hbox:
                        spacing 12
                        frame:
                            style "co_monitor_selo"
                            text (_("Estado: ") + r["estado_publico"]) style "co_monitor_selo_text" size tam
                        if divergente:
                            # Só a tela mudou: a gestão interna diz outra coisa. O aviso é escrito,
                            # não só cor, para ler também em cinza.
                            frame:
                                background Solid("#a85532")
                                padding (3, 3)
                                frame:
                                    background Solid("#ffffff")
                                    padding (10, 3)
                                    text (_("Gestão interna: ") + r["estado"]) style "compasso_texto" size (tam - 2)
                    text (_("Solicitante: ") + r["solicitante"]) style "compasso_texto" size tam
                    text (_("Atendente: ") + atendente) style "compasso_texto" size tam
                    frame:
                        background Solid("#ffffff")
                        xfill True
                        padding (14, 8)
                        vbox:
                            spacing 2
                            text _("Solução registrada") style "compasso_meta" size (tam - 4) bold True
                            if solucao_literal:
                                text "[solucao_literal!q]" style "compasso_texto" size tam
                            else:
                                text _("Vazia.") style "compasso_texto" size tam italic True
                    if dados["teste"]:
                        $ teste = dados["teste"]
                        text (_("Chamado de teste, descrição com três espaços: ")
                              + (__("recusado, fica ") if teste["resposta"] == "recusado" else __("aceito, fica "))
                              + teste["estado"] + ".") style "compasso_texto" size (tam - 2)
                vbox:
                    xfill True
                    spacing 10
                    text _("Linha do tempo") style "compasso_texto" size tam bold True
                    for ev in historico:
                        hbox:
                            spacing 12
                            add Solid("#a85532") xysize (4, tam * 2)
                            text (ev["autor"] + ": " + ev["evento"]) style "compasso_meta" size (tam - 2)
                    if dados["fonte"] != "corrigido":
                        hbox:
                            spacing 12
                            frame:
                                style "co_cartao_botao_tela"
                                frame:
                                    background Solid("#f4f1f4")
                                    padding (14, 6)
                                    text _("Reabrir chamado") style "compasso_texto" size (tam - 2)
                            text _("na tela mostrada") style "compasso_meta" size (tam - 4) yalign 0.5


# Exemplo de homologação. Consulte a regra publicada sem alterar a bancada do jogador.
screen co_cartao_auditoria():
    zorder 20
    $ tam = 32 if texto_maior_ativo() else 26
    $ antes = co_farol_dados_iniciais()
    $ depois, _resultado = co_farol_executar(antes, "48215", "", "atomico", rotina=True)
    $ chamado = depois["48215"]
    $ evento = chamado["historico"][-1]
    frame:
        style "compasso_documento"
        xsize 1480
        xalign 0.5
        ypos 44
        vbox:
            spacing 22
            use produto_assinatura("corporativo", _("Trilha de auditoria · Homologação"), tam)
            hbox:
                spacing 40
                vbox:
                    xsize 760
                    spacing 14
                    text _("#48215 · Reset de senha") style "compasso_titulo" size (tam + 4)
                    text (antes["48215"]["estado"] + " → " + chamado["estado"]) style "compasso_texto" size tam
                    frame:
                        style "co_monitor_selo"
                        text (_("Autor · ") + evento["autor"]) style "co_monitor_selo_text" size tam
                    text evento["evento"] style "compasso_titulo" size tam
                    text evento["solucao"] style "compasso_texto" size tam
                vbox:
                    spacing 14
                    text _("Quem pode ler a trilha") style "compasso_titulo" size (tam + 4)
                    for perfil, nome in (("solicitante", _("Solicitante")), ("atendente", _("Atendente")), ("supervisor", _("Supervisor")), ("admin", _("Admin"))):
                        $ no_setor = co_farol_acesso(depois, "trilha", "48215", perfil, chamado["setor"], "", "atomico")
                        $ fora = co_farol_acesso(depois, "trilha", "48215", perfil, "Financeiro", "", "atomico")
                        hbox:
                            spacing 18
                            vbox:
                                xsize 224
                                text nome style "compasso_texto" size tam
                            text (_("Todos os setores") if fora else _("Próprio setor") if no_setor else _("Sem acesso")) style "compasso_titulo" size tam
