# Roteiro aprovado: docs/roteiros/favores/15-campeonato-proposta.md.
# A entrada/saída comum conserva os contatos; nenhum estágio recebe pontos daqui.
label favor_historia_copa_aterro(etapa="combinar"):
    $ set_available("all")
    $ renpy.dynamic("_copa_cena_antes")
    $ _copa_cena_antes = favor_cena_guardar()
    if favor_estado("varal_chuva")["concluido"] and etapa != "conferir":
        show varal_exposicao behind copa_tomas, copa_danilo, copa_renato
    if etapa == "combinar":
        call copa_encontro_combinar
    elif etapa == "conferir":
        call copa_encontro_conferir
    elif etapa == "remarcar":
        call copa_encontro_remarcar
    elif etapa == "retorno":
        call copa_encontro_retorno
    else:
        return False
    $ _copa_resultado = _return
    $ cam25_corta()
    hide copa_tomas
    hide copa_danilo
    hide copa_renato
    hide copa_banco
    # Um save feito dentro desta conversa antes dos planos novos não traz a cena de antes.
    if getattr(store, "_copa_cena_antes", None):
        $ favor_cena_restaurar(_copa_cena_antes)
    hide screen copa_site
    hide varal_exposicao
    $ cg_retirar()
    return _copa_resultado

