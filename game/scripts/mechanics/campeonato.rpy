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
                                text (__("{n} adultos · canal {c} · conferência: Danilo").format(n=len(pedido["elenco"]), c=__(pedido["canal"]))) style "nb_documento_texto" size tam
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
                                $ linha = __("R{r} · sábado da semana {s} · {a} × {b} · {h}").format(r=jogo["rodada"], s=jogo["semana"], a=__(COPA_TIMES[jogo["times"][0]]), b=__(COPA_TIMES[jogo["times"][1]]), h="%02d:%02d" % divmod(jogo["inicio"], 60))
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
                                text (__("Rodada 2 · v1: 14h / 14h30 → v2: {a} / {b}").format(a=copa_hora(copa_segunda_rodada()[0]), b=copa_hora(copa_segunda_rodada()[1]))) id "copa_v2_horarios" style "nb_documento_titulo" size tam
                                text _("Motivo: manutenção. Campo confirmado por Tomás. Renato confirma a ciência de cada time; ciência não é presença.") style "nb_documento_texto" size tam
                                for time in "ABCD":
                                    $ recebido = site["recebimentos"].get(time, "pendente")
                                    text (__(COPA_TIMES[time]) + ": " + (_("sem confirmação") if recebido == "pendente" else _("ciente · conversa confirmada por Renato"))) style "nb_documento_texto" size tam
                            if etapa == "remarcar" and versao == 1:
                                # As duas versões no celular de Renato; os botões de formato ficam embaixo de cada uma.
                                use copa_aviso_celulares(site["formato"], tam)
                                if copa_regua_erros(2):
                                    # Com horário que não cabe, ninguém liga nem publica: primeiro a tabela.
                                    textbutton _("Voltar para 16h e 16h30, a proposta do Tomás") id "copa_regua_volta" style "nb_botao" text_size tam action Function(ui_manter_tela, copa_regua_volta)
                                else:
                                    textbutton _("Conferir com Renato pelo canal do time") id "copa_recebimento" style "nb_botao" text_size tam action Return(("recebimento", aba))
                                textbutton _("Aguardar resposta e guardar proposta") style "nb_botao" text_size tam action Return(("aguardar", aba))
                                if not copa_regua_erros(2):
                                    textbutton _("Deixar Renato concluir a confirmação") style "nb_botao" text_size tam action Return(("delegar", aba))
                                textbutton _("Publicar revisão pela organização") id "copa_publicar_v2" style "nb_botao" text_size tam action Return(("publicar", 2))
                                for motivo in copa_impedimentos(2):
                                    text motivo style "nb_documento_texto" size tam substitute False
                            for registro in site["historico"]:
                                $ estado_versao = _("Substituída pela v2") if registro["estado"] == "substituida" else _("Pública")
                                text (__("v{v} · {estado} · {motivo}").format(v=registro["versao"], estado=__(estado_versao), motivo=__(registro["motivo"]))) style "nb_documento_texto" size tam substitute False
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
                        action [If(etapa == "remarcar" and copa_regua_erros(2), Function(copa_regua_volta)), Return(("revisao" if etapa == "conferir" else "delegar", aba))]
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
            textbutton (_("Conversar sobre a copa · sem nova tarefa") if favor_presentes("copa_mesa", im_semana_atual) else _("Ler os recados da copa · sem nova tarefa")):
                id "copa_conversa_publica"
                style "nb_botao"
                xpos 180 ypos 195 xmaximum 820
                text_size (30 if texto_maior_ativo() else 25)
                action Call("copa_visita_publica", _return, from_current=True)

