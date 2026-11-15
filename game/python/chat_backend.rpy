# Compatibilidade de saves do celular. As conversas usam apenas CHAT_ROTEIROS.
# O nome do arquivo e do callback é mantido para carregar saves anteriores.

init python:
    def is_web():
        return renpy.variant("web")

    def chat_is_offline(cid):
        return True

    def __reset_chat_transient():
        store.chat_remoto_ativado = False
        chat_fechar()
        store.server_response = ""
        chat_restaurar_historico()
    config.after_load_callbacks = config.after_load_callbacks + [__reset_chat_transient]
