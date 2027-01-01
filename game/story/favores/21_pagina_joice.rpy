# "Uma página para os desenhos": Joice mostra o que desenha, e a lojinha cresce de bilhete a robô.
# São sete encontros. Os jogos ficam em scripts/mechanics/pagina_joice.rpy e atelie_tela.rpy.
# Quem sai de um jogo antes do fim pode continuar ali mesmo ou seguir a conversa.
label favor_historia_pagina_joice(etapa="preparar"):
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    call favor_historia_pagina_joice_cena(etapa) from _favor_historia_pagina_joice_cena
    $ fh_cena_ok = _return
    $ cam25_sai(0)
    $ favor_cena_restaurar(fh_cena_antes)
    return fh_cena_ok

label favor_historia_pagina_joice_cena(etapa="preparar"):
    $ set_available("all")
    if etapa == "preparar":
        call pagina_joice_sombra from _pagina_joice_sombra
    elif etapa == "catalogo":
        call pagina_joice_olhos from _pagina_joice_olhos
    elif etapa == "cor":
        call pagina_joice_cor from _pagina_joice_cor
    elif etapa == "bilhetes":
        call pagina_joice_bilhetes from _pagina_joice_bilhetes
    elif etapa == "painel":
        call pagina_joice_painel from _pagina_joice_painel
    elif etapa == "robo":
        call pagina_joice_robo from _pagina_joice_robo
    else:
        call pagina_joice_tulipas from _pagina_joice_tulipas
    return _return

# Abre um jogo do favor. Sair antes do fim não trava a história: Joice termina a parte dela.
# O jogo vem de pagina_jogo, não de parâmetro: um save feito no ateliê recomeça este label sem os argumentos.
label pagina_joice_jogo:
    $ renpy.dynamic("pj_fim")
    label .abre:
        window hide
        $ pj_fim = renpy.call_screen(pagina_jogo[0])
        window auto
        if not pj_fim:
            menu (tipo="conversa"):
                "Tentar de novo com ela":
                    jump .abre
                "Deixar que ela termine":
                    joice "Pode deixar, eu termino essa parte. Você já me ajudou bastante."
        $ favor_escolher("pagina_joice", pagina_jogo[1], "feito" if pj_fim else "ela")
    return pj_fim

# A página, aberta de qualquer lugar; o ateliê volta por ela.
label pagina_joice_abrir:
    window hide
    while True:
        call screen pagina_joice
        if _return != "atelie":
            window auto
            return
        call screen atelie_tela


