# vo.rpy
# -------------------------------
# A VÓ: o áudio do mamoeiro (semana 2), a ligação (domingo da semana 3) e o recado da semana 8
# -------------------------------
# Ela tem um problema na rua e quer saber se é o "seu sistema". Nada aqui dá ponto. Ela fica fora de
# CONTATOS_CIDADE de propósito: não entra na amizade, nos finais nem na grade de contatos.
# O áudio que ela mandou na abertura também está na conversa (scene_1_quarto.rpy).
# As linhas de conversa_entregar ficam inteiras, uma por áudio: tools/voz_cena.py lê o texto e o arquivo.

default contato_vo = False
default disponivel_vo = True
# None, "perdida", "meio" (desligou antes do fim) ou "feita".
default vo_ligacao = None
# O menu em que a conversa parou ("abertura", "sistema", "dia" ou "depois") e quanto da transcrição veio antes dele.
default vo_parou = None
default vo_corte = 0
# O que ela conta na semana 8: 0 você falou do sistema, 1 falou do seu dia, 2 deixou para depois, 3 nunca atendeu.
default vo_recado = 3

init 6 python:
    AMIGOS_DATA["vo"] = {"name": _("Vó"), "portrait": "images/characters/vo/portrait.webp", "desc": _("Sua avó. Escreve pouco e manda áudio.")}

    # Resposta vazia: ela só viu.
    _VO_MAMAO = (_("Guarda um mamão pra mim"), _("Guardo um. Vem logo, que o passarinho já achou."))
    _VO_COMPUTADOR = (_("Tá certo, vó. É computador"), _("Viu? Eu falei."))
    VO_RESPOSTAS = {
        "s2": ((_("E os mamões?"), _("Os que ficaram tão verdes ainda. Mês que vem, se o passarinho deixar.")), (_("Que bom, vó!"), "")),
        "startup_0": ((_("Já dá, vó. E se riscar o errado, dá pra voltar"), _("Vou falar pra ela. Agora ela risca até o aluguel.")),
                      (_("Quarenta e dois reais! Boa, vó"), _("Boa nada, era meu."))),
        "startup_1": ((_("Pagam, vó. Tem bolsa todo mês"), _("Viu? Eu falei pra ela.")),
                      (_("Pagam! Já anotei até o café"), _("Então anota o mamão também, que esse é de graça."))),
        "startup_2": (_VO_COMPUTADOR, _VO_MAMAO),
        "startup_3": ((_("O que deu na farmácia?"), _("Cobraram o remédio duas vezes. Levei as notinhas e devolveram.")), _VO_MAMAO),
        "saude_0": ((_("Por enquanto é só aqui no Instituto, vó"), _("Vou falar pra ela. Até lá eu levo o papel.")),
                    (_("Guarda bem esse papel, hein?"), _("Tá na gaveta, junto das contas."))),
        "saude_1": ((_("Fala pra ela ir anotando"), _("Já tá anotando. Deu duas folhas.")),
                    (_("A senhora me arrumou serviço, foi?"), _("Arrumei. O posto abre às sete."))),
        "saude_2": ((_("E dessa vez a tela não apagou?"), _("Apagou nada. E se apagasse, eu tinha o papel.")), _VO_MAMAO),
        "saude_3": ((_("O que deu no posto?"), _("A tela apagou e eu contei tudo de novo. Agora levo num papel.")), _VO_MAMAO),
        "corporativo_0": ((_("Fala pra ela guardar o número do primeiro chamado"), _("Já falei. Tá na geladeira dela, com ímã.")),
                          (_("Telefone não é comigo, vó"), _("Eu sei. Mas ela já se animou."))),
        "corporativo_1": ((_("E ele achou?"), _("Achou! Era no poste aqui da rua. Eu já tava desconfiada.")),
                          (_("O dia inteiro mesmo"), _("Coitado desse povo."))),
        "corporativo_2": (_VO_COMPUTADOR, _VO_MAMAO),
        "corporativo_3": ((_("O que deu no telefone?"), _("Ficou mudo e eles diziam que tava resolvido. Liguei até voltar.")), _VO_MAMAO),
    }
    # Semana 9 não chega: fica fora da lista de assuntos, como os recados da semana.
    CHAT_ROTEIROS["vo"] = [{"id": "recado_vo_" + _k, "titulo": "", "pergunta": "", "resposta": "", "semana": 9, "amizade": False,
        "opcoes": [{"id": "vo_%d" % _i, "texto": _t, "resposta": _r} for _i, (_t, _r) in enumerate(_ops)]
                  + ([] if _k == "s2" else [{"id": "vo_coracao", "texto": _("Mandar só um coração"), "envia": "❤️", "resposta": ""}])}
        for _k, _ops in VO_RESPOSTAS.items()]

