# Cadastro do sistema antigo do ambulatório, o mesmo que C07 abre no notebook (app_sa_velho).
# Usado na ligação da semana 1 (H15) e na tarde no balcão da semana 2 (J02).
# A ordem dos campos é a das duas primeiras linhas de APP_SA_LINHAS (documento, lá, é o CPF).
define SA_BALCAO_CAMPOS = (
    (("nome", _("Nome")), ("mae", _("Nome da mãe"))),
    (("nascimento", _("Data de nascimento")), ("cpf", _("CPF"))),
)

# J02: o que a pessoa copiou, por onde saiu, o que apontou depois e o que o Salvar disse que falta.
default sa_balcao_ficha = {}
default sa_balcao_faltam = []
default sa_balcao_saida = ""
default sa_balcao_ponto = ""

define SA_BALCAO_CARTAO = {"nome": "Ivo", "nascimento": "12/08/1951", "mae": "Dalva"}
define SA_BALCAO_REQUISITOS = {
    "cpf": _("Salvar a ficha sem CPF e marcar que ele está pendente."),
    "aviso": _("Guardar o que já foi digitado quando a sessão terminar."),
    "papel": _("Mostrar quem ficou com o cadastro por terminar."),
}

init python:
    def sa_balcao_nomes(campos):
        nomes = {campo: nome for linha in SA_BALCAO_CAMPOS for campo, nome in linha}
        return ", ".join(__(nomes[c]) for c in campos)

    def sa_balcao_copiar(campo):
        store.sa_balcao_ficha = dict(sa_balcao_ficha, **{campo: SA_BALCAO_CARTAO[campo]})
        store.sa_balcao_faltam = []

    def sa_balcao_salvar():
        store.sa_balcao_faltam = [c for linha in SA_BALCAO_CAMPOS for c, nome in linha if not sa_balcao_ficha.get(c)]

    def sa_balcao_aviso():
        if not sa_balcao_faltam:
            return ""
        return __("Não foi possível salvar. Falta: {campos}.").format(campos=sa_balcao_nomes(sa_balcao_faltam))

style sa_balcao_ponto is button:
    background None
    hover_background rw_placa("#fff3cd", "#1d4ed8", foco=True)
    insensitive_background None
    padding (14, 10)

# ficha: o que está escrito. pontos: {parte da tela: valor devolvido}; sem ponto, a parte só se lê.
screen sa_sistema_antigo(ficha={}, aviso="", pontos={}, salvar=None):
    $ tam = 32 if texto_maior_ativo() else 26
    frame:
        background Solid("#d5dbe2")
        padding (0, 0)
        xsize 860
        vbox:
            frame:
                background Solid("#4c6076")
                padding (18, 8)
                xfill True
                ysize (tam + 28)
                text _("Cadastro de pacientes") style "byebyefumo_marca" size tam
                text "_  □  ×" style "byebyefumo_marca" size tam xalign 1.0 alt ""
            frame:
                background Solid("#eef1f4")
                padding (16, 16)
                xfill True
                vbox:
                    spacing 8
                    button:
                        style "sa_balcao_ponto"
                        id "sa_ponto_ficha"
                        xfill True
                        alt _("A ficha")
                        default_focus ("ficha" in pontos)
                        action (Return("ficha") if "ficha" in pontos else None)
                        vbox:
                            spacing 6
                            for linha in SA_BALCAO_CAMPOS:
                                hbox:
                                    spacing 14
                                    for campo, nome in linha:
                                        button:
                                            style "sa_balcao_ponto"
                                            id "sa_ponto_" + campo
                                            xsize 386
                                            alt (__(nome) + ": " + (ficha.get(campo) or __("vazio")))
                                            default_focus (campo in pontos)
                                            action (Return(campo) if campo in pontos else None)
                                            vbox:
                                                spacing 3
                                                text nome style "byebyefumo_texto" size (tam - 2)
                                                frame:
                                                    background pal_caixa("#ffffff", "#6c7c8d", 2)
                                                    padding (12, 7)
                                                    xfill True
                                                    text (ficha.get(campo) or " ") style "byebyefumo_texto" size tam
                    textbutton _("Salvar"):
                        style "app_sa_velho"
                        text_size tam
                        xoffset 14
                        id "sa_ponto_salvar"
                        insensitive_background Solid("#5b6c7e")
                        action (Return("salvar") if "salvar" in pontos else salvar)
            button:
                style "sa_balcao_ponto"
                id "sa_ponto_aviso"
                background (Solid("#fff3cd") if aviso else Solid("#bcc5cf"))
                insensitive_background (Solid("#fff3cd") if aviso else Solid("#bcc5cf"))
                padding (30, 14)
                xfill True
                action (Return("aviso") if "aviso" in pontos else None)
                text (aviso or _("Pronto")) style "byebyefumo_texto" size tam bold bool(aviso)

