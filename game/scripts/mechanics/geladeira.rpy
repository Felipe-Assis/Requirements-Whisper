# geladeira.rpy
# -------------------------------
# OS PAPÉIS DA GELADEIRA E O LETREIRO DA ABERTURA
# -------------------------------
# Papéis e caneta: images/abertura e fonts/mao, feitos por tools/arte/abertura.py. O texto é do jogo.

style mao_texto is default:
    font _letra_a_mao()
    color "#1f4fa8"

style papel_texto is nb_documento_texto:
    color "#26302e"

transform papel_chega:
    subpixel True
    alpha 0.0 yoffset 22
    easeout 0.35 alpha 1.0 yoffset 0

transform papel_parado:
    alpha 1.0 yoffset 0

transform papel_presa(x, y, z, giro):
    subpixel True anchor (0.5, 0.5) pos (x, y) zoom z rotate giro

init python:
    # Onde a escala fica presa em cada cozinha: centro, tamanho e giro do papel, em 1920x1080.
    GELADEIRA_LUGAR = {"manha": (1452, 452, 0.23, -3), "noite": (1712, 500, 0.27, -2)}

    def geladeira_na_mao():
        """Os papéis da porta estão grandes na tela? Então não ficam também na geladeira."""
        tela = renpy.get_screen("geladeira_papeis")
        if tela is None:
            return False
        # Antes do primeiro desenho, a tela só guarda os argumentos da chamada.
        quais = tela.scope["quais"] if "quais" in tela.scope else tela.scope["_args"][0]
        return not set(quais) <= {"contas", "contas_pagas"}

    def geladeira_prende(luz, papel="lista"):
        """Prende os papéis na camada que acompanha o fundo e só sai com geladeira_solta().
        papel: "lista" (por cima da escala), "nome" (escrito na escala) ou "nova" (a do epílogo)."""
        x, y, z, giro = GELADEIRA_LUGAR[luz]
        pecas = [At("images/abertura/escala_nova.webp" if papel == "nova" else "images/abertura/escala.webp", papel_presa(x, y, z, giro))]
        if papel != "lista":
            contorno = [(3, "#fdf8ea", 0, 0)] if papel == "nome" else []
            pecas.append(At(Text(louca_nome(), style="mao_texto", size=(64 if store.papel_louca == "inicial" else 42 if len(louca_nome()) <= 4 else 28), outlines=contorno, substitute=False),
                            papel_presa(x, y, 1.0, giro - 4)))
        if papel != "nova":
            pecas.append(At("images/abertura/lista.webp", papel_presa(x + (14 if papel == "lista" else -112), y + 10, z, 6)))
        renpy.show("geladeira_papel", what=ConditionSwitch("geladeira_na_mao()", Null(), "True", Fixed(*pecas)), layer="quarto")

    def geladeira_solta():
        renpy.hide("geladeira_papel", layer="quarto")

# Com nome, é o que quem joga escreveu na semana 2, por cima do código.
screen papel_escala(nome=""):
    fixed:
        xysize (500, 580)
        alt (__("Papel na geladeira: Escala da louça. À caneta, por cima do QR code: {nome}").format(nome=nome) if nome else __("Papel na geladeira: Escala da louça, com um QR code. Aponte o celular."))
        add "images/abertura/escala.webp"
        text _("Escala da louça") style "papel_texto" size 36 bold True xalign 0.5 ypos 66
        text _("Aponte o celular") style "papel_texto" size 30 xalign 0.5 ypos 446
        if nome:
            fixed:
                pos (30, 126) xysize (440, 300)
                text nome style "mao_texto" size (290 if papel_louca == "inicial" else 200 if len(nome) <= 4 else 140) outlines [(12, "#fdf8ea", 0, 0)] align (0.5, 0.5) substitute False at Transform(rotate=-7)

screen papel_lista(cafe=False):
    $ itens = [__("detergente"), __("esponja"), __("pão")] + ([__("café")] if cafe else [])
    fixed:
        xysize (390, 430)
        alt __("Lista de compras, escrita à mão: {itens}.").format(itens=", ".join(itens))
        add "images/abertura/lista.webp"
        for n, item in enumerate(itens):
            text item style "mao_texto" size 62 xpos 62 ypos (34 + 62 * n)

# A escala depois da semana 2: o nome grande, à caneta, e o código só no canto.
screen papel_louca_nova():
    fixed:
        xysize (500, 580)
        alt (__("Papel na geladeira. Louça de hoje: {nome}").format(nome=louca_nome()) if louca_nome() else __("Papel na geladeira. Louça de hoje: em branco."))
        add "images/abertura/escala_nova.webp"
        text _("Louça de hoje") style "papel_texto" size 38 bold True xalign 0.5 ypos 66
        if louca_nome():
            fixed:
                pos (30, 120) xysize (440, 270)
                text louca_nome() style "mao_texto" size (270 if papel_louca == "inicial" else 190 if len(louca_nome()) <= 4 else 135) align (0.5, 0.5) substitute False at Transform(rotate=-5)
        else:
            add Solid("#c9c2b0") pos (90, 340) xysize (320, 3)

