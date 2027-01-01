# Encontros que continuam uma conversa anterior com a gente da cidade.
# Cada um abre com a pessoa vista de passagem; quem joga decide se para, se pede uma opinião ou se segue.
# Quem só acena devolve "passou": a conversa continua disponível (ver im_executar).

label gente_parada(cid):
    $ renpy.dynamic("gp_opiniao", "gp_texto")
    while True:
        $ gp_opiniao = gente_opiniao(cid)
        $ gp_texto = gp_opiniao[0] if gp_opiniao else ""
        menu (tipo="conversa"):
            "Parar para conversar":
                return "conversa"
            "Pedir uma opinião: [gp_texto!t]" if gp_opiniao:
                call expression gp_opiniao[1] from _gente_parada_opiniao
                $ gente_marcar("opiniao_" + cid)
                $ convivencia_trocar(cid)
            "Acenar e seguir":
                "{i}Você acena e segue caminho.{/i}"
                return "passou"


# Depois da conversa: o recado que a pessoa tem a ver, o convite para o jogo e, nos encontros antigos, a opinião.
label gente_assuntos(cid, opiniao=True, retomada=False):
    $ renpy.dynamic("ga_recado", "ga_opiniao", "ga_texto", "ga_nome", "ga_torcida")
    $ ga_recado = gente_recado(cid)
    if gente_lembra_do_jogo(cid):
        call gente_recado_jogo from _gente_assuntos_jogo
        # Nos outros encontros a conversa já teve a vez de quem joga.
        if retomada and cid != "favor_sergio" and not ga_recado:
            $ ga_nome = im_nome(cid)
            menu (tipo="conversa"):
                "Eu iria de novo":
                    "{i}Vocês refazem o melhor lance com as mãos.{/i}"
                "Ainda bem que foi um jogo só":
                    "{i}[ga_nome] ri e concorda.{/i}"
    if ga_recado:
        call expression ga_recado from _gente_assuntos_recado
    if gente_pode_convidar(cid):
        $ ga_torcida = cid == "joice" and len(gente_em_campo()) >= GENTE_VAGAS
        menu (tipo="conversa"):
            "Chamar pra torcer com a gente" if ga_torcida:
                call gente_convite(cid) from _gente_assuntos_torcida
            "Chamar pro jogo do sábado da semana que vem" if not ga_torcida and im_semana_atual == 5:
                call gente_convite(cid) from _gente_assuntos_convite_antes
            "Chamar pro jogo deste sábado" if not ga_torcida and im_semana_atual != 5:
                call gente_convite(cid) from _gente_assuntos_convite
            "Não vou chamar agora":
                "{i}Você resolve deixar o convite pra depois. Por enquanto, o jogo fica fora da conversa.{/i}"
    $ ga_opiniao = gente_opiniao(cid) if opiniao else None
    if ga_opiniao:
        $ ga_texto = ga_opiniao[0]
        menu (tipo="conversa"):
            "Pedir uma opinião: [ga_texto!t]":
                call expression ga_opiniao[1] from _gente_assuntos_opiniao
                $ gente_marcar("opiniao_" + cid)
            "Deixar a pergunta para outro dia":
                "{i}Você guarda a pergunta e deixa a conversa seguir.{/i}"
    return


