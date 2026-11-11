label favor_historia_foto_joice(etapa="preparar"):
    $ set_available("all")
    show joice passeio_neutral at right_zoom
    if etapa == "preparar":
        joice "Tenho um monte de foto dos trabalhos e quase nenhuma minha de que gosto. Topa passear e tirar umas, sem transformar isso numa produção?"
        joice "Queria uma foto em que não estivesse segurando alguma coisa para provar que fiz alguma coisa."
        call favor_historia_convite("foto_joice")
        if not _return:
            joice "Outra hora a gente passeia sem câmera. A moldura não tem pressa."
            hide joice
            return False
        if favor_historia_valor("foto_joice", "local") == "cafe":
            joice "Obrigada por combinar o café quando a chuva apertou. A janela resolveu fazer metade do cenário."
            "{i}Vocês escolhem cadeira e reflexo no vidro, sem clientes identificáveis ao fundo.{/i}"
        else:
            joice "Achei que sem desenho para segurar seria fácil. Agora tenho duas mãos completamente desempregadas."
            "{i}Vocês escolhem um banco. Ela apoia o cotovelo no encosto e então recolhe o braço.{/i}"
            joice "Esse braço parecia emprestado. Prefiro assim."
        if favor_historia_valor("foto_joice", "duracao", 45) == 30:
            "{i}A saída curta fica neste mesmo lugar. A segunda composição muda só o ângulo.{/i}"
        joice "Pode começar. Depois a gente olha junto."
        menu (tipo="conversa"):
            "Pedir que conte uma coisa pequena do dia":
                joice "Um homem discutia com um saco de pão que não abria. Eu estava torcendo pelo pão."
                $ favor_escolher("foto_joice", "momento", "pao")
            "Oferecer um instante sem falar":
                joice "Assim está bom."
                $ favor_escolher("foto_joice", "momento", "silencio")
            "Mostrar a prévia antes de continuar":
                joice "Gosto de onde estou, mas não dessa cara. Tentamos mais uma e paramos?"
                $ favor_escolher("foto_joice", "momento", "previa")
        "{i}Vocês fazem duas composições. Quando alguém entra ao fundo, você espera passar antes de fotografar.{/i}"
        call screen favor_folha(_("Duas fotografias, ainda sem destino"), [(_("Riso"), _("Ombros soltos, rosto voltado para a conversa.")), (_("Tranquila"), _("O olhar sai do quadro. Uma mecha de cabelo fica sobre a testa."))], [("tranquila", _("Ouvir qual Joice quer guardar"), _("Ela escolhe a tranquila: um momento em que estava bem sem precisar mostrar.")), ("rever", _("Pedir uma última revisão em conjunto"), _("Joice revê as duas. A escolha continua sendo dela.")), ("descartar", _("Perguntar se prefere ficar só com o passeio"), _("Joice pode recusar as duas. Confirmar descarte apaga as cópias e deixa apenas a lembrança textual."))], origem=_("Prévia privada · nada enviado ou publicado"), imagem=favor_historia_asset("foto_joice_versoes", "artefatos"))
        if _return is False:
            joice "Guardamos a escolha para depois. Ainda não tem retrato aprovado."
            hide joice
            return False
        if _return == "descartar":
            joice "Hoje nenhuma parece minha. Podemos apagar e ficar com a volta?"
            menu (tipo="conversa"):
                "Confirmar o descarte das duas":
                    $ favor_escolher("foto_joice", "versao", "descartada")
                    $ favor_escolher("foto_joice", "copia", False)
                    joice "Ainda valeu. Gostei de ter pedido."
                "Deixar a decisão para outro momento":
                    hide joice
                    return False
        else:
            if _return == "rever":
                joice "Revendo, quero o riso. Lembro do pão e começo de novo. Essa pode ficar."
                $ favor_escolher("foto_joice", "versao", "riso")
            else:
                joice "Quero a tranquila. Parece que eu estava bem sem precisar provar."
                $ favor_escolher("foto_joice", "versao", "tranquila")
            joice "Pode guardar uma cópia dessa só para você. Não quero em perfil nem enviada para grupo."
            menu (tipo="conversa"):
                "Entregar e guardar a cópia privada autorizada":
                    $ favor_escolher("foto_joice", "copia", True)
                "Entregar sem guardar cópia":
                    $ favor_escolher("foto_joice", "copia", False)
                    joice "Combinado. Fica comigo; a lembrança do passeio é dos dois."
        $ favor_escolher("foto_joice", "entrega_confirmada", True)
        $ favor_retornar("foto_joice", "preparar")
        $ favor_concluir("foto_joice", "passeio_e_destino_confirmado")
    elif etapa == "retorno":
        if favor_historia_valor("foto_joice", "versao") == "descartada":
            joice "Deixei a moldura vazia por enquanto. Gostei mais do passeio que das fotos. A parte do passeio a gente conseguiu."
        else:
            joice "Pus perto do copo de lápis. Ele escondia metade; mudei o copo. A foto ganhou espaço."
            if favor_historia_valor("foto_joice", "versao") == "riso":
                joice "Ainda me preocupo com aquele pão."
            else:
                joice "Gosto do silêncio desse pedaço. Não precisou combinar com os desenhos."
        if favor_historia_valor("foto_joice", "copia"):
            joice "Posso te dar uma moldura pequena com esta foto. Autorizo esta impressão para você guardar em particular. Ou um bilhete, se preferir."
            menu (tipo="conversa"):
                "Aceitar a moldura com impressão privada autorizada":
                    $ favor_escolher("foto_joice", "impressao_autorizada", True)
                    $ favor_entregar("foto_joice", "foto_joice_moldura")
                    $ favor_escolher("foto_joice", "presente", "moldura")
                "Preferir o bilhete":
                    $ favor_entregar("foto_joice", "foto_joice_bilhete")
                    $ favor_escolher("foto_joice", "presente", "bilhete")
                "Agradecer e recusar o presente":
                    $ favor_escolher("foto_joice", "presente", None)
        else:
            call favor_historia_presente("foto_joice", "foto_joice_bilhete", _("Joice oferece um bilhete: ‘Obrigada pela tarde. Gostei de não precisar mostrar trabalho.’ Não há retrato anexado."))
            $ favor_escolher("foto_joice", "presente", "bilhete" if favor_historia_valor("foto_joice", "presente_foto_joice_bilhete") else None)
        $ favor_retornar("foto_joice", "retorno")
    elif etapa == "continuidade":
        if favor_historia_valor("foto_joice", "presente"):
            joice "Achou um canto ou ficou disputando espaço com os cabos?"
            menu (tipo="conversa"):
                "Quero deixar na mesa do quarto":
                    $ favor_escolher("foto_joice", "destino_presente", "quarto")
                "Vou conservar na mochila por enquanto":
                    $ favor_escolher("foto_joice", "destino_presente", "mochila")
        else:
            joice "Foi bom sair sem a pasta de desenhos. Quero repetir essa parte, mesmo sem fotografia."
        $ favor_retornar("foto_joice", "continuidade")
    hide joice
    return True


