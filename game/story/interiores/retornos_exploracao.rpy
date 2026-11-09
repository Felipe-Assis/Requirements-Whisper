# A fala só nasce no encontro atual: possuir uma nota não faz o NPC conhecê-la.
label interior_retornos_oferecer(op):
    if op.get("acao") not in ("conversar", "ajudar", "mentoria"):
        return
    $ renpy.dynamic("interior_retornos", "interior_ret", "interior_ret_cid")
    $ interior_ret_cid = op.get("alvo")
    $ interior_retornos = interior_retornos_disponiveis(interior_ret_cid)
    while interior_retornos:
        $ interior_ret = interior_retornos.pop(0)
        show screen interior_retomo_contexto(interior_ret_cid, interior_ret["titulo"])
        $ renpy.say(None, __("Você mostra sua anotação: {titulo}").format(titulo=interior_ret["titulo"]))
        $ renpy.say(getattr(store, interior_ret_cid), interior_ret["fala"])
        $ interior_retomo_registrar(interior_ret["sala"], interior_ret_cid)
        hide screen interior_retomo_contexto
    return

label interior_retomo_campus:
    $ renpy.dynamic("interior_retornos", "interior_ret", "interior_ret_cid")
    $ interior_ret_cid = campus_colega()
    $ interior_retornos = interior_retornos_disponiveis(interior_ret_cid, campus=True)
    while interior_retornos:
        $ interior_ret = interior_retornos.pop(0)
        show screen interior_retomo_contexto(interior_ret_cid, interior_ret["titulo"])
        $ renpy.say(None, __("Você abre a pergunta que guardou no seu bloco: {titulo}").format(titulo=interior_ret["titulo"]))
        $ renpy.say(getattr(store, interior_ret_cid), interior_ret["fala"])
        $ interior_retomo_registrar(interior_ret["sala"], interior_ret_cid, campus=True)
        hide screen interior_retomo_contexto
    return
