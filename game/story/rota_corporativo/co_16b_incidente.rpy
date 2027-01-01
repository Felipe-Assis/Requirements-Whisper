# co_16b_incidente.rpy
# "Foi o Edson que ligou?" Semana 6, quinta-feira, das 7h10 às 15h, chamada no fim da co_16.
# O golpe já aconteceu quando a cena começa: aqui só se vê a defesa (conter, guardar o
# registro, avisar, recuperar, mudar a regra). O jogo nunca conta como a central foi enganada.
# As duas decisões entram no resumo final, mas não somam em co_score. Nenhuma cena depois
# desta depende dela: saves que já passaram da semana 6 seguem sem o episódio.

default co_inc_ok_avisar = False
default co_inc_ok_regra = False

image co_solicitante campo = "images/characters/co_solicitante/campo.png"
image co_solicitante campo_serio = "images/characters/co_solicitante/campo_serio.png"

# Edson fala de outro lugar: o quadro dele ocupa a esquerda da tela, com o corte em diagonal.
# Fica à frente do móvel do plano (zorder 45), e a câmera 2.5D para enquanto ele está ali.
transform co_quadro_ligacao:
    subpixel True
    anchor (0.0, 0.0) pos (0, 0) zoom 0.72

transform co_quadro_ligacao_entra:
    co_quadro_ligacao
    xoffset -760
    easeout 0.35 xoffset 0

init python:
    def co_quadro_ligacao_chega():
        parado = not persistent.vida_movimento or not _preferences.transitions
        return co_quadro_ligacao if parado else co_quadro_ligacao_entra

# A etiqueta da câmera de segurança, sobre a sala vazia.
image co_camera_sala = Window(Text(_("Câmera: sala dos servidores"), font=gui.interface_text_font, size=34, color="#f2f5f4"),
    style="default", background="#0b2522d0", padding=(22, 10), xfill=False, yfill=False, pos=(48, 40), anchor=(0.0, 0.0))