label copa_encontro_combinar:
    # Primeiro o abrigo, com os três chegando e o meio livre para a corda do varal.
    show copa_danilo a_papel at planos_pessoa(1310, 899, 0.44)
    show copa_renato a_notebook at planos_pessoa(400, 974, 0.52)
    show copa_tomas a_prancheta at planos_pessoa(1640, 1162, 0.72)
    $ cam25_foco(0.62, 0.36, 1.05, t=3.0)
    "{i}No abrigo do Aterro, Tomás, Danilo e Renato, que organizam uma copa amadora entre amigos, se juntam à mesa lateral.{/i}"
    "{i}Tomás vira a prancheta contra o vento. A outra ponta da folha levanta. Danilo segura o papel com a própria garrafa.{/i}"
    copa_tomas "Aí, ó! Campo reservado, folha reservada! Só falta reservar a minha tarde pra jogar!"
    call convivencia_trocar_contato("copa_tomas")
    # À mesa: Renato sentado ao notebook, Danilo na outra ponta e Tomás em pé deste lado. O meio
    # fica livre porque é ali que as respostas aparecem.
    $ g2_corte("copa_mesa")
    show copa_renato a_sentado at planos_pessoa(320, 850, 0.36)
    show copa_danilo a_papel at planos_pessoa(1525, 1085, 0.61)
    show copa_tomas a_prancheta at planos_pessoa(1765, 1285, 0.80) zorder 42
    with g2_entra
    $ cam25_foco(0.40, 0.42, 1.03, t=1.8)
    copa_renato "Calma, campeão. Qual dos dois sábados você reservou? O cartaz diz um dia e a página diz outro."
    call convivencia_trocar_contato("copa_renato")
    copa_tomas "Ih, vacilei! Esse aí era o cartaz de ensaio!"
    $ cam25_foco(0.72, 0.36, 1.08, t=1.8)
    copa_danilo "Pois é, mané. Teve gente que ensaiou se inscrever nele!"
    call convivencia_trocar_contato("copa_danilo")
    $ cam25_foco(0.14, 0.52, 1.20, t=2.4)
    "{i}Renato vira o notebook. ‘Copa do Aterro — quatro times’. Um botão diz ‘Garantir vaga’. A lista tem cinco pedidos.{/i}"
    "{i}Você comenta que o botão promete bastante para um campo só.{/i}"
    $ cam25_foco(0.56, 0.40, 1.02, t=2.0)
    copa_danilo "Esse botão tá prometendo demais. Era só dizer ‘recebi seu pedido’ e já é. Tem elenco pra conferir ainda, e teve time que só mandou o nome."
    copa_tomas "É moleza, gente! São três rodadas e quatro times. Não tem temporada, não tem aplicativo apitando impedimento. É só uma página pra ninguém ter que adivinhar quando vem."
    copa_renato "E pra eu não copiar a mesma resposta dezoito vezes! Na décima nona eu começo a narrar."
    if not favor_aceito("copa_aterro"):
        copa_danilo "E aí, fortalece a gente? Hoje é só combinar o que entra nela, coisa de trinta minutos. O resto fica pros outros encontros, se couber."
        menu (tipo="conversa"):
            "Ajudo. Futebol eu acompanho melhor pela tabela.":
                $ favor_iniciar("copa_aterro")
                copa_renato "Melhor posição que tem! Fica na sombra e ninguém te cobra corrida."
            "Hoje não cabe. Quero guardar o convite.":
                $ favor_escolher("copa_aterro", "convite", "adiado")
                copa_danilo "Tranquilo, eu anoto as datas pra tu. Esse começo dá pra fazer até a semana 4. A conferência tem que ser em outra semana, até a 5. Só não dá pra segurar inscrição te esperando, tá?"
                return False
            "Não consigo assumir esse trabalho.":
                $ favor_escolher("copa_aterro", "convite", "recusado")
                copa_tomas "Fechou, a gente se vira com o quadro mesmo. E brota aí quando quiser, nem que seja só pra jogar conversa fora."
                return False
    $ rw_audio_direct("atividade")
    copa_tomas "Saí do trabalho hoje jurando que não consertava mais nada. E olha eu aqui!"
    "{i}Você diz que ainda dá para só segurar o papel.{/i}"
    copa_tomas "Cilada! Da última vez começou assim também. ‘Segura aqui rapidinho.’"
    copa_danilo "Então bora combinar onde isso acaba. Tomás confirma o campo, eu confiro os pedidos e o Renato avisa a galera. E quem ajuda com a página tá ajudando na moral. Ninguém arrumou emprego aqui não!"
    call screen favor_folha(_("Um regulamento que cabe na tela"), [(_("Acordo desta copa"), COPA_REGULAMENTO)], origem=_("Dados inventados para testar; sem cadastro de pessoas reais"))
    copa_danilo "Papo reto: eu jogo nas Amendoeiras. Por isso mesmo eu não quero ficar escolhendo time só porque eu conheço os cara."
    "{i}Você sugere decidir a regra antes de olhar o quinto pedido.{/i}"
    copa_renato "E veio pedido no papel, hein? Não dá pra meter essa de que chegou depois só porque quem demorou pra digitar fui eu."
    show copa_danilo a_escuta at planos_pessoa(1525, 1085, 0.61)
    menu (tipo="conversa"):
        "Ordem dos pedidos completos, com comprovante de recebimento.":
            $ copa_alterar("politica", "ordem_completos")
            copa_danilo "Faltou alguma coisa, a gente manda a lista do que falta. Aí vale a hora que completou, pode ser no papel ou na página. Só que isso tem que tá escrito antes de abrir, senão dá ruim."
            "{i}Você lembra que o pedido em papel também precisa de comprovante.{/i}"
            copa_renato "Eu anoto na hora. Se deixar pra quando eu abrir o notebook, já era."
        "Janela de recebimento. Mais de quatro, sorteio registrado.":
            $ copa_alterar("politica", "janela_sorteio")
            copa_danilo "Aí eu gostei! Ninguém ganha vaga porque a internet é mais rápida. Só que o pessoal vai ficar esperando até fechar. Tem que dar uma resposta pra eles."
            copa_tomas "Então nada de ‘relaxa, tu já tá dentro’!"
            copa_renato "Eu ponho o prazo e explico como o sorteio vai ficar registrado. Resultado, só depois que sortear. Spoiler eu não dou."
    menu (tipo="conversa"):
        "Trocar ‘Garantir vaga’ por ‘Enviar pedido’ e explicar a confirmação.":
            copa_danilo "Ficou brabo! A gente recebe o pedido, vê o elenco, confere se o time pode jogar naquele dia e aí confirma. Quem apertar ali não vai achar que já tá dentro."
        "Manter o botão e explicar só no rodapé.":
            $ favor_escolher("copa_aterro", "primeira_redacao", "promessa_no_botao")
            copa_danilo "Pô, eu li o botão primeiro. Prometer nele e desfazer lá embaixo no rodapé é caô! Quem prometeu fui eu do mesmo jeito."
            menu (tipo="conversa"):
                "Vamos pôr o limite perto da ação.":
                    "{i}Ao lado do botão ‘Enviar pedido’, vocês escrevem: ‘Recebido ainda não é confirmado’.{/i}"
                "Prefiro que vocês revisem esse trecho.":
                    $ copa_ajuda("Danilo · redação")
                    copa_danilo "Fica ‘Enviar pedido’ com a explicação do lado. Essa aí deixa com o pai que eu reviso!"
    $ copa_alterar("botao", "Enviar pedido")
    copa_tomas "Do campo cuido eu! Ninguém vai precisar confiar em foto da minha folha."
    copa_renato "Na próxima a gente tenta quebrar a tabela! Com dado inventado, claro. Os times agradecem."
    $ favor_entregar("copa_aterro", "copa_casos")
    $ favor_retornar("copa_aterro", "combinar")
    $ rw_app_apresentar("combinar_copa", cel_rota(), cel_semana())
    "{i}O notebook guarda ‘Acordos da copa — rascunho’. O público ainda vê inscrições em preparação. A conferência fica para outro dia.{/i}"
    return True

