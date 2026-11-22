label favor_historia_cineclube(etapa="preparar"):
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    call favor_historia_cineclube_cena(etapa) from _favor_historia_cineclube_cena
    $ fh_cena_ok = _return
    $ favor_cena_restaurar(fh_cena_antes)
    return fh_cena_ok

label favor_historia_cineclube_cena(etapa="preparar"):
    $ set_available("all")
    $ localidades_conteudo_limpar()
    if etapa.startswith("filme_"):
        call cinema_sessao(etapa[6:])
        $ renpy.hide("celina")
        return _return
    if etapa in ("preparar", "retorno"):
        $ localidades_conteudo_mostrar("foyer", etapa)
    if etapa == "preparar":
        $ celina_mostrar("preparo", "acolher")
        favor_celina "Chegou na hora de eu fingir que está tudo pronto. Quer conferir a sessão comigo? Hoje são quarenta e cinco minutos; a sessão leva uma hora em outro bloco."
        call convivencia_trocar_contato("favor_celina")
        call favor_historia_convite("cineclube")
        if not _return:
            favor_celina "Sem reservar cadeira até você confirmar. O cartaz continua por aqui."
            $ localidades_conteudo_limpar()
            $ renpy.hide("celina")
            return False
        call screen favor_folha(_("Quando a rua acorda"), [(_("Quatro quadros da cópia recebida"), _("Portão levantando. Mãos estendendo uma toalha. Banca de frutas. Ônibus vazio virando a esquina.")), (_("Fim da cópia"), _("A projeção escurece depois do ônibus. Duração: 12 minutos."))], origem=_("Filme ficcional do cineclube · leitura sem espera real"), imagem=favor_historia_asset("cine_quadros_filme", "artefatos"))
        $ celina_mostrar("preparo", "conferir")
        $ cg_mostrar("favor_cineclube")
        favor_celina "Ué. Acabou. Eu lembrava de outra última cena."
        "{i}O envelope da montadora distingue as duas cópias: doze minutos de percurso; dezoito incluem a conversa na antiga parada.{/i}"
        favor_ademar "Minha filha perguntou se eu tinha tempo de fala."
        call convivencia_trocar_contato("favor_ademar")
        favor_celina "Na cópia que chegou, sua conversa não aparece. Devia ter conferido antes de convidar você desse jeito."
        favor_ademar "Ah. Eu nem lembrava o que disse. Lembrava de quem estava do meu lado."
        $ cg_retirar()
        show favor_ademar neutral at favor_corpo_cinema
        favor_ademar "Eu fico para combinar isso."
        show favor_ademar explicando at favor_corpo_cinema
        favor_ademar "Se tiver conversa, prefiro saber antes."
        show favor_ademar reacao at favor_corpo_cinema
        favor_ademar "Assim venho sem ensaiar uma fala que ninguém pediu."
        call screen favor_folha(_("Qual sessão podemos anunciar?"), [(_("Cópia disponível"), _("A curta é uma montagem completa de Rita. A longa não foi recebida.")), (_("Conversa de Ademar"), _("Ele aceita conversar se for combinado antes; não quer surpresa diante do público."))], [("curta", _("Exibir a curta com aviso antes da sessão"), _("Cartaz: 12 minutos. O ônibus encerra o filme. Ademar vem como espectador.")), ("comentada", _("Pedir autorização para um trecho separado"), _("Solicitação ficcional a Rita e Ademar. Até resposta, o trecho não pode ser exibido nem colado ao filme.")), ("roda", _("Fazer uma roda de relatos"), _("Roda realizada; exibição longa ainda sem data. Fotografia da rua não é final de filme."))], origem=_("Cartaz em preparação · nenhuma mensagem externa"), imagem=favor_historia_asset("cine_cartaz", "artefatos"))
        if _return is False:
            $ localidades_conteudo_limpar()
            $ renpy.hide("celina")
            return False
        $ favor_escolher("cineclube", "formato", _return)
        $ celina_mostrar("preparo", "explicar")
        favor_celina "Agora o cartaz consegue dizer o que a gente de fato tem."
        $ favor_retornar("cineclube", "preparar")
    elif etapa == "evento":
        show bg favor_cine_sala_acesa_publico
        $ celina_mostrar("sessao", "acolher")
        show favor_ademar alternativo_neutral at favor_corpo_cinema
        favor_ademar "Conferi o programa antes de sair. Agora sei para que conversa eu vim."
        call convivencia_trocar_contato("favor_ademar")
        if favor_historia_valor("cineclube", "formato") == "comentada":
            "{i}Antes da sessão, Celina mostra a resposta de Rita: os doze minutos podem ser exibidos, com o trecho separado depois e aviso de sessão comentada. Ademar confirma o uso de sua fala.{/i}"
            $ celina_mostrar("sessao", "conferir")
            favor_celina "Sem colar como se fosse uma montagem da Rita. O intervalo fica visível."
            call convivencia_trocar_contato("favor_celina")
            $ favor_escolher("cineclube", "trecho_autorizado", True)
            $ rw_audio_direct("projecao")
            hide favor_ademar
            call cinema_curta(publico=True)
            call screen favor_folha(_("Sessão comentada"), [(_("Filme · 12 minutos"), _("Portão, toalha, banca, ônibus. Créditos de Rita.")), (_("Depois dos créditos"), _("Trecho separado, autorizado: Ademar e outra pessoa esperam na antiga parada."))], origem=_("Exibição ficcional · duas partes identificadas"), imagem=favor_historia_asset("cine_foto_ademar", "artefatos"))
            $ rw_audio_direct("conversa")
            show favor_ademar alternativo_explicando at favor_corpo_cinema
            favor_ademar "Ela chegou atrasada nesse dia. No filme, espera comigo para sempre."
        elif favor_historia_valor("cineclube", "formato") == "roda":
            "{i}A roda de relatos acontece entre as fileiras. A foto da rua circula, identificada como fotografia; o projetor fica desligado.{/i}"
            show favor_ademar alternativo_explicando at favor_corpo_cinema
            favor_ademar "Tiraram a placa para pintar o muro. Fiquei segurando. Um moço perguntou se eu era o endereço."
            favor_celina "A roda aconteceu. A longa ainda depende da cópia e de uma data; não vou anunciar como assistida."
            $ favor_escolher("cineclube", "longa", "pendente")
        else:
            $ celina_mostrar("sessao", "conferir")
            favor_celina "Antes de apagar a luz: esta é a versão de doze minutos. Termina no ônibus; a conversa da parada não está nesta cópia."
            $ rw_audio_direct("projecao")
            hide favor_ademar
            call cinema_curta(publico=True)
            call screen favor_folha(_("Sessão de 12 minutos"), [(_("Último quadro"), _("O ônibus vazio vira a esquina. A imagem escurece, entram os créditos."))], origem=_("Quando a rua acorda · montagem de Rita"), imagem=favor_historia_asset("cine_quadros_filme", "artefatos"))
            $ rw_audio_direct("conversa")
            show favor_ademar alternativo_explicando at favor_corpo_cinema
            favor_ademar "A rua ficou bonita. Mais apressada do que eu lembro."
        $ celina_mostrar("sessao", "acolher")
        favor_celina "Sua tarefa terminou. Obrigada por ajudar a conferir e ficar até encerrarmos."
        $ favor_retornar("cineclube", "evento")
        $ favor_concluir("cineclube", "formato_realizado")
        menu (tipo="conversa"):
            "Autorizar uma lembrança do grupo":
                $ favor_escolher("cineclube", "foto", "grupo_autorizado")
            "Preferir a lembrança das cadeiras vazias":
                $ favor_escolher("cineclube", "foto", "cadeiras")
        show favor_ademar alternativo_reacao at favor_corpo_cinema
        favor_ademar "O relato pode guardar por escrito no seu caderno. Não precisa me fazer famoso."
        menu (tipo="conversa"):
            "Guardar a transcrição autorizada":
                $ favor_escolher("cineclube", "relato_guardado", True)
            "Só ouvir e guardar a conversa na memória":
                $ favor_escolher("cineclube", "relato_guardado", False)
        $ rw_audio_direct("presente")
        # O programa que Celina entrega descreve o formato que de fato aconteceu.
        $ renpy.dynamic("fh_cartao")
        $ fh_cartao = {
            "comentada": _("Celina oferece o cartão de participante e o programa da sessão comentada, com o filme e o trecho autorizado em partes identificadas. Não são vaga garantida nem acesso livre à cabine."),
            "roda": _("Celina oferece o cartão de participante e o programa da roda realizada, com a exibição longa anunciada, sem data. Não são vaga garantida nem acesso livre à cabine."),
        }.get(favor_historia_valor("cineclube", "formato"), _("Celina oferece o cartão de participante e o programa da sessão curta, com os doze minutos e o aviso. Não são vaga garantida nem acesso livre à cabine."))
        call favor_historia_presente("cineclube", "cine_cartao_programa", fh_cartao)
    elif etapa == "retorno":
        $ celina_mostrar("sessao", "explicar")
        if favor_historia_valor("cineclube", "formato") == "roda":
            favor_celina "O cartaz da roda ficou aqui. A longa continua esperando confirmação."
            call convivencia_trocar_contato("favor_celina")
            "{i}No programa preso ao lado, duas linhas separadas: ‘Roda de relatos · realizada’ e ‘Exibição longa · anunciada, sem data’.{/i}"
        else:
            favor_celina "Guardei o programa que você ajudou a corrigir. Da próxima confiro a duração antes de ligar o projetor."
            if favor_historia_valor("cineclube", "formato") == "comentada" and favor_historia_valor("cineclube", "trecho_autorizado"):
                favor_celina "Ele ficou com as duas partes identificadas: os doze minutos de Rita e, depois dos créditos, o trecho que ela e o Ademar autorizaram."
            else:
                "{i}No programa colado ao cartaz: doze minutos, e o ônibus encerra o filme. A conversa da parada não consta.{/i}"
        # Privacidade: o eco segue exatamente o que a pessoa autorizou ou recusou na sessão.
        $ renpy.dynamic("fh_foto", "fh_relato")
        $ fh_foto = favor_historia_valor("cineclube", "foto")
        $ fh_relato = favor_historia_valor("cineclube", "relato_guardado")
        if fh_foto == "grupo_autorizado":
            favor_celina "A lembrança do grupo ficou no arquivo do cineclube porque todo mundo que aparece autorizou. Fora dali, eu não mostro."
        elif fh_foto == "cadeiras":
            favor_celina "Você preferiu a foto das cadeiras vazias. Ninguém precisa explicar por que está ali."
        if fh_relato is True:
            "{i}A transcrição autorizada do relato de Ademar está no seu caderno, do jeito que ele deixou.{/i}"
        elif fh_relato is False:
            "{i}O relato de Ademar ficou só na memória: nada dele foi anotado.{/i}"
        call favor_historia_acesso("cineclube", _("Celina oferece uma visita de vinte minutos à cabine, acompanhada e só com materiais autorizados por Rita."))
        $ favor_retornar("cineclube", "retorno")
    elif etapa == "continuidade":
        $ celina_mostrar("preparo", "conferir")
        favor_celina "Confirmamos esta janela. Pode entrar comigo. Os arquivos pessoais da montadora ficam fechados."
        call convivencia_trocar_contato("favor_celina")
        favor_celina "Hoje temos outra programação: Maré de Estrelas, um filme original apresentado em três quadros. Se preferir, ficamos só na visita combinada."
        call cinema_abertura
        $ favor_escolher("cineclube", "mare_estrelas_assistido", bool(_return) or favor_historia_valor("cineclube", "mare_estrelas_assistido", False))
        "{i}Ela abre a cópia liberada e aponta a duração antes da primeira imagem. Você compara com o programa que foi usado na sessão.{/i}"
        $ celina_mostrar("preparo", "explicar")
        favor_celina "Uma linha tão pequena, e mudou aquela tarde inteira."
        # Anunciada e assistida são registros diferentes: só a exibição vista até o fim conta.
        if favor_historia_valor("cineclube", "mare_estrelas_assistido"):
            favor_celina "Marquei Maré de Estrelas como assistida. A cópia longa de Quando a rua acorda segue sem chegar; nela eu não marco nada."
        else:
            favor_celina "Maré de Estrelas fica só anunciada no programa. Eu só conto como assistida depois que alguém vê até o fim."
        $ favor_retornar("cineclube", "continuidade")
    $ localidades_conteudo_limpar()
    $ renpy.hide("celina")
    return True