label co_16b_incidente:
    $ set_available("co_mentora", "co_legado", "co_qualidade", "co_supervisora", "co_solicitante")
    $ cena_dia("quinta")
    $ set_time(6, 30)
    $ cidade_mostrar_plano("metro_entrada_manha")
    with fade
    "{i}Seis e meia. A essa hora ainda dá para descer a escada do metrô sem pedir licença.{/i}"
    $ set_time(7, 10)

    $ cam25_corta()
    scene bg compasso_escritorio_manha
    with fade
    $ rw_audio_direct("problema")
    $ corp_foco(0.42, 1.10, t=5.0, y=0.4, desfoque=0)
    "{i}Quinta-feira, sete e dez. Você saiu cedo para escapar do metrô cheio. No andar, só uma pessoa chegou antes.{/i}"
    show co_dev serious at corp_pos(1080, 0.62)
    with dissolve
    $ corp_foco("co_dev", 1.14)
    co_dev "Que bom que você chegou cedo. Olha isso aqui e me diz que eu tô lendo errado."
    "{i}A conta de Edson está baixando a agenda de contatos da empresa. Quatro mil nomes desde as 3h40.{/i}"
    co_dev "O Edson tá em campo desde ontem. E esse homem não baixa nem a foto da festa junina!"
    $ cam25_sai()
    "{i}Ele liga para o [NOME_CO_LEGADO], põe no viva-voz e volta para a tela. A lista continua descendo.{/i}"

    # O que aparece na tela do Kauã, ainda com o som do escritório: ninguém está na sala.
    $ cam25_corta()
    scene bg sala_servidores_alerta
    show co_camera_sala
    with corte_de_plano
    "{i}No canto da tela, a câmera da sala dos servidores: uma luz vermelha acende e apaga, e não tem ninguém lá para ver.{/i}"
    scene bg compasso_escritorio_manha
    $ cg_mostrar("c4")
    co_dev "Eu tô com o dedo no botão de desligar o servidor! Fala alguma coisa antes que eu aperte!" id co_16b_incidente_8c249afe
    co_legado "(telefone) Tira o dedo daí, menino. Ninguém copiou o registro de hoje ainda. Se você desligar o servidor de acesso agora, a central para e a gente perde o rastro."
    co_dev "E eu fico aqui olhando ele levar tudo?"
    co_legado "(telefone) Não. Fecha a porta e deixa a luz acesa."
    $ cg_retirar(animar=False)

    # Minijogo opcional: quem deixa com a equipe ouve a mesma hora contada (co_16b_contencao).
    call co_minijogo_porta_luz from _co_16b_porta_luz

    $ rw_audio_direct("contido")
    # 7h50: a conta parou. Falta ouvir o dono dela.
    $ set_time(7, 50)
    $ cam25_corta()
    scene bg compasso_escritorio_telas_manha
    show co_dev mesa_neutral at corp_mesa(1240, 230, 0.44)
    with corte_de_plano
    if co_porta_feita:
        co_dev "É o Edson. Ele desceu da escada e tá ligando de volta. O número é o do cadastro, eu conferi."
    else:
        co_dev "Agora falta o dono da conta. Eu vou ligar pro número do cadastro dele, não pro que tá no chamado."
    show co_solicitante campo zorder 45 at co_quadro_ligacao_chega()
    co_solicitante "(telefone) Fala, [NOME_CO_DEV]! Tô numa subestação, com um sanduíche na mão. O que foi?"
    co_dev "Edson, só confirma pra eu anotar: você não ligou pra central essa madrugada, ligou?"
    co_solicitante "(telefone) Eu? De madrugada eu tava trocando um disjuntor. A única coisa que eu pedi foi café, e nem isso veio."
    show co_dev mesa_serious at corp_mesa(1240, 230, 0.44)
    co_dev "Então alguém ligou dizendo que era você. Saiu com a senha em dois minutos e levou a agenda da empresa."
    show co_solicitante campo_serio zorder 45 at co_quadro_ligacao
    co_solicitante "(telefone) Mas na agenda tem o telefone da minha equipe inteira. O que é que eu digo pra eles?"
    co_dev "Me dá uma hora. Quem vai te contar sou eu, você não vai ficar sabendo pelo corredor."
    hide co_solicitante
    with dissolve

    call co_16b_chamado from _co_16b_chamado
    call co_16b_aviso from _co_16b_aviso
    call co_16b_regra from _co_16b_regra

    # Fim: a tarde na janela. Um pouco depois das 15h, para a sexta das 15h ser outro dia.
    $ set_time(15, 10)
    $ cam25_corta()
    scene bg compasso_escritorio_janela_tarde
    show co_dev mesa_neutral at corp_mesa(1215, 225, 0.33)
    show co_legado neutral at corp_pos(690, 0.60)
    with passa_o_tempo
    $ corp_foco("co_dev", 1.14, t=2.4)
    co_dev "Pronto, o Edson já tá de senha nova, trocada com ele do outro lado da linha. E o alerta agora toca no celular do plantão, não mais numa caixa de e-mail que ninguém abre."
    $ corp_foco("co_legado", 1.14)
    if co_porta_caiu:
        co_legado "O servidor caiu, voltou e já esqueceu. A Tia Neide nem piscou. Mulher forte."
    else:
        co_legado "A central não parou um minuto."
    if co_porta_perdeu:
        co_legado "O começo do registro a gente perdeu, paciência. O que sobrou está guardado, e na próxima a cópia vem primeiro."
    else:
        co_legado "E o registro está guardado, inteirinho."
    show co_dev mesa_thinking at corp_mesa(1215, 225, 0.33)
    $ corp_foco("co_dev", 1.18, t=2.0, desfoque=4.0)
    if co_porta_caiu:
        co_dev "De manhã a gente desligou tudo, e eu me senti ótimo por uns dez segundos."
        $ corp_foco("co_legado", 1.16)
        co_legado "Depois arrumou, menino. Agora você sabe a ordem certa."
    else:
        co_dev "De manhã eu queria ser rápido. Eu ia desligar tudo e me sentir ótimo."
        $ corp_foco("co_legado", 1.16)
        co_legado "E foi rápido, menino. Só que na ordem certa."
    $ im_registrar_extra("co_extra_incidente")
    $ cam25_sai()
    show co_dev mesa_neutral at corp_mesa(1215, 225, 0.33)
    co_dev "Ó! O Edson mandou uma foto! É o sanduíche, com a legenda: \"esse sou eu mesmo\"." id co_16b_incidente_9d4c3317

    hide co_dev
    hide co_legado
    with dissolve
    $ set_available("co_mentora", "co_qualidade", "co_supervisora", "co_solicitante")
    return


