# ByeByeFumo. No celular é a página do projeto, só para ler. No notebook, o sistema antigo do
# ambulatório, o desenho, a cópia de teste e a versão publicada, com a mesma ficha fictícia.
# Aberto por app_empresa, em app_granago.rpy.

define APP_SA_CAMPOS = {
    "nome": (_("Nome"), True), "mae": (_("Nome da mãe"), True),
    "nascimento": (_("Nascimento"), True), "documento": (_("CPF"), True),
    "cigarros": (_("Cigarros por dia"), True), "anos": (_("Fuma há"), False), "tentativas": (_("Já tentou parar"), False),
}
define APP_SA_LINHAS = (("nome", "mae"), ("nascimento", "documento"), ("cigarros", "anos", "tentativas"))

init python:
    def app_sa_valor(campos, campo, cortadas=()):
        """A resposta fica guardada como foi dada. A frase, no idioma de agora, só existe na tela."""
        valor = campos.get(campo)
        if not valor:
            return ""
        if campo == "anos":
            texto = __("{n} anos").format(n=valor)
        elif campo == "tentativas":
            texto = __("{n} vezes").format(n=valor)
        else:
            texto = __(str(valor))
        return texto[:max(1, len(texto) // 2)] if campo in cortadas else texto

    def app_sa_inicio(fase, cheia=False):
        guardada = None
        if cheia:
            guardada = {c: fase["ficha"][c] for c in APP_SA_CAMPOS if c != "documento"}
        return dict(tela="lista", campos={}, guardada=guardada, ultimo=None, cortadas=[], erros=[], aviso=None,
                    situacao=("provisoria" if fase["provisorio"] else "rascunho") if cheia else None,
                    travou=False, indevida=False)

    def app_sa_lados(aparelho, semana):
        fase = rw_fase_produto("saude", semana)
        desde = fase["desde"]
        pagina = dict(fase, selo=_("Página do projeto"))
        if desde == 1:
            pagina.update(autor=NOME_DEVELOPER_REQUIREMENTS, mudanca=_("O projeto já tem uma página para acompanhar."),
                          pendencia=_("Ouvir a clínica antes de fechar o cadastro."))
        pagina = app_lado("pagina", _("Página"), _("O projeto, para quem acompanha"), "mundo", pagina, dict(aberta=None),
                          [_("Toque numa linha para saber mais."), _("A faixa azul diz em que pé está o projeto.")])
        if aparelho == "celular":
            return [pagina]
        antiga = rw_fase_produto("saude", 1)
        antigo = app_lado("antigo", _("Sistema antigo"), _("O que a clínica já usa"), "predio", antiga, app_sa_inicio(antiga),
                          [_("Abra uma ficha e toque nos campos para anotar as respostas."),
                           _("Salve sem o CPF e veja quando o aviso aparece."),
                           _("Deixe a conexão cair no meio da ficha.")])
        if desde == 1:
            # Na semana 1 a equipe só ouviu a recepção pelo telefone. O sistema antigo se abre quando as médicas mostram, na 2.
            return [antigo, pagina] if contato_doutora_2 else [pagina]
        decisao = _("Pelo que você viu na recepção, a ficha entra sem CPF.") if fase["provisorio"] else None
        if desde == 3:
            return [app_lado("desenho", _("Desenho"), _("O cadastro novo, para a equipe experimentar"), "lapis", fase,
                             app_sa_inicio(fase),
                             [_("Abra um paciente novo. O asterisco avisa o que é obrigatório."),
                              _("Preencha e salve sem o CPF."),
                              _("Deixe a conexão cair: o desenho ainda não resolve isso.")], decisao), antigo]
        if desde == 6:
            ordem = __("Na sua bancada, a ordem é: {ordem}.").format(
                ordem=", ".join(__(SA_CADASTRO_PASSOS[p]).lower() for p in fase["ordem"]))
            return [app_lado("copia", _("Sistema novo"), _("O cadastro novo, com fichas DEMO"), "frasco", fase,
                             app_sa_inicio(fase),
                             [_("Comece uma ficha e deixe a conexão cair. Depois abra de novo."),
                              _("Salve sem o CPF."),
                              _("Ponha um documento repetido e tente salvar.")], ordem), antigo]
        teste = dict(fase, selo=_("Cópia de teste"), autor=NOME_DEVELOPER_TEST, trava=True,
                     mudanca=_("Com mais de mil fichas, a busca parou de responder."),
                     pendencia=_("Corrigir a busca antes de publicar."))
        return [app_lado("publicado", _("Publicado"), _("Na clínica, com ficha fictícia"), "mundo", fase,
                         app_sa_inicio(fase, True),
                         [_("Abra a ficha da Pessoa Gama."), _("Toque no CPF: desta vez a pessoa trouxe."),
                          _("Salve e confira a lista.")], decisao),
                app_lado("teste", _("Teste final"), _("Com mais de 1.000 fichas"), "frasco", teste, app_sa_inicio(teste, True),
                         [_("Procure a Pessoa Gama."), _("Tente abrir a ficha depois disso.")])]

    def app_sa_pagina_abrir(uso, fase, linha):
        uso["aberta"] = None if uso["aberta"] == linha else linha
        return True

    def app_sa_operar(uso, fase, acao, valor=None):
        """Os toques do sistema antigo e do novo. O que muda entre eles vem da fase."""
        if uso["travou"]:
            return False
        uso["aviso"] = None
        campos = uso["campos"]
        tocados = {"campo": [valor], "repetido": ["documento"],
                   "preencher": [c for c in APP_SA_CAMPOS if c != "documento"]}.get(acao, [])
        if acao == "abrir":
            uso["campos"] = dict(uso["guardada"]) if uso["guardada"] and not fase["legado"] else {}
            uso.update(tela="ficha", erros=[],
                       aviso="lenta" if fase["legado"] else "retomada" if fase["rascunho"] and uso["guardada"] else None)
        elif acao == "lista":
            uso.update(tela="lista", erros=[])
        elif acao == "campo":
            inteiro = fase.get("documento_demo") if valor == "documento" else fase["ficha"][valor]
            if not inteiro and not campos.get(valor):
                uso["aviso"] = "nao_trouxe"
            elif not inteiro or (campos.get(valor) == inteiro and valor not in uso["cortadas"]):
                del campos[valor]
            else:
                campos[valor] = inteiro
        elif acao == "repetido":
            campos["documento"] = "DEMO-001"
        elif acao == "preencher":
            campos.update({c: fase["ficha"][c] for c in tocados})
        elif acao == "queda":
            if fase["rascunho"]:
                # H11: na semana 7, a última resposta volta cortada.
                cortada = fase["semana"] == 7 and uso["ultimo"] in campos
                if cortada and uso["ultimo"] not in uso["cortadas"]:
                    uso["cortadas"].append(uso["ultimo"])
                uso.update(tela="lista", campos={}, aviso="guardou_cortado" if cortada else "guardou")
            else:
                uso.update(campos={}, aviso="em_branco")
            uso["erros"] = []
        elif acao == "salvar":
            app_sa_salvar(uso, fase)
        elif acao == "buscar":
            uso["travou"] = bool(fase.get("trava"))
            uso["aviso"] = None if uso["travou"] else "achou" if uso["guardada"] else "nao_achou"
        if tocados:
            # Responder de novo é o que confirma a resposta que voltou cortada.
            uso["cortadas"] = [c for c in uso["cortadas"] if c not in tocados]
            uso["erros"] = [e for e in uso["erros"] if e not in campos or e in uso["cortadas"]]
            uso["ultimo"] = tocados[-1]
            if fase["rascunho"]:
                uso.update(guardada=dict(campos), situacao="rascunho")
        return True

    def app_sa_salvar(uso, fase):
        campos = uso["campos"]
        faltam = [c for c, (nome, pede) in APP_SA_CAMPOS.items() if pede and not campos.get(c)]
        recusa = None
        if uso["cortadas"]:
            faltam, recusa = list(uso["cortadas"]), "conferir"
        elif not fase["legado"] and campos.get("documento") == "DEMO-001":
            faltam, recusa = ["documento"], "repetido"
        elif not faltam or (faltam == ["documento"] and fase["provisorio"] and not fase["legado"]):
            uso.update(guardada=dict(campos), situacao="provisoria" if faltam else "completa", tela="lista",
                       erros=[], indevida=False, aviso="provisoria" if faltam else "aceita")
            return
        elif fase["legado"]:
            recusa = "nao_salvou"
        else:
            recusa = "sem_resposta" if faltam == ["documento"] else "faltam"
        uso.update(erros=faltam, aviso=recusa)
        # A cópia obedece à ordem que a pessoa deixou na bancada.
        ordem = fase.get("ordem")
        if ordem and ordem.index("gravar") < ordem.index("duplicidade" if recusa == "repetido" else "validar"):
            uso.update(indevida=True, aviso="indevida")

    def app_sa_aviso(uso):
        if uso["aviso"] == "faltam":
            return __("Falta preencher: {campos}.").format(campos=", ".join(__(APP_SA_CAMPOS[c][0]) for c in uso["erros"]))
        return {
            None: "",
            "lenta": _("A ficha abriu. Demorou quase um minuto."),
            "retomada": _("Rascunho aberto no ponto em que parou."),
            "nao_trouxe": _("A pessoa não trouxe o CPF."),
            "guardou": _("A conexão voltou. O que foi digitado ficou guardado."),
            "guardou_cortado": _("A conexão voltou. Confira a última resposta, que veio cortada."),
            "em_branco": _("A conexão voltou. A ficha recarregou em branco."),
            "conferir": _("Não salvou. Toque na resposta cortada e responda de novo."),
            "nao_salvou": _("Não foi possível salvar. Preencha os campos obrigatórios."),
            "repetido": _("Recusado: esse documento já é da Pessoa Alfa (fictícia)."),
            "sem_resposta": _("Pendente: confirmar com a clínica como registrar sem CPF."),
            "indevida": _("Recusado, mas a ficha já estava gravada. Confira a ordem na bancada."),
            "provisoria": _("Cadastro provisório salvo. Na próxima visita, o sistema lembra do CPF."),
            "aceita": _("Ficha aceita."),
            "achou": _("Uma ficha encontrada."),
            "nao_achou": _("Nenhuma ficha com esse nome."),
        }[uso["aviso"]]

    def app_sa_pagina_linhas(fase):
        """(rótulo, resposta, o que aparece ao tocar). Nunca traz dado de paciente."""
        if fase["desde"] == 1:
            equipe = ", ".join(__(nome) for nome in (
                NOME_DEVELOPER_REQUIREMENTS, NOME_DEVELOPER_CODING, NOME_DEVELOPER_MANAGEMENT, NOME_DEVELOPER_AI,
                NOME_DEVELOPER_QUALITY, NOME_DEVELOPER_PROJECT, NOME_DEVELOPER_SECURITY, NOME_DEVELOPER_TEST))
            return [(_("Quem vai usar"), _("As doutoras e a recepção"), _("Elas atendem quem quer parar de fumar.")),
                    (_("Quem faz"), _("Oito pessoas de desenvolvimento"), equipe + ". " + __("E você, no estágio.")),
                    (_("Próximo passo"), _("Reunião inicial") if fase["semana"] == 1 else _("Ouvir a clínica"),
                     _("O cadastro só fecha depois das entrevistas.")),
                    (_("Pronto para usar"), _("Nada ainda"), _("A clínica continua com o sistema que já tinha."))]
        if fase["desde"] == 3:
            return [(_("Decidido"), _("Avisar antes o que é obrigatório"), _("E recusar documento que já tem cadastro.")),
                    (_("Quem vem sem CPF"), _("Ficha provisória") if fase["provisorio"] else _("Em dúvida"),
                     _("O sistema lembra do CPF na próxima visita.") if fase["provisorio"] else
                     _("Falta perguntar à clínica como registrar.")),
                    (_("Pronto para usar"), _("Desenhos de tela"), _("Servem para a equipe experimentar. Ninguém atende com eles."))]
        if fase["desde"] == 6:
            ficha = fase["ficha"]
            return [(_("Ficha de exemplo"), ficha["nome"], "\n".join(
                        __(APP_SA_CAMPOS[c][0]) + ": " + (app_sa_valor(ficha, c) or __("não trouxe"))
                        for c in APP_SA_CAMPOS if c != "nome")),
                    (_("Se a conexão cair"), _("O rascunho fica guardado"), fase["pendencia"]),
                    (_("Pronto para usar"), _("Cópia de teste"), _("Aqui dá para olhar. Preencher, só no notebook."))]
        return [(_("Quem usa"), _("As doutoras e a recepção"), _("Os dados de paciente ficam no Instituto, nunca no seu celular.")),
                (_("Antes de publicar"), _("A busca travou no teste"), _("Foi com mais de mil fichas. A equipe corrigiu e repetiu o teste.")),
                (_("Pronto para usar"), _("Sim, no Instituto"), _("O próximo passo é ouvir quem usa."))]


style app_byebyefumo_marca is byebyefumo_marca:
    font gui.aparelho_text_font

style app_byebyefumo_meta is byebyefumo_meta:
    font gui.aparelho_text_font

style app_byebyefumo_texto is byebyefumo_texto:
    font gui.aparelho_text_font

style app_byebyefumo_titulo is byebyefumo_titulo:
    font gui.aparelho_text_font

style app_sa_velho is button:
    background Solid("#5b6c7e")
    hover_background pal_caixa("#33475c", "#fff3cd", 4)
    padding (26, 11)

style app_sa_velho_text is text:
    font gui.aparelho_text_font
    color "#ffffff"
    bold True

style app_sa_linha is button:
    background rw_placa("#ffffff", "#8fa3c2")
    hover_background rw_placa("#fff7d6", "#2563eb", foco=True)
    padding (22, 12)
    xfill True
    yfill False

style app_sa_campo is button:
    background None
    hover_background rw_placa("#fff7d6", "#2563eb")
    padding (6, 2, 6, 6)

screen app_byebyefumo(vista, tam):
    if vista["lado"]["id"] == "pagina":
        use app_sa_pagina(vista, tam)
    elif vista["fase"]["legado"]:
        use app_sa_velho(vista, tam)
    else:
        use app_sa_novo(vista, tam)

screen app_sa_controles(vista, tam, realce):
    if vista["lado"]["id"] != "pagina" and vista["uso"]["tela"] == "ficha":
        text _("Durante a consulta") style "app_painel_texto" size tam color realce
        textbutton _("Anotar as respostas"):
            style "app_chip"
            text_size tam
            id "app_preencher"
            action app_toque(vista, app_sa_operar, "preencher")
        if vista["fase"]["desde"] == 6:
            textbutton _("Pôr CPF repetido"):
                style "app_chip"
                text_size tam
                id "app_repetido"
                action app_toque(vista, app_sa_operar, "repetido")
        textbutton _("Cair a conexão"):
            style "app_chip"
            text_size tam
            id "app_queda"
            action app_toque(vista, app_sa_operar, "queda")

screen app_sa_pagina(vista, tam):
    $ fase, celular = vista["fase"], vista["aparelho"] == "celular"
    $ largura = 612 if celular else 1118
    vbox:
        viewport:
            xysize (largura, 858 if celular else 640)
            mousewheel True
            draggable True
            pagekeys True
            frame:
                background None
                padding (16, 0)
                xsize largura
                has vbox
                spacing 12
                null height 6
                frame:
                    background rw_placa("#173b74")
                    padding (20, 14)
                    xfill True
                    text {1: _("Agora: conversar antes de programar"), 3: _("Agora: desenhar como vai funcionar"),
                          6: _("Agora: programar e testar"), 8: _("Agora: em uso no Instituto")}[fase["desde"]]:
                        style "app_byebyefumo_marca"
                        size tam
                text _("Sistema web para acompanhar quem quer parar de fumar, do Instituto de Saúde Respiratória."):
                    style "app_byebyefumo_texto"
                    size tam
                for i, (rotulo, valor, mais) in enumerate(app_sa_pagina_linhas(fase)):
                    $ aberta = vista["uso"]["aberta"] == i
                    button:
                        style "app_sa_linha"
                        id "app_pagina_%d" % i
                        action app_toque(vista, app_sa_pagina_abrir, i)
                        hbox:
                            spacing 12
                            vbox:
                                xsize (largura - 128)
                                spacing 3
                                text rotulo style "app_byebyefumo_meta" size (tam - 3)
                                text valor style "app_byebyefumo_texto" size tam bold True
                                if aberta:
                                    text mais style "app_byebyefumo_texto" size tam
                            if not aberta:
                                add rw_icone("mais", "#1b3f86", 30, yalign=0.5)

screen app_sa_ficha(vista, tam, largura):
    $ uso, legado = vista["uso"], vista["fase"]["legado"]
    vbox:
        spacing 6
        for linha in APP_SA_LINHAS:
            $ um = (largura - 12 * (len(linha) - 1)) // len(linha)
            hbox:
                spacing 12
                for campo in linha:
                    $ nome, pede = APP_SA_CAMPOS[campo]
                    $ valor = app_sa_valor(uso["campos"], campo, uso["cortadas"])
                    $ erro = campo in uso["erros"]
                    $ cortada = campo in uso["cortadas"]
                    $ marca = pede and not legado
                    button:
                        style "app_sa_campo"
                        id "app_campo_" + campo
                        xsize um
                        alt (__(nome) + (", " + __("obrigatório") if marca else "") + ": " + (valor or __("vazio")) + (", " + __("cortada") if cortada else ""))
                        action app_toque(vista, app_sa_operar, "campo", campo)
                        vbox:
                            spacing 2
                            hbox:
                                spacing 8
                                text nome style "app_byebyefumo_texto" size (tam - 2)
                                if marca:
                                    text "*" style "app_byebyefumo_texto" color "#a3172b" bold True size (tam - 2)
                                if erro and not cortada:
                                    text (_("repetido") if uso["aviso"] == "repetido" else _("falta")) style "app_byebyefumo_texto" color "#a3172b" bold True size (tam - 2)
                            frame:
                                background (pal_caixa("#ffffff", "#a3172b", 4) if erro else pal_caixa("#ffffff", "#6c7c8d", 2))
                                padding (12, 7)
                                xfill True
                                hbox:
                                    spacing 12
                                    text (valor or "—") style "app_byebyefumo_texto" size tam
                                    if cortada:
                                        text _("cortada") style "app_byebyefumo_texto" color "#a3172b" bold True size (tam - 2) yalign 0.5

screen app_sa_velho(vista, tam):
    $ uso = vista["uso"]
    $ aviso = app_sa_aviso(uso)
    frame:
        background Solid("#d5dbe2")
        padding (0, 0)
        xysize (1118, 640)
        vbox:
            frame:
                background Solid("#4c6076")
                padding (18, 8)
                xfill True
                ysize (tam + 24)
                text _("Cadastro de pacientes") style "app_byebyefumo_marca" size tam
                text "_  □  ×" style "app_byebyefumo_marca" size tam xalign 1.0
            hbox:
                xpos 14
                spacing 4
                for i, aba in enumerate((_("Ficha"), _("Consulta"), _("Relatórios"))):
                    frame:
                        background (Solid("#eef1f4") if not i else Solid("#bcc5cf"))
                        padding (22, 8)
                        text aba style "app_byebyefumo_texto" size (tam - 2) bold (not i)
            frame:
                background Solid("#eef1f4")
                padding (24, 16)
                xfill True
                ysize 456
                if uso["tela"] == "ficha":
                    vbox:
                        spacing 12
                        use app_sa_ficha(vista, tam, 1070)
                        hbox:
                            spacing 14
                            textbutton _("Salvar"):
                                style "app_sa_velho"
                                text_size tam
                                id "app_salvar"
                                action app_toque(vista, app_sa_operar, "salvar")
                            textbutton _("Fechar a ficha"):
                                style "app_sa_velho"
                                text_size tam
                                id "app_lista"
                                action app_toque(vista, app_sa_operar, "lista")
                else:
                    vbox:
                        spacing 24
                        text _("Nenhuma ficha aberta.") style "app_byebyefumo_texto" size tam
                        textbutton _("Nova ficha"):
                            style "app_sa_velho"
                            text_size tam
                            id "app_abrir"
                            action app_toque(vista, app_sa_operar, "abrir")
            frame:
                background (Solid("#fff3cd") if aviso else Solid("#bcc5cf"))
                padding (24, 0)
                xfill True
                yfill True
                text (aviso or _("Pronto")) style "app_byebyefumo_texto" size tam yalign 0.5 bold bool(aviso)

screen app_sa_novo(vista, tam):
    $ uso, fase = vista["uso"], vista["fase"]
    $ aviso = app_sa_aviso(uso)
    $ desenho = vista["lado"]["icone"] == "lapis"
    $ guardada = uso["guardada"]
    hbox:
        frame:
            background Solid("#e3ebf8" if desenho else "#1b3f86")
            padding (12, 20)
            xysize (188, 640)
            vbox:
                xfill True
                spacing 10
                frame:
                    background rw_placa("#ffffff")
                    padding (9, 9)
                    xysize (100, 100)
                    xalign 0.5
                    add Transform("images/brands/byebyefumo_icon.png", xysize=(82, 82), fit="contain")
                null height 6
                for i, item in enumerate((_("Pacientes"), _("Relatórios"), _("Usuários"))):
                    frame:
                        background (rw_placa("#ffffff") if not i else None)
                        padding (14, 9)
                        xfill True
                        text item style "app_byebyefumo_texto" size (tam - 5) bold (not i) color ("#173b74" if desenho or not i else "#ffffff")
        frame:
            background None
            padding (26, 16)
            xysize (930, 640)
            if uso["tela"] == "ficha":
                vbox:
                    spacing 8
                    text (_("Ficha do paciente") if guardada else _("Novo paciente")) style "app_byebyefumo_titulo" size (tam + 4)
                    use app_sa_ficha(vista, tam, 878)
                    hbox:
                        spacing 14
                        textbutton _("Salvar"):
                            style "notebook_byebyefumo_principal"
                            text_size tam
                            id "app_salvar"
                            action app_toque(vista, app_sa_operar, "salvar")
                        textbutton _("Voltar"):
                            style "notebook_byebyefumo_botao"
                            background pal_caixa("#ffffff", "#6c7c8d", 2)
                            padding (28, 14, 22, 14)
                            text_size tam
                            id "app_lista"
                            action app_toque(vista, app_sa_operar, "lista")
                        text _("* obrigatório") style "app_byebyefumo_meta" size (tam - 3) yalign 0.5
            else:
                vbox:
                    spacing 16
                    text _("Pacientes") style "app_byebyefumo_titulo" size (tam + 4)
                    hbox:
                        spacing 14
                        button:
                            style "app_sa_campo"
                            background pal_caixa("#ffffff", "#6c7c8d", 2)
                            padding (18, 14)
                            xsize 530
                            id "app_buscar"
                            sensitive (not uso["travou"])
                            alt _("Procurar Pessoa Gama, fictícia")
                            action app_toque(vista, app_sa_operar, "buscar")
                            hbox:
                                spacing 12
                                add rw_icone("busca", "#203044", 32, yalign=0.5)
                                text fase["ficha"]["nome"] style "app_byebyefumo_texto" size tam yalign 0.5
                        textbutton (_("Abrir a ficha") if guardada else _("Novo paciente")):
                            style "notebook_byebyefumo_principal"
                            text_size tam
                            id "app_abrir"
                            sensitive (not uso["travou"])
                            action app_toque(vista, app_sa_operar, "abrir")
                    if uso["travou"]:
                        frame:
                            background rw_placa("#ffffff", "#a3172b")
                            padding (24, 20)
                            xfill True
                            hbox:
                                spacing 20
                                add rw_icone("relogio", "#a3172b", 52, yalign=0.5)
                                vbox:
                                    text _("Procurando em mais de 1.000 fichas") style "app_byebyefumo_texto" size tam bold True
                                    text _("A tela parou de responder. O jeito é começar de novo.") style "app_byebyefumo_texto" size tam
                    elif guardada:
                        use produto_destaque("saude", {"completa": _("Completo"), "provisoria": _("Provisório, falta o CPF"),
                                                       "rascunho": _("Rascunho")}[uso["situacao"]],
                                             app_sa_valor(guardada, "nome", uso["cortadas"]) or _("Sem nome"), tam, fonte=gui.aparelho_text_font)
                    else:
                        text _("Nenhuma ficha aberta.") style "app_byebyefumo_texto" size tam
                    if uso["indevida"]:
                        text _("! Uma ficha recusada ficou na lista.") style "app_byebyefumo_texto" color "#a3172b" bold True size tam
            if aviso:
                frame:
                    background rw_placa("#fff3cd" if uso["erros"] else "#dbe7fb")
                    padding (20, 12)
                    xfill True
                    yalign 1.0
                    text aviso style "app_byebyefumo_texto" size tam bold bool(uso["erros"])
