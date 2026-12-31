label foto_retorno(indice_foto, pessoa):
    $ renpy.dynamic("foto_atual", "com_rosto", "pb", "detalhe", "corpo", "conhecido", "foto_hora")
    $ foto_atual = fotos_minhas.fotos[indice_foto]
    $ corpo = foto_atual.get("corpo", foto_atual["tags"])
    $ com_rosto = pessoa in foto_atual["rosto"]
    $ pb = foto_atual["filtro"] == "pb"
    $ detalhe = foto_atual["detalhe"]
    $ conhecido = foto_conhecido(foto_atual, pessoa)
    $ foto_hora = foto_atual["hora"]
    show screen foto_na_mao(foto_atual)
    if pessoa not in foto_atual["tags"] or pessoa not in ("joice", "npc_roommate", "st_mobile", "developer_coding", "co_dev"):
        jump expression "foto_mostra_" + pessoa
    if pessoa == "joice":
        "{i}Você mostra a foto para a [NOME_JOICE].{/i}"
        if not com_rosto:
            if foto_atual["lugar"] == __("Orla") and not corpo:
                joice "Não tem ninguém. Dá pra ver que o morro é torto mesmo."
            else:
                joice "Cadê minha cabeça? Ah, ficou do lado de fora."
        elif pb and detalhe == "muro":
            joice "Em preto e branco o vestido some. Mas olha a sombra no muro, ficou bonita."
        elif pb:
            joice "Olha como a luz bate no cabelo. Em preto e branco dá pra ver cada cacho."
        elif favor_historia_valor("foto_joice", "entrega_confirmada"):
            joice "Eu tava rindo de quê? Gostei. Olha, nessa eu tô de mão livre."
        else:
            joice "Eu tava rindo de quê? Gostei."
        menu (tipo="conversa"):
            "Só você viu essa" if foto_atual.get("so_com"):
                joice "Eu sei. Foi por isso que eu deixei."
            "Quer que eu te mande?" if not foto_atual.get("so_com"):
                $ foto_enviar(indice_foto, pessoa)
                joice "Quero. E não apaga a sua."
            "Posso pôr de papel de parede?":
                $ foto_usar_papel(indice_foto)
                if com_rosto:
                    joice "Pode. Mas aí toda vez que você olhar a hora vai me ver rindo de você."
                else:
                    joice "Pode. Meu rosto já ficou de fora mesmo."
    elif pessoa == "npc_roommate":
        "{i}Você vira o celular para o [NOME_NPC_ROOMMATE].{/i}"
        if not com_rosto:
            if foto_atual["lugar"] == __("Cozinha"):
                npc_roommate "Foto da cozinha limpa? Guarda, que isso é prova."
            else:
                npc_roommate "Ué, me cortou? Eu até fiz pose."
        elif pb:
            npc_roommate "Em preto e branco eu pareço meu avô. E ele se vestia melhor."
        elif detalhe == "pijama":
            npc_roommate "De pijama? Pô. Isso vai pro grupo da casa, né?"
        else:
            npc_roommate "Pô, isso vai pro grupo da casa, né?"
        menu (tipo="conversa"):
            "Fica só aqui":
                npc_roommate "Então manda só pra mim."
            "Já foi pro grupo":
                npc_roommate "Já vi. O [NOME_FAVOR_GUTO] fez figurinha."
    elif pessoa == "st_mobile":
        "{i}Você mostra a foto para o [NOME_ST_MOBILE].{/i}"
        if not com_rosto and pessoa in corpo:
            st_mobile "Só veio metade de mim. E eu acenei pra foto inteira."
        elif not com_rosto:
            if detalhe == "bolo":
                st_mobile "Cadê eu? Tá, o bolo saiu bem."
            else:
                st_mobile "Cadê eu? Pera. Só saiu o que tava atrás de mim?"
        elif pb:
            if detalhe == "bolo":
                st_mobile "Preto e branco? Aí o bolo perde a graça."
            else:
                st_mobile "Preto e branco? Ficou com cara de foto de banda."
        else:
            st_mobile "Pera, eu tô acenando pra quem? Ah, pra câmera. Eu aceno até pra elevador."
        menu (tipo="conversa"):
            "Quer uma sem acenar?" if com_rosto:
                st_mobile "Não dá. A mão vai sozinha."
            "Fica só aqui" if not com_rosto:
                pass
            "Mandar para ele":
                $ foto_enviar(indice_foto, pessoa)
                if detalhe == "bolo" and com_rosto:
                    st_mobile "Valeu! Vou pôr no perfil. Cortando o bolo, que ninguém pode saber."
                else:
                    st_mobile "Valeu! Já chegou aqui."
    elif pessoa == "developer_coding":
        "{i}Você mostra a foto para o [NOME_DEVELOPER_CODING].{/i}"
        if not com_rosto and pessoa in corpo:
            developer_coding "Sem a cabeça. Pelo menos a olheira não apareceu."
        elif not com_rosto:
            developer_coding "Eu tava aí. Tenho testemunha."
        elif pb:
            developer_coding "Preto e branco. Dá pra dizer que essa olheira é sombra."
        else:
            developer_coding "De primeira? Eu programo o timer pra tirar vinte e quatro e escolho uma."
        jump foto_responde_developer_coding
    elif pessoa == "co_dev":
        "{i}Você mostra a foto para o [NOME_CO_DEV].{/i}"
        if not com_rosto and pessoa in corpo:
            co_dev "Pra crachá essa não serve, né? Faltou a cara."
        elif not com_rosto:
            co_dev "Eu dei um passo pro lado e saí da foto inteira. Que talento."
        elif pb:
            co_dev "Em preto e branco parece que eu já tenho uns dez anos de firma."
        else:
            co_dev "Pera, volta um pouquinho. Essa ficou boa até pra pôr no crachá."
        jump foto_responde_co_dev
