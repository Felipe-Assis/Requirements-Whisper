# st_16b_duas_noites.rpy
# "Programei em duas noites". Semana 6, sexta-feira, 14h, no fim da st_16. É depois da visita de
# Joice, às 10h da mesma sexta (joice_projeto_startup).
# Vinícius fez um app com IA sem ler o código. A ideia é boa; o que faltou foi alguém conferir.
# Lorena não está no escritório. As decisões entram no resumo final, sem tocar nos oito registros
# nem no desfecho, e nenhuma cena depois desta depende dela.

default st_vc_ok_lista = False
default st_vc_ok_codigo = False

label st_16b_duas_noites:
    $ set_available("st_mentora", "st_qualidade", "st_estudante")
    $ cena_dia("sexta")
    $ set_time(14, 0)

    $ cam25_corta()
    scene bg startup_coworking_manha
    with fade
    "{i}Sexta-feira, duas da tarde. A cadeira da Lorena está vazia: ela foi para a universidade, fazer com estudantes do primeiro ano o teste da tarde.{/i}"
    show st_ceo notebook at st_lugar("corredor")
    with dissolve
    $ cam25_foco(0.34, 0.34, 1.10, t=2.2)
    st_ceo "Boa tarde, pessoal! Para tudo rapidinho, que eu preciso mostrar uma coisa. Eu programei!"
    $ cam25_corta()

    scene bg startup_coworking_janela
    show st_techlead neutral at st_lugar("atras")
    show st_mobile sentado at st_lugar("digitando")
    with corte_de_plano
    $ cam25_foco(0.60, 0.34, 1.12, t=2.0)
    "{i}Otávio põe a caneca na mesa, bem devagar.{/i}"
    st_techlead "Você programou."
    $ cam25_sai()

    hide st_techlead
    hide st_mobile
    $ cg_mostrar("u6")
    st_ceo "Duas noites, meu! Eu descrevia, a IA escrevia, e eu testava. O nome é \"Caiu?\", e ele avisa quando a bolsa cai na conta."
    st_ceo "Quando eu era bolsista, eu abria o aplicativo do banco umas dez vezes por dia, e ninguém me avisava nada. E sabe o que eu descobri conversando com o pessoal? Que a bolsa atrasa direto!"
    st_mobile "Pô, isso eu não sabia. A gente nunca perguntou."
    st_techlead "Nem eu. E você testou como?"
    st_ceo "Cliquei em tudo, em dois celulares! Só não li o código. Isso tem até nome, é vibe coding."
    st_techlead "Veja bem, dois celulares já é um bom começo. Os dois eram seus?"
    $ cg_retirar(animar=False)

    show st_mobile sentado at st_lugar("digitando")
    show st_ceo notebook at st_lugar("atras")
    with dissolve
    st_ceo "E você, com a sua bolsa do estágio, ia usar?"
    menu (tipo="conversa"):
        "Vinícius vira a tela para você."
        "Ia, sim. Eu também ficaria abrindo o banco toda hora":
            st_ceo "Tá vendo, pessoal? Não era só eu, meu!"
        "Antes eu ia querer saber o que ele faz com o meu telefone":
            st_ceo "Ele guarda pra mandar o aviso. Eu acho que é só isso... Boa pergunta, eu não fui olhar."
    $ cam25_foco(0.42, 0.36, 1.12, t=1.8)
    $ rw_audio_direct("problema")
    st_mobile "Eu gostei, já até me inscrevi. Só que... Vinícius, eu tô vendo o telefone da Bia."
    st_ceo "Como assim, vendo?"
    st_mobile "Aqui, ó. O dela e o de todo mundo. É só apertar em \"Quem se inscreveu\"."
    show st_ceo notebook_serio at st_lugar("atras")
    $ cam25_foco(0.62, 0.34, 1.14, t=1.8)
    st_ceo "Eu abri nos dois celulares e vi só o que já conhecia. Pensei que a lista que eu tava vendo era só minha."
    show st_techlead thinking at st_lugar("bancada")
    with dissolve
    st_techlead "Me empresta? Eu nem me inscrevi, só abri o link que você mandou, e a lista apareceu inteira."
    $ cam25_sai()
    st_mobile "Eu uso IA todo dia. Ontem mesmo ela escreveu uma tela pra mim: eu li, achei um erro na soma, arrumei e aceitei o resto. E na minha lista de teste só tem jogador de futebol."
    hide st_mobile
    with corte_de_plano
    "{i}Vinícius olha o número no alto da tela. São duzentos e doze inscritos.{/i}"
    $ cam25_foco(0.62, 0.34, 1.24, t=2.0)
    call pausa_de_conversa("sala") from _st_16b_pausa
    st_ceo "Essas pessoas confiaram em mim. Eu pedi o telefone, e elas me deram."
    $ cam25_sai()

    call st_16b_lista from _st_16b_lista

    # Minijogo opcional: a cópia de teste, com nomes inventados.
    $ rw_audio_direct("recuperacao")
    $ set_time(14, 20)
    show st_mobile sentado at st_lugar("digitando")
    with dissolve
    st_mobile "O app de verdade já saiu do ar, e eu fiz uma cópia só com nome inventado. Quer achar o que deu errado?"
    call minijogo("celular") from _st_16b_celular
    if _return == "equipe":
        call st_16b_teste_contado from _st_16b_teste_contado

    call st_16b_codigo from _st_16b_codigo
    call st_16b_fim from _st_16b_fim
    return


