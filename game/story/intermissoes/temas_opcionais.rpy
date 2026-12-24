# temas_opcionais.rpy
# Conversas curtas sobre IA e automação no tempo livre. Cada uma é um convite dentro da conversa que
# já existia: sem recompensa, sem decisão avaliada e sem efeito em outra cena. "A fatura da madrugada"
# (Startup, s05) e "Uma hora sem sistema" (Saúde, s07) seguem o mesmo molde nos arquivos delas.

default livro_inexistente_visto = False

# Saúde, semana 5: a conversa de sempre com César e, depois, o convite.
label im_saude_s5_conversar_developer_test:
    call im_saude_conversar_developer_test from _im_saude_s5_fio_test
    call im_saude_s5_trinta_testes from _im_saude_s5_trinta_testes
    return

label im_saude_s5_trinta_testes:
    show developer_test thinking at sa_lugar(center_zoom)
    with dissolve
    developer_test "Antes de você ir. Trinta testes do protótipo passaram ontem. Isso é bom, né? E se eu disser que não?"
    menu (tipo="conversa"):
        "O que você responde?"
        "Pedir para ver os trinta testes":
            pass
        "Deixar para depois":
            developer_test "Combinado. Eles continuam passando até lá. O problema é esse."
            hide developer_test
            with dissolve
            return
    "{i}César tira o notebook da mochila e mostra uma lista de linhas verdes.{/i}"
    $ cam25_foco(0.5, 0.34, 1.12, t=2.0)
    developer_test "Pedi para uma IA escrever testes do protótipo do cadastro. Vieram trinta, bem organizados, com nome bonito. Aí eu quebrei o cadastro de propósito."
    developer_test "Tirei a gravação. A ficha não salvava mais em lugar nenhum. Rodei de novo e passaram os trinta. Como pode?"
    "{i}Você lê o primeiro. Ele cadastra uma pessoa e confere se a tela não deu erro.{/i}"
    show developer_test serious at sa_lugar(center_zoom)
    developer_test "Isso! Nenhum deles abre a ficha depois para ver se ela existe. Eles testam se o botão aperta."
    developer_test "Eu quase mandei para o Joseph dizendo que estava tudo coberto. E você, o que faria com esses trinta?"
    menu (tipo="conversa"):
        "César espera a sua resposta."
        "Jogaria fora e começaria de novo":
            developer_test "Eu pensei nisso! Mas os nomes estavam bons. Quem nomeia bem já me adiantou metade, não acha?"
        "Aproveitaria os que desse para consertar":
            developer_test "Foi o que eu fiz. E sabe quantos deu?"
    show developer_test confident at sa_lugar(center_zoom)
    developer_test "Ficaram quatro, com o final refeito. Agora, todo teste novo, eu quebro o código antes e vejo se ele reclama. Se não reclama, para que ele serve?"
    hide developer_test
    with dissolve
    $ cam25_sai()
    return


# Startup, semana 7: Davi, Bia e o conselho que ninguém pediu. Bia já está em cena.
label im_startup_s7_conselho:
    $ cam25_sai()
    "{i}Davi chega com a bandeja numa mão e o celular na outra.{/i}"
    show st_mobile neutral at planos_posicao(right_zoom)
    show st_estudante neutral at planos_posicao(left_zoom)
    with dissolve
    st_mobile "Bia, posso te mostrar um negócio? É só um teste meu, não está no app."
    menu (tipo="conversa"):
        "Davi olha para você também."
        "Sentar com os dois para ver":
            pass
        "Deixar os dois conversando":
            st_mobile "Fechou. Depois eu te conto se ela brigou comigo."
            hide st_mobile
            with dissolve
            return
    st_mobile "A IA lê os seus gastos do mês e diz onde dá para economizar. Olha o seu."
    show st_estudante thinking at planos_posicao(left_zoom)
    $ cam25_foco(0.40, 0.34, 1.06, t=2.0)
    st_estudante "Tipo assim, ela mandou eu cortar o ônibus. Égua, e eu vou como?"
    st_mobile "Ela não sabe que a pé eu levo uma hora e meia. Só viu que o ônibus era o maior gasto."
    st_estudante "E aqui ela diz que eu gasto muito com almoço. São quatro e cinquenta, no bandejão!"
    show st_mobile thinking at planos_posicao(right_zoom)
    $ cam25_foco(0.60, 0.34, 1.06, t=2.0)
    st_mobile "Pô. Eu achei que você ia gostar. O que você queria que ele fizesse?"
    show st_estudante neutral at planos_posicao(left_zoom)
    st_estudante "Eu queria abrir e o total estar certo. O que cortar, eu já sei. Eu só não sei quanto sobrou."
    st_estudante "E você, ia querer um desses no seu celular?"
    menu (tipo="conversa"):
        "Bia e Davi esperam a sua resposta."
        "Ia, se fosse eu que pedisse":
            st_estudante "Pois é. Aí eu também ia. Chato é ele se meter sem ninguém chamar."
        "Não. Eu também só quero o total certo":
            st_mobile "Dois a zero. Tá bom, eu sei perder."
    st_mobile "Tá. Então isso aqui fica no meu celular. E, se um dia entrar, vem desligado, e só liga quem quiser."
    hide st_mobile
    with dissolve
    $ cam25_sai()
    return


