label cidade_visita_cidade_instituto:
    $ cam25_foco(0.44, 0.50, 1.06, t=4.0)
    "{i}Na entrada do Instituto, você lê as orientações públicas: horários, recepção e como pedir informação. As portas dos consultórios ficam além da área de visitantes.{/i}"
    $ cam25_foco(0.74, 0.52, 1.18, t=3.0)
    "{i}Uma placa aponta o atendimento de quem chega pela primeira vez. Você segue o caminho com os olhos e percebe onde alguém pode hesitar, sem consultar fichas ou acompanhar pacientes.{/i}"
    $ cam25_sai(2.0)
    "{i}Conhecer este prédio não muda seu estágio. Você volta à entrada com uma noção melhor do campus.{/i}"
    $ cam25_corta()
    return

label cidade_visita_cidade_casarao:
    $ cam25_foco(0.36, 0.42, 1.06, t=4.0)
    "{i}No térreo do Casarão, o café mantém uma mesa aberta para trocar ideias do bairro. Você lê propostas para uma feira e o convite para levar uma pergunta à oficina da Aceleradora.{/i}"
    $ cam25_foco(0.62, 0.66, 1.20, t=2.6)
    "{i}Você rabisca numa folha da mesa uma ideia de encontro entre estudantes e moradores. A equipe do andar de cima continua trabalhando; a mesa pública não dá acesso às reuniões da equipe.{/i}"
    $ cam25_sai(2.0)
    "{i}Antes de sair, você recolhe a xícara e deixa a folha para a próxima pessoa continuar.{/i}"
    $ cam25_corta()
    return

label cidade_visita_cidade_torre:
    $ cam25_foco(0.60, 0.42, 1.05, t=4.0)
    "{i}No café público do térreo, você acompanha as indicações de entrada e saída. Visitantes se orientam pelo painel; os elevadores de trabalho pedem autorização.{/i}"
    $ objeto_foco("folhagem", 0.30, 0.38, 1.16, t=3.0)
    "{i}Você compara as duas placas do saguão: uma lista os andares, outra explica onde pedir ajuda. Ter a informação não garante que alguém saiba por onde começar.{/i}"
    $ renpy.hide("objeto_perto", layer="frente")
    $ cam25_sai(2.0)
    "{i}A visita termina no térreo. A central, o arquivo e as reuniões da empresa seguem reservados a quem trabalha ali.{/i}"
    $ cam25_corta()
    return

label cidade_oficina:
    $ renpy.dynamic("cidade_ultima_escolha")
    $ cidade_ultima_escolha = cidade_oficina_anterior(im_semana_atual)
    "{i}A Aceleradora reservou uma mesa do auditório para uma oficina aberta. [NOME_DEVELOPER_QUALITY] participa como facilitadora convidada; hoje o assunto é uma mostra do bairro, sem dados dos estágios.{/i}"
    # No corredor entre as fileiras: o piso à direita é das cadeiras da plateia.
    show developer_quality positive at g2_oficina_corredor
    $ cam25_foco(0.56, 0.40, 1.06, t=3.0)
    developer_quality "A gente tem quarenta e cinco minutos. Vamos escolher por onde começar, pra ajudar quem chega na mostra a encontrar uma atividade."
    if cidade_ultima_escolha == "escuta":
        developer_quality "Da última vez você começou ouvindo as pessoas. Hoje dá pra aproveitar aquelas perguntas ou já testar um rascunho."
    elif cidade_ultima_escolha == "prototipo":
        developer_quality "Da última vez você começou pelo rascunho. Dá pra comparar com outra versão ou voltar nas perguntas que ele deixou."
    # Ela chega para este lado das fileiras; o telão e o meio ficam livres para a escolha.
    hide developer_quality
    with g2_entra
    show developer_quality positive at g2_oficina_perto
    with g2_entra
    $ cam25_foco(0.64, 0.36, 1.05, t=2.6)
    menu:
        "Ouvir uma dúvida de quem visita a mostra":
            $ cidade_oficina_escolher("escuta")
            show developer_quality thinking
            "{i}Você faz o papel de visitante e outra pessoa lê o convite. A dúvida é simples: a atividade precisa de inscrição ou basta chegar? Vocês anotam a pergunta antes de desenhar uma solução.{/i}"
            developer_quality "Imagina a gente encher o cartaz de coisa e a pessoa continuar sem saber se precisa se inscrever!"
        "Experimentar duas versões do cartaz":
            $ cidade_oficina_escolher("prototipo")
            show developer_quality thinking
            "{i}Vocês recortam dois cartazes de papel. Um começa pela programação, o outro pelo que a pessoa quer fazer. Quem faz o papel de visitante escolhe uma oficina nos dois e para com o dedo no ar. “Tá, mas eu me inscrevo onde?”{/i}"
            developer_quality "Com o rascunho a dúvida aparece, né? Agora falta ver se ela aparece também com quem vai usar o cartaz."
    show developer_quality positive
    $ cam25_foco(0.46, 0.44, 1.01, t=2.6)
    developer_quality "Por hoje a gente para aqui. Se você quiser voltar em outra semana, eu vou lembrar por onde você começou."
    $ cam25_corta()
    hide developer_quality
    return
