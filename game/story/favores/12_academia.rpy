# Evolução H3, linha da academia no plano 2026-11-20: pedido, visita a combinar e presença são estados
# diferentes. Os fatos ficam em formato, acesso, visita e carimbo; a continuidade só marca carimbo com cartão.
label favor_historia_academia(etapa="preparar"):
    $ set_available("all")
    $ cenario_servico_mostrar()
    $ favor_historia_pessoa("malu", "retorno_neutral" if etapa == "retorno" else "neutral")
    if etapa == "preparar":
        "{i}Antônio muda uma tachinha de lugar. A folha do mural fica ainda mais torta.{/i}"
        $ favor_historia_pessoa("malu", "positive")
        favor_malu "Está acompanhando a curvatura da Terra. Pode sentar no banco. Foi comprado para isso; até agora recebeu mais mochilas."
        call convivencia_trocar_contato("favor_malu")
        $ favor_historia_pessoa("malu", "neutral")
        "{i}No quadro: ‘Quarta, 16h — turma aberta’. Na mesa: ‘Conversar com Antônio para confirmar’.{/i}"
        favor_malu "‘Aberta’ queria dizer que recebe gente nova. Hoje alguém entendeu que a vaga estava certa. Você me ajuda a organizar a página? Quarenta e cinco minutos."
        call favor_historia_convite("academia")
        if not _return:
            favor_malu "Sem corrida. O banco continua disponível."
            return False
        call screen favor_folha(_("Entrar sem adivinhar"), [(_("Quadro"), _("Horário regular separado da alteração desta semana. Novas pessoas precisam combinar antes.")), (_("Caminho observado"), _("Entrada → recepção → banco de apoio. Condições não verificadas continuam como pergunta.")), (_("Cartão de resposta"), _("Recebido significa lido. Confirmado significa que Antônio combinou a visita. Uma palavra não substitui a outra."))], origem=_("Passo Livre · recepção"), imagem=favor_historia_asset("academia_folha_mural", "artefatos"))
        $ favor_historia_pessoa("malu", "thinking")
        $ cg_mostrar("favor_academia")
        favor_malu "Também prometo demais quando quero receber bem. ‘A gente adapta’ é fácil antes de ouvir o que precisa combinar."
        $ favor_historia_pessoa("malu", "neutral")
        $ cg_retirar()
        call screen favor_folha(_("Como pedir a primeira visita"), [(_("Horários demonstrativos"), _("Terça, 10h; quarta, 16h; sexta, 15h. Informação fictícia para comparar a página; não confirma vaga."))], [("horarios", _("Mostrar horários e contato"), _("Conversar sobre a primeira visita. Antônio responde antes de a pessoa sair de casa; sem contador de vagas.")), ("pedido", _("Permitir pedido com confirmação posterior"), _("Pedir uma vaga → Pedido registrado, aguardando resposta de Antônio. A pessoa pode voltar aos horários."))], origem=_("Simulação local · sem envio ou dados de saúde"))
        if _return is False:
            return False
        $ favor_escolher("academia", "formato", _return)
        if _return == "pedido":
            favor_malu "Ajuda a organizar quem perguntou. Mas responder não pode ficar escondido numa tela bonita."
        else:
            favor_malu "Vou receber mais perguntas. Prefiro as que consigo responder a uma promessa que não fiz."
        menu (tipo="conversa"):
            "Destacar o caminho até a recepção":
                $ favor_escolher("academia", "orientacao", "caminho")
            "Destacar o que perguntar antes de vir":
                $ favor_escolher("academia", "orientacao", "perguntas")
        call screen favor_folha(_("Conferência de chegada"), [(_("Quadro e página"), _("Recebe novas pessoas mediante confirmação.")), (_("Leitura ampliada"), _("Horário primeiro, condição da visita em seguida, ação depois da explicação inteira. Use a rolagem para conferir o fim.")), (_("Estado da demonstração"), _("Pedido registrado não vira vaga. Nenhum participante real foi inscrito."))], [("conferido", _("Conferir a página com o quadro"), _("Os dois mostram a mesma condição. Antônio aprova a revisão."))], origem=_("Demonstração sem inscrição real"))
        if _return is False:
            return False
        favor_malu "Eu procurava o botão onde ficava antes. Agora vem depois da explicação. Meu dedo que abandone o hábito."
        $ favor_escolher("academia", "fluxo_conferido", True)
        $ favor_retornar("academia", "preparar")
        $ favor_concluir("academia", "pagina_e_quadro_conferidos")
        call favor_historia_presente("academia", "academia_cartao", _("Antônio oferece o cartão do grupo, ainda sem carimbo. Possuir o papel não confirma vaga nem presença."))
    elif etapa == "retorno":
        "{i}Antônio está sentado no banco com um pote e uma colher pequena demais. Levanta o pote como cumprimento.{/i}"
        $ favor_historia_pessoa("malu", "retorno_positive")
        favor_malu "Consegui sentar antes de guardar mochila aqui. Estou evoluindo."
        call convivencia_trocar_contato("favor_malu")
        $ favor_historia_pessoa("malu", "retorno_neutral")
        if favor_historia_valor("academia", "formato") == "pedido":
            favor_malu "Recebi um pedido e respondi que preciso confirmar a quarta. Continua pendente. Dessa vez ‘recebi’ não vestiu fantasia de ‘pode vir’."
        else:
            favor_malu "Alguém perguntou da quarta. Combinamos conversar na recepção. Ainda não veio; pelo menos a viagem ficou combinada."
        if favor_historia_valor("academia", "orientacao") == "caminho":
            favor_malu "A pessoa soube onde me encontrar. A indicação da recepção ajudou."
        else:
            favor_malu "Perguntou o horário de chegada antes de vir. Eu costumava explicar quando a pessoa já estava aqui."
        $ favor_historia_pessoa("malu", "retorno_thinking")
        favor_malu "A colher foi escolha minha. Confundi a gaveta. Nem toda falha precisa de uma página."
        $ favor_historia_pessoa("malu", "retorno_neutral")
        call favor_historia_acesso("academia", _("Antônio oferece uma apresentação do grupo no estúdio: trinta minutos, com horário confirmado. Pode observar a montagem ou participar da conversa; não há prescrição de exercício."))
        $ favor_retornar("academia", "retorno")
    elif etapa == "continuidade":
        favor_malu "Hoje o banco já esperava você. A mochila ficou no gancho. Confirmamos este horário para conhecer o grupo."
        call convivencia_trocar_contato("favor_malu")
        menu (tipo="conversa"):
            "Observar como organizam o espaço":
                "{i}Você acompanha a montagem sem bloquear a circulação. O grupo explica onde deixa os apoios.{/i}"
                $ favor_escolher("academia", "visita", "observar")
            "Participar da conversa de apresentação":
                "{i}Cada pessoa conta o que quis combinar antes de vir. Você se apresenta sem precisar relatar informações de saúde.{/i}"
                $ favor_escolher("academia", "visita", "conversa")
        $ favor_escolher("academia", "carimbo", bool(favor_historia_valor("academia", "presente_academia_cartao")))
        if favor_historia_valor("academia", "carimbo"):
            favor_malu "Pronto, carimbo de hoje. Ele diz que você veio, não que a vaga é sua. Antes da visita, estava certo em ficar vazio."
        else:
            favor_malu "Sem o cartão, não tenho onde carimbar. Anoto no quadro que você veio hoje. Quem vale é a presença, não o papel."
        $ favor_retornar("academia", "continuidade")
    $ renpy.hide("favor_pessoa")
    $ renpy.hide("favor_banco")
    return True
