# joice_projetos.rpy
# -------------------------------
# JOICE PERTO DOS PROJETOS: um encontro opcional por rota, na semana 6
# -------------------------------
# Ela é a pessoa de fora: não entra na equipe, não vê dado real e não decide nada.
# Nada daqui muda amizade, registros, aprendizagem ou final; as escolhas só ficam em
# joice_projetos, para uma lembrança na semana 8. Cada cena entra por uma linha de call
# no fim da semana 6 da rota e devolve o controle à cena que chamou.

default joice_projetos = {}

init python:
    def joice_projeto_pode(rota):
        return bool(store.joice_conhecida) and rota not in store.joice_projetos

    def joice_projeto_guardar(rota, **escolhas):
        store.joice_projetos[rota] = escolhas

    def joice_projeto_ausentes(*presentes):
        """Quem está na conversa não recebe mensagem; os outros, sim."""
        set_available(*[c for c in route_contact_ids() if c not in presentes])
        store.disponivel_joice = False


# -------------------------------
# STARTUP: sessão de teste com Davi
# -------------------------------
label joice_projeto_startup:
    if not joice_projeto_pode("startup"):
        return
    $ renpy.dynamic("jp_conta", "jp_apoio")
    $ cena_dia("quinta")
    "{i}Na quinta, chega um recado de [NOME_ST_QUALIDADE]: faltou gente para a sessão de amanhã. Ela pergunta se você conhece alguém que nunca abriu o GranaGo.{/i}"
    $ conversa_entregar("st_qualidade", "chega:st_s6_sessao", "st_qualidade", __("Oi! Faltou gente pra sessão de amanhã. Vc conhece alguém que nunca abriu o GranaGo?"), lida=True)
    "{i}Você repassa o recado a [NOME_JOICE]. A resposta chega logo depois.{/i}"
    $ papo_responder("joice", "joice_st_s6:eu", _("vc já abriu o GranaGo? Faltou gente pra um teste com o app amanhã de manhã"))
    joice "(mensagem) eu nunca abri! E só anoto gasto quando já me arrependi dele kkk sirvo?"
    $ papo_guardar("joice", "joice_st_s6")
    menu (tipo="conversa"):
        "Combinar com ela na sexta de manhã":
            $ papo_responder("joice", "joice_st_s6:eu2", _("serve muito! Sexta, dez da manhã, no coworking"))
            $ papo_responder("st_qualidade", "st_s6_sessao:eu", _("Achei! A Joice vai, sexta às dez"))
        "Agradecer e deixar para outra vez":
            $ papo_responder("joice", "joice_st_s6:eu2", _("valeu! Fica pra outra vez"))
            joice "(mensagem) tranquilo, vou continuar anotando no cantinho do caderno, que lá ninguém soma"
            $ papo_guardar("joice", "joice_st_s6:2")
            return

    $ joice_projeto_ausentes("st_mobile", "st_qualidade")
    $ cena_dia("sexta")
    $ set_time(10, 0)
    play music music_office_concentrated_2 fadein 1.0
    $ cam25_sai(0)
    scene bg startup_coworking_aberto
    show joice campus_neutral at g1_vem(430, 0.30, 380, 0.48)
    show st_mobile chegada at planos_posicao(right_zoom, x=690)
    with fade
    "{i}Sexta, dez da manhã. [NOME_ST_QUALIDADE] está na sala de vidro com estudantes do primeiro ano. [NOME_ST_MOBILE] ficou com a mesa comprida e com [NOME_JOICE], que olha os post-its como quem escolhe tecido.{/i}"
    st_mobile "Então você é a [NOME_JOICE]! Eu sou o [NOME_ST_MOBILE], faço o app no celular. Se travar, a culpa é minha."
    show joice campus_positive
    joice "Prazer! Eu faço roupa. Se apertar, a culpa é minha."
    show st_mobile neutral at planos_posicao(right_zoom, x=690)
    $ objeto_foco("luminaria", 0.27, 0.36, z=1.20, t=2.4, deslocamento=-125)
    st_mobile "Fechou! Pra testar, ela precisa entrar com alguma conta. Qual eu abro?"
    $ renpy.hide("objeto_perto", layer="frente")
    menu (tipo="conversa"):
        "A conta de ensaio, de uma estudante inventada":
            $ jp_conta = "ensaio"
            "{i}Você pega um dos celulares do suporte. A conta é da Estela, que não existe e gasta demais em xerox.{/i}"
            joice "Coitada da Estela. Nem existe e já tá no vermelho."
        "A do [NOME_ST_MOBILE], que já está aberta":
            $ jp_conta = "davi"
            "{i}[NOME_ST_MOBILE] entrega o próprio celular. No alto da lista, antes de qualquer teste: terça, 2h10, pastel, R$ 38.{/i}"
            show joice campus_laugh
            joice "Trinta e oito reais de pastel às duas da manhã! Não tô julgando. Mas agora eu sei."
            show st_mobile serious at planos_posicao(right_zoom, x=690)
            st_mobile "Pô... E essa conta é só a minha. Se fosse a de uma usuária, eu tinha acabado de mostrar a vida dela."
            "{i}Ele guarda o aparelho e pega um dos celulares do suporte, com a conta de uma estudante inventada.{/i}"
        "A de uma usuária do beta, com o nome escondido":
            $ jp_conta = "usuaria"
            show st_mobile serious at planos_posicao(right_zoom, x=690)
            st_mobile "Aí não dá. A pessoa deixou a gente guardar os gastos dela, mas não deixou mostrar pra ninguém."
            "{i}Você imagina a lista sem o nome. Ainda sobrariam o horário do ônibus, o mercado do bairro e a farmácia de toda segunda.{/i}"
            show joice campus_thinking
            joice "No meu extrato nem precisa de nome. É só procurar quem compra linha preta três vezes na semana."
            "{i}Vocês pegam um dos celulares do suporte, com a conta de uma estudante inventada.{/i}"

    # À mesa, com o celular entre os dois.
    $ cam25_sai(0)
    scene bg startup_coworking_chegada
    show joice campus_neutral at planos_posicao(left_zoom, x=800)
    show st_mobile neutral at planos_posicao(right_zoom)
    with corte_g1
    "{i}Você combina as regras: quem está em teste é o app, ela pode parar quando quiser, e pensar em voz alta ajuda. Depois lê a tarefa: ‘Ontem você gastou R$ 18 com material para uma peça. Registre no app.’{/i}"
    joice "Linha, zíper e dois botões. Posso falar sozinha?"
    st_mobile "Deve. Quanto mais alto, melhor."
    show joice campus_thinking
    $ cam25_foco(0.42, 0.24, z=1.20, t=2.4)
    joice "Botão de mais, achei. Dezoito. Agora ele quer uma categoria... Alimentação, transporte... Isso aqui é um garfo ou um pente?"
    joice "Não é comida, não é ônibus, é zíper. Onde é que mora o zíper?"
    "{i}O dedo dela para no meio da tela.{/i}"
    show st_mobile thinking at planos_posicao(right_zoom)
    $ cam25_foco(0.72, 0.24, z=1.20, t=1.8)
    st_mobile "Ah, é só tocar no..."
    "{i}Ele prende a frase e olha para você.{/i}"
    menu (tipo="conversa"):
        "Segurar a ajuda e perguntar o que ela esperava encontrar":
            $ jp_apoio = "perguntar"
            $ cam25_foco(0.42, 0.24, z=1.20, t=1.8)
            joice "Eu esperava escrever. ‘Aviamento’, e pronto. Ou então salvar assim mesmo e decidir depois."
            "{i}Ela volta, abre a lista de novo e passa por ela duas vezes. Você anota o caminho, sem corrigir.{/i}"
        "Apontar a última opção da lista":
            $ jp_apoio = "apontar"
            $ cam25_foco(0.42, 0.24, z=1.20, t=1.8)
            "{i}Ela toca onde você apontou e salva em quatro segundos.{/i}"
            joice "Pronto! Facílimo."
            show st_mobile serious at planos_posicao(right_zoom)
            st_mobile "Facílimo com você do lado, né? Em casa ninguém aponta."
            "{i}Vocês repetem com outra compra, um corte de tecido, e desta vez ninguém ajuda. Ela para no mesmo lugar. Você pergunta o que ela esperava encontrar.{/i}"
            joice "Eu esperava escrever ‘aviamento’ e pronto. Ou então salvar assim mesmo e decidir depois."
        "Perguntar se ela está gostando do app":
            $ jp_apoio = "opiniao"
            $ cam25_foco(0.42, 0.24, z=1.20, t=1.8)
            joice "É bonito. O roxo é corajoso."
            show st_mobile thinking at planos_posicao(right_zoom)
            st_mobile "Valeu! Só que isso não me diz o que mudar na segunda."
            "{i}O dedo dela continua parado no mesmo lugar. Você muda a pergunta: o que ela esperava encontrar ali?{/i}"
            joice "Ah! Eu esperava escrever ‘aviamento’ e pronto. Ou então salvar assim mesmo e decidir depois."
    show st_mobile neutral at planos_posicao(right_zoom)
    $ cam25_foco(0.56, 0.28, z=1.08, t=2.2)
    st_mobile "Já sei! Eu crio a categoria Aviamento agora, dois minutos."
    show joice campus_neutral
    joice "Só pra mim? E quem compra corda de violão?"
    "{i}[NOME_ST_MOBILE] abre a boca, fecha e puxa um post-it.{/i}"
    st_mobile "Tá, o zíper é o de menos. Quem não acha a categoria não consegue salvar o gasto."
    "{i}Você completa a anotação: uma pessoa parou aqui; falta comparar com o que [NOME_ST_QUALIDADE] viu na sala de vidro. Uma sessão dá uma pista. Quem decide a mudança é a equipe, com mais gente ouvida.{/i}"
    show joice campus_thinking
    joice "E eu achando que o problema era eu!"
    show st_mobile serious at planos_posicao(right_zoom)
    st_mobile "Nunca é. E foi mal pelo desenho, aliás. Era um garfo."
    show joice campus_neutral
    joice "Posso testar uma coisa também? Esse seu bolso. O celular cai toda vez que você senta."
    show st_mobile neutral at planos_posicao(right_zoom)
    st_mobile "Toda vez! Como você sabe?"
    show joice campus_laugh
    $ cam25_sai(1.8)
    joice "Fiquei quieta e olhei. Aprendi hoje."
    $ joice_projeto_guardar("startup", conta=jp_conta, apoio=jp_apoio)
    jump joice_projeto_fim


