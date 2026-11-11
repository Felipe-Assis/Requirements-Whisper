# inventory.rpy
# Mutador de inventário no store global (sem UI).
# A UI da Mochila fica em ui/inventory_screen.rpy (mechanics/).

init python:
    # Ouvintes visuais: fn(item_name), chamados só quando o item entra de fato.
    # Com ouvinte registrado (HUD), o aviso de texto não aparece.
    INVENTARIO_EVENTOS = []

    def add_to_inventory(item_name):
        var_name = f"item_{item_name}"
        if hasattr(store, var_name):
            novo = not getattr(store, var_name)
            setattr(store, var_name, True)
            if INVENTARIO_EVENTOS:
                if novo:
                    for ouvinte in list(INVENTARIO_EVENTOS):
                        ouvinte(item_name)
                return
            renpy.notify(_("Item adicionado ao inventário: {item}").format(item=item_name.replace('_',' ').capitalize()))
        else:
            renpy.notify(_("Item não reconhecido."))