init python:
    def vo_respostas():
        """As respostas do último áudio. Demorar não muda nada; o do mamoeiro perde o assunto quando chega o da semana 8."""
        chegou = [m["id"] for m in conversa_mensagens("vo")]
        chave = "%s_%d" % (current_route(), store.vo_recado) if "chega:vo_s8" in chegou else "s2" if "chega:vo_s2" in chegou else None
        assunto = "recado_vo_%s" % chave
        if chave is None or any(m.startswith("roteiro:%s:" % assunto) for m in chegou):
            return []
        opcoes = next(a["opcoes"] for a in CHAT_ROTEIROS["vo"] if a["id"] == assunto)
        return [dict(o, assunto_id=assunto) for o in opcoes]

    def vo_espera():
        """Ligar de volta vale até o fim da semana 4: depois ela já resolveu. Com alguém na linha, não dá.
        Se o domingo da 4 foi de Joice, o prazo vai até o fim da 5."""
        encontro = store.encontro_marcado or (store.encontros_feitos[-1] if store.encontros_feitos else None)
        prazo = 5 if encontro and encontro["semana"] == 4 and encontro["hora"].startswith("domingo") else 4
        return store.vo_ligacao in ("perdida", "meio") and chat_semana_contexto() <= prazo and not ligacao_ocupado()

    def vo_pode_ligar():
        return vo_espera() and not ligacao_dia_ocupado("vo_s3")

    def vo_ponto(menu):
        """Marca onde a conversa está. True para quem ligou de volta e retoma neste mesmo menu."""
        volta = store.vo_parou == menu
        store.vo_parou = menu
        if volta:
            # A despedida de antes e o novo alô saem da transcrição: ela continua do ponto em que estava.
            store.ligacao_ouvido = (store.ligacao_ouvido or [])[:store.vo_corte]
        else:
            store.vo_corte = len(store.ligacao_ouvido or ())
        return volta

    def vo_olhar(x, y, z):
        # Só no quarto. Quando a pessoa liga de volta, a cena de trás é outra.
        if renpy.showing("bg quarto_manha"):
            cam25_foco(x, y, z, t=2.6)

# ---------------- semana 2: o mamoeiro ----------------

# No começo do tempo livre de sexta. Só o aviso no celular: nada interrompe a cena.
label vo_audio_s2:
    if papo_entregue("vo", "chega:vo_s2"):
        return
    $ contato_vo = True
    $ conversa_entregar("vo", "chega:vo_s2", "vo", __("Oi, é a vó. Tô aqui no quintal. Sabe o mamoeiro que o vento quebrou? Soltou folha. Uma só. Não, duas, tem outra aqui atrás. Bom, vou entrar que tá ventando. Um beijo."), audio="audio/voz/vo/papo_vo_s2.ogg")
    $ rw_audio_sfx("cell_vibration_message")
    return

# ---------------- semana 3: a ligação ----------------

label ligacao_vo_s3:
    if not ligacao_falta("vo_s3"):
        return
    $ renpy.dynamic(**ligacao_quando("vo_s3"))
    $ contato_vo = True
    $ cam25_corta()
    scene bg quarto_manha
    with dissolve
    if "vo_s3" in ligacoes_mudaram:
        $ cena_dia("segunda")
        "{i}Segunda de manhã, antes de você sair. O celular vibra em cima da cama.{/i}"
    else:
        $ cena_dia("domingo")
        "{i}Domingo de manhã. O celular vibra em cima da cama.{/i}"
    call ligacao_toca("vo_s3") from _lig_vo_toca
    if _return:
        call vo_conversa from _lig_vo_conversa
    else:
        $ vo_ligacao = "perdida"
        $ conversa_entregar("vo", "vo_perdida", "vo", __("Chamada perdida"), lida=True)
        "{i}O celular para. A chamada perdida fica na lista, e dá para ligar de volta.{/i}"
    $ cam25_sai(0)
    scene black
    with dissolve
    return

