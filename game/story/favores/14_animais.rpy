# O corpo da história está em favor_historia_animais_cena. Este envelope garante a limpeza da cena (sprites
# de pessoas e animais) em qualquer saída: recusa, adiamento, folha cancelada ou fim normal. Só some o que a
# história trouxe; o fundo e as imagens que o chamador já tinha na tela ficam como estavam.
label favor_historia_animais(etapa="preparar"):
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    call favor_historia_animais_cena(etapa) from _favor_historia_animais_cena
    $ fh_cena_ok = _return
    $ favor_cena_restaurar(fh_cena_antes)
    return fh_cena_ok

label favor_historia_animais_cena(etapa="preparar"):
    $ set_available("all")
    $ favor_historia_pessoa("bento", "retorno_neutral" if etapa in ("retorno", "continuidade") else "neutral")
    # Pingo no chão, à esquerda de Bento, na pose da ação real e em escala de cão ao lado de uma pessoa.
    if etapa in ("preparar", "retorno"):
        show favor_animal pingo_deitado at favor_chao(480, 700, 0.20)
    elif etapa == "continuidade":
        show favor_animal pingo_sentado at favor_chao(790, 688, 0.12)
    if etapa == "preparar":
        "{i}No plantão do Pátio Animal, Bento endireita os folhetos. Pingo, seu cão caramelo, dorme fora da passagem. Uma orelha se mexe quando a cadeira range.{/i}"
        $ favor_historia_pessoa("bento", "positive")
        favor_bento "Trabalha meio período. Uma orelha por vez. Não é ele na página: esse já mora comigo e acha que o sofá também."
        call convivencia_trocar_contato("favor_bento")
        $ favor_historia_pessoa("bento", "neutral")
        $ favor_historia_pessoa("bento", "thinking")
        favor_bento "Na foto é Jujuba, acolhida por alguém da equipe enquanto procuram um próximo lar. A foto parece lamber a tela; meu texto parece dar bronca."
        $ favor_historia_pessoa("bento", "neutral")
        favor_bento "Me ajuda quarenta e cinco minutos? Queria dar vontade de conhecer e de perguntar."
        call favor_historia_convite("animais")
        if not _return:
            favor_bento "Tudo bem. Quando voltar, a gente confere o que continua atual nas notas."
            return False
        call screen favor_folha(_("Jujuba fora da pose"), [(_("Uma observação"), _("Gosta de buscar a bola em alguns momentos com pessoas conhecidas.")), (_("Aproximação"), _("Demora a se aproximar de pessoas novas. A foto foi feita por alguém que ela já conhece.")), (_("Pergunta aberta"), _("Convivência com outros animais ainda precisa ser conversada e avaliada pela equipe.")), (_("Como conhecer"), _("Conversar com Bento no plantão e combinar um encontro acompanhado. Endereço de acolhimento e dados de interessados não aparecem."))], origem=_("Notas revisadas pela equipe · não são garantia para qualquer casa"), imagem=favor_historia_asset("jujuba_fotos", "artefatos"))
        $ cg_mostrar("favor_animais")
        "{i}Pingo estica a pata. Bento recua a cadeira para deixar espaço e só então continua.{/i}"
        favor_bento "Algumas pessoas chegam querendo escolher no minuto. Outras acham que precisam saber tudo antes de perguntar. Queria um meio do caminho."
        $ cg_retirar()
        call screen favor_folha(_("Apresentar sem apertar o passo"), [(_("Informações que permanecem visíveis"), _("Aproximação gradual; convivência ainda a conversar; primeiro encontro acompanhado."))], [("rotina", _("Começar por um pouco do dia de Jujuba"), _("Foto junto da bola → observações → pergunta aberta → combinar conversa com a equipe. O retrato de focinho fica depois.")), ("encontro", _("Começar pelo convite a um encontro acompanhado"), _("Venha conversar sobre conhecer Jujuba → rotina → aproximação gradual → pergunta sobre outros animais."))], origem=_("Página local · sem envio, cobrança ou adoção"), imagem=favor_historia_asset("bento_folhetos", "artefatos"))
        if _return is False:
            return False
        $ favor_escolher("animais", "formato", _return)
        if _return == "rotina":
            favor_bento "Ela está fazendo alguma coisa, não esperando alguém decidir a vida inteira pela foto. Não vamos demitir o focinho, só mudar de lugar."
        else:
            favor_bento "A pessoa sabe que pode chegar com dúvida. A primeira conversa já é uma coisa inteira."
        menu (tipo="conversa"):
            "Jujuba espera a bola com uma pessoa conhecida":
                $ favor_escolher("animais", "legenda", "bola")
            "Um momento no acolhimento; conheça também sua rotina":
                $ favor_escolher("animais", "legenda", "rotina")
        call screen favor_folha(_("Revisão com Bento"), [(_("Aproximação"), _("Demora com pessoas novas. Esta informação fica junto da foto, não escondida no fim.")), (_("Ainda precisamos conversar"), _("Convivência com outros animais permanece em aberto.")), (_("Onde Jujuba está"), _("Em lar temporário, com alguém da equipe, até aparecer um lar que combine. Esta apresentação não muda isso.")), (_("Próxima ação"), _("Combinar uma conversa com a equipe. Isso não confirma visita, adoção nem retirada."))], [("aprovado", _("Conferir os três blocos com Bento"), _("Bento reconhece a cadela e a conversa que poderá ter. A versão é recebida por ele."))], origem=_("Aprovação da apresentação, não decisão sobre o animal"))
        if _return is False:
            return False
        $ favor_escolher("animais", "apresentacao_revisada", True)
        favor_bento "Agora reconheço a Jujuba e reconheço a conversa."
        menu (tipo="conversa"):
            "Deixar Pingo descansar":
                $ favor_escolher("animais", "pingo", "descanso")
                favor_bento "Ele agradece com esse silêncio enorme."
            "Perguntar se a tigela deve ficar mais perto":
                $ favor_escolher("animais", "pingo", "agua")
                favor_bento "Pode deixar onde está. Conhece o caminho. Vamos só manter a passagem livre."
            "Pedir uma foto, sem chamar ou mover Pingo":
                favor_bento "Daqui, sem chamar. Se levantar, fica para outro dia."
                menu (tipo="conversa"):
                    "Guardar a foto consentida enquanto ele continua deitado":
                        $ favor_escolher("animais", "pingo", "foto_autorizada")
                    "Desistir da foto e só observar":
                        $ favor_escolher("animais", "pingo", "descanso")
        $ favor_retornar("animais", "preparar")
    elif etapa == "retorno":
        if favor_historia_valor("animais", "formato") == "rotina":
            favor_bento "Perguntaram como a Jujuba começa uma brincadeira. Conversamos sobre o tempo dela antes de falar em visita."
            call convivencia_trocar_contato("favor_bento")
        else:
            favor_bento "Alguém perguntou como funciona conhecer a Jujuba. Ainda pensa no horário. Combinamos conversar de novo, não uma chegada surpresa."
        $ favor_historia_pessoa("bento", "retorno_thinking")
        favor_bento "A pergunta sobre outros animais continua. Não vou preencher só para o cartaz parecer pronto."
        favor_bento "E ela segue no lar temporário, com a equipe. Hoje ninguém levou bicho nenhum, só ideia."
        $ favor_historia_pessoa("bento", "retorno_neutral")
        if favor_historia_valor("animais", "pingo") == "foto_autorizada":
            favor_bento "A foto ficou a cara da despedida. Ele dormiu até eu guardar os folhetos."
        else:
            favor_bento "Pingo dormiu enquanto guardava tudo. A pausa venceu."
        "{i}Bento deixa os papéis que insistem em abrir e puxa uma cadeira.{/i}"
        $ favor_historia_pessoa("bento", "retorno_positive")
        favor_bento "Hoje quem precisava aprender a sentar um pouco era eu."
        $ favor_historia_pessoa("bento", "retorno_neutral")
        $ favor_retornar("animais", "retorno")
        $ favor_concluir("animais", "apresentacao_e_devolutiva")
        call favor_historia_presente("animais", "bento_caderno_campo", _("Bento oferece um caderno de campo com orientações de primeiro contato e folhas em branco. Não contém dados privados nem fotos recusadas."))
        call favor_historia_acesso("animais", _("Ele pode combinar um passeio de vinte minutos com Pingo. Bento segura a guia; o cão precisa querer sair. É independente de conhecer Jujuba."))
    elif etapa == "continuidade":
        favor_bento "O horário está combinado. Agora falta perguntar para o único que não usa agenda."
        call convivencia_trocar_contato("favor_bento")
        "{i}Pingo levanta ao ver Bento com a guia e caminha até a porta. O passeio começa na rua de acesso do centro.{/i}"
        menu (tipo="conversa"):
            "Caminhar junto, deixando Bento segurar a guia":
                "{i}Pingo para no mesmo canto duas vezes. Bento espera antes de seguir.{/i}"
                $ favor_escolher("animais", "passeio", "caminhar")
            "Observar um pequeno trecho e voltar mais cedo":
                "{i}Você acompanha o primeiro trecho e combina a volta. Bento mantém a guia e o ritmo de Pingo.{/i}"
                $ favor_escolher("animais", "passeio", "curto")
            "Preferir conversar no banco":
                favor_bento "Também cabe. A volta com ele faço depois; não vou registrar passeio seu por ter vindo conversar."
                $ favor_escolher("animais", "passeio", "banco")
        # O passeio só aparece se aconteceu: ao escolher o banco, Pingo fica descansando. Na entrada ele fica no
        # patamar diante da porta, onde o chão é real (nunca sobre o gradil, a mureta ou o portão), menor por estar mais longe.
        if favor_historia_valor("animais", "passeio") != "banco":
            show favor_animal pingo_guia at favor_chao(790, 688, 0.15)
        else:
            show favor_animal pingo_deitado at favor_chao(790, 688, 0.13)
        if favor_historia_valor("animais", "passeio") != "banco":
            favor_bento "Acho que o passeio dele tem capítulos. Sempre relê esse canto."
            favor_bento "Ele volta pra casa comigo, claro. Hoje você só veio de acompanhante."
            if favor_historia_valor("animais", "presente_bento_caderno_campo"):
                menu (tipo="conversa"):
                    "Anotar o pequeno percurso no caderno recebido":
                        $ favor_escolher("animais", "anotacao_passeio", True)
                    "Guardar só a conversa":
                        pass
        $ favor_retornar("animais", "continuidade")
    $ renpy.hide("favor_pessoa")
    $ renpy.hide("favor_banco")
    return True