label foto_retorno_ouviu:
    hide screen foto_na_mao
    return True

label foto_retorno_fim:
    hide screen foto_na_mao
    return

# Quem não aparece na foto repara no que é do jeito dela ou dele. A última fala de cada bloco serve para
# qualquer imagem: não cita lugar, pessoa ou objeto que a pessoa possa não conhecer.

label foto_mostra_joice:
    "{i}Você mostra a foto para a [NOME_JOICE].{/i}"
    if conhecido:
        joice "Olha o seu colega de casa! Tem cara de quem ri antes de acabar a piada."
    elif foto_atual["rosto"]:
        joice "É gente do estágio? Fiquei com vontade de desenhar. Rosto novo é um perigo."
    elif pb:
        joice "Sem cor eu fico meio perdida. Aí começo a reparar no claro e no escuro, e gosto mais ainda."
    elif foto_atual["lugar"] == __("Orla"):
        joice "É a orla! Eu passo ali e nunca é da mesma cor."
    else:
        joice "Por que você parou justo aí? Eu ia olhar a cor primeiro, e só depois ia ver o resto."
    menu (tipo="conversa"):
        "Tirei porque deu vontade":
            joice "É o melhor motivo. Eu levo meses pra admitir isso nos meus desenhos."
        "Quer desenhar?":
            joice "Quero. Já aviso que a minha sai torta de um jeito diferente."
    jump foto_retorno_ouviu

label foto_mostra_npc_roommate:
    "{i}Você vira o celular para o [NOME_NPC_ROOMMATE].{/i}"
    if conhecido:
        npc_roommate "É a [NOME_JOICE]! Você fala dela até lavando panela."
    elif foto_atual["rosto"]:
        npc_roommate "É o pessoal do estágio? Ninguém aí tem cara de quem lava a própria caneca."
    elif foto_atual["lugar"] == __("Cozinha"):
        npc_roommate "A nossa cozinha sem mim. Repara como ela fica triste."
    else:
        npc_roommate "Pô, ficou bonita. Eu tiro cem pra salvar uma, e essa uma é do meu pé."
    menu (tipo="conversa"):
        "Vai pra geladeira?":
            npc_roommate "Vai. Do lado das contas, pra dar uma animada."
        "Fica só no celular":
            npc_roommate "Tá, tá. Mas geladeira nunca ficou sem bateria."
    jump foto_retorno_ouviu

label foto_mostra_developer_ai:
    "{i}Você passa o celular para o [NOME_DEVELOPER_AI].{/i}"
    if com_rosto:
        developer_ai "Olha eu! Eu tava no meio de uma ideia. Ou de um biscoito."
    elif conhecido:
        developer_ai "Olha [conhecido]! Isso vira figurinha fácil. Com autorização, claro."
    else:
        developer_ai "Será que um modelo adivinha o que é isso aqui? Ele ia errar com uma confiança!"
    menu (tipo="conversa"):
        "Quer tirar uma também?":
            developer_ai "Bora! Mas eu tiro dez e me apaixono pelas dez."
        "Vou guardar essa":
            developer_ai "Guarda. Daqui a um mês a gente ri dela de novo."
    jump foto_retorno_ouviu