# ---------------------------------------------------------------- o aplicativo da Copa
# No celular é consulta. No notebook fica a mesa da organização, com o rascunho dos horários.
init python:
    COPA_REGRAS = (
        (_("Quem joga"), _("Cinco em campo. Cada time leva de cinco a oito adultos, e ninguém joga por dois.")),
        (_("Pontos"), _("Vitória 3, empate 1, derrota 0. Empatou em pontos, vale o saldo e depois os gols marcados.")),
        (_("Vaga"), _("Pedido recebido não garante vaga. O Danilo confere, o Tomás confirma o campo e o Renato avisa.")),
    )
    COPA_FORMATOS = (("comparacao_curta", _("Pela hora"), _("Mudou de duas para quatro.")),
                     ("contexto_resumo", _("Pelo motivo"), _("A manutenção pediu o campo mais cedo.")))

    def copa_aviso_comeco(formato):
        """A primeira frase do aviso. "Pela hora" diz a hora nova do primeiro jogo."""
        if formato == "comparacao_curta" and copa_segunda_rodada()[0] == 990:
            return _("Mudou de duas para quatro e meia.")
        return next(f[2] for f in COPA_FORMATOS if f[0] == formato)

    # O começo e o fim da régua do sábado, em minutos.
    COPA_REGUA = (825, 1035)

    def copa_x(minutos):
        return int((minutos - COPA_REGUA[0]) * 838.0 / (COPA_REGUA[1] - COPA_REGUA[0]))

    def copa_app_faixa(semana, velha=False):
        """O aviso amarelo no alto da página."""
        versao = copa_app_versao(semana)
        if semana >= 8:
            return _("As três rodadas terminaram"), _("O Renato está guardando os avisos.")
        if semana == 7:
            return _("Terceira rodada no sábado"), _("O campo volta a ser nosso às 14h.")
        if velha:
            return _("Esta tabela foi substituída"), _("Vale a tabela nova, com jogos às 16h e às 16h30. Confira a hora do seu jogo.")
        if versao == 2:
            return _("A rodada começa às 16h"), _("A manutenção pediu o campo mais cedo. Confira o horário de cada jogo abaixo.")
        if copa_app_aberta(semana):
            falta = copa_faltam()
            if copa_regua_erros(2):
                return _("Só a organização vê"), _("A manutenção pediu o campo das 14h. Os horários novos ainda não cabem na reserva.")
            if len(falta) == 4:
                return _("Só a organização vê"), _("A manutenção pediu o campo das 14h. A ordem dos jogos mudou, e falta avisar os quatro times.")
            return _("Só a organização vê"), (_("A manutenção pediu o campo das 14h. Três times toparam as 16h. Falta o Palmeiras.") if falta
                                              else _("A manutenção pediu o campo das 14h. Os quatro times toparam as 16h. Falta publicar."))
        if semana == 6:
            return _("Segunda rodada no sábado"), _("Às 14h e às 14h30, como na primeira.")
        return _("Tabela no ar"), _("O segundo jogo é às 14h30. A primeira versão repetia as 14h.")

    def copa_campo(tamanho=(612, 858)):
        return app_faixas("#1d5b37", "#22653e", 92, tamanho)

# Uma partida é uma quadra pequena: um time de cada lado e a hora no círculo do meio.
screen copa_partida(jogo, era=None, velha=False):
    $ a, b = copa_nomes(jogo)
    $ hora = copa_hora(jogo["inicio"])
    fixed:
        ysize 172
        xsize 576
        add Solid("#55605a" if velha else "#1d5b37cc")
        add app_contorno("#ffffff", 5)
        add Solid("#ffffff") pos (285, 0) xysize (5, 172)
        add AtelieDisco(132, "#ffffff") align (.5, .5)
        add AtelieDisco(122, "#55605a" if velha else "#1d5b37") align (.5, .5)
        text hora style "app_t" size 40 bold True color "#ffffff" align (.5, .5) at app_aperta(.72)
        for nome, x in ((a, 112), (b, 464)):
            text nome style "app_t" size app_tam(23) bold True color "#ffffff" xpos x xanchor .5 yalign .5 textalign .5 xmaximum 200 at app_aperta(.94)
        if era:
            frame:
                style "empty"
                background Solid("#f4c83a")
                padding (12, 3)
                align (.98, .95)
                at Transform(rotate=-3, rotate_pad=False)
                text (__("era ") + "{s}" + era + "{/s}") style "app_t" size 22 color "#1c1a08"
        null alt __("{a} e {b}, às {h}.").format(a=a, b=b, h=hora) + (" " + __("Antes era às {h}.").format(h=era) if era else "")

