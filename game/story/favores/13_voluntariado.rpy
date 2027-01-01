# Longe, com a faixa; perto, depois da fita; na volta, junto do mural; no caderno, ao nosso lado.
define ALINE_FAIXA = planos_pessoa(980, 965, 0.57)
define ALINE_PERTO = planos_pessoa(1240, 1255, 0.82)
define ALINE_MURAL = planos_pessoa(660, 1190, 0.76)
define ALINE_PORTA = planos_pessoa(1180, 1130, 0.72)
define ALINE_BANCADA = planos_pessoa(960, 1080, 1.0)

label favor_historia_voluntariado(etapa="preparar"):
    $ renpy.dynamic("fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    $ set_available("all")
    $ cenario_servico_mostrar()
    if etapa == "preparar":
        "{i}Pela janela da sala comunitária do Centro Pontes, o começo da ladeira e um varal de casa. Uma pessoa devolve lápis, agradece e segue.{/i}"
        $ favor_historia_pessoa("aline", "faixa", lugar=ALINE_FAIXA)
        "{i}Aline, que organiza as oficinas, prende uma faixa com o cotovelo.{/i}"
        $ cam25_foco(0.52, 0.35, 1.12, t=2.2)
        favor_aline "Me alcança a fita, por favor? Eu tô com as duas mãos ocupadas aqui."
        call convivencia_trocar_contato("favor_aline")
        $ cam25_sai(0)
        $ favor_historia_pessoa("aline", "neutral", lugar=ALINE_PERTO)
        "{i}Duas oficinas, dois horários sobrepostos na faixa.{/i}"
        favor_aline "No cartaz coube direitinho. Na sala, eu ainda tô investigando. Me ajuda uns quarenta e cinco minutos? E calma, que eu não tô te recrutando escondido pra sábado."
        call favor_historia_convite("voluntariado")
        if not _return:
            favor_aline "Tranquilo! Quando quiser, vem só conhecer uma oficina, sem entrar em escala nenhuma. O urgente eu acerto com o pessoal daqui."
            $ localidades_conteudo_limpar()
            $ g3_fecha(fh_cena_antes)
            return False
        $ localidades_conteudo_mostrar("pontes", "preparar")
        call screen favor_folha(_("Quem cabe no papel"), [(_("Aline · confirmado"), _("Manhã, oficina de cadernos e organização. Precisa sair às 12h.")), (_("Rosa · confirmado"), _("10h–12h, apoio de montagem e recolhimento. Não ofereceu dar uma oficina.")), (_("Davi · aguardando resposta"), _("Chega às 14h; ainda não confirmou se fica até 16h.")), (_("Pessoa extra"), _("Cartão vazio. Não representa alguém confirmado."))], origem=_("Disponibilidades fictícias · Janela Aberta"), imagem=favor_historia_asset("pontes_cartoes_disponibilidade", "artefatos"))
        $ favor_historia_pessoa("aline", "thinking", lugar=ALINE_PERTO)
        favor_aline "Eu li ‘ajudar’ e já fui separando o carimbo. Nem perguntei se a pessoa queria fazer isso."
        $ renpy.hide("favor_pessoa")
        with None
        $ cg_mostrar("favor_voluntariado")
        "{i}Ela retira a fita do cartão vazio e o vira para usar como rascunho.{/i}"
        $ cg_retirar(animar=False)
        $ favor_historia_pessoa("aline", "neutral", lugar=ALINE_PERTO)
        with corte_de_plano
        call screen favor_folha(_("O sábado possível"), [(_("O que Aline quer preservar"), _("Uma mesa onde dê para terminar algo e tempo para Rosa recolher o material sem esticar o dia."))], [("turnos", _("Manhã confirmada e tarde explicitamente pendente"), _("Cadernos, 10h–12h, Aline com apoio de Rosa. Carimbos, 14h–16h, só se Davi confirmar; avisar antes do sábado.")), ("menor", _("Uma oficina menor pela manhã"), _("Cadernos, 10h–12h. Carimbos ficam para próxima data a combinar; ninguém cobre um turno imaginário."))], origem=_("Calendário revisado, ainda não oficina realizada"))
        if _return is False:
            favor_aline "Sem problema. Quando a gente decidir, eu respondo pra Rosa."
            $ localidades_conteudo_limpar()
            $ g3_fecha(fh_cena_antes)
            return False
        $ favor_escolher("voluntariado", "plano", _return)
        favor_aline "Vou confirmar com a Rosa usando as palavras dela, pra eu não inventar função de novo."
        "{i}No celular de Aline chega a resposta de Rosa: apoio de montagem e recolhimento, como combinado.{/i}"
        $ cam25_foco(0.68, 0.35, 1.16, t=1.8, desfoque=4)
        favor_aline "A Rosa ajuda a montar e a guardar. E as mesas, como é que a gente arruma?"
        $ cam25_sai()
        menu (tipo="conversa"):
            "Uma mesa comprida, ferramentas no centro":
                $ favor_escolher("voluntariado", "mesa", "comprida")
                favor_aline "Uma só, então. Todo mundo vê a tesoura, e ninguém esconde a cola."
            "Duas mesas menores, materiais divididos":
                $ favor_escolher("voluntariado", "mesa", "duas")
                favor_aline "Duas, então. Eu fico no meio e finjo que é estratégia."
        favor_aline "Conferi na caixa, e o material dá. Só não pode fechar a passagem."
        menu (tipo="conversa"):
            "Entregar o calendário revisado a Aline":
                $ favor_escolher("voluntariado", "calendario_aprovado", True)
                $ favor_retornar("voluntariado", "preparar")
                $ favor_historia_pessoa("aline", "positive", lugar=ALINE_PERTO)
                favor_aline "Obrigada! Agora dá pra pensar em sábado sem ter que refazer as contas toda hora. Depois te conto como foi."
            "Deixar como rascunho, sem substituir o aviso":
                favor_aline "Tá certo. O cartaz antigo fica, e a Rosa eu aviso quando a gente fechar."
                $ localidades_conteudo_limpar()
                $ g3_fecha(fh_cena_antes)
                return False
    elif etapa == "retorno":
        $ favor_historia_pessoa("aline", "retorno_neutral", lugar=ALINE_MURAL)
        "{i}Depois do sábado, há aparas numa caixa e um caderno amarelo sobre a mesa. Você veio saber como foi.{/i}"
        if favor_historia_valor("voluntariado", "plano") == "turnos":
            favor_aline "O Davi me disse que não ia conseguir ficar, e eu avisei todo mundo antes. De manhã teve caderno, de tarde não teve oficina extra. E não pedi pra Rosa cobrir."
            call convivencia_trocar_contato("favor_aline")
            $ favor_escolher("voluntariado", "tarde", "adiada")
        else:
            favor_aline "A gente terminou os cadernos e guardou o material com a Rosa. Os carimbos nem saíram da caixa. Falta combinar a próxima data."
            $ favor_escolher("voluntariado", "tarde", "nao_programada")
        $ localidades_conteudo_mostrar("pontes", "retorno")
        # Evolução H3, linha do voluntariado no plano 2026-11-20: o aviso do mural diz o que coube, o que ficou
        # adiado e que ouvir o relato não é presença. Nenhum caminho registra presença no sábado.
        $ cam25_foco(0.15, 0.4, 1.12, t=2.0)
        "{i}Aline cola o aviso novo no mural, por cima do antigo.{/i}"
        $ cam25_sai()
        if favor_historia_valor("voluntariado", "tarde") == "adiada":
            call screen favor_folha(_("Mural do sábado"), [(_("Manhã · realizada"), _("Cadernos, das 10h às 12h, com Aline e Rosa. Às 12h a sala já estava arrumada.")), (_("Tarde · adiada"), _("Carimbos, 14h–16h, não aconteceram: Davi avisou antes que não ficaria. Sem data nova, e ninguém cobriu o turno.")), (_("Você"), _("Ouviu o relato de Aline. Não esteve na oficina, e o mural não diz que esteve."))], origem=_("Aviso afixado depois do sábado"))
        else:
            call screen favor_folha(_("Mural do sábado"), [(_("Manhã · realizada"), _("Cadernos, das 10h às 12h, com Aline e Rosa. Às 12h a sala já estava arrumada.")), (_("Tarde · sem data"), _("Os carimbos ficaram na caixa. A próxima data ainda está por combinar.")), (_("Você"), _("Ouviu o relato de Aline. Não esteve na oficina, e o mural não diz que esteve."))], origem=_("Aviso afixado depois do sábado"))
        $ favor_historia_pessoa("aline", "retorno_thinking", lugar=ALINE_MURAL)
        if favor_historia_valor("voluntariado", "mesa") == "comprida":
            favor_aline "Ficamos nós duas atrás da mesma tesoura. Era só uma ter pedido pra outra, né?"
        else:
            favor_aline "Faltou cola de um lado, aí a gente foi trocando os potes. Na próxima eu já sei o que separar."
        $ favor_historia_pessoa("aline", "retorno_positive", lugar=ALINE_MURAL)
        $ cam25_foco(0.38, 0.28, 1.16, t=2.0, desfoque=4)
        favor_aline "A Rosa sentou pra fazer um caderno também. O amarelo é meu, fiz no fim. Olha essa capa... Eu é que não dou oficina de capa perfeita!"
        $ favor_historia_pessoa("aline", "retorno_neutral", lugar=ALINE_MURAL)
        $ cam25_sai()
        menu (tipo="conversa"):
            "Guardar foto consentida da mesa vazia e do caderno":
                favor_aline "Essa lembrança pode levar, que não aparece o rosto de ninguém."
                $ favor_escolher("voluntariado", "lembranca", "foto_mesa")
            "Guardar só uma anotação do relato":
                $ favor_escolher("voluntariado", "lembranca", "relato")
                if favor_historia_valor("voluntariado", "mesa") == "comprida":
                    favor_aline "Anota a parte da tesoura! É a única que eu contaria de novo."
                else:
                    favor_aline "Anota a parte da cola! Tinha duas mesas e eu fiz mais viagem que os potes."
        $ favor_retornar("voluntariado", "retorno")
        $ favor_concluir("voluntariado", "calendario_e_devolutiva")
        call favor_historia_acesso("voluntariado", _("Aline oferece consultar uma reserva de quarenta e cinco minutos na sala de fazer, para montar seu próprio caderno. A chave só é retirada presencialmente na sessão e devolvida antes de sair."))
    elif etapa == "continuidade":
        $ favor_historia_pessoa("aline", "retorno_neutral", lugar=ALINE_PORTA)
        favor_aline "A sala é nossa agora, tá reservada. Eu fico aqui no centro o tempo todo. Só não esquece que a chave volta pro balcão antes de você sair."
        call convivencia_trocar_contato("favor_aline")
        $ renpy.dynamic("fh_chave")
        $ fh_chave = favor_emprestar("voluntariado", "pontes_chave", NOME_FAVOR_ALINE, im_semana_atual)
        if not fh_chave:
            favor_aline "Ih, não confirmaram a retirada da chave. Sem ela a gente não entra. Vou deixar a reserva pendente."
            $ localidades_conteudo_limpar()
            $ g3_fecha(fh_cena_antes)
            return False
        $ localidades_conteudo_mostrar("pontes", "continuidade")
        # A chave saiu do gancho: corta para a bancada, ao nosso lado.
        $ g3_plano("favor_pontes_fazer_g3")
        $ favor_historia_pessoa("aline", "caderno", lugar=ALINE_BANCADA)
        with corte_de_plano
        $ cam25_foco(0.45, 0.4, 1.06, t=3.0)
        "{i}Aline separa papel e cola para este caderno. Você compara a dobra antes de colar; uma borda fica ligeiramente torta.{/i}"
        $ cam25_foco(0.4, 0.3, 1.14, t=1.8, desfoque=3)
        favor_aline "O meu ficou assim também. Quer reforçar essa dobra ou deixar a marca?"
        menu (tipo="conversa"):
            "Reforçar a dobra antes de encerrar":
                $ favor_escolher("voluntariado", "caderno", "reforcado")
                favor_aline "Segura uns dez segundos. O meu eu soltei no cinco."
            "Manter a marca e terminar o caderno":
                $ favor_escolher("voluntariado", "caderno", "marca")
                favor_aline "Deixa, vai. Assim você sabe qual é o seu na pilha."
        $ cam25_sai()
        $ favor_entregar("voluntariado", "pontes_caderno")
        "{i}Você recolhe as aparas e devolve a chave. Ela volta ao gancho, e o caderno feito fica com você.{/i}"
        $ localidades_conteudo_limpar()
        $ favor_devolver("voluntariado", "pontes_chave")
        favor_aline "Hoje eu arrumei a sala sabendo quem vinha e a que horas. Que diferença! Gostei de ter você aqui."
        $ favor_retornar("voluntariado", "continuidade")
    $ renpy.hide("favor_pessoa")
    $ renpy.hide("favor_banco")
    $ localidades_conteudo_limpar()
    $ g3_fecha(fh_cena_antes)
    return True