label copa_encontro_conferir:
    # A mesma mesa, com outra gente perto: Danilo deste lado, Renato em pé junto do notebook.
    $ g2_corte("copa_mesa")
    show copa_renato a_anotando at planos_pessoa(290, 1080, 0.60)
    show copa_tomas a_comparando at planos_pessoa(1060, 1050, 0.58)
    show copa_danilo a_pendencia at planos_pessoa(1765, 1290, 0.80) zorder 42
    with g2_entra
    $ cam25_foco(0.56, 0.42, 1.04, t=3.0)
    "{i}Tomás trouxe a confirmação do espaço. Ao lado do notebook, Renato põe a folha ‘Tentativas de estragar a página’.{/i}"
    copa_danilo "Qual foi, Renato? Isso aí tem nome. É teste!"
    call convivencia_trocar_contato("copa_danilo")
    copa_renato "Prefiro ‘estragar’. É mais honesto!"
    call convivencia_trocar_contato("copa_renato")
    if copa_estado()["politica"] == "ordem_completos":
        copa_danilo "Já testei um pedido no papel. Ficou com comprovante e horário, igualzinho aos outros. Agora eu quero ver se faltar um no elenco."
    else:
        copa_danilo "A prévia não promete vaga, e quem tá com o comprovante sabe a hora que a janela fecha. Agora eu quero ver se o quinto time fura essa parte sem querer."
    $ cam25_foco(0.58, 0.36, 1.07, t=1.8)
    copa_tomas "Preenchi a primeira linha e já copiei pra segunda, pra adiantar o lado!"
    call convivencia_trocar_contato("copa_tomas")
    copa_renato "E clonou o horário junto, gênio!"
    show copa_tomas a_aberto at planos_pessoa(1020, 1050, 0.58)
    copa_tomas "Pior que o campo não veio junto!"
    show copa_renato a_narrando at planos_pessoa(290, 1080, 0.60)
    $ cam25_foco(0.40, 0.40, 1.05, t=1.8)
    "{i}Renato coloca duas tampinhas no mesmo quadrado da folha.{/i}"
    copa_renato "Duas partidas entram em campo! O gramado pede demissão!"
    copa_tomas "Narra o meu time, vai! Só não narra quando eu isolar a bola."
    copa_renato "Pô, aí acabou a transmissão!"
    # Tomás dá a volta na mesa e deixa o meio para a resposta.
    hide copa_tomas
    with g2_entra
    show copa_tomas a_comparando at planos_pessoa(1525, 1050, 0.58)
    with g2_entra
    $ cam25_foco(0.50, 0.40, 1.01, t=1.8)
    copa_danilo "Qual vai ser? Vocês vão resolver essa tabela ou vão vender ingresso pra briga?"
    menu (tipo="conversa"):
        "A narração fica.":
            copa_renato "Falou, tá falado! Tem até testemunha."
        "Eu fico com a sombra do banco.":
            copa_renato "Camarote! De lá dá pra ver tudo que a gente deixou passar."
    "{i}Ele guarda as tampinhas. O regulamento continua aberto: saldo de gols, gols marcados e, se necessário, sorteio registrado.{/i}"
    copa_danilo "Isso tem que aparecer desde já. Se só aparecer quando o meu time precisar, pega mó mal."
    "{i}Você concorda: sem regra escrita, a tabela acabaria decidindo pelo nome.{/i}"
    $ _copa_aba = "Inscrições"
    while copa_estado()["publica"] < 1:
        call screen copa_site("conferir", _copa_aba)
        $ _copa_acao, _copa_valor = _return
        if _copa_acao == "guardar":
            copa_danilo "O que já conferiu fica guardado comigo. Até a semana 5 dá pra voltar daqui mesmo, sem gastar esse tempo de novo. Depois disso a gente assume."
            return False
        elif _copa_acao == "regulamento":
            $ _copa_aba = _copa_valor
            call screen favor_folha(_("Regulamento da copa"), [(_("Acordo dos participantes"), COPA_REGULAMENTO)])
        elif _copa_acao == "teste":
            $ copa_testar(_copa_valor)
            $ _copa_aba = "Jogos" if _copa_valor in ("saldo", "igualdade") else "Inscrições"
        elif _copa_acao == "pedido":
            $ copa_receber_teste(*_copa_valor)
            $ _copa_aba = "Inscrições"
        elif _copa_acao == "conferir_pedido":
            $ copa_conferir_teste(_copa_valor)
            $ _copa_aba = "Inscrições"
        elif _copa_acao == "confirmar_pedido":
            $ _copa_confirmou = copa_confirmar_teste(_copa_valor)
            if not _copa_confirmou:
                copa_danilo "Segura a emoção! Antes de confirmar tem que conferir o elenco. E se for sorteio, os cinco pedidos de teste têm que tá validados pra gente simular o fechamento."
            $ _copa_aba = "Inscrições"
        elif _copa_acao == "sorteio":
            $ _copa_sorteou = copa_sorteio_teste()
            if not _copa_sorteou:
                copa_danilo "Pra testar isso aqui a gente precisa validar os cinco pedidos. Se faltar um, ainda não dá pra escolher os times."
            $ _copa_aba = "Inscrições"
        elif _copa_acao == "ajuda":
            copa_danilo "Os que faltavam a gente já conferiu junto. Elenco incompleto não pega vaga, repetido tem que corrigir e o quinto espera. E apertar confirmar de novo não cria outra vaga, não."
            copa_renato "E se empatar em tudo, fica provisório! Gritar mais alto não desempata."
            $ copa_ajudar_testes()
        elif _copa_acao == "horario":
            $ _copa_aba = "Jogos"
            $ copa_horario(_copa_valor)
            if _copa_valor == 870:
                copa_tomas "14h30 cabe na reserva. Conferi aqui no documento. São vinte minutos de jogo e dez pra trocar."
            elif _copa_valor == 900:
                copa_tomas "15h eu até posso perguntar, mas cravar eu não cravo. A nossa reserva acaba bem ali."
            else:
                copa_renato "Gente, o campo é um só. E tem duas linhas brigando pelo mesmo horário."
        elif _copa_acao == "trocar":
            $ _copa_aba = "Jogos"
            $ copa_horario(840)
            copa_renato "Parabéns, os dois problemas trocaram de camisa!"
        elif _copa_acao == "revisao":
            copa_danilo "O que falta deixa comigo. Vai com o meu nome na conferência, e o que tu fez até aqui continua registrado."
            $ copa_ajudar_testes()
            copa_tomas "O campo eu conferi. 14h30 pra segunda partida. E ninguém me inventa de anunciar a janela das 15h, hein?"
            $ copa_horario(870, "Tomás")
            $ copa_ajuda("Tomás · reserva")
            copa_renato "Revisei o aviso de abertura. Tá lá que recebido não é confirmado, e o endereço é um só pra todo mundo."
            $ copa_publicar(1, "revisão final da organização")
        elif _copa_acao == "publicar":
            $ _copa_aba = "Avisos"
            if copa_impedimentos(1):
                copa_danilo "Ainda tem pendência na prévia. Bora resolver junto? Se não der, a revisão final fica com a organização."
            else:
                copa_tomas "Reserva conferida!"
                copa_danilo "Regra conferida e caso de teste conferido. Inscrição de verdade a gente só abre depois dessa conversa aqui."
                copa_renato "E aviso conferido. Vou soltar a primeira tabela em nome da organização."
                $ copa_publicar(1, "revisão conjunta")
    copa_renato "Abriu, eu mando o mesmo endereço em todo aviso! Foto cortada de tabela eu não quero ver nem pintada de ouro."
    copa_tomas "E eu guardo o papel! Pode acabar a bateria que sábado tem jogo."
    "{i}A primeira rodada será no sábado. Se alguma coisa precisar mudar, vocês conversam antes da segunda.{/i}"
    $ favor_retornar("copa_aterro", "conferir")
    return True