# Quem já conversou com você volta ao mesmo lugar só para o assunto que ficou pendente.
label gente_retomada(encontro):
    $ renpy.dynamic("gr_nome", "gr_outro")
    $ gr_nome = im_nome(encontro["cid"])
    if encontro["poi"] == "favor_galeria_balcao":
        $ g3_plano("favor_galeria_balcao_g3")
        $ favor_historia_pessoa("sergio", "retorno_neutral", lugar=SERGIO_BALCAO)
    if encontro.get("junto"):
        $ gr_outro = im_nome(encontro["junto"][0])
        $ config.show(npc_sprite(encontro["junto"][0], "neutral"), at_list=[g2_passeio_lugar_ao_lado(encontro["id"], -280)])
        "{i}[gr_nome] e [gr_outro] estão no mesmo lugar da outra vez e abrem espaço para você.{/i}"
    elif encontro["id"] == "rafa_cozinha":
        "{i}[gr_nome] está na cozinha outra vez e cumprimenta você.{/i}"
    else:
        "{i}[gr_nome] está no mesmo lugar da outra vez e cumprimenta você.{/i}"
    menu (tipo="conversa"):
        "Parar um minuto":
            return
        "Acenar e seguir":
            "{i}Você acena e segue caminho.{/i}"
            return "passou"


# ---------------- Seu Ivo: a árvore tem nome ----------------

label convivencia_ivo_amendoeira:
    "{i}[NOME_SAUDE_NPC_IVO] está de pé perto do banco de sempre, com o boné na mão. Levanta dois dedos quando você passa.{/i}"
    call gente_parada("saude_npc_ivo") from _gente_ivo_amendoeira
    if _return == "passou":
        return "passou"
    show expression npc_sprite("saude_npc_ivo", "positive") as saude_npc_ivo
    saude_npc_ivo "Descobri o nome da árvore! É amendoeira. Um tempão chamando de “a da sombra boa”, e ela tinha nome."
    $ g2_passeio_camera("ivo_amendoeira", 1)
    menu (tipo="conversa"):
        "Quem contou?":
            show expression npc_sprite("saude_npc_ivo", "neutral") as saude_npc_ivo
            saude_npc_ivo "O rapaz que varre aqui. Sabia desde sempre. É que ninguém perguntava."
        "Agora dá para procurar depois":
            saude_npc_ivo "Dá. Mas acho que eu vou continuar chamando de sombra boa. Já peguei amizade."
    $ g2_passeio_camera("ivo_amendoeira", 2)
    saude_npc_ivo "Senta um pouquinho. Hoje o banco tá vazio."
    return


label gente_opiniao_ivo:
    show expression npc_sprite("saude_npc_ivo", "thinking") as saude_npc_ivo
    "{i}Você pergunta o que ele acharia de uma ficha que lembrasse o que a pessoa já contou no ambulatório.{/i}"
    saude_npc_ivo "Acho bom. Contar uma vez que meu irmão morreu já custa. Contar toda vez que muda quem tá no balcão, aí ninguém merece."
    menu (tipo="conversa"):
        "Posso levar essa ideia para o pessoal do projeto?":
            $ gente_marcar("ficha_ivo")
            saude_npc_ivo "Pode levar pro seu pessoal. Só não precisa dizer o nome."
        "Sinto muito pelo seu irmão":
            show expression npc_sprite("saude_npc_ivo", "neutral") as saude_npc_ivo
            saude_npc_ivo "Obrigado. Ele ia gostar desse banco."
    return


# ---------------- Ítalo e Rayane no bandejão ----------------

label convivencia_primos_bandejao:
    show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane at g2_passeio_lugar_ao_lado("primos_bandejao", -280)
    "{i}[NOME_ST_NPC_ITALO] está na fila com o caderno aberto, lendo em pé. [NOME_ST_NPC_RAYANE] empurra a bandeja dele junto com a dela.{/i}"
    call gente_parada("st_npc_italo") from _gente_primos_bandejao
    if _return == "passou":
        hide st_npc_rayane
        return "passou"
    show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane
    st_npc_rayane "Conta! Ele fez a pergunta na aula."
    show expression npc_sprite("st_npc_italo", "positive") as st_npc_italo
    st_npc_italo "Fiz metade. Mas a professora entendeu e respondeu até a outra metade."
    $ g2_passeio_camera("primos_bandejao", 1)
    menu (tipo="conversa"):
        "Que pergunta era?":
            show expression npc_sprite("st_npc_italo", "neutral") as st_npc_italo
            st_npc_italo "Se podia usar calculadora. Eu sei, eu sei. Mas todo mundo queria saber e ninguém perguntava!"
        "E a próxima?":
            st_npc_italo "A próxima eu levo escrita."
            st_npc_rayane "Eu levo o celular e gravo a cara dele."
    $ g2_passeio_camera("primos_bandejao", 2)
    st_npc_rayane "Anda, primo! A fila já andou e eu aqui empurrando tua bandeja. Quero pegar meu feijão!"
    return


