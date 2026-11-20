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

    def autosave_feedback_limpar():
        renpy.hide_screen("autosave_feedback", immediately=True)

    def autosave_gravar_pendente():
        if renpy.in_rollback() or renpy.game.after_rollback:
            autosave_feedback_limpar()
            return
        if autosave_pendente is None:
            return
        if main_menu or store._menu or renpy.context_nesting_level() > 0:
            return

        # Consome o pedido antes de salvar, para carregar sem gerar outro slot.
        motivo = autosave_pendente
        store.autosave_pendente = None
        if not persistent.autosave_marcos:
            return
        autosave_feedback_limpar()
        store.autosave_nome = motivo
        try:
            prefixo = config.autosave_prefix_callback() if config.autosave_prefix_callback else "auto-"
            slot = prefixo + "1"
            anterior = (renpy.slot_json(slot) or {}).get("_ctime")
            renpy.force_autosave(block=True)
            # O SDK também pode retornar sem gravar, por exemplo em replay.
            atual = (renpy.slot_json(slot) or {}).get("_ctime")
            if atual is not None and atual != anterior:
                renpy.show_screen("autosave_feedback")
        except OSError as erro:
            renpy.log("Autosave: {}".format(erro))
        finally:
            store.autosave_nome = ""

    # Depois da detecção de conquistas, grava no máximo um slot por interação.
    config.interact_callbacks.append(autosave_gravar_pendente)
    config.after_load_callbacks.append(autosave_feedback_limpar)


transform autosave_feedback_entrada:
    alpha 0.0
    linear 0.14 alpha 1.0


screen autosave_feedback():
    zorder 180
    timer 1.8 action Hide("autosave_feedback")

    if not main_menu and not _menu:
        $ maior = texto_maior_ativo()
        $ tamanho = 32 if maior or renpy.variant("small") else 25
        # Acima da caixa de fala quando há diálogo, ou da barra de atalhos.
        $ margem = altura_caixa_fala(maior) + 56 if renpy.get_screen("say") else 56
        frame:
            align (1.0, 1.0)
            offset (-40, -margem)
            background Solid("#101820f2")
            padding (14, 8)
            at (autosave_feedback_entrada if hud_movimento() else Transform())
            hbox:
                spacing 9
                text "✓" font gui.interface_text_font size tamanho color "#a4ddc7" alt ""
                text _("Jogo salvo") font gui.interface_text_font size tamanho color "#f2efe6"
