# Relógio do canto. O Ren'Py esconde as telas de sobreposição (overlay_screens) enquanto uma tela
# modal está aberta, como o mapa do tempo livre. Por isso o desenho fica em `relogio_caixa`, que o
# mapa usa direto (screens im_mapa), e `top_right_clock` só o mostra nas demais situações.
screen relogio_caixa():
    # Chips da faixa superior (hud_faixa.rpy): relógio e, no tempo livre, o local atual.
    use hud_relogio
    use hud_local

screen top_right_clock():
    zorder 70
    if show_clock and not main_menu and not _menu and not renpy.get_screen("im_transicao") and not renpy.get_screen("im_mapa"):
        use relogio_caixa
