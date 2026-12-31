# arquivo_sabado.rpy
# Semana 7, terça: a regra de sábado do SGC. Três fontes na sala do arquivo, tempo para duas, e o
# Jorge lembra metade. A decisão reaparece na janela da semana 8 (co_18).
# A regra só segura chamado novo: a rotina das 72 h olha os que já entraram e não passa por ela.

# Fontes abertas, na ordem: "codigo", "caderno" ou "chamado".
default co_arquivo_lidas = []
# "rever" (mantida, com motivo e data), "manter" ou "tirar". Vazio: ainda não passou pela cena.
default co_regra_sabado = ""
default co_regra_silencio = False

init python:
    CO_ARQUIVO_FONTES = (
        ("codigo", _("Código, 2014"), _("-- Segura chamado novo aberto no sábado, de 0h às 4h. Libera às 8h.\n-- A rotina das 72 h não passa por aqui.\n-- PROVISÓRIO. Não tirar sem falar com o [NOME_CO_LEGADO].")),
        ("caderno", _("Caderno do [NOME_CO_LEGADO]"), _("“Sábado: segurar por causa do backup.”\n\nA última palavra está riscada e escrita de novo.")),
        ("chamado", _("Chamado antigo, 2014"), _("Aberto às 2h15 de um sábado, durante uma janela. O sistema voltou ao estado anterior às 3h.\n\n{b}O chamado sumiu junto.{/b} Reaberto na segunda, por telefone.")),
    )

    def co_arquivo_abrir(fonte):
        if fonte in store.co_arquivo_lidas or len(store.co_arquivo_lidas) >= 2:
            return False
        store.co_arquivo_lidas = store.co_arquivo_lidas + [fonte]
        return True

    def co_regra_documento():
        nomes = {f[0]: renpy.substitute(__(f[1])) for f in CO_ARQUIVO_FONTES}
        decisao = {"rever": _("Mantida. Motivo escrito, rever em março."), "manter": _("Mantida. Ninguém escreveu o motivo."),
                   "tirar": _("Retirada na mesma RFC do Compasso.")}[store.co_regra_sabado]
        motivo = (_("Em 2014, um chamado aberto durante uma janela sumiu numa volta de versão.") if "chamado" in store.co_arquivo_lidas else
                  _("Em dúvida. O caderno fala em backup, e o [NOME_CO_LEGADO] não confirmou."))
        return {"id": "co_doc_regra_sabado", "rota": "corporativo", "titulo": _("Compasso · Regra de sábado, 0h às 4h"),
            "origem": _("Sala do arquivo"), "estado": _("Semana 7"), "corpo": __(decisao),
            "linhas": [(_("Por que a regra existe"), __(motivo)),
                       (_("Fontes que você leu"), __(" e ").join(nomes[f] for f in store.co_arquivo_lidas)),
                       (_("Ficou fechada"), ", ".join(nomes[f[0]] for f in CO_ARQUIVO_FONTES if f[0] not in store.co_arquivo_lidas))],
            "limite": _("A regra segura só chamado novo. Os que já estavam na fila seguem a rotina das 72 h.")}

