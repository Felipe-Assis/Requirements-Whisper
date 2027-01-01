# Semana 4 do GranaGo (st_13): o duplicado no notebook do Otávio.
# Fase "rastro": a pessoa escolhe onde o sinal cai num envio de café.
# Fase "correcao": cada correção roda contra três situações, com total
# obtido e esperado escritos. Tudo é simulado em centavos; nada vai à rede.
# A primeira rodada grava a decisão st_d13_idempotencia (st_decidir só conta a
# primeira tentativa). O estado da bancada é de tela: um load reabre do zero.

init python:
    ST_FLUXO_CORRECOES = [
        ("bloquear", _("Bloquear sem internet")),
        ("apagar", _("Apagar mesmo valor e data")),
        ("id", _("Id criado no celular")),
    ]
    ST_FLUXO_SITUACOES = [
        ("tunel", _("Túnel: um café, a resposta se perde")),
        ("dois_cafes", _("Dois cafés de R$ 5 no mesmo dia")),
        ("bandejao", _("Bandejão sem sinal: R$ 13")),
    ]
    # situação -> (total esperado, {correção: (total obtido, motivo)})
    _ST_FLUXO_TABELA = {
        "tunel": (500, {
            "bloquear": (1000, _("O envio saiu com sinal; o app reenvia e o servidor grava de novo.")),
            "apagar": (500, _("A cópia some porque tem o mesmo valor e a mesma data.")),
            "id": (500, _("O servidor já conhece o id e devolve a mesma resposta.")),
        }),
        "dois_cafes": (1000, {
            "bloquear": (1000, _("Os dois foram lançados com sinal.")),
            "apagar": (500, _("O segundo café legítimo é apagado: mesmo valor, mesma data.")),
            "id": (1000, _("Dois lançamentos, dois ids: os dois ficam.")),
        }),
        "bandejao": (1300, {
            "bloquear": (0, _("O app não deixa salvar; a Bia esquece o gasto.")),
            "apagar": (1300, _("Fica no celular e sobe quando o sinal volta.")),
            "id": (1300, _("Fica no celular com o id e sobe uma vez só.")),
        }),
    }

    def st_fluxo_simular(correcao, situacao):
        """(passou, obtido, esperado, motivo) de uma correção numa situação."""
        esperado, por_correcao = _ST_FLUXO_TABELA[situacao]
        obtido, motivo = por_correcao[correcao]
        return (obtido == esperado, obtido, esperado, motivo)

    def st_fluxo_rastro(corte):
        """Um café de R$ 5 salvo com o sinal caindo na ida, na volta ou em lugar nenhum."""
        if corte == "ida":
            return {
                "pedido": _("cortado na ida; o servidor não recebeu"),
                "resposta": _("nenhuma; o app reenvia quando o sinal volta"),
                "banco": [500],
            }
        if corte == "volta":
            return {
                "pedido": _("chegou ao banco"),
                "resposta": _("perdida na volta; o app reenvia"),
                "banco": [500, 500],
            }
        return {
            "pedido": _("chegou ao banco"),
            "resposta": _("confirmada"),
            "banco": [500],
        }


label st_fluxo_bancada(fase):
    $ renpy.dynamic("rw_audio_activity")
    $ rw_audio_activity = True
    window hide
    call screen st_fluxo_notebook(fase)
    window auto
    return _return


# Ocioso em lilás para se separar da folha; marcado, foco e bloqueado seguem miudo_botao.
style st_fluxo_botao is miudo_botao:
    background Solid("#ddd3fb")
    padding (18, 10)

style st_fluxo_botao_text is miudo_botao_text


screen st_fluxo_botao(rotulo, acao, marcado=False, wid=None, sensivel=True, tam=26):
    button:
        id wid
        style "st_fluxo_botao"
        selected marcado
        sensitive sensivel
        action acao
        text rotulo style "st_fluxo_botao_text" size tam