# A primeira hora sem o minijogo: a mesma ordem, contada.
label co_16b_contencao:
    $ set_time(7, 15)
    scene bg compasso_escritorio_telas_manha
    show co_dev mesa_serious at corp_mesa(1010, 230, 0.44)
    with corte_de_plano
    $ corp_foco("co_dev", 1.12, t=2.4)
    co_dev "São sete e quinze e só tem a gente aqui. Primeiro a luz: você copia o registro da noite, antes que ele se apague sozinho."
    "{i}Você copia o registro para uma pasta que ninguém consegue alterar e anota a hora da cópia.{/i}"
    co_dev "Agora a porta. Troquei a senha... e a lista continua descendo. Como assim?"
    show co_dev mesa_thinking at corp_mesa(1010, 230, 0.44)
    $ corp_foco("co_dev", 1.20, t=2.0, desfoque=4.0)
    co_dev "Ah! Quem já entrou não precisa da senha de novo. Tem que encerrar a sessão também!" id co_16b_contencao_3eddb9dc
    "{i}Vocês encerram as sessões abertas da conta. A lista para no meio de um nome. Na central, os telefones continuam atendendo.{/i}"
    show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)
    co_dev "Parou! Porta fechada, luz acesa... Agora eu entendi o que ele quis dizer."
    $ cam25_sai()
    return


# O chamado de três espaços e a pergunta certa.
label co_16b_chamado:
    $ set_available("co_mentora", "co_solicitante")
    $ set_time(8, 5)
    $ rw_audio_direct("recuperacao")
    $ cam25_corta()
    scene bg torre_reuniao_ilha
    show co_supervisora thinking at corp_ponta(760)
    show co_dev serious at corp_ponta(1030)
    show co_qualidade ilha_serious at corp_tela
    show co_legado ilha_serious at corp_tela
    $ cam25_foco(0.40, y=0.40, z=1.10, t=0)
    with corte_de_plano
    $ cam25_sai(3.0)
    "{i}Quinze minutos depois, na sala de reunião. [NOME_CO_LEGADO] veio direto do metrô, e [NOME_CO_SUPERVISORA] trouxe o chamado impresso.{/i}"
    $ cam25_foco(0.40, y=0.36, z=1.16)
    co_supervisora "O chamado foi resolvido em dois minutos, e na descrição só tem três espaços. E eu ontem, na reunião, elogiando justo esse tempo."
    if "co_p_vazio" in pistas:
        "{i}Três espaços. Você já viu isso num fim de turno na central, na semana 2.{/i}"
    co_legado "Então como é que a central conferiu se era ele mesmo? Aqui não diz, e a essa altura quem atendeu já não vai lembrar direito."
    $ cam25_foco(0.54, y=0.36, z=1.18)
    co_dev "O alerta tocou às 4h20, só que foi pra uma caixa de e-mail que ninguém abre de madrugada. E eu já procurei: teve outra senha trocada por telefone essa noite. Bloqueei também."
    # A pergunta fica no plano com todos: é para Rosângela que ela vai se voltar.
    $ cam25_sai(1.0)
    co_dev "E a ligação do Edson falso, quem foi que atendeu?"
    $ rw_pausa_comeca()
    call pausa_de_conversa from _co_16b_pausa
    $ rw_pausa_termina()
    show co_supervisora neutral at corp_ponta(760)
    $ cam25_foco(0.40, y=0.36, z=1.20, t=2.0)
    co_supervisora "Quem atendeu fez o que eu cobro, que é ser rápido. Então essa pergunta é pra mim."
    $ cam25_foco(0.54, y=0.36, z=1.14)
    show co_dev thinking at corp_ponta(1030)
    co_dev "É, justo. E o provedor da nuvem? Não viu milhares de nomes saindo?"
    show co_qualidade ilha_neutral at corp_tela
    $ corp_foco("co_qualidade", 1.14)
    co_qualidade "O provedor cuida da infraestrutura. Controlar quem usa as nossas credenciais é com a gente."
    $ cam25_sai()
    return


