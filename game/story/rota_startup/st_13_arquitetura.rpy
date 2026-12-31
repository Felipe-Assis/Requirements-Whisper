# st_13_arquitetura.rpy
# Rota Startup, semana 4, segunda. Causa do duplicado (idempotência),
# modelagem de dados e negociação da importação bancária.
# Fonte: docs/rotas/startup.md, seção st_13_arquitetura.

label st_13_arquitetura:
    $ set_available("st_qualidade", "st_estudante")
    $ set_time(10, 0)

    play music music_office_concentrated_2 fadein 1.0
    scene bg startup_coworking_parede
    $ st_vidro_desenho(1)
    $ cam25_foco(0.24, 0.45, 1.14, t=0)
    with fade

    "{i}Segunda-feira, semana 4. A luz da manhã entra pelas janelas em arco e bate num desenho novo na parede de vidro, feito com caneta azul.{/i}"
    "{i}Otávio está ao lado dele, caneca na mão, com a calma de quem espera a água do café ferver.{/i}"

    show st_techlead neutral at st_lugar("vidro")
    with dissolve
    $ cam25_sai(2.0)
    st_techlead "Bom dia! Puxa uma cadeira, que hoje a gente descobre por que o almoço da Bia aparece duas vezes."

    show st_mobile neutral at st_lugar("perto")
    with dissolve
    st_mobile "Trouxe três celulares de teste e um carregador. Se é pra quebrar o app, que seja aqui e não no ônibus."

    show st_mentora neutral at st_lugar("meio")
    with dissolve
    st_mentora "Eu vim só pra ouvir. Quero entender a causa antes de prometer qualquer coisa pra Bia."
    if st_escrita_concluida:
        "{i}Você mostra à [NOME_ST_MENTORA] a pergunta do mês fechado. Ela manda a pergunta para [NOME_ST_ESTUDANTE]. A resposta chega antes de o café esfriar.{/i}"
        st_mentora "Olha aí! Ela quer que mude o total do mês em que gastou, não o de agora."

    hide st_mentora
    hide st_mobile
    hide st_techlead
    with dissolve

    show expression "images/artifacts/st_diagrama_arquitetura.png" as st_diagrama at artefato_tela
    with dissolve

    st_techlead "Veja bem, começa no celular. O app guarda cada lançamento num banco local, dentro do aparelho mesmo. É por isso que a Bia consegue lançar o bandejão até sem sinal."
    st_techlead "Quando a internet volta, uma fila de sincronização vai mandando os lançamentos pra nuvem, um por um."
    st_techlead "E na nuvem não tem servidor ligado o dia inteiro, não. São funções que acordam quando chega um pedido, fazem o trabalho e voltam a dormir, e a gente só paga pelo que roda."
    st_techlead "Lá no fim do caminho fica o banco relacional, que o provedor cuida pra gente. É ali que mora o total do mês."
    "{i}Você acompanha as setas: celular, fila, funções, banco. Num canto, uma caixa tracejada diz “Instituição parceira (Open Finance)”, ligada por uma linha pontilhada.{/i}"
    st_techlead "Essa caixa pontilhada ainda é só uma possibilidade. Daqui a pouco a gente volta nela."

    hide st_diagrama
    with dissolve

    $ advance_minutes(25)

    show st_techlead serious at st_lugar("vidro")
    show st_mobile thinking at st_lugar("perto")
    with dissolve

    if st_horario_ao_vivo:
        st_techlead "Agora, o bug. Lembra do horário que você me passou na sua segunda semana?"
    else:
        st_techlead "Agora, o bug. Lembra do horário que você me mandou na sua segunda semana?"
    if st_viu_duplicado:
        "{i}Você lembra do túnel, do lanche de R$ 7 e do total que subiu R$ 14 de uma vez.{/i}"
    else:
        "{i}Você lembra das anotações sobre o ônibus e o sinal que some no túnel.{/i}"
    # O túnel, mostrado: o mesmo café com o sinal firme e com a resposta perdida na volta.
    if not renpy.is_skipping():
        st_mobile "Olha. Vou lançar o mesmo café nos dois celulares e cortar a rede só na volta."
        call teste_animado("st_duplicado") from _st13_teste_animado
        show st_techlead serious at st_lugar("vidro")
        show st_mobile thinking at st_lugar("perto")
    # Bancada no notebook (st_fluxo_duplicado.rpy). Skip, autopiloto ou saída
    # sem ver o corte na volta seguem pela narração e pelo menu de sempre.
    $ renpy.dynamic("_st13_bancada")
    $ _st13_bancada = False
    if not renpy.is_skipping():
        st_mobile "Agora escolhe você onde o sinal cai."
        call st_fluxo_bancada("rastro") from _st13_fluxo_rastro
        $ _st13_bancada = (_return == "visto")
    if not _st13_bancada:
        "{i}Davi corta a rede na volta, igual no túnel: o banco recebe o café, a resposta se perde, o app reenvia e o banco recebe o café outra vez. O total salta de R$ 5 para R$ 10.{/i}"
    $ cam25_foco(0.40, 0.34, 1.12, t=2.2)
    st_techlead "Fui olhar o registro daquele minuto e tinha dois pedidos iguais, com poucos segundos de diferença. O mesmo valor, a mesma descrição, o mesmo celular."
    st_techlead "É isso aqui. O app enviou, a resposta se perdeu no caminho, e ele não tem como saber se o servidor recebeu. Na dúvida, manda de novo."
    st_techlead "Só que o servidor acha que cada envio é um gasto novo. É como pedir uma pizza, a ligação cair e você ligar de novo: se a pizzaria não perguntar o número do pedido, chegam duas."
    $ cam25_foco(0.76, 0.34, 1.10, t=1.6)
    st_mobile "E a Bia paga as duas! Pelo menos na tela."
    $ cam25_sai(1.0)
    if _st13_bancada:
        st_techlead "Então me diz: como você evitaria o gasto duplicado? Mas testa antes de me responder."
    else:
        st_techlead "Então me diz: como você evitaria o gasto duplicado?"
    call pista_lembrar("st_p_tunel") from _pl_st13_idempotencia

    if _st13_bancada and not renpy.is_skipping():
        call st_fluxo_bancada("correcao") from _st13_fluxo_correcao
        $ _st13_bancada = (_return == "id")
    else:
        $ _st13_bancada = False

    if not _st13_bancada:
        menu (tipo="trabalho", questao="st_d13_idempotencia"):
            "Como evitar o gasto duplicado?"

            "Bloquear lançamentos quando o celular estiver sem internet.":
                $ st_decidir("st_d13_idempotencia", False)
                show st_mobile serious at st_lugar("perto")
                st_mobile "Mas a Bia lança no ônibus e no bandejão, que é bem onde o sinal some. Se não der pra salvar, ela esquece o gasto, e o total fica errado pra menos."
                st_techlead "A gente ia trocar um total alto demais por um baixo demais. Pensa no número do pedido da pizza."
                menu (tipo="trabalho", questao="st_d13_idempotencia"):
                    "Faço cada lançamento ter uma identidade própria desde o celular." (ajuda=True, orientacao=_("Uma identidade criada no celular permite reconhecer o mesmo lançamento quando o envio se repete. Assim a sincronização pode evitar duplicatas mesmo após perda de sinal ou nova tentativa.")):
                        st_techlead "Isso! Agora, quando o pedido chega repetido, o servidor reconhece."

            "O celular cria um id único por gasto já no lançamento e o servidor ignora reenvios com esse id." (ajuda=True, orientacao=_("Uma identidade criada no celular permite reconhecer o mesmo lançamento quando o envio se repete. Assim a sincronização pode evitar duplicatas mesmo após perda de sinal ou nova tentativa.")):
                $ st_decidir("st_d13_idempotencia", True)
                show st_techlead neutral at st_lugar("vidro")
                st_techlead "Isso tem nome, é idempotência. Pode repetir à vontade, que o resultado é o mesmo."

            "O servidor apaga gastos com o mesmo valor e a mesma data.":
                $ st_decidir("st_d13_idempotencia", False)
                show st_techlead thinking at st_lugar("vidro")
                st_techlead "E os dois cafés de R$ 5 que a Bia toma no mesmo dia? Viram um só, e o total erra pro outro lado."
                st_mobile "É, valor e data não dizem quem é quem. Tem que ser alguma coisa que só aquele lançamento tenha."
                menu (tipo="trabalho", questao="st_d13_idempotencia"):
                    "Faço cada lançamento ter uma identidade própria desde o celular." (ajuda=True, orientacao=_("Uma identidade criada no celular permite reconhecer o mesmo lançamento quando o envio se repete. Assim a sincronização pode evitar duplicatas mesmo após perda de sinal ou nova tentativa.")):
                        st_techlead "Isso! Agora, quando o pedido chega repetido, o servidor reconhece."

    show st_techlead neutral at st_lugar("vidro")
    show st_mobile neutral at st_lugar("perto")
    st_techlead "O id nasce no celular, antes do primeiro envio. Se o mesmo pedido chegar três vezes, o servidor vê que já conhece aquele id e devolve a mesma resposta, sem criar gasto novo."
    if _st13_bancada or not st_d13_idempotencia:
        st_techlead "Isso tem nome, é idempotência. Você pode repetir o pedido quantas vezes quiser, o resultado é o mesmo."
    st_mobile "Tipo o número do pedido da pizza! Fechou, eu monto isso na fila."

    $ advance_minutes(40)

    $ st_vidro_desenho(2)
    with dissolve
    $ cam25_foco(0.28, 0.45, 1.10, t=2.0)
    "{i}Otávio apaga metade do quadro e desenha quatro caixas. Em cima de cada uma, um nome: Estudante, Gasto, Categoria, Consentimento.{/i}"
    show st_techlead thinking at st_lugar("vidro")
    st_techlead "Agora, os dados. Cada Gasto leva o id que nasce no celular, o valor, a data e a categoria. E a gente guarda também a origem, se foi manual ou do banco, e quando ele foi criado e excluído."
    $ cam25_sai()
    st_techlead "Antes de seguir, uma pergunta que parece boba: como é que a gente guarda o valor?"

    menu (tipo="trabalho", questao="st_d13_valor"):
        "Como guardar o valor do gasto?"

        "Texto, do jeito que aparece na tela: “R$ 20,00”.":
            $ st_decidir("st_d13_valor", False)
            show st_mobile serious at st_lugar("perto")
            st_mobile "Aí, pra somar o total, eu tenho que converter tudo de volta. E na hora de ordenar, R$ 100 aparece antes de R$ 20, porque o texto compara letra por letra."
            menu (tipo="trabalho", questao="st_d13_valor"):
                "Guardo em centavos inteiros e formato só na tela." (ajuda=True, orientacao=_("Guardar centavos inteiros evita diferenças de arredondamento ao somar e subtrair valores monetários. A formatação da moeda fica na tela, separada do cálculo do total.")):
                    st_techlead "Isso. O banco guarda só o número, e quem põe o “R$” é a tela."

        "Número de ponto flutuante (float), que já aceita os centavos.":
            $ st_decidir("st_d13_valor", False)
            st_techlead "Soma 0,10 com 0,20 em float pra você ver. Dá 0,30000000000000004."
            st_techlead "Num lançamento só, ninguém percebe. Só que a sobra vai juntando, e uma hora o arredondamento pode cair pro lado errado. E é justo do total errado que a Bia reclama."
            menu (tipo="trabalho", questao="st_d13_valor"):
                "Guardo em centavos inteiros e formato só na tela." (ajuda=True, orientacao=_("Guardar centavos inteiros evita diferenças de arredondamento ao somar e subtrair valores monetários. A formatação da moeda fica na tela, separada do cálculo do total.")):
                    st_techlead "Isso. Com número inteiro não sobra nada na conta."

        "Número inteiro em centavos: R$ 20,00 vira 2000." (ajuda=True, orientacao=_("Guardar centavos inteiros evita diferenças de arredondamento ao somar e subtrair valores monetários. A formatação da moeda fica na tela, separada do cálculo do total.")):
            $ st_decidir("st_d13_valor", True)
            show st_techlead neutral at st_lugar("vidro")
            st_techlead "Exato! Guardar dinheiro em float é que nem medir farinha com régua, sempre sobra um pouquinho. Em centavos é tudo número inteiro, e a conta fecha."
            st_mobile "E a vírgula só aparece na tela. Fechou."

    show st_techlead serious at st_lugar("vidro")
    st_techlead "Faltam dois detalhes. O “Excluído em” guarda a data em que a Bia apagou o gasto. Assim, se um envio atrasado chegar depois, o servidor não ressuscita o almoço."
    st_techlead "E depois de um prazo combinado a gente apaga de vez. Foi o que a Tainá e eu decidimos pro RF08 depois da inspeção, pra não guardar nada pra sempre."
    st_techlead "O outro é o Consentimento: qual é a instituição, o que a pessoa autorizou, até quando vale e quando ela revogou. Só vai existir se um dia tiver importação."
    st_mobile "Mas precisa desse cuidado todo? A lei nem põe dado financeiro na lista de dado sensível."
    st_techlead "Não põe, não. Mas, se vaza, dá pra ver quanto a pessoa ganha, onde ela come e quando atrasa o aluguel. É dado pessoal e é sério, então guarda só o necessário."
    st_techlead "Se a gente nem precisa de um dado, pra que correr o risco de guardar e depois ele vazar?"

    hide st_techlead
    hide st_mobile
    with dissolve

    "{i}A manhã termina com o quadro cheio de setas e uma pilha de post-its sobre a mesa. Davi já abriu o projeto da fila de sincronização.{/i}"

    call joice_cel_st_s4 from _jc_gancho_st_s4
    # Tarde: o pedido do Vinícius e a negociação.
    $ set_time(14, 30)
    scene bg startup_coworking_manha
    with fade

    "{i}Depois do almoço, a porta da escada bate. Vinícius entra com o celular ainda na orelha, encerra a ligação e abre os braços.{/i}"

    # Ele vem do fundo da sala até a gente, de braços abertos.
    show st_ceo neutral at st_anda("longe", "corredor")
    with dissolve
    st_ceo "Time! Acabei de sair da reunião com o fundo, e eles amaram a história da Bia!"
    $ cam25_foco(0.32, 0.34, 1.14, t=1.8, desfoque=3.0)
    st_ceo "Só que perguntaram da importação bancária. Tá todo mundo falando de Open Finance! Quero isso na 1.0. Imagina a Bia sem precisar lançar nada!"

    # A conversa se junta na mesa.
    hide st_ceo
    with dissolve
    $ cam25_corta()
    scene bg startup_coworking_chegada
    show st_mentora thinking at st_lugar("entre")
    show st_mobile sentado at st_lugar("lado")
    show st_ceo mesa at st_lugar("apoio")
    with corte_de_plano

    st_mobile "Pô, Vinícius, deixa eu te mostrar o que tem dentro desse pedido."
    st_mobile "Precisa fechar parceria com uma instituição autorizada e fazer uma tela de consentimento, com prazo e com jeito de revogar. E ainda tratar falha: banco fora do ar, consentimento vencido, gasto que chega repetido do banco."
    st_mobile "Se isso entra agora, a exclusão segura e a correção do duplicado vão pra depois do semestre. Não cabe tudo em quatro semanas com o mesmo time."
    $ cam25_foco(0.76, 0.34, 1.10, t=1.8)
    st_ceo "Tá, mas sem novidade eu chego no demo day com o quê?"
    $ cam25_foco(0.54, 0.34, 1.10, t=2.0)
    st_mentora "Você tava na entrevista com os dois. Como a gente conduz isso?"

    $ cam25_sai(1.0)
    jump st_13_negociacao