label gente_opiniao_italo:
    show expression npc_sprite("st_npc_italo", "thinking") as st_npc_italo
    "{i}Você mostra a tela do GranaGo no celular, com gastos inventados. Ele aproxima o rosto.{/i}"
    st_npc_italo "“Total do mês”. Tá, mas é o que eu gastei ou o que sobrou? Porque, dependendo, eu fico feliz ou fico sem almoço."
    st_npc_rayane "E no meu celular a palavra “total” nem cabe. Tá escrito “tota”."
    menu (tipo="conversa"):
        "É o que você gastou":
            st_npc_italo "Então escreve “gastou”. Eu olho isso na fila, com pressa."
        "Qual dos dois você queria ver?":
            st_npc_italo "O que sobrou. É o que eu procuro antes de pegar a bandeja."
    return


# ---------------- Joana: o cineclube é dela ----------------

label convivencia_joana_sessao:
    "{i}[NOME_ST_NPC_JOANA] está no saguão com um fone pequeno na mão. No aviso da sessão está escrito ‘com audiodescrição’.{/i}"
    call gente_parada("st_npc_joana") from _gente_joana_sessao
    if _return == "passou":
        return "passou"
    show expression npc_sprite("st_npc_joana", "positive") as st_npc_joana
    st_npc_joana "Vim testar o fone. Da última vez me deram um sem pilha e um sorriso."
    $ g2_passeio_camera("joana_sessao", 1)
    menu (tipo="conversa"):
        "Posso assistir com você?":
            st_npc_joana "Pode. Só não fica cochichando no meu ouvido o que tá passando na tela. Já tem uma moça no fone fazendo isso, e ela ensaiou."
            call gente_joana_na_sala from _gente_joana_na_sala
        "E quando a descrição é ruim?":
            show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana
            st_npc_joana "Tiro o fone e brigo com o filme por minha conta. Uma vez disseram “ela sorri de um jeito triste”. Me fala que ela sorriu, que a tristeza eu decido!"
            $ g2_passeio_camera("joana_sessao", 2)
            st_npc_joana "Vou entrar. Eu gosto da terceira fileira. Dali a tela vira uma luz grande, e eu gosto de luz grande."
    return


label gente_joana_na_sala:
    $ cam25_sai(0)
    hide st_npc_joana
    scene bg favor_cine_sala_escura
    with corte_de_plano
    "{i}A luz apaga para um trechinho de teste. Ela te empresta um lado do fone. No meio de um silêncio, a voz diz: “Uma mulher atravessa a cozinha com uma chave na mão.”{/i}"
    menu (tipo="conversa"):
        "Fechar os olhos e só ouvir":
            "{i}Você monta a cozinha inteira na cabeça e só abre os olhos quando a música sobe.{/i}"
            st_npc_joana "De que cor era a sua cozinha? A minha era azul. Ninguém falou cor nenhuma."
        "Comparar a voz com a imagem":
            "{i}A voz fala da chave. Na parede da cozinha tem um relógio parado, e dele ninguém fala. Quando o trecho acaba, você conta.{/i}"
            st_npc_joana "Tinha um relógio parado? E não me falaram? Deixa comigo, tem uma caixinha de sugestões na porta."
    $ im_mostrar_local({"poi": "favor_cine_foyer"})
    show expression npc_sprite("st_npc_joana", "positive") as st_npc_joana at g2_passeio_lugar("joana_sessao")
    with corte_de_plano
    $ g2_passeio_camera("joana_sessao", 0)
    st_npc_joana "Agora vou pegar meu lugar. Se ficar, me espera na saída?"
    return