screen copa_confirmacoes(fundo, larg):
    $ recebidos = copa_estado()["recebimentos"]
    vpgrid:
        cols 2
        spacing 8
        for t in "ABCD":
            $ sabe = recebidos.get(t, "pendente") != "pendente"
            frame:
                style "empty"
                background Solid(fundo)
                padding (12, 8)
                xsize larg
                hbox:
                    spacing 10
                    text ("✓✓" if sabe else "…") style "app_t" size 26 bold True color ("#ffffff" if sabe else "#f4c83a") yalign .5 min_width 40 at app_aperta(.8)
                    vbox:
                        text COPA_TIMES[t] style "app_t" size app_tam(22) bold True color "#ffffff" layout "nobreak" at app_aperta(.86 if texto_maior_ativo() else 1)
                        text (_("confirmou") if sabe else _("falta avisar") if t in (copa_estado().get("ciencia") or {}) else _("sem resposta")) style "app_t" size app_tam(22) color "#d5e8db" layout "nobreak" at app_aperta(.92)

screen copa_cartao(titulo, ao_lado=None):
    frame:
        style "empty"
        background Solid("#143f27")
        padding (22, 14, 22, 16)
        xfill True
        vbox:
            spacing 6
            fixed:
                yfit True
                text titulo style "app_t" size app_tam(31) bold True color "#ffffff" xmaximum (440 if ao_lado else 660) at app_aperta(.84)
                if ao_lado:
                    text ao_lado style "app_t" size app_tam(21) color "#d5e8db" xalign 1.0 ypos 7
            transclude

screen copa_app_sabado(semana, velha, pedido):
    $ versao = copa_app_versao(semana)
    $ site = copa_estado()
    if not versao:
        use copa_cartao(_("Quatro vagas")):
            text _("Monte um time de cinco a oito adultos. Não precisa estudar aqui.") style "app_t" size app_tam(25) color "#ffffff"
            null height 6
            if pedido:
                frame:
                    style "empty"
                    background Solid("#ffffff")
                    padding (18, 14)
                    xfill True
                    vbox:
                        spacing 4
                        text _("✓ Pedido recebido") style "app_t" size app_tam(25) bold True color "#143f27"
                        text _("Recebido ainda não é confirmado. O Danilo confere e o Renato avisa.") style "app_t" size app_tam(24) color "#143f27"
            else:
                use app_botao(_("Enviar pedido"), SetScreenVariable("pedido", True), "copa_app_pedir", letra="#143f27", foco="#f4c83a")
            null height 6
            text _("Prévia da organização: aqui os pedidos ainda são de teste.") style "app_t" size app_tam(22) color "#d5e8db"
        if site["botao"] == "Enviar pedido":
            use copa_cartao(_("O que mudou")):
                text _("Antes este botão dizia {s}Garantir vaga{/s}. Chegaram cinco pedidos para quatro lugares.") style "app_t" size app_tam(24) color "#d5e8db"
                if site["politica"]:
                    text (_("Quem entra: a ordem dos pedidos completos, no papel ou na página.") if site["politica"] == "ordem_completos" else _("Quem entra: um sorteio registrado, depois que o prazo fechar.")) style "app_t" size app_tam(24) color "#ffffff"
    else:
        $ titulo, texto = copa_app_faixa(semana, velha)
        frame:
            style "empty"
            background Solid("#e6e3da" if velha else "#f4c83a")
            padding (20, 13)
            xfill True
            vbox:
                spacing 3
                text titulo style "app_t" size app_tam(30) bold True color "#1c1a08" xmaximum 640 at app_aperta(.84)
                text texto style "app_t" size app_tam(23) color "#1c1a08"
        if semana >= 8:
            use copa_cartao(_("Seis jogos, três sábados")):
                text _("A terceira rodada foi no sábado passado, às 14h. Abra Rodadas para ver os seis jogos.") style "app_t" size app_tam(25) color "#ffffff"
                null height 6
                use app_botao(_("Ver as rodadas"), SetScreenVariable("aba", "rodadas"), "copa_app_ver_rodadas", letra="#143f27", foco="#f4c83a")
        else:
            $ rodada = max(1, semana - 4)
            $ mostrar = [j for j in copa_jogos(1 if velha else versao) if j["rodada"] == rodada]
            $ antes = [j for j in copa_jogos(1) if j["rodada"] == rodada]
            for j, a in zip(mostrar, antes):
                use copa_partida(j, copa_hora(a["inicio"]) if j["inicio"] != a["inicio"] else None, velha)
            if copa_app_aberta(semana):
                use copa_confirmacoes("#143f27", 284)
            elif semana == 6 and versao == 2:
                use app_botao(_("Voltar para a tabela que vale") if velha else _("Ver a tabela que valia antes"), ToggleScreenVariable("velha"), "copa_app_velha", fundo="#143f27", letra="#ffffff", foco="#f4c83a", foco_letra="#1c1a08", negrito=False)