label pagina_joice_sombra:
    $ campus_corte("quadro")
    show joice notebook_neutral at g1_vem(620, 0.46, 960, 0.70)
    with corte_de_plano
    "{i}Na sala de estudo do campus, [NOME_JOICE] chega com o notebook aberto no braço. Na tela, a mesma folha aparece em sete fotos seguidas.{/i}"
    joice "Olha a minha situação! Eu desenho faz anos, e tá tudo guardado em caderno. Quem quer ver tem que me encontrar."
    $ cam25_foco(0.48, 0.22, z=1.16, t=2.4)
    joice "Aí resolvi fazer uma página. Só que toda foto sai torta, amarela ou com a minha sombra no meio. Já tirei sete dessa aqui."
    joice "Você me ajuda? Hoje é só a foto. O resto a gente vê com calma, um pouco por semana."
    call favor_historia_convite("pagina_joice") from _pagina_joice_convite
    if not _return:
        joice "Tudo bem. Eles continuam no caderno. Quando você puder, a gente vê."
        return False

    $ campus_corte("mesa")
    show joice mesa_neutral at campus_enquadramento()
    with corte_de_plano
    $ cam25_foco(0.50, 0.32, z=1.08, t=2.4)
    joice "Trouxe três folhas e uma luminária. Se a luz vier do lugar certo, acho que a minha sombra sai daí."
    $ pagina_jogo = ("pagina_sombra", "fotos")
    call pagina_joice_jogo from _pagina_joice_jogo_sombra
    show joice mesa_positive at campus_enquadramento()
    joice "Olha só, ficou igual ao papel! E a gente nem abriu programa nenhum."
    joice "E você? Tem alguma coisa que você fez e nunca mostrou pra ninguém?"
    menu (tipo="conversa"):
        "Tenho, está guardada até hoje":
            $ favor_escolher("pagina_joice", "guardado", "guarda")
            joice "Então você sabe como é. Um dia eu quero ver, hein? Sem pressa."
        "Eu mostro tudo, até o que ficou ruim":
            $ favor_escolher("pagina_joice", "guardado", "mostra")
            joice "Queria ter essa coragem. Se eu travar com a página, você me empurra?"
        "Eu nunca parei para fazer nada assim":
            $ favor_escolher("pagina_joice", "guardado", "nunca")
            joice "Nunca é muito tempo! Lá em casa tem tinta sobrando. Vou te cobrar."
    joice "Agora, uma coisa que me preocupa: se tá na internet, o pessoal acha que pode pegar. O que é que eu escrevo embaixo?"
    $ cam25_foco(0.62, 0.32, z=1.12, t=1.8)
    menu (tipo="conversa"):
        "Escrever o que pode e o que não pode, um uso de cada vez":
            $ favor_escolher("pagina_joice", "permissao", "usos")
            joice "Gostei! Quem lê já sabe o que fazer, sem ter que me perguntar tudo."
        "Escrever só “todos os direitos reservados”":
            $ favor_escolher("pagina_joice", "permissao", "reservados")
            "{i}Vocês imaginam uma prima querendo postar as cerejas no aniversário da mãe. Ela lê a frase e não sabe se pode.{/i}"
            joice "Ela ia ficar com medo e não ia postar. E postar com o meu nome eu quero que postem!"
            "{i}Vocês trocam a frase por uma lista, com um uso em cada linha.{/i}"
        "Escrever “pode usar, é só dar crédito”":
            $ favor_escolher("pagina_joice", "permissao", "credito")
            "{i}Vocês imaginam uma loja vendendo caneca com a bruxa e o nome dela bem pequeno no fundo. Pela frase, estaria tudo certo.{/i}"
            joice "Não, espera! Caneca, não. Pra vender tem que falar comigo antes."
            "{i}Vocês trocam a frase por uma lista, com um uso em cada linha.{/i}"
    joice "Ver e mandar o link pode sempre. Repostar, só com o meu nome. E pra vender cópia ou estampar, tem que me perguntar antes."
    joice "E treinar gerador de imagem com eles, não! Isso eu quero escrito."
    $ cam25_sai(1.6)
    joice "Pronto. Semana que vem tem mais desenho. Obrigada, viu?"
    $ favor_retornar("pagina_joice", "preparar")
    $ rw_app_apresentar("pagina_joice", cel_rota(), cel_semana())
    return True


label pagina_joice_olhos:
    $ joice_plano("cafe")
    $ joice_cafe_mesa()
    show joice cafe_neutral at planos_pessoa(*JOICE_LUGARES["cafe"][3:6])
    with corte_de_plano
    "{i}No café da esquina, [NOME_JOICE] começa a falar antes mesmo do oi. A página está no ar.{/i}"
    $ cam25_foco(0.52, 0.53, z=1.26, t=2.6)
    joice "Tá no ar! Mandei pra Dona Nair, lá da feira de trocas da praça, toda feliz. Sabe o que ela me respondeu?"
    "{i}O celular da [NOME_JOICE] lê a primeira imagem, com uma voz sem ânimo: “imagem, IMG 2231”.{/i}"
    joice "Ela enxerga pouco, então o celular lê a tela pra ela. E foi isso que ele leu! Você ia saber que desenho é esse?"
    show joice cafe_olhos
    joice "Vamos fazer assim: eu fecho os olhos e você me diz qual frase combina. Se eu descobrir o desenho, a frase presta."
    $ pagina_jogo = ("pagina_olhos", "descricoes")
    call pagina_joice_jogo from _pagina_joice_jogo_olhos
    show joice cafe_positive
    joice "Mandei de novo, e ela respondeu que adorou a bruxa de cabelo cacheado. Agora sim, ela viu!"
    show joice cafe_neutral
    joice "Falta o título, aquele que aparece na busca. Se eu escrever direitinho, apareço em primeiro?"
    "{i}Você explica que isso ninguém garante. Um bom título ajuda quem procura a entender o que vai encontrar.{/i}"
    $ cam25_foco(0.52, 0.52, z=1.20, t=1.6)
    menu (tipo="conversa"):
        "“Joice: desenhos de moda, flores e casas-cogumelo”":
            $ favor_escolher("pagina_joice", "titulo", "claro")
            joice "Tem o meu nome e tem o que eu faço. Quem procurar por casa-cogumelo já sabe que é aqui."
        "“Página inicial”":
            $ favor_escolher("pagina_joice", "titulo", "inicial")
            "{i}Vocês procuram “página inicial” no celular. Aparece loja, banco, escola. Nada diz que ali tem desenho.{/i}"
            joice "Tem página inicial de tudo quanto é coisa. Ninguém ia clicar na minha."
            "{i}Vocês escrevem o nome dela e o que há na página: “Joice: desenhos de moda, flores e casas-cogumelo”.{/i}"
        "“desenho arte desenho moda arte barato desenho”":
            $ favor_escolher("pagina_joice", "titulo", "repetido")
            "{i}Vocês leem em voz alta. Parece propaganda enganosa, e os buscadores tratam palavra repetida assim como spam.{/i}"
            joice "E quem falou em barato? Eu não falei em barato!"
            "{i}Vocês escrevem o nome dela e o que há na página: “Joice: desenhos de moda, flores e casas-cogumelo”.{/i}"
    show joice cafe_positive
    $ cam25_foco(0.52, 0.52, z=1.18, t=2.2)
    joice "Na próxima, passa lá em casa. Tem uma bruxa que tá só no lápis, e eu queria a sua opinião na cor."
    $ cam25_sai(1.2)
    $ favor_retornar("pagina_joice", "catalogo")
    return True