screen st_fluxo_notebook(fase="rastro"):
    modal True
    zorder 130
    default corte = None
    default viu_volta = False
    default correcao = None
    default rodada_de = None
    default orientada = False
    $ tam = 32 if texto_maior_ativo() else 26
    $ pequeno = renpy.variant("small")
    $ largura = 1500 if pequeno else 1240
    key "game_menu" action Return(False)
    add Solid("#0b1016c8")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize largura
        padding (28, 24)
        vbox:
            spacing 14
            use produto_assinatura("startup", _("Notebook do Otávio · ambiente de teste · nenhum envio sai daqui"), tam)
            frame:
                style "miudo_documento"
                xfill True
                vbox:
                    spacing 12
                    if fase == "rastro":
                        text _("Registro daquele minuto") style "st_app_titulo" size tam
                        if st_viu_duplicado:
                            text _("19:40:12  POST /gastos  Lanche  R$ 7,00") style "miudo_meta" size (tam - 4)
                            text _("19:40:31  POST /gastos  Lanche  R$ 7,00") style "miudo_meta" size (tam - 4)
                        else:
                            text _("09:58:04  POST /gastos  Café de teste do Davi  R$ 5,00") style "miudo_meta" size (tam - 4)
                            text _("09:58:19  POST /gastos  Café de teste do Davi  R$ 5,00") style "miudo_meta" size (tam - 4)
                        null height 4
                        text _("Celular → Fila → Funções → Banco, e a resposta faz o caminho de volta.") style "st_app_texto" size tam
                        $ botoes = [(None, _("Salvar café R$ 5 sem corte"), "st_fluxo_corte_nenhum"),
                                    ("ida", _("Salvar e cortar na ida"), "st_fluxo_corte_ida"),
                                    ("volta", _("Salvar e cortar na volta"), "st_fluxo_corte_volta")]
                        if pequeno:
                            vbox:
                                spacing 8
                                for valor, rotulo, wid in botoes:
                                    use st_fluxo_botao(rotulo, [SetScreenVariable("corte", valor or "sem"), If(valor == "volta", SetScreenVariable("viu_volta", True))], corte == (valor or "sem"), wid, tam=tam)
                        else:
                            hbox:
                                spacing 10
                                box_wrap True
                                for valor, rotulo, wid in botoes:
                                    use st_fluxo_botao(rotulo, [SetScreenVariable("corte", valor or "sem"), If(valor == "volta", SetScreenVariable("viu_volta", True))], corte == (valor or "sem"), wid, tam=tam)
                        if corte is None:
                            text _("Escolha um envio. Cada um começa do banco vazio.") style "miudo_meta" size (tam - 4) id "st_fluxo_rastro_estado"
                        else:
                            $ r = st_fluxo_rastro(None if corte == "sem" else corte)
                            frame:
                                style "miudo_cartao"
                                xfill True
                                vbox:
                                    spacing 6
                                    text (_("Pedido: ") + r["pedido"]) style "st_app_texto" size tam id "st_fluxo_rastro_estado"
                                    text (_("Resposta: ") + r["resposta"]) style "st_app_texto" size tam
                                    text (_("Banco: ") + " · ".join(_("café ") + st_gastos_dinheiro(v) for v in r["banco"])) style "st_app_texto" size tam
                                    text (_("Total: ") + st_gastos_dinheiro(sum(r["banco"]))) style "st_app_titulo" size (tam + 4) id "st_fluxo_rastro_total"
                    else:
                        text _("Correção a testar") style "st_app_titulo" size tam
                        hbox:
                            spacing 10
                            box_wrap True
                            for cid, rotulo in ST_FLUXO_CORRECOES:
                                use st_fluxo_botao(rotulo, SetScreenVariable("correcao", cid), correcao == cid, "st_fluxo_corr_" + cid, tam=tam)
                        hbox:
                            spacing 10
                            use st_fluxo_botao(_("Rodar as três situações"), [SetScreenVariable("rodada_de", correcao), Function(ui_manter_tela, st_decidir, "st_d13_idempotencia", correcao == "id")], wid="st_fluxo_rodar", sensivel=(correcao is not None), tam=tam)
                            use st_fluxo_botao(_("Ver uma orientação"), [SetScreenVariable("orientada", True), Function(ui_manter_tela, aprendizagem_orientar, "st_d13_idempotencia")], orientada, "st_fluxo_orientar", tam=tam)
                        if orientada:
                            text _("Uma identidade criada no celular permite reconhecer o mesmo lançamento quando o envio se repete. Assim a sincronização pode evitar duplicatas mesmo após perda de sinal ou nova tentativa.") style "miudo_meta" size (tam - 4)
                        if rodada_de is None:
                            text _("Escolha uma correção e rode. Nada foi testado ainda.") style "miudo_meta" size (tam - 4) id "st_fluxo_placar"
                        else:
                            $ resultados = [(sid, rot, st_fluxo_simular(rodada_de, sid)) for sid, rot in ST_FLUXO_SITUACOES]
                            $ passou_tudo = all(res[0] for _sid, _rot, res in resultados)
                            text (__("Resultado de “{c}”: {n} de 3 passaram.").format(c=__(dict(ST_FLUXO_CORRECOES)[rodada_de]), n=sum(1 for _s, _r, res in resultados if res[0]))) style "st_app_texto" size tam id "st_fluxo_placar"
                            for sid, rot, res in resultados:
                                frame:
                                    style "miudo_cartao"
                                    xfill True
                                    padding (18, 10)
                                    vbox:
                                        spacing 4
                                        text ((_("Passou") if res[0] else _("Falhou")) + " · " + rot) style "st_app_texto" size tam bold True id ("st_fluxo_sit_" + sid)
                                        text (__("Total: {o} (esperado {e}). ").format(o=st_gastos_dinheiro(res[1]), e=st_gastos_dinheiro(res[2])) + __(res[3])) style "miudo_meta" size (tam - 4)
            hbox:
                xfill True
                use st_fluxo_botao(_("Sair da bancada"), Return(False), wid="st_fluxo_sair", tam=tam)
                if fase == "rastro":
                    if not viu_volta:
                        text _("Para seguir, corte na volta.") style "nb_dica" size (tam - 4) yalign 0.5 xalign 0.5
                    frame:
                        background None
                        padding (0, 0)
                        xalign 1.0
                        use st_fluxo_botao(_("Seguir a conversa"), Return("visto"), wid="st_fluxo_seguir", sensivel=viu_volta, tam=tam)
                else:
                    if rodada_de != "id":
                        text _("Leve ao Davi a correção que passar nas três.") style "nb_dica" size (tam - 4) yalign 0.5 xalign 0.5
                    frame:
                        background None
                        padding (0, 0)
                        xalign 1.0
                        use st_fluxo_botao(_("Levar para o Davi"), Return("id"), wid="st_fluxo_levar", sensivel=(rodada_de == "id"), tam=tam)
