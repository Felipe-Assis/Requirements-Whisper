# Envelope como o das outras histórias: em qualquer saída, some o que a cena trouxe e volta o fundo de antes.
label favor_historia_prova(etapa="preparar"):
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    call favor_historia_prova_cena(etapa) from _favor_historia_prova_cena
    $ fh_cena_ok = _return
    $ cam25_sai(0)
    $ favor_cena_restaurar(fh_cena_antes)
    return fh_cena_ok

label favor_historia_prova_cena(etapa="preparar"):
    $ set_available("all")
    if etapa == "preparar":
        # Helena de pé no quadro; a mesa só aparece quando a conversa vai para ela.
        $ campus_corte("quadro")
        $ campus_quadro_prova(inteiro=False)
        $ favor_pose("helena", "quadro_neutral", 1010, 0.62)
        with corte_de_plano
        "{i}Na aula de Projeto e Sociedade, sua optativa de verão, a professora [NOME_FAVOR_HELENA] escreve o aviso da prova no quadro. A caneta falha em ‘COM CONSULTA’, e ela termina a palavra com outra cor.{/i}"
        $ campus_quadro_prova()
        $ cam25_foco(0.5, 0.2, z=1.22, t=2.2)
        favor_helena "Chegou na hora! A prova são dois casos curtos. Eu quero ver o que vocês fariam e o que ainda iam precisar perguntar. E podem trazer o resumo de vocês."
        call convivencia_trocar_contato("favor_helena")
        favor_helena "Só que a mesa é pequena, então tragam pouco papel, com o resumo em ordem pra achar as coisas na hora. E a nota é só desta optativa."
        call favor_historia_convite("prova")
        if not _return:
            favor_helena "Sem problema. Quem não participa não fica com zero, e pra conversar eu continuo por aqui."
            return False
        $ campus_corte("estudo")
        show colega_optativa neutral at g1_pe(800, 0.72)
        with corte_de_plano
        $ cam25_foco(0.4, 0.3, z=1.12, t=2.6)
        "{i}Na mesa de revisão, um colega chega com a mochila ainda no ombro.{/i}"
        favor_colega "Eu não consegui vir no dia da explicação. Dá pra gente voltar do começo?"
        # Do colega para os papéis na mesa, e de volta quando ele responde.
        $ cam25_foco(0.5, 0.4, z=1.14, t=1.8)
        "{i}Você abre o exemplo do guarda-chuva. Seu resumo repete ‘confirmar com a pessoa’ seis vezes, sem dizer o quê.{/i}"
        call screen favor_folha(_("Trinta minutos antes da prova"), [(_("A folha disponível para todos"), _("Observar o que muda; registrar; perguntar o que falta; conferir com um exemplo.")), (_("Sobre a avaliação"), _("Questão 1: atualização, 2 pontos; verificação, 2. Questão 2: explicitar informação faltante, 3; pergunta ou hipótese coerente, 3. Descanso e amizade não entram na nota."))], [("simulado", _("Fazer perguntas um ao outro"), _("Quem recebe o guarda-chuva quando a sala fecha? A pergunta vai para o topo da folha.")), ("fluxo", _("Reconstruir o empréstimo num desenho"), _("Pessoa retira → sala registra → devolução. O fechamento da sala fica marcado como lacuna.")), ("descanso", _("Guardar a folha e descansar"), _("Você conserva o resumo básico e confere o horário. Não há erro automático por descansar."))], origem=_("Projeto e Sociedade · estudo opcional"), imagem=favor_historia_asset("aviso_prova", "artefatos"), tema="prova")
        if _return is False:
            favor_colega "Tudo bem. Eu vou relendo daqui, e a gente estuda outra hora."
            return False
        $ favor_escolher("prova", "estudo", _return)
        $ cam25_foco(0.42, 0.28, z=1.16, t=1.6, desfoque=4.0)
        if _return == "descanso":
            favor_colega "Hoje nem eu tô entendendo a minha letra. Vamos fechar o caderno?"
        else:
            favor_colega "Agora sim eu sei o que perguntar! Antes eu lia ‘confirmar com a pessoa’ seis vezes e não sabia confirmar o quê."
        $ favor_retornar("prova", "preparar")
    elif etapa == "evento":
        # Do outro lado da mesa, de pé: é ela quem recolhe a folha.
        $ campus_corte("estudo")
        $ favor_pose("helena", "positive", 1180, 0.74)
        with corte_de_plano
        $ cam25_foco(0.62, 0.25, z=1.1, t=2.4)
        "{i}É dia da prova. [NOME_FAVOR_HELENA] distribui as folhas e espera todo mundo se sentar.{/i}"
        favor_helena "Se tiver alguma coisa mal explicada, escrevam. Eu não ganho ponto por confundir vocês!"
        call convivencia_trocar_contato("favor_helena")
        $ favor_pose("helena", "neutral", 1180, 0.74)
        # O que a pessoa fez no estudo aparece na mesa, sem mexer na nota.
        $ cam25_foco(0.44, 0.32, z=1.12, t=1.8, desfoque=3.0)
        if favor_historia_valor("prova", "estudo") == "simulado":
            "{i}No topo do seu resumo está a pergunta que vocês anotaram: quem recebe o guarda-chuva quando a sala fecha?{/i}"
        elif favor_historia_valor("prova", "estudo") == "fluxo":
            "{i}O desenho do empréstimo está no seu resumo, com o fechamento da sala marcado como lacuna.{/i}"
        elif favor_historia_valor("prova", "estudo") == "descanso":
            "{i}Você chega sem pressa. O resumo básico já está na mesa.{/i}"
        $ renpy.dynamic("fh_prova_entregue")
        $ fh_prova_entregue = False
        $ cam25_foco(0.61, 0.24, z=1.2, t=1.6)
        favor_helena "Na primeira questão, em vez de descrever, você faz direto no suporte. Eu leio o que ficar na ficha."
        while not fh_prova_entregue:
            call screen prova_questao(_("Questão 1 · o que muda?"), [(_("Caso fictício"), _("Há quatro guarda-chuvas disponíveis. Uma pessoa retira um. Outra consulta o suporte. O que atualizar e como verificar?"))], [("registro_verificacao", _("Registrar, atualizar para três e comparar ficha e suporte"), _("Após a retirada, registrar três disponíveis. Outra pessoa consulta a mesma informação. Conferir a ficha contra o suporte.")), ("registro", _("Registrar a retirada e atualizar para três"), _("O número acompanha a retirada. A resposta ainda não descreve uma verificação.")), ("aparencia", _("Mudar a cor do título"), _("O título fica legível. Sem mudar o registro, ele ainda pode anunciar quatro guarda-chuvas."))], origem=_("Rascunho · pode ser revisto antes de entregar"), imagem=favor_prova_folha("branco"), solucao="registro_verificacao", mesa=True)
            if _return is False:
                favor_helena "Eu guardo como rascunho, isso ainda não conta como prova entregue. Se quiser, a gente combina a reposição."
                $ favor_escolher("prova", "interrompida", True)
                return False
            $ favor_escolher("prova", "resposta_1", _return)
            if _return == "registro_verificacao":
                "Você registra três guarda-chuvas disponíveis e compara a ficha com o suporte: a próxima consulta precisa mostrar a retirada."
            call screen prova_questao(_("Questão 2 · atraso de quem?"), [(_("Enunciado"), _("Quando uma devolução for atrasada, avisar a pessoa responsável.")), (_("Esclarecimento de Helena"), _("O horário e a pessoa responsável não foram definidos. Anote a dúvida ou declare sua hipótese."))], [("ambiguidade", _("Perguntar prazo e responsável antes de definir o aviso"), _("Depois de qual prazo? Quem recebe o aviso? Confirmar essas duas informações.")), ("hipotese", _("Propor fechamento da sala, explicitamente como hipótese"), _("Suponho devolução até o fechamento e aviso a quem cuida da sala; confirmar antes de usar.")), ("regra", _("Definir aviso a quem pegou emprestado, às 18h"), _("Enviar o aviso às 18h. Esta resposta não explica de onde vieram horário e destinatário."))], origem=_("Mesmo esclarecimento para toda a turma"), imagem=favor_prova_folha("branco"), solucao="ambiguidade")
            if _return is False:
                favor_helena "Tudo bem, a gente para aqui. Se quiser repor, me procura."
                $ favor_escolher("prova", "interrompida", True)
                return False
            $ favor_escolher("prova", "resposta_2", _return)
            if _return == "ambiguidade":
                "Sua resposta pergunta qual é o prazo e quem recebe o aviso. Assim, não transforma uma hipótese em regra confirmada."
            menu (tipo="conversa"):
                "Entregar estas respostas":
                    $ fh_prova_entregue = True
                "Rever as respostas":
                    pass
                "Guardar rascunho e pedir reposição":
                    favor_helena "Tudo bem, a gente combina outro dia. Só que rascunho não vale nota."
                    $ favor_escolher("prova", "interrompida", True)
                    return False
        $ favor_escolher("prova", "entregue", True)
        $ favor_escolher("prova", "nota_original", favor_prova_nota(favor_historia_valor("prova", "resposta_1"), favor_historia_valor("prova", "resposta_2")))
        $ favor_retornar("prova", "evento")
        # A folha sai da sua mão com as respostas a lápis; a correção só aparece na devolutiva.
        $ cam25_sai()
        $ favor_prova_mostrar_folha("entregue")
        favor_helena "Recebi. Eu devolvo com os comentários do lado das suas respostas."
        $ renpy.hide("prova_folha")
    elif etapa == "retorno":
        # Sentada, com as folhas na mão; sobra lugar à esquerda para a folha devolvida.
        $ campus_corte("estudo")
        $ favor_pose("helena", "folhas_neutral", 1500, 0.5, 765)
        with corte_de_plano
        $ cam25_foco(0.7, 0.4, z=1.12, t=2.6)
        "{i}Alguns dias depois, [NOME_FAVOR_HELENA] está com as folhas corrigidas na mão e separa a sua.{/i}"
        if biblioteca_nota:
            favor_helena "Naquela sua anotação da biblioteca você separou o que é fonte, o que é interpretação e o que é pergunta. Usa ela pra reler os meus comentários. A nota da prova continua saindo só do que você entregou."
        $ g1_escurece("favor_prova")
        $ cg_mostrar("favor_prova")
        $ favor_pose("helena", "folhas_thinking", 1500, 0.5, 765)
        favor_helena "Aqui eu escrevi ‘faltou contexto no enunciado’. Isso é bronca em mim, não em você. O enunciado é meu."
        if favor_historia_valor("prova", "resposta_1") == "registro_verificacao":
            favor_helena "Essa resposta ficou forte. Eu consigo repetir o que você fez e comparar o resultado."
        else:
            favor_helena "Tira um guarda-chuva do desenho. Que número a próxima pessoa encontra? E como você confere?"
        if favor_historia_valor("prova", "resposta_2") == "regra":
            favor_helena "E as seis da tarde, de onde saíram? Como hipótese até faz sentido, só faltou dizer que era hipótese."
        elif favor_historia_valor("prova", "resposta_2") == "hipotese":
            favor_helena "Na segunda você propôs um caminho e disse o que ainda precisava confirmar. Gostei."
        else:
            favor_helena "Na segunda, a sua pergunta foi direto no que faltava."
        $ g1_escurece()
        $ cg_retirar()
        # Plano inteiro: a folha revista entra à esquerda dela.
        $ cam25_sai(1.4)
        call screen favor_folha(_("Folha devolvida"), [(_("Nota original da optativa"), str(favor_historia_valor("prova", "nota_original", 0)) + _(" / 10 · fica entre você e Helena; não altera a avaliação do estágio.")), (_("Anotação de Helena"), favor_prova_anotacao(favor_historia_valor("prova", "resposta_1"), favor_historia_valor("prova", "resposta_2")))], origem=_("Original preservado; eventual revisão fica ao lado"), imagem=favor_prova_folha("devolvida"), tema="prova")
        if favor_historia_valor("prova", "nota_original", 0) >= 10:
            # Com a nota cheia não há o que completar: oferecer a revisão seria prometer uma melhora que não existe.
            favor_helena "Nota cheia! Você já explicou como vai conferir se deu certo e até o que ainda precisa perguntar. Não tenho mais ponto pra te dar."
        else:
            menu (tipo="conversa"):
                "Completar a resposta com verificação e pergunta explícita":
                    $ renpy.dynamic("fh_nota_antes")
                    $ fh_nota_antes = favor_historia_valor("prova", "nota_original", 0)
                    $ favor_escolher("prova", "revisao", "registro_verificacao_ambiguidade")
                    $ favor_escolher("prova", "nota_revisada", 10)
                    favor_helena "Essa versão eu vou considerar. E a primeira continua aqui do lado, pra gente ver por onde você passou."
                    $ favor_prova_mostrar_folha("devolvida")
                    "{i}Na folha, a revisão fica ao lado da primeira: [fh_nota_antes] de 10 de um lado, 10 de 10 do outro. Nada foi apagado.{/i}"
                    $ renpy.hide("prova_folha")
                "Guardar a primeira versão para pensar depois":
                    favor_helena "Pode. Não precisa resolver tudo agora."
        # Depois da devolutiva: chamar outro label com a ilustração aberta a fecharia no meio da conversa.
        call convivencia_trocar_contato("favor_helena")
        $ favor_retornar("prova", "retorno")
        $ favor_concluir("prova", "entrega_e_devolutiva")
        call favor_historia_presente("prova", "folha_prova", _("Helena oferece a folha corrigida, com sua primeira resposta e a revisão, quando feita, ao lado."))
        call favor_historia_acesso("prova", _("Helena tem meia hora para rever um caso, independentemente da nota. A mesa continua pública fora da reserva acompanhada."))
    elif etapa == "continuidade":
        # As duas pessoas debruçadas sobre o mesmo caso: o plano mais próximo da mesa.
        $ campus_corte("estudo")
        $ favor_pose("helena", "folhas_neutral", 1090, 0.56, 780)
        with corte_de_plano
        $ cam25_foco(0.57, 0.35, z=1.08, t=3.0)
        if favor_historia_valor("prova", "resposta_2") == "regra":
            favor_helena "Trouxe o exemplo? Vamos ver de onde veio aquele horário. Quem podia confirmar isso pra gente?"
        elif favor_historia_valor("prova", "resposta_2") == "hipotese":
            favor_helena "Vamos pegar a sua hipótese do fechamento da sala. Quem podia confirmar isso?"
        else:
            favor_helena "Você perguntou o prazo e quem recebe o aviso. E quem sabe responder isso?"
        menu (tipo="conversa"):
            "Quem fecha a sala no fim do dia":
                favor_helena "Boa! Essa pessoa sabe a hora de cor, nem precisa olhar a regra."
            "Quem recebe as devoluções":
                favor_helena "Também! E ainda sabe onde se anota."
            "O cartaz da porta":
                favor_helena "O cartaz mostra o que alguém decidiu um dia. Será que ainda vale?"
        call convivencia_trocar_contato("favor_helena")
        # Caso novo: a devolução. O que a pessoa fez na Questão 1 decide se Helena pede ou só acompanha o caminho.
        if favor_historia_valor("prova", "resposta_1") == "registro_verificacao":
            "{i}Dessa vez o caso é uma devolução. Você já sabe o caminho: registrar, atualizar e comparar a ficha com o suporte.{/i}"
        else:
            "{i}Dessa vez o caso é uma devolução. Helena pede que você diga como conferiria o número depois de atualizar.{/i}"
        $ cam25_foco(0.4, 0.3, z=1.12, t=2.0)
        "{i}Vocês comparam o suporte e a ficha num balcão fictício. Helena faz o papel de quem recebe; você percebe que ainda precisa combinar onde registrar a devolução.{/i}"
        $ cam25_foco(0.57, 0.3, z=1.2, t=1.6, desfoque=4.0)
        favor_helena "E na próxima prova eu vou pedir pra alguém ler o meu enunciado antes de vocês."
        $ cam25_sai()
        $ favor_retornar("prova", "continuidade")
    $ renpy.hide("prova_folha")
    return True