# Corporativo, semana 5: o atendente automático. Rosângela e Neusa já estão na baia.
label im_corporativo_s5_robo_da_fila:
    show co_solicitante neutral at corp_pos(1420, 0.58) behind co_neusa
    with dissolve
    $ cam25_sai()
    co_solicitante "Fala, gente! É verdade que vão pôr um robô no lugar da Neusa?"
    menu (tipo="conversa"):
        "Rosângela larga a caneta."
        "Perguntar que história é essa":
            pass
        "Voltar para os modelos de descrição":
            co_supervisora "Isso é assunto para depois, Edson. Hoje eu ainda tenho modelo para escrever."
            hide co_solicitante
            with dissolve
            return
    show co_supervisora neutral at corp_pos(1070, 0.60) behind co_neusa
    $ corp_foco("co_supervisora", 1.14)
    co_supervisora "A empresa está estudando um atendente automático. Quase um terço das ligações é para trocar senha. Essas ele poderia pegar."
    show co_solicitante thinking at corp_pos(1420, 0.58) behind co_neusa
    co_solicitante "Se ele souber onde está o meu chamado, eu falo com ele, né? Se não souber, eu quero a Neusa."
    co_solicitante "E você? Se o seu computador parasse agora, ia querer falar com quem?"
    menu (tipo="conversa"):
        "Edson pergunta para você."
        "Com o robô, se fosse só trocar a senha":
            co_solicitante "É, para senha eu também falo com ele. Só não me deixa preso lá."
        "Com uma pessoa":
            co_solicitante "Fala para eles, então! Comigo eles acham que é implicância."
    co_supervisora "Foi o que eu escrevi. Ele tem duas tentativas. Na terceira, passa para uma pessoa, com tudo o que você já contou."
    "{i}Neusa pergunta quem escreve as respostas do robô. Rosângela demora um pouco.{/i}"
    show co_supervisora thinking at corp_pos(1070, 0.60) behind co_neusa
    co_supervisora "Vocês. Coloquei isso no papel também. E perguntei à diretoria o que acontece com a equipe. Ainda não responderam."
    co_supervisora "Enquanto não responderem por escrito, eu não assino. Já disse isso para todo mundo da central, para ninguém saber pelo corredor."
    show co_solicitante neutral at corp_pos(1420, 0.58) behind co_neusa
    co_solicitante "Se precisar de gente para reclamar junto, me chama. Nisso eu tenho prática."
    hide co_solicitante
    with dissolve
    $ cam25_sai()
    return