# -------------------------------
# SAÚDE: pacientes inventados com César
# -------------------------------
label joice_projeto_saude:
    if not joice_projeto_pode("saude"):
        return
    $ cena_dia(None)
    "{i}Alguns dias depois, [NOME_JOICE] chama para um café. Quase na mesma hora, [NOME_DEVELOPER_TEST] avisa que está na calçada do mesmo café, brigando com uma lista de nomes.{/i}"
    menu (tipo="conversa"):
        "Juntar os dois cafés num só":
            pass
        "Ficar em casa hoje":
            "{i}Você responde aos dois que hoje prefere descansar. Eles mandam o mesmo coração, sem combinar.{/i}"
            return

    "{i}Você troca de roupa e vai a pé até o café da esquina.{/i}"
    $ joice_projeto_ausentes("developer_test")
    $ set_time(16, 30)
    play music music_home_reflecting fadein 1.0
    $ cam25_sai(0)
    scene bg cafe_esquina_exterior_dia
    show developer_test retorno_thinking at g1_pe(1320, 0.48)
    with fade
    "{i}[NOME_DEVELOPER_TEST] está de pé na calçada, com o celular na mão e a cara de quem não consegue sair do lugar.{/i}"
    $ objeto_foco("flores", 0.64, 0.34, z=1.20, t=2.4)
    developer_test "Ainda bem que você veio! Me ajuda, que eu não saio do lugar."
    developer_test "Eu preciso de dez pacientes inventados pros testes. No terceiro, todo mundo já se chamava Fulano."
    $ renpy.hide("objeto_perto", layer="frente")
    $ cam25_foco(0.52, 0.36, z=1.08, t=2.0)
    show joice campus_neutral at g1_vem(300, 0.34, 700, 0.58)
    with surge_g1
    "{i}Você apresenta os dois: [NOME_JOICE], sua amiga do campus, que faz roupa; [NOME_DEVELOPER_TEST], que testa o sistema da clínica.{/i}"
    joice "Oi! Fulano tem quantos anos?"
    developer_test "Trinta. Todos têm trinta."
    show joice campus_laugh
    joice "Ninguém tem trinta anos com essa frequência."
    $ cam25_foco(0.62, 0.34, z=1.24, t=2.4)
    developer_test "O jeito rápido era pegar uma cópia da base da clínica e trocar os nomes. Aí eu lembro que não pode e volto pro Fulano."
    joice "Mas trocar o nome não resolve?"
    developer_test "Explica pra ela, vai? Eu já me enrolei nessa hoje."
    menu (tipo="conversa"):
        "A idade, o bairro e a data ainda apontam para alguém":
            developer_test "Isso! O nome sai, mas dá pra saber quem é."
        "Daria para trocar o bairro também":
            developer_test "E aí eu troco a idade, o trabalho, a data da consulta... Se eu esquecer um, ainda dá pra achar a pessoa."
    show joice campus_thinking
    $ cam25_foco(0.42, 0.34, z=1.24, t=2.0)
    joice "Lá no prédio, ‘a costureira do terceiro andar que parou de fumar em março’ só pode ser uma pessoa. Eu ia saber na hora quem é. E ela ia odiar!"
    joice "Quando eu desenho, eu invento quem vai vestir. Posso inventar uns pacientes?"
    show developer_test retorno at g1_pe(1320, 0.48)
    $ cam25_foco(0.52, 0.36, z=1.12, t=2.0)
    developer_test "Por favor! Inventado do zero eu aceito."
    show joice campus_positive
    joice "Dona Amparo Sant'Anna d'Ávila, noventa e sete anos. Não tem celular. Tem vizinha."
    show developer_test retorno_positive at g1_pe(1320, 0.48)
    developer_test "Apóstrofo no nome, idade quase de três dígitos e telefone vazio! São três casos de teste numa senhora só!"
    joice "E o Seu Jó. Só Jó."
    show developer_test retorno_thinking at g1_pe(1320, 0.48)
    developer_test "Duas letras... Será que o cadastro aceita? Esse eu testo primeiro."
    show developer_test retorno at g1_pe(1320, 0.48)
    developer_test "Agora um seu. Quem mais aparece na recepção?"
    menu (tipo="conversa"):
        "Alguém que trocou de telefone três vezes":
            show developer_test retorno_thinking at g1_pe(1320, 0.48)
            developer_test "E qual é o telefone atual? Ninguém me disse. Anotado!"
        "Alguém que veio com a neta e esqueceu o documento":
            show developer_test retorno_thinking at g1_pe(1320, 0.48)
            developer_test "Sem documento. E veio com a neta. Dois casos. Anotado!"
    show joice campus_neutral
    $ cam25_foco(0.42, 0.34, z=1.24, t=2.4)
    joice "E uma moça que parou de fumar, voltou e parou de novo. Ela não quer explicar isso em voz alta na recepção."
    "{i}[NOME_DEVELOPER_TEST] para de digitar por um instante.{/i}"
    show developer_test retorno at g1_pe(1320, 0.48)
    $ cam25_foco(0.64, 0.34, z=1.24, t=2.0)
    developer_test "Duas datas de parada! Eu só tinha pensado em quem para de primeira."
    "{i}Ele anota no alto da lista: ‘pessoas inventadas, nenhuma saiu da clínica’. Se o caso faz sentido no atendimento, quem confirma são as doutoras. [NOME_JOICE] ajudou sem ver nenhuma tela do sistema.{/i}"
    show developer_test retorno_positive at g1_pe(1320, 0.48)
    developer_test "Depois eu conto se a Dona Amparo conseguiu se cadastrar."
    show joice campus_laugh
    $ cam25_sai(2.0)
    joice "Se ela não conseguir, eu quero falar com o responsável."
    "{i}[NOME_DEVELOPER_TEST], de boca cheia de pão de queijo, levanta a mão.{/i}"
    "{i}Vocês terminam o café na calçada, e cada um segue para casa.{/i}"
    $ joice_projeto_guardar("saude")
    jump joice_projeto_fim


