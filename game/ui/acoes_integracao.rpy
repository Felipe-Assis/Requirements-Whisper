init python:
    def ui_manter_tela(funcao, *args, **kwargs):
        # Function encerra a interação se receber bool/str. Os comandos de
        # domínio devolvem resultados úteis, mas um clique não deve sair da
        # bancada nem avançar o diálogo que ficou atrás do notebook.
        funcao(*args, **kwargs)
        # Um load normalmente volta ao início do statement. Conservar também
        # os cliques feitos dentro do call screen, sem bloquear o rollback.
        renpy.retain_after_load()
