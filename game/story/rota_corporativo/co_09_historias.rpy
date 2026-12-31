# co_09_historias.rpy
# Semana 3, segunda, 9h às 17h. História de usuário, casos de uso, critério
# (decisão 8, co_ok_criterio) e caso limite (decisão 9, co_ok_caso_limite);
# registro co_reg_criterio. Fonte: docs/rotas/corporativo.md, co_09.

label co_09_historias:
    $ set_available("co_legado", "co_qualidade", "co_supervisora", "co_solicitante")
    $ set_time(9, 0)

    play music music_office_concentrated_1 fadein 1.0
    scene bg compasso_escritorio_manha_ocupado
    with fade

    "{i}Segunda-feira, semana 3. O ar-condicionado do andar continua no modo inverno. Você chega com o notebook aberto nas anotações da entrevista.{/i}"
    scene bg compasso_escritorio_janela_manha
    show co_mentora mesa_neutral at corp_mesa(740, 235, 0.34)
    $ corp_foco(0.75, 1.14, t=0, desfoque=0)
    with corte_de_plano
    $ corp_foco("co_mentora", 1.12, t=3.2)
    "{i}[NOME_CO_MENTORA] já está na mesa redonda perto da janela, com o caderno vinho e duas canetas de cores diferentes.{/i}"

    co_mentora "Bom dia! Abre aí as anotações da entrevista. Hoje a gente vai usar o que vocês ouviram para escrever a especificação."
    $ cam25_sai()
    co_mentora "Lembra do episódio do [NOME_CO_SOLICITANTE], né? O notebook do Wellington sem VPN, três ligações e um dia de campo perdido."

    show expression "images/artifacts/co_sgc_legado.png" as tela_sgc at corp_artefato zorder 45
    with dissolve
    co_mentora "E o chamado dele você já conhece, é o 48213. Está como Resolvido, com o campo Solução em branco. Para ele, é como se nada tivesse acontecido."
    hide tela_sgc
    with dissolve

    co_mentora "A história de usuário diz quem precisa, do que precisa e para quê. Monta uma comigo."
    "{i}Vocês escrevem no quadro, riscam e reescrevem até a ideia caber numa frase só:{/i}"
    $ corp_foco("co_mentora", 1.14, t=2.0)
    "\"Como solicitante, quero consultar o estado e a solução registrada do meu chamado, para não precisar ligar para a central.\""
    co_mentora "Repara no \"para\", que é onde fica o motivo. Se a tela ficar bonita e as ligações continuarem, a gente errou."

    $ advance_minutes(40)
    show co_dev neutral at corp_chega(1215, 0.56)
    with dissolve
    $ cam25_sai()
    co_dev "Bom dia! Ouvi falar em história e já tô dentro. Cheguei na parte boa?"
    co_mentora "Chegou na hora dos casos de uso. Puxa uma cadeira, [NOME_CO_DEV]."

    "{i}[NOME_CO_MENTORA] lista os casos de uso do Compasso. Ao lado de cada um, o ator que faz a ação:{/i}"
    $ anotacoes_disponiveis.add("co_doc_casos_uso")
    window hide
    call screen av_documento_tela(anotacoes_documento("co_doc_casos_uso"))
    window show

    show co_dev mesa_thinking at corp_mesa(1215, 225, 0.32)
    $ corp_foco("co_dev", 1.14)
    co_dev "Olha só, os atores já são os perfis: solicitante, atendente, supervisor e admin. Metade do controle de acesso saiu daqui!"
    $ corp_foco("co_mentora", 1.12)
    co_mentora "Exatamente. Vamos para as exceções do UC01. O que pode dar errado quando alguém consulta?"
    co_dev "O SGC cair! Ele cai toda madrugada de domingo, já é tradição da casa."
    co_mentora "Então a consulta mostra o último estado sincronizado, com data e hora, para a pessoa saber que a informação pode estar atrasada."
    $ cam25_sai()
    $ corp_foco("co_dev", 1.20, desfoque=4.0)
    co_dev "E se alguém digitar o número do chamado de outra pessoa?"
    $ corp_foco("co_mentora", 1.14)
    co_mentora "Acesso negado. No chamado tem nome, telefone, endereço de subestação. Proteger isso também é requisito."

    $ cam25_sai()
    # Caça à ambiguidade (docs/design/intermissoes-corporativo.md, seção 6).
    show co_mentora mesa_thinking at corp_mesa(740, 235, 0.34)
    co_mentora "Antes do critério, olha como o pedido chegou da diretoria. É o texto do termo de abertura do Compasso."
    show co_dev mesa_neutral at corp_mesa(1215, 225, 0.32)
    co_dev "Ué, parece ótimo. Eu assinava embaixo."
    co_mentora "Por isso mesmo. Marca as palavras que cada pessoa ia entender de um jeito."
    call amb_atividade("co_amb_termo") from _amb_co09
    show co_dev mesa_thinking at corp_mesa(1215, 225, 0.32)
    $ corp_foco("co_dev", 1.14)
    co_dev "Três segundos, quatro campos e um modelo, isso eu sei programar. 'Rápida' eu não sabia!"
    show co_mentora mesa_neutral at corp_mesa(740, 235, 0.34)
    $ corp_foco("co_mentora", 1.12)
    co_mentora "Agora duas pessoas leem e entendem a mesma coisa. Era isso que faltava no termo."

    $ advance_minutes(45)
    $ cam25_sai()
    show co_mentora mesa_thinking at corp_mesa(740, 235, 0.34)
    co_mentora "Agora a parte que mais importa: como é que a gente sabe que essa história ficou pronta? Que critério você escreveria?"

    hide co_dev
    show co_mentora mesa_thinking at corp_mesa(1560, 235, 0.34)
    show screen leitura_papel(_("A história"), _("Como solicitante, quero consultar o estado e a solução registrada do meu chamado, para não precisar ligar para a central."), _("Resolvido. Solução: em branco."), rotulo=_("Chamado 48213, hoje no SGC"), largura=CO_PAPEL)
    with corp_corte
    menu (tipo="trabalho", questao="co_ok_criterio", coluna=CO_OPCOES):
        "Dado um chamado Em atendimento, quando o suporte registra a solução e resolve, o que o teste confere?"
        "A central recebe o aviso de Resolvido.":
            $ co_erro("co_ok_criterio")
            co_mentora "Aí quem fica sabendo é a central. O [NOME_CO_SOLICITANTE] continua ligando para perguntar."
        "A consulta mostra Resolvido e quem atendeu.":
            $ co_erro("co_ok_criterio")
            co_mentora "Ele ia saber quem atendeu e continuar sem saber o que foi feito."
        "A consulta mostra Resolvido e a solução." (ajuda=True, orientacao=_("O critério identifica estado inicial, ação do suporte e o que o solicitante deve ver. Essa sequência permite executar o caso e comparar tanto o status quanto o texto da solução.")):
            $ co_acerto("co_ok_criterio")
            show co_mentora mesa_neutral at corp_mesa(1560, 235, 0.34)
            co_mentora "Muito bom! Tem a situação inicial, a ação e um resultado que qualquer pessoa confere na tela. Dá para aprovar ou reprovar sem discussão."

    if not co_ok_criterio:
        call co_caso_criterio from _co_caso_criterio
    hide screen leitura_papel
    show co_mentora mesa_neutral at corp_mesa(740, 235, 0.34)
    show co_dev mesa_thinking at corp_mesa(1215, 225, 0.32)
    with corp_corte

    show co_dev mesa_thinking at corp_mesa(1215, 225, 0.32)
    $ corp_foco("co_dev", 1.16)
    co_dev "Pera, e se o atendente tentar resolver sem escrever nada? É fim de turno, a fila tá cheia, ele só quer fechar!"
    co_mentora "Boa, [NOME_CO_DEV]! Isso é um caso limite. E você, o que propõe?"
    $ cam25_sai()

    # Pista da observação na central (tempo livre da semana 2). Fora da contagem.
    call pista_lembrar("co_p_vazio") from _pl_co09_caso_limite

    menu (tipo="trabalho", questao="co_ok_caso_limite"):
        "E se o atendente tentar resolver sem descrever a solução?"
        "Preencho automaticamente com 'Resolvido', para não atrasar o atendimento.":
            $ co_erro("co_ok_caso_limite")
            co_mentora "Olha o que o [NOME_CO_SOLICITANTE] ia ler na consulta. \"Resolvido: Resolvido\". Ele ia continuar sem saber o que fizeram, igualzinho ao que aconteceu no chamado 48213."
        "Mantenho Em atendimento, peço a descrição e confirmo com a [NOME_CO_SUPERVISORA]." (ajuda=True, orientacao=_("Sem descrição, publicar Resolvido esconderia do solicitante o que foi feito. Manter Em atendimento e orientar o preenchimento preserva o chamado; a dona da regra precisa confirmar esse comportamento.")):
            $ co_acerto("co_ok_caso_limite")
            show co_mentora mesa_neutral at corp_mesa(740, 235, 0.34)
            co_mentora "Perfeito. Com a solução vazia, o chamado não muda de estado e a tela diz o que falta. E quem decide a regra da central é a [NOME_CO_SUPERVISORA]."
        "Mudo o estado e o atendente explica depois por telefone.":
            $ co_erro("co_ok_caso_limite")
            co_mentora "Aí voltam as ligações que o [NOME_CO_SOLICITANTE] quer evitar, e o que foi explicado por telefone não fica registrado em lugar nenhum."

    if not co_ok_caso_limite:
        co_mentora "Pensa no que o [NOME_CO_SOLICITANTE] ia ver na consulta em cada caso. E em quem é a dona do processo da central."
        menu (tipo="trabalho", questao="co_ok_caso_limite"):
            "Como registrar o caso e confirmar?"
            "Descrição vazia mantém Em atendimento e mostra uma orientação. Confirmar com a dona da regra." (ajuda=True, orientacao=_("Sem descrição, publicar Resolvido esconderia do solicitante o que foi feito. Manter Em atendimento e orientar o preenchimento preserva o chamado; a dona da regra precisa confirmar esse comportamento.")):
                show co_mentora mesa_neutral at corp_mesa(740, 235, 0.34)
                co_mentora "Agora sim. O caso fica escrito, todo mundo sabe o que a tela vai fazer, e a [NOME_CO_SUPERVISORA] confirma, porque é a equipe dela que vai preencher."

    show co_mentora mesa_serious at corp_mesa(740, 235, 0.34)
    co_mentora "Só tem um porém: a rotina das 72 h fecha chamado de senha sem descrição nenhuma. Esse caso limite briga com ela."
    $ corp_foco("co_mentora", 1.18, t=2.2, desfoque=4.0)
    co_mentora "Vou pôr isso na pauta da inspeção de quinta. Se a gente não pode resolver hoje, pelo menos já fica anotado."
    show co_mentora mesa_neutral at corp_mesa(740, 235, 0.34)
    $ cam25_sai()
    co_mentora "Guarda os três no notebook: a história, o critério e o caso limite. Você ainda vai voltar neles muitas vezes."
    $ co_registrar("co_reg_criterio")

    hide co_mentora
    hide co_dev
    with dissolve

    $ cam25_corta()
    scene bg compasso_escritorio_telas_tarde
    with fade
    $ set_time(14, 30)

    call co_placa_parede from _co09_placa_parede
    "{i}Depois do almoço, [NOME_CO_DEV] puxa uma cadeira para perto da sua mesa, com o notebook cheio de adesivos.{/i}"
    # Mais baixo que nos outros planos: o cartão do protótipo desce até perto do cabelo.
    show co_dev mesa_neutral at corp_mesa(1000, 375, 0.44)
    with dissolve
    $ corp_foco("co_dev", 1.12, t=2.0)
    co_dev "Eu tenho um protótipo da tela de consulta desde antes de você chegar, e mexi nele no fim de semana. Só não conta pro [NOME_CO_LEGADO] que eu trabalhei no domingo."

    # Cartão nativo no lugar do PNG antigo, que punha outra solicitante no 48213.
    show screen co_cartao_chamado("prototipo")
    with dissolve
    $ cam25_sai()
    "{i}Na tela, um cartão limpo com o chamado 48213: linha do tempo, nome do atendente, uma caixa \"Solução registrada\" e um botão \"Reabrir chamado\".{/i}"
    co_dev "Peguei o número daquele chamado do SGC e troquei os dados pro teste. Aqui o [NOME_CO_SOLICITANTE] já vê quem atendeu e o que fez pra resolver." id co_09_historias_fdfe6ea0

    hide screen co_cartao_chamado
    show co_mentora neutral at corp_pos(660, 0.56)
    with dissolve
    co_mentora "Ficou bonito, [NOME_CO_DEV]! Manda um print para o [NOME_CO_SOLICITANTE] hoje e pergunta se ele acha ali o que faltou no dia do Wellington."
    co_mentora "Só lembra que protótipo serve para conversar. Ele mostra a ideia e ajuda a achar o que falta, mas não vai para produção."

    show co_dev mesa_thinking at corp_mesa(1000, 375, 0.44)
    $ corp_foco("co_dev", 1.18)
    co_dev "Entendi, entendi. Mas então... já posso começar a codar?"

    $ cam25_sai()
    menu (tipo="conversa"):
        "\"Posso começar a codar?\", pergunta [NOME_CO_DEV]."
        "Ainda não. Me ajuda a revisar os critérios? Assim você coda uma vez só.":
            $ add_friendship_point("co_dev", 1)
            show co_dev mesa_neutral at corp_mesa(1000, 375, 0.44)
            co_dev "Justo. Melhor esperar dois dias do que codar duas vezes. Bora revisar!"
            "{i}Vocês passam uma hora lendo cada critério em voz alta. [NOME_CO_DEV] acha duas frases que ele mesmo teria implementado de jeitos diferentes.{/i}"
        "Vamos perguntar à [NOME_CO_MENTORA] o que falta.":
            $ add_friendship_point("co_mentora", 1)
            co_mentora "Falta a inspeção, que é na quinta, com a [NOME_CO_QUALIDADE]. A gente lê requisito por requisito e procura o que falta, o que tem duas leituras e o que briga com outra regra."
            co_mentora "O conflito com a rotina das 72 h também vai para a pauta. É melhor achar o problema agora, no papel, do que depois, no código."
            co_dev "Faz sentido. Então até quinta eu só brinco no protótipo."
        "Manda ver.":
            show co_dev mesa_neutral at corp_mesa(1000, 375, 0.44)
            co_dev "Bora!"
            show co_mentora serious at corp_pos(660, 0.56)
            co_mentora "Calma, gente! No protótipo pode mexer à vontade. Código de produção, só depois da inspeção de quinta."
            co_mentora "Se a regra mudar lá, ninguém precisa jogar trabalho fora."

    call joice_cel_co_s3 from _jc_gancho_co_s3
    $ set_time(17, 0)
    hide co_mentora
    hide co_dev
    with dissolve
    scene bg compasso_escritorio_quadro_tarde
    show quadro_corp historias at corp_tela
    with corte_de_plano
    $ corp_foco(0.30, 1.18, t=5.0, y=0.42, desfoque=0)
    "{i}No fim do dia, o quadro está cheio: uma história, cinco casos de uso, um critério e uma pergunta sublinhada duas vezes sobre a rotina das 72 h.{/i}"

    $ cam25_sai()
    return