# Os três papéis sobre a sala. O que já foi aberto fica aberto; o terceiro continua fechado.
screen co_arquivo_fontes():
    modal True
    zorder 60
    $ tam = 34 if texto_maior_ativo() else 29
    $ abertas = len(co_arquivo_lidas)
    add Solid("#05080b99")
    frame:
        style "nb_painel"
        pos (70, 60)
        padding (26, 14)
        text _("Dá tempo de ler duas. Você abriu [abertas] de 2.") style "nb_secao" size tam
    for i, (fonte, titulo, corpo) in enumerate(CO_ARQUIVO_FONTES):
        $ lida = fonte in co_arquivo_lidas
        fixed:
            pos (70 + i * 610, 190)
            xysize (560, 480)
            at Transform(rotate=(-1.5, 1.0, -0.6)[i], rotate_pad=False)
            # Aberto, o papel continua sendo o mesmo botão: o foco fica nele e a leitura em voz diz o texto.
            button:
                id ("co_fonte_" + fonte)
                xysize (560, 480)
                padding ((30, 26) if lida else (0, 0))
                background (pal_caixa("#fffcf4", "#5e5444", 3) if lida else pal_caixa("#d9b98a", "#5e4526", 3))
                hover_background (pal_caixa("#fffcf4", "#285a85", 8) if lida else pal_caixa("#ecd0a6", "#285a85", 8))
                insensitive_background pal_caixa("#a48e70", "#5e4526", 3)
                sensitive (lida or abertas < 2)
                default_focus (i == 0)
                action (NullAction() if lida else Function(ui_manter_tela, co_arquivo_abrir, fonte))
                alt (renpy.substitute(__(titulo)) + ". " + (renpy.substitute(__(corpo)) if lida else __("Abrir") if abertas < 2 else __("Ficou fechado")))
                if lida:
                    vbox:
                        spacing 16
                        text titulo style "nb_documento_titulo" size (tam + 4)
                        text corpo style "nb_documento_texto" size tam xmaximum 500
                else:
                    vbox:
                        align (0.5, 0.5)
                        spacing 26
                        text titulo style "nb_documento_titulo" size (tam + 8) xalign 0.5 xmaximum 470 textalign 0.5
                        text (_("Abrir") if abertas < 2 else _("Ficou fechado")) style "nb_documento_texto" size tam xalign 0.5
    textbutton _("Perguntar ao [NOME_CO_LEGADO]"):
        id "co_arquivo_jorge"
        style "painel_principal"
        text_size (tam + 2)
        align (0.5, 0.82)
        sensitive (abertas == 2)
        action Return(True)

label co_17b_arquivo:
    $ disponivel_co_legado = False
    $ cena_dia("terca")
    $ set_time(17, 0)
    $ cam25_corta()
    scene bg compasso_escritorio_telas_tarde
    show co_dev mesa_thinking at corp_mesa(1010, 230, 0.44)
    with fade
    $ corp_foco("co_dev", 1.12, t=3.0)
    "{i}Terça-feira, cinco da tarde. [NOME_CO_DEV] roda a regressão da abertura de chamados, e uma linha sai diferente das outras.{/i}"
    co_dev "Achei uma regra no SGC que segura todo chamado novo aberto na madrugada de sábado. Só solta às oito."
    show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)
    co_dev "Quem abre às duas espera seis horas. Tô pensando em tirar essa trava."
    $ cam25_sai()
    menu (tipo="trabalho"):
        "O que você diz?"
        "Antes, me ajuda a descobrir por que ela existe?":
            co_dev "Tá. Se tem papel sobre isso, tá no arquivo. Dá pra ler duas coisas antes de o [NOME_CO_LEGADO] ir embora."
        "Pode tirar. Se fizer falta, volta.":
            show co_dev mesa_serious at corp_mesa(1010, 230, 0.44)
            co_dev "Bora... Ih. A [NOME_CO_QUALIDADE] vai perguntar o motivo, e eu não tenho nenhum pra dar."
            co_dev "Vamos no arquivo. Dá pra ler duas coisas antes de o [NOME_CO_LEGADO] ir embora."

    $ set_time(17, 40)
    $ cam25_corta()
    scene bg sala_arquivo_tarde
    show co_dev neutral at corp_chega(1180, 0.50)
    with fade
    $ corp_foco(0.36, 1.12, t=4.0, y=0.42, desfoque=0)
    "{i}Na sala do arquivo, vocês acham três coisas com “sábado” escrito: uma folha de código, um caderno do [NOME_CO_LEGADO] e um chamado impresso.{/i}"
    hide co_dev
    with dissolve
    $ cam25_sai(0)
    window hide
    call screen co_arquivo_fontes
    window auto

    $ set_time(18, 0)
    scene bg sala_arquivo_mesa
    show co_legado thinking at corp_pos(800, 0.62)
    with corte_de_plano
    $ corp_foco("co_legado", 1.14, t=2.6)
    "{i}[NOME_CO_LEGADO] chega com a caneca de 2008 e olha primeiro as datas.{/i}"
    co_legado "Isso é do backup. Ou era. Faz tempo, viu."