# Pelo Papo ou por Recentes, até o fim da semana 4. A cena de trás escurece e volta igual.
label ligacao_de_volta(lid):
    # O botão pode ter ficado numa tela aberta antes: quem decide é a hora de ligar.
    if not vo_pode_ligar():
        return
    $ ligacao_em_curso = lid
    show screen ligacao_sombra
    "{i}Você procura um canto mais quieto.{/i}"
    call ligacao_ligar(lid, "devolvida") from _lig_vo_volta
    call vo_conversa from _lig_vo_volta_conversa
    hide screen ligacao_sombra
    return

screen ligacao_sombra():
    zorder -1
    add Solid("#0a0e12d8")

label vo_conversa:
    $ renpy.dynamic("vo_vez")
    # 0: ela ligou. 1: você ligou de volta. 2: a conversa tinha parado no meio.
    $ vo_vez = {"perdida": 1, "meio": 2}.get(vo_ligacao, 0)
    $ vo_ligacao, vo_recado = "meio", min(vo_recado, 2)
    if vo_vez == 1:
        abertura_vo "(telefone) Alô? Ah, é você! Que bom. Deixa eu te perguntar uma coisa." id lig_vo_02
    if current_route() == "saude":
        jump vo_conversa_saude
    elif current_route() == "corporativo":
        jump vo_conversa_corporativo

label vo_conversa_startup:
    if vo_vez == 2:
        abertura_vo "(telefone) Alô? Onde é que a gente tava? Ah, a farmácia." id lig_vo_st_02
        jump expression "vo_conversa_startup_" + vo_parou
    if vo_vez == 0:
        abertura_vo "(telefone) Alô? Oi, sou eu. Deixa eu te perguntar uma coisa, você que entende disso." id lig_vo_st_01
    abertura_vo "(telefone) A farmácia me cobrou o remédio duas vezes. Eu voltei lá e o moço falou que foi o sistema. É nesse que você mexe?" id lig_vo_st_03

label vo_conversa_startup_abertura:
    if vo_ponto("abertura"):
        "{i}Ela tinha perguntado se é nesse sistema que você mexe.{/i}"
    menu (tipo="conversa"):
        "Ela espera, com o rádio ligado lá no fundo."
        "\"Não, vó. O meu é de anotar gasto. Mas ele também anotava o almoço duas vezes.\"":
            $ vo_recado = 0
            $ vo_olhar(0.62, 0.36, 1.16)
            abertura_vo "(telefone) Ah, igual ao homem da venda! Eu virava as costas e ele anotava o pão outra vez. Só que era caderneta, eu pegava o lápis e riscava. Nesse dá pra riscar?" id lig_vo_st_04
            jump vo_conversa_startup_sistema
        "\"Eu nem mexo nesse, vó. Eu ouço quem usa o aplicativo, pergunto onde deu problema e anoto tudo pro pessoal que vai consertar.\"":
            $ vo_recado = 1
            $ vo_olhar(0.30, 0.52, 1.14)
            abertura_vo "(telefone) E quando a pessoa explica mal? Porque eu explico mal." id lig_vo_st_07
            jump vo_conversa_startup_dia
        "\"É coisa de computador, vó. Depois eu te explico.\"":
            abertura_vo "(telefone) Mas é difícil ou é chato?" id lig_vo_03
            jump vo_conversa_startup_depois
        "\"Vó, tenho que ir.\"":
            jump vo_conversa_tchau

