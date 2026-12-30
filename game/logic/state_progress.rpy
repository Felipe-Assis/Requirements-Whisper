#progress.rpy
default progresso_roteiro = 0
default nivel_estresse = 0
default energia_diaria = 5
default inventario = []

default user_input = ""
default server_response = ""
default chat_history = []  # lista de tuplas (autor, mensagem)
default is_waiting = False
default pending_response = None  # compatibilidade com saves; sem requisições pendentes
default chat_offline_idx = {}  # id do contato -> próxima fala da lista "offline" (rodízio)
default chat_amizade_dada = set()  # contatos que já deram +1 no chat desde o último set_available

default rw_bastao_avisos = {}

init python:
    def rw_bastao_guardar(primeiro, segundo):
        """Só na confirmação do bilhete. O epílogo mostra o efeito do primeiro aviso."""
        rota = current_route()
        if rota in rw_bastao_avisos or not primeiro or not segundo or primeiro == segundo:
            return False
        store.rw_bastao_avisos[rota] = (primeiro, segundo)
        return True

    def rw_bastao_ler():
        return rw_bastao_avisos.get(current_route(), ())