label pagina_joice_cor:
    $ joice_plano("casa")
    show joice casa_positive at g1_pe(1330, 0.66)
    with corte_de_plano
    "{i}[NOME_JOICE] abre a porta rindo e aponta para a mesa do canto.{/i}"
    joice "Entra! Não repara na mesa. Quer dizer, repara, é nela que você vai trabalhar."
    $ joice_plano("joice_escrivaninha")
    $ pagina_tela("bruxa")
    show joice escrivaninha_neutral at planos_pessoa(*JOICE_ESCRIVANINHA)
    with corte_de_plano
    $ cam25_foco(0.55, 0.34, z=1.08, t=2.6)
    joice "Sabe o que um conhecido me falou? Que dava pra pedir quarenta desenhos “no meu estilo” pra um gerador, em um minuto."
    show joice escrivaninha_thinking
    joice "Eu falei que não. Não quero o meu nome embaixo de quarenta desenhos que eu não fiz! Só que ele insistiu, e eu não sei o que responder."
    $ cam25_foco(0.66, 0.30, z=1.12, t=1.6)
    menu (tipo="conversa"):
        "Dizer que os desenhos são seus e mandar a lista do que pode":
            $ favor_escolher("pagina_joice", "conhecido", "lista")
            joice "É, tá tudo escrito lá. Mando o link e pronto, não preciso brigar."
        "Não responder mais":
            $ favor_escolher("pagina_joice", "conhecido", "silencio")
            "{i}O celular vibra de novo. “Já fiz uns de teste, posso postar?”{/i}"
            joice "Ih, achou que silêncio era sim. Melhor responder."
            "{i}Ela escreve que não autoriza e manda o link da lista. Ele pede desculpas e apaga os testes.{/i}"
        "Explicar para ele como um gerador funciona":
            $ favor_escolher("pagina_joice", "conhecido", "aula")
            "{i}A mensagem fica enorme. Ele responde só com um “legal!”, e ninguém sabe se entendeu que era um não.{/i}"
            joice "Escrevi um textão e esqueci de dizer não."
            "{i}Ela manda outra, de uma linha: não autorizo, e aqui está o que pode. Desta vez ele entende.{/i}"
    show joice escrivaninha_neutral
    $ cam25_foco(0.80, 0.42, z=1.16, t=2.2, desfoque=0.0)
    joice "Programa eu uso, não tenho nada contra. Eu endireito foto, pinto por cima, boto filtro. Mas quem escolhe sou eu. Ou você, se eu deixar."
    if joice_cor():
        # Ela já perguntou, na tarde das tintas (story/joice_tintas.rpy).
        $ favor_escolher("pagina_joice", "cor_sua", joice_cor())
        $ renpy.dynamic("pj_cor")
        $ pj_cor = __(TINTAS_NOMES[joice_cor()])
        joice "Hoje eu deixo! O desenho é meu, e a cor é a sua: [pj_cor]. Eu não esqueci, já tá na tigela. Pega um desenho e vai."
    else:
        joice "Hoje eu deixo! O desenho é meu, mas a cor é você que escolhe. Me fala: qual é a sua cor?"
        menu (tipo="conversa"):
            "Azul":
                $ favor_escolher("pagina_joice", "cor_sua", "azul")
                joice "Azul acalma. Já deixei um pouco pronto na tigela. Pega um desenho e vai."
            "Vermelho":
                $ favor_escolher("pagina_joice", "cor_sua", "vermelho")
                joice "Direto no vermelho! Já deixei um pouco pronto na tigela. Pega um desenho e vai."
            "Amarelo":
                $ favor_escolher("pagina_joice", "cor_sua", "amarelo")
                joice "Amarelo eu quase não uso, quero ver isso! Já tá na tigela. Pega um desenho e vai."
            "Rosa":
                $ favor_escolher("pagina_joice", "cor_sua", "rosa")
                joice "Rosa! Combina com quase tudo daqui. Já tá na tigela. Pega um desenho e vai."
    $ pagina_jogo = ("atelie_tela", "cor")
    call pagina_joice_jogo from _pagina_joice_jogo_atelie
    show joice escrivaninha_positive
    if atelie_pecas:
        $ pagina_tela("peca")
        $ cam25_foco(0.80, 0.42, z=1.18, t=2.0, desfoque=0.0)
        joice "Olha isso! Eu nunca ia escolher essas cores. E agora não consigo imaginar com outras."
        "{i}Embaixo da peça, o texto diz: desenho de [NOME_JOICE], variação feita com ferramenta.{/i}"
        $ cam25_foco(0.60, 0.32, z=1.10, t=2.0)
        $ favor_escolher("pagina_joice", "peca", atelie_pecas[0]["versao"]["chave"])
        call favor_historia_presente("pagina_joice", "pagina_peca", _("Joice imprime a peça que você fez e escreve a data atrás. Ela quer que você fique com esta.")) from _pagina_joice_presente
    else:
        joice "Fica pra outro dia, então. O ateliê abre pela página, quando você quiser."
    joice "Ah, coloquei o preço das cópias no fim da página, em letra bem pequena. Vai que alguém compra."
    $ cam25_sai(1.6)
    $ favor_retornar("pagina_joice", "cor")
    return True


