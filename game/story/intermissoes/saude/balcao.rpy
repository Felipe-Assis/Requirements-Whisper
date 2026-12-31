# J02: uma tarde no balcão, na sexta da semana 2. Só para quem senta no lugar da Sônia.
# O Seu Ivo veio marcar o retorno: a consulta dele é a do segundo encontro da mentoria.

# Perto do balcão: a base das figuras fica fora da tela, com ou sem a caixa de fala.
transform sa_balcao_perto(x):
    xanchor 0.5 xpos x
    yanchor 0.0 ypos 170
    zoom 0.86

label sa_balcao_convite:
    $ sa_balcao_saida, sa_balcao_ponto, sa_balcao_ficha, sa_balcao_faltam = "", "", {}, []
    show expression npc_sprite("saude_npc_recepcao", "positive") as saude_npc_recepcao at sa_balcao_perto(520)
    $ cam25_foco(0.4, 0.4, z=1.08, t=0)
    with corte_com_gente
    if saude_telefone_ponto:
        "{i}Você se apresenta e conta que atendeu a ligação dela outro dia.{/i}"
        saude_npc_recepcao "Ah, bem que eu conheço essa voz! Então senta aqui, que hoje quem digita é você."
    else:
        saude_npc_recepcao "Chegou na melhor hora, sexta à tarde. Senta aqui, hoje quem digita é você."
    menu (tipo="conversa"):
        "Sento. Quem é o primeiro?":
            pass
        "Prefiro só observar e anotar.":
            saude_npc_recepcao "Pode ficar aí, então. Só não repara na bagunça."
            $ cam25_sai(0)
            show expression npc_sprite("saude_npc_recepcao", "thinking") as saude_npc_recepcao at clinica_recepcionista()
            with corte_com_gente
            return

    show expression npc_sprite("saude_npc_recepcao", "neutral") as saude_npc_recepcao
    saude_npc_recepcao "O Seu Ivo. Ele já é da casa, mas a ficha dele ainda tá no papel. Passa pro sistema, que eu vou ali atender o telefone."
    hide saude_npc_recepcao
    show expression npc_sprite("saude_npc_ivo", "positive") as saude_npc_ivo at sa_balcao_perto(1640)
    with dissolve
    "{i}Você dá a volta no balcão e senta. Três pessoas esperam.{/i}"
    saude_npc_ivo "Boa tarde! Eu vim marcar o retorno com a doutora. O cartão do posto eu trouxe."
    window hide
    call screen sa_balcao_digitar
    window auto
    $ sa_balcao_ficha, sa_balcao_faltam = dict(SA_BALCAO_CARTAO), ["cpf"]
    show screen sa_balcao_parado
    show expression npc_sprite("saude_npc_ivo", "thinking") as saude_npc_ivo
    saude_npc_ivo "CPF? Esse ficou em casa, na outra carteira. Dá pra fazer sem?"
    menu (tipo="trabalho"):
        "Anotar num papel e marcar o retorno.":
            $ sa_balcao_saida = "papel"
            "{i}Você escreve o nome dele num papel de rascunho e marca o retorno na agenda.{/i}"
            show expression npc_sprite("saude_npc_ivo", "positive") as saude_npc_ivo
            saude_npc_ivo "Obrigado, viu? Eu espero ali um pouquinho, que o ônibus agora só daqui a meia hora."
        "Digitar um CPF qualquer.":
            $ sa_balcao_saida = "falso"
            "{i}Você pensa em preencher com um número qualquer e leva a mão ao teclado.{/i}"
            saude_npc_ivo "Ué, você sabe o meu CPF? Nem eu sei!"
        "Pedir para ele voltar com o CPF.":
            $ sa_balcao_saida = "volta"
            show expression npc_sprite("saude_npc_ivo", "neutral") as saude_npc_ivo
            saude_npc_ivo "Tá certo. São dois ônibus até lá em casa... mas eu venho outro dia."
            "{i}Ele ajeita o boné e vai saindo devagar.{/i}"
    hide saude_npc_ivo
    with dissolve
    "{i}Uma moça pergunta onde é a triagem. Você levanta para mostrar a porta. Quando volta, a fila dobrou.{/i}"
    show screen sa_balcao_parado(vazia=True)
    pause 0.6
    show expression npc_sprite("saude_npc_recepcao", "thinking") as saude_npc_recepcao at sa_balcao_perto(300)
    with dissolve
    if sa_balcao_saida == "falso":
        saude_npc_recepcao "Voltei! E aí, deu certo?"
        "{i}Você conta à Sônia o que quase fez.{/i}"
        saude_npc_recepcao "Ainda bem que não salvou. Com número inventado, amanhã ninguém acha o cadastro. Ih... a ficha apagou!"
    elif sa_balcao_saida == "volta":
        saude_npc_recepcao "Voltei! Cadê o Seu Ivo? Ele mora longe! Ih... a ficha apagou!"
        "{i}Ela corre até a porta e traz o Seu Ivo de volta pelo braço, rindo.{/i}"
    else:
        saude_npc_recepcao "Voltei! O papel tá ótimo, é assim que eu faço. Ih... a ficha apagou!"
    if saude_telefone_ponto:
        saude_npc_recepcao "Viu? Foi disso que eu reclamei no telefone. A gente levanta, e ela some."
    else:
        saude_npc_recepcao "Viu? É assim. A gente levanta, e ela some."
    hide screen sa_balcao_parado
    show expression npc_sprite("saude_npc_recepcao", "neutral") as saude_npc_recepcao
    saude_npc_recepcao "Faz assim: põe o nome dele no papel, escreve “cadastrar depois” e prende no monitor. Com os outros dois."
    "{i}Você prende o papel com um clipe. Agora são três em volta da tela. Um deles está amarelado.{/i}"
    hide saude_npc_recepcao
    $ cam25_sai(0)
    show expression npc_sprite("saude_npc_recepcao", "neutral") as saude_npc_recepcao at clinica_recepcionista()
    with corte_com_gente
    return