label copa_encontro_remarcar:
    # No abrigo aberto, sem mesa: Tomás perto com a reserva, Renato ao telefone mais atrás.
    show copa_renato b_celular at planos_pessoa(1090, 1012, 0.56)
    show copa_danilo b_diferencas at planos_pessoa(1530, 1105, 0.66)
    show copa_tomas b_reserva at planos_pessoa(610, 1190, 0.75)
    $ cam25_foco(0.36, 0.38, 1.05, t=3.0)
    "{i}A primeira rodada já passou. Os três vestem as camisas que escolheram para os treinos amadores da copa. Nesta semana, antes do sábado da segunda rodada, Tomás traz a reserva revista do campo.{/i}"
    copa_tomas "Gente, a primeira rodada foi show, deu tudo certo! Só que pra segunda rodada a manutenção pediu a faixa das duas horas. Consegui o campo às quatro e às quatro e meia."
    call convivencia_trocar_contato("copa_tomas")
    $ cam25_foco(0.68, 0.38, 1.06, t=2.0)
    copa_danilo "Os quatro times toparam trocar de horário. Só falta saber se todo mundo viu esses dois."
    call convivencia_trocar_contato("copa_danilo")
    if copa_estado()["revisao"] and len(copa_faltam()) == 4:
        if copa_regua_erros(2):
            copa_renato "Esses dois horários não cabem na reserva do Tomás. Primeiro a gente acerta a folha, depois eu ligo pros quatro."
        else:
            copa_renato "Mudou a ordem. Vou confirmar de novo com os quatro."
        call convivencia_trocar_contato("copa_renato")
    elif copa_estado()["recebimentos"].get("D", "pendente") == "pendente":
        copa_renato "Três responderam. O Palmeiras nem tchum! Se eu publicar agora, a página fica sabendo antes deles."
        call convivencia_trocar_contato("copa_renato")
    else:
        copa_renato "As quatro confirmações já tão registradas. E aí, publica a proposta que ficou guardada?"
    if copa_estado()["ajudas"]:
        copa_danilo "Anotei no documento quem conferiu o quê. A nossa parte tá com o nosso nome."
    else:
        copa_tomas "Lembra do caso do campo duplicado? Usei ele pra conferir a reserva! Só que dessa vez eram duas linhas diferentes de verdade."
    $ copa_preparar_revisao()
    show copa_renato b_conversa at planos_pessoa(1090, 1012, 0.56)
    $ cam25_foco(0.54, 0.38, 1.10, t=2.0)
    if copa_faltam() == ["D"] and not copa_estado()["esperando"]:
        copa_tomas "Tá, e o time que deixou a gente no vácuo? Quem é que fala com eles?"
        menu (tipo="conversa"):
            "O Renato, que cuida dos avisos":
                copa_renato "Deixa comigo. O número eu tenho."
            "O Danilo, que conhece o goleiro":
                copa_danilo "Conheço o goleiro. O cara só responde de madrugada, tá ligado? Mas responde! Como é pra hoje, melhor o Renato ligar pra responsável."
            "Eu falo":
                copa_renato "Deixa que eu ligo, que eles já têm o meu número. Mas confere o aviso comigo."
    copa_renato "Só não me manda quatro horários diferentes pra eu adivinhar qual tá valendo!"
    copa_tomas "Vai ser uma folha só, prometo. Se mudar, eu te dou um toque antes de encostar no cartaz."
    show copa_danilo b_escuta at planos_pessoa(1530, 1105, 0.66)
    $ cam25_foco(0.52, 0.40, 1.03, t=2.0)
    copa_danilo "E eu não chego nos cara do meu time falando que já tá decidido. Nem se for o horário que eu quero."
    if copa_estado()["esperando"] and not copa_regua_erros(2):
        if len(copa_faltam()) == 4:
            copa_renato "Pronto, falei com os quatro. Cada um leu os dois horários de volta pra mim. Agora dá pra registrar que receberam."
        else:
            copa_renato "Depois que você foi embora eu falei com o Palmeiras. A responsável leu os dois horários de volta pra mim. Agora dá pra registrar que recebeu."
        $ copa_confirmar_recebimento("D", "Renato")
    $ _copa_aba = "Avisos"
    while copa_estado()["publica"] < 2:
        call screen copa_site("remarcar", _copa_aba)
        $ _copa_acao, _copa_valor = _return
        if _copa_acao in ("guardar", "aguardar"):
            if _copa_acao == "aguardar":
                $ copa_alterar("esperando", True)
                copa_renato "Deixa que eu desenrolo com eles. Não precisa ficar vigiando o celular comigo."
            "{i}A primeira tabela continua pública. A proposta fica guardada até o fim desta semana; depois, os três publicam sem você.{/i}"
            return False
        elif _copa_acao == "regulamento":
            $ _copa_aba = _copa_valor
            call screen favor_folha(_("Regulamento da copa"), [(_("Acordo dos participantes"), COPA_REGULAMENTO)])
        elif _copa_acao == "formato":
            $ copa_alterar("formato", _copa_valor)
            if _copa_valor == "comparacao_curta" and copa_segunda_rodada()[0] == 990:
                copa_renato "‘Mudou de duas para quatro e meia’ na primeira linha, e o motivo embaixo. Assim eu leio pelo telefone sem procurar legenda."
            elif _copa_valor == "comparacao_curta":
                copa_renato "‘Mudou de duas para quatro’ na primeira linha, e o motivo embaixo. Assim eu leio pelo telefone sem procurar legenda."
            else:
                copa_danilo "Contar o motivo ajuda, sim. Só deixa o resumo dos horários aparecendo, pra ninguém ter que abrir outra tela."
        elif _copa_acao in ("recebimento", "delegar"):
            if _copa_acao == "delegar":
                $ copa_ajuda("Renato · confirmação")
            if copa_estado()["recebimentos"].get("D") == "pendente":
                hide copa_renato
                with g2_entra
                show copa_renato b_celular at planos_pessoa(1150, 758, 0.29)
                with g2_entra
                $ cam25_foco(0.58, 0.46, 1.16, t=2.0)
                "{i}Renato se afasta por um instante com o telefone.{/i}"
                hide copa_renato
                with g2_entra
                show copa_renato b_conversa at planos_pessoa(1090, 1012, 0.56)
                with g2_entra
                $ cam25_foco(0.54, 0.38, 1.10, t=2.0)
                if len(copa_faltam()) == 4:
                    copa_renato "Falei com os quatro! Cada um leu os dois horários de volta pra mim. Agora, sim, dá pra marcar que receberam."
                else:
                    copa_renato "Falei com a responsável! Ela leu os dois horários de volta pra mim. Agora, sim, dá pra marcar que recebeu."
                $ copa_confirmar_recebimento("D", "Renato")
            else:
                copa_renato "Esse aí já tá registrado. Não vou contar a mesma conversa duas vezes, senão vira lenda."
        elif _copa_acao == "publicar":
            if copa_impedimentos(2):
                copa_danilo "Mandar o endereço certo não garante que o pessoal abriu. Falta resolver o que a prévia tá mostrando. A página que tá no ar não mudou."
            else:
                copa_renato "Quatro confirmações e a reserva do Tomás, tá tudo aqui. Vou publicar pela organização e marcar a primeira tabela como substituída."
                $ copa_publicar(2, "revisão com apoio" if copa_estado()["ajudas"] else "revisão conjunta")
    $ g2_cg("copa_aterro_revisao_noite" if time_period() == "noite" else "copa_aterro_revisao")
    copa_tomas "Agora eu explico a troca sem falar ‘olha a última mensagem’! Que paz!"
    copa_renato "Última pra quem, né? Era aí que o caldo entornava."
    copa_danilo "Deixa rolar a segunda rodada. Aí a gente conta se o bagulho funcionou fora dessa mesa."
    $ cg_retirar()
    $ favor_retornar("copa_aterro", "remarcar")
    return True