screen copa_app_rodadas(semana):
    $ versao = copa_app_versao(semana)
    if not versao:
        use copa_cartao(_("Ainda sem tabela")):
            text _("A tabela sai quando os quatro times estiverem confirmados.") style "app_t" size app_tam(25) color "#ffffff"
    else:
        for r in (1, 2, 3):
            use copa_cartao(__("{n}ª rodada").format(n=r), _("já foi") if r + 4 < semana else _("neste sábado") if r + 4 == semana else _("vem aí")):
                text (__("Semana {n}").format(n=r + 4)) style "app_t" size app_tam(22) color "#d5e8db"
                for j in copa_jogos(versao):
                    if j["rodada"] == r:
                        hbox:
                            text copa_hora(j["inicio"]) style "app_t" size app_tam(24) bold True color "#ffffff" min_width 122
                            text (__("{a} e {b}").format(a=copa_nomes(j)[0], b=copa_nomes(j)[1])) style "app_t" size app_tam(23) color "#ffffff" xmaximum 420

screen copa_app_celular(aba, velha, pedido):
    $ semana = app_semana()
    use celular_moldura(_("Copa do Aterro"), "#143f27", _("Quatro times, três sábados")):
        add copa_campo()
        vbox:
            frame:
                style "empty"
                background Solid("#143f27")
                padding (12, 0)
                hbox:
                    for k, nome in (("sabado", _("Sábado") if copa_app_versao(semana) else _("Inscrição")), ("rodadas", _("Rodadas")), ("regras", _("Regras"))):
                        button:
                            style "app_b"
                            id ("copa_app_" + k)
                            padding (4, 10, 4, 14)
                            xsize 196
                            background (pal_sublinhado("#ffffff", espessura=7) if aba == k else None)
                            hover_background app_fundo("#f4c83a")
                            selected aba == k
                            alt (__(nome) + (". " + __("Escolhido") if aba == k else ""))
                            action SetScreenVariable("aba", k)
                            text nome style "app_t" size app_tam(24) bold (aba == k) color "#ffffff" hover_color "#1c1a08" xalign .5
            viewport:
                id "copa_app_rolagem"
                xysize (612, 790)
                mousewheel True
                draggable True
                pagekeys True
                scrollbars "vertical"
                style_prefix "app"
                vscrollbar_keyboard_focus False
                frame:
                    style "empty"
                    padding (18, 16, 8, 16)
                    vbox:
                        xsize 576
                        spacing 13
                        if aba == "sabado":
                            use copa_app_sabado(semana, velha, pedido)
                        elif aba == "rodadas":
                            use copa_app_rodadas(semana)
                        else:
                            for titulo, texto in COPA_REGRAS:
                                use copa_cartao(titulo):
                                    text texto style "app_t" size app_tam(25) color "#ffffff"

screen copa_secao(titulo):
    text titulo style "app_t" size app_tam(27) bold True color "#ffffff" xmaximum 540 at app_aperta(.86)

# Um item da coluna da direita: a barra e a palavra dizem se está resolvido.
screen copa_item(titulo, texto, feito=False, riscado=False):
    frame:
        style "empty"
        background app_barra("#f4c83a" if feito else "#ffffff")
        padding (18, 1, 0, 1)
        xfill True
        vbox:
            text ("{s}" + __(titulo) + "{/s}" if riscado else ("✓ " if feito else "") + __(titulo)) style "app_t" size app_tam(22) bold True color "#ffffff"
            text texto style "app_t" size app_tam(21) color "#d5e8db"

