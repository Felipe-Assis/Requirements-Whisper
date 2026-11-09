# Os instrumentos de trabalho reutilizam o foco nb_* sobre uma folha clara.
style doc_painel is nb_documento:
    background Solid("#eef1ef")
    padding (38, 28)

style doc_folha is nb_documento:
    background Solid("#fffefa")
    padding (26, 22)

style doc_margem is nb_cartao:
    background Solid("#dce5e1")
    padding (22, 20)

style doc_titulo is nb_documento_titulo:
    color "#233e38"
    size 42

style doc_secao is nb_secao:
    color "#294b41"

style doc_texto is nb_documento_texto:
    color "#24332f"

style doc_meta is nb_documento_meta:
    color "#4b625a"

style doc_botao is nb_botao:
    background Solid("#dce5e1")
    hover_background Solid("#285a48")
    selected_background Solid("#b6cfbf")
    selected_hover_background Solid("#285a48")
    insensitive_background Solid("#e8ebe7")
    padding (18, 12)

style doc_botao_text is nb_botao_text:
    color "#233e38"
    hover_color "#ffffff"
    selected_color "#233e38"
    selected_hover_color "#ffffff"
    insensitive_color "#68756f"

style doc_aviso is doc_texto:
    color "#8a451f"

style doc_vscrollbar is nb_vscrollbar:
    base_bar Solid("#cfd8d2")
    thumb Solid("#426a59")