label vo_conversa_startup_sistema:
    if vo_ponto("sistema"):
        "{i}Ela tinha perguntado se no seu dá para riscar.{/i}"
    menu (tipo="conversa"):
        "Ela quer mesmo saber."
        "\"Ainda não. É isso que a gente tá fazendo.\"":
            abertura_vo "(telefone) Então faz ele perguntar antes, que uma vez eu risquei o pão certo e fiquei devendo." id lig_vo_st_05
        "\"Vai dar. O difícil é a conta bater depois.\"":
            abertura_vo "(telefone) É, isso é. Eu riscava e esquecia de tirar da soma, aí no fim do mês ninguém se entendia." id lig_vo_st_06
        "\"Vó, tenho que ir.\"":
            jump vo_conversa_tchau
    jump vo_conversa_startup_fim

label vo_conversa_startup_dia:
    if vo_ponto("dia"):
        "{i}Ela tinha perguntado o que você faz quando alguém explica mal.{/i}"
    menu (tipo="conversa"):
        "Dá para ouvir ela puxando uma cadeira."
        "\"Aí eu peço pra contar do começo. Conta a senhora.\"":
            abertura_vo "(telefone) Do começo? Eu passei o cartão, a maquininha ficou rodando, rodando, e ele falou pra passar de novo. Eu passei. Ah... foi aí, né?" id lig_vo_st_08
        "\"Todo mundo explica mal. Eu vou perguntando.\"":
            abertura_vo "(telefone) Pois o moço não perguntou nada. Falou que foi o sistema e chamou o próximo." id lig_vo_st_09
        "\"Vó, tenho que ir.\"":
            jump vo_conversa_tchau
    jump vo_conversa_startup_fim

label vo_conversa_startup_depois:
    if vo_ponto("depois"):
        "{i}Ela tinha perguntado se é difícil ou se é chato.{/i}"
    menu (tipo="conversa"):
        "Ela não está brincando."
        "\"É chato de contar por telefone.\"":
            abertura_vo "(telefone) Então você me conta quando vier. E traz o computador, que eu quero ver." id lig_vo_04
        "\"Tá bom. É um app de gasto que anotava o almoço duas vezes.\"":
            $ vo_recado = 0
            abertura_vo "(telefone) Ué, igual à farmácia! E você ia me deixar sem saber?" id lig_vo_st_10
        "\"Vó, tenho que ir.\"":
            jump vo_conversa_tchau
    jump vo_conversa_startup_fim

label vo_conversa_startup_fim:
    $ vo_olhar(0.72, 0.30, 1.10)
    abertura_vo "(telefone) Então amanhã eu volto lá com as duas notinhas." id lig_vo_st_11
    jump vo_conversa_fim

label vo_conversa_saude:
    if vo_vez == 2:
        abertura_vo "(telefone) Alô? Onde é que a gente tava? Ah, o posto." id lig_vo_sa_02
        jump expression "vo_conversa_saude_" + vo_parou
    if vo_vez == 0:
        abertura_vo "(telefone) Alô? Oi, sou eu. Deixa eu te perguntar uma coisa." id lig_vo_sa_01
    abertura_vo "(telefone) Eu fui no posto, a moça escreveu tudo que eu contei, e a tela apagou. Aí eu contei de novo, desde a operação de 82. Será que ela apertou alguma coisa?" id lig_vo_sa_03

label vo_conversa_saude_abertura:
    if vo_ponto("abertura"):
        "{i}Ela tinha perguntado se foi a moça que apertou alguma coisa.{/i}"
    menu (tipo="conversa"):
        "Ela espera, com o rádio ligado lá no fundo."
        "\"Acho que não foi ela, vó. No consultório daqui acontece igual.\"":
            $ vo_recado = 0
            $ vo_olhar(0.62, 0.36, 1.16)
            abertura_vo "(telefone) Ah, então não é só lá. E esse que vocês tão fazendo guarda? Se parar no meio?" id lig_vo_sa_04
            jump vo_conversa_saude_sistema
        "\"Eu pergunto pra médica o que atrapalha e escrevo pro pessoal fazer.\"":
            $ vo_recado = 1
            $ vo_olhar(0.30, 0.52, 1.14)
            abertura_vo "(telefone) E ela conta? Médico não conta nada pra gente." id lig_vo_sa_07
            jump vo_conversa_saude_dia
        "\"É coisa de computador, vó. Depois eu te explico.\"":
            abertura_vo "(telefone) Mas é difícil ou é chato?" id lig_vo_sa_12
            jump vo_conversa_saude_depois
        "\"Vó, tenho que ir.\"":
            jump vo_conversa_tchau