# O núcleo exige convite para a área comum, presença de Joice e 15 min livres.
# Não aceita automaticamente foto_joice: o jardim é independente do retrato.
label favor_jardim_joice(etapa="conhecer"):
    $ set_available("all")
    $ renpy.dynamic("fh_nome", "fh_tigela")
    show joice passeio_neutral at right_zoom
    if etapa == "conhecer":
        joice "Pode vir comigo para a área comum. Olha quem está à sombra do vaso. O pessoal do prédio cuida dele."
        "{i}Um gato preto gira uma orelha, ainda deitado. Vocês reduzem o passo.{/i}"
        menu (tipo="conversa"):
            "Observar do banco":
                "{i}Vocês sentam a uma distância confortável. O gato continua com seu próprio horário.{/i}"
            "Perguntar se ele costuma se aproximar":
                joice "Às vezes. Vamos deixar ele decidir."
            "Seguir o caminho sem se aproximar":
                joice "Tudo bem. Ele continua podendo ficar por aqui."
                $ favor_escolher("foto_joice", "jardim_encontro", True)
                hide joice
                return True
        joice "Já ouvi três nomes. Quer pensar num apelido nosso? Sem obrigação de ele atender."
        call favor_jardim_escolher_nome
        $ favor_escolher("foto_joice", "jardim_encontro", True)
        joice "Acho que ele não aprovou nem rejeitou. Está esperando proposta de trabalho melhor."
    elif etapa == "tigela":
        joice "Quem cuida dele pediu esta tigela vazia no ponto de água combinado. Você quer ajudar a entregar?"
        menu (tipo="conversa"):
            "Levar a tigela até a pessoa responsável":
                $ fh_tigela = favor_emprestar("foto_joice", "jardim_tigela", _("Responsável pelo jardim"), im_semana_atual)
                if fh_tigela:
                    "{i}Vocês entregam a tigela vazia à pessoa responsável. Ela confirma o lugar e a põe junto do ponto de água.{/i}"
                    $ favor_devolver("foto_joice", "jardim_tigela")
                    $ favor_escolher("foto_joice", "jardim_tigela_entregue", True)
                else:
                    joice "A entrega não ficou confirmada. Vou conservar a tigela comigo por enquanto."
            "Preferir só acompanhar Joice":
                joice "Pode. A entrega continua comigo."
    else:
        $ fh_nome = favor_historia_valor("foto_joice", "gato_nome", "")
        if fh_nome:
            joice "O [fh_nome!q] apareceu de novo. Ficou no mesmo canto do vaso."
        else:
            joice "O gato do jardim apareceu de novo. Ainda não escolhemos um apelido."
        if favor_historia_valor("foto_joice", "jardim_tigela_entregue"):
            joice "A tigela ficou onde combinaram. Ele continua preferindo a sombra."
        menu (tipo="conversa"):
            "Pensar num nome ou rever o apelido":
                call favor_jardim_escolher_nome
            "Só ficar um pouco aqui":
                "{i}O banco, a sombra e a companhia bastam por enquanto.{/i}"
    hide joice
    return True

label favor_jardim_escolher_nome:
    $ renpy.dynamic("fh_nome", "fh_anterior")
    $ fh_anterior = favor_historia_valor("foto_joice", "gato_nome", "")
    menu (tipo="conversa"):
        "Nori":
            $ fh_nome = "Nori"
        "Café":
            $ fh_nome = "Café"
        "Eclipse":
            $ fh_nome = "Eclipse"
        "Propor outro apelido":
            $ fh_nome = favor_nome_gato_validar(renpy.input(_("Um apelido para combinar com Joice (até 24 caracteres):"), default=fh_anterior, length=24))
        "Deixar como está por enquanto":
            return
    if not fh_nome:
        joice "Podemos deixar para outro dia. Nenhum nome foi trocado."
        return
    joice "Vamos chamar de [fh_nome!q] entre a gente?"
    menu (tipo="conversa"):
        "Confirmar este apelido":
            $ favor_escolher("foto_joice", "gato_nome_anterior", fh_anterior)
            $ favor_escolher("foto_joice", "gato_nome", fh_nome)
            joice "[fh_nome!q]. Pronto. Sem obrigação de responder."
        "Cancelar e manter o nome anterior":
            pass
    return
