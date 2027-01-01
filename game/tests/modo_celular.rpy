# Joga no computador pelo caminho do navegador de celular. Não entra no pacote: game/tests fica de fora.
# Ligue com as duas variáveis, em qualquer suíte ou no autopiloto:
#   RW_CELULAR=1 RENPY_VARIANT="phone small touch mobile web"
# Só o código do jogo se vê no navegador. O motor continua no computador, então a gravação do IndexedDB não é testada.
init -10 python:
    import os
    import sys
    import types

    def rw_celular_falso():
        """Módulo emscripten que guarda em .enviado o que o jogo mandou à página."""
        falso = types.ModuleType("emscripten")
        falso.enviado = []
        falso.run_script = falso.enviado.append
        falso.run_script_int = lambda texto: falso.enviado.append(texto) or 0
        falso.run_script_string = lambda texto: falso.enviado.append(texto) or ""
        sys.modules["emscripten"] = falso
        return falso

    if os.environ.get("RW_CELULAR") == "1":
        renpy.emscripten = rw_celular_falso()