# Decisão 1: a lista está aberta agora.
label st_16b_lista:
    menu (tipo="trabalho", questao="st_vc_ok_lista"):
        st_techlead "A lista tá aberta pra quem tiver o link. O que você faria agora?"
        "Pôr uma senha na página, manter o aviso no ar e revisar com calma na segunda.":
            $ decisao("st_vc_ok_lista", False)
            "{i}A IA põe a senha em um minuto. A página inicial agora pede senha.{/i}"
            show st_mobile digitando at st_lugar("digitando")
            with dissolve
            $ cam25_foco(0.42, 0.36, 1.14, t=1.8)
            st_mobile "Botei o endereço da lista direto no navegador, e ela abriu. E até segunda são três dias."
            $ cam25_sai()
        "Apagar a lista agora e pedir que as pessoas se inscrevam de novo depois.":
            $ decisao("st_vc_ok_lista", False)
            show st_ceo notebook_serio at st_lugar("atras")
            with dissolve
            $ cam25_foco(0.62, 0.34, 1.14, t=1.8)
            st_ceo "Mas, se eu apagar, como é que eu aviso essas pessoas? O contato delas só tá ali."
            st_techlead "E, se alguém copiou a lista ontem, apagar a nossa não adianta nada."
            $ cam25_sai()
        "Tirar do ar, ver na hospedagem quem abriu a lista e chamar a Tainá." (ajuda=True, orientacao=_("Primeiro, a lista para de ficar exposta. Depois é preciso saber o que aconteceu enquanto ela esteve aberta, sem apagar o que ajuda a descobrir. E quem decide sobre os dados das pessoas precisa estar na conversa.")):
            $ st_vc_ok_lista = True
            $ decisao("st_vc_ok_lista", True)

    if not st_vc_ok_lista:
        show st_techlead neutral at st_lugar("bancada")
        with dissolve
        st_techlead "Já passei por isso com uma planilha. Primeiro eu vi como cortar o acesso. Depois fui ver o que guardar pra entender o que tinha acontecido e quem eu precisava avisar."
        menu (tipo="trabalho", questao="st_vc_ok_lista"):
            "O que você responde a Otávio?"
            "Tirar o app do ar, guardar a lista fechada, olhar os acessos na hospedagem e chamar a Tainá." (ajuda=True, orientacao=_("Primeiro, a lista para de ficar exposta. Depois é preciso saber o que aconteceu enquanto ela esteve aberta, sem apagar o que ajuda a descobrir. E quem decide sobre os dados das pessoas precisa estar na conversa.")):
                $ st_vc_ok_lista = True

    show st_mobile digitando at st_lugar("digitando")
    show st_techlead neutral at st_lugar("bancada")
    "{i}Davi tira o app do ar. No lugar fica um recado curto: \"Voltamos quando estiver pronto. Dúvidas, fale com o Vinícius\", com o telefone dele.{/i}"
    st_techlead "O app não guardou quem abriu a lista, mas a hospedagem guarda. Traz a cadeira, Vinícius, que eu olho com você."
    st_ceo "Eu já escrevi pra Tainá. Contei tudo, até a parte ruim."
    return


label st_16b_teste_contado:
    $ cam25_corta()
    scene bg startup_coworking_janela
    show st_mobile sentado at st_lugar("digitando")
    show st_techlead thinking at st_lugar("atras")
    with corte_de_plano
    $ cam25_foco(0.42, 0.36, 1.12, t=2.0)
    st_mobile "Na cópia, quando o Vinícius apertava os botões, dava tudo certo. Aí eu apertei e vi o telefone dos outros! E ainda consegui mudar um."
    st_techlead "Pôr senha na entrada não resolveu, porque a lista abria por fora. E, quando a gente trancou a lista inteira, parou o aviso da bolsa."
    st_mobile "No fim, cada nome ganhou uma regra, e cada pessoa só abre o dela. E a gente testou tudo de novo, os três."
    $ cam25_sai()
    return