# Só apontar. "direita" é o lado da foto; quem mostrou a tela fica do outro.
screen sa_apontar(pedido, pontos, ficha={}, aviso="", papel="", direita=True):
    modal True
    $ tam = 32 if texto_maior_ativo() else 28
    vbox:
        xanchor (1.0 if direita else 0.0) xpos (1860 if direita else 60) ypos 110
        spacing 14
        frame:
            background rw_placa("#16212b")
            padding (26, 14)
            xsize 860
            text pedido style "hud_texto" size tam
        use sa_sistema_antigo(ficha, aviso, pontos)
        if papel:
            button:
                style "sa_balcao_papel"
                id "sa_ponto_papel"
                action Return("papel")
                text papel style "byebyefumo_texto" size (tam - 2)

style sa_balcao_papel is button:
    background Fixed(Solid("#f6e9a8"), Solid("#d9c46a", ysize=6))
    hover_background Fixed(Solid("#fff6c9"), Solid("#1d4ed8", ysize=6), Solid("#1d4ed8", ysize=6, yalign=1.0))
    padding (24, 18)

# O cartão no balcão e o cadastro ao lado.
screen sa_balcao_digitar():
    modal True
    use sa_balcao_mesa()

# A mesma mesa, só para olhar enquanto as pessoas falam.
screen sa_balcao_parado(vazia=False):
    use sa_balcao_mesa(False, vazia)

screen sa_balcao_mesa(ativa=True, vazia=False):
    $ tam = 32 if texto_maior_ativo() else 26
    if not vazia:
        frame:
            background Fixed(Solid("#fffdf4"), Solid("#d8cfae", ysize=8))
            padding (22, 26)
            pos (60, 120)
            xsize 500
            vbox:
                spacing 8
                text _("Cartão do posto") style "byebyefumo_titulo" size (tam + 4)
                text (_("Toque no que quer copiar.") if ativa else _("O Seu Ivo pôs no balcão.")) style "byebyefumo_meta" size (tam - 2)
                for campo in SA_BALCAO_CARTAO:
                    $ copiado = campo in sa_balcao_ficha
                    button:
                        style "byebyefumo_botao"
                        id "sa_cartao_" + campo
                        xfill True
                        selected copiado
                        insensitive_background None
                        default_focus (ativa and campo == list(SA_BALCAO_CARTAO)[0])
                        action (Function(ui_manter_tela, sa_balcao_copiar, campo) if ativa else None)
                        text (sa_balcao_nomes([campo]) + ": " + SA_BALCAO_CARTAO[campo]) style "byebyefumo_texto" size tam
                text _("CPF: não trouxe") style "byebyefumo_texto" color "#a3172b" size tam xoffset 20
    frame:
        background None
        padding (0, 0)
        pos (590, 120)
        use sa_sistema_antigo({} if vazia else sa_balcao_ficha, _("Sua sessão expirou. Entre de novo.") if vazia else sa_balcao_aviso(),
            salvar=(Return("sem_cpf") if len(sa_balcao_ficha) == len(SA_BALCAO_CARTAO) else Function(ui_manter_tela, sa_balcao_salvar)) if ativa else None)

# Folha de anotação com título, contexto e blocos (rótulo, linhas).
screen sa_folha(titulo, contexto, blocos, rodape="", x=1860):
    $ maior = texto_maior_ativo()
    $ tam = 30 if maior else 26
    frame:
        background Fixed(Solid("#fffdf4"), Solid("#d8cfae", ysize=8))
        # Com Texto maior, a folha aperta para terminar acima da caixa de fala.
        padding (40, 22 if maior else 34)
        xanchor 1.0 xpos x ypos (56 if maior else 90)
        xsize 800
        vbox:
            spacing (7 if maior else 12)
            text titulo style "byebyefumo_titulo" size (tam + 6)
            text contexto style "byebyefumo_meta" size (tam - 4 if maior else tam - 2)
            for rotulo, linhas in blocos:
                vbox:
                    spacing 6
                    text rotulo style "byebyefumo_texto" size tam bold True
                    for linha in linhas:
                        text linha style "byebyefumo_texto" size tam
            if rodape:
                add Solid("#d8cfae") xysize (720, 2)
                text rodape style "byebyefumo_texto" size tam
