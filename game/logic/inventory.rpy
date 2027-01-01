# inventory.rpy
# Mutador de inventário no store global (sem UI).
# A tela da mochila fica em scripts/mechanics/inventory_screen.rpy.
#
# Situações diferentes, com avisos próprios:
# - acesso liberado: a mochila (item_mochila) passa a existir; não é um objeto
#   que entra nela mesma. Ouvintes: INVENTARIO_ACESSO_EVENTOS("mochila").
# - adquirido: um objeto entra de fato (INVENTARIO_EVENTOS, fn(item)).
# - kit preparado: os cinco objetos essenciais, uma única vez. O objeto que
#   completa o kit entra no mesmo aviso e no mesmo som
#   (INVENTARIO_ACESSO_EVENTOS("kit", item), sem INVENTARIO_EVENTOS).
# - emprestado/devolvido: movimentos da caneta, em logic/objetos_uso.rpy
#   (INVENTARIO_MOVIMENTOS, fn(evento, item, quem)).

default kit_preparado_avisado = False

init python:
    # Ouvintes visuais: fn(item_name), chamados só quando o item entra de fato.
    # Com ouvinte registrado (HUD), o aviso de texto não aparece.
    INVENTARIO_EVENTOS = []
    INVENTARIO_ACESSO_EVENTOS = []
    INVENTARIO_MOVIMENTOS = []

    KIT_ESSENCIAL = ["notebook", "celular", "bloco_de_notas", "caneta", "garrafinha"]

    def inventario_feedback(evento, alternativa, prioridade=2):
        # Um único som por evento. Com rw_audio_feedback: True tocou/enfileirou e
        # False foi suprimido (duplicata, skip, rollback): em ambos o assunto
        # acaba, sem cair em outro som. Só None (evento fora da tabela do áudio)
        # usa o cue de interface equivalente.
        api = globals().get("rw_audio_feedback")
        if api:
            resultado = api(evento)
            if resultado is not None:
                return resultado
        if "rw_audio_ui" in globals():
            return rw_audio_ui(alternativa, prioridade)

    def _inventario_acesso(nome, item=None):
        if INVENTARIO_ACESSO_EVENTOS:
            for ouvinte in list(INVENTARIO_ACESSO_EVENTOS):
                ouvinte(nome, item)
        else:
            renpy.notify(_("Mochila disponível") if nome == "mochila" else _("Kit preparado"))
        inventario_feedback("acesso" if nome == "mochila" else "kit", "reward_access")

    def inventario_kit_completo():
        return all(getattr(store, "item_" + i) for i in KIT_ESSENCIAL)

    def add_to_inventory(item_name):
        var_name = f"item_{item_name}"
        if hasattr(store, var_name):
            novo = not getattr(store, var_name)
            setattr(store, var_name, True)
            if item_name == "mochila":
                # Preserva item_mochila e seus leitores; só muda a apresentação.
                if novo:
                    _inventario_acesso("mochila")
                return
            if INVENTARIO_EVENTOS:
                if novo:
                    if (item_name in KIT_ESSENCIAL and store.item_mochila
                            and not store.kit_preparado_avisado and inventario_kit_completo()):
                        store.kit_preparado_avisado = True
                        _inventario_acesso("kit", item_name)
                        return
                    for ouvinte in list(INVENTARIO_EVENTOS):
                        ouvinte(item_name)
                return
            renpy.notify(__("Item adicionado ao inventário: {item}").format(item=item_name.replace('_',' ').capitalize()))
        else:
            renpy.notify(_("Item não reconhecido."))

    def mochila_itens_do_kit():
        return [i for i in KIT_ESSENCIAL if getattr(store, "item_" + i)]

    def mochila_estado():
        # vazia | parcial | completa, só pela posse atual (emprestado não conta).
        n = len(mochila_itens_do_kit())
        if n == len(KIT_ESSENCIAL):
            return "completa"
        return "vazia" if n == 0 else "parcial"

    def mochila_resumo():
        itens = mochila_itens_do_kit()
        n, total = len(itens), len(KIT_ESSENCIAL)
        if n == total:
            return __("Kit preparado: {n} de {total} itens").format(n=n, total=total)
        texto = __("{n} de {total} itens do kit").format(n=n, total=total)
        if store.caneta_emprestada_para:
            texto += __(" · caneta emprestada")
        elif n == total - 1:
            falta = next(i for i in KIT_ESSENCIAL if i not in itens)
            texto += __(" · Falta {item}").format(item=__(ITENS_NOME[falta]))
        return texto

    def mochila_hover_imagem():
        # Hover e foco por teclado usam o mesmo estado: sem objetos que ainda não existem.
        if mochila_estado() == "completa":
            return "item mochila_aberta_completa_idle"
        return "item mochila_aberta_vazia_idle"
