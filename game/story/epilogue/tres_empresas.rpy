# tres_empresas.rpy
# -------------------------------
# TRÊS EMPRESAS, UM PROBLEMA SÓ: opcional, no celular do quarto, depois de duas rotas concluídas
# -------------------------------
# A Bia pede ajuda com um lembrete que a clínica mandou ao GranaGo sem perguntar a ela. Quem joga
# chama duas pessoas, lê o registro e escreve a regra. Nada aqui muda nota, amizade ou conquista.
# Só as rotas concluídas vêm de outras partidas: quem não é da rota desta partida se apresenta, uma vez.

# Casos já resolvidos nesta partida: {"dupla": [ids], "quem": id, "ja": id}.
default empresas_feitos = []
default empresas_dupla = []
default empresas_vistas = []
default empresas_linha = None
default empresas_quem = None
default empresas_ja = None

init python:
    EMPRESAS_GENTE = {
        "developer_requirements": {"rota": "saude", "onde": _("Clínica"),
            "sabe": _("Sabe como a clínica cadastra e avisa os pacientes."),
            "prazer": _("Prazer, eu sou a Emily. Cuido dos requisitos do ByeByeFumo, o sistema da clínica."),
            "oi": _("Oi, [player_name]! Mal devolveu o crachá e já arrumou serviço?"),
            "volta": _("Oi de novo, [player_name]! Hoje eu já vim com o cadastro da clínica aberto.")},
        "st_techlead": {"rota": "startup", "onde": _("GranaGo"),
            "sabe": _("Sabe o que o aplicativo recebe de fora."),
            "prazer": _("Sou o Otávio, do GranaGo. Me diz a hora que apareceu o aviso, que eu procuro aqui por onde ele entrou."),
            "oi": _("[player_name]! Já te contei do dia em que ninguém me ligou? Não foi hoje."),
            "volta": _("De novo eu, [player_name]. Já deixei a lista de avisos aberta aqui.")},
        "co_mentora": {"rota": "corporativo", "onde": _("Grupo Vértice"),
            "sabe": _("Sabe ler registros e achar quem fez o quê."),
            "prazer": _("Valéria, do Grupo Vértice. Passo boa parte do dia lendo registro para saber quem fez o quê."),
            "oi": _("Que bom ver você de novo, [player_name]. Vamos por partes, como sempre."),
            "volta": _("Que bom que você me chamou outra vez, [player_name]. Vamos ler o registro com calma.")},
    }
    EMPRESAS_ROTAS = {"saude": _("ByeByeFumo"), "startup": _("GranaGo"), "corporativo": _("Compasso")}
    # (hora, de quem é a linha, o que aconteceu)
    EMPRESAS_REGISTRO = (
        ("08:00", "saude", _("Consulta da Bia marcada para quinta, 14h")),
        ("08:02", "saude", _("Lembrete enviado para o GranaGo")),
        ("08:02", "saude", _("Autorização da paciente: não consultada")),
        ("08:03", "startup", _("Lembrete recebido e aceito")),
        ("08:04", "startup", _("Aviso mostrado no celular da Bia")),
    )
    EMPRESAS_FALTOU = 2
    # Fala de cada linha: quem é da empresa da linha, se foi chamado; senão, a Valéria.
    EMPRESAS_LEITURA = {
        "developer_requirements": {
            0: _("Essa é a consulta que a Bia pediu. Até aqui, tudo como ela esperava."),
            1: _("Aqui o lembrete sai da clínica. Alguém perguntou pra ela se podia?"),
            2: _("Achei. A gente nem perguntou, e mandou assim mesmo."),
        },
        "st_techlead": {
            3: _("Saiu da clínica às oito e dois. Às oito e três o GranaGo já tinha aceitado, sem conferir se a Bia deixou."),
            4: _("Às 08:04 ela descobriu, olhando pro celular. O erro já tinha dois minutos."),
        },
        "co_mentora": {
            0: _("Marcar a consulta foi um pedido dela. Essa linha está certa."),
            1: _("Aqui o dado muda de empresa. Quando isso acontece, eu procuro quem autorizou."),
            2: _("Está escrito: não consultada. Havia um campo para isso, e a clínica mandou assim mesmo."),
            3: _("O GranaGo aceitou sem conferir a autorização. Faltou uma pergunta de cada lado."),
            4: _("Aqui a Bia descobre. O problema começou antes."),
        },
    }
    EMPRESAS_QUEM = (
        ("autorizacao", _("Só com autorização da pessoa")),
        ("aviso", _("Sempre, com um aviso")),
        ("nunca", _("Nunca. Desligar a troca")),
    )
    EMPRESAS_JA = (
        ("contar", _("Apagar e contar para a Bia")),
        ("apagar", _("Apagar sem contar")),
        ("deixar", _("Deixar como está")),
    )
    # O que cada pessoa diz da regra escolhida.
    EMPRESAS_CUSTO = {
        "developer_requirements": {
            "autorizacao": _("Eu ponho a pergunta na recepção, junto do cadastro. É uma frase a mais."),
            "aviso": _("Avisar, a gente avisa. Perguntar é que continua faltando."),
            "nunca": _("Tem paciente que gosta do lembrete. Vou ter que explicar por que ele sumiu."),
        },
        "st_techlead": {
            "autorizacao": _("E do nosso lado, lembrete sem autorização volta pra quem mandou."),
            "aviso": _("O aviso chega direitinho. Só não tem onde tocar em não."),
            "nunca": _("Desligar eu desligo hoje. Difícil é quem usava entender o motivo."),
        },
        "co_mentora": {
            "autorizacao": _("E fica registrado quem perguntou, quando, e o que a pessoa respondeu."),
            "aviso": _("Registro nós vamos ter. Autorização, ainda não."),
            "nunca": _("A clínica para de mandar os lembretes. E como fica quem pediu para receber?"),
        },
    }
    EMPRESAS_BIA_QUEM = {
        "autorizacao": _("Agora ele pergunta antes! Era só isso que eu queria."),
        "aviso": _("Então ele me avisa, mas eu não posso dizer não?"),
        "nunca": _("Peraí, se eu quiser que ele me lembre da consulta de quinta, também não dá mais?"),
    }
    EMPRESAS_BIA_JA = {
        "contar": _("Ah, e aqui diz que vocês apagaram o primeiro aviso. Gostei de saber. Eu ia ficar procurando ele."),
        "apagar": _("Mas o lembrete antigo sumiu, e ninguém me explicou nada. Fiquei achando que era defeito."),
        "deixar": _("Mas o lembrete antigo continua aqui, olha. O que já foi mandado não conta?"),
    }
    # Quem ficou de fora escreve depois: (nome, como soube, o que pensou). O nome vem no recado de quem ainda
    # não conhece você. Quem já esteve numa reunião conhece o caso, e a Bia só mostrou a regra.
    EMPRESAS_RECADOS = {
        "developer_requirements": (_("Aqui é a Emily, do ByeByeFumo. "), _("A Bia me contou do lembrete. "), _("Amanhã eu vejo se aconteceu com mais alguém da clínica.")),
        "st_techlead": (_("Aqui é o Otávio, do GranaGo. "), _("A Bia me contou do lembrete. "), _("Agora eu quero saber o que mais a gente aceita sem perguntar.")),
        "co_mentora": (_("Aqui é a Valéria, do Grupo Vértice. "), _("A Bia me contou do caso. "), _("Fiquei com uma pergunta: daqui a seis meses, quem confere se a regra ainda vale?")),
    }
    EMPRESAS_RECADO_VOLTA = _("A Bia me mostrou a regra nova. ")

    def empresas_rotas():
        """As rotas concluídas neste aparelho, na ordem do portal."""
        concluidas = finais_concluidas()
        return [r for r in ROUTES if r in concluidas]

    def empresas_pode():
        return len(empresas_rotas()) >= 2

    def empresas_nome(cid):
        return finais_txt(AMIGOS_DATA[cid]["name"])

    def empresas_reuniu(cid):
        """A pessoa já esteve num caso resolvido nesta partida?"""
        return any(cid in caso["dupla"] for caso in store.empresas_feitos)

    def empresas_situacao(cid):
        """O que a tela diz de cada pessoa, sem supor amizade de outra partida."""
        rota = EMPRESAS_GENTE[cid]["rota"]
        if rota == current_route():
            return __("Trabalhou com você nesta partida.")
        if empresas_reuniu(cid):
            return __("Vocês se conheceram ajudando a Bia.")
        if rota in empresas_rotas():
            return __("Você já concluiu esta rota. Nesta partida, vocês ainda não se conhecem.")
        return __("Rota ainda não jogada. Vocês ainda não se conhecem.")

    def empresas_mensagens():
        """As mensagens da Bia. Fora do GranaGo, ela se apresenta."""
        inicio = [] if current_route() == "startup" else [__("Oi! Aqui é a Bia, eu uso o GranaGo. Me falaram do seu estágio no campus.")]
        return inicio + [
            __("O GranaGo me mostrou um lembrete de consulta médica."),
            __("Eu nunca contei isso pro aplicativo!"),
            __("Vc conhece alguém que possa me ajudar a descobrir de onde saiu?"),
        ]

    def empresas_recado():
        """(nome, texto) de quem ficou de fora no último caso, ou None."""
        if not store.empresas_feitos:
            return None
        cid = next(c for c in EMPRESAS_GENTE if c not in store.empresas_feitos[-1]["dupla"])
        nome, soube, pensou = EMPRESAS_RECADOS[cid]
        if empresas_reuniu(cid):
            return (empresas_nome(cid), __(EMPRESAS_RECADO_VOLTA) + __(pensou))
        return (empresas_nome(cid), ("" if EMPRESAS_GENTE[cid]["rota"] == current_route() else __(nome)) + __(soube) + __(pensou))

    def empresas_chegada(cid):
        """Como a pessoa cumprimenta: de volta a outra reunião, da sua rota, ou se apresentando."""
        fala = "volta" if empresas_reuniu(cid) else "oi" if EMPRESAS_GENTE[cid]["rota"] == current_route() else "prazer"
        return finais_txt(EMPRESAS_GENTE[cid][fala])

    def empresas_regrar(parte, valor):
        setattr(store, "empresas_" + parte, valor)
        renpy.restart_interaction()

    def empresas_chamar_quem(cid):
        lista = store.empresas_dupla
        store.empresas_dupla = [c for c in lista if c != cid] if cid in lista else (lista + [cid])[:2]

    def empresas_ordem():
        return [c for c in EMPRESAS_GENTE if c in store.empresas_dupla]

    def empresas_leitor(n):
        """Quem explica a linha: a pessoa daquela empresa, ou a Valéria no lugar dela."""
        dono = next(c for c, d in EMPRESAS_GENTE.items() if d["rota"] == EMPRESAS_REGISTRO[n][1])
        return dono if dono in store.empresas_dupla else "co_mentora"

    def empresas_ler(n):
        store.empresas_linha = n
        if n not in store.empresas_vistas:
            store.empresas_vistas = store.empresas_vistas + [n]

    def empresas_recomecar():
        store.empresas_dupla, store.empresas_vistas, store.empresas_linha = [], [], None
        store.empresas_quem, store.empresas_ja = None, None

    EMPRESAS_CORES = {"saude": "#2563eb", "startup": "#5b3bc4"}