screen copa_regua_sabado(rodada, regua, sel, mexe):

    $ jogos_r = [j for j in copa_jogos(1) if j["rodada"] == rodada]
    fixed:
        xysize (920, 446)
        add app_contorno("#ffffff", 5)
        text _("Sábado, um campo só") style "app_t" size 28 bold True color "#ffffff" pos (30, 16) at app_aperta(.86)
        fixed:
            pos (41, 62)
            xysize (838, 366)
            if rodada == 2:
                add Solid("#10311f") pos (copa_x(840), 0) xysize (240, 322)
                for i in range(0, 310, 32):
                    add Solid("#1b4a2f") pos (copa_x(840), i) xysize (240, 12)
                text _("Manutenção") style "app_t" size 22 color "#ffffff" pos (copa_x(840) + 12, 6) outlines [(4, "#10311f", 0, 0)]
            $ reserva = 960 if rodada == 2 else 840
            add Solid("#ffffff2e") pos (copa_x(reserva), 0) xysize (240, 322)
            text _("Reserva do Tomás") style "app_t" size 22 color "#ffffff" pos (copa_x(reserva) + 12, 6)
            for h in (840, 900, 960, 1020):
                add Solid("#ffffff77") pos (copa_x(h) - 1, 0) xysize (3, 322)
                text copa_hora(h) style "app_t" size 25 bold True color "#ffffff" pos (copa_x(h), 328) xanchor .5
            for i, j in enumerate(jogos_r):
                $ a, b = copa_nomes(j)
                button:
                    style "app_b"
                    id ("copa_app_jogo_%d" % i)
                    pos (copa_x(regua[i]) + 3, 176 if i else 46)
                    xysize (158, 130)
                    padding (10, 8)
                    background (app_fundo("#ffffff", "#f4c83a", "#f4c83a") if mexe and sel == i else Solid("#ffffff"))
                    hover_background app_fundo("#fdf3cf")
                    insensitive_background Solid("#ffffff")
                    sensitive (mexe and (rodada == 2 or i == 1))
                    action SetScreenVariable("sel", i)
                    alt (__("{a} e {b}, às {h}.").format(a=a, b=b, h=copa_hora(regua[i])) + (" " + __("Escolhido") if mexe and sel == i else ""))
                    vbox:
                        text copa_hora(regua[i]) style "app_t" size 34 bold True color "#143f27" at app_aperta(.8)
                        text a style "app_t" size 22 color "#143f27" layout "nobreak" at app_aperta(.9)
                        text b style "app_t" size 22 color "#143f27" layout "nobreak" at app_aperta(.9)
            if regua[0] == regua[1]:
                frame:
                    style "empty"
                    background Solid("#9a1c15")
                    padding (12, 6)
                    pos (copa_x(regua[1]) + 168, 196)
                    text _("na mesma hora") style "app_t" size 22 bold True color "#ffffff"

