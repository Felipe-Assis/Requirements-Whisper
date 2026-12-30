label foto_retorno(indice_foto, pessoa):
    $ renpy.dynamic("foto_atual", "com_rosto", "pb", "detalhe", "corpo")
    $ foto_atual = fotos_minhas.fotos[indice_foto]
    $ corpo = foto_atual.get("corpo", foto_atual["tags"])
    $ com_rosto = pessoa in foto_atual["rosto"]
    $ pb = foto_atual["filtro"] == "pb"
    $ detalhe = foto_atual["detalhe"]
    show screen foto_na_mao(foto_atual)
    if pessoa == "joice":
        "{i}Você mostra a foto para a [NOME_JOICE].{/i}"
        if not com_rosto:
            if foto_atual["lugar"] == __("Orla") and not corpo:
                joice "Não tem ninguém. Dá pra ver que o morro é torto mesmo."
            else:
                joice "Cadê minha cabeça? Ah, ficou do lado de fora."
        elif pb and detalhe == "muro":
            joice "Em preto e branco o vestido some. Mas olha a sombra no muro, ficou bonita."
        elif pb:
            joice "Olha como a luz bate no cabelo. Em preto e branco dá pra ver cada cacho."
        elif favor_historia_valor("foto_joice", "entrega_confirmada"):
            joice "Eu tava rindo de quê? Gostei. Olha, nessa eu tô de mão livre."
        else:
            joice "Eu tava rindo de quê? Gostei."
        menu (tipo="conversa"):
            "Quer que eu te mande?":
                $ foto_enviar(indice_foto, pessoa)
                joice "Quero. E não apaga a sua."
            "Posso pôr de papel de parede?":
                $ foto_usar_papel(indice_foto)
                if com_rosto:
                    joice "Pode. Mas aí toda vez que você olhar a hora vai me ver rindo de você."
                else:
                    joice "Pode. Meu rosto já ficou de fora mesmo."
    elif pessoa == "npc_roommate":
        "{i}Você vira o celular para o [NOME_NPC_ROOMMATE].{/i}"
        if not com_rosto:
            if foto_atual["lugar"] == __("Cozinha"):
                npc_roommate "Foto da cozinha limpa? Guarda, que isso é prova."
            else:
                npc_roommate "Ué, me cortou? Eu até fiz pose."
        elif pb:
            npc_roommate "Em preto e branco eu pareço meu avô. E ele se vestia melhor."
        elif detalhe == "pijama":
            npc_roommate "De pijama? Pô. Isso vai pro grupo da casa, né?"
        else:
            npc_roommate "Pô, isso vai pro grupo da casa, né?"
        menu (tipo="conversa"):
            "Fica só aqui":
                npc_roommate "Então manda só pra mim."
            "Já foi pro grupo":
                npc_roommate "Já vi. O [NOME_FAVOR_GUTO] fez figurinha."
    elif pessoa == "st_mobile":
        "{i}Você mostra a foto para o [NOME_ST_MOBILE].{/i}"
        if not com_rosto and pessoa in corpo:
            st_mobile "Só veio metade de mim. E eu acenei pra foto inteira."
        elif not com_rosto:
            if detalhe == "bolo":
                st_mobile "Cadê eu? Tá, o bolo saiu bem."
            else:
                st_mobile "Cadê eu? Pera. Só saiu o que tava atrás de mim?"
        elif pb:
            if detalhe == "bolo":
                st_mobile "Preto e branco? Aí o bolo perde a graça."
            else:
                st_mobile "Preto e branco? Ficou com cara de foto de banda."
        else:
            st_mobile "Pera, eu tô acenando pra quem? Ah, pra câmera. Eu aceno até pra elevador."
        menu (tipo="conversa"):
            "Quer uma sem acenar?" if com_rosto:
                st_mobile "Não dá. A mão vai sozinha."
            "Fica só aqui" if not com_rosto:
                pass
            "Mandar para ele":
                $ foto_enviar(indice_foto, pessoa)
                if detalhe == "bolo" and com_rosto:
                    st_mobile "Valeu! Vou pôr no perfil. Cortando o bolo, que ninguém pode saber."
                else:
                    st_mobile "Valeu! Já chegou aqui."
    elif pessoa == "developer_coding":
        "{i}Você mostra a foto para o [NOME_DEVELOPER_CODING].{/i}"
        if not com_rosto and pessoa in corpo:
            developer_coding "Sem a cabeça. Pelo menos a olheira não apareceu."
        elif not com_rosto:
            developer_coding "Eu tava aí. Tenho testemunha."
        elif pb:
            developer_coding "Preto e branco. Dá pra dizer que essa olheira é sombra."
        else:
            developer_coding "De primeira? Eu programo o timer pra tirar vinte e quatro e escolho uma."
    elif pessoa == "co_dev":
        "{i}Você mostra a foto para o [NOME_CO_DEV].{/i}"
        if not com_rosto and pessoa in corpo:
            co_dev "Pra crachá essa não serve, né? Faltou a cara."
        elif not com_rosto:
            co_dev "Eu dei um passo pro lado e saí da foto inteira. Que talento."
        elif pb:
            co_dev "Em preto e branco parece que eu já tenho uns dez anos de firma."
        else:
            co_dev "Pera, volta um pouquinho. Essa ficou boa até pra pôr no crachá."
label foto_retorno_fim:
    hide screen foto_na_mao
    return

label foto_aviso(motivo):
    if motivo == "pedido":
        "{i}Você abaixa o celular e espera a pessoa passar.{/i}"
    elif motivo == "ficha":
        doutora_1 "Aqui não, por favor. A ficha está aberta na mesa."
    elif motivo == "restrita" and current_route() == "corporativo":
        co_solicitante "Foto aqui não pode. Tem senha colada em tudo que é canto. Isso também não podia."
    return