label st_13_negociacao:
    menu (tipo="negociacao", questao="st_d13_acordo"):
        "Como você conduz o pedido do Vinícius?"

        "Incluir a importação e manter o prazo, sem falar de capacidade.":
            $ st_acordo_ruins += 1
            show st_mobile sentado at st_lugar("lado")
            st_mobile "Pra caber, eu tenho que cortar o teste do cancelamento e a correção do duplicado. E a Bia continua vendo o almoço duas vezes."
            show st_ceo thinking at st_lugar("ponta")
            st_ceo "Então eu ia mostrar uma novidade em cima de um total errado? Não, assim eu não quero."
            show st_mentora serious at st_lugar("entre")
            st_mentora "Tenta de novo. Fala pra ele o que vai atrasar e acha um caminho que proteja o que a Bia pediu."
            jump st_13_negociacao

        "Recusar o pedido, porque a especificação já está fechada.":
            $ st_acordo_ruins += 1
            show st_ceo thinking at st_lugar("ponta")
            st_ceo "Ué, o documento virou contrato com o universo agora? Não dá mais nem pra conversar? O pessoal do fundo vai perguntar de novo!"
            show st_mentora serious at st_lugar("entre")
            st_mentora "Mas a necessidade continua aí, gente. Tem seis avaliações pedindo pra digitar menos. O que a gente precisa decidir é quando investigar."
            jump st_13_negociacao

        "Propor “base primeiro”: exclusão segura e duplicado na 1.0. A importação vira investigação." (ajuda=True, orientacao=_("Base primeiro preserva a exclusão segura e a correção do duplicado na entrega. A importação fica como investigação e protótipo de consentimento; o custo é adiar o recurso sem prometer integração pronta.")):
            "{i}Acordo proposto: entregar na 1.0 a exclusão segura e a correção do duplicado. A importação vira investigação: no demo day, mostramos o protótipo do consentimento como próximo passo, sem dados reais e sem data prometida.{/i}"
            show st_ceo thinking at st_lugar("ponta")
            st_ceo "Um protótipo do consentimento... Investidor gosta de ver que a gente sabe qual é o próximo passo. E eu não prometo uma data que depois não dá pra cumprir."
            show st_mobile sentado at st_lugar("lado")
            st_mobile "E eu entrego a base sem cortar teste."
            menu (tipo="negociacao"):
                "Rever o acordo antes de confirmar.":
                    jump st_13_negociacao
                "Confirmar o acordo com Vinícius, Davi e Tainá.":
                    $ st_confirmar_acordo("base_primeiro")

        "Propor “investigar agora”: Otávio estuda a parceria por uma semana e a data da 1.0 é renegociada." (ajuda=True, orientacao=_("Investigar a parceria agora reduz a incerteza da importação. O custo é renegociar a data da entrega, preservando a exclusão segura, o caso limite e a correção do duplicado, sem prometer tudo no mesmo prazo.")):
            "{i}Acordo proposto: Otávio investiga a parceria por uma semana agora; a data da 1.0 é renegociada, preservando a exclusão segura, o caso limite e a correção do duplicado. Se não couber antes do semestre, a importação fica para depois.{/i}"
            show st_mobile sentado at st_lugar("lado")
            st_mobile "Em uma semana dá pra saber se o parceiro existe e quanto custa. Construir, não dá, mas a base fica protegida."
            show st_ceo thinking at st_lugar("ponta")
            st_ceo "A data nova eu converso com o fundo, desde que a gente chegue no semestre com o total certo."
            menu (tipo="negociacao"):
                "Rever o acordo antes de confirmar.":
                    jump st_13_negociacao
                "Confirmar o acordo com Vinícius, Davi e Tainá.":
                    $ st_confirmar_acordo("investigar_agora")

    $ advance_minutes(35)

    show st_mentora neutral at st_lugar("entre")
    show st_mobile sentado at st_lugar("lado")
    show st_ceo neutral at st_lugar("ponta")
    with None

    st_mentora "Fechado! Vou escrever no documento quem pediu, o que a gente combinou e por quê, que daqui a um mês ninguém mais lembra dessa conversa."
    if st_acordo_opcao == "base_primeiro":
        st_ceo "Então no demo day eu mostro a Bia confiando no total, e o consentimento como próximo passo. Gostei! Dá pra contar essa história."
    else:
        st_ceo "Então o Otávio me traz uma resposta em uma semana, e eu ajusto a conversa com o fundo. Combinado."
    st_ceo "E, se eu pedir coisa demais de novo, me mostra o que vai atrasar, que nem hoje. Eu escuto."

    $ registrar("st_reg_mudanca")

    hide st_ceo
    with dissolve
    "{i}Vinícius já sai atendendo outra ligação. Tainá cola um post-it com o acordo no quadro, ao lado do cartão “Importação bancária (investigar)”.{/i}"

    hide st_mentora
    hide st_mobile
    with dissolve

    $ set_time(17, 40)
    scene bg startup_coworking_mesa_tarde
    "{i}O fim da tarde chega devagar. Otávio volta de uma call e se senta na ponta da mesa, ao lado de Davi.{/i}"

    show st_techlead sentado at st_lugar("sentada")
    show st_mobile sentado at st_lugar("lado")
    with dissolve

    menu (tipo="conversa"):
        "Antes de ir embora, você..."

        "Agradeço ao Otávio pela paciência em reproduzir o bug.":
            $ add_friendship_point("st_techlead", 1)
            st_techlead "Eu que agradeço, você anotou o horário! Sem isso eu tava procurando até agora."
            st_techlead "Já te contaram do internet banking por SMS que eu ajudei a fazer em 2004? A mensagem chegava duas vezes, e o saldo também."
            st_techlead "A versão certa da história é a seguinte: a gente apanhou três meses, até que cada SMS ganhou um número. Se chegasse de novo, o sistema respondia “já feito”. Igual ao que a gente desenhou hoje de manhã."

        "Pergunto ao Davi como ele vai montar a fila de sincronização.":
            $ add_friendship_point("st_mobile", 1)
            show st_mobile sentado at st_lugar("lado")
            st_mobile "Cada lançamento entra na fila com o id dele, e o app tenta enviar. Se falhar, ele vai esperando um pouco mais a cada tentativa."
            st_mobile "E só sai da fila quando o servidor confirma. Amanhã a gente pareia nisso, bora?"

        "Vou direto registrar a decisão no documento.":
            show st_mentora neutral at st_lugar("atras")
            with dissolve
            st_mentora "Já tá registrando? Daqui a seis meses isso vai valer ouro."
            hide st_mentora

    $ st_checar_conquistas()
    $ set_time(17, 50)

    hide st_techlead
    hide st_mobile
    with dissolve

    scene bg startup_coworking_parede_tarde
    $ st_vidro_desenho(1)
    with corte_de_plano
    $ cam25_foco(0.24, 0.45, 1.12, t=3.0)
    "{i}Você guarda o notebook na mochila. No quadro, o desenho de Otávio continua lá: celular, fila, funções, banco. E, agora, um número para cada pedido.{/i}"
    $ cam25_sai()

    return


