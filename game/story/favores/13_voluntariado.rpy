label favor_historia_voluntariado(etapa="preparar"):
    $ set_available("all")
    $ cenario_servico_mostrar()
    $ favor_historia_pessoa("aline", "retorno_neutral" if etapa in ("retorno", "continuidade") else "neutral")
    if etapa == "preparar":
        "{i}Pela janela, o começo da ladeira e um varal de casa. Uma pessoa devolve lápis, agradece e segue. Aline prende uma faixa com o cotovelo.{/i}"
        $ favor_historia_pessoa("aline", "positive")
        favor_aline "Minha terceira mão desapareceu. Deve estar na gaveta de barbante. Alcança a fita?"
        call convivencia_trocar_contato("favor_aline")
        $ favor_historia_pessoa("aline", "neutral")
        "{i}Duas oficinas, dois horários sobrepostos na faixa.{/i}"
        favor_aline "No cartaz cabe perfeitamente. Na sala, estou investigando. Me ajuda quarenta e cinco minutos? Não estou te recrutando escondido para sábado."
        call favor_historia_convite("voluntariado")
        if not _return:
            favor_aline "Pode vir conhecer uma oficina sem escala de serviço. Vou acertar o urgente com o pessoal daqui."
            $ localidades_conteudo_limpar()
            return False
        $ localidades_conteudo_mostrar("pontes", "preparar")
        call screen favor_folha(_("Quem cabe no papel"), [(_("Aline · confirmado"), _("Manhã, oficina de cadernos e organização. Precisa sair às 12h.")), (_("Rosa · confirmado"), _("10h–12h, apoio de montagem e recolhimento. Não ofereceu dar uma oficina.")), (_("Davi · aguardando resposta"), _("Chega às 14h; ainda não confirmou se fica até 16h.")), (_("Pessoa extra"), _("Cartão vazio. Não representa alguém confirmado."))], origem=_("Disponibilidades fictícias · Janela Aberta"), imagem=favor_historia_asset("pontes_cartoes_disponibilidade", "artefatos"))
        $ favor_historia_pessoa("aline", "thinking")
        favor_aline "Li ‘ajudar’ e completei o resto sozinha. Já distribuí carimbo para uma versão imaginária de uma pessoa."
        $ favor_historia_pessoa("aline", "neutral")
        $ cg_mostrar("favor_voluntariado")
        "{i}Ela retira a fita do cartão vazio e o vira para usar como rascunho.{/i}"
        $ cg_retirar()
        call screen favor_folha(_("O sábado possível"), [(_("O que Aline quer preservar"), _("Uma mesa onde dê para terminar algo e tempo para Rosa recolher o material sem esticar o dia."))], [("turnos", _("Manhã confirmada e tarde explicitamente pendente"), _("Cadernos, 10h–12h, Aline com apoio de Rosa. Carimbos, 14h–16h, só se Davi confirmar; avisar antes do sábado.")), ("menor", _("Uma oficina menor pela manhã"), _("Cadernos, 10h–12h. Carimbos ficam para próxima data a combinar; ninguém cobre um turno imaginário."))], origem=_("Calendário revisado, ainda não oficina realizada"))
        if _return is False:
            $ localidades_conteudo_limpar()
            return False
        $ favor_escolher("voluntariado", "plano", _return)
        favor_aline "Vou confirmar a função de Rosa com as palavras que ela usou."
        "{i}Na conversa ficcional de Aline, chega a resposta: apoio de montagem e recolhimento, como combinado.{/i}"
        favor_aline "Agora o quadradinho tem uma conversa dentro."
        menu (tipo="conversa"):
            "Uma mesa comprida, ferramentas no centro":
                $ favor_escolher("voluntariado", "mesa", "comprida")
            "Duas mesas menores, materiais divididos":
                $ favor_escolher("voluntariado", "mesa", "duas")
        favor_aline "Conferi a caixa: cabe assim. Vamos manter passagem livre."
        menu (tipo="conversa"):
            "Entregar o calendário revisado a Aline":
                $ favor_escolher("voluntariado", "calendario_aprovado", True)
                $ favor_retornar("voluntariado", "preparar")
                favor_aline "Consigo olhar para sábado sem fazer conta com o ombro. Depois te conto o que aconteceu."
            "Deixar como rascunho, sem substituir o aviso":
                $ localidades_conteudo_limpar()
                return False
    elif etapa == "retorno":
        "{i}Depois do sábado, há aparas numa caixa e um caderno amarelo sobre a mesa. Você veio ouvir o relato; não esteve automaticamente na oficina.{/i}"
        if favor_historia_valor("voluntariado", "plano") == "turnos":
            favor_aline "Davi confirmou que não conseguiria ficar. Avisei antes. De manhã teve caderno; à tarde não houve oficina extra. Não pedi para Rosa cobrir."
            call convivencia_trocar_contato("favor_aline")
            $ favor_escolher("voluntariado", "tarde", "adiada")
        else:
            favor_aline "Terminamos os cadernos e guardamos a mesa com Rosa. Os carimbos ficaram na caixa. A próxima data ainda precisa ser combinada."
            $ favor_escolher("voluntariado", "tarde", "nao_programada")
        $ localidades_conteudo_mostrar("pontes", "retorno")
        # Evolução H3, linha do voluntariado no plano 2026-11-20: o aviso do mural diz o que coube, o que ficou
        # adiado e que ouvir o relato não é presença. Nenhum caminho registra presença no sábado.
        "{i}Aline cola o aviso novo no mural, por cima do antigo.{/i}"
        if favor_historia_valor("voluntariado", "tarde") == "adiada":
            call screen favor_folha(_("Mural do sábado"), [(_("Manhã · realizada"), _("Cadernos, 10h–12h, com Aline e Rosa. A mesa foi guardada às 12h.")), (_("Tarde · adiada"), _("Carimbos, 14h–16h, não aconteceram: Davi avisou antes que não ficaria. Sem data nova, e ninguém cobriu o turno.")), (_("Você"), _("Ouviu o relato de Aline. Não esteve na oficina, e o mural não diz que esteve."))], origem=_("Aviso afixado depois do sábado"))
        else:
            call screen favor_folha(_("Mural do sábado"), [(_("Manhã · realizada"), _("Cadernos, 10h–12h, com Aline e Rosa. A mesa foi guardada às 12h.")), (_("Tarde · sem data"), _("Os carimbos ficaram na caixa. A próxima data ainda está por combinar.")), (_("Você"), _("Ouviu o relato de Aline. Não esteve na oficina, e o mural não diz que esteve."))], origem=_("Aviso afixado depois do sábado"))
        $ favor_historia_pessoa("aline", "retorno_thinking")
        if favor_historia_valor("voluntariado", "mesa") == "comprida":
            favor_aline "Três pessoas procuraram a mesma tesoura. A solução foi pedir. Revolucionário."
        else:
            favor_aline "Faltou cola de um lado. Alternamos os potes. Na próxima já sei o que separar."
        $ favor_historia_pessoa("aline", "retorno_positive")
        favor_aline "Rosa sentou para fazer um caderno também. O amarelo é meu, fiz no fim. Não vou abrir oficina de capas perfeitas."
        $ favor_historia_pessoa("aline", "retorno_neutral")
        menu (tipo="conversa"):
            "Guardar foto consentida da mesa vazia e do caderno":
                favor_aline "Essa lembrança pode levar, sem rostos."
                $ favor_escolher("voluntariado", "lembranca", "foto_mesa")
            "Guardar só uma anotação do relato":
                $ favor_escolher("voluntariado", "lembranca", "relato")
        $ favor_retornar("voluntariado", "retorno")
        $ favor_concluir("voluntariado", "calendario_e_devolutiva")
        call favor_historia_acesso("voluntariado", _("Aline oferece consultar uma reserva de quarenta e cinco minutos na sala de fazer, para montar seu próprio caderno. A chave só é retirada presencialmente na sessão e devolvida antes de sair."))
    elif etapa == "continuidade":
        favor_aline "Esta sala está reservada para a gente agora. Continuo no centro durante a sessão. A chave volta ao balcão antes da saída."
        call convivencia_trocar_contato("favor_aline")
        $ renpy.dynamic("fh_chave")
        $ fh_chave = favor_emprestar("voluntariado", "pontes_chave", NOME_FAVOR_ALINE, im_semana_atual)
        if not fh_chave:
            favor_aline "A retirada não foi confirmada. Vamos manter a reserva pendente, sem entrar."
            $ localidades_conteudo_limpar()
            return False
        $ localidades_conteudo_mostrar("pontes", "continuidade")
        "{i}Aline separa papel e cola para este caderno. Você compara a dobra antes de colar; uma borda fica ligeiramente torta.{/i}"
        favor_aline "O meu ficou assim também. Quer reforçar essa dobra ou manter a marca?"
        menu (tipo="conversa"):
            "Reforçar a dobra antes de encerrar":
                $ favor_escolher("voluntariado", "caderno", "reforcado")
            "Manter a marca e terminar o caderno":
                $ favor_escolher("voluntariado", "caderno", "marca")
        $ favor_entregar("voluntariado", "pontes_caderno")
        "{i}Você recolhe as aparas e devolve a chave. Ela volta ao gancho, e o caderno feito fica com você.{/i}"
        $ localidades_conteudo_limpar()
        $ favor_devolver("voluntariado", "pontes_chave")
        favor_aline "Hoje preparei a sala sabendo o que vinha. Foi bom ter você aqui no horário combinado."
        $ favor_retornar("voluntariado", "continuidade")
    $ renpy.hide("favor_pessoa")
    $ renpy.hide("favor_banco")
    $ localidades_conteudo_limpar()
    return True
