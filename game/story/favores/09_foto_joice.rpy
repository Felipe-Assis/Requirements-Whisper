# O corpo da história está em favor_historia_foto_joice_cena. Este envelope garante a limpeza da cena (sprites
# de pessoas e animais) em qualquer saída: recusa, adiamento, folha cancelada ou fim normal. Só some o que a
# história trouxe; o fundo e as imagens que o chamador já tinha na tela ficam como estavam.
label favor_historia_foto_joice(etapa="preparar"):
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    call favor_historia_foto_joice_cena(etapa) from _favor_historia_foto_joice_cena
    $ fh_cena_ok = _return
    $ cam25_sai(0)
    $ favor_cena_restaurar(fh_cena_antes)
    return fh_cena_ok

label favor_historia_foto_joice_cena(etapa="preparar"):
    $ set_available("all")
    $ g1_tira_gente()
    if etapa == "preparar" and favor_historia_valor("foto_joice", "local") == "cafe":
        show expression ("bg cafe_esquina_chuva_noite" if time_period() == "noite" else "bg cafe_esquina_chuva") as bg
    # O passeio e as CGs J2 usam o vestido de passeio em qualquer semana da etapa preparar;
    # retorno e continuidade seguem a roupa da rotina.
    if etapa == "preparar" and favor_historia_valor("foto_joice", "local") == "cafe":
        show expression "joice passeio_neutral" as joice at g1_pe(800, 0.72)
        with corte_de_plano
        $ cam25_foco(0.5, 0.3, z=1.08, t=2.6)
    elif etapa == "preparar":
        # Ela vem de longe pelo calçadão.
        show expression "joice passeio_neutral" as joice at g1_vem(1230, 0.36, 930, 0.74)
        with corte_de_plano
    elif etapa == "retorno":
        $ campus_corte("mesa")
        show expression favor_joice_imagem("neutral") as joice at campus_enquadramento()
        with corte_de_plano
        $ cam25_foco(0.5, 0.35, z=1.06, t=2.4)
    else:
        $ campus_corte("quadro")
        show expression favor_joice_imagem("neutral") as joice at g1_pe(980, 0.70)
        with corte_de_plano
        $ cam25_foco(0.5, 0.2, z=1.12, t=2.8)
    if etapa == "preparar":
        joice "Tenho um monte de foto dos trabalhos e quase nenhuma minha de que gosto. Topa passear e tirar umas, sem transformar isso numa produção?"
        $ cam25_foco(0.5, 0.25, z=1.12, t=2.4)
        joice "Queria uma foto em que não estivesse segurando alguma coisa para provar que fiz alguma coisa."
        call favor_historia_convite("foto_joice")
        if not _return:
            joice "Outra hora a gente passeia sem câmera. A moldura não tem pressa."
            hide joice
            return False
        if favor_historia_valor("foto_joice", "local") == "cafe":
            joice "Obrigada por combinar o café quando a chuva apertou. A janela resolveu fazer metade do cenário."
            $ g1_escurece("j2_cafe_noite" if time_period() == "noite" else "j2_cafe")
            $ cg_mostrar("j2_cafe_noite" if time_period() == "noite" else "j2_cafe")
            "{i}Vocês escolhem cadeira e reflexo no vidro, sem clientes identificáveis ao fundo.{/i}"
        else:
            show expression "joice passeio_thinking" as joice
            joice "Achei que sem desenho para segurar seria fácil. Agora tenho duas mãos completamente desempregadas."
            $ g1_escurece("j2_orla")
            $ cg_mostrar("j2_orla")
            "{i}Vocês escolhem um banco. Ela apoia o cotovelo no encosto e então recolhe o braço.{/i}"
            joice "Esse braço parecia emprestado. Prefiro assim."
        if favor_historia_valor("foto_joice", "duracao", 45) == 30:
            "{i}A saída curta fica neste mesmo lugar. A segunda composição muda só o ângulo.{/i}"
        joice "Pode começar. Depois a gente olha junto."
        # A troca vem antes da saída da CG: o dissolve já termina no gesto que o jogador vê.
        $ foto_joice_lugar("positive")
        $ g1_escurece()
        $ cg_retirar()
        $ cam25_foco(0.56, 0.3, z=1.16, t=2.2)
        menu (tipo="conversa"):
            "Pedir que conte uma coisa pequena do dia":
                joice "Um homem discutia com um saco de pão que não abria. Eu estava torcendo pelo pão."
                $ favor_escolher("foto_joice", "momento", "pao")
            "Oferecer um instante sem falar":
                joice "Assim está bom."
                $ favor_escolher("foto_joice", "momento", "silencio")
            "Mostrar a prévia antes de continuar":
                $ foto_joice_lugar("thinking")
                # Plano inteiro: o celular é da sua mão e não segue o zoom.
                $ cam25_sai(0.8)
                $ g1_celular(CGS[("j2_cafe_noite" if time_period() == "noite" else "j2_cafe") if favor_historia_valor("foto_joice", "local") == "cafe" else "j2_orla"]["arquivo"], 0.72 if favor_historia_valor("foto_joice", "local") == "cafe" else 0.26)
                joice "Gosto de onde estou, mas não dessa cara. Tentamos mais uma e paramos?"
                $ g1_celular()
                with dissolve
                $ foto_joice_lugar("neutral")
                $ favor_escolher("foto_joice", "momento", "previa")
        # O fundo entra e sai de foco enquanto alguém passa lá atrás.
        $ cam25_foco(0.5, 0.32, z=1.06, t=2.0, desfoque=6.0)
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
                if favor_historia_valor("foto_joice", "momento") == "pao":
                    joice "Revendo, quero o riso. Lembro do pão e começo de novo. Essa pode ficar."
                else:
                    joice "Revendo, quero o riso. Ele apareceu sem ninguém pedir. Essa pode ficar."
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
            $ cam25_foco(0.62, 0.5, z=1.18, t=2.2)
            joice "Pus perto do copo de lápis. Ele escondia metade; mudei o copo. A foto ganhou espaço."
            if favor_historia_valor("foto_joice", "versao") == "riso" and favor_historia_valor("foto_joice", "momento") == "pao":
                joice "Ainda me preocupo com aquele pão."
            elif favor_historia_valor("foto_joice", "versao") == "riso":
                joice "Ainda gosto do riso dessa foto, mesmo sem saber de onde ele veio."
            else:
                joice "Gosto do silêncio desse pedaço. Não precisou combinar com os desenhos."
        if favor_historia_valor("foto_joice", "copia"):
            joice "Posso te dar uma moldura pequena com esta foto. Autorizo esta impressão para você guardar em particular. Ou um bilhete, se preferir."
            menu (tipo="conversa"):
                "Aceitar a moldura com impressão privada autorizada":
                    $ favor_escolher("foto_joice", "impressao_autorizada", True)
                    $ favor_entregar("foto_joice", "foto_joice_moldura")
                    $ favor_escolher("foto_joice", "presente", "moldura")
                    joice "Fica só para você, como combinamos. Perfil e grupo continuam de fora."
                "Preferir o bilhete":
                    $ favor_entregar("foto_joice", "foto_joice_bilhete")
                    $ favor_escolher("foto_joice", "presente", "bilhete")
                    joice "Então vai o bilhete. A foto fica comigo."
                "Agradecer e recusar o presente":
                    $ favor_escolher("foto_joice", "presente", None)
                    joice "A impressão fica comigo. Nenhuma foto sai daqui."
        else:
            call favor_historia_presente("foto_joice", "foto_joice_bilhete", _("Joice oferece um bilhete: ‘Obrigada pela tarde. Gostei de não precisar mostrar trabalho.’ Não há retrato anexado."))
            $ favor_escolher("foto_joice", "presente", "bilhete" if favor_historia_valor("foto_joice", "presente_foto_joice_bilhete") else None)
        $ favor_retornar("foto_joice", "retorno")
    elif etapa == "continuidade":
        # Sem retrato guardado, o convite seguinte é para sair sem câmera.
        if favor_historia_valor("foto_joice", "versao") == "descartada":
            joice "Eu faria aquele passeio de novo. Da próxima vez a câmera pode ficar em casa."
        $ cam25_foco(0.52, 0.24, z=1.22, t=2.0, desfoque=4.0)
        if favor_historia_valor("foto_joice", "presente"):
            if favor_historia_valor("foto_joice", "presente") == "moldura":
                joice "A moldura achou um canto ou ficou disputando espaço com os cabos?"
            else:
                joice "O bilhete achou um canto ou ficou disputando espaço com os cabos?"
            menu (tipo="conversa"):
                "Quero deixar na mesa do quarto":
                    if not favor_escolher("foto_joice", "destino_presente", "quarto"):
                        $ favor_escolher("foto_joice", "destino_presente", "mochila")
                        "{i}A mesa está cheia. Você conserva o presente na mochila por enquanto.{/i}"
                "Vou conservar na mochila por enquanto":
                    $ favor_escolher("foto_joice", "destino_presente", "mochila")
        elif favor_historia_valor("foto_joice", "versao") != "descartada":
            joice "Foi bom sair sem a pasta de desenhos. Quero repetir essa parte, mesmo sem fotografia."
        $ favor_retornar("foto_joice", "continuidade")
    hide joice
    return True