label convivencia_joana_livro:
    "{i}[NOME_ST_NPC_JOANA] está com o livro bem perto do rosto. Vira a página, volta, e vira de novo.{/i}"
    call gente_parada("st_npc_joana") from _gente_joana_livro
    if _return == "passou":
        return "passou"
    st_npc_joana "Lembra daquele livro que eu tava lendo aqui? Pois o moço fez uma besteira das grandes e até agora não pediu desculpa."
    $ g2_passeio_camera("joana_livro", 1)
    menu (tipo="conversa"):
        "Ainda?":
            show expression npc_sprite("st_npc_joana", "thinking") as st_npc_joana
            st_npc_joana "Já faz oitenta páginas! Eu, no lugar dela, tinha mudado de cidade."
        "Quer uma indicação pra depois?":
            show expression npc_sprite("st_npc_joana", "positive") as st_npc_joana
            st_npc_joana "Quero! Agora eu fiquei curiosa. Qual foi o último livro que você leu e pensou “esse eu não indico pra ninguém”?"
    $ g2_passeio_camera("joana_livro", 2)
    st_npc_joana "Agora me dá licença, que faltam duas páginas."
    return


label gente_opiniao_joana:
    "{i}Você manda a imagem do aviso do campeonato. Ela põe o celular no ouvido e espera.{/i}"
    show expression npc_sprite("st_npc_joana", "neutral") as st_npc_joana
    st_npc_joana "O leitor leu “imagem”. Só isso. O jogo é na imagem? Se tem hora e lugar, escreve a hora e o lugar."
    menu (tipo="conversa"):
        "Vou mandar o horário por escrito":
            st_npc_joana "E o lugar, hein? Ainda não aprendi a adivinhar o bairro."
        "Posso te ligar pra contar?":
            st_npc_joana "Pode. E quem mais recebeu só a foto?"
    return


# ---------------- Sérgio no balcão ----------------

label convivencia_sergio_moldura:
    # O balcão tem um plano próprio, com o tampo na frente dele; convivencia_encontro volta ao do lugar.
    $ g3_plano("favor_galeria_balcao_g3")
    $ favor_historia_pessoa("sergio", "retorno_neutral", lugar=SERGIO_BALCAO)
    $ g2_passeio_camera("sergio_moldura", 0)
    "{i}[NOME_FAVOR_SERGIO] segura uma moldura contra a luz e conversa baixinho com a emenda.{/i}"
    call gente_parada("favor_sergio") from _gente_sergio_moldura
    if _return == "passou":
        return "passou"
    $ favor_historia_pessoa("sergio", "retorno_positive", lugar=SERGIO_BALCAO)
    favor_sergio "O moço quer que eu esconda a emenda. Vinte anos sem um arranhão. Justo agora que ela tem história!"
    $ g2_passeio_camera("sergio_moldura", 1)
    menu (tipo="conversa"):
        "E você vai esconder?":
            $ favor_historia_pessoa("sergio", "retorno_neutral", lugar=SERGIO_BALCAO)
            favor_sergio "Pedi pra ele pensar. Ele deixou a moldura aqui, e quem deixa já tá quase aceitando."
        "Eu deixava aparecer":
            favor_sergio "Tá vendo? Eu também."
    $ g2_passeio_camera("sergio_moldura", 2)
    favor_sergio "Se ele não vier até sexta, eu ligo."
    return


# ---------------- Nina no foyer ----------------

