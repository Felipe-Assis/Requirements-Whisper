# Semana 6 da Saúde: cartões ByeByeFumo no lugar das capturas antigas da
# scene_18 e da scene_18_2. Só leem a amostra DEMO e sa_cadastro_resultados;
# não ensaiam nem mudam ordem, resultados ou entrega. Ficam na área de
# artefato_tela, acima da fala, sem foco: o clique segue o diálogo.

init python:
    def sa_cadastro_demo_tamanho():
        if renpy.variant("small"):
            return 36 if texto_maior_ativo() else 32
        return 32 if texto_maior_ativo() else 26

    def sa_cadastro_demo_casos():
        """Uma linha por caso, com a situação só quando vale na sequência atual."""
        linhas = []
        for caso, titulo in SA_CADASTRO_CASOS.items():
            r = store.sa_cadastro_resultados.get(caso)
            if r is not None and sa_cadastro_evidencia_atual(r):
                situacao = SA_CADASTRO_SITUACOES[r["resultado"]]
                if r["indevida"]:
                    situacao = __(situacao) + __(" · ficha indevida na cópia")
                linhas.append({"caso": caso, "titulo": titulo, "situacao": situacao,
                               "executado": True, "indevida": r["indevida"]})
            else:
                linhas.append({"caso": caso, "titulo": titulo,
                               "situacao": _("Não executado nesta sequência"),
                               "executado": False, "indevida": False})
        return linhas

screen sa_cadastro_demonstracao(tipo="ficha"):
    zorder 20
    $ tam = sa_cadastro_demo_tamanho()
    # No celular ou com texto maior o cartão precisa caber acima da caixa de fala.
    $ compacto = renpy.variant("small") or texto_maior_ativo()
    $ antes, candidato = sa_cadastro_amostra("valido")
    $ subtitulo = {"ficha": _("Cadastro de paciente · amostra DEMO"),
                   "listagem": _("Listagem do módulo · ensaio de hoje"),
                   "entrega": _("Listagem do módulo · após a entrega")}[tipo]
    frame:
        style "byebyefumo_documento"
        xsize 1500
        ymaximum 600
        xalign 0.5
        ypos 20
        padding (26, 18)
        vbox:
            spacing (6 if compacto else 12)
            use produto_assinatura("saude", subtitulo, tam)
            if tipo == "ficha":
                hbox:
                    spacing 40
                    vbox:
                        xsize 760
                        spacing 6
                        text (_("Ficha ") + candidato["id"]) style "byebyefumo_titulo" size (tam + 4)
                        for campo, titulo in (("nome", _("Nome")), ("documento", _("Documento de demonstração")),
                                              ("nascimento", _("Data de nascimento")), ("mae", _("Nome da mãe"))):
                            hbox:
                                spacing 16
                                text titulo style "byebyefumo_meta" size (tam - 2) xsize 330
                                text candidato[campo] style "byebyefumo_texto" size tam
                    vbox:
                        xfill True
                        spacing 8
                        text _("Controles de validação") style "byebyefumo_titulo" size (tam + 4)
                        for passo in ("validar", "duplicidade", "gravar"):
                            hbox:
                                spacing 12
                                add Solid("#2563eb") xysize (4, tam + 8)
                                text SA_CADASTRO_PASSOS[passo] style "byebyefumo_texto" size tam
                        text _("A ordem das etapas se define na bancada.") style "byebyefumo_meta" size (tam - 4)
                text (_("Dados fictícios de ") + __(NOME_INSTITUTO_SAUDE) + _(" · nenhum CPF nem dado clínico")) style "byebyefumo_meta" size (tam - 4)
            else:
                text (_("Revisão ") + str(sa_cadastro_revisao) + " · "
                      + " → ".join(__(SA_CADASTRO_PASSOS[p]) for p in sa_cadastro_ordem)) style "byebyefumo_texto" size (tam - 4) bold True
                if not compacto:
                    text (_("Na cópia inicial: ") + " · ".join(f["id"] + " " + (f["documento"] or __("sem documento")) for f in antes)) style "byebyefumo_meta" size (tam - 4)
                add Solid("#d6e0ec") xysize (1448, 2)
                for linha in sa_cadastro_demo_casos():
                    hbox:
                        spacing 16
                        frame:
                            background None
                            padding (0, 0)
                            xsize 620
                            text linha["titulo"] style "byebyefumo_texto" size (tam - (4 if compacto else 2))
                        text linha["situacao"] style ("byebyefumo_texto" if linha["executado"] else "byebyefumo_meta") size (tam - (4 if compacto else 2)) bold linha["indevida"]
                add Solid("#d6e0ec") xysize (1448, 2)
                text sa_cadastro_resumo() style "byebyefumo_texto" size (tam - 4) italic True
