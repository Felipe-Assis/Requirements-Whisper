label favor_historia_prova(etapa="preparar"):
    $ set_available("all")
    $ favor_historia_pessoa("helena", "retorno_neutral" if etapa in ("retorno", "continuidade") else "neutral")
    if etapa == "preparar":
        "{i}A caneta falha em ‘COM CONSULTA’. [NOME_FAVOR_HELENA] termina a palavra com outra cor.{/i}"
        favor_helena "Dois casos curtos. Quero entender o que vocês fariam e o que ainda precisariam perguntar. Podem trazer os próprios resumos."
        call convivencia_trocar_contato("favor_helena")
        favor_helena "Tem limite de mesa. E recomendo conseguir encontrar uma frase antes que termine a semana. A nota é só desta optativa."
        call favor_historia_convite("prova")
        if not _return:
            favor_helena "As conversas abertas continuam abertas. Não participar não vira nota zero."
            return False
        "{i}Na mesa de revisão, um colega chega com a mochila ainda no ombro.{/i}"
        "Colega da optativa" "Não consegui vir na explicação. Podemos voltar ao começo?"
        "{i}Você abre o exemplo do guarda-chuva. Seu resumo repete ‘confirmar com a pessoa’ seis vezes, sem dizer o quê.{/i}"
        call screen favor_folha(_("Trinta minutos antes da prova"), [(_("A folha disponível para todos"), _("Observar o que muda; registrar; perguntar o que falta; conferir com um exemplo.")), (_("Sobre a avaliação"), _("Questão 1: atualização, 2 pontos; verificação, 2. Questão 2: explicitar informação faltante, 3; pergunta ou hipótese coerente, 3. Descanso e amizade não entram na nota."))], [("simulado", _("Fazer perguntas um ao outro"), _("Quem recebe o guarda-chuva quando a sala fecha? A pergunta vai para o topo da folha.")), ("fluxo", _("Reconstruir o empréstimo num desenho"), _("Pessoa retira → sala registra → devolução. O fechamento da sala fica marcado como lacuna.")), ("descanso", _("Guardar a folha e descansar"), _("Você conserva o resumo básico e confere o horário. Não há erro automático por descansar."))], origem=_("Projeto e Sociedade · estudo opcional"), imagem=favor_historia_asset("aviso_prova", "artefatos"))
        if _return is False:
            return False
        $ favor_escolher("prova", "estudo", _return)
        if _return == "descanso":
            "Colega da optativa" "Hoje eu também já estou discutindo com a minha letra. Vamos fechar."
        else:
            "Colega da optativa" "Agora tenho uma pergunta para procurar, em vez de seis confirmações iguais."
        $ favor_retornar("prova", "preparar")
    elif etapa == "evento":
        $ favor_historia_pessoa("helena", "positive")
        favor_helena "Se houver algo mal explicado, escrevam. Eu não ganho ponto por conseguir confundir vocês."
        call convivencia_trocar_contato("favor_helena")
        $ favor_historia_pessoa("helena", "neutral")
        $ renpy.dynamic("fh_prova_entregue")
        $ fh_prova_entregue = False
        while not fh_prova_entregue:
            call screen prova_questao(_("Questão 1 · o que muda?"), [(_("Caso fictício"), _("Há quatro guarda-chuvas disponíveis. Uma pessoa retira um. Outra consulta o suporte. O que atualizar e como verificar?"))], [("registro_verificacao", _("Registrar, atualizar para três e comparar ficha e suporte"), _("Após a retirada, registrar três disponíveis. Outra pessoa consulta a mesma informação. Conferir a ficha contra o suporte.")), ("registro", _("Registrar a retirada e atualizar para três"), _("O número acompanha a retirada. A resposta ainda não descreve uma verificação.")), ("aparencia", _("Mudar a cor do título"), _("O título fica legível. Sem mudar o registro, ele ainda pode anunciar quatro guarda-chuvas."))], origem=_("Rascunho · pode ser revisto antes de entregar"), imagem=favor_historia_asset("folha_prova", "artefatos"), solucao="registro_verificacao")
            if _return is False:
                favor_helena "Guardo como rascunho. Se quiser, combine a reposição; isto ainda não é uma prova entregue."
                $ favor_escolher("prova", "interrompida", True)
                return False
            $ favor_escolher("prova", "resposta_1", _return)
            if _return == "registro_verificacao":
                "Você registra três guarda-chuvas disponíveis e compara a ficha com o suporte: a próxima consulta precisa mostrar a retirada."
            call screen prova_questao(_("Questão 2 · atraso de quem?"), [(_("Enunciado"), _("Quando uma devolução for atrasada, avisar a pessoa responsável.")), (_("Esclarecimento de Helena"), _("O horário e a pessoa responsável não foram definidos. Anote a dúvida ou declare sua hipótese."))], [("ambiguidade", _("Perguntar prazo e responsável antes de definir o aviso"), _("Depois de qual prazo? Quem recebe o aviso? Confirmar essas duas informações.")), ("hipotese", _("Propor fechamento da sala, explicitamente como hipótese"), _("Suponho devolução até o fechamento e aviso a quem cuida da sala; confirmar antes de usar.")), ("regra", _("Definir aviso a quem pegou emprestado, às 18h"), _("Enviar o aviso às 18h. Esta resposta não explica de onde vieram horário e destinatário."))], origem=_("Mesmo esclarecimento para toda a turma"), solucao="ambiguidade")
            if _return is False:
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
                    favor_helena "Tudo bem. A gente combina outra janela. O rascunho não recebe nota de conclusão."
                    $ favor_escolher("prova", "interrompida", True)
                    return False
        $ favor_escolher("prova", "entregue", True)
        $ favor_escolher("prova", "nota_original", favor_prova_nota(favor_historia_valor("prova", "resposta_1"), favor_historia_valor("prova", "resposta_2")))
        $ favor_retornar("prova", "evento")
        favor_helena "Recebi. Vou devolver com os comentários ao lado das suas respostas."
    elif etapa == "retorno":
        if biblioteca_nota:
            favor_helena "Sua nota da biblioteca separa fonte, interpretação e pergunta. Pode ajudar a reler meus comentários; a nota da prova continua dependendo das respostas que você entregou."
        $ favor_historia_pessoa("helena", "retorno_thinking")
        $ cg_mostrar("favor_prova")
        favor_helena "‘Faltou contexto no enunciado.’ Essa observação é sobre meu texto, não sobre você."
        call convivencia_trocar_contato("favor_helena")
        $ favor_historia_pessoa("helena", "retorno_neutral")
        if favor_historia_valor("prova", "resposta_1") == "registro_verificacao":
            favor_helena "Consigo repetir sua situação e comparar o resultado. Sua resposta ficou forte aqui."
        else:
            favor_helena "Tira um guarda-chuva do desenho. Qual número a próxima pessoa encontra? E como você confere?"
        if favor_historia_valor("prova", "resposta_2") == "regra":
            favor_helena "De onde vieram as seis? Pode fazer sentido como hipótese. Faltou dizer que era uma."
        elif favor_historia_valor("prova", "resposta_2") == "hipotese":
            favor_helena "Você mostrou um caminho e onde precisava confirmar."
        else:
            favor_helena "Sua pergunta deixou visível o que faltava."
        $ cg_retirar()
        call screen favor_folha(_("Folha devolvida"), [(_("Nota original da optativa"), str(favor_historia_valor("prova", "nota_original", 0)) + _(" / 10 · não altera a avaliação do estágio.")), (_("Anotação de Helena"), _("Questão 1: retirar, atualizar e comparar. Questão 2: faltaram prazo e papel responsável no enunciado."))], origem=_("Original preservado; eventual revisão fica ao lado"), imagem=favor_historia_asset("folha_prova", "artefatos"))
        menu (tipo="conversa"):
            "Completar a resposta com verificação e pergunta explícita":
                $ favor_escolher("prova", "revisao", "registro_verificacao_ambiguidade")
                $ favor_escolher("prova", "nota_revisada", 10)
                favor_helena "Vou considerar esta versão. A primeira continua aqui para a gente ver o caminho."
            "Guardar a primeira versão para pensar depois":
                favor_helena "Pode. Não precisa resolver tudo sentando aqui."
        $ favor_retornar("prova", "retorno")
        $ favor_concluir("prova", "entrega_e_devolutiva")
        call favor_historia_presente("prova", "folha_prova", _("Helena oferece a folha corrigida, com sua primeira resposta e a revisão, quando feita, ao lado."))
        call favor_historia_acesso("prova", _("Helena tem meia hora para rever um caso, independentemente da nota. A mesa continua pública fora da reserva acompanhada."))
    elif etapa == "continuidade":
        if favor_historia_valor("prova", "resposta_2") == "regra":
            favor_helena "Trouxe o exemplo para conferir de onde veio aquele horário?"
        else:
            favor_helena "Vamos pegar sua pergunta sobre o fechamento. Quem poderia responder?"
        call convivencia_trocar_contato("favor_helena")
        "{i}Vocês comparam o suporte e a ficha numa retirada fictícia. Helena faz o papel de quem recebe; você percebe que ainda precisa combinar onde registrar a devolução.{/i}"
        favor_helena "E, na próxima prova, vou pedir que alguém leia meu enunciado primeiro."
        $ favor_retornar("prova", "continuidade")
    $ renpy.hide("favor_pessoa")
    $ renpy.hide("favor_banco")
    return True

# A orientação explica o critério; a folha só devolve a escolha confirmada.
screen prova_questao(titulo, cartoes, opcoes=(), origem="", imagem=None, solucao=""):
    modal True
    zorder 145
    if solucao == "registro_verificacao":
        $ orientacao = _("Retirar um dos quatro guarda-chuvas deixa três disponíveis. Registrar a retirada atualiza a informação; comparar a ficha com o suporte verifica se a próxima consulta mostra a mesma quantidade. Só mudar o título não atualiza o empréstimo.")
    elif solucao == "ambiguidade":
        $ orientacao = _("O enunciado não define prazo nem responsável. Perguntar os dois evita tratar uma suposição como regra. Também é defensável propor o fechamento da sala, desde que fique explícito que é uma hipótese a confirmar; escolher 18h e um destinatário sem explicar a origem não resolve a lacuna.")
    else:
        $ orientacao = _("Compare a proposta destacada com o caso e confira o que ela atualiza, verifica ou ainda precisa perguntar.")
    use favor_folha(titulo, cartoes, opcoes, origem, imagem, solucao=solucao, orientacao=orientacao)