label convivencia_nina_titulo:
    "{i}[NOME_FAVOR_NINA] lê a programação do cineclube inteira, de cima a baixo, e recomeça.{/i}"
    call gente_parada("favor_nina") from _gente_nina_titulo
    if _return == "passou":
        return "passou"
    $ gente_nina("explicando")
    favor_nina "Hoje eu escolho o filme pelo título mais comprido. Se for ruim, pelo menos o título rendeu."
    $ g2_passeio_camera("nina_titulo", 1)
    menu (tipo="conversa"):
        "Já deu certo alguma vez?":
            $ gente_nina("reacao")
            favor_nina "Uma. E a pior sessão da minha vida também foi assim, então tá empatado."
        "Posso ir junto?":
            $ gente_nina("reacao")
            favor_nina "Pode! Mas ninguém comenta durante. Depois, a gente fala até o ônibus chegar."
    $ g2_passeio_camera("nina_titulo", 2)
    favor_nina "Achei um com onze palavras e uma vírgula. Vai ser esse."
    return


label gente_opiniao_nina:
    $ gente_nina("reacao")
    favor_nina "Ah, não! Hoje eu tô de folga de ser manequim. Segunda eu te conto até o que achei do botão."
    menu (tipo="conversa"):
        "Então me indica um filme":
            if "favor_cine" in plano_nome():
                favor_nina "Hoje eu tô escolhendo pelo título. Vai por sua conta."
            else:
                favor_nina "Hoje eu não escolho nada. Vai por sua conta."
        "Deixo pra segunda":
            favor_nina "Depois do café, por favor."
    $ gente_nina("neutral")
    return


# ---------------- Seu Ademar e a altura do quadro ----------------

label convivencia_ademar_quadro:
    "{i}Na padaria, [NOME_FAVOR_ADEMAR] encosta a mão na parede, na altura dos olhos. Balança a cabeça.{/i}"
    call gente_parada("favor_ademar") from _gente_ademar_quadro
    if _return == "passou":
        return "passou"
    show favor_ademar alternativo_explicando
    with dissolve
    favor_ademar "Levei a mais clara! Pendurei na altura do olho. Aí minha filha falou que era na altura do meu olho, não do dela."
    $ g2_passeio_camera("ademar_quadro", 1)
    menu (tipo="conversa"):
        "E onde ficou, no fim?":
            show favor_ademar alternativo_reacao
            favor_ademar "No meio. Ninguém enxerga direito, mas também ninguém briga."
        "O sol da manhã bate nela?":
            show favor_ademar alternativo_reacao
            favor_ademar "Bate, rapidinho. Eu já levanto pra ver."
    $ g2_passeio_camera("ademar_quadro", 2)
    favor_ademar "Bom, deixa eu pegar meu pão. Minha filha tá esperando."
    return


label gente_opiniao_ademar:
    "{i}Você mostra o cartaz do campeonato no celular. Ele estica o braço para enxergar melhor.{/i}"
    show favor_ademar alternativo_explicando
    with dissolve
    favor_ademar "Tá bonito. Agora, onde é? ... Ah, aqui embaixo. Se eu tive que procurar, o ônibus já passou."
    menu (tipo="conversa"):
        "Vou pedir para subirem o endereço":
            favor_ademar "Pede, sim. E olha… põe ali o ponto onde eu desço do ônibus. Aí eu já sei chegar."
        "O senhor gosta de ver jogo também?":
            show favor_ademar alternativo_reacao
            favor_ademar "Gosto de ver no cinema. Passava futebol antes do filme, com a bola enorme na tela."
    show favor_ademar alternativo_neutral
    return


# ---------------- Nara: uma janela emprestada ----------------

label convivencia_nara_janela_1:
    "{i}[NOME_FAVOR_NARA] conta as janelas do prédio em frente, com o lápis no ar. Tem tinta violeta na unha de novo.{/i}"
    call gente_parada("favor_nara") from _gente_nara_janela_1
    if _return == "passou":
        return "passou"
    $ g2_passeio_camera("nara_janela_1", 1)
    call gente_nara_pedido from _gente_nara_pedido_galeria
    $ g2_passeio_camera("nara_janela_1", 2)
    favor_nara "Agora não fica reparando nela, senão você muda alguma coisa de lugar."
    return