label pagina_joice_bilhetes:
    $ campus_corte("quadro")
    show joice campus_thinking at g1_pe(1130, 0.64)
    with corte_de_plano
    "{i}[NOME_JOICE] chega abraçada ao caderno. Ele está cheio de papeizinhos soltos entre as folhas.{/i}"
    joice "Venderam! As cópias venderam! Foi tanta gente que eu anotei tudo em bilhete."
    if guto_conhece_joice():
        joice "O Guto, que eu conheci na cozinha da sua república, ficou cuidando da banca na hora da minha aula."
    else:
        joice "O Guto, aquele que faz a sopa de quinta aí na sua república, comprou uma cópia e ficou cuidando da banca na hora da minha aula."
    $ guto_joice_apresentados = True
    show favor_guto explicando at g1_vem(180, 0.50, 520, 0.68)
    with dissolve
    $ cam25_foco(0.36, 0.28, z=1.10, t=1.8)
    favor_guto "Eu anotei uns também! Um era de um cara alto. Deixei em cima da mesa... ou embaixo de alguma coisa."
    joice "Cara alto! Foi isso que ele escreveu, juro. O nome ficou pra depois."
    favor_guto "Ele tava com pressa, e eu também! Anotei o que deu."
    $ campus_corte("mesa")
    show joice mesa_neutral at campus_enquadramento()
    with corte_de_plano
    $ cam25_foco(0.50, 0.32, z=1.08, t=2.2)
    joice "São três dias de pedido! Me ajuda a responder esse povo? Tudo que a gente precisa saber tá nos bilhetes. Eu acho."
    $ pagina_jogo = ("pagina_bilhetes", "bilhetes")
    call pagina_joice_jogo from _pagina_joice_jogo_bilhetes
    if favor_historia_valor("pagina_joice", "bilhetes") == "feito":
        $ pagina_caneca_conq = True
    show joice mesa_thinking at campus_enquadramento()
    $ cam25_foco(0.56, 0.32, z=1.14, t=2.0)
    joice "Saiu cópia em dobro, tem dinheiro sem nome na caixa, e um rapaz, o Tomás, cansou de esperar e comprou outra coisa."
    joice "E olha que a gente achou que tinha anotado tudo direitinho! Já aconteceu isso com você?"
    menu (tipo="conversa"):
        "Já perdi um papel que era importante":
            $ favor_escolher("pagina_joice", "bilhete_seu", "perdi")
            joice "Tá vendo? Não sou só eu! Então esse aqui a gente fotografa, por garantia."
        "Já anotei e depois não entendi a minha letra":
            $ favor_escolher("pagina_joice", "bilhete_seu", "letra")
            joice "Eu também! Teve um que eu li “gato” o dia inteiro, e era “Guto”."
        "Eu anoto tudo no celular":
            $ favor_escolher("pagina_joice", "bilhete_seu", "celular")
            joice "E depois você acha? Eu tenho umas trezentas notas, e quase todas se chamam “nota”."
    "{i}Vocês escrevem atrás de um bilhete o que aconteceu. São três problemas, e nenhum deles se resolve com mais bilhete.{/i}"
    show joice mesa_positive at campus_enquadramento()
    joice "Já pedi desculpa pra todo mundo. Agora guarda esse papel, que a gente vai precisar dele."
    $ cam25_sai(1.4)
    $ favor_retornar("pagina_joice", "bilhetes")
    return True


