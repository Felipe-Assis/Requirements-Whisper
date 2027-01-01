# Saguão: Celina perto da bilheteria e Ademar mais longe, junto da porta da sala.
define CINE_CELINA_PERTO = planos_pessoa(580, 1240, 0.8)
define CINE_CELINA_CARTAZ = planos_pessoa(1200, 1130, 0.74)
define CINE_ADEMAR_PORTA = planos_pessoa(1190, 970, 0.57)
# Sala vista da tela: Celina no corredor, Ademar em pé na frente da primeira fileira ou sentado nela.
define CINE_CELINA_CORREDOR = planos_pessoa(1550, 1010, 0.6)
define CINE_ADEMAR_FRENTE = planos_pessoa(560, 1522, 0.94)
define CINE_ADEMAR_SENTADO = planos_pessoa(560, 1330, 0.72)
define CINE_CELINA_CABINE = planos_pessoa(1080, 1130, 0.7)

label favor_historia_cineclube(etapa="preparar"):
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    call favor_historia_cineclube_cena(etapa) from _favor_historia_cineclube_cena
    $ fh_cena_ok = _return
    $ g3_fecha(fh_cena_antes)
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
        $ celina_mostrar("preparo", "acolher", lugar=CINE_CELINA_PERTO)
        $ cam25_foco(0.35, 0.3, 1.08, t=2.6)
        "{i}No saguão do Cineclube do Centro, [NOME_FAVOR_CELINA], que cuida da programação e da projeção, segura um envelope aberto e um cartaz pela metade.{/i}"
        favor_celina "Você chegou bem na hora de eu fingir que tá tudo pronto. Quer conferir a sessão comigo? Hoje são quarenta e cinco minutos. A sessão é em outro dia e leva uma hora."
        call convivencia_trocar_contato("favor_celina")
        $ cam25_sai()
        call favor_historia_convite("cineclube")
        if not _return:
            favor_celina "A sua cadeira eu só reservo se você confirmar. E o cartaz continua por aqui."
            $ localidades_conteudo_limpar()
            $ renpy.hide("celina")
            return False
        call screen favor_folha(_("Quando a rua acorda"), [(_("Quatro quadros da cópia recebida"), _("Portão levantando. Mãos estendendo uma toalha. Banca de frutas. Ônibus vazio virando a esquina.")), (_("Fim da cópia"), _("A projeção escurece depois do ônibus. Duração: 12 minutos."))], origem=_("Filme ficcional do cineclube · leitura sem espera real"), imagem=favor_historia_asset("cine_quadros_filme", "artefatos"))
        $ renpy.hide("celina")
        with None
        $ cg_mostrar("favor_cineclube")
        favor_celina "Ué, acabou? Eu lembrava de outra última cena!"
        "{i}O envelope de Rita, a montadora, distingue as duas cópias: doze minutos de percurso; dezoito incluem a conversa na antiga parada.{/i}"
        "{i}[NOME_FAVOR_ADEMAR], um dos moradores filmados, veio conferir a sessão para a qual foi convidado e ouve da porta da sala.{/i}"
        favor_ademar "Minha filha perguntou se eu tinha tempo de fala."
        # A troca de contato fecha a ilustração: a conversa segue no saguão, com os dois em cena.
        $ cg_retirar(animar=False)
        $ celina_mostrar("preparo", "conferir", lugar=CINE_CELINA_PERTO)
        show favor_ademar neutral at CINE_ADEMAR_PORTA
        with corte_de_plano
        call convivencia_trocar_contato("favor_ademar")
        favor_celina "Na cópia que chegou, a sua conversa não aparece. Desculpa, eu devia ter conferido antes de convidar o senhor desse jeito."
        favor_ademar "Ah... Eu nem lembrava o que eu tinha dito. Eu lembrava era de quem tava do meu lado."
        favor_ademar "Mas eu fico, vamos combinar isso."
        $ cam25_foco(0.63, 0.35, 1.14)
        show favor_ademar explicando at CINE_ADEMAR_PORTA
        favor_ademar "Se for ter conversa, eu prefiro saber antes."
        show favor_ademar reacao at CINE_ADEMAR_PORTA
        favor_ademar "Assim eu não fico em casa ensaiando uma fala que ninguém pediu."
        $ cam25_sai()
        $ rw_audio_direct("climax")
        call screen favor_folha(_("Qual sessão podemos anunciar?"), [(_("Cópia disponível"), _("A curta é uma montagem completa de Rita. A longa não foi recebida.")), (_("Conversa de Ademar"), _("Ele aceita conversar se for combinado antes; não quer surpresa diante do público."))], [("curta", _("Exibir a curta com aviso antes da sessão"), _("Cartaz: 12 minutos. O ônibus encerra o filme. Ademar vem como espectador.")), ("comentada", _("Pedir autorização para um trecho separado"), _("Solicitação ficcional a Rita e Ademar. Até resposta, o trecho não pode ser exibido nem colado ao filme.")), ("roda", _("Fazer uma roda de relatos"), _("A roda entra no programa. O longa continua sem data. A foto da rua vai com legenda de foto."))], origem=_("Cartaz em preparação · nenhuma mensagem externa"), imagem=favor_historia_asset("cine_cartaz", "artefatos"))
        if _return is False:
            favor_celina "Deixa o cartaz aqui comigo. Enquanto a gente não decidir, eu não anuncio nada."
            $ localidades_conteudo_limpar()
            $ renpy.hide("celina")
            return False
        $ favor_escolher("cineclube", "formato", _return)
        $ celina_mostrar("preparo", "explicar", lugar=CINE_CELINA_PERTO)
        $ cam25_foco(0.92, 0.35, 1.14, t=2.6)
        favor_celina "Agora sim o cartaz diz o que a gente tem de verdade."
        $ cam25_sai(0)
        $ favor_retornar("cineclube", "preparar")
    elif etapa == "evento":
        # Contraplano: a sala vista da tela, com o público de frente e a janela da cabine no alto.
        $ g3_plano("favor_cine_plateia_g3")
        $ celina_mostrar("sessao", "acolher", lugar=CINE_CELINA_CORREDOR)
        show favor_ademar alternativo_neutral at CINE_ADEMAR_FRENTE
        with corte_de_plano
        "{i}É dia de sessão no cineclube. O público já ocupa as fileiras, e [NOME_FAVOR_ADEMAR] veio falar com você antes de se sentar.{/i}"
        favor_ademar "Hoje eu conferi o programa antes de sair de casa. Agora eu sei pra que conversa eu vim."
        call convivencia_trocar_contato("favor_ademar")
        if favor_historia_valor("cineclube", "formato") == "comentada":
            "{i}Antes da sessão, Celina mostra a resposta de Rita: os doze minutos podem ser exibidos, com o trecho separado depois e aviso de sessão comentada. Ademar confirma o uso de sua fala.{/i}"
            $ celina_mostrar("sessao", "conferir", lugar=CINE_CELINA_CORREDOR)
            $ cam25_foco(0.75, 0.3, 1.12)
            favor_celina "O trecho vai separado, pra ninguém achar que foi a Rita que montou assim. Dá pra ver o intervalo entre um e outro."
            call convivencia_trocar_contato("favor_celina")
            $ cam25_sai()
            $ favor_escolher("cineclube", "trecho_autorizado", True)
            $ rw_audio_direct("projecao")
            hide favor_ademar
            call cinema_curta(publico=True)
            call screen favor_folha(_("Sessão comentada"), [(_("Filme · 12 minutos"), _("Portão, toalha, banca, ônibus. Créditos de Rita.")), (_("Depois dos créditos"), _("Trecho separado, autorizado: Ademar e outra pessoa esperam na antiga parada."))], origem=_("Exibição ficcional · duas partes identificadas"), imagem=favor_historia_asset("cine_foto_ademar", "artefatos"))
            $ rw_audio_direct("conversa")
            $ g3_plano("favor_cine_plateia_g3")
            show favor_ademar alternativo_explicando at CINE_ADEMAR_FRENTE
            with corte_de_plano
            $ cam25_foco(0.35, 0.3, 1.1, t=2.4)
            favor_ademar "Nesse dia ela chegou atrasada. E aí, na tela, ela fica esperando comigo pra sempre."
        elif favor_historia_valor("cineclube", "formato") == "roda":
            "{i}A roda de relatos acontece entre as fileiras. A foto da rua circula, identificada como fotografia; o projetor fica desligado.{/i}"
            show favor_ademar poltrona at CINE_ADEMAR_SENTADO
            $ cam25_foco(0.32, 0.35, 1.1, t=2.4)
            favor_ademar "Tiraram a placa pra pintar o muro e eu fiquei segurando. Aí passou um moço e perguntou se eu era o endereço!"
            $ cam25_foco(0.75, 0.3, 1.1)
            favor_celina "A roda a gente fez, essa eu já posso anotar. Agora, a versão longa ainda tá sem cópia e sem data. Não vou anunciar como se alguém já tivesse assistido."
            $ favor_escolher("cineclube", "longa", "pendente")
        else:
            $ celina_mostrar("sessao", "conferir", lugar=CINE_CELINA_CORREDOR)
            favor_celina "Gente, antes de eu apagar a luz: esta é a versão de doze minutos. Ela termina no ônibus, e a conversa da parada não tá nesta cópia."
            $ rw_audio_direct("projecao")
            hide favor_ademar
            call cinema_curta(publico=True)
            call screen favor_folha(_("Sessão de 12 minutos"), [(_("Último quadro"), _("O ônibus vazio vira a esquina. A imagem escurece, entram os créditos."))], origem=_("Quando a rua acorda · montagem de Rita"), imagem=favor_historia_asset("cine_quadros_filme", "artefatos"))
            $ rw_audio_direct("conversa")
            # Ele assistiu com o público: a conversa depois do filme é da poltrona.
            $ g3_plano("favor_cine_plateia_g3")
            show favor_ademar poltrona at CINE_ADEMAR_SENTADO
            with corte_de_plano
            $ cam25_foco(0.32, 0.35, 1.1, t=2.4)
            favor_ademar "A rua ficou bonita. Só tá mais apressada do que eu lembro."
        $ cam25_sai()
        $ celina_mostrar("sessao", "acolher", lugar=CINE_CELINA_CORREDOR)
        call favor_cineclube_sombras from _jl_favor_cineclube_sombras
        favor_celina "Pronto, daqui pra frente eu me viro. Obrigada por conferir tudo comigo e ficar até o fim."
        $ favor_retornar("cineclube", "evento")
        $ favor_concluir("cineclube", "formato_realizado")
        favor_celina "Posso tirar uma foto pro arquivo do cineclube? Se alguém não quiser aparecer, eu tiro só das cadeiras."
        menu (tipo="conversa"):
            "Autorizar uma lembrança do grupo":
                $ favor_escolher("cineclube", "foto", "grupo_autorizado")
                "{i}Ela faz a foto com quem topou aparecer.{/i}"
            "Preferir a lembrança das cadeiras vazias":
                $ favor_escolher("cineclube", "foto", "cadeiras")
                "{i}Ela espera a sala esvaziar e fotografa as cadeiras.{/i}"
        show favor_ademar alternativo_reacao at CINE_ADEMAR_FRENTE
        favor_ademar "O que eu contei você pode anotar no seu caderno. Só não precisa me fazer famoso!"
        menu (tipo="conversa"):
            "Guardar a transcrição autorizada":
                $ favor_escolher("cineclube", "relato_guardado", True)
                if favor_historia_valor("cineclube", "formato") == "roda":
                    favor_ademar "Anotou que eu tava segurando a placa? Se esquecer essa parte, como é que eu viro endereço?"
                else:
                    favor_ademar "Você escreveu ‘ponto’ onde eu disse ‘parada’? Deixa, o ônibus era o mesmo."
            "Só ouvir e guardar a conversa na memória":
                $ favor_escolher("cineclube", "relato_guardado", False)
                favor_ademar "Melhor ainda! Se esquecer um pedaço, me pergunta."
        $ rw_audio_direct("presente")
        # O programa que Celina entrega descreve o formato que de fato aconteceu.
        $ renpy.dynamic("fh_cartao")
        $ fh_cartao = {
            "comentada": _("Celina oferece o cartão de participante e o programa da sessão comentada, com o filme e o trecho autorizado em partes identificadas. Não são vaga garantida nem acesso livre à cabine."),
            "roda": _("Celina oferece o cartão de participante e o programa da roda realizada, com a exibição longa anunciada, sem data. Não são vaga garantida nem acesso livre à cabine."),
        }.get(favor_historia_valor("cineclube", "formato"), _("Celina oferece o cartão de participante e o programa da sessão curta, com os doze minutos e o aviso. Não são vaga garantida nem acesso livre à cabine."))
        call favor_historia_presente("cineclube", "cine_cartao_programa", fh_cartao)
        if jl_feitos.get("sombra") and favor_historia_valor("cineclube", "presente_cine_cartao_programa"):
            call screen favor_folha(_("Verso do programa"), [(_("No fim do encontro"), _("Sombras de quem ficou: um ônibus, uma banca e Ademar na parada."))], origem=_("Recorte de Celina, feito das sombras de hoje"), imagem=JL_PASTA + "objetos/cine_programa_verso.webp")
    elif etapa == "retorno":
        $ celina_mostrar("sessao", "explicar", lugar=CINE_CELINA_CARTAZ)
        # Devagar até o programa preso na parede, que é o assunto.
        $ cam25_foco(0.8, 0.35, 1.12, t=3.0)
        if favor_historia_valor("cineclube", "formato") == "roda":
            favor_celina "O cartaz da roda ficou aqui. A versão longa continua esperando confirmação."
            call convivencia_trocar_contato("favor_celina")
            "{i}No programa preso ao lado, duas linhas separadas: ‘Roda de relatos · realizada’ e ‘Exibição longa · anunciada, sem data’.{/i}"
        else:
            favor_celina "Guardei o programa que você me ajudou a corrigir. Da próxima vez eu confiro a duração antes de ligar o projetor."
            if favor_historia_valor("cineclube", "formato") == "comentada" and favor_historia_valor("cineclube", "trecho_autorizado"):
                favor_celina "No programa, as duas partes ficaram bem separadas: os doze minutos da Rita e, depois dos créditos, o trecho que ela e o Seu Ademar autorizaram."
            else:
                "{i}No programa colado ao cartaz: doze minutos, e o ônibus encerra o filme. A conversa da parada não consta.{/i}"
        $ cam25_sai()
        # Privacidade: o eco segue exatamente o que a pessoa autorizou ou recusou na sessão.
        $ renpy.dynamic("fh_foto", "fh_relato")
        $ fh_foto = favor_historia_valor("cineclube", "foto")
        $ fh_relato = favor_historia_valor("cineclube", "relato_guardado")
        if fh_foto or fh_relato is not None:
            # Assunto reservado: o saguão desfoca e a conversa fica mais perto.
            $ cam25_foco(0.6, 0.2, 1.16, t=2.0, desfoque=5)
        if fh_foto == "grupo_autorizado":
            favor_celina "A foto do grupo ficou no arquivo do cineclube, porque todo mundo que aparece nela autorizou. Fora dali eu não mostro pra ninguém."
        elif fh_foto == "cadeiras":
            favor_celina "A gente ficou com a foto das cadeiras vazias. Quem tava na sessão pode ficar à vontade, que ninguém aparece."
        if fh_relato is True:
            "{i}A transcrição autorizada do relato de Ademar está no seu caderno, do jeito que ele deixou.{/i}"
        elif fh_relato is False:
            "{i}O relato de Ademar ficou só na memória: nada dele foi anotado.{/i}"
        favor_celina "E pra você, o que ficou daquela sessão?"
        menu (tipo="conversa"):
            "O ônibus indo embora" if favor_historia_valor("cineclube", "formato") != "roda":
                favor_celina "O Seu Ademar pergunta desse ônibus até hoje."
            "A conversa com o Ademar":
                favor_celina "Pra mim também. Pena que isso não cabe no cartaz."
            "Quero ver a longa":
                favor_celina "Eu também! Quando tiver data, eu escrevo no cartaz."
        $ cam25_sai()
        call favor_historia_acesso("cineclube", _("Celina oferece uma visita de vinte minutos à cabine, acompanhada e só com materiais autorizados por Rita."))
        $ favor_retornar("cineclube", "retorno")
    elif etapa == "continuidade":
        $ g3_plano("favor_cine_cabine_g3")
        $ celina_mostrar("preparo", "conferir", lugar=CINE_CELINA_CABINE)
        with corte_de_plano
        $ cam25_foco(0.4, 0.35, 1.08, t=3.0)
        favor_celina "Esse horário tá confirmado, pode entrar comigo. Só os arquivos pessoais da montadora ficam fechados."
        call convivencia_trocar_contato("favor_celina")
        favor_celina "Hoje tem outro filme na programação: Maré de Estrelas, um original contado em três quadros. Mas, se preferir, a gente fica só na visita."
        $ cam25_sai()
        call cinema_abertura
        $ favor_escolher("cineclube", "mare_estrelas_assistido", bool(_return) or favor_historia_valor("cineclube", "mare_estrelas_assistido", False))
        $ g3_plano("favor_cine_cabine_g3")
        $ celina_mostrar("preparo", "conferir", lugar=CINE_CELINA_CABINE)
        with corte_de_plano
        "{i}Ela abre a cópia liberada e aponta a duração antes da primeira imagem. Você compara com o programa que foi usado na sessão.{/i}"
        $ celina_mostrar("preparo", "explicar", lugar=CINE_CELINA_CABINE)
        $ cam25_foco(0.58, 0.3, 1.1)
        favor_celina "Uma linha desse tamanhinho, e mudou aquela tarde inteira!"
        # Anunciada e assistida são registros diferentes: só a exibição vista até o fim conta.
        if favor_historia_valor("cineclube", "mare_estrelas_assistido"):
            favor_celina "Maré de Estrelas eu marquei como assistida. A cópia longa de Quando a rua acorda ainda não chegou, nessa eu não marco nada."
        else:
            favor_celina "Por enquanto, Maré de Estrelas fica só anunciada no programa. Pra eu marcar como assistida, alguém tem que ver até o fim."
        $ cam25_sai()
        $ favor_retornar("cineclube", "continuidade")
    $ localidades_conteudo_limpar()
    $ renpy.hide("celina")
    return True

# Convite para o jogo "Sombra na tela" (scripts/mechanics/jogo_sombra.rpy), depois da sessão ou da roda.
label favor_cineclube_sombras:
    if favor_historia_valor("cineclube", "formato") == "roda":
        favor_celina "Ninguém levantou ainda! Com a luminária acesa na frente da tela, dá pra gente fazer um filme de sombras. Quer tentar?"
    else:
        favor_celina "O projetor ainda tá ligado e sobrou essa tela enorme. Quer fazer um filme de sombras com o que tem na mesa?"
    menu (tipo="conversa"):
        "Fazer o filme de sombras com os dois.":
            call jl_sombra_jogo from _jl_favor_cineclube_sombras_jogo
            favor_ademar "Esperei tanto ônibus ali e nunca reparei que eu dava sombra."
        "Encerrar a sessão por aqui.":
            favor_celina "Então eu desligo tudo. A mesa eu arrumo depois."
    return