label vo_conversa_saude_sistema:
    if vo_ponto("sistema"):
        "{i}Ela tinha perguntado se o de vocês guarda o que ficou no meio.{/i}"
    menu (tipo="conversa"):
        "Ela quer mesmo saber."
        "\"A ideia é guardar o que a médica já escreveu e mostrar pra ela o que falta.\"":
            abertura_vo "(telefone) Então fala pra eles porem no posto também, que eu já não lembro nem de metade daquela operação." id lig_vo_sa_05
        "\"A médica pediu isso. Ainda falta fazer.\"":
            abertura_vo "(telefone) Então capricha, viu? Porque eu não conto aquilo uma terceira vez." id lig_vo_sa_06
        "\"Vó, tenho que ir.\"":
            jump vo_conversa_tchau
    jump vo_conversa_saude_fim

label vo_conversa_saude_dia:
    if vo_ponto("dia"):
        "{i}Ela tinha perguntado se a médica conta mesmo.{/i}"
    menu (tipo="conversa"):
        "Dá para ouvir ela puxando uma cadeira."
        "\"Eu pergunto da última consulta. O que a moça fez depois que apagou?\"":
            abertura_vo "(telefone) Ligou de novo e perguntou meu nome. Meu nome ela sabe, eu tô lá toda terça! Então... ela também não tava vendo mais nada, né?" id lig_vo_sa_08
        "\"Conta. Ela perdeu uma consulta inteira e contou tudo.\"":
            abertura_vo "(telefone) Coitada. Igual à moça do posto, então." id lig_vo_sa_09
        "\"Vó, tenho que ir.\"":
            jump vo_conversa_tchau
    jump vo_conversa_saude_fim

label vo_conversa_saude_depois:
    if vo_ponto("depois"):
        "{i}Ela tinha perguntado se é difícil ou se é chato.{/i}"
    menu (tipo="conversa"):
        "Ela não está brincando."
        "\"É chato de contar por telefone.\"":
            abertura_vo "(telefone) Então você me conta quando vier. E traz o computador, que eu quero ver." id lig_vo_sa_13
        "\"Tá bom. É pra médica não perder o que escreveu na consulta.\"":
            $ vo_recado = 0
            abertura_vo "(telefone) Ué, igual ao posto! E você ia me deixar sem saber?" id lig_vo_sa_10
        "\"Vó, tenho que ir.\"":
            jump vo_conversa_tchau
    jump vo_conversa_saude_fim

label vo_conversa_saude_fim:
    $ vo_olhar(0.72, 0.30, 1.10)
    abertura_vo "(telefone) Então na terça eu levo tudo escrito num papel." id lig_vo_sa_11
    jump vo_conversa_fim

label vo_conversa_corporativo:
    if vo_vez == 2:
        abertura_vo "(telefone) Alô? Onde é que a gente tava? Ah, o telefone." id lig_vo_co_02
        jump expression "vo_conversa_corporativo_" + vo_parou
    if vo_vez == 0:
        abertura_vo "(telefone) Alô? Oi, sou eu, do celular." id lig_vo_co_01
    abertura_vo "(telefone) O telefone de casa tá mudo desde quinta, e me mandaram uma mensagem que já tá resolvido. Eu tiro do gancho e não faz nada! É aí que você trabalha?" id lig_vo_co_03