label gente_nara_pedido:
    $ renpy.dynamic("gn_janela")
    favor_nara "Posso te pedir uma janela? É pro zine novo. Pode ser qualquer uma que você viu essa semana."
    menu (tipo="conversa"):
        "A do meu quarto, de noite":
            $ gn_janela = "quarto"
            favor_nara "A sua? Nossa, que honra! Não me conta como é. Eu desenho, e você me diz o que eu errei."
        "A do ônibus, na chuva":
            $ gn_janela = "onibus"
            favor_nara "Janela que anda! Pronto, agora eu vou ter que pegar ônibus na chuva só pra ver."
        "A do trabalho, quando todo mundo já foi":
            $ gn_janela = "trabalho"
            favor_nara "Acesa e sem ninguém? Adorei. Não me fala o andar, deixa eu errar por minha conta."
    $ gente_nara = dict(gente_nara, janela=gn_janela)
    $ gente_marcar("nara_janela")
    # Na semana 7 não sobra outro encontro para desempatar o horário.
    if im_semana_atual == 7:
        favor_nara "Peraí, antes de eu grampear… Nessa janela aí, acabou de escurecer ou já tá bem tarde?"
        menu (tipo="conversa"):
            "Logo que escurece":
                $ gente_nara = dict(gente_nara, hora="cedo")
                favor_nara "Então ainda tem um azul lá fora. Dá pra fazer!"
            "Bem tarde, com o reflexo no vidro":
                $ gente_nara = dict(gente_nara, hora="tarde")
                favor_nara "A difícil, né? Tá bom. Eu treino o reflexo."
        $ gente_marcar("nara_hora")
    return


label convivencia_nara_janela_2:
    $ renpy.dynamic("gn_iara")
    # Quem entra na conversa também ocupa uma das duas vagas da tarde.
    $ gn_iara = gente_viveu("varal_chuva", "preparar") and gente_livre("favor_iara") and convivencia_cabe(("favor_nara", "favor_iara"))
    if gn_iara:
        show favor_iara alternativo_neutral at g2_passeio_lugar_ao_lado("nara_janela_2", -320)
        with dissolve
        "{i}[NOME_FAVOR_NARA] e [NOME_FAVOR_IARA] seguram a mesma folha, uma de cada lado. Pararam de puxar quando viram você.{/i}"
    else:
        "{i}[NOME_FAVOR_NARA] segura duas folhas, uma em cada mão, e olha de uma para a outra.{/i}"
    call gente_parada("favor_nara") from _gente_nara_janela_2
    if _return == "passou":
        hide favor_iara
        return "passou"
    $ g2_passeio_camera("nara_janela_2", 1)
    if gn_iara:
        $ convivencia_trocar("favor_iara")
        favor_nara "Ainda bem que você chegou! É a sua janela, então você desempata. Eu desenhei logo que escurece. Lá fora ainda tem um azul."
        show favor_iara alternativo_explicando
        favor_iara "E eu acho que é bem mais tarde. De madrugada o vidro vira espelho, aparece quem tá olhando. Eu fotografei a minha assim."
    else:
        favor_nara "Ainda bem que você chegou! Fiz a sua janela duas vezes. Numa, acabou de escurecer. Na outra é bem tarde, e o vidro virou espelho."
        favor_nara "Não consigo jogar nenhuma fora. Você que viu: qual das duas?"
    menu (tipo="conversa"):
        "Logo que escurece":
            $ gente_nara = dict(gente_nara, hora="cedo")
            if gn_iara:
                favor_nara "Ganhei! Quer dizer, a gente nem apostou."
                show favor_iara alternativo_reacao
                favor_iara "Não faz mal. Eu fotografo a minha versão, e depois a gente vê quem passou mais frio na janela."
            else:
                favor_nara "Ufa! O reflexo da outra tava com cara de fantasma."
        "Bem tarde, com o reflexo no vidro":
            $ gente_nara = dict(gente_nara, hora="tarde")
            if gn_iara:
                show favor_iara alternativo_reacao
                favor_iara "Eu falei!"
                favor_nara "Falou. Agora me ajuda com o reflexo, que o meu sempre sai com cara de fantasma."
            else:
                favor_nara "A difícil, né? Tá bom. Eu refaço esse reflexo até parar de parecer fantasma."
    $ gente_marcar("nara_hora")
    $ g2_passeio_camera("nara_janela_2", 2)
    favor_nara "Daqui a pouco eu tô grampeando. Se eu disser que só falta um desenho, não acredita."
    hide favor_iara
    return