label sa_balcao_requisito:
    "{i}Na saída, a [NOME_DEVELOPER_REQUIREMENTS] espera perto das cadeiras, com o notebook aberto no braço. Ela atravessou a praça para saber como foi.{/i}"
    show developer_requirements thinking at sa_balcao_perto(480)
    $ cam25_foco(0.2, 0.4, z=1.08, t=0)
    with corte_com_gente
    developer_requirements "E aí, sobreviveu? Eu refiz a ficha deles aqui. Me mostra: onde foi que ela te atrapalhou?"
    window hide
    call screen sa_apontar(_("Onde a ficha atrapalhou? Toque no lugar."), ("cpf", "aviso"), aviso=_("Sua sessão expirou. Entre de novo."), papel=_("Papel no monitor: “Cadastro pendente. Falta CPF.”"))
    window auto
    $ sa_balcao_ponto = _return if _return in SA_BALCAO_REQUISITOS else "cpf"
    $ renpy.dynamic("sa_balcao_viu")
    if sa_balcao_ponto == "cpf":
        $ sa_balcao_viu = _("Sem CPF, a ficha não salvou.")
        developer_requirements "Então foi o CPF obrigatório que te travou. Como você escreveria o que o sistema precisa permitir nesse caso?"
    elif sa_balcao_ponto == "aviso":
        $ sa_balcao_viu = _("Levantei do balcão, a sessão expirou e a ficha apagou.")
        developer_requirements "Quando você voltou, a ficha já tinha apagado, né? Anota aí o que o sistema precisa fazer nessa hora."
    else:
        $ sa_balcao_viu = _("Três cadastros ficaram em papéis no monitor.")
        developer_requirements "Ah, os papéis no monitor! O que você precisava ver na tela pra não depender deles? Anota aí."
    show screen sa_folha(_("O que eu vi no balcão"), _("Ambulatório, sexta-feira da semana 2"), [(sa_balcao_viu, [])])
    # Sem certo e errado: a saída extrema recebe uma pergunta, e a frase muda.
    if sa_balcao_ponto == "cpf":
        menu (tipo="trabalho"):
            "Tirar o campo CPF da ficha.":
                developer_requirements "Resolve hoje. E amanhã, quando esse dado fizer falta, como é que a clínica acha a pessoa?"
            "Salvar a ficha sem CPF e marcar que ele está pendente.":
                developer_requirements "Pronto, isso é um requisito. E você sabe de onde ele veio, né? Do Seu Ivo, que deixou o CPF na outra carteira."
    elif sa_balcao_ponto == "aviso":
        menu (tipo="trabalho"):
            "Guardar o que já foi digitado quando a sessão terminar.":
                developer_requirements "Isso! O que você escreveu é um requisito. E se alguém perguntar de onde veio, é só contar como você perdeu a ficha."
            "Deixar a sessão aberta o dia inteiro.":
                developer_requirements "Aí ninguém perde a ficha. E quem passar pelo balcão lê a do paciente anterior?"
    else:
        menu (tipo="trabalho"):
            "Proibir atendimento sem documento.":
                developer_requirements "Aí não tem papel. E quem esqueceu o documento volta pra casa sem retorno marcado. É isso que elas querem?"
            "Mostrar quem ficou com o cadastro por terminar.":
                developer_requirements "Viu? Você foi olhar pra que serviam aqueles papéis no monitor e acabou escrevendo um requisito."
    show screen sa_folha(_("O que eu vi no balcão"), _("Ambulatório, sexta-feira da semana 2"), [(sa_balcao_viu, []), (_("O que o sistema precisa fazer"), [SA_BALCAO_REQUISITOS[sa_balcao_ponto]])])
    "{i}A frase fica assim no caderno.{/i}"
    developer_requirements "Agora falta confirmar com as doutoras. Mas já é bem melhor que “cadastro mais prático”."
    hide screen sa_folha
    hide developer_requirements
    $ cam25_sai(0)
    with corte_com_gente
    return