label co_caso_criterio:
    $ leitura_enganos = []
    show screen leitura_papel(_("A história"), _("Como solicitante, quero consultar o estado e a solução registrada do meu chamado, para não precisar ligar para a central."), _("Na consulta, desde 10h02: Em atendimento."), rotulo=_("Resolvido pelo atendente às 10h15"), largura=CO_PAPEL)
    with dissolve

label co_caso_criterio.pergunta:
    menu (tipo="trabalho", questao="co_ok_criterio", coluna=CO_OPCOES):
        co_mentora "Faz de conta que o [NOME_CO_DEV] testou às 10h20, com o SGC no ar, e deu isto. Passou?"
        "Passou: a solução foi registrada às 10h15.":
            if leitura_errar("registro"):
                jump co_caso_criterio.outra_vez
            co_mentora "Foi, na tela do atendente. De que tela a história fala?"
            jump co_caso_criterio.pergunta
        "Falhou: a consulta parou nas 10h02." (ajuda=True, orientacao=_("O critério fala da consulta de quem abriu o chamado. Ela ainda mostra o estado anterior, mesmo com a solução já registrada na tela do atendente.")):
            $ leitura_certo()
        "Falta saber: quem abriu ainda não respondeu.":
            if leitura_errar("resposta"):
                jump co_caso_criterio.outra_vez
            co_mentora "Eu gosto de ouvir quem abriu. Mas para esse critério basta olhar a consulta dessa pessoa."
            jump co_caso_criterio.pergunta
    show co_mentora mesa_neutral at corp_mesa(1560, 235, 0.34)
    co_mentora "Falhou, e a gente nem precisou discutir. Com o critério de aceitação escrito, foi só olhar a hora na consulta."
    return

label co_caso_criterio.outra_vez:
    if leitura_dica():
        co_mentora "Olha a hora em cada tela. E lê de novo quem é que quer consultar."
    else:
        call leitura_lembrar from _co_caso_criterio_lembrar
    jump co_caso_criterio.pergunta
