# Primeiro atrás do balcão, de costas, com a folha do mural; depois na frente dele. No estúdio, perto de nós,
# com o grupo ao fundo.
define MALU_MURAL = planos_pessoa(470, 1240, 0.66)
define MALU_PERTO = planos_pessoa(1060, 1240, 0.8)
# Sentado no banco, no meio da recepção, com a mesma proporção entre os dois das visitas.
define MALU_BANCO = planos_pessoa(1090, 1106, 0.55)
define MALU_ESTUDIO = planos_pessoa(1500, 1240, 0.8)

# Evolução H3, linha da academia no plano 2026-11-20: pedido, visita a combinar e presença são estados
# diferentes. Os fatos ficam em formato, acesso, visita e carimbo; a continuidade só marca carimbo com cartão.
label favor_historia_academia(etapa="preparar"):
    $ renpy.dynamic("fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    $ set_available("all")
    $ cenario_servico_mostrar()
    if etapa == "preparar":
        $ favor_historia_pessoa("malu", "mural", lugar=MALU_MURAL)
        $ g3_balcao_academia()
        with corte_de_plano
        $ cam25_foco(0.28, 0.35, 1.1, t=2.6)
        "{i}Na recepção da academia Passo Livre, Antônio, que conduz o grupo da turma aberta, muda uma tachinha de lugar. A folha do mural fica ainda mais torta.{/i}"
        $ cam25_sai(0)
        $ renpy.hide("g3_movel")
        $ favor_historia_pessoa("malu", "positive", lugar=MALU_PERTO)
        favor_malu "Ela tá acompanhando a curvatura da Terra. Pode sentar no banco. Foi comprado pra isso, só que até agora sentou mais mochila do que gente."
        call convivencia_trocar_contato("favor_malu")
        $ favor_historia_pessoa("malu", "neutral", lugar=MALU_PERTO)
        $ cam25_foco(0.25, 0.3, 1.1, t=2.0)
        "{i}No quadro: ‘Quarta, 16h — turma aberta’. Na mesa: ‘Conversar com Antônio para confirmar’.{/i}"
        $ cam25_sai()
        favor_malu "Eu escrevi ‘aberta’ pra dizer que recebe gente nova. Hoje uma pessoa entendeu que a vaga tava garantida. Você me ajuda a arrumar a página? Uns quarenta e cinco minutos."
        call favor_historia_convite("academia")
        if not _return:
            favor_malu "Sem correria. O banco continua aí."
            $ g3_fecha(fh_cena_antes)
            return False
        call screen favor_folha(_("Entrar sem adivinhar"), [(_("Quadro"), _("Horário regular separado da alteração desta semana. Novas pessoas precisam combinar antes.")), (_("Caminho observado"), _("Entrada → recepção → banco de apoio. Condições não verificadas continuam como pergunta.")), (_("Cartão de resposta"), _("Recebido significa lido. Confirmado significa que Antônio combinou a visita. Uma palavra não substitui a outra."))], origem=_("Passo Livre · recepção"), imagem=favor_historia_asset("academia_folha_mural", "artefatos"))
        $ renpy.hide("favor_pessoa")
        with None
        $ cg_mostrar("favor_academia")
        favor_malu "E eu também prometo demais, quando quero receber bem. ‘A gente adapta’ é fácil de dizer antes de ouvir o que a pessoa precisa."
        $ favor_historia_pessoa("malu", "neutral", lugar=MALU_PERTO)
        $ cg_retirar(animar=False)
        with corte_de_plano
        call screen favor_folha(_("Como pedir a primeira visita"), [(_("Horários demonstrativos"), _("Terça, 10h; quarta, 16h; sexta, 15h. Informação fictícia para comparar a página; não confirma vaga."))], [("horarios", _("Mostrar horários e contato"), _("Conversar sobre a primeira visita. Antônio responde antes de a pessoa sair de casa; sem contador de vagas.")), ("pedido", _("Permitir pedido com confirmação posterior"), _("Pedir uma vaga → Pedido registrado, aguardando resposta de Antônio. A pessoa pode voltar aos horários."))], origem=_("Simulação local · sem envio ou dados de saúde"))
        if _return is False:
            favor_malu "Pode deixar, a gente vê isso outro dia. Por enquanto eu deixo o mural como tá."
            $ g3_fecha(fh_cena_antes)
            return False
        $ favor_escolher("academia", "formato", _return)
        if _return == "pedido":
            favor_malu "Ajuda a organizar quem perguntou. Só que eu não posso esquecer de responder porque a tela ficou bonita."
        else:
            favor_malu "Vão me perguntar mais, eu sei. Mas já pensou ter que dizer aqui na porta que a vaga que eu prometi não tem mais?"
        menu (tipo="conversa"):
            "Destacar o caminho até a recepção":
                $ favor_escolher("academia", "orientacao", "caminho")
                favor_malu "Boa! Já teve gente me procurando no vestiário."
            "Destacar o que perguntar antes de vir":
                $ favor_escolher("academia", "orientacao", "perguntas")
                favor_malu "Boa! Pergunta por escrito eu respondo sentado."
        call screen favor_folha(_("Conferência de chegada"), [(_("Quadro e página"), _("Recebe novas pessoas mediante confirmação.")), (_("Leitura ampliada"), _("Horário primeiro, condição da visita em seguida, ação depois da explicação inteira. Use a rolagem para conferir o fim.")), (_("Estado da demonstração"), _("Pedido registrado não vira vaga. Nenhum participante real foi inscrito."))], [("conferido", _("Conferir a página com o quadro"), _("Os dois mostram a mesma condição. Antônio aprova a revisão."))], origem=_("Demonstração sem inscrição real"))
        if _return is False:
            favor_malu "Fica pra outro dia. A folha antiga continua no mural até lá."
            $ g3_fecha(fh_cena_antes)
            return False
        $ cam25_foco(0.56, 0.2, 1.14, t=1.6)
        favor_malu "Eu fui procurar o botão onde ele ficava antes. Agora ele vem depois da explicação. Meu dedo vai ter que se acostumar."
        $ cam25_sai()
        $ favor_escolher("academia", "fluxo_conferido", True)
        $ favor_retornar("academia", "preparar")
        $ favor_concluir("academia", "pagina_e_quadro_conferidos")
        call favor_historia_presente("academia", "academia_cartao", _("Antônio oferece o cartão do grupo, ainda sem carimbo. Possuir o papel não confirma vaga nem presença."))
    elif etapa == "retorno":
        $ g3_objeto("academia_banco", 1090, 1000, 700, tag="favor_banco")
        $ favor_historia_pessoa("malu", "retorno_neutral", lugar=MALU_BANCO)
        $ cam25_foco(0.57, 0.4, 1.08, t=3.0)
        "{i}Antônio está sentado no banco com um pote e uma colher pequena demais. Levanta o pote como cumprimento.{/i}"
        $ favor_historia_pessoa("malu", "retorno_positive", lugar=MALU_BANCO)
        favor_malu "Consegui sentar antes que alguém largasse uma mochila aqui! Tô evoluindo."
        call convivencia_trocar_contato("favor_malu")
        $ favor_historia_pessoa("malu", "retorno_neutral", lugar=MALU_BANCO)
        if favor_historia_valor("academia", "formato") == "pedido":
            favor_malu "Recebi um pedido e respondi que ainda preciso confirmar a quarta. Tá pendente. Dessa vez ninguém leu ‘recebi’ e entendeu ‘pode vir’."
        else:
            favor_malu "Uma pessoa perguntou da quarta, e a gente combinou de conversar na recepção. Ainda não veio, mas pelo menos não vai dar viagem perdida."
        # Olha para a recepção e o quadro; depois volta para ele e a colher.
        $ cam25_foco(0.2, 0.35, 1.12, t=2.0)
        if favor_historia_valor("academia", "orientacao") == "caminho":
            favor_malu "E a pessoa já sabia onde me encontrar. Ajudou muito indicar a recepção."
        else:
            favor_malu "E me perguntou o horário de chegada antes de vir. Antes eu só explicava quando a pessoa já tava aqui na porta."
        favor_malu "E você? Teria perguntado o horário antes de vir?"
        menu (tipo="conversa"):
            "Teria":
                favor_malu "Ah, então você ia procurar isso na página também. Ainda bem que a gente pôs lá."
            "Eu ia aparecer sem avisar":
                favor_malu "Eu também ia! Por isso, embaixo do horário, eu pus que é pra combinar antes."
        $ favor_historia_pessoa("malu", "retorno_thinking", lugar=MALU_BANCO)
        $ cam25_foco(0.57, 0.45, 1.24, t=1.8, desfoque=4)
        favor_malu "Já a colher foi culpa minha, eu errei de gaveta. Pra isso não precisa fazer página."
        $ favor_historia_pessoa("malu", "retorno_neutral", lugar=MALU_BANCO)
        $ cam25_sai()
        call favor_historia_acesso("academia", _("Antônio oferece uma apresentação do grupo no estúdio: trinta minutos, com horário confirmado. Pode observar a montagem ou participar da conversa; não há prescrição de exercício."))
        $ favor_retornar("academia", "retorno")
    elif etapa == "continuidade":
        # Figurantes sem fala, arrumando o salão ao fundo.
        show g3_grupo academia
        $ favor_historia_pessoa("malu", "neutral", lugar=MALU_ESTUDIO)
        with corte_de_plano
        $ cam25_foco(0.62, 0.35, 1.06, t=3.0)
        "{i}No estúdio, o grupo arruma o espaço para a turma. Antônio vem receber você.{/i}"
        favor_malu "Que bom que você veio! Pode deixar a mochila no gancho. Esse horário é pra você conhecer o grupo."
        call convivencia_trocar_contato("favor_malu")
        menu (tipo="conversa"):
            "Observar como organizam o espaço":
                $ cam25_foco(0.4, 0.45, 1.14, t=2.4, prof=700, desfoque=0)
                "{i}Você acompanha a montagem sem bloquear a circulação. O grupo explica onde deixa os apoios.{/i}"
                $ favor_escolher("academia", "visita", "observar")
            "Participar da conversa de apresentação":
                $ cam25_foco(0.5, 0.55, 1.1, t=2.4, prof=700, desfoque=0)
                "{i}Cada pessoa conta o que quis combinar antes de vir. Você se apresenta sem precisar relatar informações de saúde.{/i}"
                $ favor_escolher("academia", "visita", "conversa")
        $ cam25_sai()
        $ favor_escolher("academia", "carimbo", bool(favor_historia_valor("academia", "presente_academia_cartao")))
        if favor_historia_valor("academia", "carimbo"):
            favor_malu "Pronto, carimbo de hoje! Ele diz que você veio, só não garante a vaga. Por isso é que tava vazio até agora."
        else:
            favor_malu "Sem o cartão, eu anoto no quadro que você veio hoje. Fica registrado do mesmo jeito."
        $ favor_retornar("academia", "continuidade")
    $ renpy.hide("favor_pessoa")
    $ renpy.hide("favor_banco")
    $ g3_fecha(fh_cena_antes)
    return True