label copa_encontro_retorno:
    # Depois da rodada: Tomás no banco com a bola, Danilo em pé, Renato perto com a cópia.
    show copa_danilo b_copia at planos_pessoa(830, 1068, 0.62)
    show copa_tomas b_sentado at g2_tomas_banco
    show copa_renato b_seta at planos_pessoa(420, 1162, 0.72)
    $ cam25_foco(0.34, 0.30, 1.05, t=3.0)
    "{i}O abrigo segue em uso normal. Sem taça ou festa na mesa. Renato desenha uma seta no canto de sua cópia.{/i}"
    copa_renato "Craque da rodada: essa seta aqui!"
    call convivencia_trocar_contato("copa_renato")
    "{i}Você diz que pensou que fosse um dos times.{/i}"
    copa_renato "Eles jogaram também, coitados. Mas teve duas pessoas que tavam com a primeira foto. Viram ‘substituída’, abriram a outra e vieram no horário novo."
    $ cam25_foco(0.76, 0.48, 1.10, t=2.2)
    copa_tomas "E eu não passei o jogo gritando o endereço do campo! Deu até pra bater uma bola!"
    call convivencia_trocar_contato("copa_tomas")
    $ cam25_foco(0.48, 0.40, 1.04, t=2.2)
    copa_danilo "E ninguém virou jogador fantasma porque esqueceu um dado. Só a inscrição que ficou pendente."
    call convivencia_trocar_contato("copa_danilo")
    if copa_estado()["politica"] == "ordem_completos":
        copa_danilo "Um time veio bolado perguntar por que tava na espera. Mostrei a hora que cada um completou o pedido e a regra, que é a mesma pra todo mundo. Conhecido meu não passou na frente de ninguém."
    else:
        copa_danilo "Mostrei o sorteio pro quinto time. Ficar esperando é osso, eu sei, mas eles viram como saiu o resultado. Se abrir outra vaga, segue o combinado."
    if copa_estado()["formato"] == "comparacao_curta":
        copa_renato "Li o antes e o depois pra uma pessoa que tava sem internet. Quando ela repetiu os horários pra mim, eu calei a boca. Milagre!"
    else:
        copa_renato "A explicação poupou mais uma treta sobre a manutenção. Mas o que a galera guardou mesmo foi o resumo, lá no final."
    if copa_estado()["ajudas"]:
        "{i}Você lembra que uma parte eles precisaram terminar.{/i}"
        copa_tomas "Relaxa, essa parte era nossa mesmo! Melhor pedir revisão do que deixar botão prometendo à toa."
    else:
        "{i}Você conta que achou que ia só arrumar uma página.{/i}"
        copa_danilo "E arrumou bonito! De quebra a gente parou de conferir cada um de um jeito."
    if im_semana_atual >= 8:
        copa_renato "Fim de papo, gente! Três rodadas fechadas! Agora é guardar os avisos e procurar outro assunto."
    else:
        copa_danilo "A terceira rodada é nesse sábado ainda. Hoje a gente conta da segunda, e nada de cravar campeão!"
    $ copa_alterar("relato", True)
    call screen favor_folha(_("Casos que a tabela aprendeu"), [(_("Memória da revisão"), copa_documento())], origem=_("Consulta disponível depois nos Documentos"))
    copa_renato "Posso botar o seu nome nos agradecimentos? Ou prefere só ‘revisão em conjunto’?"
    menu (tipo="conversa"):
        "Pode usar meu nome escolhido.":
            $ copa_alterar("credito", player_name)
        "Prefiro revisão em conjunto.":
            $ copa_alterar("credito", "revisão em conjunto")
    # Ele se levanta e o banco fica.
    show copa_banco at g2_tomas_banco behind copa_danilo
    hide copa_tomas
    with g2_entra
    show copa_tomas b_cartao at planos_pessoa(1570, 1087, 0.64)
    with g2_entra
    $ cam25_foco(0.78, 0.34, 1.10, t=2.2)
    copa_tomas "Fiz umas cópias pequenas do calendário. Quer uma? Só não cola mostrar isso pra entrar em campo, hein?"
    menu (tipo="conversa"):
        "Aceitar o cartão.":
            $ favor_entregar("copa_aterro", "copa_cartao")
            $ favor_escolher("copa_aterro", "presente_copa_cartao", True)
            menu (tipo="conversa"):
                "Guardar na mochila.":
                    $ favor_item_destino("copa_cartao", "mochila")
                "Deixar no quarto, se houver espaço.":
                    if favor_quarto_cabe("copa_cartao"):
                        $ favor_item_destino("copa_cartao", "quarto")
                    else:
                        $ favor_item_destino("copa_cartao", "mochila")
                        "{i}Sem espaço disponível à vista no quarto, o cartão fica protegido na mochila.{/i}"
        "Vou consultar pelo notebook.":
            $ favor_escolher("copa_aterro", "presente_copa_cartao", False)
            copa_tomas "Boa! Minha impressora já tava pedindo arrego."
    copa_danilo "A consulta fica aberta. Perguntaram por que o horário mudou, a resposta tá lá. E fica na paz, que ninguém vai te arrumar outro serviço."
    "{i}Você diz que quer levar essa ideia de conferir antes de prometer.{/i}"
    copa_danilo "Pô, eu penso logo no cara que sai de casa pra jogar porque eu falei que tinha vaga. Aí ele chega aqui e não tem? Tá maluco!" id copa_encontro_retorno_569ea772
    $ favor_retornar("copa_aterro", "retorno")
    $ favor_concluir("copa_aterro", "revisao_com_apoio" if copa_estado()["ajudas"] else "revisao_conjunta")
    return True