# O núcleo exige convite para a área comum, presença de Joice e 15 min livres.
# Não aceita automaticamente foto_joice: o jardim é independente do retrato.
# O corpo da história está em favor_jardim_joice_cena. Este envelope garante a limpeza da cena (sprites
# de pessoas e animais) em qualquer saída: recusa, adiamento, folha cancelada ou fim normal. Só some o que a
# história trouxe; o fundo e as imagens que o chamador já tinha na tela ficam como estavam.
label favor_jardim_joice(etapa="conhecer"):
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    call favor_jardim_joice_cena(etapa) from _favor_jardim_joice_cena
    $ fh_cena_ok = _return
    $ cam25_sai(0)
    $ favor_cena_restaurar(fh_cena_antes)
    return fh_cena_ok

label favor_jardim_joice_cena(etapa="conhecer"):
    $ set_available("all")
    $ renpy.dynamic("fh_nome", "fh_tigela")
    # Jardim do prédio (nublado na semana de chuva, escuro à noite), Joice com a roupa da rotina
    # e o gato pequeno no piso, ao lado do banco. A entrega da tigela não mostra o gato.
    $ g1_tira_gente()
    show expression ("bg " + favor_bg_jardim()) as bg
    show expression favor_joice_imagem("neutral") as joice at g1_pe(1330, 0.70)
    $ g1_folhas("tufo")
    if etapa != "tigela":
        show favor_animal gato at favor_chao(840, 692, 0.13)
    with corte_de_plano
    if etapa == "conhecer":
        joice "Pode vir comigo para a área comum. Olha quem está à sombra do vaso. O pessoal do prédio cuida dele."
        # A CG só tem o jardim e o gato: entra depois da fala, para não esconder quem fala.
        $ g1_escurece("j1_chuva" if favor_bg_jardim() == "favor_jardim_joice_chuva" else "j1_seco")
        $ cg_mostrar("j1_chuva" if favor_bg_jardim() == "favor_jardim_joice_chuva" else "j1_seco")
        "{i}Um gato preto gira uma orelha, ainda deitado. Vocês reduzem o passo.{/i}"
        $ g1_escurece()
        $ cg_retirar()
        $ cam25_foco(0.55, 0.42, z=1.12, t=2.4)
        if favor_historia_valor("foto_joice", "versao") == "descartada":
            joice "Hoje sem câmera, nem a do celular. Só a gente e o gato."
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
        $ cam25_foco(0.64, 0.3, z=1.16, t=2.0)
        joice "Já ouvi três nomes. Quer pensar num apelido nosso? Sem obrigação de ele atender."
        call favor_jardim_escolher_nome
        $ favor_escolher("foto_joice", "jardim_encontro", True)
        $ cam25_foco(0.5, 0.45, z=1.1, t=2.0)
        joice "Acho que ele não aprovou nem rejeitou. Está esperando proposta de trabalho melhor."
    elif etapa == "tigela":
        $ cam25_foco(0.62, 0.3, z=1.1, t=2.6)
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
        $ cam25_foco(0.54, 0.42, z=1.12, t=2.6)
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