style empresas_linha is button:
    background Solid("#f4f0e6")
    hover_background pal_caixa("#fff5c7", "#99ccff", 5)
    selected_background Solid("#ffe08a")
    selected_hover_background pal_caixa("#fff5c7", "#99ccff", 5)
    hover_foreground rw_marcas("#202d33", foco=True)
    padding (34, 14, 24, 14)
    xsize 1234

style empresas_cartao is painel_botao:
    padding (26, 24)
    selected_padding (26, 24)
    selected_foreground None
    selected_hover_foreground rw_marcas("#ffffff", foco=True)

label empresas_caso:
    $ renpy.dynamic("emp_a", "emp_b", "emp_c", "emp_fala", "emp_relogio", "emp_voltar")
    $ emp_voltar = False
    $ emp_relogio = (game_hour, game_minute, show_clock)
    $ empresas_recomecar()
    window hide
    call screen empresas_chamar
    if _return == "voltar":
        window auto
        return
    if len(empresas_dupla) != 2:
        # Retorno padrão de ferramenta: segue com as duas primeiras.
        $ empresas_dupla = list(EMPRESAS_GENTE)[:2]
    $ emp_a, emp_b = empresas_ordem()
    window auto

    $ show_clock = False
    $ set_time(11, 0)
    if "co_mentora" in empresas_dupla:
        scene bg torre_cab_dia
        with fade
        "{i}No dia seguinte, vocês se encontram na torre do Grupo Vértice.{/i}"
    else:
        scene bg startup_sala_vidro_dia
        with fade
        "{i}No dia seguinte, vocês se encontram no casarão do GranaGo.{/i}"
    $ config.show(emp_a + " neutral", at_list=[planos_pessoa(620, 1240, 0.70)])
    $ config.show(emp_b + " neutral", at_list=[planos_pessoa(1320, 1240, 0.70)])
    with dissolve
    $ emp_c = [emp_a, emp_b]
    while emp_c:
        $ emp_fala = empresas_chegada(emp_c[0])
        $ renpy.say(getattr(store, emp_c[0]), "[emp_fala]")
        $ emp_c = emp_c[1:]
    "{i}O registro está aberto na tela. São cinco linhas, das 08:00 às 08:04.{/i}"
    $ renpy.hide(emp_a)
    $ renpy.hide(emp_b)
    window hide
    call screen empresas_registro
    window auto