label copa_consultar:
    $ _copa_aba = "Avisos"
    while True:
        call screen copa_site("consulta", _copa_aba)
        $ _copa_acao, _copa_valor = _return
        if _copa_acao == "guardar":
            return
        $ _copa_aba = _copa_valor
        call screen favor_folha(_("Regulamento da copa"), [(_("Acordo dos participantes"), COPA_REGULAMENTO)])

# Quem falaria está em outro lugar da cidade: quem ficou na mesa conta o mesmo, ou o trio deixa um recado.
label copa_outra_voz(texto):
    $ renpy.dynamic("_copa_cid")
    $ _copa_cid = (favor_presentes("copa_mesa", im_semana_atual) or [None])[0]
    if _copa_cid is None:
        "{i}Não há ninguém na mesa agora. Preso ao quadro, um recado do trio:{/i}"
        $ renpy.say(None, __(texto))
        return
    $ renpy.say(getattr(store, _copa_cid), __(texto))
    call convivencia_trocar_contato(_copa_cid) from _copa_outra_voz_contato
    return

label copa_visita_publica(resultado_anterior=None):
    $ renpy.dynamic("_copa_registro")
    if im_local != "copa_mesa" or im_bloco_atual not in FAVORES_BLOCOS or not 3 <= im_semana_atual <= 8:
        return resultado_anterior
    $ _copa_registro = favor_estado("copa_aterro")
    if _copa_registro["escolhas"].get("convite") == "recusado" or not _copa_registro["etapas"]:
        copa_tomas "Por enquanto a gente ficou no quadro mesmo, sempre com alguém por perto. E tá funcionando! Cola aqui quando quiser, sem compromisso."
        call convivencia_trocar_contato("copa_tomas")
    elif "conferir" not in _copa_registro["etapas"] and im_semana_atual > 5:
        if "copa_danilo" in favor_presentes("copa_mesa", im_semana_atual):
            copa_danilo "O combinado que tu ajudou a escrever tá valendo, hein? Só que, antes de abrir as inscrições, quem testou foi a gente, nós três. No teu nome ficou o rascunho, e o teste ficou no nosso."
            call convivencia_trocar_contato("copa_danilo")
        else:
            call copa_outra_voz(_("O combinado que você ajudou a escrever tá valendo. Só que, antes de abrir as inscrições, quem testou foi a gente, nós três. O rascunho ficou no seu nome, e o teste, no nosso.")) from _copa_voz_combinado
    elif "remarcar" not in _copa_registro["etapas"] and im_semana_atual > 6:
        if "copa_renato" in favor_presentes("copa_mesa", im_semana_atual):
            copa_renato "A remarcação já saiu. A gente falou com cada time e soltou um aviso novo, com o histórico junto. Depois da sua revisão, essa atualização ficou com a gente."
            call convivencia_trocar_contato("copa_renato")
        else:
            call copa_outra_voz(_("A remarcação já saiu. A gente falou com cada time e soltou um aviso novo, com o histórico junto. Depois da sua revisão, essa atualização ficou com a gente.")) from _copa_voz_remarcacao
        $ copa_relato_publico()
    elif "retorno" not in _copa_registro["etapas"]:
        if "copa_danilo" in favor_presentes("copa_mesa", im_semana_atual):
            copa_danilo "O que tu já revisou tá guardado. Pra continuar, a gente tem que separar um tempo e marcar dentro do prazo, lembra? Só passar aqui pra dar uma olhada não conta."
        else:
            call copa_outra_voz(_("O que você já revisou tá guardado. Pra continuar, a gente tem que separar um tempo e marcar dentro do prazo. Só passar aqui pra dar uma olhada não conta.")) from _copa_voz_revisado
    elif im_semana_atual >= 8:
        if "copa_renato" in favor_presentes("copa_mesa", im_semana_atual):
            copa_renato "As três rodadas já foram. Agora é só guardar os avisos. O histórico fica aberto pra quem quiser matar a saudade."
        else:
            call copa_outra_voz(_("As três rodadas já foram. Agora é só guardar os avisos. O histórico fica aberto pra quem quiser ver.")) from _copa_voz_fechamento
    elif "copa_danilo" in favor_presentes("copa_mesa", im_semana_atual):
        copa_danilo "A terceira rodada é nesse sábado. Por enquanto só dá pra contar da segunda."
    else:
        call copa_outra_voz(_("A terceira rodada é nesse sábado. Por enquanto só dá pra contar da segunda.")) from _copa_voz_terceira
    if _copa_registro["etapas"]:
        call copa_consultar
    return resultado_anterior
