# O núcleo chama esta montagem uma vez no epílogo, depois do fim do calendário.
# Ela consulta escolhas realizadas; não entrega presentes, agenda nem conclui favores.
# Cada lembrança mostra o lugar daquele favor, vazio: sem figura nem objeto que contradiga uma escolha.
init python:
    def favores_epilogo_lugar(fid):
        etapas = FAVORES_ETAPA_POI.get(fid, {})
        poi = etapas.get("retorno") or etapas.get("evento")
        if poi in FAVORES_BG:
            if store.fh_cena_antes is None:
                # Save feito no meio do epílogo antes destes planos: o fundo de antes ainda está na tela.
                store.fh_cena_antes = favor_cena_guardar()
            g3_plano(FAVORES_BG[poi])
            return True
        return False

label favores_historias_epilogo:
    $ renpy.dynamic("fh_id", "fh_texto", "fh_nome", "fh_ids", "fh_indice", "fh_cena_antes", "fh_relogio")
    $ fh_cena_antes = favor_cena_guardar()
    # São lembranças de outros dias: a hora de agora não vale para elas.
    $ fh_relogio = show_clock
    $ show_clock = False
    $ fh_ids = list(favores_aceitos)
    $ fh_indice = 0
    $ fh_texto = ""
    if any(favor_estado(f).get("concluido") and favor_historia_recordacao(f) for f in favores_aceitos):
        "{i}Antes de fechar a semana, você relembra o que fez fora do estágio.{/i}"
    while fh_indice < len(fh_ids):
        $ fh_id = fh_ids[fh_indice]
        if favor_estado(fh_id).get("concluido"):
            $ fh_texto = favor_historia_recordacao(fh_id)
            if fh_texto:
                if favores_epilogo_lugar(fh_id):
                    with corte_de_plano
                    # Bem devagar, e nunca o mesmo caminho duas vezes seguidas.
                    $ cam25_foco(*((0.7, 0.4, 1.12), (0.3, 0.4, 1.12), (0.5, 0.2, 1.16))[fh_indice % 3], t=7.0, desfoque=0)
                "[fh_texto!t]"
        $ fh_indice += 1
    $ g3_fecha(fh_cena_antes)
    $ show_clock = fh_relogio
    with corte_de_plano
    if favor_historia_valor("foto_joice", "jardim_encontro"):
        $ fh_nome = favor_historia_valor("foto_joice", "gato_nome", "")
        if fh_nome:
            "{i}Numa mensagem, [NOME_JOICE] conta que [fh_nome!q] apareceu no jardim. O mesmo vaso, a mesma sombra; o apelido continua sendo de vocês.{/i}"
        else:
            "{i}[NOME_JOICE] conta que o gato voltou ao jardim. Ele continua podendo aparecer sem que vocês tenham resolvido um apelido.{/i}"
        if favor_historia_valor("foto_joice", "jardim_tigela_entregue"):
            "{i}Ela acrescenta que a tigela ficou no ponto de água combinado com quem cuida dele.{/i}"
    return