label empresas_regra_escrever:
    window hide
    call screen empresas_regra
    window auto
    if empresas_quem is None or empresas_ja is None:
        $ empresas_quem, empresas_ja = "autorizacao", "contar"
    $ emp_a, emp_b = empresas_ordem()
    $ config.show(emp_a + " thinking", at_list=[planos_pessoa(620, 1240, 0.70)])
    $ config.show(emp_b + " thinking", at_list=[planos_pessoa(1320, 1240, 0.70)])
    with dissolve
    $ emp_fala = finais_txt(EMPRESAS_CUSTO[emp_a][empresas_quem])
    $ renpy.say(getattr(store, emp_a), "[emp_fala]")
    $ emp_fala = finais_txt(EMPRESAS_CUSTO[emp_b][empresas_quem])
    $ renpy.say(getattr(store, emp_b), "[emp_fala]")

    $ set_time(17, 40)
    scene bg startup_coworking_tarde
    $ config.show(emp_a + " neutral", at_list=[planos_pessoa(420, 1240, 0.66)])
    $ config.show(emp_b + " neutral", at_list=[planos_pessoa(1500, 1240, 0.66)])
    show st_estudante thinking at planos_pessoa(960, 1240, 0.68)
    with fade
    if emp_voltar:
        "{i}A Bia ainda está na mesma mesa. Ela vira o celular para vocês e lê de novo.{/i}"
    else:
        "{i}Depois das cinco, a Bia encontra vocês no casarão. Ela abre o celular antes de sentar.{/i}"
    if empresas_quem == "autorizacao":
        show st_estudante positive
    $ emp_fala = finais_txt(EMPRESAS_BIA_QUEM[empresas_quem])
    st_estudante "[emp_fala]"
    if empresas_ja == "contar":
        show st_estudante positive
    else:
        show st_estudante thinking
    $ emp_fala = finais_txt(EMPRESAS_BIA_JA[empresas_ja])
    st_estudante "[emp_fala]"
    menu (tipo="conversa"):
        "Vamos deixar assim.":
            $ emp_voltar = False
        "Dá para mexer mais na regra.":
            $ emp_voltar = True
    if emp_voltar:
        if empresas_quem == "autorizacao" and empresas_ja == "contar":
            st_estudante "Mexer no quê? Tá, me mostra. Eu espero aqui."
        else:
            st_estudante "Dá? Então mexe. Eu espero aqui."
        if "co_mentora" in empresas_dupla:
            scene bg torre_cab_dia
        else:
            scene bg startup_sala_vidro_dia
        with fade
        jump empresas_regra_escrever
    if empresas_quem == "autorizacao" and empresas_ja == "contar":
        st_estudante "Vou contar pra Joana. Ela também usa e nunca olhou essas coisas."
    else:
        st_estudante "Tá. Pelo menos agora eu sei de onde veio."
    $ empresas_feitos = empresas_feitos + [{"dupla": empresas_ordem(), "quem": empresas_quem, "ja": empresas_ja}]
    $ game_hour, game_minute, show_clock = emp_relogio
    scene bg quarto_noite
    with fade
    return