screen copa_app_mesa(semana, rodada, mexe, sel, ligou):
    $ site = copa_estado()
    $ versao = copa_app_versao(semana)
    $ regua = copa_regua(rodada) if mexe else [j["inicio"] for j in copa_jogos(versao) if j["rodada"] == rodada]
    $ erros = copa_regua_erros(rodada) if mexe else []
    $ par = copa_nomes([j for j in copa_jogos(1) if j["rodada"] == rodada][sel])
    fixed:
        xysize (1040, 966)
        add app_faixas("#1d5b37", "#22653e", 120, (1040, 966), False)
        viewport:
            xysize (1040, 966)
            mousewheel True
            draggable True
            scrollbars "vertical"
            style_prefix "app"
            vscrollbar_keyboard_focus False
            frame:
                style "empty"
                padding (54, 24, 20, 20)
                vbox:
                    spacing 18
                    null height 4
                    use copa_regua_sabado(rodada, regua, sel, mexe)
                    if mexe:
                        vbox:
                            spacing 10
                            text (__("Pôr {a} e {b} às").format(a=par[0], b=par[1])) style "app_t" size app_tam(24) color "#ffffff"
                            hbox:
                                spacing 10
                                for h in ((840, 870, 960, 990) if rodada == 2 else (840, 870, 900)):
                                    use app_botao(copa_hora(h), [Function(ui_manter_tela, copa_regua_poe, rodada, sel, h), SetScreenVariable("ligou", False)], "copa_app_hora_%d" % h, fundo=("#ffffff" if regua[sel] == h else "#143f27"), letra=("#143f27" if regua[sel] == h else "#ffffff"), foco="#f4c83a", larg=150, sel=(regua[sel] == h), t=27)
                        if ligou and rodada == 2 and not copa_faltam():
                            $ quem, fala = "copa_renato", _("Falei com os quatro. Cada um leu os dois horários de volta para mim. Agora posso marcar que receberam.") if ligou == 4 else _("Falei com a pessoa responsável. Leu os dois horários de volta para mim. Agora posso marcar que recebeu.")
                        else:
                            $ quem, fala = copa_regua_fala(rodada)
                    else:
                        $ quem, fala = "copa_renato", (_("Estou guardando os avisos das três rodadas.") if semana >= 8 else _("Esta é a tabela que está no ar. Para mudar, a gente conversa antes."))
                    hbox:
                        spacing 20
                        add app_redondo(copa_retrato(quem, 96), 96)
                        vbox:
                            yalign .5
                            text jogos.nome(quem) style "app_t" size app_tam(24) bold True color "#ffffff"
                            text fala id "copa_app_fala" style "app_t" size app_tam(24) color "#ffffff" xmaximum 780
                    null height 6
    frame:
        style "empty"
        background Solid("#143f27")
        xpos 1040
        xysize (580, 966)
        viewport:
            mousewheel True
            draggable True
            pagekeys True
            scrollbars "vertical"
            style_prefix "app"
            vscrollbar_keyboard_focus False
            frame:
                style "empty"
                padding (22, 14, 10, 18)
                vbox:
                    xsize 538
                    spacing 10
                    if mexe and rodada == 2:
                        use copa_secao(_("Quem já sabe da hora nova"))
                        use copa_confirmacoes("#1d5b37", 264)
                        if copa_faltam() and not erros:
                            use app_botao(_("Pedir ao Renato para ligar"), [Function(ui_manter_tela, copa_confirmar_recebimento, "D", "Renato"), SetScreenVariable("ligou", len(copa_faltam()))], "copa_app_ligar", letra="#143f27", foco="#f4c83a", t=23)
                        use copa_secao(_("O que essa mudança derruba"))
                        use copa_item(_("Reserva das 14h"), _("Ficou com a manutenção"), True, True)
                        use copa_item(_("Primeira tabela"), _("Continua valendo até publicar"))
                        use copa_item(_("Fotos da tabela velha"), _("Quem só tem a foto chega às 14h"))
                        use copa_secao(_("Como o aviso começa"))
                        hbox:
                            spacing 8
                            for fid, nome, _t in COPA_FORMATOS:
                                use app_botao(nome, Function(ui_manter_tela, copa_alterar, "formato", fid), "copa_app_" + fid, fundo=("#ffffff" if site["formato"] == fid else "#1d5b37"), letra=("#143f27" if site["formato"] == fid else "#ffffff"), foco="#f4c83a", larg=265, sel=(site["formato"] == fid), t=22, h=56)
                        if site["formato"]:
                            frame:
                                style "empty"
                                background Solid("#f4c83a")
                                padding (18, 11)
                                xfill True
                                text copa_aviso_comeco(site["formato"]) id "copa_app_aviso" style "app_t" size app_tam(23) color "#1c1a08"
                        use copa_secao(_("Antes de publicar"))
                        use copa_item(_("Um jogo por vez, na reserva"), _("Certo") if not erros else _("Falta acertar os horários"), not erros)
                        $ faltam = copa_faltam()
                        use copa_item(_("Os quatro times sabem"), _("Certo") if not faltam else _("Falta o Palmeiras") if faltam == ["D"] else _("Falta avisar os quatro"), not faltam)
                        use copa_item(_("O começo do aviso"), _("Certo") if site["formato"] else _("Falta escolher"), bool(site["formato"]))
                        $ pronto = not erros and not copa_impedimentos(2)
                        text (_("Está tudo certo. O Renato publica com vocês três na mesa do Aterro, até sábado.") if pronto else _("A página pública não mudou. Por enquanto vale a primeira tabela.")) id "copa_app_pronto" style "app_t" size app_tam(23) bold pronto color "#ffffff"
                    elif mexe:
                        use copa_secao(_("O que conferir antes de publicar"))
                        use copa_item(_("Um jogo por vez"), _("Os dois estão às 14h") if "juntos" in erros else _("Certo"), "juntos" not in erros)
                        use copa_item(_("Dentro da reserva"), _("Das 14h às 15h"), "reserva" not in erros)
                        $ faltam = len(COPA_CASOS) - len(site["casos"])
                        use copa_item(_("Regras testadas"), __("Faltam {n} casos para ver com o Danilo").format(n=faltam) if faltam else _("O Danilo conferiu os dez casos"), not faltam)
                        null height 4
                        text _("Vinte minutos de jogo e dez de troca. Dois jogos enchem a hora.") style "app_t" size app_tam(23) color "#ffffff"
                        text _("O rascunho fica guardado. Quem publica é a mesa do Aterro, com vocês quatro.") style "app_t" size app_tam(23) color "#d5e8db"
                    else:
                        use copa_secao(_("O que já foi ao ar"))
                        if versao == 2:
                            use copa_item(_("Primeira tabela, 14h e 14h30"), _("Substituída na semana 6"), False, True)
                            use copa_item(_("Segunda tabela, 16h e 16h30"), _("Vale para a segunda rodada"), True)
                        else:
                            use copa_item(_("Primeira tabela, 14h e 14h30"), _("Está valendo"), True)
                        use copa_secao(_("Quem cuidou"))
                        $ meu = [r["versao"] for r in site["historico"]]
                        for v in range(1, versao + 1):
                            use copa_item(__("{n}ª publicação").format(n=v), _("Danilo, Tomás, Renato e você") if v in meu else _("Danilo, Tomás e Renato"))
                        use copa_secao(_("Todas as rodadas"))
                        for j in copa_jogos(versao):
                            text (__("Semana {s}, {h}: {a} e {b}").format(s=j["semana"], h=copa_hora(j["inicio"]), a=copa_nomes(j)[0], b=copa_nomes(j)[1])) style "app_t" size app_tam(21) color "#ffffff"

