# O corpo da história está em favor_historia_concurso_joice_cena. Este envelope garante a limpeza da cena (sprites
# de pessoas e animais) em qualquer saída: recusa, adiamento, folha cancelada ou fim normal. Só some o que a
# história trouxe; o fundo e as imagens que o chamador já tinha na tela ficam como estavam.
label favor_historia_concurso_joice(etapa="preparar"):
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    call favor_historia_concurso_joice_cena(etapa) from _favor_historia_concurso_joice_cena
    $ fh_cena_ok = _return
    $ favor_cena_restaurar(fh_cena_antes)
    $ localidades_conteudo_limpar()
    return fh_cena_ok

label favor_historia_concurso_joice_cena(etapa="preparar"):
    $ set_available("all")
    # Roupa da rotina da semana (no evento, a de passeio) e sem antecipar resultado nem peça nova.
    if etapa == "evento":
        show expression favor_joice_imagem("neutral") as joice at right_zoom
    else:
        show expression favor_joice_imagem("thinking") as joice at right_zoom
    if etapa == "preparar":
        joice "Tem um concurso no Mercado das Oficinas. Passei duas vezes pelo cartaz fingindo que olhava a loja do lado. Na terceira, peguei o regulamento."
        joice "Quero levar aquela peça que venho estudando. Quarenta e cinco minutos no ateliê: você anota enquanto eu observo?"
        call favor_historia_convite("concurso_joice")
        if not _return:
            joice "Se não der, eu vou mesmo assim e depois te conto."
            hide joice
            $ localidades_conteudo_limpar()
            return False
        "{i}No encontro combinado, a peça descansa sobre uma cadeira. [NOME_FAVOR_NINA] prende o cabelo e olha para a prancheta.{/i}"
        show favor_nina neutral at favor_corpo_atelie
        favor_nina "Posso sentar antes de vocês me olharem com cara de pesquisa?"
        call convivencia_trocar_contato("favor_nina")
        joice "Por favor. Essa é justamente uma das coisas."
        hide favor_nina
        "{i}Ela senta, ajeita a barra e levanta, sem que ninguém toque na roupa que está vestindo.{/i}"
        show favor_nina explicando at favor_corpo_atelie
        favor_nina "Aqui puxa quando levanto o braço. Parada, gosto. Sentada, fico tentando fazer a roupa parar de reclamar."
        show favor_nina neutral at favor_corpo_atelie
        call screen favor_folha(_("A cadeira entra no desenho"), [(_("Desenho antigo"), _("O recorte que Joice quer preservar atravessa a área apontada por Nina.")), (_("Costura marcada"), _("Nina relatou tensão ao levantar o braço. A careta sozinha não explica o que sentiu.")), (_("Cadeira"), _("O caimento muda ao sentar. A pessoa pode parar a observação a qualquer momento."))], [("repetir", _("Pedir uma repetição, se estiver confortável"), _("Nina aceita repetir uma vez, devagar, e depois tirar a peça. Anotar esse movimento apenas.")), ("relato", _("Parar e comparar com a peça fora do corpo"), _("Guardar o relato e apontar o desenho. Nenhuma nova prova é atribuída a Nina.")), ("esconder", _("Sugerir esconder essa área na foto"), _("Uma mudança de ângulo não altera a tensão da costura. Conversar com Joice antes de decidir."))], origem=_("Observação da mesma peça da semana 3"), imagem=favor_historia_asset("peca_cadeira"))
        if _return is False:
            hide joice
            $ localidades_conteudo_limpar()
            return False
        if _return == "esconder":
            joice "Posso escolher um ângulo bonito. A costura vai continuar puxando. Quero resolver a roupa antes da foto."
            menu (tipo="conversa"):
                "Pedir uma repetição confortável e encerrar":
                    $ favor_escolher("concurso_joice", "observacao", "repetir")
                    show favor_nina reacao at favor_corpo_atelie
                    favor_nina "Uma vez, devagar. Depois quero tirar."
                "Parar e guardar o relato":
                    $ favor_escolher("concurso_joice", "observacao", "relato")
                    show favor_nina reacao at favor_corpo_atelie
                    favor_nina "Melhor. Assim consigo apontar sem puxar minha própria roupa."
        else:
            $ favor_escolher("concurso_joice", "observacao", _return)
            show favor_nina reacao at favor_corpo_atelie
            favor_nina "Combinado. Me pergunta quando não entender. Minha careta também pode ser fome."
        "{i}Você entrega as anotações a [NOME_JOICE]. Ela marca a linha, sem cortar o tecido ainda.{/i}"
        joice "Vou pensar e dormir antes de desmanchar. Hoje estou defendendo essa linha como se ela pagasse aluguel."
        $ favor_escolher("concurso_joice", "observacao_entregue", True)
        $ favor_retornar("concurso_joice", "preparar")
    elif etapa == "confirmar":
        joice "A linha saiu. Testei, desmanchei e precisei dormir antes de aceitar. Agora quero escolher como mostrar a versão simplificada."
        $ localidades_conteudo_mostrar("atelie", "confirmar")
        call screen favor_folha(_("Ficha do Mercado das Oficinas"), [(_("Peça autoral em estudo"), _("Protótipos aceitos com limites declarados. A inscrição não exige uma coleção pronta.")), (_("Depois da revisão"), _("O recorte removido não volta para nenhuma modalidade. Evento na semana 7; escolha confirmada com Joice."))], [("acabada", _("Sugerir uma versão menor e acabada"), _("Competir com menos acessórios; mostrar caminhar e sentar. Menos variedade, mais acabamento.")), ("prototipo", _("Sugerir o protótipo com limites declarados"), _("Estudo em desenvolvimento. O processo fica visível; o acabamento ainda pesa na avaliação.")), ("aberta", _("Sugerir a mostra sem julgamento"), _("Retirar a modalidade competitiva dentro do prazo. Sem júri; mais tempo de conversa."))], origem=_("Autoria e decisão final de Joice"), imagem=favor_historia_asset("ficha_regulamento", "artefatos"))
        if _return is False:
            hide joice
            $ localidades_conteudo_limpar()
            return False
        $ favor_escolher("concurso_joice", "modalidade", _return)
        joice "Quero esse caminho. Sua opinião ajudou; quem assina sou eu."
        "{i}Vocês escolhem mostrar a peça no manequim. Não precisam de uma autorização de retrato de [NOME_FAVOR_NINA] para isso.{/i}"
        $ favor_escolher("concurso_joice", "imagem", "peca_manequim")
        $ favor_retornar("concurso_joice", "confirmar")
    elif etapa == "evento":
        $ cg_mostrar("j3")
        joice "Passei a semana tirando excesso e vim vestida de sobra."
        "{i}Ela encontra um fio na lateral do vestido, tira e respira quando chamam seu nome.{/i}"
        $ cg_retirar()
        if favor_historia_valor("concurso_joice", "modalidade") == "acabada":
            # No palco ninguém é nomeado: Nina aceitou ser observada, não ser citada diante do júri.
            if favor_historia_valor("concurso_joice", "observacao") == "repetir":
                joice "Reduzi os recortes para acompanhar os dois movimentos que observamos: sentar e levantar o braço."
            elif favor_historia_valor("concurso_joice", "observacao") == "relato":
                joice "Reduzi os recortes que o relato de quem provou apontou, conferindo no desenho."
            else:
                joice "Reduzi os recortes que mais prendiam."
            "{i}O júri elogia a clareza e pede mais variedade. A peça não fica entre as premiadas.{/i}"
            joice "Era justamente o que tirei para conseguir terminar. Estou um pouco frustrada. Ainda gosto dela."
            $ favor_escolher("concurso_joice", "resultado", "sem_classificacao")
        elif favor_historia_valor("concurso_joice", "modalidade") == "prototipo":
            joice "Essa parte está resolvida nesta versão. O acabamento aqui ainda está em estudo."
            "Visitante" "Posso ver o desenho anterior?"
            joice "Pode. Ele veio junto."
            "{i}O comentário do júri reconhece o processo e aponta acabamento pendente. Não há prêmio.{/i}"
            $ favor_escolher("concurso_joice", "resultado", "processo_acabamento_pendente")
        else:
            "Visitante" "Por que tirou justamente essa linha?"
            joice "Você tem cinco minutos?"
            "Visitante" "Tenho."
            joice "Finalmente uma resposta perigosa."
            if favor_historia_valor("concurso_joice", "observacao") == "repetir":
                joice "Foi por causa de um movimento que observamos: sentar e levantar o braço, e a costura puxou."
            elif favor_historia_valor("concurso_joice", "observacao") == "relato":
                joice "Foi por um relato de quem provou a peça: contou onde puxava e eu conferi no desenho."
            $ favor_escolher("concurso_joice", "resultado", "mostra_sem_juri")
        $ favor_escolher("concurso_joice", "presenca_evento", True)
        $ favor_retornar("concurso_joice", "evento")
    elif etapa == "relato":
        joice "Senti falta da sua companhia, mas consegui apresentar. Levei os dois desenhos e a peça no manequim. Depois quero te mostrar o comentário que recebi."
        # Quem não foi ao evento ouve o resultado de Joice; o jogo não o registra como visto.
        if favor_historia_valor("concurso_joice", "modalidade") == "acabada":
            joice "O júri elogiou a clareza e pediu mais variedade. Não fiquei entre as premiadas."
        elif favor_historia_valor("concurso_joice", "modalidade") == "prototipo":
            joice "O júri reconheceu o processo e apontou o acabamento pendente. Também sem prêmio."
        elif favor_historia_valor("concurso_joice", "modalidade") == "aberta":
            joice "Foi uma mostra sem júri. Conversei bastante com quem parou para olhar."
        "{i}Você recebe o relato dela. Não ganha foto de bastidores nem presença no evento.{/i}"
        $ favor_escolher("concurso_joice", "presenca_evento", False)
        $ favor_escolher("concurso_joice", "relato_recebido", True)
        $ favor_retornar("concurso_joice", "relato")
    elif etapa == "retorno":
        joice "Queria gostar de tudo ao mesmo tempo. Da peça, do resultado, de como falei. Por enquanto gostei de partes."
        if favor_historia_valor("concurso_joice", "modalidade") == "aberta":
            joice "Ainda fiquei curiosa com o concurso. Posso ficar curiosa e ter gostado de ir assim."
        else:
            joice "Não fiquei entre as premiadas. Quero falar um pouco disso; depois quero escolher um lanche."
        "{i}Ela põe o desenho antigo e o simplificado juntos. Aponta onde a peça agora deixa a pessoa sentar sem ajeitar a barra.{/i}"
        joice "Parece pouca coisa olhando rápido. Eu sei o trabalho que deu."
        $ favor_retornar("concurso_joice", "retorno")
        $ favor_concluir("concurso_joice", "observacao_e_retorno_apresentacao")
        call favor_historia_presente("concurso_joice", "amostra_tecido", _("Joice oferece uma amostra do tecido realmente usado, presa à cópia do recorte simplificado. A peça inteira continua com ela."))
        call favor_historia_acesso("concurso_joice", _("Joice pode consultar uma mesa no ateliê para experimentar um retalho. Só haverá visita se houver janela e autorização até o fim da semana 8."))
    elif etapa == "continuidade":
        show favor_nina alternativo_neutral at favor_corpo_atelie
        favor_nina "Hoje vim só olhar o retalho."
        call convivencia_trocar_contato("favor_nina")
        joice "Olha como a dobra muda quando prende só uma ponta."
        "{i}Na mesa reservada, ela mostra um retalho seu. Você segura uma ponta enquanto ela compara a dobra; as máquinas continuam sob responsabilidade do ateliê.{/i}"
        show favor_nina alternativo_explicando at favor_corpo_atelie
        favor_nina "Dá para comparar as dobras sem vestir de novo."
        $ localidades_conteudo_mostrar("atelie", "continuidade")
        show favor_nina alternativo_reacao at favor_corpo_atelie
        favor_nina "Assim eu acompanho sem virar prova outra vez."
        # Nina lembra como foi observada na primeira vez.
        if favor_historia_valor("concurso_joice", "observacao") == "repetir":
            favor_nina "Da outra vez eu repeti o braço e a barra puxou de novo. Hoje o retalho faz isso por mim."
        elif favor_historia_valor("concurso_joice", "observacao") == "relato":
            favor_nina "Da outra vez eu só contei onde puxava. Hoje dá para ver sem eu precisar contar."
        joice "Foi bom terminar uma sequência dos estudos. Não virou uma coleção inteira de repente."
        $ favor_retornar("concurso_joice", "continuidade")
    hide joice
    $ localidades_conteudo_limpar()
    return True