label pagina_joice_painel:
    $ joice_plano("laboratorio")
    show joice notebook_neutral at g1_vem(420, 0.40, 800, 0.52)
    with corte_de_plano
    "{i}A monitoria liberou uma máquina do laboratório. [NOME_JOICE] traz a lista dos três problemas, com uma mancha de café no meio.{/i}"
    joice "Eu trouxe o papel. A caneca veio também, mas vai ficar bem longe dele."
    $ joice_plano("laboratorio_monitor")
    $ pagina_tela("cartao")
    show joice lab_neutral at planos_pessoa(470, 1330, 0.80)
    with corte_de_plano
    $ cam25_foco(0.62, 0.30, z=1.08, t=2.6, desfoque=0.0)
    joice "Antes de tudo: como é que a pessoa paga? Já me mandaram número de cartão por mensagem! Fiquei com medo até de ler."
    menu (tipo="conversa"):
        "Mandar a pessoa para a página do serviço de pagamento":
            $ favor_escolher("pagina_joice", "cartao", "servico")
            joice "O cartão ela digita lá, e pra mim só chega o aviso de que pagou. Ótimo, não quero saber de cartão de ninguém."
        "Fazer um formulário para o cartão na página dela":
            $ favor_escolher("pagina_joice", "cartao", "formulario")
            "{i}Você lembra o que vem junto: quem recebe o número do cartão tem que proteger cada lugar por onde ele passa.{/i}"
            joice "Eu perco até a tampa da caneta! Não vou cuidar do cartão dos outros, não."
            "{i}Vocês mudam de ideia: o cartão fica na página do serviço, e para ela só chega o aviso de pago.{/i}"
        "Anotar os cartões numa planilha com senha":
            $ favor_escolher("pagina_joice", "cartao", "planilha")
            "{i}Basta alguém abrir o notebook dela destravado, e estão ali os cartões de todo mundo.{/i}"
            joice "Igual aos bilhetes, só que pior. Se vazar, a culpa é minha."
            "{i}Vocês mudam de ideia: o cartão fica na página do serviço, e para ela só chega o aviso de pago.{/i}"
    $ pagina_tela("pedidos")
    show joice lab_thinking
    $ cam25_foco(0.40, 0.30, z=1.10, t=2.0)
    joice "Agora, os três problemas. Se a gente escrever o que o painel precisa fazer em cada um, dá pra testar com os mesmos casos."
    $ pagina_jogo = ("pagina_painel", "painel")
    call pagina_joice_jogo from _pagina_joice_jogo_painel
    if favor_historia_valor("pagina_joice", "painel") == "feito":
        $ pagina_painel_conq = True
    show joice lab_positive
    $ cam25_foco(0.34, 0.30, z=1.10, t=2.2)
    joice "No teste, todo mundo recebeu! E eu nem corri atrás de papel. No seu estágio é assim também?"
    if current_route() == "saude":
        "{i}Você conta que na clínica é parecido: primeiro alguém diz onde dói, depois a equipe escreve o que o sistema precisa fazer e testa com o caso real.{/i}"
    elif current_route() == "startup":
        "{i}Você conta que no aplicativo é parecido: um gasto que aparece duas vezes vira uma regra escrita, e a regra vira um teste.{/i}"
    else:
        "{i}Você conta que na empresa é parecido: um chamado que sempre volta vira uma regra escrita, e a regra vira um teste.{/i}"
    joice "E chegou uma encomenda de verdade! O Bento, que cuida dos bichos no Centro Pontes, quer tulipas. Já comecei, olha: três pintadas e uma ainda no lápis."
    $ cam25_foco(0.80, 0.26, z=1.14, t=2.2, desfoque=0.0)
    joice "A cor dessa do lápis você pode testar lá no ateliê. A pintura de verdade, a do Bento, eu termino."
    $ cam25_sai(1.4)
    $ favor_retornar("pagina_joice", "painel")
    return True