label co_17b_arquivo_decidir:
    $ cam25_sai()
    menu (tipo="conversa"):
        "O que vocês fazem com a regra de sábado?"
        "(Ficar em silêncio.)" if not co_regra_silencio:
            $ co_regra_silencio = True
            $ corp_foco("co_legado", 1.22, t=2.4, desfoque=4.0)
            "{i}Você espera. Ele vira uma folha, volta e passa o dedo na data.{/i}"
            if "chamado" in co_arquivo_lidas:
                show co_legado serious at corp_pos(800, 0.62)
                co_legado "...Não. O backup era de domingo. Foi um chamado que sumiu numa volta de versão. Fui eu que prometi que não sumia mais nenhum."
            else:
                co_legado "...Era backup? Olha, eu escrevi isso com sono. Pode ter sido outra coisa."
            jump co_17b_arquivo_decidir
        "Manter, com o motivo escrito e data para rever.":
            $ co_regra_sabado = "rever"
            show co_legado neutral at corp_pos(800, 0.62)
            if "chamado" in co_arquivo_lidas:
                co_legado "Põe março. Eu ainda estou aqui no comecinho, e quem for rever tem para quem perguntar."
            else:
                co_legado "Então escreve que o motivo está em dúvida. Se escrever backup, daqui a dez anos alguém acredita."
        "Manter do jeito que está.":
            $ co_regra_sabado = "manter"
            show co_legado neutral at corp_pos(800, 0.62)
            co_legado "Fica, então. Está aí há dez anos e nunca reclamou."
        "Tirar a regra.":
            $ co_regra_sabado = "tirar"
            show co_legado serious at corp_pos(800, 0.62)
            if "chamado" in co_arquivo_lidas:
                co_legado "Tira. Mas, se tiver volta no sábado, alguém confere o que abriram no meio. Eu já perdi um assim."
            else:
                co_legado "Tirar eu tiro. Só não sei dizer o que vai fazer falta."

    show co_dev neutral at corp_chega(1210, 0.54)
    with dissolve
    $ corp_foco("co_dev", 1.12)
    if co_regra_sabado == "tirar":
        co_dev "Vai na RFC de quinta, então. No sábado eu fico de olho nos chamados da madrugada."
    elif co_regra_sabado == "rever":
        co_dev "Já escrevi do lado da regra. Agora tem data e tem dono."
    else:
        co_dev "Beleza. O próximo que achar isso vai fazer a mesma pergunta, mas beleza."
    "{i}O papel que ninguém abriu volta para a caixa.{/i}"
    hide co_legado
    hide co_dev
    with dissolve
    $ cam25_sai()
    return

# Semana 8, sábado: um chamado aberto às 2h15. A volta da carga começa por volta das 2h30, depois dele.
label co_18_regra_sabado:
    if not co_regra_sabado:
        return
    $ set_time(3, 10)
    if co_regra_sabado == "tirar":
        "{i}Às 2h15, durante a janela, alguém do plantão abriu um chamado. Sem a regra de sábado, ele entrou direto na fila.{/i}"
        if co_ensaio_reversao == "marca":
            "{i}A volta pela marca não mexeu nele. Vocês conferem campo por campo e perdem vinte minutos nisso.{/i}"
            co_dev "Tá inteiro. Mas eu só relaxei depois de conferir."
        else:
            "{i}O relato tinha entrado na tabela que foi restaurada, e sumiu na volta. Só o número ficou. Você liga para o plantão e anota tudo de novo.{/i}"
            if co_ensaio_reversao == "pausa":
                co_dev "Pô, a gente parou a rotina, mas o pessoal do plantão continuou abrindo chamado. Era por isso que a regra segurava os novos!"
            else:
                co_dev "Era isso que a regra segurava. Agora eu entendi."
    else:
        "{i}Às 2h15, durante a janela, alguém do plantão abriu um chamado. A regra de sábado guardou o pedido fora da fila. Às oito ele entra, inteiro.{/i}"
        if co_regra_sabado == "rever" and "chamado" not in co_arquivo_lidas:
            co_dev "Tá aqui, ó. O pedido entra às oito. A regra a gente deixou pra conferir em março."
        elif co_regra_sabado == "rever":
            co_dev "Tá escrito aqui do lado por que ele fica preso. Nem precisei acordar ninguém."
        else:
            co_dev "Tem um chamado preso aqui. É a regra de sábado, né? Podia ter um bilhete explicando."
    window hide
    call screen av_documento_tela(co_regra_documento())
    window auto
    return