label convivencia_nara_janela_3:
    $ renpy.dynamic("gn_janela", "gn_titulo", "gn_luz")
    $ gn_janela = gente_nara.get("janela", "quarto")
    $ gn_titulo = GENTE_JANELAS[gn_janela][1]
    "{i}[NOME_FAVOR_NARA] aperta contra o peito um monte de zines recém-grampeados. Um deles já está separado, com um clipe.{/i}"
    call gente_parada("favor_nara") from _gente_nara_janela_3
    if _return == "passou":
        return "passou"
    $ favor_historia_pessoa("nara", "retorno_positive", lugar=g2_passeio_lugar("nara_janela_3"))
    if not gente_nara.get("hora"):
        favor_nara "Você não apareceu pra desempatar. Acabei ficando com a do comecinho da noite. Quer ver?"
    favor_nara "Saiu! Grampeei torto, mas saiu. A sua janela tá na página do meio. Olha com calma, porque eu devo ter errado alguma coisa."
    $ g2_passeio_camera("nara_janela_3", 1)
    if gente_nara.get("hora") == "tarde":
        $ gn_luz = __("No vidro aparece, bem de leve, o reflexo de alguém.")
    else:
        $ gn_luz = __("Lá fora ainda sobrou um resto de azul.")
    if gn_janela == "onibus":
        "{i}O título é ‘[gn_titulo!t]’. Os pingos correm para trás no vidro, e uma placa de rua passa escrita ao contrário. [gn_luz]{/i}"
        menu (tipo="conversa"):
            "A placa. De dentro do ônibus dá para ler":
                favor_nara "Ai, é verdade! Eu desenhei como se eu estivesse na calçada, tomando chuva."
            "Os pingos. Com o ônibus parado, eles descem retos":
                favor_nara "Então esse ônibus tá andando, e tá na hora. Viu como eu fui otimista?"
            "Não achei erro nenhum":
                favor_nara "Nenhum? Poxa, eu tinha deixado a placa de propósito. Mentira, eu acabei de ver."
    elif gn_janela == "trabalho":
        "{i}O título é ‘[gn_titulo!t]’. São três mesas vazias, uma luminária acesa e um casaco esquecido na cadeira. [gn_luz]{/i}"
        menu (tipo="conversa"):
            "O casaco. Com esse calor, ninguém leva casaco":
                favor_nara "Mas e o ar-condicionado? Todo escritório que eu conheço tem uma pessoa de casaco. Vou manter!"
            "A luminária. A última luz a apagar é a do corredor":
                favor_nara "Olha, essa eu nunca ia saber. Adorei. No próximo eu desenho o corredor."
            "Não achei erro nenhum":
                favor_nara "Nenhum? Então alguém esqueceu mesmo um casaco lá. Avisa!"
    else:
        "{i}O título é ‘[gn_titulo!t]’. Tem um copo d’água na beira da mesa e um gato andando no muro. [gn_luz]{/i}"
        menu (tipo="conversa"):
            "O copo. Eu não deixo copo perto do computador":
                favor_nara "Que pessoa organizada! Eu deixo três. Desenhei o meu copo na sua mesa, desculpa."
            "O gato. Ali nunca passou gato":
                favor_nara "Ainda não passou. Quando passar, você lembra que eu avisei."
            "Não achei erro nenhum":
                favor_nara "Nenhum? Nem o gato? Eu inventei esse gato inteiro!"
    $ g2_passeio_camera("nara_janela_3", 2)
    if gente_viveu("varal_chuva", "preparar"):
        favor_nara "Esse com o clipe é da Iara. Ela já veio buscar um, e agora quer outro pra mãe."
    else:
        favor_nara "Vou deixar uns aqui na galeria, pra quem quiser levar."
    return