# -------------------------------
# CORPORATIVO: a etiqueta que só dizia "pronto", com Edson
# -------------------------------
label joice_projeto_corporativo:
    if not joice_projeto_pode("corporativo"):
        return
    joice "(mensagem) vim comprar botão no Centro e tô no café do térreo da torre onde vc trabalha. Ainda dá tempo de um café?"
    $ papo_guardar("joice", "chega:joice_botao")
    menu (tipo="conversa"):
        "Descer para um café":
            $ papo_responder("joice", "joice_botao:eu", _("dá sim! Tô descendo"))
            "{i}Você arruma a mochila e desce até o térreo.{/i}"
        "Deixar para outro dia":
            $ papo_responder("joice", "joice_botao:eu", _("hj não dá. Outro dia?"))
            joice "(mensagem) tranquilo, vou esperar o ônibus por aqui msm"
            $ papo_guardar("joice", "joice_botao:2")
            return

    $ joice_projeto_ausentes("co_solicitante")
    # O tempo livre pode ter terminado antes ou depois de escurecer.
    if game_hour < 17:
        $ set_time(17, 15)
    $ advance_minutes(5)
    play music music_home_reflecting fadein 1.0
    $ cam25_sai(0)
    scene bg cafe_torre_terreo_dia
    if time_period() == "noite":
        scene bg cafe_torre_terreo_noite
    show joice campus_neutral at g1_pe(560, 0.60)
    with fade
    "{i}[NOME_JOICE] espera no café do térreo, com o bolso da jaqueta cheio de botões. Pela porta de vidro entra [NOME_CO_SOLICITANTE], de colete e capacete debaixo do braço.{/i}"
    show co_solicitante retorno at g1_vem(860, 0.34, 1180, 0.62)
    with surge_g1
    co_solicitante "Fala! Vim da rua. Cinco minutos de ar-condicionado e eu volto pro trânsito."
    "{i}Você apresenta [NOME_JOICE], sua amiga do campus.{/i}"
    joice "Prazer! E vocês trabalham juntos?"
    show co_solicitante retorno_positive at g1_pe(1180, 0.62)
    co_solicitante "Eu peço, eles consertam. Aliás, olha só o que me aparece aqui..."
    $ cam25_foco(0.57, 0.26, z=1.20, t=2.0)
    "{i}Ele começa a virar o celular para [NOME_JOICE]. É a lista de chamados da equipe dele, com nome e telefone de gente. Você avisa antes que ela leia.{/i}"
    show co_solicitante retorno_thinking at g1_pe(1180, 0.62)
    co_solicitante "Opa. Tem razão, isso não sai da empresa. Eu conto sem a tela mesmo, que o problema cabe numa frase."
    co_solicitante "Eu peço um conserto e volta escrito ‘Resolvido’. Só isso. Aí meu técnico chega lá sem saber no que mexeram."
    co_solicitante "Me diz você: o que tinha que vir escrito no lugar de ‘Resolvido’?"
    menu (tipo="conversa"):
        "O que foi feito":
            show co_solicitante retorno_positive at g1_pe(1180, 0.62)
            co_solicitante "Isso! Trocou o cabo, escreve ‘troquei o cabo’."
        "Quem mexeu e quando":
            co_solicitante "Ajuda, porque eu já ligo pra pessoa certa. Mas eu ainda chego lá sem saber no que mexeram."
        "‘Pode testar’":
            co_solicitante "Testar o quê? Aí eu tenho que ligar de novo!"
    show joice campus_thinking
    $ objeto_foco("folhagem", 0.35, 0.26, z=1.20, t=2.2)
    joice "No ateliê da faculdade tinha uma arara assim. A etiqueta dizia ‘pronto’. Pronto o quê? A bainha? O zíper? A pessoa tinha que vestir pra descobrir."
    show co_solicitante retorno_positive at g1_pe(1180, 0.62)
    co_solicitante "E descobria na rua!"
    $ renpy.hide("objeto_perto", layer="frente")
    show joice campus_laugh
    joice "Uma vez foi na escada rolante."
    show joice campus_neutral
    joice "Agora quem conserta escreve o que fez e prende na peça. Dá um trabalhinho, mas é menos do que refazer."
    show co_solicitante retorno at g1_pe(1180, 0.62)
    $ cam25_foco(0.46, 0.28, z=1.08, t=2.2)
    "{i}Você conta que a equipe está nessa parte: para marcar um chamado como resolvido, vai ser preciso escrever o que foi feito.{/i}"
    joice "E quem é que diz que ficou bom? Quem costurou ou quem veste? O que você acha?"
    menu (tipo="conversa"):
        "Quem veste":
            show co_solicitante retorno_positive at g1_pe(1180, 0.62)
            co_solicitante "Quem veste. Se não ficou bom, eu quero poder devolver a peça."
        "Quem costurou":
            show co_solicitante retorno_thinking at g1_pe(1180, 0.62)
            co_solicitante "Quem costurou sempre acha que ficou bom. Só que quem tá na rua com a peça sou eu. Se não ficou, eu quero poder devolver."
    "{i}Reabrir o chamado já está na lista de requisitos. Você guarda a pergunta dela para conferir com a equipe: quem lê a solução entende que a última palavra é de quem pediu?{/i}"
    show joice campus_positive
    $ cam25_foco(0.52, 0.32, z=1.18, t=2.4)
    joice "Falando em peça, a alça do seu colete tá por um fio. Eu tenho agulha na bolsa. Posso?"
    "{i}Ele nem precisa tirar o colete. Três minutos depois, a alça está firme e [NOME_JOICE] corta a linha.{/i}"
    show joice campus_neutral
    joice "Alça esquerda, costurada com linha dupla. Puxa pra ver se prendeu."
    show co_solicitante retorno_positive at g1_pe(1180, 0.62)
    $ cam25_sai(1.8)
    co_solicitante "Prendeu! Isso, sim, é um chamado bem fechado."
    "{i}[NOME_CO_SOLICITANTE] volta para o trânsito. Você acompanha [NOME_JOICE] até o metrô.{/i}"
    $ joice_projeto_guardar("corporativo")
    jump joice_projeto_fim


# Devolve a cena limpa; quem chamou segue para o fechamento da semana.
label joice_projeto_fim:
    $ cam25_sai(0)
    $ set_available("all")
    $ disponivel_joice = True
    stop music fadeout 1.5
    scene black
    with fade
    return