label pagina_joice_robo:
    $ joice_plano("casa")
    show joice casa_thinking at g1_pe(1330, 0.66)
    with corte_de_plano
    "{i}[NOME_JOICE] chamou você para resolver as mensagens da página. Quando você entra, o celular dela vibra no sofá, para e vibra de novo.{/i}"
    joice "Sessenta mensagens hoje! Quase tudo é “quanto é” e “já saiu?”. Faz três dias que eu não encosto nas tulipas."
    $ joice_plano("joice_escrivaninha")
    $ pagina_tela("pedidos")
    show joice escrivaninha_thinking at planos_pessoa(*JOICE_ESCRIVANINHA)
    with corte_de_plano
    $ cam25_foco(0.55, 0.34, z=1.08, t=2.4)
    joice "Pensei num robô pra responder as mais fáceis. Só que tem um tal de Caio que já tentou de tudo pra não pagar."
    joice "Se ele enrola até gente, imagina um robô. E você, gosta quando é um robô que te atende?"
    menu (tipo="conversa"):
        "Gosto, se ele resolver logo":
            $ favor_escolher("pagina_joice", "robo_seu", "gosto")
            joice "Então tem que ser esse: responde rápido e não enrola."
        "Não, eu sempre peço para falar com uma pessoa":
            $ favor_escolher("pagina_joice", "robo_seu", "pessoa")
            joice "Eu também! Então ele tem que saber a hora de me chamar."
        "Só não gosto quando ele finge que é gente":
            $ favor_escolher("pagina_joice", "robo_seu", "finge")
            joice "Nossa, sim. O meu vai falar que é robô logo no começo."
    joice "Me ajuda a escrever as regras?"
    $ pagina_jogo = ("pagina_robo", "robo")
    call pagina_joice_jogo from _pagina_joice_jogo_robo
    # O desafio opcional pode ser vencido em qualquer visita ao jogo.
    if favor_historia_valor("pagina_joice", "robo") == "feito":
        $ pagina_robo_conq = True
    if _return == "volta":
        $ pagina_volta_conq = True
        show joice escrivaninha_positive
        joice "E você ainda segurou o Caio na segunda vez! Essa eu vou contar pra todo mundo."
    show joice escrivaninha_positive
    $ cam25_foco(0.60, 0.32, z=1.10, t=2.0)
    joice "Pronto, liguei o robô. Ele responde o que é fácil e me chama no resto. E encomenda é sempre comigo."
    "{i}Vocês combinam de reler as conversas toda semana. Uma hora alguém vai tentar um truque que ninguém pensou.{/i}"
    joice "Agora vou pintar. O Bento já perguntou das tulipas duas vezes, e nas duas falou comigo, não com o robô."
    $ favor_retornar("pagina_joice", "robo")
    $ favor_concluir("pagina_joice", "pagina_no_ar")
    call favor_historia_acesso("pagina_joice", _("Ela vai entregar as tulipas ao Bento no portão do Centro Pontes e está nervosa com a hora de dizer o preço. Pergunta se você iria junto. A página já está pronta; seria só pela companhia.")) from _pagina_joice_acesso
    $ cam25_sai(1.4)
    return True