label gente_opiniao_nara:
    "{i}Você abre no celular uma tela com uma ilustração grande e um botão pequeno.{/i}"
    favor_nara "Meu olho foi direto no desenho e demorou pra achar o botão. Eu tirava o desenho. E olha que eu adoro desenho!"
    menu (tipo="conversa"):
        "E se o botão crescer?":
            favor_nara "Aí pode ficar. Não precisa ser do tamanho da página, só não pode sumir."
        "Você tiraria mesmo o desenho?":
            favor_nara "Dessa tela, sim. Me dá ele que eu acho outro lugar."
    return


# ---------------- A turma de Antônio ----------------

label convivencia_academia_turma:
    $ renpy.dynamic("gt_guto", "gt_rayane")
    # Quem entra na conversa também ocupa uma das duas vagas da tarde, então vem um de cada vez.
    $ gt_rayane = current_route() == "startup" and gente_livre("st_npc_rayane") and convivencia_cabe(("favor_malu", "st_npc_rayane"))
    $ gt_guto = not gt_rayane and gente_livre("favor_guto") and convivencia_cabe(("favor_malu", "favor_guto"))
    if gt_guto:
        show favor_guto alternativo_neutral at g2_passeio_lugar_ao_lado("academia_turma", 420)
    if gt_rayane:
        show expression npc_sprite("st_npc_rayane", "neutral") as st_npc_rayane at g2_passeio_lugar_ao_lado("academia_turma", -430)
    "{i}[NOME_FAVOR_MALU] recebe a turma na porta do salão. Uma senhora pendura a bolsa no braço dele, por engano, e ele deixa.{/i}"
    call gente_parada("favor_malu") from _gente_academia_turma
    if _return == "passou":
        hide favor_guto
        hide st_npc_rayane
        return "passou"
    favor_malu "Ainda faltam quinze minutos pra aula. Quer esperar aqui com a gente? O pessoal chega cedo assim pra bater papo antes de aquecer."
    $ g2_passeio_camera("academia_turma", 1)
    if gt_guto:
        $ convivencia_trocar("favor_guto")
        show favor_guto alternativo_explicando
        favor_guto "Eu só vim trazer minha vizinha. Aí me deram um bastão, e agora parece que eu tô matriculado."
    if gt_rayane:
        $ convivencia_trocar("st_npc_rayane")
        show expression npc_sprite("st_npc_rayane", "positive") as st_npc_rayane
        st_npc_rayane "Eu vim aprender a dar aula. Hoje eu só conto as repetições, e já me perdi duas vezes."
    if not gt_guto and not gt_rayane:
        favor_malu "Outro dia um senhor veio só reclamar da música. Ficou até o fim e pediu pra repetir."
    menu (tipo="conversa"):
        "Posso ajudar a arrumar o salão?":
            favor_malu "Pode! Um apoio pra cada pessoa, encostado na parede. Se alguém puxar assunto, já era, você não sai mais daqui."
        "Fico olhando daqui da porta":
            favor_malu "Fica à vontade. Tem gente na turma que começou assim mesmo, do lado de fora."
    $ g2_passeio_camera("academia_turma", 2)
    favor_malu "Vou entrar. Se você ouvir alguém contando alto, sou eu."
    hide favor_guto
    hide st_npc_rayane
    return