screen papel_contas(pago=False):
    $ linhas = [(__("Sua parte"), "R$ 780"), (__("Janeiro"), __("pago")), (__("Fevereiro"), __("pago") if pago else __("separado")), (__("Março"), __("separado") if pago else "?")]
    fixed:
        xysize (780, 530)
        alt __("Planilha das contas da casa. {linhas}.").format(linhas=". ".join(
            a + ": " + (__("ponto de interrogação, a lápis") if b == "?" else b) for a, b in linhas))
        add "images/abertura/contas.webp"
        for n, (nome, valor) in enumerate(linhas):
            add Solid("#a9b7a5") pos (70, 82 + 98 * n) xysize (640, 2)
            text nome style "papel_texto" size 40 bold (n == 0) xpos 94 ypos (106 + 98 * n)
            if n == 3:
                text valor style "mao_texto" size (84 if valor == "?" else 66) color ("#1f4fa8" if pago else "#6d6d6d") xpos 420 ypos ((374 if valor == "?" else 388))
            else:
                text valor style "papel_texto" size 40 bold (n == 0) xpos 420 ypos (106 + 98 * n)
        add Solid("#a9b7a5") pos (70, 474) xysize (640, 2)
        add Solid("#a9b7a5") pos (394, 82) xysize (2, 392)

# O aparelho de sempre (gui/celular), em tamanho de quem segura o telefone junto do papel.
screen papel_celular():
    $ t = 46 if texto_maior_ativo() else 40
    fixed:
        xysize (646, 1042)
        at Transform(zoom=0.58)
        alt __("No celular, Escala da louça. Hoje: ninguém cadastrado. Pessoas cadastradas: 1, você. Trabalho de Engenharia de Software, Ciência da Computação, 5º período, Universidade da Guanabara. Nota 9,5.")
        add "gui/celular/corpo.png"
        fixed:
            pos (17, 17)
            xysize (612, 1008)
            add AlphaMask(Fixed(Solid("#f5f8f7"), Solid("#2f6f8f", ysize=170), xysize=(612, 1008)), "gui/celular/mascara.png")
            text _("Escala da louça") style "cel_texto" size (t + 8) bold True pos (44, 84)
            vbox:
                pos (44, 208)
                xsize 530
                spacing 6
                text _("Hoje") style "cel_texto" size t color "#45605f"
                text _("Ninguém cadastrado") style "cel_texto" size t bold True color "#10302f"
                add Solid("#c5d3cf") xysize (530, 3)
                text _("Pessoas cadastradas") style "cel_texto" size t color "#45605f"
                text _("{size=+34}{b}1{/b}{/size} (você)") style "cel_texto" size t color "#0b5f78"
                add Solid("#c5d3cf") xysize (530, 3)
                text _("Trabalho de Engenharia de Software\nCiência da Computação, 5º período\nUniversidade da Guanabara") style "cel_texto" size (t - 6) color "#45605f"
                text _("Nota 9,5") style "cel_texto" size t bold True color "#10302f"

# Os papéis na mão de quem joga, acima da caixa de fala. Só ilustra: não prende o foco.
screen geladeira_papeis(quais, centro=960, cafe=False):
    zorder -1
    $ base = 1080 - altura_caixa_fala(texto_maior_ativo()) - 42
    hbox:
        at (papel_chega if im_animacoes_ligadas() else papel_parado)
        xpos centro xanchor 0.5
        ypos (base // 2 + 10) yanchor 0.5
        spacing 30
        for q in quais:
            fixed:
                fit_first True
                yalign 0.5
                if q == "lista":
                    use papel_lista(cafe)
                elif q == "escala":
                    use papel_escala
                elif q == "escala_nome":
                    use papel_escala(louca_nome())
                elif q == "nova":
                    use papel_louca_nova
                elif q == "celular":
                    use papel_celular
                else:
                    use papel_contas(q == "contas_pagas")

# O mesmo desenho do nome dos lugares (lugar_titulo.rpy), sem prazo para sair: a cena o recolhe.
screen abertura_letreiro(nome, apoio):
    zorder 75
    $ maior = texto_maior_ativo() or renpy.variant("small")
    $ anima = im_animacoes_ligadas()
    fixed:
        ypos 40 ysize 360
        alt (__(nome) + ". " + __(apoio))
        fixed:
            at transform:
                blur 18 alpha 0.85 matrixcolor TintMatrix("#0b151b")
            vbox:
                ypos 60 xfill True
                use lugar_titulo_linhas(__(nome), __(apoio), maior, anima)
        vbox:
            ypos 60 xfill True
            use lugar_titulo_linhas(__(nome), __(apoio), maior, anima)
