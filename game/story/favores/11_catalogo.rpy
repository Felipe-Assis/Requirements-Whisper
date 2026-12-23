# Sempre atrás do balcão; na volta, primeiro na porta do depósito e depois entre o expositor e o vazio da luminária.
define SERGIO_BALCAO = planos_pessoa(860, 1130, 0.72)
define SERGIO_DEPOSITO = planos_pessoa(1560, 930, 0.56)
define SERGIO_VOLTA = planos_pessoa(960, 1130, 0.72)
define SERGIO_BANCADA = planos_pessoa(960, 1080, 1.0)

label favor_historia_catalogo(etapa="preparar"):
    $ renpy.dynamic("fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    $ set_available("all")
    $ cenario_servico_mostrar()
    if etapa == "preparar":
        $ g3_plano("favor_galeria_balcao_g3")
        $ favor_historia_pessoa("sergio", "telefone", lugar=SERGIO_BALCAO)
        with corte_de_plano
        $ cam25_foco(0.45, 0.35, 1.08, t=3.0)
        "{i}No balcão da Galeria Estação, o telefone toca. [NOME_FAVOR_SERGIO], que conserta e vende peças usadas, tenta atender segurando a luminária; a haste cede. Você aponta, e ele apoia a base.{/i}"
        favor_sergio "A verde está reservada. Não, não tenho uma igualzinha escondida."
        call convivencia_trocar_contato("favor_sergio")
        # A luminária fica no balcão, reservada; na volta o lugar dela está vazio.
        $ g3_objeto("sergio_luminaria", 1290, 672, 190, zorder=NO_MEIO_ZORDER)
        $ favor_historia_pessoa("sergio", "neutral", lugar=SERGIO_BALCAO)
        "{i}Ele desliga, ofendido em nome da luminária.{/i}"
        # Dele para a luminária, que é de quem ele está falando.
        $ cam25_foco(0.66, 0.42, 1.12, t=2.4, desfoque=4)
        $ favor_historia_pessoa("sergio", "thinking", lugar=SERGIO_BALCAO)
        favor_sergio "Vinte anos numa sala, fio novo, e agora querem irmã gêmea. A página diz que tem. Ela diz muita coisa. Era pequena quando chegou."
        $ favor_historia_pessoa("sergio", "neutral", lugar=SERGIO_BALCAO)
        $ cam25_foco(0.42, 0.25, 1.1)
        favor_sergio "Me ajuda por quarenta e cinco minutos? Queria que encontrassem as coisas sem ligar para descobrir que já foram embora."
        $ cam25_sai()
        call favor_historia_convite("catalogo")
        if not _return:
            favor_sergio "A loja continua aberta. Não vou guardar o balcão vazio esperando."
            $ g3_fecha(fh_cena_antes)
            return False
        call screen favor_folha(_("Três objetos, três condições"), [(_("Luminária verde"), _("Reservada até sexta. Fio trocado por Rosa; cúpula original com marca visível.")), (_("Caixa de costura"), _("Disponível para consulta. Fecho reparado e risco visível na tampa.")), (_("Vaso azul"), _("Exemplo já entregue. A foto mostra um reparo feito; não uma peça em estoque."))], origem=_("Informações confirmadas por Sérgio"), imagem=favor_historia_asset("sergio_cartoes", "artefatos"))
        favor_sergio "O botão diz ‘Comprar’. Temos uma mentira de cinco letras. Ninguém compra por essa página, sempre combina comigo."
        favor_sergio "Fiz duas páginas. As duas dizem a verdade; só não dizem na mesma ordem."
        call screen catalogo_paginas(_("Duas maneiras de abrir a loja"), [(_("Ações reais"), _("Caixa: perguntar sobre a peça. Luminária: perguntar sobre a reserva, sem guardar lugar. Vaso: conhecer o reparo."))], [("catalogo", _("Abrir pelo que pode ser consultado agora"), _("Caixa primeiro. Luminária em Reservados. Vaso no arquivo de reparos, sem convite de compra.")), ("vitrine", _("Manter peças e histórias com estados ao lado"), _("Peças únicas; consultar Sérgio. Disponível para consulta, reservada até sexta, exemplo já entregue."))], origem=_("Página local · sem checkout nem publicação"))
        if _return is False:
            favor_sergio "Então a página fica como está até a gente decidir."
            $ g3_fecha(fh_cena_antes)
            return False
        $ favor_escolher("catalogo", "formato", _return)
        if _return == "catalogo":
            favor_sergio "Ficou menor. Sinto falta de três fotografias ao mesmo tempo. Ah, o vaso está no arquivo. Falta só o hábito."
        else:
            favor_sergio "Conto de onde vieram e a pessoa vê quais estão aqui. Evita uma história triste com passagem de ônibus."
        menu (tipo="conversa"):
            "Conferir uma lista curta no começo do expediente":
                $ favor_escolher("catalogo", "manutencao", "lista")
                favor_sergio "Lista curta eu leio com o café ainda quente."
            "Atualizar o cartão quando a peça mudar de estado":
                $ favor_escolher("catalogo", "manutencao", "cartao")
                favor_sergio "Saiu a peça, mudo o cartão. Antes de achar o troco."
        $ favor_historia_pessoa("sergio", "positive", lugar=SERGIO_BALCAO)
        $ cam25_foco(0.42, 0.2, 1.18, t=1.8)
        favor_sergio "Esse eu consigo manter. Se tiver que te chamar pra trocar uma palavra, a página vai ficar desatualizada."
        $ cam25_sai()
        menu (tipo="conversa"):
            "Conferir estados e entregar a revisão a Sérgio":
                "{i}Vocês conferem reserva, risco e peça entregue. Sérgio lê as três ações como se atendesse ao telefone e aprova.{/i}"
                $ favor_escolher("catalogo", "aprovado", True)
                $ favor_retornar("catalogo", "preparar")
            "Guardar apenas o rascunho":
                favor_sergio "Fica na gaveta, separado. Na página que as pessoas abrem, a luminária segue com aquele ‘Comprar’ de cinco letras."
                $ g3_fecha(fh_cena_antes)
                return False
    elif etapa == "retorno":
        $ g3_plano("favor_galeria_balcao_g3")
        $ favor_historia_pessoa("sergio", "retorno_neutral", lugar=SERGIO_DEPOSITO)
        with corte_de_plano
        $ cam25_foco(0.8, 0.3, 1.1, t=3.0)
        "{i}A luminária saiu do balcão. Sérgio tenta limpar a espiral de poeira com a manga, percebe e busca um pano.{/i}"
        $ cam25_sai(0)
        $ favor_historia_pessoa("sergio", "retorno_positive", lugar=SERGIO_VOLTA)
        favor_sergio "Foi embora. E olha, [player_name]: troquei sozinho."
        call convivencia_trocar_contato("favor_sergio")
        $ favor_historia_pessoa("sergio", "retorno_neutral", lugar=SERGIO_VOLTA)
        $ catalogo_mostrar_expositor()
        if favor_historia_valor("catalogo", "formato") == "catalogo":
            favor_sergio "A caixa continua na abertura. A luminária foi para ‘Peças que passaram por aqui’."
        else:
            favor_sergio "A história ficou, com ‘Já entregue’ escrito ao lado."
        $ cam25_foco(0.4, 0.45, 1.08, t=2.4)
        if favor_historia_valor("catalogo", "manutencao") == "lista":
            favor_sergio "Risquei a linha antes de abrir. O telefone ainda tentou me vencer."
        else:
            favor_sergio "Guardei o recibo, troquei o estado. Na mesma viagem até a mesa."
        $ cam25_sai(0)
        $ renpy.hide("favor_pessoa")
        with None
        $ cg_mostrar("favor_catalogo")
        "{i}Na caixa, a descrição nova diz ‘risco pequeno’. Você pergunta: pequeno quanto?{/i}"
        $ favor_historia_pessoa("sergio", "retorno_thinking", lugar=SERGIO_VOLTA)
        favor_sergio "Fui eu que escrevi com saudade da propaganda."
        $ favor_historia_pessoa("sergio", "retorno_neutral", lugar=SERGIO_VOLTA)
        $ cg_retirar(animar=False)
        with g3_passagem
        menu (tipo="conversa"):
            "Usar Risco visível na tampa; ver foto":
                $ favor_escolher("catalogo", "risco", "visivel")
                favor_sergio "Assim a pessoa já chega sabendo do risco."
            "Pedir foto mais próxima antes de mudar":
                $ favor_escolher("catalogo", "risco", "detalhe_pendente")
                favor_sergio "Então deixo ‘Foto de detalhe pendente’. Não finjo que já tirei."
        $ favor_escolher("catalogo", "atualizado_por_sergio", True)
        $ favor_retornar("catalogo", "retorno")
        $ favor_concluir("catalogo", "revisao_e_primeira_atualizacao")
        call favor_historia_presente("catalogo", "sergio_folha_catalogo", _("Sérgio oferece uma folha dobrada com esta versão e notas de reparo. O papel conserva a data da revisão; não se atualiza sozinho."))
        call favor_historia_acesso("catalogo", _("Ele oferece trinta minutos na bancada de pequenos reparos, com ferramentas do local e acompanhamento dele."))
    elif etapa == "continuidade":
        $ g3_plano("favor_galeria_oficina_g3")
        $ favor_historia_pessoa("sergio", "bancada", lugar=SERGIO_BANCADA)
        with corte_de_plano
        favor_sergio "Reservei a bancada. Hoje vamos experimentar uma dobradiça de demonstração; as ferramentas ficam aqui."
        call convivencia_trocar_contato("favor_sergio")
        # A dobradiça é o assunto: a câmera desce até ela.
        $ cam25_foco(0.47, 0.6, 1.12, t=2.4)
        "{i}Você segura a peça enquanto ele mostra o limite de abertura. No primeiro teste, a borda raspa; vocês soltam, alinham e testam outra vez.{/i}"
        menu (tipo="conversa"):
            "Comparar a abertura antes e depois":
                $ favor_escolher("catalogo", "bancada", "comparacao")
                favor_sergio "Ouviu? Antes raspava. Agora só faz o barulho dela."
            "Anotar o que precisou ser alinhado":
                $ favor_escolher("catalogo", "bancada", "anotacao")
                favor_sergio "Anota a borda de cima. É sempre ela, e eu sempre começo pela de baixo."
        $ cam25_sai()
        favor_sergio "Pronto. Agora abre sem depender de boa vontade. Deixa a ferramenta aqui comigo."
        $ favor_retornar("catalogo", "continuidade")
    $ renpy.hide("favor_pessoa")
    $ renpy.hide("favor_banco")
    $ renpy.hide("catalogo_expositor")
    $ g3_fecha(fh_cena_antes)
    return True
