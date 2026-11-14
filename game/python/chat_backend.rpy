# chat_backend.rpy
# -------------------------------
# CLIENTE HTTP DO CHAT (LLM)
# -------------------------------
# Mantém o contrato do POST e a thread do desktop:
#   - Desktop: threading.Thread + requests.post (timeout 60s).
#   - Web: resposta local, sem depender do servidor HTTP.
# A normalização de resposta é unificada num único normalize_resposta(raw) -> list[str].
# O backend pode retornar: uma string simples, uma JSON list, ou uma lista
# stringificada ("[...]"); normalize_resposta trata os três casos.
#
# i18n: as respostas do backend chegam em RUNTIME e NÃO passam pela tradução
# estática do Ren'Py (tl/). Para localizar o chat, mude o BACKEND — ex.: um campo
# "language" no payload, ou assistant_id por idioma em AMIGOS_DATA. Só os literais
# locais aqui (avisos/erros) são traduzíveis via _().

# URL e contrato do serviço remoto já usado pelo desktop.
define BACKEND_BASE_URL = "http://15.229.14.83:8000"

init python:
    import requests
    import threading
    import queue
    import types as _chat_types
    import uuid as _chat_uuid

    # Objeto transitório: callbacks publicam aqui, nunca no store do save.
    _chat_runtime = _chat_types.SimpleNamespace(token=None, request=None, pending=queue.Queue())

    def _chat_cancelar_requisicao():
        _chat_runtime.token = None
        _chat_runtime.request = None

    def chat_usar_resposta_local():
        request = _chat_runtime.request
        if (not store.is_waiting or not request
                or request["token"] != store.chat_request_token
                or request["cid"] != store.chat_contato_ativo):
            return
        _chat_cancelar_requisicao()
        store.chat_request_token = ""
        store.is_waiting = False
        store.chat_mode_status = _("Modo local · escolhido por você")
        chat_guardar(request["cid"], "assistant", _("Resposta local: ") + request["fallback"])
        renpy.restart_interaction()


    def is_web():
        # API suportada no 8.5.3 (substitui o probe frágil `import emscripten`).
        return renpy.variant("web")

    def normalize_resposta(resposta_api):
        if isinstance(resposta_api, str):
            try:
                import ast
                resposta_api = ast.literal_eval(resposta_api)
            except:
                resposta_api = [resposta_api]
        if resposta_api is None:
            resposta_api = []
        if isinstance(resposta_api, list):
            return [str(r) for r in resposta_api if isinstance(r, str) and r.strip()]
        return [str(resposta_api)]


    def send_message_to_backend(user_message, callback, request=None):
        if is_web():
            callback([])
        else:
            respostas = send_message_to_backend_desktop(user_message, request)
            callback(respostas)

    def send_message_to_backend_desktop(user_message, request=None):
        url = BACKEND_BASE_URL + "/chat/message/send"
        payload = dict(request["payload"]) if request else {
            "user_id": renpy.store.user_id,
            "assistant_id": renpy.store.current_assistant_id,
            "message": user_message
        }
        try:
            response = requests.post(url, json=payload, timeout=60)
            response.raise_for_status()
            data = response.json()
            resposta_api = data.get("response", [])
            # Normalização única: trata string / None / list / stringified-list.
            return normalize_resposta(resposta_api)

        except Exception:
            # O erro de transporte não vira fala do personagem nem expõe
            # o corpo de resposta, a mensagem enviada ou detalhes do servidor.
            return []


    def send_message_to_backend_web(user_message, callback):
        # Compatibilidade com chamadas antigas: o navegador usa o modo local.
        callback([])

    def process_respostas(respostas, request=None):
        # A thread publica um resultado com a identidade capturada no envio.
        # Nenhum dado do save e nenhuma API de tela são alterados aqui.
        if request is not None:
            _chat_runtime.pending.put((request, respostas))

    def drain_pending_response():
        mudou = False
        while True:
            try:
                request, respostas = _chat_runtime.pending.get_nowait()
            except queue.Empty:
                break
            if (request["token"] != _chat_runtime.token
                    or request["token"] != store.chat_request_token
                    or request["cid"] != store.chat_contato_ativo
                    or request["cid"] != store.amigo_selecionado):
                continue
            respostas = normalize_resposta(respostas)
            if respostas:
                store.chat_mode_status = _("IA online")
            else:
                store.chat_mode_status = _("Modo local · serviço online indisponível")
                respostas = [_("Resposta local: ") + request["fallback"]]
            for resposta in respostas:
                chat_guardar(request["cid"], "assistant", resposta)
            store.is_waiting = False
            store.chat_request_token = ""
            _chat_cancelar_requisicao()
            mudou = True
        if mudou:
            renpy.restart_interaction()

    def __reset_chat_transient():
        store.chat_remoto_ativado = False
        chat_fechar()
        store.server_response = ""
        chat_restaurar_historico()
    config.after_load_callbacks = config.after_load_callbacks + [__reset_chat_transient]

    def chat_is_offline(cid):
        info = AMIGOS_DATA.get(cid)
        return (not getattr(store, "chat_remoto_ativado", False)
                or info is not None and info.get("assistant_id") is None)

    def send_offline_reply(user_message):
        cid = store.amigo_selecionado
        resposta = chat_resposta_local(cid, user_message)
        chat_guardar(cid, "user", user_message)
        chat_guardar(cid, "assistant", resposta)
        store.chat_offline_idx[cid] = store.chat_offline_idx.get(cid, 0) + 1
        store.chat_mode_status = (_("Modo local · versão web") if is_web()
                                  else _("Modo local · sem internet"))
        store.user_input = ""
        renpy.restart_interaction()

    def send_and_update_chat(user_message):
        cid = store.amigo_selecionado
        user_message = (user_message or "").strip()
        if not user_message or store.is_waiting or cid not in AMIGOS_DATA:
            return
        if store.chat_contato_ativo != cid:
            chat_abrir(cid)
        if chat_is_offline(cid) or is_web():
            send_offline_reply(user_message)
            return

        # Captura somente o contrato original; perfil, histórico e contexto
        # do roteiro continuam locais e não entram no POST.
        token = _chat_uuid.uuid4().hex
        request = {"cid": cid, "token": token,
                   "fallback": chat_resposta_local(cid, user_message),
                   "payload": {"user_id": store.user_id,
                               "assistant_id": AMIGOS_DATA[cid]["assistant_id"],
                               "message": user_message}}
        _chat_runtime.token = token
        _chat_runtime.request = request
        store.chat_request_token = token
        chat_guardar(cid, "user", user_message)
        store.is_waiting = True
        store.user_input = ""
        renpy.restart_interaction()
        threading.Thread(target=lambda: send_message_to_backend(
            user_message, lambda respostas: process_respostas(respostas, request), request),
            daemon=True).start()