# A folha acompanha a prova: em branco para resolver, com as respostas a lápis ao entregar e corrigida só
# quando Helena devolve. Depois da revisão, a corrigida e a revisada ficam lado a lado.
# Deitadas na mesa, entre a planta do primeiro plano e a caneca, no tamanho de uma página do livro aberto.
init python:
    config.tag_layer["prova_folha"] = "meio"
    FAVOR_PROVA_MESA = (((560, 660), (695, 658), (684, 720), (528, 723)), ((410, 663), (545, 661), (512, 723), (378, 726)))
    # Com Texto maior a caixa de fala cobre a mesa: a folha fica na mão, na frente das mesas do fundo.
    FAVOR_PROVA_MAO = (((520, 432), (694, 428), (700, 668), (526, 674)), ((336, 436), (508, 430), (514, 672), (342, 678)))
    FAVOR_PROVA_FOLHAS = {
        "branco": ("folha_prova_em_branco",),
        "entregue": ("folha_prova_respostas",),
        "corrigida": ("folha_prova_corrigida",),
        "par": ("folha_prova_corrigida", "folha_prova_revisada"),
    }

    def favor_prova_folha(momento):
        """Caminho (ou par de caminhos) da folha daquele momento; None se faltar alguma peça.
        "devolvida" vira o par quando a revisão já existe."""
        if momento == "devolvida":
            momento = "par" if favor_historia_valor("prova", "nota_revisada") is not None else "corrigida"
        caminhos = tuple("images/favores/artefatos/%s.png" % nome for nome in FAVOR_PROVA_FOLHAS[momento])
        if not all(renpy.loadable(c) for c in caminhos):
            return None
        return caminhos[0] if len(caminhos) == 1 else caminhos

    def favor_prova_mostrar_folha(momento):
        """A folha na cena, ao lado de Helena. Sem arte, a cena segue só com a fala."""
        folha = favor_prova_folha(momento)
        if folha is None:
            return
        # A mais recente fica junto da caneca. Cada folha leva uma sombra curta, e à noite o papel pega a luz quente da sala.
        pecas = folha[::-1] if isinstance(folha, tuple) else (folha,)
        luz = TintMatrix("#e9bc97") if renpy.showing("bg campus_sala_noite") else None
        camadas = []
        for c, quad in zip(pecas, FAVOR_PROVA_MAO if texto_maior_ativo() else FAVOR_PROVA_MESA):
            sombra = Transform(c, xysize=(420, 580), matrixcolor=TintMatrix("#000000"), alpha=0.3)
            camadas.append(localidade_material_projetado(sombra, tuple((x + 5, y + 4) for x, y in quad), (1920, 1080)))
            camadas.append(localidade_material_projetado(Transform(c, xysize=(420, 580), matrixcolor=luz), quad, (1920, 1080)))
        renpy.show("prova_folha", what=Fixed(*camadas))

    def favor_prova_anotacao(primeira, segunda):
        """Anotação de Helena na folha devolvida: o que cada resposta entregue fez. Sem resposta registrada, não comenta."""
        q1 = {"registro_verificacao": _("Questão 1: você registrou três disponíveis e comparou a ficha com o suporte."),
              "registro": _("Questão 1: você registrou a retirada e atualizou para três. Faltou dizer como conferir."),
              "aparencia": _("Questão 1: o título mudou, mas o registro continuou anunciando quatro guarda-chuvas.")}.get(primeira)
        q2 = {"ambiguidade": _("Questão 2: você perguntou prazo e responsável antes de definir o aviso."),
              "hipotese": _("Questão 2: você propôs o fechamento da sala e disse que era uma hipótese."),
              "regra": _("Questão 2: você definiu 18h sem dizer de onde vieram o horário e o destinatário.")}.get(segunda)
        return "\n".join([t for t in (q1, q2) if t] + [_("Meu enunciado não definia prazo nem responsável.")])

