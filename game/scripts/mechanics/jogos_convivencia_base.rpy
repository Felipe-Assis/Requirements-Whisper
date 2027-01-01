# Peças comuns de "O tapa certo", "Só a lanterna" e "Todo mundo de olho aberto".

init 5 python:
    # Rosto de quem fala, recortado da pose com olhos e boca vivos (áreas em data/jogos_convivencia.json).
    JC_RETRATOS = {k: Transform(rosto_vivo(r["arquivo"], quem=r["quem"]), crop=tuple(r["area"]), xysize=(146, 146))
        for k, r in JC["retratos"].items()}

    def jc_img(nome):
        return JC_PASTA + nome + ".webp"

    def jc_tam():
        return 30 if texto_maior_ativo() else 25

style jc_painel is frame:
    background Solid("#0b2522f2")
    padding (20, 14)
style jc_texto is jl_texto
style jc_botao is jl_botao
style jc_botao_text is jl_botao_text
style jc_principal is jl_principal
style jc_principal_text is jl_principal_text

screen jc_missao(titulo, missao):
    frame:
        style "jc_painel"
        xysize (1920, 92)
        padding (40, 0)
        hbox:
            yalign 0.5
            spacing 30
            text titulo style "jc_texto" size 36 bold True color "#ffffff" yalign 0.5
            text missao style "jc_texto" size (jc_tam() + 2) color "#ffe2a0" yalign 0.5 id "jc_missao" xmaximum 1230 substitute False

screen jc_criterios(linhas):
    vbox:
        spacing 6
        for i, (texto, ok, detalhe) in enumerate(linhas):
            hbox:
                spacing 12
                frame:
                    background Solid("#8fe0a8" if ok else "#ffe2a0")
                    padding (3, 3)
                    xysize (30, 30)
                    yoffset 2
                    if ok:
                        text "✓" size 24 color "#0b2522" bold True align (0.5, 0.5)
                    else:
                        add Solid("#0b2522")
                text (texto + ("{size=-4}{color=#ffe2a0}  " + detalhe + "{/color}{/size}" if detalhe else "")):
                    style "jc_texto"
                    size jc_tam()
                    id "jc_criterio_%d" % i
                    color ("#b9f0c9" if ok else "#fff4d6")
                    substitute False
                    alt texto + ". " + (__("Feito.") if ok else __("Falta.")) + " " + detalhe

screen jc_voz(fala, largura):
    $ quem, dito = fala
    frame:
        style "jc_painel"
        xysize (largura, 178)
        padding (16, 14)
        hbox:
            spacing 20
            frame:
                background Solid("#5a7876")
                padding (0, 0)
                xysize (146, 146)
                add JC_RETRATOS[quem]
            vbox:
                spacing 2
                xsize largura - 210
                text jc_nome(JC["retratos"][quem]["quem"]) style "jc_texto" size (jc_tam() - 2) bold True color "#ffe2a0"
                text dito style "jc_texto" size (jc_tam() + 1) id "jc_fala" substitute False

screen jc_fim_painel(titulo, linhas, imagem=None, alto=False, borda=None):
    use jl_fim_painel(titulo, linhas, imagem, alto, borda, prefixo="jc")