# ---------------- quem chamar ----------------

screen empresas_chamar():
    modal True
    zorder 90
    $ maior = texto_maior_ativo()
    $ completa = len(empresas_dupla) == 2
    key "game_menu" action Return("voltar")
    add Solid("#05080cb8")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xysize (1640, 960)
        vbox:
            spacing 14
            text _("Quem pode ajudar a Bia?") style "nb_titulo"
            text __("Escolha duas pessoas. Rotas que você já concluiu: {rotas}.").format(rotas=finais_lista(__(EMPRESAS_ROTAS[r]) for r in empresas_rotas())):
                style "nb_texto"
                size epi_tam(24)
                xmaximum 1540
                id "empresas_rotas"
                substitute False
            hbox:
                spacing 22
                for cid, dados in EMPRESAS_GENTE.items():
                    $ marcada = cid in empresas_dupla
                    button:
                        style "empresas_cartao"
                        xysize (500, 640)
                        id ("empresas_" + cid)
                        selected marcada
                        sensitive (marcada or not completa)
                        action Function(ui_manter_tela, empresas_chamar_quem, cid)
                        alt ("%s, %s. %s %s%s" % (empresas_nome(cid), __(dados["onde"]), __(dados["sabe"]), empresas_situacao(cid), (" " + __("Escolhida.")) if marcada else ""))
                        vbox:
                            spacing 10
                            fixed:
                                xysize (448, 270)
                                add Transform(AMIGOS_DATA[cid]["portrait"], xysize=(448, 270), fit="contain", alpha=1.0 if (marcada or not completa) else 0.45) align (0.5, 1.0)
                                if marcada:
                                    add rw_placa_redonda("#ffffff", 60) align (1.0, 0.0)
                                    add rw_icone("visto", "#285a85", 40) align (1.0, 0.0) offset (-10, 10)
                            text empresas_nome(cid) style "nb_texto" size epi_tam(32) bold True substitute False
                            text __(dados["onde"]) style "nb_texto" size epi_tam(23) substitute False
                            text __(dados["sabe"]) style "nb_texto" size epi_tam(23) xmaximum 448 substitute False
                            text empresas_situacao(cid) style "nb_texto" size epi_tam(20) xmaximum 448 substitute False
            hbox:
                xalign 1.0
                spacing 20
                textbutton _("Agora não"):
                    style "painel_botao"
                    id "empresas_voltar"
                    action Return("voltar")
                textbutton _("Reunir as duas pessoas"):
                    style "painel_principal"
                    id "empresas_reunir"
                    sensitive completa
                    action Return(True)