# Antes da primeira tabela, a mesa confere pedidos. Os pedidos daqui são inventados.
screen copa_app_pedidos(adultos, repetido, quinto):
    $ site = copa_estado()
    $ erros = copa_validar_pedido(range(adultos), True, [0] if repetido else [])
    fixed:
        xysize (1040, 966)
        add app_faixas("#1d5b37", "#22653e", 120, (1040, 966), False)
        viewport:
            xysize (1040, 966)
            mousewheel True
            draggable True
            scrollbars "vertical"
            style_prefix "app"
            vscrollbar_keyboard_focus False
            frame:
                style "empty"
                padding (54, 24, 20, 20)
                vbox:
                    spacing 18
                    null height 4
                    fixed:
                        xysize (920, 320)
                        add app_contorno("#ffffff", 5)
                        vbox:
                            pos (32, 22)
                            xsize 856
                            spacing 16
                            text _("Um pedido de teste") style "app_t" size 32 bold True color "#ffffff" at app_aperta(.84)
                            text _("Quantos adultos no elenco") style "app_t" size app_tam(24) color "#ffffff"
                            hbox:
                                spacing 10
                                for n in range(4, 10):
                                    use app_botao(str(n), SetScreenVariable("adultos", n), "copa_app_adultos_%d" % n, fundo=("#ffffff" if adultos == n else "#143f27"), letra=("#143f27" if adultos == n else "#ffffff"), foco="#f4c83a", larg=110, sel=(adultos == n), t=27)
                            hbox:
                                spacing 10
                                use app_botao(_("✓ Alguém já joga em outro time") if repetido else _("○ Alguém já joga em outro time"), ToggleScreenVariable("repetido"), "copa_app_repetido", fundo=("#ffffff" if repetido else "#143f27"), letra=("#143f27" if repetido else "#ffffff"), foco="#f4c83a", larg=460, sel=repetido, t=21)
                                use app_botao(_("✓ É o quinto pedido") if quinto else _("○ É o quinto pedido"), ToggleScreenVariable("quinto"), "copa_app_quinto", fundo=("#ffffff" if quinto else "#143f27"), letra=("#143f27" if quinto else "#ffffff"), foco="#f4c83a", larg=386, sel=quinto, t=21)
                    if "elenco" in erros:
                        $ fala = _("Falta gente. Fica pendente e não ocupa vaga. Eu aviso o que falta.") if adultos < 5 else _("Passou de oito. Fica pendente até o time escolher quem vai.")
                    elif "repetido" in erros:
                        $ fala = _("Uma pessoa não joga por dois. Fica pendente até os times se acertarem.")
                    elif quinto:
                        $ fala = _("Está completo, mas as quatro vagas acabaram. Vai para a lista de espera, com o comprovante guardado.") if site["politica"] != "janela_sorteio" else _("Está completo. Entra no sorteio com os outros quando o prazo fechar.")
                    else:
                        $ fala = _("Está completo. Agora eu confirmo a vaga, e o Renato avisa.")
                    hbox:
                        spacing 20
                        add app_redondo(copa_retrato("copa_danilo", 96), 96)
                        vbox:
                            yalign .5
                            text jogos.nome("copa_danilo") style "app_t" size app_tam(24) bold True color "#ffffff"
                            text fala id "copa_app_fala" style "app_t" size app_tam(24) color "#ffffff" xmaximum 780
    frame:
        style "empty"
        background Solid("#143f27")
        xpos 1040
        xysize (580, 966)
        viewport:
            mousewheel True
            draggable True
            scrollbars "vertical"
            style_prefix "app"
            vscrollbar_keyboard_focus False
            frame:
                style "empty"
                padding (22, 14, 10, 18)
                vbox:
                    xsize 538
                    spacing 12
                    use copa_secao(_("O que já ficou combinado"))
                    use copa_item(_("O botão"), _("De “Garantir vaga” para “Enviar pedido”") if site["botao"] == "Enviar pedido" else _("Ainda diz “Garantir vaga”"), site["botao"] == "Enviar pedido")
                    use copa_item(_("Quem entra"), _("A ordem dos pedidos completos") if site["politica"] == "ordem_completos" else _("Sorteio, depois do prazo") if site["politica"] else _("A combinar"), bool(site["politica"]))
                    use copa_secao(_("Quem faz o quê"))
                    use copa_item(_("Tomás"), _("Confirma o campo"))
                    use copa_item(_("Danilo"), _("Confere os pedidos"))
                    use copa_item(_("Renato"), _("Avisa os times"))
                    use copa_secao(_("O que falta"))
                    text _("Montar a tabela e tentar estragar a página, na mesa do Aterro, até a semana\u00a05.") style "app_t" size app_tam(23) color "#ffffff"