label foto_mostra_developer_requirements:
    "{i}Você mostra a foto para a [NOME_DEVELOPER_REQUIREMENTS].{/i}"
    if com_rosto:
        developer_requirements "Essa sou eu ouvindo ou esperando a minha vez de falar? Eu queria saber a diferença."
    elif conhecido:
        developer_requirements "Olha [conhecido]! Foi antes ou depois da reunião? A cara muda bastante."
    else:
        developer_requirements "Se você não me dissesse nada, eu ia perguntar o que aconteceu um minuto antes."
    menu (tipo="conversa"):
        "Nada de mais. Eu só gostei":
            developer_requirements "Então já está respondido. Essa foi fácil."
        "Pergunta, que eu conto":
            developer_requirements "Depois, com café. Uma pergunta minha sempre puxa outra."
    jump foto_retorno_ouviu

label foto_mostra_developer_coding:
    "{i}Você mostra a foto para o [NOME_DEVELOPER_CODING].{/i}"
    if conhecido:
        developer_coding "[conhecido] de olho aberto. Já é mais do que eu consigo de primeira."
    else:
        developer_coding "Deixa eu ver. Foco, luz, horizonte. Eu ia parar no foco."
label foto_responde_developer_coding:
    menu (tipo="conversa"):
        "Quer que eu tire uma sua?":
            developer_coding "Pode. Conta até três, que no dois eu pisco."
        "Vou guardar essa":
            developer_coding "Guarda. Só não usa em slide de reunião."
    jump foto_retorno_ouviu

label foto_mostra_developer_management:
    "{i}Você mostra a foto para o [NOME_DEVELOPER_MANAGEMENT].{/i}"
    if com_rosto:
        developer_management "Eu estava olhando o relógio? Ainda bem. Mantém a minha fama."
    elif conhecido:
        developer_management "[conhecido] sem pressa nenhuma. Guarda bem, que isso é raro em semana de entrega."
    else:
        developer_management "Tirada às [foto_hora], certinho. Se toda ata viesse com a hora, eu dormia melhor."
    menu (tipo="conversa"):
        "Foi rapidinho":
            developer_management "Rapidinho eu conheço. Vira meia hora quando ninguém olha."
        "Põe na agenda: tirar mais fotos":
            developer_management "Já pus. Sexta, às cinco, com lembrete. Eu levo isso a sério."
    jump foto_retorno_ouviu

label foto_mostra_developer_quality:
    "{i}Você mostra a foto para a [NOME_DEVELOPER_QUALITY].{/i}"
    if com_rosto:
        developer_quality "O meu cabelo não passou na inspeção. A foto passou."
    elif conhecido:
        developer_quality "Achei [conhecido]! E não achei defeito. Pra mim isso é quase um problema."
    else:
        developer_quality "Deixa eu olhar canto por canto. Costume, né? Todo mundo olha o meio, e o erro mora na beirada."
    menu (tipo="conversa"):
        "Olha de novo":
            developer_quality "Olhei. Continua boa. Vou parar antes que eu ache alguma coisa."
        "Essa é só pra lembrar":
            developer_quality "Então está aprovada. Lembrança não precisa de critério de aceite."
    jump foto_retorno_ouviu

label foto_mostra_developer_project:
    "{i}Você mostra a foto para o [NOME_DEVELOPER_PROJECT].{/i}"
    if com_rosto:
        developer_project "Eu saí bem. Confira se não trocaram o arquivo."
    elif conhecido:
        developer_project "[conhecido]. Escreva o nome e a data. Todo mundo acha que não vai esquecer um rosto."
    else:
        developer_project "Tem cópia? Se esse celular cair na água, a foto vai junto."
    menu (tipo="conversa"):
        "Só tem essa":
            developer_project "Então são zero cópias. Uma sozinha não conta."
        "Vou fazer uma cópia":
            developer_project "Hoje. 'Vou fazer' é o nome da maioria das fotos perdidas."
    jump foto_retorno_ouviu

label foto_mostra_developer_security:
    "{i}Você mostra a foto para o [NOME_DEVELOPER_SECURITY].{/i}"
    if com_rosto:
        developer_security "Eu não percebi você tirar. Vou ter que rever a minha atenção."
    elif conhecido:
        developer_security "[conhecido] sabe que está na foto? Se sabe, está ótima."
    else:
        developer_security "Primeiro eu olho o fundo: crachá, tela acesa, papel na mesa. Só depois eu vejo se ficou bonita."
    menu (tipo="conversa"):
        "E ficou bonita?":
            developer_security "Ficou. Demorei, mas cheguei."
        "Fica só no meu celular":
            developer_security "Com senha no aparelho, espero. Não precisa me dizer qual."
    jump foto_retorno_ouviu