# ---------------- o registro ----------------

screen empresas_registro():
    modal True
    zorder 90
    $ achou = EMPRESAS_FALTOU in empresas_vistas
    $ leitor = empresas_leitor(empresas_linha) if empresas_linha is not None else empresas_ordem()[-1]
    # Quem explica aparece ao lado, com o nome na fala.
    add Transform(renpy.displayable(leitor + " neutral"), zoom=0.72) anchor (0.5, 1.0) pos (1650, 1240)
    frame:
        style "nb_painel"
        pos (60, 40)
        xysize (1330, 1000)
        vbox:
            spacing 12
            text _("O caminho do lembrete") style "nb_titulo"
            text _("Em qual linha faltou perguntar à Bia? Abra uma linha para ouvir.") style "nb_texto" size epi_tam(24) xmaximum 1234
            for n, (hora, rota, texto) in enumerate(EMPRESAS_REGISTRO):
                $ onde = _("Clínica") if rota == "saude" else _("GranaGo")
                $ vista = n in empresas_vistas
                button:
                    style "empresas_linha"
                    id ("empresas_linha_%d" % n)
                    selected empresas_linha == n
                    action Function(ui_manter_tela, empresas_ler, n)
                    alt ("%s, %s. %s%s" % (hora, __(onde), __(texto), ", " + __("já ouvida") if vista else ""))
                    fixed:
                        fit_first True
                        fixed:
                            xsize 1190
                            yfit True
                            text hora style "nb_documento_texto" size epi_tam(25) bold True substitute False
                            text __(onde) style "nb_documento_texto" size epi_tam(25) xpos 120 color EMPRESAS_CORES[rota] bold True substitute False
                            text __(texto) style "nb_documento_texto" size epi_tam(25) xpos 300 xmaximum 830 substitute False
                        add Solid(EMPRESAS_CORES[rota], xsize=12) xpos -34 yalign 0.5 ysize 50
                        if vista:
                            add rw_icone("visto", "#202d33", 28) align (1.0, 0.5)
            frame:
                style "nb_cartao"
                yminimum 150
                vbox:
                    spacing 6
                    text empresas_nome(leitor) style "nb_secao" size epi_tam(26) substitute False id "empresas_leitor"
                    text (__(EMPRESAS_LEITURA[leitor][empresas_linha]) if empresas_linha is not None else __("Comece pela linha que você achar mais estranha.")):
                        style "nb_texto"
                        size epi_tam(26)
                        xmaximum 1170
                        id "empresas_leitura"
                        substitute False
            textbutton _("Combinar a nova regra"):
                style "painel_principal"
                xalign 1.0
                id "empresas_combinar"
                sensitive achou
                action Return(True)

