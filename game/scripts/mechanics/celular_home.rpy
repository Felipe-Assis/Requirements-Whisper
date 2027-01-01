# Celular: tela inicial, avisos, arrumação e o ciclo de abrir e fechar aplicativos.
# Quais aplicativos existem, onde ficam e o que já foi lido vem de data/apps_dispositivos.rpy.
#
#   call celular_abrir from ...            abre na tela inicial
#   call celular_abrir("copa") from ...    a cena abre um aplicativo e recebe o controle de volta
#
# Cada aplicativo é uma screen app_<id>(aparelho="celular") que termina com Return().
# Para ficar dentro do aparelho: use celular_moldura(titulo, cor): <conteúdo de 612 de largura>.

# Avisos que já passaram pelo quadro de novidades. Ler é outra coisa: só abrindo o aplicativo.
default cel_avisos_vistos = set()
# (semana, dia) da cena, por RW_TEMPO_CENAS e cena_dia (data/tempo.rpy). Sem isto, fora do tempo livre, o alto mostra só a semana.
default cel_dia = None

define CEL_DIAS = {
    "segunda": _("segunda"), "terca": _("terça"), "quarta": _("quarta"), "quinta": _("quinta"),
    "sexta": _("sexta"), "sabado": _("sábado"), "domingo": _("domingo"),
    "primeiro_dia": _("primeiro dia"), "testes": _("dia dos testes"), "ultimo_dia": _("último dia"),
}

# id: (nome, ícone, cor)
define CEL_APPS = {
    "papo": (_("Papo"), "balao", "#2f6f8f"),
    "contatos": (_("Contatos"), "pessoa", "#4a5a6a"),
    "ligacoes": (_("Ligações"), "fone", "#4a5a6a"),
    "mapa": (_("Mapa"), "mapa", "#3c6f4a"),
    "agenda": (_("Agenda"), "agenda", "#b4532f"),
    "fotos": (_("Fotos"), "foto", "#8a3f6d"),
    "notas": (_("Notas"), "nota", "#a07a1f"),
    "vagas": (_("Vagas"), "prancheta", "#5d6e64"),
    "granago": (_("GranaGo"), "images/brands/granago_icon.png", "#ffffff"),
    "byebyefumo": (_("ByeByeFumo"), "images/brands/byebyefumo_icon.png", "#ffffff"),
    "compasso": (_("Compasso"), "images/brands/compasso_icon.png", "#ffffff"),
    "wiki": (_("Wiki"), "livro", "#e9e4d8"),
    "copa": (_("Copa"), "medalha", "#1d5b37"),
    "joice": (_("Joice"), "coracao", "#a8693a"),
    "joguinhos": (_("Joguinhos"), "images/evolucao/joguinhos/comum/icone-louca@2.webp", "#ff6b57"),
    "contas": (_("Contas"), "cesta", "#6d7f86"),
    "portal": (_("Portal"), "livro", "#274b73"),
    "tocador": (_("Tocador"), "som", "#2b2140"),
}

define RW_APP_EMPRESA = {"startup": "granago", "saude": "byebyefumo", "corporativo": "compasso"}

# Texto de cada aviso, pelo par (aplicativo, id) entregue a rw_app_avisar.
define CEL_AVISOS = {
    ("vagas", "aceita"): _("Sua candidatura foi aceita"),
    ("granago", "novo"): _("Beta instalado pela Tainá"),
    ("byebyefumo", "novo"): _("A página do projeto está aqui"),
    ("compasso", "novo"): _("Consulta de chamados, só leitura"),
    ("granago", "copia"): _("Cópia de teste instalada"),
    ("byebyefumo", "copia"): _("Cópia com ficha fictícia"),
    ("compasso", "reaberto"): _("Edson reabriu o 48213"),
    ("wiki", "novo"): _("A página das 72 horas está na wiki"),
    ("agenda", "reuniao"): _("Reunião na terça, às 10h"),
    ("joguinhos", "novo"): _("Tem jogo novo no celular"),
    ("copa", "novo"): _("O botão virou “Enviar pedido”"),
    ("copa", "sabado"): _("Sábado, às 14h e às 14h30"),
    ("copa", "horario"): _("Sábado, jogos às 16h e às 16h30"),
    ("copa", "fim"): _("As três rodadas terminaram"),
    ("joice", "novo"): _("A página está no ar"),
    ("joice", "encomendas"): _("Encomendas: duas por mês"),
    ("joice", "tulipas"): _("As tulipas ficaram prontas"),
    ("contas", "novo"): _("Agora o gás entra na soma"),
    ("portal", "novo"): _("Prova com consulta na optativa"),
    ("portal", "senhas"): _("Aviso da secretaria sobre senhas"),
    ("tocador", "novo"): _("Novo no celular"),
    ("tocador", "musica"): _("Uma música nova na coleção"),
}

# Conversa em grupo: chave usada em conversa_entregar -> (nome, quem está nela).
define CEL_GRUPOS = {
    "grupo_startup": (_("Equipe GranaGo"), ("st_mentora", "st_techlead", "st_mobile", "st_qualidade", "st_ceo")),
    "grupo_saude": (_("Projeto ByeByeFumo"), tuple(DEVELOPERS)),
    "grupo_corporativo": (_("TI do andar"), ("co_mentora", "co_legado", "co_dev", "co_qualidade")),
}

# Enquadramento em pé das cenas usadas como papel de parede; as outras ficam centradas.
define CEL_PAPEL_X = {"u1": .37, "u2": .52, "s1": .42, "s4": .68, "s6": .52, "c1": .12, "c3": .22, "c4": .68,
                      "favor_jantar": .27, "favor_varal_chuva": .30, "j8_chuva": .46}

init -1 python:
    def cel_vidro(cor, borda=None, alpha=.82):
        """Placa que deixa ver o papel de parede. As camadas da placa se somariam se a cor já viesse transparente."""
        return Transform(Flatten(rw_placa(cor, borda)), alpha=alpha)