label vo_conversa_corporativo_abertura:
    if vo_ponto("abertura"):
        "{i}Ela tinha perguntado se é aí que você trabalha.{/i}"
    menu (tipo="conversa"):
        "Ela espera, com o rádio ligado lá no fundo."
        "\"Não é aqui, vó. Mas aqui também tem chamado que aparece resolvido e não diz o que fizeram.\"":
            $ vo_recado = 0
            $ vo_olhar(0.62, 0.36, 1.16)
            abertura_vo "(telefone) Ah, então é assim mesmo? Porque eu liguei de novo e me deram outro número. Já tô no terceiro." id lig_vo_co_04
            jump vo_conversa_corporativo_sistema
        "\"Eu pergunto pra quem abriu o chamado e pra quem atendeu, e escrevo o que tem que mudar.\"":
            $ vo_recado = 1
            $ vo_olhar(0.30, 0.52, 1.14)
            abertura_vo "(telefone) Pros dois? E não dá briga?" id lig_vo_co_07
            jump vo_conversa_corporativo_dia
        "\"É coisa de computador, vó. Depois eu te explico.\"":
            abertura_vo "(telefone) Mas é difícil ou é chato?" id lig_vo_co_12
            jump vo_conversa_corporativo_depois
        "\"Vó, tenho que ir.\"":
            jump vo_conversa_tchau

label vo_conversa_corporativo_sistema:
    if vo_ponto("sistema"):
        "{i}Ela tinha perguntado se é assim mesmo, com um número novo a cada ligação.{/i}"
    menu (tipo="conversa"):
        "Ela quer mesmo saber."
        "\"Hoje é assim. A gente quer que dê pra reabrir o mesmo.\"":
            abertura_vo "(telefone) Com tudo que eu já falei lá dentro? Porque eu falei bastante." id lig_vo_co_05
        "\"É. Quem atende depois nem sabe do primeiro.\"":
            abertura_vo "(telefone) Pois é! Eu já contei do poste três vezes." id lig_vo_co_06
        "\"Vó, tenho que ir.\"":
            jump vo_conversa_tchau
    jump vo_conversa_corporativo_fim

label vo_conversa_corporativo_dia:
    if vo_ponto("dia"):
        "{i}Ela tinha perguntado se perguntar para os dois não dá briga.{/i}"
    menu (tipo="conversa"):
        "Dá para ouvir ela puxando uma cadeira."
        "\"Às vezes. O que a senhora falou quando ligou?\"":
            abertura_vo "(telefone) Que tava mudo desde quinta, por causa do poste. Ele falou \"vamos verificar\". E... é, ele não perguntou mais nada." id lig_vo_co_08
        "\"Dá. Por isso eu pergunto separado.\"":
            abertura_vo "(telefone) Faz bem. Eu fazia assim com os meninos quando quebravam alguma coisa." id lig_vo_co_09
        "\"Vó, tenho que ir.\"":
            jump vo_conversa_tchau
    jump vo_conversa_corporativo_fim

label vo_conversa_corporativo_depois:
    if vo_ponto("depois"):
        "{i}Ela tinha perguntado se é difícil ou se é chato.{/i}"
    menu (tipo="conversa"):
        "Ela não está brincando."
        "\"É chato de contar por telefone.\"":
            abertura_vo "(telefone) Então você me conta quando vier. E traz o computador, que eu quero ver." id lig_vo_co_13
        "\"Tá bom. É pra pessoa saber o que fizeram no chamado dela.\"":
            $ vo_recado = 0
            abertura_vo "(telefone) Ué, é isso que eu tô perguntando! E você ia me deixar sem saber?" id lig_vo_co_10
        "\"Vó, tenho que ir.\"":
            jump vo_conversa_tchau
    jump vo_conversa_corporativo_fim

label vo_conversa_corporativo_fim:
    $ vo_olhar(0.72, 0.30, 1.10)
    abertura_vo "(telefone) Então eu vou ligar pra lá com o primeiro número na mão." id lig_vo_co_11

label vo_conversa_fim:
    $ vo_ligacao = "feita"
    abertura_vo "(telefone) Olha, vou desligar que tem passarinho no mamoeiro. Tchau, meu bem. Um beijo." id lig_vo_05
    $ ligacao_desligar()
    return

# "Meio": dá para ligar de volta, e ela retoma no menu em que você saiu (vo_parou).
label vo_conversa_tchau:
    abertura_vo "(telefone) Vai, vai. Outra hora a gente termina." id lig_vo_06
    $ ligacao_desligar()
    return

# ---------------- semana 8: o recado ----------------