# C07 da semana 4: por que o café vira dois. Só mostra; a resposta é a pergunta que o Otávio faz em seguida.
init 1 python:
    _st_cafe = lambda id: {"id": id, "nome": _("Café · da esquina"), "valor": 500, "icone": "cafe"}
    TESTES_ANIMADOS["st_duplicado"] = {
        "rota": "startup", "titulo": _("Um café no túnel"), "lugar": _("Sala de reuniões"),
        "sala": ("st_mobile", "st_techlead"), "app": "gastos",
        "lados": (("firme", _("Sinal firme")), ("tunel", _("Sinal cai na volta"))),
        "palpite": ("st_mobile", _("O pedido vai chegar nos dois. A resposta só volta em um. Quanto vai dar o total no túnel?"),
            [_("R$ 0, o café se perde"), _("R$ 5, um café"), _("R$ 10, dois cafés")]),
        "quadros": [
            {"t": _("Antes do café"), "a": {"linhas": []}, "b": {"linhas": []}, "fala": ("st_mobile", _("Lista vazia nos dois. Vou lançar um café de cinco."))},
            {"t": _("Lançar o café"), "a": {"linhas": [_st_cafe("CF-01")]}, "b": {"linhas": [_st_cafe("CF-01")]},
                "ea": (True, _("Guardado e confirmado")), "eb": (None, _("Guardado, sem resposta")),
                "fala": ("st_techlead", _("O servidor guardou os dois. Só que o da direita não ficou sabendo."))},
            {"t": _("O app tenta de novo"), "b": {"linhas": [_st_cafe("CF-01"), _st_cafe("CF-02")]},
                "ea": (True, _("Um café, R$ 5")), "eb": (False, _("Dois cafés, R$ 10")),
                "fala": ("st_mobile", _("Pra ele, não chegou. Aí ele manda outra vez, e o servidor guarda outra vez."))}],
    }
