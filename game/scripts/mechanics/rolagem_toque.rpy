# No 8.5.3, ao tomar o foco de um botão, o viewport usa a posição atual
# como nova origem. Na web pode ser o único movimento recebido antes de soltar.
init python:
    class _RolagemToque(python_object):
        def deslocar_inicio(self, inicio, fim):
            for ajuste, de, para in zip((self.xadjustment, self.yadjustment), inicio, fim):
                if ajuste.range and de != para:
                    ajuste.change(ajuste.value + de - para)

        def event(self, ev, x, y, st):
            inicio = self.drag_position
            foco = renpy.display.focus
            if inicio is None or foco.get_grab() is not None:
                return super().event(ev, x, y, st)

            # Alguns navegadores entregam apenas o início e o fim do gesto.
            if renpy.map_event(ev, "viewport_drag_end"):
                dx, dy = inicio[0] - x, inicio[1] - y
                if dx * dx + dy * dy >= config.viewport_drag_radius ** 2:
                    self.drag_position = None
                    self.deslocar_inicio(inicio, (x, y))
                    raise renpy.IgnoreEvent()

            try:
                return super().event(ev, x, y, st)
            finally:
                if foco.get_grab() is self and self.drag_position is not None:
                    self.deslocar_inicio(inicio, self.drag_position)

    class _ListaToque(_RolagemToque, renpy.display.viewport.Viewport):
        pass

    class _GradeToque(_RolagemToque, renpy.display.viewport.VPGrid):
        pass

    # O SDK usa os mesmos construtores para as listas com e sem barras.
    if renpy.variant("touch"):
        renpy.ui._viewport.function = _ListaToque
        renpy.ui._vpgrid.function = _GradeToque