# Decisão 1: quem precisa saber, e o quê.
label co_16b_aviso:
    $ set_available("co_solicitante", "co_supervisora")
    $ set_time(8, 10)
    $ cam25_corta()
    scene bg torre_reuniao_mesa
    show co_mentora neutral at torre_mesa_de_pe
    show co_dev mesa_serious at corp_mesa(930, 270, 0.33)
    show co_qualidade mesa_neutral at corp_mesa(1500, 190, 0.48)
    $ corp_foco(0.30, 1.12, t=0)
    with corte_de_plano
    "{i}[NOME_CO_MENTORA] ouve tudo de pé, sem interromper. Depois abre o notebook numa página em branco.{/i}"
    $ corp_foco("co_mentora", 1.14)
    co_mentora "Então a conta está fechada, mas a agenda saiu. O que é que eu digo, e para quem?"
    $ cam25_sai()

    menu (tipo="trabalho", questao="co_inc_ok_avisar"):
        "O que [NOME_CO_MENTORA] diz, e para quem?"
        "Esperar a investigação terminar, para não assustar ninguém com informação pela metade.":
            $ decisao("co_inc_ok_avisar", False)
            $ set_time(10, 0)
            scene bg torre_reuniao_mesa
            with passa_o_tempo
            show co_mentora neutral at torre_mesa_de_pe
            show co_dev mesa_thinking at corp_mesa(930, 270, 0.33)
            show co_qualidade mesa_neutral at corp_mesa(1500, 190, 0.48)
            with dissolve
            "{i}Às dez, um técnico da equipe do [NOME_CO_SOLICITANTE] recebe uma ligação. A pessoa sabe o nome dele, o setor e o nome do chefe.{/i}"
            $ corp_foco("co_dev", 1.18)
            co_dev "Ele ficou dez minutos conversando! Se a gente tivesse avisado, ele desligava no \"bom dia\"."
        "Avisar agora quem decide, com o que já se sabe e o que ainda falta saber." (ajuda=True, orientacao=_("Quem decide precisa saber cedo, mesmo com informação incompleta. Um bom aviso separa o que já se sabe do que falta saber, diz o que cada pessoa deve fazer e marca a hora da próxima notícia.")):
            $ co_inc_ok_avisar = True
            $ decisao("co_inc_ok_avisar", True)
        "Escrever no grupo geral: \"A conta do Edson foi invadida, troquem a senha.\"":
            $ decisao("co_inc_ok_avisar", False)
            call tempo_passa(ate=(9, 0)) from _tempo_co_16b
            show co_dev mesa_thinking at corp_mesa(930, 270, 0.33)
            "{i}Às nove, no pico, o prédio inteiro liga para a central pedindo senha nova. No elevador, só se fala do [NOME_CO_SOLICITANTE].{/i}"
            $ corp_foco("co_dev", 1.18)
            co_dev "Ele virou assunto sem ter feito nada, coitado. E a diretoria ficou sabendo pelo grupo, junto com todo mundo."

    if not co_inc_ok_avisar:
        $ corp_foco("co_qualidade", 1.14)
        co_qualidade "Dá para arrumar. Quem precisa decidir alguma coisa com essa notícia? E o que essa pessoa tem que fazer depois de ler?"
        $ cam25_sai()
        menu (tipo="trabalho", questao="co_inc_ok_avisar"):
            "Como fica o aviso?"
            "Primeiro para quem decide: o que já se sabe, o que falta saber, o que fazer e quando vem a próxima notícia." (ajuda=True, orientacao=_("Quem decide precisa saber cedo, mesmo com informação incompleta. Um bom aviso separa o que já se sabe do que falta saber, diz o que cada pessoa deve fazer e marca a hora da próxima notícia.")):
                $ co_inc_ok_avisar = True

    $ corp_foco("co_mentora", 1.14)
    co_mentora "Então são quatro linhas: o que aconteceu e o que já fizemos, o que falta saber, o que cada um faz agora e a hora da próxima notícia."
    "{i}O aviso vai para a encarregada de dados, que cuida das informações pessoais na empresa, para o jurídico e para a diretoria.{/i}"
    show co_qualidade mesa_serious at corp_mesa(1500, 190, 0.48)
    $ corp_foco("co_qualidade", 1.14)
    co_qualidade "Anotei: a equipe soube às sete e dez. Se houver prazo na lei, conta daí. E se for preciso avisar a autoridade e as pessoas, quem decide é a encarregada, junto com o jurídico."
    show co_dev mesa_neutral at corp_mesa(930, 270, 0.33)
    $ corp_foco("co_dev", 1.18, t=1.8)
    if game_hour >= 9:
        co_dev "Prometi ligar pro Edson e já passou da hora. Vou pedir desculpa. E se alguém ligar pra equipe dele, é pra desligar e confirmar pelo contato que já têm."
    else:
        co_dev "E eu ligo pro Edson, como prometi. Se alguém ligar pra equipe dele, é pra desligar e confirmar pelo contato que já têm."
    $ cam25_sai()
    return


