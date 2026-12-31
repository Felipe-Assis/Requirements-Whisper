# As peças comuns dos aplicativos da história. Cada `app_<id>(aparelho)` é chamada com call screen e
# termina com Return(). O estado de cada aplicativo vem da história e nunca fica guardado aqui.

init python:
    def app_tam(n):
        """O tamanho da letra, maior quando a pessoa pede ou quando joga no telefone."""
        return jogos.tam(n)

    def app_semana():
        return jogos.semana()

    def app_fundo(cor, anel="#ffffff", fora="#101820"):
        """Foco: a cor nova e um anel duplo, para não depender só da cor."""
        return Frame(Composite((24, 24), (0, 0), Solid(fora, xysize=(24, 24)), (3, 3), Solid(anel, xysize=(18, 18)),
                               (7, 7), Solid(cor, xysize=(10, 10))), 8, 8)

    def app_contorno(cor, l=5):
        """Só a linha em volta, com o meio vazado."""
        t = l * 4
        return Frame(Composite((t, t), (0, 0), Solid(cor, xysize=(t, l)), (0, t - l), Solid(cor, xysize=(t, l)),
                               (0, 0), Solid(cor, xysize=(l, t)), (t - l, 0), Solid(cor, xysize=(l, t))), l, l)

    def app_barra(cor, fundo="#0000", l=7):
        """Uma barra na esquerda, da altura do que estiver dentro."""
        return Frame(Composite((l * 2, 8), (0, 0), Solid(fundo, xysize=(l * 2, 8)), (0, 0), Solid(cor, xysize=(l, 8))), l, 0, 0, 0)

    def app_faixas(a, b, passo, tamanho, deitado=True):
        """Listras largas, como as do gramado."""
        w, h = tamanho
        partes = [(0, 0), Solid(a, xysize=tamanho)]
        fim = h if deitado else w
        for i in range(passo, fim, passo * 2):
            l = min(passo, fim - i)
            partes += [(0, i), Solid(b, xysize=(w, l))] if deitado else [(i, 0), Solid(b, xysize=(l, h))]
        return Fixed(Composite(tamanho, *partes), xysize=tamanho)

    def app_redondo(imagem, lado):
        return AlphaMask(Transform(imagem, xysize=(lado, lado)), AtelieDisco(lado, "#ffffff"))

    def app_rosto(arquivo, lado):
        """A cabeça de um retrato de busto, num círculo."""
        w, h = renpy.image_size(arquivo)
        menor = min(w, h)
        return app_redondo(Transform(arquivo, crop=((w - menor) // 2, 0, menor, menor), xysize=(lado, lado)), lado)

# A letra de dentro do celular e do notebook. Para trocar, basta esta linha.
define gui.aparelho_text_font = gui.interface_text_font

style app_t is _text:
    font gui.aparelho_text_font
    size 25
    color "#1d2a30"
    layout "tex"

style app_b is _button:
    padding (18, 12)
    margin (0, 0)
    focus_mask None

# Os estilos do caderno, com a letra do aparelho.
style app_nb_titulo is nb_titulo:
    font gui.aparelho_text_font

style app_nb_texto is nb_texto:
    font gui.aparelho_text_font

style app_nb_secao is nb_secao:
    font gui.aparelho_text_font

style app_nb_dica is nb_dica:
    font gui.aparelho_text_font

style app_nb_botao is nb_botao

style app_nb_botao_text is nb_botao_text:
    font gui.aparelho_text_font

style app_nb_documento_texto is nb_documento_texto:
    font gui.aparelho_text_font

style app_nb_documento_meta is nb_documento_meta:
    font gui.aparelho_text_font

style app_nb_painel_botao is painel_botao

style app_nb_painel_botao_text is painel_botao_text:
    font gui.aparelho_text_font

style app_nb_painel_principal is painel_principal

style app_nb_painel_principal_text is painel_principal_text:
    font gui.aparelho_text_font

style app_vscrollbar is nb_vscrollbar:
    xsize 10
    base_bar Solid("#0000")
    thumb Solid("#808a90")

# Letra apertada, para títulos de cartaz.
transform app_aperta(x=.8):
    subpixel True
    xzoom x

screen app_botao(rot, acao, nome, fundo="#ffffff", letra="#101820", foco="#ffd45e", foco_letra="#101820", t=25, larg=None, h=66, negrito=True, sel=False, alin=.5, voz=None, ativo=True, primeiro=False):
    button:
        style "app_b"
        id nome
        if larg:
            xsize larg
        else:
            xfill True
        yminimum h
        background Solid(fundo)
        hover_background app_fundo(foco)
        sensitive ativo
        action acao
        default_focus (50 if primeiro else 0)
        alt ((voz or __(rot)) + (". " + __("Escolhido") if sel else ""))
        text rot style "app_t" size app_tam(t) color letra hover_color foco_letra bold negrito align (alin, .5) textalign alin substitute False
