default persistent.autosave_marcos = True
default autosave_pendente = None
default autosave_nome = ""

# Os automáticos são gravados nos marcos da partida, sem competir com o timer do SDK.
define config.autosave_frequency = None
define config.auto_save_extra_info = lambda: autosave_nome

init 11 python:
    def autosave_solicitar(motivo):
        if persistent.autosave_marcos and autosave_pendente is None:
            store.autosave_pendente = motivo

    def autosave_gravar_pendente():
        if autosave_pendente is None:
            return
        if main_menu or store._menu or renpy.context_nesting_level() > 0:
            return
        if renpy.in_rollback() or renpy.game.after_rollback:
            return

        # Consome o pedido antes de salvar, para carregar sem gerar outro slot.
        motivo = autosave_pendente
        store.autosave_pendente = None
        if not persistent.autosave_marcos:
            return
        store.autosave_nome = motivo
        try:
            renpy.force_autosave(block=True)
        except OSError as erro:
            renpy.log("Autosave: {}".format(erro))
        finally:
            store.autosave_nome = ""

    # Depois da detecção de conquistas, grava no máximo um slot por interação.
    config.interact_callbacks.append(autosave_gravar_pendente)