# ---------------- a regra ----------------

screen empresas_regra():
    modal True
    zorder 90
    $ pronta = empresas_quem is not None and empresas_ja is not None
    add Solid("#05080c70")
    frame:
        style "nb_painel"
        pos (60, 40)
        xysize (1080, 1000)
        vbox:
            spacing 16
            text _("A nova regra") style "nb_titulo"
            text _("A clínica pode mandar lembrete para outro aplicativo?") style "nb_secao" size epi_tam(27) xmaximum 984
            for chave, texto in EMPRESAS_QUEM:
                textbutton __(texto):
                    style "painel_botao"
                    xsize 984
                    text_size epi_tam(26)
                    id ("empresas_quem_" + chave)
                    selected empresas_quem == chave
                    action Function(ui_manter_tela, empresas_regrar, "quem", chave)
            null height 6
            text _("E o que já foi mandado?") style "nb_secao" size epi_tam(27)
            for chave, texto in EMPRESAS_JA:
                textbutton __(texto):
                    style "painel_botao"
                    xsize 984
                    text_size epi_tam(26)
                    id ("empresas_ja_" + chave)
                    selected empresas_ja == chave
                    action Function(ui_manter_tela, empresas_regrar, "ja", chave)
            null height 6
            textbutton _("Mostrar para a Bia"):
                style "painel_principal"
                xalign 1.0
                id "empresas_fechar"
                sensitive pronta
                action Return(True)
    # O fundo já escureceu ali em cima: o véu do aparelho cobriria a coluna de escolhas.
    use celular_corpo(0.79, veu=False, papel=AlphaMask(Fixed(Solid("#e8ecef"), Solid("#3b4a5c", ysize=110), xysize=(612, 1008)), "gui/celular/mascara.png")):
        text _("O celular da Bia") style "cel_texto" size epi_tam(27) bold True pos (34, 44)
        vbox:
            pos (26, 134)
            xsize 560
            spacing 14
            if empresas_quem is None:
                use empresas_aviso(None, _("Escolha a primeira parte da regra e veja aqui como fica."))
            else:
                text _("Da próxima vez") style "cel_escuro" size epi_tam(23) bold True
                if empresas_quem == "autorizacao":
                    use empresas_aviso("GranaGo", _("A sua clínica quer mostrar lembretes de consulta aqui. Você permite?"), (_("Permitir"), _("Não permitir")))
                elif empresas_quem == "aviso":
                    use empresas_aviso("GranaGo", _("Consulta na quinta, 14h. Enviado pela sua clínica."))
                else:
                    use empresas_aviso(None, _("Nenhum lembrete."))
            if empresas_ja is not None:
                text _("Sobre o que já foi mandado") style "cel_escuro" size epi_tam(23) bold True
                if empresas_ja == "contar":
                    use empresas_aviso(_("Clínica"), _("Enviamos um lembrete ao GranaGo sem a sua autorização. Ele já foi apagado."))
                elif empresas_ja == "apagar":
                    use empresas_aviso(None, _("O lembrete antigo sumiu, sem explicação."))
                else:
                    use empresas_aviso("GranaGo", _("Consulta na quinta, 14h. Lembrete antigo, ainda aqui."))

# Um aviso na tela da Bia. Sem remetente, é só o que ela vê: nada, ou uma falta.
screen empresas_aviso(quem, texto, botoes=()):
    frame:
        style "empty"
        background rw_placa("#ffffff" if quem else "#d8dde3")
        padding (22, 16)
        xsize 560
        vbox:
            spacing 8
            if quem:
                text __(quem) style "cel_escuro" size epi_tam(23) bold True substitute False
            text __(texto) style "cel_escuro" size epi_tam(24) xmaximum 516 substitute False
            if botoes:
                hbox:
                    spacing 12
                    for b in botoes:
                        frame:
                            style "empty"
                            background rw_placa("#ffffff", "#5b3bc4")
                            padding (18, 8)
                            text __(b) style "cel_escuro" size epi_tam(21) color "#3f2791" substitute False