# Decisão 2: o que fazer com o código.
label st_16b_codigo:
    $ set_time(14, 50)
    $ cam25_corta()
    scene bg startup_coworking_janela
    show st_mobile sentado at st_lugar("digitando")
    show st_ceo notebook_serio at st_lugar("atras")
    show st_techlead neutral at st_lugar("bancada")
    with passa_o_tempo
    $ cam25_foco(0.60, 0.34, 1.10, t=2.4)
    st_ceo "Tá, a lista já fechou. E o resto? Foram duas noites... Dá pra aproveitar alguma coisa?"
    $ cam25_sai()

    menu (tipo="trabalho", questao="st_vc_ok_codigo"):
        st_ceo "E você, o que guardaria do \"Caiu?\"?"
        "A ideia. O aviso entra na lista de pedidos e é refeito com teste e com alguém que leia o código." (ajuda=True, orientacao=_("O protótipo já mostrou que o problema existe. Para ir ao ar com dado de verdade, alguém precisa entender o código, testar e responder por ele. Pode ser com ajuda de IA.")):
            $ st_vc_ok_codigo = True
            $ decisao("st_vc_ok_codigo", True)
        "O código. Vai para o GranaGo, e vocês revisam só a parte dos telefones.":
            $ decisao("st_vc_ok_codigo", False)
            show st_mobile digitando at st_lugar("digitando")
            $ cam25_foco(0.42, 0.36, 1.14, t=1.8)
            st_mobile "Fui procurar onde ele usa o telefone. São nove lugares, e em três eu não sei dizer por quê. Mexi em um, e o aviso da bolsa parou."
            $ cam25_sai()
        "Nada. E fica combinado que só quem programa usa IA para criar app.":
            $ decisao("st_vc_ok_codigo", False)
            $ cam25_foco(0.80, 0.34, 1.12, t=1.8)
            st_techlead "Quem descobriu que a bolsa atrasa foi ele, não a gente. E eu conheço programador que publica sem ler. Com essa regra aí, ele passava."
            $ cam25_sai()

    if not st_vc_ok_codigo:
        show st_mobile sentado at st_lugar("digitando")
        st_mobile "Pensa na tela que a IA fez pra mim ontem. Por que aquela eu pude usar?"
        menu (tipo="trabalho", questao="st_vc_ok_codigo"):
            "O que você responde a Davi?"
            "Alguém leu, testou e responde pelo código. O aviso da bolsa pode ser refeito assim, mais para a frente." (ajuda=True, orientacao=_("O protótipo já mostrou que o problema existe. Para ir ao ar com dado de verdade, alguém precisa entender o código, testar e responder por ele. Pode ser com ajuda de IA.")):
                $ st_vc_ok_codigo = True

    show st_mobile sentado at st_lugar("digitando")
    $ cam25_foco(0.80, 0.34, 1.12, t=2.0)
    st_techlead "Em duas noites você descobriu uma coisa que a gente ia levar um mês pra descobrir. Pra isso o protótipo serviu, e muito bem."
    $ cam25_foco(0.62, 0.34, 1.12, t=2.0)
    st_ceo "Eu queria que servisse pra mais coisa. Mas eu não sei explicar o que tem ali dentro e, se quebrar, eu não sei consertar."
    st_mobile "Eu refaço com você, uma hora por semana, depois do lançamento. Você descreve, a IA escreve, e a gente lê junto."
    $ cam25_sai()
    return


label st_16b_fim:
    $ set_time(15, 50)
    $ cam25_corta()
    scene bg startup_coworking_manha
    show st_mentora neutral at st_lugar("meio")
    show st_ceo thinking at st_lugar("passagem")
    with passa_o_tempo
    $ cam25_foco(0.40, 0.34, 1.10, t=2.2)
    st_mentora "Li a sua mensagem no caminho. A gente escreve pras 212 pessoas até as seis."
    st_mentora "E conta também o que ainda falta descobrir. O Otávio tá olhando os acessos."
    call st_aviso_escreve from _st_16b_aviso
    show st_ceo neutral at st_lugar("passagem")
    $ cam25_foco(0.52, 0.34, 1.12, t=2.0)
    st_ceo "Eu assino. Fui eu que pedi o telefone delas."
    $ im_registrar_extra("st_extra_prototipo")
    st_mentora "E o aviso da bolsa eu ponho na lista de pedidos. Na 1.0 não entra, mas uma hora alguém ia pedir isso."
    $ cam25_sai()
    "{i}Na lista de pedidos, você lê: \"Aviso da bolsa. 212 inscrições no protótipo\".{/i}"
    $ st_aviso_enviado = True
    "{i}Antes das seis, a mensagem sai para as 212 pessoas. O resto da sexta é só responder.{/i}"
    hide st_mentora
    hide st_ceo
    with dissolve
    call mensagem_recebida_entrada("st_techlead") from _st_16b_acessos
    show st_techlead portrait at retrato_remoto
    with dissolve
    st_techlead "(mensagem) Onze acessos. Nove são nossos."
    hide st_techlead
    with dissolve
    return