# Entra na última noite de cada rota (no ônibus, no Corporativo). Os áudios chegam pelo que você contou na semana 3.
label vo_recado_s8:
    if papo_entregue("vo", "chega:vo_s8"):
        return
    $ contato_vo = True
    if current_route() == "startup":
        if vo_recado == 0:
            $ conversa_entregar("vo", "chega:vo_s8", "vo", __("Devolveram! Quarenta e dois reais. Contei pra vizinha que você faz um que anota gasto. Ela quer saber se já dá pra riscar."), audio="audio/voz/vo/papo_vo_st_0.ogg")
        elif vo_recado == 1:
            $ conversa_entregar("vo", "chega:vo_s8", "vo", __("Devolveram! Dessa vez eu contei tudo pro moço, desde a hora que passei o cartão. Ele achou na hora! Aí a vizinha perguntou se te pagam. Eu falei que pagam. Pagam, né?"), audio="audio/voz/vo/papo_vo_st_1.ogg")
        elif vo_recado == 2:
            $ conversa_entregar("vo", "chega:vo_s8", "vo", __("Devolveram! E colhi o primeiro mamão. Tá um doce. A vizinha perguntou o que você faz aí e eu falei “computador”."), audio="audio/voz/vo/papo_vo_st_2.ogg")
        else:
            $ conversa_entregar("vo", "chega:vo_s8", "vo", __("Era só por causa da farmácia, já resolvi. Colhi o primeiro mamão. Tá um doce."), audio="audio/voz/vo/papo_vo_st_3.ogg")
    elif current_route() == "saude":
        if vo_recado == 0:
            $ conversa_entregar("vo", "chega:vo_s8", "vo", __("Levei tudo num papel e a moça até tirou cópia. Falei que o seu é pra ninguém ter que contar a operação duas vezes. Ela perguntou se chega lá no posto."), audio="audio/voz/vo/papo_vo_sa_0.ogg")
        elif vo_recado == 1:
            $ conversa_entregar("vo", "chega:vo_s8", "vo", __("Levei tudo num papel. Falei pra moça que você pergunta pra médica o que atrapalha. Ela disse que a lista dela é grande e que é pra você ir lá."), audio="audio/voz/vo/papo_vo_sa_1.ogg")
        elif vo_recado == 2:
            $ conversa_entregar("vo", "chega:vo_s8", "vo", __("Levei tudo num papel e a moça até tirou cópia. E colhi o primeiro mamão. Tá um doce."), audio="audio/voz/vo/papo_vo_sa_2.ogg")
        else:
            $ conversa_entregar("vo", "chega:vo_s8", "vo", __("Era só por causa do posto, já resolvi. Colhi o primeiro mamão. Tá um doce."), audio="audio/voz/vo/papo_vo_sa_3.ogg")
    else:
        if vo_recado == 0:
            $ conversa_entregar("vo", "chega:vo_s8", "vo", __("Voltou! Liguei com o número do primeiro chamado e o rapaz leu tudo. Contei pra vizinha que você cuida disso aí. Ela também tem um telefone mudo."), audio="audio/voz/vo/papo_vo_co_0.ogg")
        elif vo_recado == 1:
            $ conversa_entregar("vo", "chega:vo_s8", "vo", __("Voltou! Liguei e perguntei o que eles tinham feito. O rapaz ficou procurando. Falei que você pergunta isso o dia inteiro."), audio="audio/voz/vo/papo_vo_co_1.ogg")
        elif vo_recado == 2:
            $ conversa_entregar("vo", "chega:vo_s8", "vo", __("Voltou! E colhi o primeiro mamão. Tá um doce. A vizinha perguntou o que você faz aí e eu falei “computador”."), audio="audio/voz/vo/papo_vo_co_2.ogg")
        else:
            $ conversa_entregar("vo", "chega:vo_s8", "vo", __("Era só por causa do telefone, já voltou. Colhi o primeiro mamão. Tá um doce."), audio="audio/voz/vo/papo_vo_co_3.ogg")
    $ mensagem_recebida_preparar("vo")
    show screen recado_aviso("vo")
    # Continuar a leitura vale por "Depois": o áudio fica guardado.
    "{i}O celular vibra. É um áudio da Vó.{/i}"
    hide screen recado_aviso
    return