screen copa_app_notebook(sel, ligou, adultos, repetido, quinto):
    $ semana = app_semana()
    $ site = copa_estado()
    $ versao = copa_app_versao(semana)
    $ aberta = copa_app_aberta(semana)
    # A tabela só vai para a mesa depois que os três a trazem, na conferência.
    $ rascunho = not versao and bool(site["casos"] or site["tentativas"] or site["pedidos"])
    $ mesa = _("Mesa da organização. Os pedidos") if not versao and not rascunho else _("Mesa da organização. Primeira rodada") if rascunho or semana < 6 else _("Mesa da organização. Segunda rodada") if semana == 6 else _("Mesa da organização. Terceira rodada")
    use notebook_moldura(_("Copa do Aterro"), "#0f3320", mesa, "#143f27"):
        if not versao and not rascunho:
            use copa_app_pedidos(adultos, repetido, quinto)
        else:
            use copa_app_mesa(semana, 1 if rascunho or semana < 6 else min(semana - 4, 3), rascunho or aberta, sel, ligou)

screen app_copa(aparelho="celular"):
    modal True
    zorder 115
    default aba = "sabado"
    default velha = False
    default pedido = False
    default sel = 1
    default ligou = False
    default adultos = 5
    default repetido = False
    default quinto = False
    if aparelho == "notebook":
        use copa_app_notebook(sel, ligou, adultos, repetido, quinto)
    else:
        use copa_app_celular(aba, velha, pedido)
