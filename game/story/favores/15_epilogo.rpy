# O núcleo chama esta montagem uma vez no epílogo, depois do fim do calendário.
# Ela consulta escolhas realizadas; não entrega presentes, agenda nem conclui favores.
label favores_historias_epilogo:
    $ renpy.dynamic("fh_id", "fh_texto", "fh_nome", "fh_ids", "fh_indice")
    $ fh_ids = list(favores_aceitos)
    $ fh_indice = 0
    $ fh_texto = ""
    while fh_indice < len(fh_ids):
        $ fh_id = fh_ids[fh_indice]
        if favor_estado(fh_id).get("concluido"):
            $ fh_texto = favor_historia_recordacao(fh_id)
            if fh_texto:
                "[fh_texto!t]"
        $ fh_indice += 1
    if favor_historia_valor("foto_joice", "jardim_encontro"):
        $ fh_nome = favor_historia_valor("foto_joice", "gato_nome", "")
        if fh_nome:
            "{i}Em uma mensagem ficcional, [NOME_JOICE] conta que [fh_nome!q] apareceu no jardim. O mesmo vaso, a mesma sombra; o apelido continua sendo de vocês.{/i}"
        else:
            "{i}[NOME_JOICE] conta que o gato voltou ao jardim. Ele continua podendo aparecer sem que vocês tenham resolvido um apelido.{/i}"
        if favor_historia_valor("foto_joice", "jardim_tigela_entregue"):
            "{i}Ela acrescenta que a tigela ficou no ponto de água combinado com quem cuida dele.{/i}"
    return
