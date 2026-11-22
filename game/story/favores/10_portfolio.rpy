label favor_historia_portfolio(etapa="preparar"):
    $ set_available("all")
    $ favor_historia_pessoa("nara", "retorno_neutral" if etapa in ("retorno", "continuidade") else "neutral")
    if etapa == "preparar":
        "{i}O ventilador faz a ponta do cartaz bater no expositor. [NOME_FAVOR_NARA] segura um caderno dobrado; há tinta violeta na unha.{/i}"
        $ favor_historia_pessoa("nara", "positive")
        favor_nara "Essa arara é muito sociável. Fez amizade com todo mundo que passa. Só que agora acham que só faço bicho para estampa."
        call convivencia_trocar_contato("favor_nara")
        $ favor_historia_pessoa("nara", "neutral")
        "{i}Ela abre uma página com a sombra de um varal atravessando uma janela.{/i}"
        $ favor_historia_pessoa("nara", "thinking")
        favor_nara "Também faço estas histórias pequenas. Quando mostro, fico falando baixinho. Até na página. Me ajuda por quarenta e cinco minutos? Depois fecho a banca."
        $ favor_historia_pessoa("nara", "neutral")
        call favor_historia_convite("portfolio")
        if not _return:
            favor_nara "A exposição continua aqui. Não vou segurar seu horário."
            return False
        call screen favor_folha(_("Três trabalhos autorizados"), [(_("Arara"), _("Encomenda com reprodução autorizada. Diagonal larga, cores fortes.")), (_("Janela às seis"), _("Do zine As casas acordadas. A vizinha recolhia a roupa quando a sombra chegava ao chão.")), (_("Duas tentativas"), _("Uma impressão desalinhada e outra mais precisa. Nara gosta de conservar as duas.")), (_("Limite da amostra"), _("Capa e uma ou duas páginas. A última página fica no caderno completo apresentado por Nara."))], origem=_("Ilustrações e texto: Nara"), imagem=favor_historia_asset("nara_obras", "artefatos"))
        $ cg_mostrar("favor_portfolio")
        favor_nara "Gosto da arara. Só não quero morar dentro do bico pelo resto da vida."
        $ cg_retirar()
        call screen favor_folha(_("Abertura da vitrine"), [(_("O que a primeira imagem promete"), _("A próxima página precisa continuar a mesma conversa. A arara permanece na apresentação."))], [("tema", _("Abrir pela janela e organizar por tema"), _("Janela às seis → histórias pequenas → arara em Encomendas. A amostra fica identificada antes do limite.")), ("processo", _("Abrir pelas impressões e organizar por processo"), _("Duas tentativas → janela → outro uso da técnica na arara. Não chamar de antes/depois: as duas têm valor para Nara."))], origem=_("Prévia local · nenhuma publicação"))
        if _return is False:
            favor_nara "Guardo como rascunho. A placa ainda fica como estava."
            return False
        $ favor_escolher("portfolio", "abertura", _return)
        if _return == "tema":
            favor_nara "Agora parece minha voz quando esqueço de ficar com vergonha. A arara continua empregada, com expediente menor."
        else:
            favor_nara "Vão ver o erro primeiro. Está bem. Só escreve ‘duas tentativas’. Eu ainda gosto das duas."
        menu (tipo="conversa"):
            "Amostra com capa e uma página":
                $ favor_escolher("portfolio", "amostra", 1)
                favor_nara "Preserva mais surpresa. Escreve que a história continua no caderno inteiro."
            "Amostra com capa e duas páginas":
                $ favor_escolher("portfolio", "amostra", 2)
                favor_nara "Assim dá para sentir o ritmo. O final continua comigo."
        menu (tipo="conversa"):
            "Legenda autorizada: Às seis, a sombra recolhe a roupa":
                $ favor_escolher("portfolio", "legenda", "sombra")
                favor_nara "Essa frase eu quero. Pode usar."
            "Legenda: Janela às seis — do zine As casas acordadas":
                $ favor_escolher("portfolio", "legenda", "zine")
                favor_nara "Essa também apresenta de onde veio."
        # A placa montada com as escolhas aparece antes do pedido de aprovação: é a versão que Nara vai ler.
        $ renpy.dynamic("fh_abertura", "fh_mudou", "fh_amostra", "fh_amostra_nota", "fh_legenda", "fh_legenda_nota", "fh_resumo")
        if favor_historia_valor("portfolio", "abertura") == "tema":
            $ fh_abertura = _("pela janela, organizada por tema")
            $ fh_mudou = _("A primeira imagem passa a ser a janela às seis; a arara entra depois, em Encomendas. A página seguinte continua a mesma conversa.")
        else:
            $ fh_abertura = _("pelas impressões, organizada por processo")
            $ fh_mudou = _("A primeira imagem passa a ser o par de impressões, sem antes e depois. A história pequena vem em seguida e a arara aparece como outro uso da técnica.")
        if favor_historia_valor("portfolio", "amostra") == 1:
            $ fh_amostra = _("capa e uma página")
            $ fh_amostra_nota = _("Capa e uma página. A história continua no caderno inteiro.")
        else:
            $ fh_amostra = _("capa e duas páginas")
            $ fh_amostra_nota = _("Capa e duas páginas. O final continua com Nara.")
        if favor_historia_valor("portfolio", "legenda") == "sombra":
            $ fh_legenda = _("‘Às seis, a sombra recolhe a roupa’")
            $ fh_legenda_nota = _("‘Às seis, a sombra recolhe a roupa’. A frase é de Nara; quem lê entra pela cena, sem saber de onde ela veio.")
        else:
            $ fh_legenda = _("‘Janela às seis — do zine As casas acordadas’")
            $ fh_legenda_nota = _("‘Janela às seis — do zine As casas acordadas’. Quem lê já sabe que existe um zine inteiro.")
        call screen favor_folha(_("Placa para Nara aprovar"), [(_("O que a revisão mudou"), fh_mudou), (_("Amostra"), fh_amostra_nota), (_("Legenda"), fh_legenda_nota), (_("Crédito"), _("Ilustrações e texto: Nara; revisão feita com você."))], origem=_("Prévia local · só vale depois da aprovação de Nara · nada publicado"), imagem=favor_historia_asset("nara_obras", "artefatos"))
        menu (tipo="conversa"):
            "Rever com Nara e entregar esta versão":
                favor_nara "Aprovo. Ilustrações e texto: Nara; revisão feita com você. Vou pôr a mesma abertura na plaquinha."
                $ fh_resumo = _("Nara aprova: abertura {abertura}, amostra com {amostra} e a legenda {legenda}. A plaquinha passa a dizer isso.").format(abertura=fh_abertura, amostra=fh_amostra, legenda=fh_legenda)
                "{i}[fh_resumo!q]{/i}"
                $ favor_escolher("portfolio", "aprovado", True)
                $ favor_retornar("portfolio", "preparar")
                $ favor_concluir("portfolio", "revisao_recebida_por_nara")
            "Guardar só o rascunho por enquanto":
                favor_nara "Deixo separado. Não vou trocar a placa ainda."
                return False
    elif etapa == "retorno":
        if favor_historia_valor("portfolio", "abertura") == "tema":
            favor_nara "Perguntaram se a janela existia. Contei da sombra sem começar pedindo desculpa por ser pequeno."
            call convivencia_trocar_contato("favor_nara")
        else:
            favor_nara "Uma pessoa quis saber por que guardei a impressão torta. Ela tinha uma receita de bolo inteira sobre isso."
        $ favor_historia_pessoa("nara", "retorno_thinking")
        if favor_historia_valor("portfolio", "amostra") == 1:
            favor_nara "A amostra deixou curiosidade pelo ritmo. Acrescentei que o caderno tem uma história contínua."
        else:
            favor_nara "Entenderam a passagem entre páginas. Perguntaram se a última repetia a janela. Essa eu não contei."
        if favor_historia_valor("portfolio", "legenda") == "sombra":
            favor_nara "Quem leu ‘Às seis, a sombra recolhe a roupa’ parou na frase e perguntou quem era a vizinha."
        elif favor_historia_valor("portfolio", "legenda") == "zine":
            favor_nara "Quem leu ‘Janela às seis — do zine As casas acordadas’ foi procurar o zine na mesa."
        $ favor_historia_pessoa("nara", "retorno_positive")
        favor_nara "A arara recebeu elogios. Está suportando dividir o corredor."
        $ favor_historia_pessoa("nara", "retorno_neutral")
        menu (tipo="conversa"):
            "Acrescentar História em sequência à apresentação":
                $ favor_escolher("portfolio", "historia_sequencia", True)
                favor_nara "Acrescentei. Agora a página diz que tem continuação, e a última continua no caderno."
            "Manter a legenda aprovada":
                $ favor_escolher("portfolio", "historia_sequencia", False)
                favor_nara "Fica do jeito que você e eu revisamos, sem acréscimo."
        favor_nara "Este exemplar impresso pode ir inteiro. Estou dando, não esqueci o limite da amostra."
        call favor_historia_presente("portfolio", "nara_zine", _("Nara assina um exemplar físico de As casas acordadas. A oferta não muda o limite da amostra pública."))
        call favor_historia_acesso("portfolio", _("Ela oferece uma oficina de dobra na mesa de artistas: trinta minutos, com reserva e presença dela."))
        $ favor_retornar("portfolio", "retorno")
    elif etapa == "continuidade":
        favor_nara "Separei uma folha. Primeiro encosta as pontas sem apertar a dobra; senão ela decide antes da gente."
        call convivencia_trocar_contato("favor_nara")
        menu (tipo="conversa"):
            "Experimentar uma dobra e comparar as páginas":
                "{i}Você dobra a folha. A margem interna diminui; Nara pede que abra antes de marcar o corte.{/i}"
                $ favor_escolher("portfolio", "oficina", "dobra")
            "Perguntar se pode mostrar uma interface já disponível":
                $ renpy.dynamic("fh_previa")
                $ fh_previa = joice_previa_disponivel()
                if fh_previa is None:
                    favor_nara "Então fica a dobra de hoje. Não precisamos inventar uma tela para ter conversa."
                    $ favor_escolher("portfolio", "oficina", "dobra")
                else:
                    favor_nara "Posso dizer onde meu olho parou. A decisão sobre a tela continua sua."
                    call screen favor_folha(_("Conversa na mesa de artistas"), [(_("Cópia disponível"), _("Demonstração com dados fictícios ou omitidos. Nara participa por escolha própria.")), (_("Primeiro olhar"), _("Ela procura a ação principal antes dos detalhes e pergunta o que acontece depois."))], origem=_("Observação desta conversa; não aprova o projeto"), interface=fh_previa)
                    $ favor_escolher("portfolio", "oficina", "conversa_previa")
                    $ favor_escolher("portfolio", "observacao", "acao_principal_e_depois")
                    favor_nara "Ainda estou pensando na diferença entre a primeira coisa que vi e a primeira que precisava fazer."
        $ favor_retornar("portfolio", "continuidade")
    $ renpy.hide("favor_pessoa")
    $ renpy.hide("favor_banco")
    return True