# Decisão 2: a regra que funciona às três da manhã.
label co_16b_regra:
    $ set_available("co_mentora", "co_legado", "co_qualidade", "co_solicitante")
    $ set_time(14, 0)
    $ cam25_corta()
    scene bg central_atendimento_baia
    show co_supervisora neutral at corp_pos(930, 0.60)
    show co_dev serious at corp_pos(1250, 0.54)
    with fade
    $ corp_foco(0.36, 1.10, t=4.0, y=0.45, desfoque=0)
    "{i}Duas da tarde, na central. A cadeira vazia é do turno da noite.{/i}"
    $ corp_foco("co_supervisora", 1.14)
    co_supervisora "Já falei com quem tava aqui, e ninguém vai ser mandado embora por causa disso. A meta era minha, e regra pra isso nem existia."
    $ corp_foco("co_dev", 1.14)
    if co_porta_caiu:
        co_dev "A gente desligou a central inteira hoje cedo, então eu não vim dar bronca em ninguém."
    else:
        co_dev "Eu quase desliguei a central inteira hoje cedo, então eu não vim dar bronca em ninguém."
    show co_supervisora thinking at corp_pos(930, 0.60)
    $ corp_foco("co_supervisora", 1.18, t=2.0, desfoque=4.0)
    co_supervisora "Quero uma regra que funcione às três da manhã, com gente cansada."
    $ cam25_sai()

    hide co_dev
    show co_supervisora thinking at corp_pos(1560, 0.60)
    show screen leitura_papel(_("Às três da manhã"), _("Uma pessoa liga, diz que é da empresa e pede senha. Quem atende está sozinho, com fila."), largura=CO_PAPEL)
    with corte_de_plano
    menu (tipo="trabalho", questao="co_inc_ok_regra", coluna=CO_OPCOES):
        "A senha só muda depois de confirmar a identidade. Que caminho a central usa?"
        "Conferir CPF e data de nascimento.":
            $ decisao("co_inc_ok_regra", False)
            "{i}Antes de fechar a regra, você manda a ideia para a [NOME_CO_QUALIDADE]: “Dá para pedir CPF e data de nascimento antes de trocar a senha?”{/i}"
            $ papo_responder("co_qualidade", "co_s6_senha:eu", _("Dá para pedir CPF e data de nascimento antes de trocar a senha?"))
            hide co_supervisora
            call mensagem_recebida_entrada("co_qualidade") from _co_16b_mensagem_ingrid
            show co_qualidade portrait at retrato_remoto
            with dissolve
            co_qualidade "(mensagem) Esses dados estão em muitos cadastros por aí. Saber a resposta não prova que é a pessoa."
            $ papo_guardar("co_qualidade", "co_s6_senha")
            hide co_qualidade
            show co_supervisora thinking at corp_pos(1560, 0.60)
            with dissolve
        "Ligar para o número do cadastro." (ajuda=True, orientacao=_("Uma boa conferência usa um caminho que a empresa já conhecia antes da ligação, como o número do cadastro ou o gestor. E ela precisa dizer o que fazer quando não dá para confirmar, para ninguém decidir com pressa.")):
            $ co_inc_ok_regra = True
            $ decisao("co_inc_ok_regra", True)
            show co_supervisora neutral at corp_pos(1560, 0.60)
            $ corp_foco("co_supervisora", 1.14)
            co_supervisora "Essa funciona até com sono. Dá pra seguir sem ter que adivinhar nada."
            co_supervisora "E, se ninguém atender lá, não troca: vai pro plantão."
            $ cam25_sai(0)
        "Ligar para o número que ela passar.":
            $ decisao("co_inc_ok_regra", False)
            hide co_supervisora
            show co_dev serious at corp_pos(1560, 0.60)
            with dissolve
            $ corp_foco(0.54, 1.16)
            co_dev "Aí quem escolhe o telefone é quem tá ligando. Se for golpe, a pessoa atende e diz que é ela mesma."
            $ cam25_sai(0)
            with None
            hide co_dev
            show co_supervisora thinking at corp_pos(1560, 0.60)
            with dissolve

    if not co_inc_ok_regra:
        call co_caso_senha from _co_caso_senha
    hide screen leitura_papel

    hide co_supervisora
    hide co_dev
    show screen co_cartao_confirmacao
    with dissolve
    "{i}[NOME_CO_DEV] monta o estado novo na homologação. Sem confirmação, o chamado espera em \"aguardando confirmação\", com hora marcada para chamar o plantão.{/i}"
    hide screen co_cartao_confirmacao
    show co_supervisora neutral at corp_pos(930, 0.60)
    show co_dev serious at corp_pos(1250, 0.54)
    with dissolve
    $ corp_foco("co_supervisora", 1.14)
    co_supervisora "E esse tempo aparece separado no relatório. Quem para pra conferir não pode perder a meta por isso. E eu preciso ver se deixaram chamado parado ali."
    $ corp_foco("co_dev", 1.16)
    co_dev "E descrição com três espaços já não passa mais. Isso a gente resolveu na segunda, sem nem saber pra quê."
    $ cam25_sai()
    return