label pagina_joice_tulipas:
    $ g1_tira_gente()
    $ cam25_sai(0)
    $ renpy.show(("bg", "favor_pontes_entrada" + ("_noite" if time_period() == "noite" else "")))
    $ g2_animal("pingo_deitado", 800, 718, 0.13)
    show joice quadro_neutral at planos_pessoa(500, 1143, 0.42) zorder 1
    with corte_de_plano
    "{i}[NOME_JOICE] espera no portão do Centro Pontes com a pintura nas mãos. Ela confere de novo se a tinta secou.{/i}"
    $ g2_cam25_animal(0.30, 0.62, z=1.32, t=2.4)
    joice "Secou faz três dias, eu sei. Tô conferindo mesmo assim."
    joice "Vamos combinar uma coisa? Eu digo o preço e paro de falar. Se eu continuar, você me olha feio."
    $ g2_bento("neutral", 1080, 1143, 0.42)
    with dissolve
    $ g2_cam25_animal(0.44, 0.62, z=1.28, t=2.0)
    favor_bento "E aí, Joice! São essas? Deixa eu ver de pertinho."
    favor_bento "Lá em casa não pode ter tulipa de verdade. Faz mal pra cachorro, e o Pingo come tudo que cai no chão."
    favor_bento "Essas aqui ele pode olhar o dia inteiro."
    favor_bento "E foi tu que fortaleceu na página, né? Achei o preço das cópias rapidinho."
    "{i}Pingo entreabre os olhos e continua deitado.{/i}"
    favor_bento "E aí, quanto ficou?"
    $ g2_cam25_animal(0.30, 0.62, z=1.42, t=1.8)
    "{i}[NOME_JOICE] olha para você. O combinado é dizer o valor e parar de falar.{/i}"
    menu (tipo="conversa"):
        "Esperar em silêncio, com calma":
            $ favor_escolher("pagina_joice", "preco", "esperar")
            joice "Cento e oitenta."
        "Fazer que sim com a cabeça":
            $ favor_escolher("pagina_joice", "preco", "sinal")
            joice "Cento e oitenta."
        "Comentar que deu muito trabalho":
            $ favor_escolher("pagina_joice", "preco", "comentar")
            joice "Deu mesmo. Ficou cento e oitenta."
    "{i}Ela não pede desculpa, não explica e não oferece desconto. Só espera.{/i}"
    $ g2_bento("positive", 1080, 1143, 0.42)
    $ g2_cam25_animal(0.44, 0.62, z=1.28, t=1.8)
    favor_bento "Fechou! Eu pago pela sua página, que aí já fica anotado. E vou pendurar logo, antes que ele lamba a moldura. Tamo junto, gente!"
    $ renpy.hide("favor_pessoa")
    with dissolve
    show joice quadro_positive
    $ g2_cam25_animal(0.30, 0.62, z=1.38, t=1.8)
    joice "Você viu? Eu falei o preço e não aconteceu nada de ruim!"
    joice "Já tirei a foto da pintura, com luz boa e sem sombra. Vai pro alto da página."
    $ pagina_joice_conq = True
    $ favor_retornar("pagina_joice", "continuidade")
    call pagina_joice_abrir from _pagina_joice_abrir_fim
    $ g2_cam25_animal(0.40, 0.60, z=1.16, t=1.8)
    if favor_historia_valor("pagina_joice", "guardado") == "guarda":
        joice "Tá tudo ali, com o meu nome! Agora falta aquilo que você guardou. Quando é que você vai me mostrar?"
        menu (tipo="conversa"):
            "Semana que vem, eu trago":
                $ favor_escolher("pagina_joice", "mostrar", "trago")
                joice "Vou cobrar! E pode deixar que eu levo a luminária."
            "Ainda não sei se quero":
                $ favor_escolher("pagina_joice", "mostrar", "depois")
                joice "Tudo bem. A página demorou anos, e ninguém me apressou."
    elif favor_historia_valor("pagina_joice", "guardado") == "nunca":
        joice "Tá tudo ali, com o meu nome! E você, que disse que nunca tinha feito nada assim, fez isso aqui comigo."
    elif favor_historia_valor("pagina_joice", "guardado") == "mostra":
        joice "Tá tudo ali, com o meu nome! Obrigada por ter me empurrado."
    else:
        joice "Tá tudo ali, com o meu nome! Obrigada por ter começado isso comigo."
    "{i}Vocês voltam juntos até o ponto de ônibus.{/i}"
    $ cam25_sai(1.4)
    return True