label foto_mostra_developer_test:
    "{i}Você mostra a foto para o [NOME_DEVELOPER_TEST].{/i}"
    if com_rosto:
        developer_test "Esse sou eu? E por que eu tô com cara de quem vai abrir um chamado?"
    elif conhecido:
        developer_test "E se [conhecido] piscasse? E se passasse alguém na frente? Deu sorte, hein."
    else:
        developer_test "E se você desse um passo pro lado? E se esperasse dez minutos? Ia sair outra foto."
    menu (tipo="conversa"):
        "Quer testar?":
            developer_test "Quero. Você tira, eu anoto o que mudou."
        "Essa já está boa":
            developer_test "Tá bom. Eu paro na primeira que passa. Mentira, eu não paro."
    jump foto_retorno_ouviu

label foto_mostra_st_mentora:
    "{i}Você mostra a foto para a [NOME_ST_MENTORA].{/i}"
    if com_rosto:
        st_mentora "Eu tava falando de prazo, né? Dá pra ver na sobrancelha."
    elif conhecido:
        st_mentora "Olha [conhecido]! Isso explica a nossa semana melhor que o meu resumo."
    else:
        st_mentora "Me conta em uma frase por que você guardou essa. Uma só, vai."
    menu (tipo="conversa"):
        "A semana passou rápido":
            st_mentora "Passou mesmo. Boa frase. Fica com a foto."
        "Ainda não sei":
            st_mentora "Também vale. Se daqui a um mês você ainda olhar pra ela, aí você descobre."
    jump foto_retorno_ouviu

label foto_mostra_st_techlead:
    "{i}Você mostra a foto para o [NOME_ST_TECHLEAD].{/i}"
    if com_rosto:
        st_techlead "Veja bem. Eu saio com essa mesma cara desde o primeiro crachá."
    elif conhecido:
        st_techlead "Guarda essa de [conhecido]. Foto de equipe só fica boa uns anos depois."
    else:
        st_techlead "Quantas você tirou até chegar nessa? A que deu errado costuma ensinar mais."
    menu (tipo="conversa"):
        "Foi a primeira":
            st_techlead "Funcionou de primeira? Eu desconfio. Mas gostei."
        "Apaguei umas três":
            st_techlead "As erradas eu guardo. Um dia eu monto a exposição."
    jump foto_retorno_ouviu

label foto_mostra_st_mobile:
    "{i}Você mostra a foto para o [NOME_ST_MOBILE].{/i}"
    if conhecido:
        st_mobile "Olha [conhecido]! Pera, deixa eu dar zoom. Eu sempre dou zoom."
    else:
        st_mobile "Pera, deixa eu arrastar. Eu sempre acho que a foto continua pro lado. Nunca continua."
    menu (tipo="conversa"):
        "Pode mexer":
            st_mobile "Mexi. Agora só tem um quadradinho. Volta, volta."
        "Quer tirar uma também?":
            st_mobile "Quero! Mas eu tremo. Meu celular acha que eu tô dançando."
    jump foto_retorno_ouviu

label foto_mostra_st_qualidade:
    "{i}Você mostra a foto para a [NOME_ST_QUALIDADE].{/i}"
    if com_rosto:
        st_qualidade "Oxe, eu tava com essa cara? É a de quem tá esperando a pessoa achar o botão sozinha."
    elif conhecido:
        st_qualidade "Olha [conhecido]! Assim, sem fazer pose, a pessoa sai ela mesma."
    elif foto_atual["legenda"]:
        st_qualidade "Tem até legenda! Professora de Português repara, não tem jeito."
    else:
        st_qualidade "E a legenda? Sem legenda eu fico inventando a história sozinha."
    menu (tipo="conversa"):
        "Que história você inventaria?":
            st_qualidade "Era uma vez alguém que parou cinco minutos. Pronto. Nem precisa de final."
        "O que você escreveria embaixo?":
            st_qualidade "Só o dia. O resto a gente lembra olhando."
    jump foto_retorno_ouviu

label foto_mostra_st_ceo:
    "{i}Você mostra a foto para o [NOME_ST_CEO].{/i}"
    if com_rosto:
        st_ceo "Meu, essa ia no telão! Brincadeira. Quer dizer, só se vocês deixarem."
    elif conhecido:
        st_ceo "Olha [conhecido]! Isso abre uma apresentação: gente de verdade, sem gráfico nenhum."
    else:
        st_ceo "Meu, eu ficava dois minutos falando dessa foto. Ninguém me pediu, eu sei."
    menu (tipo="conversa"):
        "Dois minutos, valendo":
            st_ceo "Era... tá, acabou em dez segundos. A foto já falava."
        "Essa não vai pro palco":
            st_ceo "Combinado. No palco já tem coisa demais minha."
    jump foto_retorno_ouviu