label co_caso_senha:
    $ leitura_enganos = []
    show screen leitura_papel(_("Às três da manhã"), _("Uma pessoa liga, diz que é da empresa e pede senha. Quem atende está sozinho, com fila."), _("No número do cadastro, ninguém atende.\nQuem ligou diz que a equipe está parada."), rotulo=_("3h10"), largura=CO_PAPEL)
    with dissolve

label co_caso_senha.pergunta:
    menu (tipo="trabalho", questao="co_inc_ok_regra", coluna=CO_OPCOES):
        co_supervisora "A regra é ligar pro número do cadastro, e aí acontece isso. O que o atendente faz?"
        "Troca, e confirma tudo de manhã.":
            if leitura_errar("manha"):
                jump co_caso_senha.outra_vez
            co_supervisora "De manhã já levaram a agenda. Foi assim hoje."
            jump co_caso_senha.pergunta
        "Troca, se ela souber a matrícula.":
            if leitura_errar("matricula"):
                jump co_caso_senha.outra_vez
            co_supervisora "A matrícula tá no crachá. Quem acha um crachá no ônibus também sabe."
            jump co_caso_senha.pergunta
        "Espera, e passa para o plantão." (ajuda=True, orientacao=_("Sem resposta no número do cadastro, a identidade segue sem confirmação. A regra precisa dar um próximo passo para o atendente, e o plantão pode procurar o gestor.")):
            $ leitura_certo()
            $ co_inc_ok_regra = True
    show co_supervisora neutral at corp_pos(1560, 0.60)
    co_supervisora "Isso. Sem confirmar, a senha não muda, e o plantão assume. Ninguém precisa decidir sozinho às três da manhã."
    return

label co_caso_senha.outra_vez:
    if leitura_dica():
        co_supervisora "Eu sei que ela tá com pressa. Mas como é que você confirma que é ela mesma?"
    else:
        call leitura_lembrar from _co_caso_senha_lembrar
    jump co_caso_senha.pergunta
