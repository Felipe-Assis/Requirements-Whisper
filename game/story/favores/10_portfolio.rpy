# Nara começa atrás da banca, meio escondida; na volta está na frente dela, do outro lado do corredor.
define NARA_BANCA = planos_pessoa(1120, 985, 0.59)
define NARA_FRENTE = planos_pessoa(740, 1220, 0.8)
define NARA_MESA = planos_pessoa(960, 1080, 1.0)

label favor_historia_portfolio(etapa="preparar"):
    $ renpy.dynamic("fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    $ set_available("all")
    if etapa == "preparar":
        $ favor_historia_pessoa("nara", "neutral", lugar=NARA_BANCA)
        $ g3_objeto("nara_banca", 1290, 1050, 846, zorder=40, chega=True)
        "{i}No corredor da Galeria Estação, o ventilador faz a ponta do cartaz bater no expositor.{/i}"
        "{i}[NOME_FAVOR_NARA], ilustradora, está meio escondida atrás da própria banca, com um caderno dobrado na mão e tinta violeta na unha.{/i}"
        $ favor_historia_pessoa("nara", "positive", lugar=NARA_BANCA)
        favor_nara "Todo mundo que passa fica olhando essa arara. O problema é que agora acham que eu só desenho bicho pra estampa."
        call convivencia_trocar_contato("favor_nara")
        $ favor_historia_pessoa("nara", "neutral", lugar=NARA_BANCA)
        # Ela só sai de trás da arara quando mostra a página: a câmera chega perto junto.
        $ cam25_foco(0.6, 0.3, 1.2, t=2.6, desfoque=3)
        "{i}Ela abre uma página com a sombra de um varal atravessando uma janela.{/i}"
        $ favor_historia_pessoa("nara", "thinking", lugar=NARA_BANCA)
        favor_nara "Eu também faço essas historinhas aqui. Só que eu falo tão baixinho quando mostro... Olha o cantinho que eu dei pra elas na página! Me ajuda uns quarenta e cinco minutos? Depois eu fecho a banca."
        $ favor_historia_pessoa("nara", "neutral", lugar=NARA_BANCA)
        $ cam25_sai()
        call favor_historia_convite("portfolio")
        if not _return:
            favor_nara "Tudo bem, vai lá. A exposição continua aqui."
            $ g3_fecha(fh_cena_antes)
            return False
        call screen favor_folha(_("Três trabalhos autorizados"), [(_("Arara"), _("Encomenda com reprodução autorizada. Diagonal larga, cores fortes.")), (_("Janela às seis"), _("Do zine As casas acordadas. A vizinha recolhia a roupa quando a sombra chegava ao chão.")), (_("Duas tentativas"), _("Uma impressão desalinhada e outra mais precisa. Nara gosta de conservar as duas.")), (_("Limite da amostra"), _("Capa e uma ou duas páginas. A última página fica no caderno completo apresentado por Nara."))], origem=_("Ilustrações e texto: Nara"), imagem=favor_historia_asset("nara_obras", "artefatos"))
        $ renpy.hide("favor_pessoa")
        with None
        $ cg_mostrar("favor_portfolio")
        favor_nara "Eu gosto da arara. Só queria que vissem os outros desenhos também."
        $ cg_retirar(animar=False)
        $ favor_historia_pessoa("nara", "neutral", lugar=NARA_BANCA)
        with corte_de_plano
        call screen nara_vitrines(_("Abertura da vitrine"), [(_("O que a primeira imagem promete"), _("A próxima página precisa continuar a mesma conversa. A arara permanece na apresentação."))], [("tema", _("Abrir pela janela e organizar por tema"), _("Janela às seis → histórias pequenas → arara em Encomendas. A amostra fica identificada antes do limite.")), ("processo", _("Abrir pelas impressões e organizar por processo"), _("Duas tentativas → janela → outro uso da técnica na arara. Não chamar de antes/depois: as duas têm valor para Nara."))], origem=_("Ainda não foi publicado"))
        if _return is False:
            favor_nara "Eu guardo como rascunho, e a placa fica como tava."
            $ g3_fecha(fh_cena_antes)
            return False
        $ favor_escolher("portfolio", "abertura", _return)
        $ cam25_foco(0.58, 0.2, 1.14, t=1.8)
        if _return == "tema":
            favor_nara "Agora parece que sou eu falando, sem aquela vergonha toda. E a arara ainda aparece, só que menos."
        else:
            favor_nara "Ai, vão ver logo o erro primeiro... Tá bom. Mas escreve ‘duas tentativas’, porque eu ainda gosto das duas."
        menu (tipo="conversa"):
            "Amostra com capa e uma página":
                $ favor_escolher("portfolio", "amostra", 1)
                favor_nara "Assim sobra mais surpresa. Põe aí que a história continua no caderno inteiro."
            "Amostra com capa e duas páginas":
                $ favor_escolher("portfolio", "amostra", 2)
                favor_nara "Com duas já dá pra sentir o ritmo. E o final fica comigo."
        menu (tipo="conversa"):
            "Legenda autorizada: Às seis, a sombra recolhe a roupa":
                $ favor_escolher("portfolio", "legenda", "sombra")
                favor_nara "Essa frase eu quero! Pode usar."
            "Legenda: Janela às seis — do zine As casas acordadas":
                $ favor_escolher("portfolio", "legenda", "zine")
                favor_nara "Boa, essa já conta de onde o desenho veio."
        $ cam25_sai()
        # A placa montada com as escolhas aparece antes do pedido de aprovação: é a versão que Nara vai ler.
        $ renpy.dynamic("fh_mudou", "fh_amostra_nota", "fh_legenda_nota")
        if favor_historia_valor("portfolio", "abertura") == "tema":
            $ fh_mudou = _("A primeira imagem passa a ser a janela às seis; a arara entra depois, em Encomendas. A página seguinte continua a mesma conversa.")
        else:
            $ fh_mudou = _("A primeira imagem passa a ser o par de impressões, sem antes e depois. A história pequena vem em seguida e a arara aparece como outro uso da técnica.")
        if favor_historia_valor("portfolio", "amostra") == 1:
            $ fh_amostra_nota = _("Capa e uma página. A história continua no caderno inteiro.")
        else:
            $ fh_amostra_nota = _("Capa e duas páginas. O final continua com Nara.")
        if favor_historia_valor("portfolio", "legenda") == "sombra":
            $ fh_legenda_nota = _("‘Às seis, a sombra recolhe a roupa’. A frase é de Nara; quem lê entra pela cena, sem saber de onde ela veio.")
        else:
            $ fh_legenda_nota = _("‘Janela às seis — do zine As casas acordadas’. Quem lê já sabe que existe um zine inteiro.")
        call screen favor_folha(_("Placa para Nara aprovar"), [(_("O que a revisão mudou"), fh_mudou), (_("Amostra"), fh_amostra_nota), (_("Legenda"), fh_legenda_nota), (_("Crédito"), _("Ilustrações e texto: Nara; revisão feita com você."))], origem=_("Prévia local · só vale depois da aprovação de Nara · nada publicado"), imagem=favor_historia_asset("nara_obras", "artefatos"))
        menu (tipo="conversa"):
            "Rever com Nara e entregar esta versão":
                # Desce de Nara para a folha pendurada, que vai mudar.
                $ cam25_foco(0.52, 0.75, 1.14, t=2.4, desfoque=4)
                favor_nara "Aprovado! E o crédito fica assim: ilustrações e texto da Nara, revisão feita com você. Vou pôr a mesma abertura na plaquinha."
                $ favor_escolher("portfolio", "aprovado", True)
                $ favor_retornar("portfolio", "preparar")
                $ favor_concluir("portfolio", "revisao_recebida_por_nara")
            "Guardar só o rascunho por enquanto":
                favor_nara "Deixo separado. Por enquanto eu não troco a placa."
                $ g3_fecha(fh_cena_antes)
                return False
    elif etapa == "retorno":
        $ g3_objeto("nara_banca", 1340, 905, 660)
        # A janela às seis agora abre a vitrine: uma vez, ou nas duas tentativas de impressão.
        $ g3_objeto("nara_folha_" + ("tema" if favor_historia_valor("portfolio", "abertura") == "tema" else "processo"), 1340, 905, 660, tag="g3_objeto_b")
        $ favor_historia_pessoa("nara", "retorno_neutral", lugar=NARA_FRENTE)
        if favor_historia_valor("portfolio", "abertura") == "tema":
            favor_nara "Me perguntaram se a janela existia. Eu contei da sombra, e dessa vez nem comecei pedindo desculpa por ser pequeno!"
            call convivencia_trocar_contato("favor_nara")
        else:
            favor_nara "Me perguntaram por que eu guardei a impressão torta. Teve gente que já veio com receita de bolo pra endireitar."
        $ favor_historia_pessoa("nara", "retorno_thinking", lugar=NARA_FRENTE)
        if favor_historia_valor("portfolio", "amostra") == 1:
            favor_nara "E quiseram saber se tinha mais. Escrevi na página que a história continua no caderno."
        else:
            favor_nara "E entenderam a passagem de uma página pra outra. Até perguntaram se a última repetia a janela. Essa eu não contei."
        $ cam25_foco(0.68, 0.45, 1.1, t=2.4)
        if favor_historia_valor("portfolio", "legenda") == "sombra":
            favor_nara "Teve uma pessoa que leu ‘Às seis, a sombra recolhe a roupa’, parou ali e quis saber quem era a vizinha."
        elif favor_historia_valor("portfolio", "legenda") == "zine":
            favor_nara "Teve uma pessoa que leu ‘Janela às seis — do zine As casas acordadas’ e foi direto procurar o zine na mesa."
        $ favor_historia_pessoa("nara", "retorno_positive", lugar=NARA_FRENTE)
        $ cam25_sai()
        favor_nara "A arara também ganhou elogio. Ela tá aguentando bem dividir o corredor."
        $ favor_historia_pessoa("nara", "retorno_neutral", lugar=NARA_FRENTE)
        menu (tipo="conversa"):
            "Acrescentar História em sequência à apresentação":
                $ favor_escolher("portfolio", "historia_sequencia", True)
                favor_nara "Pronto, acrescentei. Agora a página avisa que tem continuação, e a última continua só no caderno."
            "Manter a legenda aprovada":
                $ favor_escolher("portfolio", "historia_sequencia", False)
                favor_nara "Deixo do jeito que a gente leu junto."
        $ cam25_foco(0.38, 0.35, 1.18, t=2.0, desfoque=4)
        favor_nara "Esse aqui é seu! Pode levar o zine inteiro. Eu sei que a gente combinou de mostrar só um pedaço na página, mas esse eu tô te dando!"
        $ cam25_sai()
        call favor_historia_presente("portfolio", "nara_zine", _("Nara assina um exemplar físico de As casas acordadas. A oferta não muda o limite da amostra pública."))
        call favor_historia_acesso("portfolio", _("Ela oferece uma oficina de dobra na mesa de artistas: trinta minutos, com reserva e presença dela."))
        $ favor_retornar("portfolio", "retorno")
    elif etapa == "continuidade":
        $ g3_plano("favor_galeria_artistas_g3")
        $ favor_historia_pessoa("nara", "mesa", lugar=NARA_MESA)
        with corte_de_plano
        $ cam25_foco(0.62, 0.4, 1.05, t=3.0)
        favor_nara "Separei uma folha pra você. Primeiro encosta uma ponta na outra, bem de leve. Se apertar agora, a dobra já fica marcada."
        call convivencia_trocar_contato("favor_nara")
        menu (tipo="conversa"):
            "Experimentar uma dobra e comparar as páginas":
                $ cam25_foco(0.45, 0.4, 1.08, t=2.0)
                "{i}Você dobra a folha. A margem interna diminui; Nara pede que abra antes de marcar o corte.{/i}"
                $ favor_escolher("portfolio", "oficina", "dobra")
            "Perguntar se pode mostrar uma interface já disponível":
                $ renpy.dynamic("fh_previa")
                $ fh_previa = joice_previa_disponivel()
                if fh_previa is None:
                    favor_nara "Então fica a dobra de hoje. A gente não precisa inventar uma tela só pra ter assunto."
                    $ favor_escolher("portfolio", "oficina", "dobra")
                else:
                    favor_nara "Posso te dizer onde o meu olho parou. Mas quem decide a tela é você."
                    $ cam25_sai()
                    call screen favor_folha(_("Conversa na mesa de artistas"), [(_("Cópia disponível"), _("Demonstração com dados fictícios ou omitidos. Nara participa por escolha própria.")), (_("Primeiro olhar"), _("Ela procura a ação principal antes dos detalhes e pergunta o que acontece depois."))], origem=_("Observação desta conversa; não aprova o projeto"), interface=fh_previa)
                    $ favor_escolher("portfolio", "oficina", "conversa_previa")
                    $ favor_escolher("portfolio", "observacao", "acao_principal_e_depois")
                    favor_nara "Sabe que eu ainda tô pensando nisso? A primeira coisa que eu vi não era a primeira que eu precisava fazer."
        $ favor_retornar("portfolio", "continuidade")
    $ renpy.hide("favor_pessoa")
    $ renpy.hide("favor_banco")
    $ g3_fecha(fh_cena_antes)
    return True