label foto_mostra_st_estudante:
    "{i}Você mostra a foto para a [NOME_ST_ESTUDANTE].{/i}"
    if com_rosto:
        st_estudante "Égua, eu saí bem! E de graça. Tira outra."
    else:
        st_estudante "Bonita. E o melhor: não gastou nada."
    menu (tipo="conversa"):
        "Só gastou bateria":
            st_estudante "Bateria eu carrego na biblioteca. Também de graça."
        "Quer tirar uma também?":
            st_estudante "Quero, mas o meu celular tá cheio. Metade é foto de recibo."
    jump foto_retorno_ouviu

label foto_mostra_co_mentora:
    "{i}Você mostra a foto para a [NOME_CO_MENTORA].{/i}"
    if com_rosto:
        co_mentora "Eu estou com cara de quem vai perguntar pela ata. Provavelmente eu ia."
    elif conhecido:
        co_mentora "Gostei dessa de [conhecido]. Aqui a gente quase só tem foto de crachá."
    else:
        co_mentora "Eu sempre penso no que ficou de fora. Alguém escolheu esse pedaço, e foi você."
    menu (tipo="conversa"):
        "O resto não cabia":
            co_mentora "Nunca cabe. O bom é saber que você escolheu."
        "Quer saber o que ficou de fora?":
            co_mentora "Quero. Me conta no café, com calma."
    jump foto_retorno_ouviu

label foto_mostra_co_legado:
    "{i}Você mostra a foto para o [NOME_CO_LEGADO].{/i}"
    if com_rosto:
        co_legado "Olha eu aí. Mais um pouco e eu viro foto de corredor, daquelas com plaquinha."
    elif conhecido:
        co_legado "[conhecido]. Escreve o nome atrás. No celular não tem atrás, né? Então escreve em algum lugar."
    else:
        co_legado "Anota o dia dessa. Eu tenho foto que ninguém mais sabe dizer de quando é."
    menu (tipo="conversa"):
        "A data vai junto":
            co_legado "Aí sim. As minhas não tinham isso."
        "Você guarda muita foto?":
            co_legado "Uma gaveta. Cada uma leva meia hora pra contar, já aviso."
    jump foto_retorno_ouviu

label foto_mostra_co_dev:
    "{i}Você mostra a foto para o [NOME_CO_DEV].{/i}"
    if conhecido:
        co_dev "Essa de [conhecido] ficou boa! A minha ia sair com o dedo na frente."
    elif foto_atual["filtro"] == "normal":
        co_dev "E sem filtro! Eu ia passar duas noites escolhendo um."
    else:
        co_dev "São seis filtros, né? Eu ia testar os seis. Duas vezes."
label foto_responde_co_dev:
    menu (tipo="conversa"):
        "Foi no chute":
            co_dev "Os meus chutes vão na trave, pô."
        "Quer tirar uma também?":
            co_dev "Não me dá isso na mão, que eu não trabalho mais hoje."
    jump foto_retorno_ouviu

label foto_mostra_co_qualidade:
    "{i}Você mostra a foto para a [NOME_CO_QUALIDADE].{/i}"
    if com_rosto:
        co_qualidade "Eu estava esperando alguém me explicar uma exceção. Dá para ver."
    elif conhecido:
        co_qualidade "[conhecido] aparece, a data aparece. Como evidência, está aceita."
    else:
        co_qualidade "Tem data, lugar e hora. Já é mais completa que metade dos chamados."
    menu (tipo="conversa"):
        "Faltou alguma coisa?":
            co_qualidade "O nome de quem tirou. Esse eu já sei."
        "É só de lembrança":
            co_qualidade "Lembrança também se guarda direito. Pronto, sem ressalva."
    jump foto_retorno_ouviu

label foto_aviso(motivo):
    if motivo == "pedido":
        "{i}Você abaixa o celular e espera a pessoa passar.{/i}"
    elif motivo == "ficha":
        doutora_1 "Aqui não, por favor. A ficha está aberta na mesa."
    elif motivo == "restrita" and current_route() == "corporativo":
        co_solicitante "Foto aqui não pode. Tem senha colada em tudo que é canto. Isso também não podia."
    return