init python:
    def cel_rota():
        # Na primeira manhã a vaga ainda não foi escolhida: o aparelho não tem cor de empresa.
        if store.chosen_job or store.im_feitas or store.registros or store.agenda_semana_atual > 1:
            return current_route()
        return None

    def cel_semana():
        return agenda_semana_visivel()

    def cel_dia_atual():
        # O dia que a cena diz vale mais que o do bloco livre.
        if store.cel_dia and store.cel_dia[0] == cel_semana():
            return store.cel_dia[1]
        if store.im_semana_atual:
            return store.im_bloco_atual if store.im_bloco_atual in ("terca", "quinta") else "livre"
        return None

    def cel_tempo():
        """Previsão do alto da tela. Sem saber o dia, só vale a que é igual a semana inteira."""
        rota, semana, dia = cel_rota(), cel_semana(), cel_dia_atual()
        if rota is None:
            return None
        if dia:
            return rw_tempo(rota, semana, dia, lugar=store.im_local)
        previsoes = [rw_tempo(rota, semana, d) for d in ("segunda", "terca", "quarta", "quinta", "sexta")]
        if len({(p["icone"], p["texto"]) for p in previsoes}) == 1:
            return previsoes[0]
        return None

    def cel_dia_texto():
        dia, semana = cel_dia_atual(), cel_semana()
        if dia == "livre":
            dia = RW_TEMPO_DIA_LIVRE[cel_rota() or "saude"][semana - 1]
        if dia:
            return __("{dia}, semana {n}").format(dia=__(CEL_DIAS[dia]), n=semana)
        return __("semana {n}").format(n=semana)

    def cel_app_nome(app):
        return __(CEL_APPS[app][0])

    def cel_app_screen(app):
        return "app_" + _rw_app_id(app)

    def cel_app_pronto(app):
        """Aplicativo ainda sem tela não ganha ícone."""
        return app == "joguinhos" or renpy.has_screen(cel_app_screen(app))

    def cel_apps():
        lugares = rw_apps_lugares(cel_rota(), cel_semana())
        return {app: lugar for app, lugar in lugares.items() if cel_app_pronto(app)}

    def cel_icone(app, lado=78):
        nome, icone, cor = CEL_APPS[app]
        if "/" in icone:
            dentro = Transform(icone, xysize=(int(lado * .82), int(lado * .82)), fit="contain", align=(.5, .5))
        else:
            dentro = rw_icone(icone, "#4b3a2a" if app == "wiki" else "#ffffff", int(lado * .64), align=(.5, .5))
        return Fixed(rw_placa(cor), dentro, xysize=(lado, lado))

    def cel_aviso_texto(app, aviso):
        texto = CEL_AVISOS.get((app, aviso))
        if (app, aviso) == ("joguinhos", "novo") and jogo_mandado_por():
            return __("{nome} mandou um jogo").format(nome=jogo_mandado_por())
        return __(texto) if texto else __("Tem novidade")

    def _cel_papo_avisos():
        """Mensagem que ninguém leu também é aviso do Papo. Chegando outra, a chave muda e o quadro volta."""
        saida = []
        for cid in store.rw_conversas:
            novas = conversa_nao_lidas(cid)
            if novas:
                ultima = next(m for m in reversed(conversa_mensagens(cid)) if m["autor"] != "user")
                saida.append({"app": "papo", "chave": ("papo", cid + ":" + ultima["id"]), "semana": ultima["semana"] or 1,
                              "texto": "%s: %s" % (papo_nome(cid), ultima["texto"]), "novo": False})
        return saida

    def cel_avisos():
        """Avisos por ler, do mais novo para o mais antigo."""
        rota, semana = cel_rota(), cel_semana()
        apps = cel_apps()
        lista = [{"app": k[0], "chave": k, "semana": store.rw_apps_recados[k],
                  "texto": cel_aviso_texto(*k), "novo": k[1] == "novo"}
                 for k in rw_apps_avisos(rota, semana)["avisos"] if k[0] in apps]
        lista = _cel_papo_avisos() + lista[::-1]
        return sorted(lista, key=lambda a: -a["semana"])

    def cel_novidades():
        return [a for a in cel_avisos() if a["chave"] not in store.cel_avisos_vistos]

    def cel_previa_aviso(texto, largura):
        # A prévia tem duas linhas. O rótulo de voz e a folha de avisos mantêm a mensagem inteira.
        texto = " ".join(texto.split())
        trecho = texto[:60]
        while trecho:
            previa = chat_texto_literal(trecho + ("…" if len(trecho) < len(texto) else ""))
            t = Text(previa, style="cel_botao_text", size=31, substitute=False)
            if renpy.render(t, largura, 500, 0, 0).height <= 76:
                return previa
            trecho = trecho.rpartition(" ")[0]
        return "…"

    def cel_historico():
        """Tudo o que já chegou, por semana, mesmo depois de lido."""
        semana, apps = cel_semana(), cel_apps()
        por_ler = {a["chave"] for a in cel_avisos()}
        lista = [{"app": k[0], "texto": cel_aviso_texto(*k), "semana": s, "por_ler": k in por_ler}
                 for k, s in store.rw_apps_recados.items() if s <= semana and k[0] in apps]
        lista = [dict(a, por_ler=True) for a in _cel_papo_avisos()] + lista[::-1]
        return sorted(lista, key=lambda a: -a["semana"])

    def cel_ver_novidades():
        store.cel_avisos_vistos.update(a["chave"] for a in cel_novidades())

    def cel_abrir_app(app):
        rw_app_abrir(app, "celular", cel_rota(), cel_semana())
        store.cel_avisos_vistos.update(k for k in store.rw_apps_lidos if k[0] == app)
        if app == "papo":
            store.cel_avisos_vistos.update(a["chave"] for a in _cel_papo_avisos())

    def papo_nome(cid):
        return __(CEL_GRUPOS[cid][0]) if cid in CEL_GRUPOS else im_nome(cid)

    # ---------------- papel de parede ----------------

    def cel_papeis():
        """As cenas que a pessoa já viu nesta partida, com a legenda da retrospectiva."""
        saida = []
        for cid in store.cg_vistas:
            dados = finais_foto_dados(cid) if cg_disponivel(cid) else None
            if dados and dados[1] not in [nome for _cid, nome in saida]:
                saida.append((cid, dados[1]))
        return saida

    def cel_papel(w=612, h=1008):
        cid = store.rw_papel_parede
        if cid == "foto_camera" and foto_papel() is not None:
            imagem = Transform(foto_papel(), xysize=(w, h), fit="cover", align=(.5, .5))
            return AlphaMask(Fixed(imagem, Solid("#0a0e1880"), xysize=(w, h)),
                             Transform("gui/celular/mascara.png", xysize=(w, h)))
        if cid in CGS and cg_disponivel(cid):
            imagem = Transform(CGS[cid]["arquivo"], xysize=(w, h), fit="cover", align=(CEL_PAPEL_X.get(cid, .5), .5))
            return AlphaMask(Fixed(imagem, Solid("#0a0e1880"), xysize=(w, h)),
                             Transform("gui/celular/mascara.png", xysize=(w, h)))
        return Transform("gui/celular/papel_%s.webp" % (cel_rota() or "neutro"), xysize=(w, h))

    # ---------------- arrumação ----------------

    def cel_onde(lugar):
        if lugar == "guardados":
            return __("Guardados")
        if lugar[0] == "b":
            return __("barra, lugar {n}").format(n=int(lugar[1:]) + 1)
        return __("tela, lugar {n}").format(n=int(lugar[1:]) + 1)

    def cel_mover(app, destino):
        """Devolve (recado, disposição anterior), ou None se nada mudou."""
        rota, semana = cel_rota(), cel_semana()
        antes = rw_apps_lugares(rota, semana)
        previa = dict(persistent.rw_apps_lugares)
        if not rw_app_mover(app, destino, rota, semana):
            return None
        depois = rw_apps_lugares(rota, semana)
        recado = __("{app} foi para: {lugar}.").format(app=cel_app_nome(app), lugar=cel_onde(depois[app]))
        for outro, lugar in depois.items():
            if outro != app and antes[outro] != lugar and cel_app_pronto(outro):
                recado += " " + __("{app} ficou em: {lugar}.").format(app=cel_app_nome(outro), lugar=cel_onde(lugar))
        return recado, previa

    class CelArrumacao(renpy.store.object):
        """Estado de quem está arrumando agora. Vive na tela e some com ela."""
        def __init__(self):
            self.app = None
            self.recado = ""
            self.previa = None
            self.pagina = 0

        def tocar(self, lugar):
            """Escolhe o app deste lugar ou leva para cá o que já foi escolhido."""
            em = next((a for a, l in cel_apps().items() if l == lugar), None)
            if self.app is None:
                self.app = em
            elif self.app == em:
                self.app = None
            else:
                self.levar(self.app, lugar)

        def levar(self, app, lugar):
            self.app = None
            mudou = cel_mover(app, lugar)
            if mudou:
                self.recado, self.previa = mudou

        def soltar(self, drags, alvo):
            d = drags[0]
            d.snap(*cel_vaga_pos(d.drag_name, self.pagina))
            app = next((a for a, l in cel_apps().items() if l == d.drag_name), None)
            if app and alvo is not None and alvo.drag_name != d.drag_name:
                self.levar(app, alvo.drag_name)
            renpy.restart_interaction()

        def tecla(self):
            foco = renpy.display.focus.get_focused()
            if isinstance(foco, renpy.display.dragdrop.Drag):
                self.tocar(foco.drag_name)
                renpy.restart_interaction()
            else:
                # Fora dos ícones, a tecla vale para o botão com o foco.
                renpy.queue_event("button_select")

        def desfazer(self):
            if self.previa is not None:
                rw_apps_repor(self.previa)
                self.previa, self.app = None, None
                self.recado = __("Voltou como estava antes.")

        def original(self):
            self.previa = rw_apps_repor()
            self.app = None
            self.recado = __("Arrumação original.")

    # Posições dentro da tela de 612 por 1008.
    def cel_grade_colunas():
        return 3 if texto_maior_ativo() else 4

    def cel_vagas_da_pagina(pagina):
        return RW_APPS_GRADE[pagina * 9:pagina * 9 + 9] if texto_maior_ativo() else RW_APPS_GRADE

    def cel_vaga_pos(lugar, pagina=0, inicio=False):
        if lugar == "guardados":
            return (22, 780)
        if lugar[0] == "b":
            return (26 + int(lugar[1:]) * 140, 890 if inicio else 856)
        colunas = cel_grade_colunas()
        i = int(lugar[1:]) - (pagina * 9 if texto_maior_ativo() else 0)
        passo = 568 // colunas
        # No início, quatro linhas de 112 incluem a troca de página com Texto maior.
        y = 328 + (i // colunas) * 112 if inicio else 336 + (i // colunas) * (120 if colunas == 3 else 110)
        return (22 + (i % colunas) * passo + (passo - 140) // 2, y)

style cel_texto is text:
    font gui.aparelho_text_font
    size 23
    color "#ffffff"

style cel_nome is cel_texto:
    size 21
    xalign 0.5
    text_align 0.5
    outlines [(2, "#000000a0", 0, 1)]

style cel_escuro is cel_texto:
    color "#17141f"

style cel_botao is button:
    background cel_vidro("#0c0f1a", "#7f8596", .9)
    hover_background rw_placa("#ffffff", "#17141f", foco=True)
    selected_background rw_placa("#ffe39a", "#17141f")
    selected_hover_background rw_placa("#ffffff", "#17141f", foco=True)
    insensitive_background cel_vidro("#0c0f1a", alpha=.55)
    padding (20, 10)

style cel_botao_text is cel_texto:
    hover_color "#17141f"
    selected_color "#17141f"
    insensitive_color "#c3c8d2"
    xalign 0.5
    yalign 0.5

style cel_principal is cel_botao:
    background rw_placa("#ffe39a")

style cel_principal_text is cel_botao_text:
    color "#17141f"
    bold True

# Botões sobre a folha clara.
style cel_folha_botao is cel_botao:
    background rw_placa("#ffffff", "#5d6472")
    hover_background rw_placa("#d6e4fb", "#17141f", foco=True)
    insensitive_background rw_placa("#e8e6de")

style cel_folha_botao_text is cel_botao_text:
    color "#17141f"
    insensitive_color "#5d6472"

style cel_folha_principal is cel_botao:
    background rw_placa("#1b2130")
    hover_background rw_placa("#3a4a78", "#ffe39a", foco=True)

style cel_folha_principal_text is cel_botao_text:
    bold True
    hover_color "#ffffff"

style cel_app is button:
    background None
    hover_background cel_vidro("#11131c", "#ffffff", .8)
    padding (0, 6)

# O aparelho: corpo, tela e nada mais. O conteúdo tem 612 por 1008.
# veu=False deixa a cena clara em volta, quando alguém fala ao lado do aparelho.
screen celular_corpo(centro=0.5, papel=None, veu=True):
    if veu:
        add PAINEL_VEU
    fixed:
        xysize (646, 1042)
        xpos centro
        xanchor 0.5
        yalign 0.5
        add "gui/celular/corpo.png"
        fixed:
            pos (17, 17)
            xysize (612, 1008)
            add (papel or cel_papel())
            transclude

# Aplicativo aberto dentro do aparelho. Volta com Return(), pelo botão ou por Esc.
screen celular_hora():
    text ("%02d:%02d" % (game_hour, game_minute)) style "cel_texto" size 21 bold True pos (34, 14) id "chat_hora"

# A seta é uma imagem branca. O fundo de foco comum dos demais botões a esconderia.
style cel_voltar is cel_botao:
    background None
    hover_background rw_placa("#101820", "#ffffff", foco=True)

screen celular_moldura(titulo, cor="#2f6f8f", sub="", fundo="#fbfaf6", voltar=None, voltar_acao=None, voltar_id="celular_voltar", veu=True):
    $ toque = renpy.variant("touch")
    $ maior = texto_maior_ativo()
    $ acao_voltar = voltar_acao or Return()
    key "game_menu" action acao_voltar
    use celular_corpo(papel=AlphaMask(Fixed(Solid(fundo), Solid(cor, ysize=150), xysize=(612, 1008)), "gui/celular/mascara.png"), veu=veu):
        use celular_hora()
        hbox:
            pos (16, 38 if toque else 48)
            spacing 10
            button:
                style "cel_voltar"
                padding (10, 8)
                if toque:
                    ysize 112
                    xminimum 112
                yalign 0.5
                id voltar_id
                alt (voltar or __("Voltar para o início"))
                action acao_voltar
                hbox:
                    yalign .5
                    spacing 4
                    add rw_icone("volta", "#ffffff", 34) yalign 0.5
                    text (voltar or _("Início")) style "cel_botao_text" hover_color "#ffffff" size (31 if toque else 26 if maior else 22)
            vbox:
                yalign 0.5
                xmaximum 430
                text titulo style "cel_texto" size (34 if maior else 31 if toque else 29) bold True id "celular_titulo" substitute False
                if sub:
                    text sub style "cel_texto" size (25 if maior else 21) id "celular_sub" substitute False
        fixed:
            pos (0, 150)
            xysize (612, 858)
            transclude

screen celular_folha(titulo, topo=120):
    # Escurece o que ficou atrás e recebe o toque fora da folha.
    add AlphaMask(Solid("#000000a0", xysize=(612, 1008)), "gui/celular/mascara.png")
    frame:
        style "empty"
        background rw_placa("#fdfcf7")
        pos (12, topo)
        xysize (588, 996 - topo)
        padding (24, 20)
        vbox:
            spacing 14
            text titulo style "cel_escuro" size (38 if texto_maior_ativo() else 32) bold True
            transclude

screen celular_quadro(lista):
    $ maior = texto_maior_ativo()
    frame:
        style "empty"
        background cel_vidro("#0c0f1a", alpha=.9)
        pos (22, 148)
        xysize (568, 178)
        padding (18, 8)
        if renpy.variant("touch"):
            vbox:
                spacing 6
                hbox:
                    spacing 12
                    text _("Novidades") style "cel_texto" size 31 bold True
                    if len(lista) > 2:
                        text (__("e mais {n} nos ícones").format(n=len(lista) - 2)) style "cel_texto" size 31 color "#d5d8e0" id "celular_mais"
                hbox:
                    spacing 6
                    for i, a in enumerate(lista[:2]):
                        $ largura = 204 if len(lista) > 1 else 414
                        button:
                            style "cel_botao"
                            xysize (largura, 112)
                            padding (6, 0)
                            id ("celular_novidade_%d" % i)
                            alt (cel_app_nome(a["app"]) + ": " + a["texto"])
                            action Return(("app", a["app"]))
                            vbox:
                                yalign 0.5
                                text cel_app_nome(a["app"]) style "cel_botao_text" size 30 bold True substitute False layout "nobreak"
                                $ linha = (largura - 12) * 5 // 4
                                text cel_previa_aviso(a["texto"], linha) style "cel_botao_text" size 31 xsize linha text_align 0.5 substitute False at app_aperta()
                    textbutton _("Já vi"):
                        style "cel_inicio_botao"
                        xsize 112
                        id "celular_ja_vi"
                        action Function(ui_manter_tela, cel_ver_novidades)
        else:
            vbox:
                hbox:
                    xfill True
                    text _("Novidades") style "cel_texto" bold True yalign 0.5
                    textbutton _("Já vi"):
                        style "cel_botao"
                        padding (20, 6)
                        xalign 1.0
                        id "celular_ja_vi"
                        action Function(ui_manter_tela, cel_ver_novidades)
                for a in lista[:2]:
                    button:
                        style "cel_app"
                        xsize 536
                        padding (4, 5)
                        id ("celular_novidade_%d" % lista.index(a))
                        alt (cel_app_nome(a["app"]) + ": " + a["texto"])
                        action Return(("app", a["app"]))
                        hbox:
                            spacing 8
                            text cel_app_nome(a["app"]) style "cel_texto" color "#ffe39a" bold True substitute False
                            text a["texto"] style "cel_texto" layout "nobreak" substitute False
                        at transform:
                            crop (0, 0, 536, 38)
                if len(lista) > 2:
                    text (__("e mais {n} nos ícones").format(n=len(lista) - 2)) style "cel_texto" size (23 if maior else 20) color "#d5d8e0" id "celular_mais"

style cel_inicio_botao is cel_botao
style cel_inicio_botao_text is cel_botao_text

style cel_inicio_botao:
    variant "touch"
    ysize 112
    padding (10, 6)

style cel_inicio_botao_text is cel_botao_text:
    variant "touch"
    size 31
    text_align 0.5

screen celular_inicio():
    modal True
    zorder 110

    default arr = None
    default folha = None
    default pagina = 0
    $ toque = renpy.variant("touch")
    $ maior = texto_maior_ativo()
    $ apps = cel_apps()
    $ avisos = cel_avisos()
    $ novas = cel_novidades()
    $ guardados = [a for a in apps if apps[a] == "guardados"]
    $ guardados_avisos = sum(1 for a in avisos if a["app"] in guardados)
    $ por_lugar = {lugar: a for a, lugar in apps.items() if lugar != "guardados"}
    $ tempo = cel_tempo()

    if arr:
        key "game_menu" action If(arr.app, SetField(arr, "app", None), SetScreenVariable("arr", None))
    elif folha:
        key "game_menu" action SetScreenVariable("folha", None)
    else:
        key "game_menu" action [Function(cel_ver_novidades), Return("guardar")]
        # Em pé, o botão de guardar é da página (logic/celular_pe.rpy).
        key "celular_guardar" action [Function(cel_ver_novidades), Return("guardar")]

    use celular_corpo(centro=(445 if arr else 0.5)):
        text ("%02d:%02d" % (game_hour, game_minute)) style "cel_texto" size 54 bold True pos (30, 10) outlines [(2, "#00000060", 0, 2)] id "celular_hora"
        text cel_dia_texto() style "cel_texto" size (31 if toque else 25 if maior else 23) pos (32, 66 if toque else 76) outlines [(2, "#00000060", 0, 1)] id "celular_dia" substitute False
        if tempo:
            hbox:
                pos (30, 104 if toque else 106)
                spacing 8
                add rw_icone(tempo["icone"], "#ffffff", 32) yalign 0.5
                text (__(tempo["texto"]) + ", %d°" % tempo["graus"]) style "cel_texto" size (31 if toque else 25 if maior else 23) bold True yalign 0.5 outlines [(2, "#00000060", 0, 1)] id "celular_tempo" substitute False

        if arr:
            use celular_arrumar(arr, apps, por_lugar)
        else:
            button:
                style "cel_inicio_botao"
                pos (590, 12 if toque else 24)
                xanchor 1.0
                id "celular_avisos"
                action [Function(ui_manter_tela, cel_ver_novidades), SetScreenVariable("folha", "avisos")]
                hbox:
                    yalign 0.5
                    spacing 8
                    add rw_icone("sino", "#ffffff", 28) yalign 0.5
                    text _("Avisos") style "cel_inicio_botao_text"
            if novas:
                use celular_quadro(novas)
            for lugar in cel_vagas_da_pagina(pagina) + RW_APPS_BARRA:
                if lugar in por_lugar:
                    use celular_app_icone(por_lugar[lugar], lugar, pagina, [a for a in avisos if a["app"] == por_lugar[lugar]])
            if maior:
                use celular_paginas(pagina, avisos, apps)
            hbox:
                pos (22, 778 if toque else 780)
                spacing 10
                button:
                    style "cel_inicio_botao"
                    xsize 360
                    id "celular_guardados"
                    sensitive bool(guardados)
                    action SetScreenVariable("folha", "guardados")
                    hbox:
                        align (0.5, 0.5)
                        spacing 8
                        add rw_icone("pasta", "#ffffff", 28) yalign 0.5
                        text (__("Guardados · {n}").format(n=len(guardados)) + ((" (" + (__("1 aviso") if guardados_avisos == 1 else __("{n} avisos").format(n=guardados_avisos)) + ")") if guardados_avisos else "")) style "cel_inicio_botao_text" substitute False
                textbutton _("Arrumar"):
                    style "cel_inicio_botao"
                    xsize 198
                    id "celular_arrumar"
                    action SetScreenVariable("arr", CelArrumacao())

            if folha == "avisos":
                use celular_avisos_folha
            elif folha == "guardados":
                use celular_guardados_folha(guardados, avisos)

    if arr:
        use celular_arrumar_painel(arr)
    else:
        textbutton _("Guardar o celular"):
            style "nb_botao"
            # Abaixo do relógio, que continua à vista.
            xalign 0.985
            ypos 104
            if toque:
                yminimum 112
                text_size 31
                text_yalign 0.5
            id "celular_guardar"
            action [Function(cel_ver_novidades), Return("guardar")]

screen celular_paginas(pagina, avisos, apps):
    hbox:
        pos (22, 664 if renpy.variant("touch") else 700)
        spacing 10
        for k in (0, 1):
            $ aviso_la = any(apps[a["app"]] in cel_vagas_da_pagina(k) for a in avisos)
            textbutton (__("Página {n}").format(n=k + 1) + (" · " + __("aviso") if aviso_la and k != pagina else "")):
                style "cel_inicio_botao"
                xsize 279
                id ("celular_pagina_%d" % (k + 1))
                selected pagina == k
                action SetScreenVariable("pagina", k)

screen celular_app_icone(app, lugar, pagina, avisos):
    $ toque = renpy.variant("touch")
    $ maior = texto_maior_ativo()
    $ barra = lugar[0] == "b"
    $ marca = (_("novo") if any(a["novo"] for a in avisos) else _("aviso")) if avisos else ""
    button:
        style "cel_app"
        pos cel_vaga_pos(lugar, pagina, inicio=toque)
        xysize (140, 112 if toque else 132 if barra else (118 if maior else 108))
        if toque:
            padding (0, 0)
        id ("celular_app_" + app)
        alt (cel_app_nome(app) + (", " + __(marca) + ": " + avisos[0]["texto"] if avisos else ""))
        action Return(("app", app))
        vbox:
            xalign 0.5
            spacing 3
            add cel_icone(app, 68 if toque else 74) xalign 0.5
            if toque:
                $ nome = cel_app_nome(app)
                text nome style "cel_nome" size (33 if maior else 31) layout "nobreak" substitute False at app_aperta(min(1.0, 7.6 / len(nome)))
            else:
                text cel_app_nome(app) style "cel_nome" size (26 if maior else 21) substitute False
        if marca:
            frame:
                style "empty"
                background rw_placa("#ffffff")
                padding (9, 1)
                xalign 1.0
                ypos -4
                text marca style "cel_escuro" size (29 if toque else 22 if maior else 19) bold True

screen celular_avisos_folha():
    $ toque = renpy.variant("touch")
    $ maior = texto_maior_ativo()
    use celular_folha(_("Avisos")):
        viewport:
            id "celular_avisos_lista"
            ysize (628 if toque else 700)
            mousewheel True
            draggable True
            pagekeys True
            scrollbars "vertical"
            vscrollbar_unscrollable "hide"
            vscrollbar_base_bar Solid("#d9d6cc")
            vscrollbar_thumb Solid("#5d6472")
            vscrollbar_xsize 12
            vbox:
                xsize 516
                spacing 0
                $ historico = cel_historico()
                if not historico:
                    text _("Nenhum aviso por enquanto.") style "cel_escuro"
                for a in historico:
                    add Solid("#d9d6cc") ysize 2
                    hbox:
                        spacing 14
                        yminimum 86
                        add cel_icone(a["app"], 56) yalign 0.5
                        vbox:
                            yalign 0.5
                            xmaximum 440
                            text ("{b}%s{/b} %s" % (cel_app_nome(a["app"]), chat_texto_literal(a["texto"]))) style "cel_escuro" size (menu_tam_toque() if toque else 28 if maior else 23) substitute False
                            text ((__("Esta semana") if a["semana"] == cel_semana() else __("Semana {n}").format(n=a["semana"])) + (" · " + __("por abrir") if a["por_ler"] else "")) style "cel_escuro" size (31 if toque else 24 if maior else 20) color "#4b5160" substitute False
        textbutton _("Voltar para o início"):
            style "cel_folha_principal"
            xfill True
            if toque:
                yminimum 112
                text_size 31
            id "celular_folha_fechar"
            action SetScreenVariable("folha", None)

screen celular_guardados_folha(guardados, avisos):
    $ maior = texto_maior_ativo()
    use celular_folha(_("Guardados"), topo=300):
        viewport:
            id "celular_guardados_lista"
            ysize 520
            mousewheel True
            draggable True
            pagekeys True
            scrollbars "vertical"
            vscrollbar_unscrollable "hide"
            vscrollbar_base_bar Solid("#d9d6cc")
            vscrollbar_thumb Solid("#5d6472")
            vscrollbar_xsize 12
            vbox:
                xsize 516
                spacing 12
                if not guardados:
                    text _("Vazio.") style "cel_escuro"
                for app in guardados:
                    $ aviso = next((a for a in avisos if a["app"] == app), None)
                    add Solid("#d9d6cc") ysize 2
                    hbox:
                        spacing 14
                        add cel_icone(app, 64)
                        vbox:
                            spacing 6
                            xmaximum 430
                            text cel_app_nome(app) style "cel_escuro" bold True size (28 if maior else 23) substitute False
                            text ((__("Aviso: ") + aviso["texto"]) if aviso else __("Sem novidade")) style "cel_escuro" size (25 if maior else 20) substitute False
                            hbox:
                                spacing 10
                                textbutton _("Abrir"):
                                    style "cel_folha_botao"
                                    id ("celular_guardado_abrir_" + app)
                                    action Return(("app", app))
                                textbutton _("Pôr na tela"):
                                    style "cel_folha_botao"
                                    id ("celular_guardado_tela_" + app)
                                    action Function(ui_manter_tela, cel_devolver, app)
        textbutton _("Fechar"):
            style "cel_folha_principal"
            xfill True
            id "celular_folha_fechar"
            action SetScreenVariable("folha", None)

init python:
    def cel_devolver(app):
        ocupados = set(rw_apps_lugares(cel_rota(), cel_semana()).values())
        cel_mover(app, next(g for g in RW_APPS_GRADE if g not in ocupados))

# ---------------- arrumar ----------------

screen celular_arrumar(arr, apps, por_lugar):
    $ maior = texto_maior_ativo()
    frame:
        style "empty"
        background cel_vidro("#0c0f1a", alpha=.9)
        pos (22, 148)
        xysize (568, 150)
        padding (20, 18)
        vbox:
            spacing 6
            if arr.app:
                text (__("{app}: para onde vai?").format(app=cel_app_nome(arr.app))) style "cel_texto" size 30 bold True id "celular_arr_titulo" substitute False
                text _("Toque no lugar novo ou em Guardar.") style "cel_texto"
            else:
                text _("Escolha um app") style "cel_texto" size 30 bold True id "celular_arr_titulo"
                text _("Ou arraste direto para outro lugar.") style "cel_texto"

    key "K_RETURN" action Function(arr.tecla)
    key "K_KP_ENTER" action Function(arr.tecla)
    key "pad_a_press" action Function(arr.tecla)

    draggroup:
        for lugar in cel_vagas_da_pagina(arr.pagina) + RW_APPS_BARRA:
            $ app = por_lugar.get(lugar)
            $ escolhido = app is not None and app == arr.app
            drag:
                drag_name lugar
                id ("celular_vaga_" + lugar)
                pos cel_vaga_pos(lugar, arr.pagina)
                draggable (app is not None)
                droppable True
                drag_raise True
                mouse_drop True
                focus_mask None
                clicked Function(arr.tocar, lugar)
                dragged arr.soltar
                frame:
                    style "empty"
                    xysize (140, 118 if maior else 108)
                    padding (0, 6)
                    background (rw_placa("#ffffff") if escolhido else None)
                    hover_background (rw_placa("#ffffff", "#ffe39a", foco=True) if escolhido else cel_vidro("#11131c", "#ffe39a", .85))
                    vbox:
                        xalign 0.5
                        spacing 3
                        if app:
                            add cel_icone(app, 74) xalign 0.5
                        else:
                            add Fixed(cel_vidro("#0c0f1a", "#ffffff", .4), rw_icone("mais", "#ffffff", 34, align=(.5, .5)), xysize=(74, 74)) xalign 0.5
                        $ rotulo = (__("Escolhido") if escolhido else __("Trocar") if app and arr.app else __("Para cá") if arr.app else cel_app_nome(app) if app else "")
                        text rotulo style ("cel_escuro" if escolhido else "cel_nome") xalign 0.5 size (25 if maior else 20) bold escolhido substitute False alt cel_vaga_alt(lugar, app, arr.app)
        # A pasta também recebe o que for arrastado.
        drag:
            drag_name "guardados"
            id "celular_vaga_guardados"
            pos (22, 780)
            draggable False
            droppable True
            clicked Function(arr.tocar, "guardados")
            frame:
                style "empty"
                xysize (279, 58)
                background cel_vidro("#0c0f1a", "#7f8596", .9 if arr.app else .55)
                hover_background rw_placa("#0c0f1a", "#ffe39a", foco=True)
                text _("Guardar") style "cel_texto" align (0.5, 0.5) color ("#ffffff" if arr.app else "#c3c8d2")

    if maior:
        hbox:
            pos (22, 700)
            spacing 10
            for k in (0, 1):
                textbutton (__("Página {n}").format(n=k + 1)):
                    style "cel_botao"
                    xsize 279
                    id ("celular_pagina_%d" % (k + 1))
                    selected arr.pagina == k
                    action SetField(arr, "pagina", k)

    textbutton _("Concluir"):
        style "cel_principal"
        pos (311, 780)
        xysize (279, 58)
        id "celular_concluir"
        action SetScreenVariable("arr", None)

init python:
    def cel_vaga_alt(lugar, app, escolhido):
        onde = cel_onde(lugar)
        if app and app == escolhido:
            return __("{app}, escolhido. Largar aqui mesmo").format(app=cel_app_nome(app))
        if escolhido:
            return (__("Trocar com {app}, {lugar}").format(app=cel_app_nome(app), lugar=onde) if app
                    else __("Mover para cá: {lugar}").format(lugar=onde))
        return (__("{app}. Escolher para mover").format(app=cel_app_nome(app)) if app
                else __("Lugar vazio, {lugar}").format(lugar=onde))

screen celular_linha(titulo, texto):
    $ tam = 28 if texto_maior_ativo() else 23
    add Solid("#ffffff30") ysize 1
    hbox:
        spacing 16
        text titulo style "cel_texto" size tam bold True color "#ffe39a" xsize 260
        text texto style "cel_texto" size tam xmaximum 660

screen celular_arrumar_painel(arr):
    $ maior = texto_maior_ativo()
    viewport:
        id "celular_painel"
        pos (800, 60)
        xysize (1070, 960)
        mousewheel True
        draggable "touch"
        scrollbars "vertical"
        vscrollbar_unscrollable "hide"
        style_prefix "nb"
        frame:
            style "empty"
            background rw_placa("#141b27")
            padding (32, 26)
            xsize 1040
            vbox:
                spacing 16
                text _("Do seu jeito") style "cel_texto" size 34 bold True
                frame:
                    style "empty"
                    background Solid("#ffffff20")
                    padding (18, 12)
                    xfill True
                    text (arr.recado or _("Nada foi mexido ainda.")) style "cel_texto" size (28 if maior else 23) id "celular_recado" substitute False
                hbox:
                    spacing 12
                    textbutton _("Desfazer"):
                        style "cel_botao"
                        id "celular_desfazer"
                        sensitive arr.previa is not None
                        action Function(arr.desfazer)
                    textbutton _("Voltar à arrumação original"):
                        style "cel_botao"
                        id "celular_original"
                        sensitive bool(persistent.rw_apps_lugares)
                        action Function(arr.original)
                use celular_linha(_("Com o mouse"), _("Arraste. Se cair em cima de outro app, os dois trocam."))
                use celular_linha(_("Com teclado, controle ou toque"), _("Escolha o app e depois o lugar. Esc larga."))
                use celular_linha(_("Guardar"), _("O app vai para a pasta. Nenhum é apagado."))
                add Solid("#ffffff30") ysize 1
                text _("Papel de parede") style "cel_texto" size 30 bold True
                $ papeis = [(None, _("Cor da empresa") if cel_rota() else _("Cor do aparelho"))] + cel_papeis()
                vpgrid:
                    cols 5
                    spacing 12
                    for cid, nome in papeis:
                        button:
                            style "cel_app"
                            xysize (184, 200 if maior else 176)
                            padding (6, 6)
                            id ("celular_papel_" + (cid or "cor"))
                            selected rw_papel_parede == cid
                            selected_background rw_placa("#2b3447", "#ffe39a")
                            alt (__(nome) + (", " + __("em uso") if rw_papel_parede == cid else ""))
                            action Function(ui_manter_tela, rw_app_papel, cid, cg_vistas)
                            vbox:
                                spacing 6
                                if cid:
                                    add Transform(CGS[cid]["arquivo"], xysize=(172, 86), fit="cover") xalign 0.5
                                else:
                                    add Transform("gui/celular/papel_%s.webp" % (cel_rota() or "neutro"), crop=(60, 300, 400, 200), xysize=(172, 86)) xalign 0.5
                                hbox:
                                    spacing 4
                                    if rw_papel_parede == cid:
                                        add rw_icone("visto", "#ffe39a", 24) yalign 0.0
                                    text nome style "cel_texto" size (23 if maior else 20) xmaximum 146
                text _("São cenas que você já viu nesta partida.") style "cel_texto" size (25 if maior else 21) color "#d5d8e0"

# ---------------- do menu para a história ----------------

# A mochila e os aplicativos do notebook abrem num contexto de menu, sem voltar nem salvar no meio. O que é
# cena (ligar, riscar o print) espera o menu fechar e começa na história, por cima da fala que estava na tela.
init python:
    class HistoriaPedido(NoRollback):
        label, args = None, ()

    historia_pedido = HistoriaPedido()

    def historia_pedir(label, *args):
        """True: o menu tem de fechar, e o label começa em seguida. False: já é a história, pode chamar daqui."""
        if renpy.context_nesting_level() == 0:
            return False
        historia_pedido.label, historia_pedido.args = label, args
        return True

    def historia_desistir():
        historia_pedido.label, historia_pedido.args = None, ()

    def historia_pergunta(no):
        """A pergunta que ficou na tela por cima deste menu; sozinho, ele voltaria sem ela."""
        if not isinstance(no, renpy.ast.Menu) or renpy.game.log.current is None:
            return None
        anterior, achou = renpy.game.script.namemap.get(renpy.game.log.current.context.current), None
        for _passo in range(200):
            if anterior is None or anterior is no:
                return achou if anterior is no else None
            if isinstance(anterior, renpy.ast.Say) and not anterior.interact:
                achou = anterior
            elif isinstance(anterior, renpy.ast.Python) and "interact=False" in (anterior.code.source or ""):
                achou = anterior
            elif not isinstance(anterior, (renpy.ast.Translate, renpy.ast.EndTranslate, renpy.ast.Pass)):
                achou = None
            anterior = anterior.next
        return None

    def historia_retomar():
        """Roda a cada interação. De volta à história, faz o que o menu pediu e depois repete a mesma instrução.
        Por isso uma cena não põe duas falas no mesmo bloco python: a primeira se repetiria."""
        label, args = historia_pedido.label, historia_pedido.args
        if label is None or renpy.context_nesting_level() > 0:
            return
        no = None if main_menu else renpy.game.script.namemap.get(renpy.game.context().current)
        fonte = (no.code.source or "").strip() if isinstance(no, renpy.ast.Python) else ""
        historia_desistir()
        if no is None:
            return
        pergunta = historia_pergunta(no)
        # A fala volta à tela e entra de novo no Histórico: a primeira entrada dela sai.
        falou = (pergunta or isinstance(no, renpy.ast.Say) or "renpy.say" in fonte
                 or isinstance(no, renpy.ast.Menu) and any(item[2] is None for item in no.items))
        if falou and store._history_list and store._history_list[-1].rollback_identifier == renpy.game.log.current.identifier:
            store._history_list.pop()
        volta = (getattr(pergunta, "statement_start", None) or pergunta).name if pergunta else None
        renpy.call("historia_continua", label, args, volta, from_current=True)

    def historia_marcar():
        """O jogo salvo com o aplicativo aberto retoma na linha seguinte a esta. ui_manter_tela guarda o que mudou, e
        sem a marca o motor voltaria ao começo do label, que já perdeu os parâmetros. Não cria parada para o Voltar."""
        if renpy.context_nesting_level() == 0:
            renpy.game.log.did_interaction = True

    def historia_voltar(volta):
        if renpy.has_label(volta):
            renpy.pop_call()
            renpy.jump(volta)

    config.interact_callbacks.append(historia_retomar)
    # O pedido não volta no tempo nem entra no jogo salvo: carregar de dentro do menu desiste dele.
    config.after_load_callbacks.append(historia_desistir)

label historia_continua(o_que, args, volta=None):
    call expression o_que pass (*args) from historia_continua_volta
    if volta:
        $ historia_voltar(volta)
    return

# ---------------- abrir e fechar ----------------

label celular_abrir(cel_app=None):
    $ renpy.dynamic(cel_direto=(cel_app is not None))
    while True:
        if cel_app is None:
            call screen celular_inicio
            if not isinstance(_return, tuple):
                return
            $ cel_app = _return[1]
        $ cel_abrir_app(cel_app)
        if cel_app == "joguinhos":
            call joguinhos_abrir from celular_joguinhos
        else:
            $ historia_marcar()
            $ _return = renpy.call_screen(cel_app_screen(cel_app), aparelho="celular")
        if historia_pedido.label:
            return
        if isinstance(_return, tuple) and _return[0] == "conversa":
            # Fechada a conversa, volta para a lista de onde ela saiu.
            call chat_no_aparelho(_return[1]) from celular_conversa
            if historia_pedido.label:
                return
        elif isinstance(_return, tuple) and _return[0] == "ligar":
            if historia_pedir("ligacao_de_volta", _return[1]):
                return
            call ligacao_de_volta(_return[1]) from celular_ligar
        elif cel_direto:
            return
        else:
            $ cel_app = None

# Do Papo ou dos Contatos: a conversa abre dentro do aparelho, sem narração em volta.
label chat_no_aparelho(cid):
    # Quem a cena escolheu volta a valer quando o celular fecha.
    $ renpy.dynamic("amigo_selecionado")
    $ amigo_selecionado = cid
    $ joice_pontos_acertar()
    $ chat_abrir(cid)
    call screen chat_with_backend(char_name=papo_nome(cid), char_image=AMIGOS_DATA.get(cid, {}).get("portrait"))
    $ chat_audio_parar()
    $ chat_fechar()
    if isinstance(_return, tuple) and _return[0] == "ligar":
        if not historia_pedir("ligacao_de_volta", _return[1]):
            call ligacao_de_volta(_return[1]) from chat_ligar
    else:
        call jogos_papo_partida(cid) from _chat_no_aparelho_partida
    return
