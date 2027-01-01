# O corpo da história está em favor_historia_animais_cena. Este envelope garante a limpeza da cena (sprites
# de pessoas e animais) em qualquer saída: recusa, adiamento, folha cancelada ou fim normal. Só some o que a
# história trouxe; o fundo e as imagens que o chamador já tinha na tela ficam como estavam.
label favor_historia_animais(etapa="preparar"):
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    call favor_historia_animais_cena(etapa) from _favor_historia_animais_cena
    $ fh_cena_ok = _return
    $ cam25_corta()
    $ favor_cena_restaurar(fh_cena_antes)
    return fh_cena_ok

label favor_historia_animais_cena(etapa="preparar"):
    $ set_available("all")
    if etapa in ("preparar", "retorno"):
        # A sala vista de cima: Pingo na almofada, fora da passagem, e a mesa dos folhetos.
        # No retorno a câmera abre em quem dorme e só depois chega em quem fala.
        $ g2_corte("animais_sala", foco=(0.28, 0.54, 1.16) if etapa == "retorno" else None)
        $ g2_animal("pingo_deitado", 520, 736, 0.22)
        if etapa == "preparar":
            $ g2_bento("neutral")
        else:
            $ g2_bento("retorno_neutral", 1330, 1110, 0.63, zorder=42)
            $ g2_cam25_animal(0.28, 0.54, 1.16, t=0)
        with corte_de_plano
        if etapa == "retorno":
            $ g2_cam25_animal(0.62, 0.36, 1.05, t=3.4)
    elif etapa == "continuidade":
        $ favor_historia_pessoa("bento", "retorno_neutral")
        # Pingo espera na porta, no chão do patamar, menor por estar longe.
        $ g2_animal("pingo_sentado", 790, 688, 0.12)
        $ g2_cam25_animal(0.42, 0.42, 1.06, t=3.0)
    if etapa == "preparar":
        $ g2_cam25_animal(0.36, 0.46, 1.08, t=4.0)
        "{i}No plantão do Pátio Animal, Bento endireita os folhetos. Pingo, seu cão caramelo, dorme fora da passagem. Uma orelha se mexe quando a cadeira range.{/i}"
        $ g2_bento("positive")
        $ g2_cam25_animal(0.66, 0.36, 1.08, t=1.8)
        favor_bento "Esse aí trabalha meio período, uma orelha de cada vez. O cachorro da página é outro. Esse é cria lá de casa e acha que o sofá é dele."
        call convivencia_trocar_contato("favor_bento")
        $ g2_bento("thinking")
        $ g2_cam25_animal(0.92, 0.62, 1.16, t=2.0)
        favor_bento "Na foto é a Jujuba. Ela tá com uma pessoa da equipe enquanto a gente procura um lar. Tu olha a foto e parece que ela vai lamber a tela. Depois lê o meu texto e acha que levou bronca."
        $ g2_bento("neutral")
        $ g2_cam25_animal(0.72, 0.32, 1.12, t=1.8)
        favor_bento "Tu tem uns quarenta e cinco minutos pra fortalecer aqui? Eu queria que a pessoa lesse e ficasse com vontade de conhecer a Jujuba. E de perguntar mais sobre ela também."
        call favor_historia_convite("animais")
        if not _return:
            favor_bento "De boa. Quando tu voltar, a gente vê se essas notas ainda valem."
            return False
        call screen favor_folha(_("Jujuba fora da pose"), [(_("Uma observação"), _("Gosta de buscar a bola em alguns momentos com pessoas conhecidas.")), (_("Aproximação"), _("Demora a se aproximar de pessoas novas. A foto foi feita por alguém que ela já conhece.")), (_("Pergunta aberta"), _("Convivência com outros animais ainda precisa ser conversada e avaliada pela equipe.")), (_("Como conhecer"), _("Conversar com Bento no plantão e combinar um encontro acompanhado. Endereço de acolhimento e dados de interessados não aparecem."))], origem=_("Notas revisadas pela equipe · não são garantia para qualquer casa"), imagem=favor_historia_asset("jujuba_fotos", "artefatos"))
        $ g2_cg("favor_animais")
        "{i}Pingo estica a pata. Bento recua a cadeira para deixar espaço e só então continua.{/i}"
        favor_bento "Tem gente que já brota querendo escolher. E tem gente que acha que precisa saber tudo antes de perguntar. Eu queria um meio do caminho."
        $ cg_retirar()
        $ g2_animal("pingo_deitado", 520, 736, 0.22)
        $ g2_bento("neutral")
        with dissolve
        call screen favor_folha(_("Apresentar sem apertar o passo"), [(_("Informações que permanecem visíveis"), _("Aproximação gradual; convivência ainda a conversar; primeiro encontro acompanhado."))], [("rotina", _("Começar por um pouco do dia de Jujuba"), _("Foto junto da bola → observações → pergunta aberta → combinar conversa com a equipe. O retrato de focinho fica depois.")), ("encontro", _("Começar pelo convite a um encontro acompanhado"), _("Venha conversar sobre conhecer Jujuba → rotina → aproximação gradual → pergunta sobre outros animais."))], origem=_("Página local · sem envio, cobrança ou adoção"), imagem=favor_historia_asset("bento_folhetos", "artefatos"))
        if _return is False:
            favor_bento "Sem pressa. Os cartões ficam aqui até a gente decidir."
            return False
        $ favor_escolher("animais", "formato", _return)
        if _return == "rotina":
            favor_bento "Nessa aqui dá pra ver o que ela tá fazendo. Bora começar por ela? A do focinho vem depois."
        else:
            favor_bento "Aí a pessoa já sabe que pode chegar com dúvida. Se for só pra trocar uma ideia, já tá ótimo."
        $ rw_audio_direct("climax")
        menu (tipo="conversa"):
            "Jujuba espera a bola com uma pessoa conhecida":
                $ favor_escolher("animais", "legenda", "bola")
                favor_bento "Essa aí já deu o papo sozinha!"
            "Um momento no acolhimento. Conheça também sua rotina":
                $ favor_escolher("animais", "legenda", "rotina")
                favor_bento "Essa dá vontade de perguntar como é o resto do dia dela."
        call screen favor_folha(_("Revisão com Bento"), [(_("Aproximação"), _("Demora com pessoas novas. Esta informação fica junto da foto, não escondida no fim.")), (_("Ainda precisamos conversar"), _("Convivência com outros animais permanece em aberto.")), (_("Onde Jujuba está"), _("Em lar temporário, com alguém da equipe, até aparecer um lar que combine. Esta apresentação não muda isso.")), (_("Próxima ação"), _("Combinar uma conversa com a equipe. Isso não confirma visita, adoção nem retirada."))], [("aprovado", _("Conferir os cartões com Bento"), _("Bento reconhece a cadela e a conversa que poderá ter. A versão é recebida por ele."))], origem=_("Aprovação da apresentação, não decisão sobre o animal"))
        if _return is False:
            favor_bento "Tranquilo. Eu guardo esse aqui, e a gente olha de novo outro dia."
            return False
        $ rw_audio_direct("calma")
        $ favor_escolher("animais", "apresentacao_revisada", True)
        $ g2_bento("positive")
        $ g2_cam25_animal(0.74, 0.32, 1.10, t=1.6)
        favor_bento "Aí sim, essa é a Jujuba! Era esse papo que eu queria ter com geral. Valeu mesmo!"
        $ g2_bento("neutral")
        $ g2_cam25_animal(0.42, 0.46, 1.08, t=2.2)
        menu (tipo="conversa"):
            "Deixar Pingo descansar":
                $ favor_escolher("animais", "pingo", "descanso")
                favor_bento "Olha o silêncio dele. Isso é um ‘tamo junto’ enorme."
            "Perguntar se a tigela deve ficar mais perto":
                $ favor_escolher("animais", "pingo", "agua")
                favor_bento "Pode deixar onde tá, que ele conhece o caminho. Só não fecha a passagem."
            "Pedir uma foto, sem chamar ou mover Pingo":
                favor_bento "Pode, mas daqui, sem chamar. Se ele levantar, fica pra próxima."
                menu (tipo="conversa"):
                    "Guardar a foto consentida enquanto ele continua deitado":
                        $ favor_escolher("animais", "pingo", "foto_autorizada")
                    "Desistir da foto e só observar":
                        $ favor_escolher("animais", "pingo", "descanso")
        $ favor_retornar("animais", "preparar")
    elif etapa == "retorno":
        if favor_historia_valor("animais", "formato") == "rotina":
            favor_bento "Me perguntaram como a Jujuba começa uma brincadeira. A gente falou do tempo dela primeiro, e só depois de visita."
            call convivencia_trocar_contato("favor_bento")
        else:
            favor_bento "Uma pessoa quis saber como faz pra conhecer a Jujuba. Ela ainda tá vendo o horário, então a gente vai se falar de novo. Chegar de surpresa não rola."
        $ g2_bento("retorno_thinking", 1330, 1110, 0.63, zorder=42)
        $ g2_cam25_animal(0.62, 0.34, 1.07, t=2.4)
        favor_bento "Se ela se dá com outros bichos, a gente ainda não sabe. E eu não vou mandar caô só pro cartaz ficar bonito."
        favor_bento "Ela continua no lar temporário, com a equipe. Hoje ninguém levou bicho nenhum pra casa, só ideia."
        favor_bento "E tu? Se fosse conhecer a Jujuba, perguntava o que primeiro?"
        menu (tipo="conversa"):
            "Do que ela tem medo":
                favor_bento "De barulho de portão. Pô, ninguém nunca tinha me perguntado isso!"
            "Como ela brinca":
                favor_bento "Ela traz a bola e não devolve nem na moral. A brincadeira é essa!"
            "Se ela gosta de gente nova":
                favor_bento "Se amarra! Mas só depois de uns dez minutos. Eu espero junto com ela."
        $ g2_bento("retorno_neutral", 1330, 1110, 0.63, zorder=42)
        if favor_historia_valor("animais", "pingo") == "foto_autorizada":
            $ g2_cam25_animal(0.28, 0.54, 1.16, t=2.4)
            favor_bento "Essa foto ficou a cara da despedida. Ele dormiu até eu guardar o último folheto."
        else:
            $ g2_cam25_animal(0.28, 0.54, 1.16, t=2.4)
            favor_bento "Eu guardando tudo na correria e o Pingo apagadão ali, ó... Nem pra abrir um olho!"
        # A cadeira vai para perto da almofada, longe dos folhetos.
        $ g2_corte()
        $ g2_animal("pingo_deitado", 520, 736, 0.22)
        $ g2_bento_pose("bento_sentado", g2_bento_cadeira, zorder=42)
        $ g2_cam25_animal(0.38, 0.46, 1.10, t=2.4)
        with corte_de_plano
        "{i}Bento deixa os papéis que insistem em abrir e puxa uma cadeira.{/i}"
        $ g2_cam25_animal(0.14, 0.44, 1.18, t=2.6)
        favor_bento "Quem tava precisando sentar um pouco hoje era eu."
        $ favor_retornar("animais", "retorno")
        $ favor_concluir("animais", "apresentacao_e_devolutiva")
        call favor_historia_presente("animais", "bento_caderno_campo", _("Bento oferece um caderno de campo com orientações de primeiro contato e folhas em branco. Não contém dados privados nem fotos recusadas."))
        call favor_historia_acesso("animais", _("Ele pode combinar um passeio de vinte minutos com Pingo. Bento segura a guia; o cão precisa querer sair. É independente de conhecer Jujuba."))
    elif etapa == "continuidade":
        favor_bento "O horário a gente já marcou. Agora falta desenrolar com o único que não usa agenda."
        call convivencia_trocar_contato("favor_bento")
        $ g2_cam25_animal(0.42, 0.50, 1.11, t=2.4)
        "{i}Pingo vê a guia na mão de Bento e já vai para a porta.{/i}"
        menu (tipo="conversa"):
            "Caminhar junto, deixando Bento segurar a guia":
                call g2_passeio_na_rua from _g2_passeio_na_rua
                "{i}Pingo para no mesmo canto duas vezes. Bento espera antes de seguir.{/i}"
                $ favor_escolher("animais", "passeio", "caminhar")
            "Observar um pequeno trecho e voltar mais cedo":
                call g2_passeio_na_rua from _g2_passeio_na_rua_1
                "{i}Você acompanha o primeiro trecho e combina a volta. Bento mantém a guia e o ritmo de Pingo.{/i}"
                $ favor_escolher("animais", "passeio", "curto")
            "Preferir conversar no banco":
                favor_bento "Também tá valendo. Depois eu dou um rolé com ele. Só não vou anotar passeio no seu nome, hein? Hoje foi só conversa."
                $ favor_escolher("animais", "passeio", "banco")
        # O passeio só aparece se aconteceu: ao escolher o banco, Pingo fica descansando na porta.
        if favor_historia_valor("animais", "passeio") == "banco":
            $ g2_animal("pingo_deitado", 790, 688, 0.13)
            $ g2_cam25_animal(0.70, 0.40, 1.06, t=2.4)
        else:
            # Um save antigo pode voltar aqui ainda com o fundo da porta.
            $ g2_corte(None if plano_nome().startswith("pontes_rua") else "pontes_rua")
            $ g2_bento_pose("bento_passeio", g2_passeio_perto)
            with corte_de_plano
            $ cam25_foco(0.60, 0.40, 1.04, t=2.4)
            favor_bento "É sempre assim. Passou por aqui, ele para pra cheirar esse mesmo canto."
            $ cam25_foco(0.48, 0.52, 1.14, t=2.6)
            favor_bento "Ele volta pra casa comigo, né? Hoje tu só veio de acompanhante."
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

# A calçada de acesso: Bento e Pingo inteiros, ligados pela guia.
label g2_passeio_na_rua:
    $ g2_corte("pontes_rua")
    $ g2_bento_pose("bento_passeio", g2_passeio_longe)
    with corte_de_plano
    $ cam25_foco(0.52, 0.46, 1.06, t=3.0)
    return
