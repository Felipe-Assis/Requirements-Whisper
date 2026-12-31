# co_04_preparacao.rpy
# Semana 2, segunda, 9h às 17h30. Arqueologia do SGC: chamados reais, central e
# sala de arquivo. Decisão 2 (co_ok_fontes), registro co_reg_legado e conquista
# co_conq_arqueologia. Fonte: docs/rotas/corporativo.md, co_04.

label co_04_preparacao:
    $ set_available("co_dev", "co_qualidade")
    $ set_time(9, 0)

    scene bg compasso_escritorio_manha_ocupado
    with fade

    "{i}Segunda-feira, semana 2. Na mesa de [NOME_CO_MENTORA], uma pilha de folhas impressas espera por você: os 30 chamados do mês passado, sem dados pessoais.{/i}"

    scene bg compasso_escritorio_chegada
    show co_mentora chegada at planos_posicao(left_zoom)
    with corte_de_plano
    co_mentora "Bom dia! Vamos ler os chamados primeiro? Depois a gente conversa sobre o que você encontrou."

    $ advance_minutes(40)
    "{i}VPN, senha, notebook sem rede, sistema de campo fora do ar. Você marca cada chamado estranho.{/i}"

    hide co_mentora
    with dissolve
    show expression "images/artifacts/co_sgc_legado.png" as tela_sgc at artefato_tela
    with dissolve
    "{i}No monitor, o SGC abre o chamado 48213. Estado: Resolvido. Campo Solução: vazio.{/i}"
    "{i}Ele não está sozinho. Na contagem final, nove dos 30 chamados estão assim.{/i}"
    hide tela_sgc
    with dissolve

    show co_mentora thinking at planos_posicao(left_zoom)
    with dissolve
    $ corp_foco("co_mentora", 1.12, t=2.0)
    co_mentora "Nove em trinta, quase um terço! Quem abriu esses chamados não sabe o que foi feito, e a central também não."
    co_mentora "Na quarta a gente entrevista a [NOME_CO_SUPERVISORA], supervisora da central, e o [NOME_CO_SOLICITANTE], que abre chamado toda semana."
    co_mentora "Antes de chegar lá, eu queria conferir o que o SGC faz hoje. Com sistema antigo eu prefiro ir para a entrevista já sabendo isso."

    show co_legado neutral at corp_chega(1290, 0.70) behind co_mentora
    with dissolve
    $ cam25_sai()
    co_legado "Falaram o meu nome? Não, falaram \"SGC\". Dá no mesmo."
    "{i}[NOME_CO_LEGADO] para ao lado da mesa, com a caneca de 2008 nas duas mãos.{/i}"

    show co_mentora neutral at planos_posicao(left_zoom)
    $ cam25_foco(0.62, y=0.35, z=1.08)
    co_mentora "Chegou na hora, [NOME_CO_LEGADO]! Mas antes me diz você: onde é que a gente descobre o que o SGC faz de verdade?"

    $ cam25_sai()
    menu (tipo="trabalho", questao="co_ok_fontes"):
        "Onde buscar o comportamento real do SGC antes da entrevista?"

        "No manual de 2011. É a documentação oficial.":
            $ co_erro("co_ok_fontes")
            show co_legado serious at corp_pos(1290, 0.70)
            co_legado "O manual diz que existe o estado Pendente. Só que ele sumiu em 2015."
            co_legado "Você ia perguntar para a [NOME_CO_SUPERVISORA] de um estado que não existe, e ela ia achar que a TI nem conhece o próprio sistema."

        "Cruzar fontes: chamados reais, o código e as rotinas do banco, e quem usa no dia a dia." (ajuda=True, orientacao=_("Chamados mostram episódios, código e banco mostram regras em execução, e as pessoas explicam o trabalho. Cruzar essas fontes revela lacunas que uma delas, sozinha, pode esconder.")):
            $ co_acerto("co_ok_fontes")
            show co_mentora neutral at planos_posicao(left_zoom)
            co_mentora "Boa! Cada fonte mostra um pedaço da história. Quando o chamado diz uma coisa e o código diz outra, a gente já sabe o que perguntar na entrevista."
            show co_legado neutral at corp_pos(1290, 0.70)
            co_legado "E quando as três concordam, desconfia um pouco. Mas só um pouco."

        "Perguntar só ao [NOME_CO_LEGADO]. Ele fez o sistema.":
            $ co_erro("co_ok_fontes")
            show co_legado thinking at corp_pos(1290, 0.70)
            co_legado "Agradeço a confiança, mas eu só lembro do que eu fiz. O que os outros mudaram depois, eu já não sei."
            co_legado "E eu não vou estar aqui para sempre. Se a resposta está só na minha cabeça, o projeto tem um problema."

    if not co_ok_fontes:
        show co_mentora thinking at planos_posicao(left_zoom)
        co_mentora "Com uma fonte só, a gente se engana. Tenta de novo, como é que você confirmaria?"
        menu (tipo="trabalho", questao="co_ok_fontes"):
            "Como confirmar o que o sistema faz hoje?"
            "Comparar o que os dados mostram com o código e com o relato de quem usa." (ajuda=True, orientacao=_("Chamados mostram episódios, código e banco mostram regras em execução, e as pessoas explicam o trabalho. Cruzar essas fontes revela lacunas que uma delas, sozinha, pode esconder.")):
                show co_mentora neutral at planos_posicao(left_zoom)
                co_mentora "Agora sim! A gente compara os dados, o código e o que as pessoas contam. O que não bater vira dúvida para anotar."

    co_mentora "Então vamos conferir com quem usa o SGC. Antes do almoço, a gente passa uma hora com a Neusa, na central."
    hide co_legado
    hide co_mentora

    $ set_time(11, 0)
    $ cam25_corta()
    scene bg central_atendimento_manha
    $ cenario_servico_mostrar()
    with fade

    "{i}A central ocupa o andar inteiro. Neusa, atendente há quase vinte anos, puxa duas cadeiras para vocês.{/i}"
    "{i}Um técnico de Campos, uma analista de Recife, outro técnico. Todas as ligações começam igual: \"E meu chamado?\"{/i}"
    scene bg central_atendimento_baia
    show co_neusa baia at corp_tela zorder 41
    with corte_de_plano
    $ cam25_foco(0.62, y=0.45, z=1.10, t=6.0)
    "{i}Para cada uma, Neusa troca de aba quatro, cinco vezes: chamado, histórico, fila técnica, e-mail. Em duas, encontra só \"Resolvido\".{/i}"
    "\"Senhor, aqui diz que foi resolvido, mas não diz o que fizeram. Vou abrir outro chamado para perguntar.\""
    "{i}Em uma hora, seis ligações. Nenhuma era um problema novo. Todas eram perguntas sobre um problema antigo.{/i}"

    show co_mentora serious at corp_pos(985, 0.56)
    with dissolve
    $ cam25_foco(0.42, y=0.25, z=1.12)
    co_mentora "Eu fazia exatamente isso em 2004, no sistema velho. Só mudou a cor das abas."
    hide co_mentora

    $ set_time(14, 30)
    $ cam25_corta()
    scene bg sala_arquivo_tarde
    with fade

    "{i}À tarde, [NOME_CO_LEGADO] leva vocês até a sala de arquivo. Estantes de aço, caixas com etiqueta de papel, cheiro de poeira.{/i}"

    show co_legado thinking at corp_pos(560, 0.62)
    show co_mentora neutral at corp_pos(960, 0.44)
    with dissolve
    co_legado "Isso aí tem história. Se existe papel sobre o SGC, está nesta sala. Agora, se está certo, é outra conversa."
    scene bg sala_arquivo_mesa
    show co_legado thinking at corp_pos(800, 0.62)
    with corte_de_plano
    $ corp_foco("co_legado", 1.12, t=2.4, desfoque=4.0)
    "{i}Ele puxa uma pasta encadernada em espiral: \"SGC_manual_v3_FINAL_revisado2.doc\", impresso em 2011.{/i}"
    "{i}Na página dos estados, lá está ele: Pendente. O estado que deixou de existir em 2015.{/i}"
    co_legado "Está vendo? No manual ficou o que alguém planejou um dia. O que roda mesmo está no banco."
    $ cam25_sai()

    call tempo_passa(90) from _tempo_co_04_a
    "{i}Você abre o notebook ao lado das folhas da manhã e cruza os nove chamados vazios com os dados do banco.{/i}"
    "{i}Sete são de \"Reset de senha\". E os sete foram fechados exatamente 72 horas depois de abertos. Nem um minuto a mais.{/i}"

    show co_mentora thinking at corp_pos(1190, 0.56)
    with dissolve
    $ corp_foco("co_mentora", 1.14)
    co_mentora "72 horas cravadas? Isso não é gente fechando chamado. Ninguém é tão pontual!"

    show co_legado serious at corp_pos(800, 0.62)
    co_legado "Não é gente mesmo. É uma rotina do banco, a TRG_FECHA_SENHA_72H."
    co_legado "Ela nasceu em 2013, depois de uma greve. A fila de senha tinha passado de três mil chamados, e a gente fez a rotina para fechar sozinha o que ficasse 72 horas sem resposta."
    $ corp_foco("co_legado", 1.20, desfoque=4.0)
    co_legado "Funcionou. E ninguém registrou. Nem eu."

    "{i}[NOME_CO_LEGADO] segura a pasta empoeirada, meio sem jeito.{/i}"

    $ cam25_sai()
    menu (tipo="conversa"):
        "O que você faz?"

        "Me conta como essa regra das 72 h nasceu.":
            $ add_friendship_point("co_legado", 1)
            show co_legado thinking at corp_pos(800, 0.62)
            co_legado "Foi em março de 2013. A central estava pela metade, e era depois do Carnaval, quando todo mundo esquece a senha."
            co_legado "Eu escrevi a rotina numa quinta à noite, testei no servidor da Tia Neide e subi na sexta. Em uma semana, a fila caiu pela metade."
            co_legado "Era para ser provisória. Se você me dissesse naquela sexta que onze anos depois eu ainda ia estar falando dela..."

        "Vamos registrar isso no wiki agora, com a data e o motivo.":
            $ add_friendship_point("co_mentora", 1)
            show co_mentora neutral at corp_pos(1190, 0.56)
            co_mentora "Agora mesmo! Se a gente deixar para depois, vira mais uma regra que só o [NOME_CO_LEGADO] sabe."
            "{i}[NOME_CO_MENTORA] abre o wiki no celular e cria a página \"TRG_FECHA_SENHA_72H: origem e motivo\". [NOME_CO_LEGADO] dita a data e você revisa o texto.{/i}"
            $ rw_app_apresentar("wiki_central", cel_rota(), cel_semana())

        "Anoto e sigo.":
            "{i}Você anota a rotina, o ano e o motivo no notebook e volta para os chamados.{/i}"

    call joice_cel_co_s2 from _jc_gancho_co_s2

    $ co_registrar("co_reg_legado")

    call tempo_passa(ate=(17, 45)) from _tempo_co_04_b
    show co_mentora neutral at corp_pos(1190, 0.56)
    co_mentora "Agora, o roteiro de quarta. Faz pergunta aberta e pede um episódio concreto, uma coisa que aconteceu mesmo. E fica de olho em palavra vaga, tipo \"fácil\"."
    show co_mentora thinking at corp_pos(1190, 0.56)
    $ corp_foco("co_mentora", 1.12, t=2.2)
    co_mentora "E pode esperar um conflito. A [NOME_CO_SUPERVISORA] cuida da fila, o [NOME_CO_SOLICITANTE] cuida do campo, e cada um vai puxar para o seu lado."
    show co_legado neutral at corp_pos(800, 0.62)
    $ corp_foco("co_legado", 1.12)
    co_legado "Leva aquele dado das 72 horas. Se você ficar sem jeito de perguntar, mostra o que encontrou e pede para eles explicarem."

    $ set_time(18, 30)
    $ cam25_sai()
    "{i}Você confere as anotações das três fontes e da regra escondida e fecha o notebook. O roteiro de quarta está pronto.{/i}"

    $ co_conceder("co_conq_arqueologia")

    hide co_legado
    hide co_mentora
    with dissolve

    return