# A orientação explica o critério; a folha (ou a mesa) só devolve a escolha confirmada.
screen prova_questao(titulo, cartoes, opcoes=(), origem="", imagem=None, solucao="", tema="prova", mesa=False):
    modal True
    zorder 145
    if solucao == "registro_verificacao":
        $ orientacao = _("Retirar um dos quatro guarda-chuvas deixa três disponíveis. Registrar a retirada atualiza a informação; comparar a ficha com o suporte verifica se a próxima consulta mostra a mesma quantidade. Só mudar o título não atualiza o empréstimo.")
    elif solucao == "ambiguidade":
        $ orientacao = _("O enunciado não define prazo nem responsável. Perguntar os dois evita tratar uma suposição como regra. Também é defensável propor o fechamento da sala, desde que fique explícito que é uma hipótese a confirmar; escolher 18h e um destinatário sem explicar a origem não resolve a lacuna.")
    else:
        $ orientacao = _("Compare a proposta destacada com o caso e confira o que ela atualiza, verifica ou ainda precisa perguntar.")
    # Na questão 1 o caso vira mesa (scripts/mechanics/prova_mesa.rpy); ids, escopo e retorno são os mesmos.
    if mesa:
        use prova_mesa(titulo, cartoes, opcoes, origem, imagem, solucao=solucao, orientacao=orientacao)
    else:
        use favor_folha(titulo, cartoes, opcoes, origem, imagem, solucao=solucao, orientacao=orientacao, tema=tema)