# Corporativo, semana 6: Kauã, Jorge e a linha inventada. Kauã já está à mesa.
label im_corporativo_s6_explica_a_linha:
    show co_legado neutral at corp_pos(690, 0.60)
    with dissolve
    $ cam25_sai()
    "{i}[NOME_CO_LEGADO] para ao lado da mesa, com a caneca na mão.{/i}"
    co_legado "Menino, a Valéria disse que você entendeu a rotina do fechamento em dez minutos. Eu levei uns três meses."
    menu (tipo="conversa"):
        "Kauã vira a tela para vocês."
        "Ficar para ouvir a explicação":
            pass
        "Deixar os dois com a rotina":
            co_dev "Vai lá. Se eu passar vergonha, prefiro sem plateia."
            hide co_legado
            with dissolve
            return
    show co_dev mesa_neutral at corp_mesa(1215, 225, 0.33)
    $ corp_foco("co_dev", 1.14)
    co_dev "Pedi para a IA explicar linha por linha. São 214 linhas. Ficou muito claro, olha isso!"
    show co_legado thinking at corp_pos(690, 0.60)
    co_legado "Então explica você para mim. Essa aqui, o que ela faz?"
    co_dev "Junta os chamados do dia. Essa pula feriado. E essa busca o prazo na tabela de contratos antigos."
    $ corp_foco("co_legado", 1.14)
    co_legado "Que tabela?"
    show co_dev mesa_thinking at corp_mesa(1215, 225, 0.33)
    "{i}Kauã procura o nome no banco. Procura de novo, sem acento.{/i}"
    co_dev "Não existe. Ela inventou a tabela! E eu ia escrever um teste em cima disso."
    co_dev "Você também ia acreditar nela, [player_name]? Ou só eu?"
    menu (tipo="conversa"):
        "Kauã espera a resposta com a mão no cabelo."
        "Ia. O texto dela é convincente":
            co_dev "Obrigado! 213 linhas certas e uma inventada. Como é que eu ia desconfiar?"
        "Eu teria procurado a tabela antes":
            co_dev "É. São dez segundos no banco. Eu nem pensei nisso."
    co_legado "O resto está certo. O prazo vem de um arquivo que o Osvaldo, que trabalhava comigo e já se aposentou, deixava na rede em 2009. Isso não está escrito em lugar nenhum, então ela não tinha como saber."
    show co_dev mesa_neutral at corp_mesa(1215, 225, 0.33)
    $ corp_foco("co_dev", 1.14)
    co_dev "Vou continuar usando, porque me poupou um dia. Mas cada linha que ela explicar eu confiro no banco. E agora vou escrever o que você falou do arquivo."
    co_legado "Põe o nome do Osvaldo. Ele ia gostar."
    hide co_legado
    with dissolve
    $ cam25_sai()
    return


# Todas as rotas, semana 3, biblioteca: chamada no começo da leitura livre.
label biblioteca_livro_que_nao_existe:
    $ livro_inexistente_visto = True
    "{i}No balcão, uma aluna mostra o celular para o bibliotecário. Ela quer um livro com autor, ano e uma capa azul bem bonita.{/i}"
    menu (tipo="conversa"):
        "Dá para ouvir da mesa mais próxima."
        "Prestar atenção na conversa":
            pass
        "Procurar um livro para ler":
            return
    "Bibliotecário" "Procurei pelo título e pelo autor. O autor existe, mas ele nunca escreveu esse livro."
    "Aluna" "Mas a IA me deu até o número da página. Eu já citei no trabalho."
    "Bibliotecário" "Acontece quase toda semana. Ela junta um nome de verdade com um título que parece de verdade. Do que é o seu trabalho?"
    "Aluna" "Filas em posto de saúde. É para amanhã."
    "Bibliotecário" "Sobre isso a gente tem. Estante quatro, e dois artigos que dá para abrir daqui. Vem, eu te mostro como procurar pelo assunto."
    "{i}Ela passa pela sua mesa e para.{/i}"
    "Aluna" "Você ouviu, né? Isso já aconteceu com você?"
    menu (tipo="conversa"):
        "Ela está um pouco sem graça."
        "Já. Agora eu procuro o título antes de citar":
            "Aluna" "Vou fazer isso hoje mesmo. Tenho mais seis para conferir."
        "Ainda não, mas eu também teria acreditado":
            "Aluna" "Tinha até número de página! Quem inventa número de página?"
    "{i}Ela apaga a citação do trabalho e segue o bibliotecário até as estantes, com o caderno aberto.{/i}"
    return
